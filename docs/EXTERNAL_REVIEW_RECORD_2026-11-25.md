# External review record — §8 item 6 dated record

**Date of this record:** 2026-11-25.
**Purpose:** Section 8, item 6 of `docs/MANUSCRIPT_DRAFT.md` requires, before
submission, a dated record documenting the external review's evidence access,
procedure, identified disagreements, and resolutions. This document is that
record. It is built only from artifacts committed in this repository (the
manuscript, `docs/EXTERNAL_REVIEW_PROVENANCE.md`, `docs/PUBLICATION_AUDIT_01.md`
through `docs/PUBLICATION_AUDIT_06.md`, the frozen-label sidecar, the author
adjudication history, and git history). Where the repository does not document
a fact, this record says so explicitly rather than reconstructing it.

## 1. The reference labels under review

- Initial bundle–rule classifications were generated with AI assistance; the
  author then human-validated all 2,940 entries (105 primary bundles × 28
  rules). The labels are described throughout the manuscript as
  **AI-assisted, author-validated reference labels**.
- Frozen v2 set: `results/labels/reference_labels_author_validated_v2.csv`,
  frozen 2026-11-11 (sidecar `reference_labels_author_validated_v2.csv.meta.json`),
  SHA-256 `c7eeb2ea5f62d3e01724137de30ea6cbe769ba66d936e4a437155def7410aebe`;
  counts PRESENT 647 / ABSENT 738 / U 697 / NA 858. v2 is v1 plus exactly one
  author-confirmed change (LLM-RES-02, NA → PRESENT, under the labeling-guide
  v0.5 Ray Serve amendment).

## 2. The external review, as reported

- The author reports that, following author validation, a second reviewer
  examined **all 2,940 existing bundle–rule labels and the labeling
  methodology** (external full-matrix review, November 2026). This was first
  documented in the repository on 2026-11-12 (commit `fb0d732`, "Document
  full-matrix external review of 2940 reference labels") and is recorded in
  `docs/EXTERNAL_REVIEW_PROVENANCE.md`.
- The review validated existing labels. It was **not** a blind, independently
  generated second annotation matrix, and it is recorded as **author-reported**,
  not as independent annotation. **No inter-rater reliability statistic or
  reviewer-agreement rate is claimed anywhere in the manuscript, and none may
  be inferred from this record.**
- Reviewer identity and authorization (author-confirmed, 2026-11-19): the
  review and the publication-audit series below were performed by a ChatGPT
  agent that the author authorized to commit directly to this repository's
  publication branch. **Verification limit:** all publication-branch commits
  carry the author's own git identity (`Girish P Mallya
  <girishm60@gmail.com>`); the repository's metadata does not independently
  identify the reviewing agent. The attribution above rests on the author's
  confirmation, not on commit metadata.

## 3. Documented procedure: the publication-audit series

The review's contemporaneous, committed work products are the six publication
audits on the `publication/manuscript-readiness-2026-11` branch. Their
procedures, as documented in each audit:

| Audit | Date | Procedure (as documented in the audit itself) |
|---|---|---|
| 01 — provenance and claim consistency | 2026-11-18 | Documentary cross-check of committed files and claim wording across manuscript, validation record, provenance record, and RES-02 decision memo. Explicitly did **not** rerun numerical analyses or inspect all 2,940 CSV rows. |
| 02 — frozen label lineage and scanner denominators | 2026-11-18 | Cross-checked committed sidecar metadata, the author adjudication history, and the scanner report; recomputed the manuscript's aggregate arithmetic. Documentary only; no byte-level CSV recount. |
| 03 — executable integrity gate | 2026-11-20 | Added `scripts/verify_frozen_labels.py` (read-only verifier: sidecar SHA-256, row count, outcome totals, unique bundle–rule keys, per-bundle hash/project consistency). Not yet run against the full CSV at audit time. |
| 04 — verifier contract tests | 2026-11-21 | Added six synthetic regression tests for the verifier (`tests/test_verify_frozen_labels.py`); observed 6 run, 6 passed, in an isolated environment. Tests exercise verifier behavior on synthetic matrices, not study data. |
| 05 — direct inspection of frozen v2 CSV | 2026-11-22 | Retrieved the complete frozen v2 CSV through the GitHub blob API (blob SHA `2462d7ab3d4a380a3fd0f25904a75dd2dba27b28`) and inspected all 2,940 rows: 105 bundles × 28 rules, 10 projects, no missing/duplicate keys, no conflicting bundle hashes or project assignments; outcome totals match the v2 sidecar; rule-level spot checks (LLM-AUTH-02, LLM-NET-02, LLM-RES-02) agree with the scanner evaluation report. |
| 06 — automated integrity gate | 2026-11-23 | Added `.github/workflows/publication-frozen-label-integrity.yml` to run the contract tests and the verifier against the checked-out frozen CSV in CI. The audit itself records that **no successful workflow execution, job log, or artifact was inspected** as part of that audit. |

Stated limits of the audit series (from the audits themselves): Audit 05 is
**structural validation** — it does not recompute the sidecar SHA-256 (the Git
blob SHA is a different hash), does not inspect source YAML evidence, does not
establish substantive correctness of any label, and **does not validate the
external review provenance**. Even a successful CI run would not reproduce
scanner confusion matrices, bootstrap intervals, or label correctness
(Audit 06).

## 4. Disagreements and corrections

### 4.1 Label-level disagreements documented in the repository

The only label-level disagreements documented anywhere in this repository are
the five records in `results/labels/author_adjudication_history.csv`, all
decided **by the author** on 2026-11-11:

1. LLM-WL-05 (KServe managed-DRA bundle): PRESENT → U.
2. LLM-RES-01 (same bundle): PRESENT → ABSENT.
3. LLM-RES-03 (KServe smoke-test sample): PRESENT → ABSENT.
4. LLM-RES-03 (KServe PD-disaggregation bundle): ABSENT → PRESENT.
5. LLM-RES-02 (KubeRay Ray Serve bundle): NA → PRESENT (post-freeze
   labeling-guide v0.5 predicate amendment, not a scanner disagreement).

Records 1–4 arose from scanner/reference disagreements and were adjudicated
with scanner predictions visible. **None of the five is attributed to the
external review**, and they must not be combined or reported as external-review
disagreements.

**No disagreements raised by the external full-matrix review are recorded in
this repository.** There is no per-row reviewer decision log and no list of
challenged labels. This absence must not be read as zero disagreements:
`docs/EXTERNAL_REVIEW_PROVENANCE.md` expressly warns "Do not assume zero
disagreements."

### 4.2 Corrections produced by the audit series

The audit series produced documented corrections to the manuscript and
reports (all verifiable in git history):

- **Scanner denominator correction (989 → 988).** Audit 02 established that
  the pre-adjudication scanner comparison covers n = 989 assessable units
  (487 TP / 1 FP / 3 FN / 498 TN) and the post-adjudication comparison
  n = 988 (488 / 0 / 0 / 500); the one-unit reduction follows from the
  LLM-WL-05 PRESENT → U adjudication, which removed that unit from the binary
  pool. Applied to the record in commits `1d1a108` (scanner evaluation report,
  2026-11-19) and `7f3ba34` (manuscript §4.3, 2026-11-19). The two
  denominators are now reported distinctly; the pre-adjudication comparison
  remains the primary scanner result.
- **Claim-discipline corrections (Audit 01, 2026-11-18):** eight cross-file
  discrepancies itemized for correction, including frozen-set path drift in
  the protocol's reproduction commands (protocol §5B referenced
  `reviewer_AI1_full.csv` / v1 while the manuscript reports frozen v2),
  protocol chronology/version drift, the misleading "reviewer" filename for
  the AI-assisted label file, scanner-visible adjudication leakage handling,
  outcome-semantics wording (PRESENT = rule-defined finding, not a protective
  control), and scanner scope (13 of 28 rules implemented).

## 5. What this record could not verify from the repository

The following items, listed as outstanding in
`docs/EXTERNAL_REVIEW_PROVENANCE.md` and Audit 01's reviewer evidence
request, remain **undocumented in the repository** as of 2026-11-25:

1. The reviewer's expertise, independence from the initial labeling process,
   and any conflicts of interest.
2. The review's session dates, and the label-file version and SHA-256 and
   labeling-guide version the reviewer inspected (in particular, whether the
   reviewer inspected the final frozen v2 file).
3. What the reviewer had access to: source YAML, evidence excerpts, author
   rationales, and/or the initial AI labels, and which of these were visible.
4. Whether the reviewer recorded per-row decisions or approved the matrix
   after inspection.
5. The number and identity of any labels the reviewer challenged, and their
   resolutions (see §4.1 — none are recorded).
6. A dated review statement or audit log authored by the reviewer; the audit
   documents in §3 are the closest contemporaneous artifacts, and they
   document the audit series, not the full-matrix review session itself.
7. Executed CI evidence for the Audit 06 workflow: the repository contains
   the workflow definition, but no Actions run URL, job log, or verification
   artifact is recorded in the repository.

## 6. Verification addendum (2026-11-25)

On 2026-11-25, on the merged research branch (HEAD `4989e17`), the six
verifier contract tests were run locally (`python3 -m unittest
tests.test_verify_frozen_labels`): **6 run, 6 passed**. The verifier was also
run against the actual frozen v2 CSV (`python3 scripts/verify_frozen_labels.py`):
**status PASS** — 2,940 rows, 105 bundles, 28 rules, 10 projects, counts
PRESENT 647 / ABSENT 738 / U 697 / NA 858, SHA-256
`c7eeb2ea5f62d3e01724137de30ea6cbe769ba66d936e4a437155def7410aebe`, matching
the sidecar. This is a local execution record; it does not substitute for the
CI execution evidence noted in §5 item 7, and it validates matrix integrity
only, not label correctness.

## 7. Reporting boundary preserved

Consistent with §3.4 and §5.4 of the manuscript and with
`docs/EXTERNAL_REVIEW_PROVENANCE.md`: the labels remain "AI-assisted,
author-validated"; the external review remains "author-reported"; the terms
"independent double annotation," "blind validation," "100% agreement," any
κ or agreement statistic, and "no disagreements" are **not supported** by
anything in this repository and must not be used.
