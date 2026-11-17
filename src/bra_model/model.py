"""Quasi-static load-path model of a bra on a torso (v2).

Everything is SI unless the argument name carries a unit suffix (``_ml``, ``_cm``, ``_deg``).

Sourced constants
-----------------
RHO   945 kg/m^3   breast mass-density, mean of published range 911-999 (Sanchez et al. 2016,
                   doi:10.1111/tbj.12725; full text read). An independent MRI study measured
                   935 kg/m^3, SD 35 (Norris et al. 2022, doi:10.1016/j.clinbiomech.2022.105760).
DLF   dynamic load factors from group means in McGhee et al. 2013 (doi:10.1016/j.apergo.2012.05.006;
      abstract only): bilateral standing force 11.7 N; unilateral running force 8.7 N in a
      high-support bra and 14.7 N in a low-support bra.

Assumed (not measured) defaults -- see docs/model.md
----------------------------------------------------
MU 0.4 skin-fabric friction, TAPER 8 deg, R_SHOULDER 0.05 m, STRAP_ANGLE 10 deg,
MOMENT_ARM 0.20 m (thoracic spine to breast centre of mass).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, asdict

G = 9.81
RHO = 945.0
DLF = {
    "standing": 1.0,
    "running_high_support": 8.7 / (11.7 / 2),
    "running_low_support": 14.7 / (11.7 / 2),
}
MU = 0.4
TAPER_DEG = 8.0
R_SHOULDER = 0.05
STRAP_ANGLE_DEG = 10.0
MOMENT_ARM = 0.20

# Reference pressures drawn on figures. Neither is a validated comfort limit for bras.
P_CAPILLARY_KPA = 4.3   # ~32 mmHg, classic capillary closing pressure
P_DAMAGE_REF_KPA = 9.0  # backpack figure quoted by Coltman et al. 2015 (doi:10.1186/s40798-015-0014-z)


def breast_mass(volume_ml: float, rho: float = RHO) -> float:
    """Mass of one breast in kg."""
    return rho * volume_ml * 1e-6


def total_load(volume_ml: float, dlf: float = 1.0, rho: float = RHO) -> float:
    """Vertical load of both breasts on the bra, N."""
    return 2.0 * breast_mass(volume_ml, rho) * G * dlf


def grip_factor(mu: float = MU, taper_deg: float = TAPER_DEG) -> float:
    """Vertical load a band can hold per newton of band tension.

    A band at tension T presses on the torso with a total normal force 2*pi*T. Friction resists
    sliding with mu times that; if the torso widens below the band by ``taper_deg`` the normal
    force also has a vertical component. A negative taper (torso narrowing below the band)
    reduces grip.
    """
    a = math.radians(taper_deg)
    return 2.0 * math.pi * (mu * math.cos(a) + math.sin(a))


def required_band_tension(load_n: float, mu: float = MU, taper_deg: float = TAPER_DEG) -> float:
    """Smallest band tension (N) that holds ``load_n`` without slipping."""
    return load_n / grip_factor(mu, taper_deg)


def membrane_pressure(tension_n: float, radius_m: float, width_m: float) -> float:
    """Mean contact pressure (Pa) of a tensioned strip wrapped on a curved body: p = T/(R*w)."""
    return tension_n / (radius_m * width_m)


def flexion_torque(volume_ml: float, moment_arm_m: float = MOMENT_ARM, rho: float = RHO) -> float:
    """Static flexion torque (N*m) of both breasts about the thoracic spine.

    A bra does not change this by sharing load differently between band and straps; only moving
    the breast centre of mass closer to the spine (lift and compression) reduces it.
    """
    return 2.0 * breast_mass(volume_ml, rho) * G * moment_arm_m


@dataclass
class LoadPath:
    mass_per_breast_kg: float
    total_load_n: float
    band_load_n: float
    strap_load_n: float
    band_share: float
    band_tension_n: float
    band_tension_required_n: float
    band_slips: bool
    strap_tension_n: float
    band_pressure_kpa: float
    frame_pressure_kpa: float
    strap_pressure_kpa: float
    flexion_torque_nm: float

    def as_dict(self) -> dict:
        return asdict(self)


def load_path(
    volume_ml: float = 1200.0,
    underbust_cm: float = 105.0,
    dlf: float = 1.0,
    band_share_target: float = 0.85,
    band_tension_n: float | None = None,
    band_width_cm: float = 4.0,
    frame_width_cm: float = 0.6,
    strap_width_cm: float = 2.5,
    mu: float = MU,
    taper_deg: float = TAPER_DEG,
    r_shoulder_m: float = R_SHOULDER,
    strap_angle_deg: float = STRAP_ANGLE_DEG,
    moment_arm_m: float = MOMENT_ARM,
    rho: float = RHO,
) -> LoadPath:
    """Share breast weight between band and straps and return skin pressures.

    ``band_share_target`` is the share of load the design intends the band to carry.

    ``band_tension_n`` is the tension the elastic band actually applies when worn (set by how
    much shorter than the underbust it is cut, and by its stiffness). If given, the band can carry
    at most ``band_tension_n * grip_factor``; whatever it cannot carry falls on the straps, and
    band pressure follows the actual tension. If ``None`` (v1 behaviour) the band is assumed to be
    exactly as tight as the target share requires.
    """
    f = total_load(volume_ml, dlf, rho)
    grip = grip_factor(mu, taper_deg)
    wanted = band_share_target * f
    t_req = wanted / grip
    if band_tension_n is None:
        t_band, band_load, slips = t_req, wanted, False
    else:
        t_band = band_tension_n
        capacity = t_band * grip
        band_load = min(wanted, capacity)
        slips = capacity < wanted
    strap_load = f - band_load
    t_strap = (strap_load / 2.0) / math.cos(math.radians(strap_angle_deg))
    r_torso = underbust_cm / 100.0 / (2.0 * math.pi)
    return LoadPath(
        mass_per_breast_kg=breast_mass(volume_ml, rho),
        total_load_n=f,
        band_load_n=band_load,
        strap_load_n=strap_load,
        band_share=band_load / f if f else 0.0,
        band_tension_n=t_band,
        band_tension_required_n=t_req,
        band_slips=slips,
        strap_tension_n=t_strap,
        band_pressure_kpa=membrane_pressure(t_band, r_torso, band_width_cm / 100.0) / 1e3,
        frame_pressure_kpa=membrane_pressure(t_band, r_torso, frame_width_cm / 100.0) / 1e3,
        strap_pressure_kpa=membrane_pressure(t_strap, r_shoulder_m, strap_width_cm / 100.0) / 1e3,
        flexion_torque_nm=flexion_torque(volume_ml, moment_arm_m, rho),
    )
