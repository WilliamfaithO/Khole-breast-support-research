# Khole: breast support from first principles

Research and development for **Khole**, a new underwear brand: an everyday bra designed for plus-size and busty women, starting with lower-income women in African countries. This repository holds the evidence behind the design: where the weight goes, what presses on skin, which materials and structures could carry it more comfortably, and what wearers actually need.

**Status:** early research. One simple physical model, a literature map, six specialist reviews, a confidence assessment and a study plan. Nothing here has been tested on people yet. Start with `docs/confidence.md`, or, for non-technical readers, [`Plain-Language-Update.md`](Plain-Language-Update.md).

## What is in this repository

| Path | What it is |
|---|---|
| `Plain-Language-Update.md` | Running plain-language diary of what the team is doing and where things stand. Updated every working session. |
| `docs/HANDBOOK.md` | Rules and conventions for anyone working on the repository. Read before contributing. |
| `docs/index.html` | Interactive brief: load explorer with sliders, figure, evidence map, paper-access ledger, study plan. Open it in a browser, or serve it with GitHub Pages from `/docs`. |
| `docs/TLDR.md`, `docs/TLDR.pdf` | Two-page plain-language summary for non-technical readers. |
| `docs/confidence.md` | How far each conclusion can be trusted today, and what would raise it. |
| `docs/model.md` | The physics: equations, assumptions, checks against published measurements, limits. |
| `docs/design_directions.md` | Three candidate bra architectures, stated as hypotheses to test. |
| `docs/PAPERS_WANTED.md` | Papers we could not obtain, in priority order, with links and legitimate routes to get them. |
| `docs/user_needs_study.md` | Survey, interview and fit-lab protocol (not yet fielded). |
| `src/bra_model/` | The load-path model as a small Python package (no dependencies beyond the standard library). |
| `tests/test_model.py` | Checks that the model reproduces its reference numbers and balances loads. |
| `scripts/make_figure.py` | Rebuilds `figures/fig_load_path_model.png`. |
| `scripts/build_brief.py` | Rebuilds `docs/index.html` from the data files. |
| `scripts/build_tldr.py` | Rebuilds `docs/TLDR.pdf` from `docs/TLDR.md`. |
| `data/evidence_materials_map.csv` | 46 curated studies: component, finding, design implication, and how much of each paper was actually read. |
| `data/fulltext_findings.csv` | 235 findings extracted from the 23 documents read in full, each with a supporting quote that was machine-checked against the paper text. |
| `data/paper_access_status.csv` | Access status of the 72 key papers. |
| `data/crossref_all.csv` | Raw literature search records. |
| `data/confidence.json`, `data/headline_numbers.json` | Numbers behind the confidence table and the text of the brief. |
| `agents/specialist_briefs.md`, `agents/memos/` | Briefs and memos of the six specialist reviews (biomechanics, anatomy and skin, textile materials, garment and fit design, manufacturing and cost, social research). |

## Quick start

```bash
python -m pip install -r requirements.txt
python tests/test_model.py
python scripts/make_figure.py
python scripts/build_brief.py
python scripts/build_tldr.py
```

```python
import sys; sys.path.insert(0, "src")
from bra_model import load_path, DLF
r = load_path(volume_ml=1200, underbust_cm=105, dlf=DLF["running_high_support"], band_tension_n=6.0)
print(r.band_share, r.strap_pressure_kpa, r.band_pressure_kpa)
```

## How far to trust this

* 21 of 46 curated studies were read in full; the others rely on abstracts or titles and are marked as such.
* Published pressure and force measurements come from wearers at or below about 800 mL per side; the target wearer is above that. See `docs/confidence.md`.
* The model is quasi-static with four assumed body parameters (skin-fabric friction, rib-cage taper, shoulder radius, spinal moment arm). Its pressures are averages over the contact width; real pressure peaks at edges and wire ends.
* The two reference pressures on the figures (4.3 and 9 kPa) are orientation marks, not validated comfort limits for bras.
* Copyrighted papers are not redistributed here; see `data/paper_access_status.csv` for where to get them.
* Private and proprietary: see `LICENSE`.

## Roadmap

1. Evidence and first-principles model (this stage).
2. Measurements on wearers above 1200 mL per side, and the user-needs study in the first market.
3. Prototypes of the leading architecture.
4. Product requirements document, architecture and tech pack.

## Automated checks

Every push runs the model tests, rebuilds the figure, the interactive brief and the plain-language PDF, and warns if technical files changed without a new entry in `Plain-Language-Update.md` (see `.github/workflows/checks.yml`).

## Licence

Private and proprietary for now (see `LICENSE`). An open licence is planned so that others can use and contribute to the work. Before the repository is made public, see the checklist in `docs/HANDBOOK.md`, section 10.
