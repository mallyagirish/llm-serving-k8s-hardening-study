# Study 2 — tables audit draft (NOT yet folded into the manuscript)

Generated 2026-11-12 (evening PT) from the frozen v2 label file
`results/labels/reference_labels_author_validated_v2.csv`
(SHA-256 verified against its sidecar: `c7eeb2ea5f62d3e0…` — matches).
Status: **draft for Girish's review**. Nothing in `docs/MANUSCRIPT_DRAFT.md` was changed.

## 1. Audit verdict — manuscript Table 1 vs frozen v2

- All **28/28 rows match exactly** (PRESENT / ABSENT / U / NA per rule, plus prevalence).
- Totals reconcile: **PRESENT 647, ABSENT 738, U 697, NA 858 = 2,940 labels** (105 bundles x 28 rules).
- Every rule row sums to 105. No rule was re-derived from v1 by mistake: the RES-02 cell (22 PRESENT, 83 NA) is the v2 value.
- So checklist item 4's "audit" half is done; what Table 1 still lacks is the *extended* columns below (U-share, applicability, project spread) — those are generated here, not yet in the manuscript.

## 2. Extended Table 1 — rule outcomes with uncertainty and applicability (frozen v2)

Prevalence = PRESENT / (PRESENT + ABSENT). U-share = U / (PRESENT + ABSENT + U), i.e. uncertainty among applicable bundles. Applicability = (105 - NA) / 105. Clusters PRESENT = number of the 10 project clusters with at least one PRESENT label for the rule.

| Rule | PRESENT | ABSENT | U | NA | Assessable | Prevalence | U-share (of applicable) | Applicability | Clusters with >=1 PRESENT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AUTH-01 | 51 | 3 | 45 | 6 | 54 | 94.4% | 45.5% | 94% | 9/10 |
| AUTH-02 | 0 | 0 | 99 | 6 | 0 | — | 100.0% | 94% | 0/10 |
| AUTH-03 | 0 | 0 | 99 | 6 | 0 | — | 100.0% | 94% | 0/10 |
| AUTH-04 | 0 | 0 | 99 | 6 | 0 | — | 100.0% | 94% | 0/10 |
| AUTH-05 | 1 | 0 | 0 | 104 | 1 | 100.0% | 0.0% | 1% | 1/10 |
| GPU-01 | 0 | 57 | 30 | 18 | 57 | 0.0% | 34.5% | 83% | 0/10 |
| GPU-02 | 0 | 0 | 67 | 38 | 0 | — | 100.0% | 64% | 0/10 |
| GPU-03 | 2 | 88 | 0 | 15 | 90 | 2.2% | 0.0% | 86% | 2/10 |
| NET-01 | 2 | 44 | 33 | 26 | 46 | 4.3% | 41.8% | 75% | 1/10 |
| NET-02 | 80 | 0 | 0 | 25 | 80 | 100.0% | 0.0% | 76% | 10/10 |
| NET-03 | 0 | 1 | 0 | 104 | 1 | 0.0% | 0.0% | 1% | 0/10 |
| NET-04 | 1 | 36 | 58 | 10 | 37 | 2.7% | 61.1% | 90% | 1/10 |
| NET-05 | 2 | 90 | 0 | 13 | 92 | 2.2% | 0.0% | 88% | 2/10 |
| OBS-01 | 2 | 47 | 31 | 25 | 49 | 4.1% | 38.8% | 76% | 1/10 |
| RES-01 | 51 | 27 | 14 | 13 | 78 | 65.4% | 15.2% | 88% | 10/10 |
| RES-02 | 22 | 0 | 0 | 83 | 22 | 100.0% | 0.0% | 21% | 5/10 |
| RES-03 | 27 | 56 | 7 | 15 | 83 | 32.5% | 7.8% | 86% | 3/10 |
| SEC-01 | 0 | 105 | 0 | 0 | 105 | 0.0% | 0.0% | 100% | 0/10 |
| SEC-02 | 2 | 97 | 0 | 6 | 99 | 2.0% | 0.0% | 94% | 1/10 |
| SEC-03 | 0 | 30 | 50 | 25 | 30 | 0.0% | 62.5% | 76% | 0/10 |
| STOR-01 | 0 | 0 | 30 | 75 | 0 | — | 100.0% | 29% | 0/10 |
| STOR-02 | 2 | 15 | 20 | 68 | 17 | 11.8% | 54.1% | 35% | 1/10 |
| STOR-03 | 0 | 2 | 0 | 103 | 2 | 0.0% | 0.0% | 2% | 0/10 |
| WL-01 | 77 | 13 | 0 | 15 | 90 | 85.6% | 0.0% | 86% | 9/10 |
| WL-02 | 88 | 2 | 0 | 15 | 90 | 97.8% | 0.0% | 86% | 9/10 |
| WL-03 | 77 | 13 | 0 | 15 | 90 | 85.6% | 0.0% | 86% | 9/10 |
| WL-04 | 78 | 12 | 0 | 15 | 90 | 86.7% | 0.0% | 86% | 9/10 |
| WL-05 | 82 | 0 | 15 | 8 | 82 | 100.0% | 15.5% | 92% | 10/10 |

Reading notes (already in the manuscript text, kept here so the table is self-contained): AUTH-02/03/04 and GPU-02 and STOR-01 are non-estimable (0 assessable); AUTH-05, NET-03 and STOR-03 rest on a single assessable bundle each; NET-02 is PRESENT in all 10 clusters; RES-01, WL-05 are PRESENT in all 10 clusters.

## 3. Project-cluster table (checklist item 3, part A)

| Upstream project cluster | Primary bundles | Share of 105 |
|---|---:|---:|
| kserve/kserve | 53 | 50.5% |
| vllm-project/production-stack | 30 | 28.6% |
| otwld/ollama-helm | 6 | 5.7% |
| infracloud/charts | 4 | 3.8% |
| ray-project/kuberay | 4 | 3.8% |
| BerriAI/litellm | 2 | 1.9% |
| Project-HAMi/HAMi | 2 | 1.9% |
| sgl-project/sglang | 2 | 1.9% |
| opea-project/charts/tgi | 1 | 1.0% |
| shalb/charts | 1 | 1.0% |
| **Total (10 clusters)** | **105** | **100%** |

Concentration, as the manuscript already states: KServe (53) + vLLM Production Stack (30) = **83 of 105 (79%)**. The other eight clusters contribute 22 bundles combined; five clusters contribute 1–2 bundles each, so cluster-level estimates for those are single-bundle observations, not cluster estimates.

## 4. Primary-bundle composition (checklist item 3, part B)

- By artifact kind: **manifest 61**, helm-values overlay **28**, helm-default **16** (total 105).
- By lockfile source type (27 source entries): {'git': 9, 'helm': 13, 'helm-oci': 4, 'raw-yaml': 1}.
- Lockfile breakdown (202 bundles): helm-default 20, helm-values overlays 28, manifests 154.

## 5. Corpus flow reconciliation (checklist item 2 — counts only; the diagram graphic is still to draw)

```
202 bundles in the pinned lockfile (27 sources)
  - 7 exclude_unparseable (6 unrendered Helm fragments + 1 invalid non-LLM sample)
  = 195 parseable standalone YAML bundles
      - 105 include_primary   (labelled, 2,940 labels)
      -  71 include_supporting (platform/GPU-sharing examples, not labelled as primary)
      -  19 exclude_non_llm
  Check: 105 + 71 + 19 + 7 = 202.  105 + 71 + 19 = 195 parseable. Both reconcile.
```

## 6. What this draft does NOT do (still open, needs Girish / venue decisions)

- Flow *diagram* graphic (counts above are reconciled; no figure drawn).
- Artifact availability statement (which corpus inputs are redistributable, immutable release/commit).
- Database search with hit counts (ACM DL / IEEE Xplore) — the remaining systematic-review step.
- Venue selection and formatting.
- Folding the tables in §2–§5 above into `docs/MANUSCRIPT_DRAFT.md` and updating checklist items 2–4 — deliberately left for Girish's review of this draft first.

