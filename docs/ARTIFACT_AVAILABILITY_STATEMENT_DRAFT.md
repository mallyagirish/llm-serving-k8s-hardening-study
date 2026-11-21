# DRAFT — Artifact Availability Statement

> **DRAFT, prepared 2026-11-17 for author review. Not yet part of the
> manuscript.** Bracketed items (`[like this]`) are placeholders to fill in
> at submission time. Every artifact named below exists in this repository
> today; no archive or DOI is claimed yet.

## Statement (for the manuscript)

The artifacts supporting this study are publicly available in the project
repository at https://github.com/mallyagirish/llm-serving-k8s-hardening-study
under the Apache License 2.0. The repository contains the complete corpus
snapshot used in the analysis (202 configuration bundles rendered or copied
from 27 pinned public sources, collected on 28 October 2026 and recorded
with per-source version pins in `corpus/SOURCES.lock.json`), the 28-rule
catalog (`rules/catalog.json`, with definitions in
`docs/PHASE1_RULES_AND_CORPUS.md`), the eligibility record for all 202
inputs (`corpus/eligibility_review.csv`, identical copy at
`results/bundle_eligibility_review.csv`), the frozen reference labels
(`results/labels/reference_labels_author_validated_v2.csv`; 2,940
bundle–rule rows with a SHA-256 sidecar, plus the adjudication history in
`results/labels/author_adjudication_history.csv`), and the full analysis
pipeline (corpus validation, scanner, inventory, and evaluation scripts in
`scripts/`, with unit tests in `tests/` and a continuous-integration
workflow that regenerates the evaluation outputs). The labeling protocol
is documented in `docs/LABELING_GUIDE.md` and the label provenance in
`docs/REFERENCE_LABEL_VALIDATION.md`. Upon acceptance, a frozen snapshot
of the repository (release `[release tag]`) will be archived at
`[archive, e.g., Zenodo]` and the persistent identifier cited here:
`[DOI to be inserted]`. Until then, the version of record is the
repository at commit `[commit hash]`.

Two scope notes. First, the large upstream chart clones under
`corpus/charts/` are not committed; the corpus is recreated exactly from
the lockfile with `scripts/fetch_and_render.sh`. The configuration bundles
themselves are third-party public artifacts and remain under their
respective upstream licenses; the Apache License 2.0 covers this study's
own code, labels, and documentation. Second, the reference labels were
produced by an AI-assisted first pass and validated by the author for all
2,940 entries (single-author validation; no independent second annotation
was performed), as recorded in `docs/REFERENCE_LABEL_VALIDATION.md`.

## Artifact inventory (for the submission form, if asked)

| Artifact | Location in repository |
|---|---|
| Corpus snapshot (202 bundles) | `corpus/rendered/`, `corpus/manifests/` |
| Source pins + collection record | `corpus/SOURCES.lock.json` (27 sources, 2026-10-28) |
| Parse exceptions (7 inputs) | `corpus/parse_exceptions.json` |
| Eligibility decisions (202 rows) | `corpus/eligibility_review.csv` (= `results/bundle_eligibility_review.csv`) |
| Rule catalog (28 rules) | `rules/catalog.json`; `docs/PHASE1_RULES_AND_CORPUS.md` |
| Frozen reference labels v2 | `results/labels/reference_labels_author_validated_v2.csv` (+ `.meta.json` SHA-256 sidecar) |
| Adjudication history | `results/labels/author_adjudication_history.csv` |
| Label provenance | `docs/REFERENCE_LABEL_VALIDATION.md` |
| Labeling guide (v0.5, incl. RES-02 amendment) | `docs/LABELING_GUIDE.md`; `docs/RES02_RAY_SERVE_DECISION.md` |
| Scanner / evaluation pipeline | `scripts/` (`validate_corpus.py`, `scan_candidates.py`, `build_workload_inventory.py`, `evaluate_scanner.py`, `cluster_bootstrap.py`) |
| Corpus fetch/render scripts | `scripts/fetch_and_render.sh`, `scripts/render_all.sh` |
| Tests | `tests/` |
| License | `LICENSE` (Apache License 2.0) |

## Placeholders to resolve at submission

- `[release tag]` — tag the submission snapshot before archiving.
- `[archive, e.g., Zenodo]` — pick the archive (Zenodo matches study 1's
  replication-package practice) and mint the DOI after acceptance, or at
  submission if the venue requires it.
- `[DOI to be inserted]` — from the archive record.
- `[commit hash]` — the frozen commit the archived release is cut from.
