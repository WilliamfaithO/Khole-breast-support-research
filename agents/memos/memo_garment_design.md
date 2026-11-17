# Specialist review: Garment & fit design

*Single-pass expert review over the team's evidence base, run without literature search tools. Statements tagged [EJ] are unsourced expert judgement and have not been checked against the literature. DOIs cite studies in `data/evidence_materials_map.csv`.*

## Verdict in three sentences

The team's load-path physics (band vs strap, p = T/(Rw), band tension as a design choice) is sound and well sourced, and the candidate architectures correctly target the band and the breast root rather than the wire itself. But the model has no tipping/moment balance and no soft-tissue compliance term, which are exactly the two things that make underwires, gores and bands fail on plus-size bodies — so right now it can rank designs by band pressure but not by the complaint that actually drives returns (digging in, riding up, wires sitting on tissue). None of the cited pressure or FE validation data goes above a C/D cup or 800 mL, so every number in the "checks against measurements" table is an extrapolation for this market, not a confirmation.

## What the team has right

- Band as the primary carrier, with pressure falling as contact width rises: consistent with Zhuo et al. 2011 and Wang et al. 2011 (doi:10.3993/jfbi06201109), and with Sun et al. 2019's finding that band tension is set by pre-stretch, not by load.
- Band tension as a design input rather than a passive consequence of fit — correctly generalises Sun et al. 2019's 15–25% pre-stretch finding.
- DLFs taken from group-mean ratios in McGhee et al. 2013 rather than invented; flagged (correctly) as high-variance.
- Wire benefit framed as modest (7–16% less motion, Chen et al. 2021) rather than essential — this licenses the wire-free architectures.
- "Control motion, don't eliminate it" from Mills et al. 2025 — the right design target, not a zero-motion fantasy.
- Density of 945 kg/m³ is well triangulated (Sanchez et al. 2016; Norris et al. 2022, 935 ± 35).
- Treating fit error as near-universal and designing for it rather than against it (Wood et al. 2008; Spencer & Briffa 2013; Greenbaum et al. 2003; Sewwandi et al. 2025).

## What the team has wrong or is missing (ranked)

1. **No tipping/moment balance.** The model admits this as "limit #1" but it is not a minor gap — it is the mechanism behind band roll, gore float and wires migrating onto breast tissue. Breast weight sits in front of the band axis; without a counter-couple from a deep band or gore, the band's front edge is pulled down and its back edge rides up, independent of band tension. This is a top-priority addition, not a future step. [EJ]
2. **Underbust is not modelled as soft tissue.** The band equation uses R as a rigid-body radius; in this population the underbust is adipose tissue over ribs, not rib surface, so the effective contact radius and compliance both change with compression, concentrating pressure and promoting roll. No parameter captures this. [EJ]
3. **Wire/frame sizing is not linked to breast volume.** Filipe 2015 (doi:10.1016/j.promfg.2015.07.968) reports manufacturers use one wire gauge across 30DD/32D/34C/36B because the cup diameter happens to match — exactly the "sister-size" failure the team should design out of, and the model has no term relating frame stiffness to load.
4. **Cup architecture is absent from the model entirely.** 3-part/4-part seaming, slings and power bars exist precisely to route load from soft tissue to the frame/band along chosen lines; treating the cup as a point mass loses the only lever that controls *where* on the breast skin is unloaded (Sanchez et al. 2017's upper/outer strain).
5. **All empirical anchors are small-busted.** 36C (Sun 2019), 34DD/0.75 kg (Mills 2025), 75B/431 mL (Zheng 2009), 80C manikin (Yu 2022, doi:10.1016/j.matdes.2022.110825). Coltman et al. 2019 and Steele et al. 2020 give torque and pain at the target volumes but no pressure data — the pressure model is unvalidated above roughly 900 mL. [EJ]
6. **First-market activity is more than standing/running.** DLF = 1.49/2.51 comes from treadmill gait; bending to hand-wash, carry water or lean over a basin likely produces larger, lower-frequency moment-arm excursions than running does, which the two-point DLF scale doesn't capture. [EJ]
7. **No wash/heat/humidity degradation term**, despite hand-washing and hot climates being explicit market constraints.

## Corrections or additions to the model

- **Moment balance:** add M_tip = F·x_cm − (T_top·h_top − T_bottom·h_bottom), where x_cm is the horizontal offset of breast centre-of-mass in front of the band and h_top/h_bottom are the band's vertical moment arms. A deep band (6–10 cm, as in direction B) or a tall gore increases (h_top − h_bottom) and directly opposes tipping; a shallow band cannot, regardless of T. [EJ]
- **Soft-tissue term:** R_eff = R_rib + t_tissue, t_tissue ≈ 5–25 mm depending on underbust adiposity; increasing t_tissue raises local pressure gradient at the band edges beyond the uniform-pressure assumption already flagged as a lower bound. [EJ]
- **Damp friction:** in a hot, humid, hand-wash-only context, μ likely falls from 0.4 (dry) to 0.2–0.3 (sweat-damp); re-run the sensitivity table at this range, which the model's own -36%/+77% band shows matters as much as taper. [EJ]
- **Frame stiffness scaling:** flexural rigidity of a soft frame or wire should scale roughly with breast weight × root-chord length, not be held constant across a size range — this operationalises Filipe's "wire should be twice as resistant" for plus sizes. [EJ]
- **Relaxation:** add T(t) ≈ T0·e^(−t/τ), qualitatively supported by Hui & Ng 2003 and by Gorea et al. 2020's measured compression drop after 5 minutes' running; τ for hand-washed, line-dried elastics is currently unknown and should be measured, not assumed. [EJ]

## Verdict on designs A, B and C (and a better alternative)

**A (soft frame)** correctly reduces line pressure but, as written, inherits the sister-size wire problem — one frame per band size will under- or over-support volume outliers within that band. Needs 3–4 root-curvature variants per band size or a heat-formable frame. **B (sling + longline band)** is the only one of the three that structurally addresses the moment balance (deep band = larger counter-couple), and Filipe's high-centre-gore prototype scoring 5/5 on support versus 2/5 for a low gore supports this mechanism directly — but band roll on soft tissue is real and needs anti-roll structuring, not just width. **C (zoned knit)** is the best cost and manufacturability fit for the first market (fewest operations, no imported wire/frame hardware) but all its supporting evidence (Yu 2022, Zheng 2009) is small-bust; relaxation (Gorea 2020) is a known risk at any size. My recommendation: **B's deep band and gore for moment balance, with C's zoned-knit construction for the band/wing/strap and a short A-type stiffened insert only along the lower breast root for lift** — avoids a separate wire/frame supply chain while still resisting tipping. [EJ]

**Aesthetics:** the "medical" look comes from visible boning channels, wide flat unshaped straps, beige-only colourways, and exposed structural seams. Avoid this with a soft outer knit layer over the structural inner (hiding seams), tapered rather than flat straps, lace or print at the cup edge away from load paths, and a colour/print range matched to the market rather than a single "nude." [EJ]

## The five experiments I would run first

1. **Tape/calliper survey of underbust soft-tissue depth and taper**, n≈20–30, target region — cheapest, fixes R_eff and a. Result that changes the plan: if taper varies more than the assumed 3–15°, band width/shape must vary by size, not be fixed.
2. **Hand-wash/line-dry cycling of candidate elastics** (20–30 cycles), bench test — measures τ and residual tension. If tension drops below T_req within a week of normal washing, elastic choice or band construction must change.
3. **Pressure film under a standard wire vs. prototype frame**, 3–5 plus-size volunteers — tests A's central pressure claim directly. If the frame doesn't beat the wire by a clear margin, A is not worth pursuing over B.
4. **Day-long band roll/ride-up tracking at three band depths** — tests B's anti-roll claim. If a 10 cm band still rolls on soft underbust, deep bands need internal stiffening, not just depth.
5. **Inline strap load cell + band tension sensor during standing, bending and carrying tasks** typical of the market, tight vs. loose band — gives real load sharing and a realistic DLF beyond running. If bending loads exceed the running DLF of 2.51, the whole sizing of band tension needs revisiting.

## Risks specific to the first market

- Hand-washing and sun-drying will likely degrade elastics faster than lab wash-cycle assumptions borrowed from machine-wash literature; no cited source tests this directly. [EJ]
- Humidity lowers skin-fabric friction, cutting band grip exactly when loads (DLF) may be higher from manual labour tasks. [EJ]
- Fitting-service scarcity means any system relying on fine cup-letter increments will fail at the point of sale, as Sewwandi et al. 2025's 8% cup-match rate shows; sell by band plus a simple fit range, not cup letter.
- Regional manufacture favours flat/warp knit machinery already in the textile base; imported wire, frame or 3D-printed parts add currency and logistics risk. [EJ]
- Stiffer support zones reduce breathability (Li et al. 2026), which is a real comfort cost in hot climates and must be traded off explicitly, not ignored.

## What I am least sure about

Whether zoned knit alone can structurally support 1200–2000 mL/side at all — the best cited evidence tops out at an 80C manikin — is genuinely unknown; I would not commit to C without experiment 3 above succeeding at higher loads. [EJ] I am also unsure the assumed friction and taper ranges, borrowed from general literature, hold for this specific population's body shapes, since no cited study measured underbust geometry in African plus-size women. [EJ] Finally, hand-wash elastic degradation is pure judgement on my part — no source in the evidence map addresses it. [EJ]