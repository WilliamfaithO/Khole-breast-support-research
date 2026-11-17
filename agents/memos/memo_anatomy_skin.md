# Specialist review: Anatomy & skin

*Single-pass expert review over the team's evidence base, run without literature search tools. Statements tagged [EJ] are unsourced expert judgement and have not been checked against the literature. DOIs cite studies in `data/evidence_materials_map.csv`.*

## Verdict in three sentences

The load-path physics is sound and the three architectures are reasonable engineering responses to it, but the model and the designs are silent on the biology that will actually decide whether this garment is worn, washed, and tolerated daily in a hot, humid, cash-constrained market: skin disease risk at skin-on-skin contact zones, lymphatic/venous drainage near the axilla and lateral band, and the fact that breast volume, ptosis grade and tissue composition are not fixed but shift with BMI, age, menopause, pregnancy/lactation and the menstrual cycle. None of the candidates yet treats the inframammary fold and breast root as the anatomical anchor they are, nor builds in the adjustability that fluctuating volume and near-universal sizing error demand. Get the dermatology and the fold geometry right and any of the three load paths can work; get them wrong and a biomechanically elegant bra will still cause rashes, numbness, or get abandoned in month two.

## What the team has right

- Routing most load through a wide band rather than narrow wires/straps matches skin and ligament biomechanics: Cooper's ligaments are not designed for sustained tensile load, and the inframammary fold region has deeper fascial anchoring that tolerates distributed pressure better [EJ].
- Wide (~4.5 cm), vertical straps are correctly prioritised (doi:10.1186/s40798-015-0014-z).
- "Controlled motion, not zero motion" is biologically right — rigid immobilisation fights normal gait mechanics (doi:10.1002/ejsc.12290).
- Designing for sizing error rather than assuming correct fit is essential given near-universal mis-sizing (doi:10.1186/1746-1340-16-1; doi:10.1186/2045-709x-21-20; doi:10.31705/ters2025.4).
- Treating the wire as a function (shape/lift) to be replaced, not merely deleted, is correct (doi:10.1016/j.cad.2019.04.006; doi:10.1088/1742-6596/1790/1/012031).
- Sizing to volume up to ~3100 mL/side is the right range (doi:10.1016/j.jshs.2019.05.003).

## What the team has wrong or is missing (ranked)

1. **No dermatological treatment at all.** Sustained skin-on-skin apposition under a 700–3100 mL breast, in a hot/humid climate, with infrequent laundering and garment changes dictated by cost, is a classic substrate for intertrigo, candidal maceration and friction dermatitis at the inframammary fold and lateral chest wall. This is arguably the dominant daily-wear failure mode for this population and is absent from the model and all three designs [EJ].
2. **No lymphatic/venous consideration.** The band and lateral "wing" of designs B and C can sit across or near the axillary tail of breast tissue and the path of lymphatic drainage toward the axillary nodes. Sustained circumferential pressure there, for many hours, is a different risk than skin pressure on the sternum — it is drainage impairment, not just discomfort, and neither occurs in any cited study [EJ].
3. **No treatment of volume and shape instability over time.** Breast volume varies with the menstrual cycle, pregnancy/lactation, weight change and menopause; tissue composition shifts from glandular to fatty with age, changing both density assumptions and ptosis behaviour. A garment sized once will drift out of fit faster in this population than in a stable-weight, young cohort — compounding the sizing-error problem the team already flags. No data in the evidence set quantifies this for the target group.
4. **Ptosis grade and breast-root/IMF geometry are not design inputs.** The model's R is a single circumference; it does not distinguish a high, firm root from a low, pendulous one, yet these need different sling/frame geometry (where the "floor" of support sits relative to the fold). This is the single biggest anatomical gap between the model and the real target anatomy [EJ].
5. **Nerve compression is treated only as a pressure number, not a mechanism.** Strap grooving over the trapezius can irritate the supraclavicular nerve; load into the costoclavicular space (between clavicle and first rib) can contribute to thoracic-outlet-type symptoms under heavy straps — a tingling/numbness complaint distinct from simple ache, worth separate user-reporting categories [EJ].
6. **The fit→pain link is weaker than implied.** doi:10.1186/1746-1340-16-1 found essentially no correlation between bra fit and pain in young women; doi:10.1186/2045-709x-21-20 found a moderate breast-size–pain correlation in post-menopausal women. The team should state plainly that better fit reduces torque and fatigue, but there is no good evidence it cures cyclical/hormonal mastalgia.
7. **The "bras prevent sagging" claim should be named as folklore.** No study in the evidence map tests long-term ptosis prevention by garments; it should not appear in marketing or design rationale.

## Corrections or additions to the model

- **Lateral/axillary pressure ceiling.** Add a constraint that band/wing contact stops at least ~3–5 cm below the axillary fold and anterior to mid-axillary line to avoid loading the axillary tail and lymphatic channel [EJ]; no cited study gives a number, so treat as a geometric constraint, not a pressure threshold, until measured.
- **Time-dependent band tension.** T(t) should decay from stress relaxation of fabric and tissue creep (doi:10.1016/j.apergo.2019.103012 analogue not applicable; use doi:10.1080/17543266.2020.1740948-equivalent evidence: doi:10.1080/17543266.2020.1740948 shows compression falling after 5 min running). Specify initial pre-tension at the *end-of-day* target, not the morning value; add a relaxation margin of +20–40% initial overtension [EJ].
- **Wet friction.** μ should be modelled as μ_dry ≈ 0.4 (assumed) and μ_wet in range 0.2–0.6 depending on fabric finish [EJ] — sweat can either lubricate or increase tack; measure, don't assume one value for a hot climate.
- **Volume fluctuation term.** Add V = V_baseline·(1 ± 0.05–0.15) across the cycle and up to +20–40% in lactation [EJ], translating into a required band adjustment range of at least ±4–6 cm via multi-row hooks, consistent with Sewwandi's finding that band fit is far more reliably achieved than cup fit (doi:10.31705/ters2025.4).
- **Skin-strain unloading target.** Using doi:10.1016/j.clinbiomech.2017.10.005 (onset of skin resistance ≈30% strain, failure ≈60%), add a design target: garment tension should keep upper/lateral breast skin strain below ~30% of its unsupported value, especially above 34D cup where strain shifts laterally.

## Verdict on designs A, B and C

**A (soft frame):** Anatomically closest to the wire's proven function, but frame ends are exactly where lateral/axillary lymphatic risk concentrates; needs radiused, fabric-buried ends and a shape family tied to ptosis grade, not just band size [EJ]. Viable but needs the geometry work in point 4 above before prototyping.

**B (sling + longline band):** Best match to dermatological and lymphatic concerns if the band stays clear of the axilla, but a 6–10 cm band is also the largest heat/moisture-trapping surface — in this climate that is a real liability unless heavily meshed and quick-drying [EJ].

**C (zoned knit):** Best fit for low-cost, local/regional manufacture and lowest part count (cf. the ~20-part construction in doi:10.1016/j.promfg.2015.07.968), but stress relaxation (doi:10.3390/textiles6020039; doi:10.1080/17543266.2020.1740948) is a real risk above ~1200 mL without added non-knit reinforcement.

**Better alternative:** a hybrid — B's deep, axilla-clearing band and tension sling, built in C's zoned-knit construction to hold part count down, with a short A-type semi-rigid arc (not a full wire) only under the lower cup, sized by *both* band and a coarse ptosis grade rather than cup letter. This directly targets the Filipe finding that high centre-front/gore correlates with better rated support (doi:10.1016/j.promfg.2015.07.968) without the full twelve-piece wired construction.

## The five experiments I would run first

1. **Wet vs dry friction of candidate band/sling fabrics against a skin surrogate** (bench test, cheapest). Measures μ under sweat. If μ_wet drops below ~0.25, band tension requirements in the model rise sharply and band width must increase.
2. **Skin microclimate under the IMF over 8 h wear** (humidity/temperature logger under prototype band in heat-chamber or field). Measures maceration risk directly. If humidity stays above a sustained threshold [EJ], mandates mesh zoning over any solid band/frame.
3. **Field anthropometry: underbust taper, soft-tissue depth, and ptosis grade on ≥50 target women** across BMI/age. Measures the real distribution the model assumes. If ptosis grades cluster differently than assumed, the frame/sling shape family changes.
4. **Band tension relaxation over 8 h wear with thin-film sensors.** Measures how much pre-tension is lost to creep. If loss exceeds ~30%, the "band share" design target needs a higher initial overtension or periodic re-tensioning (adjustable hooks).
5. **Pressure mapping at the axilla/lateral band edge during arm abduction.** Measures the lymphatic/nerve risk flagged above directly. A pressure spike or persistent occlusion-range reading there would force redesign of the wing geometry regardless of how well the band performs elsewhere.

## Risks specific to the first market

- Hand-washing plus sun-drying degrades elastane faster than machine care; UV and repeated manual wringing accelerate loss of recovery in exactly the band/sling elements the model depends on [EJ].
- Limited ability to buy multiple bras means the same garment is worn more days between washes — raising maceration/intertrigo risk beyond what any single-day lab trial would show [EJ].
- Fitting-service scarcity amplifies known mis-sizing (doi:10.1186/1746-1340-16-1; doi:10.1186/2045-709x-21-20; doi:10.31705/ters2025.4); band-first sizing with coarse cup steps is the right response, since band match rates are already much higher than cup match rates.
- Heavy foam cups require ovens/moulds (doi:10.3390/polym10050472) that may not exist at local-manufacture scale; spacer-knit cups are a better fit for the stated manufacturing goal.
- High-elastane powernet (doi:10.1016/j.promfg.2015.07.968) may not be locally sourced in all target countries, creating a supply dependency that undercuts the "local manufacture" goal [EJ].

## What I am least sure about

- Whether sustained band/wing pressure near the axilla meaningfully impairs lymphatic drainage over a full day of real wear — no cited study measures this for a bra, and the capillary-closing/backpack thresholds the model already flags as unvalidated are the only numbers available.
- The actual magnitude of cyclical and pregnancy-related volume change in this specific population — I gave ranges from general clinical experience [EJ], not from the evidence set.
- How fast candidate elastics will actually relax under local water hardness, detergent, and sun-drying conditions — untested.
- The true distribution of ptosis grade in a >700 mL/side, 90–130 cm underbust African cohort — unknown; this is the single biggest anatomical unknown driving frame/sling shape decisions.