# Specialist review: Textile materials

*Single-pass expert review over the team's evidence base, run without literature search tools. Statements tagged [EJ] are unsourced expert judgement and have not been checked against the literature. DOIs cite studies in `data/evidence_materials_map.csv`.*

## Verdict in three sentences

The team's band-first, wide-contact, controlled-motion physics is sound and the three architectures are reasonable hypotheses, but the model and the designs are currently blind to the two things that will actually make or break this product in the stated market: elastic recovery under heat, humidity and hand-washing, and manufacturability with the equipment realistically available for local or regional production. None of the cited spacer, auxetic or printed-frame data were generated at the loads this brief requires (breast mass up to ~2.93 kg at 945 kg/m³ for 3100 mL, versus the 65–80C and 36C subjects in almost every cited wear trial), so every materials claim below is an extrapolation and should be flagged as such to the lead. My ranking of underwire replacements is zoned/engineered knit first, moulded soft TPU frame second, nitinol boning third — in that order specifically because of first-market manufacturability, not because of raw mechanical performance.

## What the team has right

Carrying load on a wide band rather than a line contact, keeping straps vertical and wide (Coltman et al. 2015, doi:10.1186/s40798-015-0014-z), replacing rather than deleting the wire's function (Sun et al. 2019, doi:10.1016/j.cad.2019.04.006; Chen et al. 2021, doi:10.1088/1742-6596/1790/1/012031), and targeting controlled rather than zero motion (Mills et al. 2025, doi:10.1002/ejsc.12290) are all defensible positions given the evidence. Designing for sizing error rather than precision fit is also correct for this market — two independent cohorts show 80–93% wrong-size wear (Wood et al. 2008, doi:10.1186/1746-1340-16-1; Spencer & Briffa 2013, doi:10.1186/2045-709x-21-20), and a plus-size-specific survey finds cup letter nearly unusable while band size is largely reliable (Sewwandi 2025, doi:10.31705/ters2025.4) — so a band-adjustable, cup-tolerant architecture is the right bet.

## What the team has wrong or is missing (ranked)

1. **No stress-relaxation/recovery term for daily hand-washing and heat.** Elastic hoop tension decays with wear and wash (Hui & Ng 2003, doi:10.1177/004051750307300312; measured creep in Gorea et al. 2020, doi:10.1080/17543266.2020.1740948); hand-wringing and line-drying in direct sun are mechanically and thermally harsher on elastane than machine washing. This is the single most consequential gap for a hand-wash, hot-climate market and it is not in the model at all.
2. **No manufacturing-feasibility layer.** TPU moulding (180–210 °C tooling, Wu et al. 2018, doi:10.3390/polym10050472), 3D-printed lattice cups (Wang et al. 2024/2025, doi:10.3993/jfbim03233) and warp-knitted auxetics heat-set at 200 °C for 25 min (Wang & Hu 2016, doi:10.1177/0040517516660889) all assume capital equipment the brief's "local or regional manufacture" goal may not have. [EJ] Flat and circular weft-knitting machines and simple bonding/lamination lines are far more likely to exist regionally than injection moulds or warp-knit auxetic lines.
3. **No thermal/moisture budget despite naming a hot, humid market.** The evidence gives air *resistance*, not permeability (0.23 vs 0.32 kPa·s/m, spacer vs foam, Yu et al. 2022, doi:10.1016/j.matdes.2022.110825) and thermal insulation only above 30% on a bench rig (Wang 2026, doi:10.35530/it.077.01.2024161). Neither has been tied to an all-day comfort outcome in heat.
4. **No skin-chemical-safety pass.** Metal hooks/eyes, dyes and bonding adhesives are untouched in the model; in a hot-sweat climate dermal exposure and occlusion risk rise, and 20+-hour daily wear magnifies any restricted-substance issue.
5. **No scaling check that band/frame materials can reach the tension a 3100 mL breast needs without exceeding comfortable stretch-to-fit.** Every cited pressure/tension number is from 300–900 mL subjects.
6. **Nitinol not evaluated at all** despite being asked for — it belongs in the frame comparison, not just boning.

## Corrections or additions to the model

Add a decay term to band tension: T(t) ≈ T₀·(1 − k·ln(t)) over wear-hours and, separately, T_wash(n) ≈ T₀·r^n over wash cycles, with r the per-wash retention fraction; calibrate r from bench relaxation tests (none exist yet in the evidence map — this is the gap, not a sourced value). [EJ]

Worked check using the team's own equations at the upper end of the brief: for V = 3100 mL, m = 945×3.1×10⁻³ = 2.93 kg, F = 2×2.93×9.81×1.0 = 57.5 N standing. For s = 0.85, μ = 0.4, a = 8°: T_req = 0.85×57.5 / 3.364 ≈ 14.5 N — roughly 1.5–3.5× the 4–10 N band tension inferred for a 36C bust (Sun et al. 2019). On a 130 cm underbust (R = 0.207 m) with a 5 cm band, p = 14.5/(0.207×0.05) ≈ 1.4 kPa, comfortably under both comfort figures in the model. This confirms direction 1 of the design brief numerically, but it means the band material must sustain roughly double to triple the tension of an ordinary bra band through months of hand-washing without losing recovery — that is the actual engineering target, not "a wider band."

Add a wet-friction branch: μ_wet for a sweated band may rise or fall versus the assumed μ = 0.4 — I would expect it to fall on smooth synthetic power-net and rise on textured cotton-blend as moisture increases adhesion then drops with full saturation; no cited data covers this, flag as unmeasured. [EJ]

## Verdict on designs A, B and C

**C (zoned knit)** is the right default for this market: fewest parts (Filipe 2015 counts ~20 components in a conventional bra, doi:10.1016/j.promfg.2015.07.968), tunable stiffness by yarn count/loop length on a single machine (Li et al. 2026, doi:10.3390/textiles6020039), and no mould tooling. Its stated risk — relaxation under wear and wash — is exactly the untested gap above, and I agree support may need added non-knit members at >1200 mL, which pushes toward a hybrid.

**B (sling + deep band)** solves the tipping/ride-up problem C alone does not, and its load path is mechanically closer to what hypertrophic-size wearers need (Coltman et al. 2019 ties pain to the >1200 mL group, doi:10.1097/prs.0000000000005319), but a deep band is warmer — a real cost in this climate.

**A (soft TPU frame)** gives the best shape control (Wang et al. 2019, doi:10.1177/0887302x19857474) but needs mould families per size or a heat-formable frame, and injection-moulding capacity is the least likely of the three to exist regionally at low cost. [EJ]

**My underwire-replacement ranking:** (1) zoned/engineered knit — best TRL/cost fit for regional manufacture; (2) moulded TPU soft frame — best shape performance, moderate cost/TRL, capex-dependent; (3) nitinol boning — best fatigue life and shape-memory recovery but highest cost and import dependence, unsuitable as a first-market default. [EJ] My recommended alternative: **B/C hybrid** — a seamless zoned knit sling and cup with a bonded (not sewn) flexible TPE strip only at the underbust root for shape retention, avoiding full moulded tooling while addressing C's relaxation risk.

## The five experiments I would run first

1. **Stress-relaxation/recovery bench test** of 3–4 candidate band/power-net knits through 20+ simulated hand-wash-and-sun-dry cycles. Cheapest, in-house. A retention below roughly 70–80% of initial tension [EJ] would eliminate that elastane content/construction before any garment is cut.
2. **Dry vs. damp friction coefficient** of band fabric candidates against a skin analogue. Cheap tribometer rig. Overturns the μ = 0.4 assumption and directly changes T_req and slip risk in the model.
3. **Pressure-film comparison** of a conventional wire vs. flat TPU frame vs. zoned-knit sling on volunteers spanning 700–3100 mL and 90–130 cm underbust. Moderate cost, needs local volunteers. Could reorder the A/B/C ranking directly.
4. **Hot-humid wear trial (30–35 °C, 70–80% RH, 4–8 h)** comparing spacer-knit cup to foam cup for subjective thermal comfort and sweat accumulation. Determines whether foam (cheaper, simpler process, Wu et al. 2018) is acceptable or whether spacer knit's permeability advantage (Yu et al. 2022) is necessary.
5. **Cyclic load-and-wash fatigue test** of the chosen band/sling structure at the ~15 N tension level derived above, run to a simulated 6 months of daily hand-wash wear. Most expensive and slowest. A failure here would force the hybrid toward added non-knit reinforcement, confirming or killing pure design C for the hypertrophic size range.

## Risks specific to the first market

Heat and UV from line-drying accelerate elastane degradation beyond machine-wash literature baselines. [EJ] Metal findings (hooks, wire tips) risk corrosion and nickel dermatitis under heavy sweating and should be replaced with plastic closures. Silicone grip tape and bonded seams may delaminate under repeated hand-wringing and heat; flatlock seams are already identified as the chafing fix of choice (doi:10.64848/wjst.1.1.2025.4-16) and should be preferred over bonding until delamination is tested. Auxetic warp-knit and TPU-moulding capacity are unlikely to exist regionally, creating import dependence and FX exposure. [EJ] With no fitting services, the band-adjustability and multi-row closure must do the fitting job that is normally done by a trained fitter (Greenbaum et al. 2003, doi:10.1016/s0007-1226(03)00122-x; White & Scurr 2012, doi:10.1080/00140139.2011.647096).

## What I am least sure about

Whether bench spacer/auxetic results generated on 100 mm hemispheres at sub-kilogram loads (Wang & Hu 2016) extrapolate to the curvature and mass of a 3100 mL breast — untested. [EJ] Whether any candidate power-net can hold the ~15 N tension derived above through six months of hand-washing in heat without exceeding comfortable stretch-to-fit — no data exists in the evidence map for breast volumes above ~900 mL. [EJ] How much wet-skin friction actually changes from the assumed μ = 0.4 in sustained tropical humidity. [EJ] And the real cost/TRL gap between TPU moulding, nitinol processing and flat-knit production in the specific target manufacturing region, which I have estimated from general industry experience rather than any cited source. [EJ]