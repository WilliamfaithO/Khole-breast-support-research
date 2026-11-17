# Specialist review: Biomechanics

*Single-pass expert review over the team's evidence base, run without literature search tools. Statements tagged [EJ] are unsourced expert judgement and have not been checked against the literature. DOIs cite studies in `data/evidence_materials_map.csv`.*

## Verdict in three sentences

v2's force-balance algebra (p = T/(R w), grip vs. share) is internally consistent and the spinal-torque conclusion — that load-sharing between band and straps cannot change flexion torque, only moving the breast mass closer to the spine can — is correct and is the single most important design lever on the table, backed by doi:10.1016/j.jshs.2019.05.003 and doi:10.1002/ejsc.12290. But the model still has no sagittal moment balance (the team's own limit #1), so it cannot explain or predict band tipping/ride-up, and it quietly conflates an axial-slip formula with a rotational-tipping one. Nearly every pressure/force number used to calibrate or check the model comes from wearers under ~900 mL, so for the 700–3100 mL target population the model is extrapolating, not validating.

## What the team has right

- p = T/(R w) is the correct mean-pressure relation and the cross-checks against doi:10.4028/www.scientific.net/amm.79.221-type physics (band tension/curvature/width) and inferred tensions from doi:10.1016/j.cad.2019.04.006 (4–10 N for a 36C) are sound sanity checks.
- Treating band tension as a design input, not a load-derived output, is correct and matches the 15–25% pre-stretch finding in doi:10.1016/j.cad.2019.04.006.
- The flexion-torque independence-from-load-sharing claim is physically right: internal redistribution of contact force across the same rigid subsystem does not change the net external moment about a distant joint — only centre-of-mass position does. This is well tied to doi:10.1097/prs.0000000000005319 and doi:10.1016/j.jshs.2019.05.003.
- Rejecting "zero motion" as a target, citing the 7% lumbar-moment rise in doi:10.1002/ejsc.12290, is the right call.

## What the team has wrong or is missing (ranked)

1. **No sagittal moment balance.** The model cannot predict ride-up/tipping, which is the mechanical signature behind "bands digging in" and "riding up." This is the team's acknowledged limit #1 and needs fixing before anything else.
2. **Grip formula mislabelled.** F_band,max = 2π T (μ cos α + sin α) is a capstan-on-a-cone equation for *axial* slip resistance (whole band migrating up/down the torso), not a tipping/moment criterion. Using it to stand in for "band tipping" hides the actual rotational failure mode (front digs in, back lifts off).
3. **Uniform-pressure assumption understates plus-size peak pressure more than small-size.** Contact widths (wire ends, strap edges) don't scale with breast mass, so for 1200–3100 mL the peak-to-mean pressure ratio is likely larger than the 1.5× implied by the small-bust checks cited — plausibly 2–4× [EJ].
4. **DLFs (1.49, 2.51) from doi:10.1016/j.apergo.2012.05.006 are applied without checking whether breast stiffness/damping scale linearly with mass.** Soft-tissue stiffness generally does not scale linearly with mass, so applying small/medium-bust dynamic ratios to >1200 mL breasts is an unverified extrapolation [EJ].
5. **No band depth or elasticity term**, so the model can't score design B/C's central bet (a deep 6–10 cm band) against A/current thin bands.
6. **Friction coefficient fixed at dry μ=0.4** with no moist value, despite the first market being hot/humid; moist skin–synthetic friction is typically well above dry values [EJ], which could flip band/strap load-sharing over the course of a humid day.
7. **Single-scalar taper (8°) for rib-cage geometry**, while the team's own design doc (measurement #3) notes plus-size underbust taper/soft-tissue data don't exist yet.

## Corrections or additions to the model

**Sagittal moment balance (new).** Model the band as a ring of depth h and radius R at the front contact point, with the cup attached at horizontal offset d_c from that contact (distinct from the spinal arm d_spine). Destabilising moment: M_tip = W·d_c, W = 2mg·DLF. Restoring moment from differential edge pressure (bottom edge Δp_edge higher than top edge, before lift-off): M_restore ≈ Δp_edge · w · h · R. Equilibrium gives Δp_edge = M_tip /(w h R): doubling band depth h halves the required front-edge/back-edge pressure gap for the same tipping moment — this is the quantitative reason B and C's deep band should help. [EJ — functional form only; calibrate against a validated FE ring model such as doi:10.1108/ijcst-04-2025-0077 before trusting absolute numbers.]

**Ride-up onset condition (new, separate from load-share).** Back-top lift-off occurs when p_top → 0: T ≥ M_tip·R /(2 w h). Keep the existing F_band,max formula explicitly labelled as axial (superior–inferior) slip capacity against strap pull-up, not as a tipping criterion.

**Moist friction input (new).** Add μ_wet ≈ 0.6–0.9 [EJ] alongside μ_dry = 0.4 and report band share and strap pressure at both, bounding daily performance for a hot-humid market.

**Dynamic flexion torque (addition).** Extend M = 2 m g d to M(t) = 2 m g d · DLF(t) using the existing McGhee ratios, since the first-market wearer's relevant loading is largely dynamic (walking, carrying), not just the static case currently reported.

## Verdict on designs A, B and C

**A (soft frame)** fixes line-load pressure but a flat frame has little out-of-plane bending stiffness, so it does little for Δp_edge/tipping unless also made deep — insufficient alone against ride-up.
**B (sling + deep longline band)** is the best fit to the moment-balance physics above: depth h is exactly the restoring-moment lever arm, and a graded stiffness (firm top edge) is exactly what keeps p_top above zero. This is my preferred base architecture [EJ].
**C (zoned knit)** is the best cost/manufacturing fit but carries a real relaxation risk: doi:10.1080/17543266.2020.1740948 shows seamless-knit compression measurably drops within 5 minutes of running, and all-day wear plus hand-washing in heat is likely to compound this [EJ]. I would not run C as a standalone for the hypertrophic range; use it as the shell/wing material wrapped around a B-style deep band/sling core, with a lower-stretch woven or warp-knit tape specifically at the band's top edge to hold Δp_edge control while the rest stays soft knit for breathability. [EJ]

## The five experiments I would run first

1. **Dry vs. sweat-damp skin-fabric friction**, bench tribometer, 3–4 candidate fabrics (cheapest, <1 day). Tests whether μ_wet/μ_dry is large enough to flip band-vs-strap sharing; if so, every share target in the model needs a humid-day version.
2. **Underbust tape/calliper geometry survey**, n≈30–50 in the target population, cheap equipment. Tests whether a single taper angle is a reasonable model or must be replaced with a measured profile; drives band shape/depth spec.
3. **Inline strap + band tension sensors**, 2–3 wearers >700 mL, tight vs. loose band, standing/walking (already in the design doc). Replaces the model's assumed band-share input with real data — currently the single biggest unvalidated input.
4. **Pressure-film mapping of band top/bottom edges** at two depths (5 vs 8 cm) on 3+ wearers 700–1500 mL. Direct test of the Δp_edge correction above: tells you whether deepening the band actually reduces back-edge lift.
5. **6–8 h wear trial with hand-wash cycling**, heat/humidity-simulated, on knit vs. woven-tape band prototypes (slowest/most costly, so last). Tests whether the relaxation risk flagged in doi:10.1080/17543266.2020.1740948 survives realistic first-market laundering, and whether the B+C hybrid holds tension long enough.

## Risks specific to the first market

- Humidity raises friction but also raises maceration/fungal risk at high-pressure zones under all-day wear; the 2 kPa comfort threshold used in doi:10.5805/sfti.2019.21.2.171 was not established under hot-humid, all-day conditions, so margins should likely be tighter, not looser [EJ].
- Hand-washing with wringing plausibly fatigues elastane faster than machine care [EJ]; doi:10.1080/17543266.2020.1740948's 5-minute relaxation is a lower bound on long-term tension loss, so design tension should sit well above the 4–10 N inferred from small-bust data.
- Graded powernet, printed frames, or auxetic spacer knits (doi:10.1177/0040517516660889) need machinery that may not exist in-region; the evidence map has no African manufacturing data at all — confirm local capability before committing to C.
- Band sizing is comparatively reliable in this population (69% band match vs. 8% cup match, doi:10.31705/ters2025.4) — prioritise a generous adjustable band and few cup shapes over fine cup grading.

## What I am least sure about

The Δp_edge/M_restore ring expression is a first-order lumped approximation, not checked against any ring-shell or FE solution in the evidence base and could be off by a factor of two or more [EJ]. The μ_wet range (0.6–0.9) is from general tribology experience, not any source in this map, and is the single least-certain number here [EJ]. Whether breast tissue stiffness/damping genuinely scales sub-linearly with mass above 1200 mL — which determines whether McGhee's DLF ratios transfer to this population — is also my own judgement, not a measured result in the cited hypertrophic-specific literature [EJ].