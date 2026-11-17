# Design directions

These are hypotheses from first-principles reasoning and the evidence map. None has been built or tested. Each names the load path so it can be modelled and measured.

## What the evidence asks for

1. Carry most of the weight on the band, and make the band wide enough that its pressure stays low. A 0.6 cm wire channel carries about 8 times the pressure of a 5 cm band at the same tension.
2. Keep the band tight enough to grip. Below the required tension the load transfers to the shoulders (1.4 to 6.3 kPa in the reference case).
3. Replace the underwire's job rather than delete it. In one finite-element and fitting study the wire-free bra shaped the breast about three-fifths as much as the wired one (Sun et al. 2019); a wire cut vertical breast motion by 7-16% and discomfort by 38% in C-cup wearers (Chen et al. 2021).
4. Use wide, vertical straps (about 4.5 cm at the shoulder; Coltman et al. 2015).
5. Lift and hold the breast close to the chest: this is the only way a garment reduces the forward torque on the spine.
6. Unload the skin of the upper and outer breast, which gravity stretches by 14-75% without support (Sanchez et al. 2017).
7. Control motion, do not eliminate it. Simulated zero breast motion raised lumbar loading by 7% in one participant (Mills et al. 2025), and an everyday bra already removes most vertical travel.
8. Tolerate sizing error. 80-93% of women in two cohorts wore the wrong size (Wood et al. 2008; Spencer & Briffa 2013).

## Three candidate architectures

### A. Soft frame
A flat, wide (15-25 mm) flexible frame moulded or printed in a thermoplastic elastomer, shaped to the breast root, and encapsulated in spacer fabric. It does the wire's job of anchoring the cup to the band, but spreads the same line load over several times the width.
* Load path: cup -> frame -> band -> rib cage.
* Evidence: shape-matched printed wires lowered pressure (Wang et al. 2019, abstract); breast motion falls with frame stiffness with diminishing returns (Chen et al. 2026, abstract).
* Main risk: one frame shape per size will not match every breast root; needs a small family of shapes or a heat-formable frame.
* First test: pressure film under a conventional wire versus a flat frame on the same wearer.

### B. Sling and longline band
No frame. An internal sling of low-stretch fabric runs under and around the outside of each breast and anchors into a deep band (6-10 cm) with graded stiffness, firm at the top edge and softer below. The sling carries the weight in tension, the deep band spreads it and resists tipping.
* Load path: breast -> sling (tension) -> band top edge -> rib cage; wide straps steady the top of the cup.
* Evidence: wider contact lowers pressure; side support addresses the outer-breast skin strain seen above 34D (Sanchez et al. 2017).
* Main risk: a deep band can roll or fold on a soft underbust and is warmer; needs breathable knit and anti-roll structure.
* First test: band roll and ride-up over a day of wear in three band depths.

### C. One-piece zoned knit
A seamless or fully fashioned knit with stiff zones (band, sling lines, strap paths) and soft zones (cup apex, wings), with a spacer-knit lower cup. Fewest parts and sewing operations, so the best prospect for low cost at scale.
* Load path: as B, but built into the fabric structure.
* Evidence: yarn count and loop length control knit stiffness and pressure (Li et al. 2026); one-step knitted spacer cups matched a foam cup on pressure (0.6-2.1 kPa) with lower air resistance (Yu et al. 2022); auxetic spacer knits form over a dome with about one-thirtieth of the energy of ordinary spacer fabric (Wang & Hu 2016).
* Main risk: knit elastics relax with wear and washing; compression in a seamless sports bra dropped measurably after five minutes of running (Gorea et al. 2020, abstract). Support for 1200 mL and above may need added non-knit members.
* First test: stress relaxation of candidate band knits over eight hours at working stretch.

## Reviewers' recommendation: a hybrid (judgement, untested)

All six specialist reviews recommended combining the candidates rather than choosing one: B's deep band and sling for the load path and for resistance to tipping, C's zoned-knit construction to keep parts and sewing down, and a short semi-rigid insert under the lower cup, a scaled-down version of A, only in the largest sizes where a knit alone may not hold. This is professional judgement over the evidence map, not a tested result. See `agents/memos/` and `docs/confidence.md`.

## Measurements that would settle most of the open questions

1. Strap tension with an inline load cell while standing and walking, in a tight and a loose band: gives real load sharing.
2. Skin-fabric friction for candidate band fabrics, dry and damp.
3. Underbust geometry (taper and soft-tissue depth) from tape and calliper or phone scans in the target size range.
4. Pressure under band, strap crest and frame ends with thin-film sensors.
