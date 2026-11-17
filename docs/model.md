# Load-path model (v2)

## Idea

Breast weight must reach the skeleton through skin somewhere. A bra offers two routes: the **band** (an elastic hoop gripping the rib cage) and the **straps** (over the shoulders). The model asks how the weight divides between them and what pressure each puts on skin.

## Equations

| Quantity | Expression |
|---|---|
| Mass of one breast | m = rho * V, rho = 945 kg/m^3 |
| Load on the bra | F = 2 m g * DLF |
| Grip of a band at tension T | F_band,max = 2 pi T (mu cos a + sin a) |
| Tension needed to carry a share s | T_req = s F / [2 pi (mu cos a + sin a)] |
| Load on the straps | F_strap = F - min(s F, F_band,max) |
| Tension in each strap | T_s = F_strap / (2 cos theta) |
| Skin pressure of a tensioned strip | p = T / (R w) |
| Flexion torque about the thoracic spine | M = 2 m g d |

R is the radius of the body under the strip (underbust circumference / 2 pi for the band; shoulder radius for the strap) and w is the contact width. DLF is a dynamic load factor: 1.0 standing, 1.49 running in a high-support bra, 2.51 in a low-support bra.

## What changed from v1

In v1 the band was assumed to be exactly as tight as the load required. Real bands are cut 15-25% shorter than the underbust (Sun et al. 2019), so **band tension is a design choice**. In v2 the tension the band actually applies is an input:

* if it is at least T_req, the band carries its intended share and band pressure follows the actual tension;
* if it is lower, the band can only carry 2 pi T (mu cos a + sin a) and **the rest falls on the straps**.

With the default assumptions each newton of band tension holds 3.36 N of load. A 1200 mL-per-side bust standing needs 5.6 N of band tension for the band to carry 85%; at 2 N the band carries only 30% and shoulder pressure under a 2.5 cm strap rises from 1.4 to 6.3 kPa.

v2 also reports the flexion torque about the thoracic spine. This torque does not depend on how load is shared between band and straps. Only moving the breast centre of mass closer to the spine changes it: for 1200 mL per side, 4.45 N*m at an assumed 0.20 m arm and 3.78 N*m at 0.17 m.

## Sourced inputs

| Input | Value | Source | Read |
|---|---|---|---|
| Breast mass-density | 945 kg/m^3 (911-999) | Sanchez et al. 2016, doi:10.1111/tbj.12725; independently 935 (SD 35) in Norris et al. 2022 | full text |
| Dynamic load factors | 1.49, 2.51 | McGhee et al. 2013, doi:10.1016/j.apergo.2012.05.006 (ratios of group means) | abstract |
| Strap widths | 0.8 cm fashion, 2.5 cm sports, 4.5 cm wide | Coltman et al. 2015, doi:10.1186/s40798-015-0014-z | full text |
| Band pre-stretch | 15-25% shorter than underbust; 12-28% stretch to fit | Sun et al. 2019, doi:10.1016/j.cad.2019.04.006; Yu et al. 2022, doi:10.1016/j.matdes.2022.110825 | full text |

## Assumed inputs (not measured)

Skin-fabric friction mu = 0.4; rib-cage taper a = 8 degrees (positive means the torso widens below the band); shoulder radius 5 cm; strap angle 10 degrees; spinal moment arm 0.20 m. Friction and taper together move band pressure by -36% to +77% across mu 0.25-0.6 and taper 3-15 degrees.

## Checks against measurements

* **Strap pressure, D-E cups (Coltman et al. 2015).** Measured 3.2-5.8 kPa standing. The paper does not report breast volume; assuming 500-900 mL per side, straps carrying 40-60% and a 2.5 cm strap, the model gives 1.5-4.1 kPa. Right order of magnitude, somewhat low, as expected of a mean-pressure model compared with a 10 mm^2 sensor.
* **Band pressure, one 36C wearer (Sun et al. 2019).** Measured 2.2 kPa under the band and 5.4 kPa under the strap. Inverting p = T/(R w) with an assumed underbust of 79-91 cm and band width of 1.5-3 cm gives a band tension of about 4-10 N. So an ordinary band on a small bust already applies about as much tension as the model says a 1200 mL bust needs (5.6 N standing, 8.4 N running). The open question for plus sizes is whether band tension and band width scale up with the load.

* **Strap pressure again, with a volume anchor (Mills et al. 2025).** One 34DD wearer had a breast mass of 0.75 kg, about 794 mL. At that volume, with straps carrying 40-60% on a 2.5 cm strap, the model gives 2.4-3.6 kPa against the 3.2-5.8 kPa Coltman measured in a D-E cup group. The model reads 25-40% low, as expected of a mean-pressure model compared with a small sensor.
* **Narrow straps on average-size women (Park et al. 2019).** Measured 0.99-2.40 kPa under 2 cm straps. For an assumed 300-500 mL per side with straps carrying 40-60%, the model gives 1.1-2.8 kPa. The ranges overlap.
* **Low-pressure knits on small breasts (Zheng et al. 2009).** Seamless bras on 75B wearers (431 cm^3) pressed below 1 kPa at most points. The model's minimum band pressure for that case, on a 2 cm band carrying 85%, is 0.8 kPa. Consistent.

## Comfort thresholds are not settled

The figures mark 4.3 kPa (capillary closing) and 9 kPa (backpack tissue-damage figure). Park et al. 2019 apply a stricter clothing-comfort threshold of 2 kPa. None of the three has been validated for bras worn all day on plus-size bodies, so pressures in this model should be compared between designs rather than against a pass mark.

## What a bra should not try to do

Mills et al. 2025 simulated a bra that stops all breast motion relative to the torso and found the peak lumbar extension moment rose by 7% (one 34DD participant). An everyday bra already cut vertical nipple travel in running from 57 mm to 22 mm. The design target is controlled motion, not zero motion.

## Limits and next modelling steps

1. No moment balance yet. The breast centre of mass sits in front of the band, so the load also tries to tip the front of the bra down and the back up (the familiar band riding up). Straps and a deep band resist this. A sagittal-plane free-body model is the next step.
2. Pressure is uniform across the contact width. Real pressure peaks at strip edges and wire ends, so model values are lower bounds on peak pressure.
3. No soft-tissue compliance, no elastic stress relaxation over a day of wear, no heat or moisture.
4. Dynamics enter only as a load factor taken from group means with large standard deviations.
5. The band-share target is an input. Measuring real load sharing (straps instrumented with a small load cell) would replace it with data.
6. Additions proposed by the specialist reviews, not yet implemented or checked: a moment balance in which band depth sets the restoring moment; an effective underbust radius that includes soft tissue; friction for damp skin (the reviews disagree on its direction); and stress relaxation of the band over a day and over washes.
