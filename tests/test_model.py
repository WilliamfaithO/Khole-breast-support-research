import math
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from bra_model.model import load_path, breast_mass, DLF, grip_factor, flexion_torque


def test_mass():
    assert math.isclose(breast_mass(1200), 1.134, rel_tol=1e-9)


def test_reference_case_matches_v1():
    r = load_path(1200, 105, dlf=DLF["running_high_support"], band_share_target=0.85)
    assert math.isclose(r.total_load_n, 33.09, abs_tol=0.01)
    assert math.isclose(r.band_tension_n, 8.36, abs_tol=0.01)
    assert math.isclose(r.band_pressure_kpa, 1.25, abs_tol=0.01)
    assert math.isclose(r.frame_pressure_kpa, 8.34, abs_tol=0.01)
    assert math.isclose(r.strap_pressure_kpa, 2.02, abs_tol=0.01)


def test_loads_balance():
    for t in (None, 1.0, 5.0, 20.0):
        r = load_path(1500, 110, band_tension_n=t)
        assert math.isclose(r.band_load_n + r.strap_load_n, r.total_load_n, rel_tol=1e-12)


def test_loose_band_sends_load_to_straps():
    tight = load_path(1200, 105, band_tension_n=10.0)
    loose = load_path(1200, 105, band_tension_n=2.0)
    assert not tight.band_slips and loose.band_slips
    assert loose.strap_pressure_kpa > 2 * tight.strap_pressure_kpa
    assert math.isclose(loose.band_load_n, 2.0 * grip_factor(), rel_tol=1e-12)


def test_torque_independent_of_load_sharing():
    a = load_path(1200, 105, band_share_target=0.3)
    b = load_path(1200, 105, band_share_target=0.9)
    assert a.flexion_torque_nm == b.flexion_torque_nm == flexion_torque(1200)


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    failed = 0
    for n, f in tests:
        try:
            f(); print("pass", n)
        except AssertionError as e:
            failed += 1; print("FAIL", n, e)
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)
