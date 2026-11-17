# Contributor handbook

For anyone working on this repository, person or AI assistant. Read it before changing anything. It exists so that quality does not depend on who, or what, is doing the work.

## 1. The project in one paragraph

Khole is designing an everyday bra for plus-size women: breast volume above 700 mL per side, with measured cases up to about 3100 mL per breast. The complaints to solve are underwires digging in, bands digging in or riding up, breasts not held comfortably, and shoulder pain. The first market is lower-income women in African countries, which means heat, humidity, hand washing, tight budgets and little access to fitting services. A global market follows. Low price at scale matters, but performance comes first. The goal is an evidence-based design, then a product requirements document, an architecture and a tech pack.

## 2. Evidence rules (non-negotiable)

1. **Cite only what you have read.** Every study in `data/evidence_materials_map.csv` records how much was read: `full text`, `abstract` or `title`. Never upgrade that label without reading the paper.
2. **Every number traces to a source or is marked assumed.** Assumed values are listed in `docs/model.md` and in the docstring of `src/bra_model/model.py`.
3. **Extracted findings carry a verbatim supporting quote** (`data/fulltext_findings.csv`), checked by machine against the paper text. A finding whose quote cannot be found in the text is dropped, not kept.
4. **Unsourced professional judgement is welcome but tagged `[EJ]`**, and never presented as a finding.
5. **Legitimate access only.** Open-access copies, author manuscripts in university repositories, copies sent by authors, library or Research4Life access. No shadow libraries or paywall workarounds. Never commit third-party PDFs.
6. **Corrections are recorded, not hidden.** When a claim turns out to be wrong, fix it and say so in `CHANGELOG.md`.
7. **No health claims.** Pain relief is a study hypothesis, not a product promise.
8. **No personal data in the repository.** Participant measurements, photographs and contact details never go into git, even anonymised, until there is an ethics-approved data plan.

## 3. Model conventions

* Breast mass-density 945 kg/m³ (Sanchez et al. 2016; 935 ± 35 in Norris et al. 2022).
* Dynamic load factors 1.0 standing, 1.49 running in a high-support bra, 2.51 in a low-support bra (ratios of McGhee et al. 2013 group means, abstract only).
* Skin pressure of a tensioned strip p = T / (R·w). Band tension is an input, not derived.
* Assumed and still unmeasured: skin-fabric friction 0.4, rib-cage taper 8°, shoulder radius 5 cm, strap angle 10°, spinal moment arm 0.20 m.
* Reference case: 1200 mL per side, underbust 105 cm.
* Pressures are mean values over the contact width. Compare designs with them; do not treat 2, 4.3 or 9 kPa as pass marks.
* Change a constant only with a cited source, update `tests/test_model.py` to match, and log it in `CHANGELOG.md`.

## 4. Repository map and rebuilding

See the table in `README.md`. To rebuild everything after a change:

```bash
python -m pip install -r requirements.txt
python tests/test_model.py
python scripts/make_figure.py
python scripts/build_brief.py
python scripts/build_tldr.py
```

`docs/index.html` contains a JavaScript copy of the model. If you change `src/bra_model/model.py`, change the script in `scripts/build_brief.py` to match, and check that both give the same numbers for the same inputs.

## 5. Writing for two audiences

| | Technical documents | `Plain-Language-Update.md`, `docs/TLDR.md` |
|---|---|---|
| Reader | engineers, scientists, designers | anyone |
| Units | SI, with uncertainty | everyday comparisons (a bag of sugar, a stiletto heel) |
| Citations | author, year and DOI | not needed; say "research shows" only if a cited study does |
| Uncertainty | ranges and stated assumptions | say plainly how sure we are |
| Length | as needed | one screen per update; the TLDR fits on two pages |

Plain-language rules: short sentences; no jargon or acronyms; round numbers; say what was *done* and what was *learned* separately; never overstate.

## 6. End-of-session checklist

1. Add a dated entry at the top of `Plain-Language-Update.md` (what we did, what we learned, what is next, what we need) and update its "Where we are now" paragraph and "Last updated" date.
2. Add a technical entry to `CHANGELOG.md`.
3. If numbers changed, update `data/headline_numbers.json`, then rebuild (section 4) and run the tests.
4. If confidence changed, update `data/confidence.json` and `docs/confidence.md`.
5. Check that no secrets, personal data or third-party PDFs are staged.
6. Commit with a message that says what changed and why.

## 7. Open questions, in priority order

1. Real load sharing between band and straps (inline strap load cell, tight and loose band).
2. Skin-fabric friction, dry and damp. The specialist reviews disagree on whether damp skin grips more or less.
3. Underbust shape and soft-tissue depth in the target sizes.
4. Pressure under band, strap crest and frame ends on wearers above 1200 mL.
5. A moment balance in the model (band tipping and riding up), the reviewers' top criticism.
6. Elastic stress relaxation with heat, humidity and hand washing.
7. What wearers in the first market need: the study in `docs/user_needs_study.md`, adapted for low internet access.

## 8. Decisions so far

| Date | Decision |
|---|---|
| 2026-11-15 | Product is an everyday (daily-wear) bra; plus sizes first. |
| 2026-11-17 | First market: lower-income women in African countries; global later. |
| 2026-11-17 | Repository private for now; an open licence (MIT or Apache-2.0) is planned. See `README.md`. |
| 2026-11-17 | Paper access by legitimate routes only. |
| 2026-11-17 | First prototype direction: the reviewers' hybrid (deep band and sling, zoned knit, small insert only in the largest sizes). Judgement, untested. |

## 9. Known pitfalls

* The Crossref API rate-limits bursts (HTTP 429). Pace requests about one per second or two and back off.
* Several publisher and repository sites refuse automated downloads but work in a browser. Record those as "free to download in a browser" in `data/paper_access_status.csv`.
* PDF text extraction breaks quotes across line numbers and hyphenation; strip line numbers before checking quotes. Non-English papers verify only partly; say so.
* Most of the literature measured B to DD cups. When a number comes from a smaller wearer, say so next to the number.

## 10. Before making the repository public

1. **Patents first.** Publishing a design counts as public disclosure. In most countries, including the African regional patent systems and Europe, anything already disclosed can no longer be patented; the United States allows a one-year grace period. Decide whether any design will be patented, and file first, before going public.
2. **Choose the licence.** A common split is Apache-2.0 for the code (it includes an explicit patent licence from contributors) and CC BY 4.0 for documents, figures and data. MIT is simpler but has no patent clause. Get legal advice if a patent is planned.
3. **Review quotations.** `data/fulltext_findings.csv` contains short verbatim quotes from published papers, kept to verify the extracted findings. Decide whether to keep them in a public release or replace them with page references.
4. **Check for personal or commercial information**: participant data, supplier prices, unreleased brand material.
5. **Update `LICENSE`, `README.md` and the copyright holder** (the person or the company).
