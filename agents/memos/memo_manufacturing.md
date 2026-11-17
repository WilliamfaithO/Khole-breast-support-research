# Specialist review: Manufacturing & cost

*Single-pass expert review over the team's evidence base, run without literature search tools. Statements tagged [EJ] are unsourced expert judgement and have not been checked against the literature. DOIs cite studies in `data/evidence_materials_map.csv`.*

## Verdict in three sentences

The team's physics is sound for comparing designs but is silent on the two variables that actually set first-market cost and reach — part count/tooling and wash-and-heat durability of elastics — and these, not pressure kPa, will decide whether the product is buildable at a low price in-region. Of the three architectures, C (one-piece zoned knit) is the only one with a plausible low-cost, low-MOQ, regionally manufacturable path, but its own risk note (knit relaxation above 1200 mL) is understated and needs a structural fix, not a bigger-is-better fabric swap. A hybrid of C with a small family of printed/heat-formable inserts (borrowed from A) only in the highest-volume tiers is the better bet, and sizing should be driven by band circumference and stretch tolerance, not cup letter, because the evidence says band fit is achievable and cup fit is not.

## What the team has right

- The load-path framing (band vs. straps) and the decision to make band tension a design input rather than a derived quantity match how real bands are built: 15–25% pre-stretch (doi:10.1016/j.cad.2019.04.006) and 12–28% stretch-to-fit on knit spacer bands (doi:10.1016/j.matdes.2022.110825).
- Flagging that 80–93% of women wear the wrong size (doi:10.1186/1746-1340-16-1, doi:10.1186/2045-709x-21-20) as a design constraint, not a fitting-service problem, is exactly right for a market with "little access to fitting services." This is the single most cost-relevant fact in the whole evidence map: it argues against a fine cup-letter SKU grid before any manufacturing analysis is done.
- Naming wide straps (~4.5 cm, doi:10.1186/s40798-015-0014-z) and a wide band as pressure levers is correct and cheap to implement — width costs fractions of a cent more fabric, not new tooling.
- Design C's own risk note — that knit elastics relax and may need non-knit members above 1200 mL — is the correct instinct; it just needs to be acted on, not filed.

## What the team has wrong or is missing (ranked, most important first)

1. **No cost/tooling model at all.** Filipe et al. (doi:10.1016/j.promfg.2015.07.968) report a standard unpadded bra has twelve fabric pieces, two wires, two straps, two rings, two slides, elastics and an eye-and-hook tape — roughly twenty components before any padding or moulding. Every architecture proposal should state how many fewer operations it removes from that baseline; none currently does.
2. **No wash/heat durability term.** Hand-washing and line-drying in a hot climate stresses elastic recovery repeatedly; stress relaxation of tubular elastics is a known effect (doi:10.1177/004051750307300312) and measured creep after even 5 minutes of dynamic load has been shown in a seamless knit (doi:10.1080/17543266.2020.1740948). A band that meets T_req on day one but not after forty hand-washes is a field failure the model cannot currently predict.
3. **Sizing strategy not yet separated from pattern/mould SKU count.** Sewwandi (doi:10.31705/ters2025.4) found only 8% cup-size match but 69% band-size match by self-measurement, which is strong evidence for banding by underbust circumference with stretch-graded cup zones rather than discrete cup letters — this directly reduces mould/pattern SKUs, which the team hasn't connected to their fit discussion.
4. **Moulded-foam route not evaluated as an alternative or baseline.** Foam cups are moulded on heated aluminium tooling at 180–210°C for 60–180 s (doi:10.3390/polym10050472); that is a per-shape capital tool, multiplying with every size/cup combination — the opposite of what a wide plus-size range needs. The team should state this explicitly as the route to avoid at launch.
5. **No moment-balance / band-depth-vs-fabric-cost tradeoff**, already flagged as a limitation in the model doc but not connected to Design B's deep band, which costs more fabric and sewing time per unit than a narrow one — a cost, not just a comfort, variable.

## Corrections or additions to the model

- Add a wash-cycle term: T(t, n) = T₀ · f(n), where n is hand-wash cycles and f is an empirically fitted decay (no source gives this number for bra elastics; treat 5–20% tension loss per 10 washes as a planning range to be measured, not assumed) [EJ].
- Add mu as a climate-dependent variable, not a constant 0.4: sweat and hand-wash residue can move skin-fabric friction in either direction; I would plan for mu = 0.25–0.5 rather than a point value in hot, humid conditions until measured [EJ].
- Add a tooling-cost proxy alongside pressure: number of distinct mould/frame/knit-program shapes required by the sizing grid. This is the manufacturing-side analogue of the physics model and currently has no term at all.
- For Design A, add a frame-count variable to the model's parameter table: one frame shape serves a cluster of underbust+volume combinations only if breast-root taper varies less within a band size than across it — untested, needs the geometry survey below.

## Verdict on designs A, B and C (and a better alternative)

**A (soft frame):** moderate tooling burden (one mould or print file per frame shape, reusable), low part count if the frame replaces wire+channel, but needs a shape family or heat-formable material to avoid a mismatch risk the team already names. Good labour profile; moulding/printing capex sits above cut-and-sew but below multi-cavity foam tooling. Sustainability: thermoplastic elastomer frames complicate end-of-life separation from fabric [EJ].

**B (sling + deep band):** lowest tooling burden (pure cut-and-sew, no mould), but highest labour content — more panels, more seams, more size grading of the sling geometry itself — which fights the "low retail price at scale" goal directly. Deep band also raises heat/moisture complaints in the target climate, a risk the design doc itself flags.

**C (one-piece zoned knit):** best fit to low-MOQ, regional manufacture — tooling is a knitting program, not a mould, and reprogramming zones costs little once a flatbed/circular machine is installed (doi:10.3390/textiles6020039 shows zone stiffness is tunable by yarn count and loop length on one machine). Main capital barrier is the knitting machine itself, a one-time, size-independent cost, unlike per-shape foam tooling. Fewest sewing operations, directly attacking the twenty-part baseline (doi:10.1016/j.promfg.2015.07.968).

**Better alternative:** build on C but insert a small (2–3 shape) family of heat-formable or printed structural ribs (A's frame, scaled down) only into the top one or two band-size/volume tiers, where Yu et al.'s spacer-knit evidence (doi:10.1016/j.matdes.2022.110825) was never tested above 75C/D and the team's own risk note anticipates failure. This keeps tooling low everywhere except where physics says the knit alone won't hold, rather than designing the whole range around the worst case.

## The five experiments I would run first (cheapest first)

1. **Underbust taper and soft-tissue depth survey** (tape + calliper, or phone scan) across the target band range, no equipment cost. Tests whether one frame/knit-zone shape per band size is defensible; if taper varies as much within a band size as across sizes, the sizing strategy collapses and must add a second axis (depth), not just band+stretch.
2. **Skin–fabric friction, dry and damp**, on 2–3 candidate band knits, bench rig only. If mu drops materially with sweat, the band's grip assumption needs revision and Design B's deep band becomes more, not less, attractive.
3. **Band/strap elastic stress relaxation over 8 hours and after repeated hand-wash/line-dry cycles** (docs' own first test for C, extended). If tension loss exceeds roughly 20% [EJ], the sizing strategy needs a mechanical adjustment feature (multiple hook rows, not just stretch) rather than relying on fabric recovery alone.
4. **Thin-film pressure under band, strap crest and frame ends**, wired vs. flat-frame, on 3–5 volunteers across 700–3100 mL. If the flat frame doesn't recover the 7–16% motion reduction a wire gives (doi:10.1088/1742-6596/1790/1/012031), Design A needs restiffening before tooling commitment.
5. **Inline strap load cell, tight vs. loose band, standing and walking**, 3–5 volunteers. This is the most instrumented and most informative: it replaces the model's assumed band-share input with data and would directly tell the team whether 80–85% band share (an industry claim, not a measurement, per doi:10.1016/j.promfg.2015.07.968) holds at plus-size volumes.

## Risks specific to the first market

Hand-washing and line-drying in heat will likely degrade elastic recovery faster than lab data from temperate-climate studies suggests, and no source here quantifies this for bra elastics — plan for a safety margin, not a point estimate [EJ]. Near-universal mis-fit (doi:10.1186/1746-1340-16-1, doi:10.1186/2045-709x-21-20) will be worse, not better, with "little access to fitting services," making a forgiving two-axis (band + stretch) sizing scheme a necessity, not a nicety. Foam-cup moulding's 180–210°C process (doi:10.3390/polym10050472) assumes reliable electricity and a maintained heated-aluminium tool per shape — a poor match for "local or regional manufacture desirable" on tight budgets; favour routes whose tooling is a reusable machine program (C) over per-shape moulds. Twelve-plus-piece construction (doi:10.1016/j.promfg.2015.07.968) multiplies sewing labour cost in exactly the segment where retail price must stay low; every seam removed by C is a real saving, every one added by B is a real cost.

## What I am least sure about

Whether 700–3100 mL breasts need band tension and width to scale faster than linearly with volume is explicitly an open question in the model doc, and I have no data to resolve it either. I'm also unsure which direction sweat moves skin-fabric friction in practice — hydration often raises friction while surfactant residue from hand-washing may lower it — so my mu range is a guess, not a measurement [EJ]. Finally, I have no cost figures for flatbed/circular knitting machine capex relative to cut-and-sew sewing-line capex in the target manufacturing regions, so my "C is cheaper at scale" claim is a directional judgement, not a priced comparison [EJ].