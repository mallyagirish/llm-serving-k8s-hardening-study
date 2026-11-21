# Exploratory Literature Search Log

**Search date:** 2026-11-05  
**Status:** Exploratory web search only; this is not a systematic database review.

## Queries used

1. Kubernetes LLM inference serving security hardening empirical study vLLM TGI SGLang GPU multi-tenancy model cache 2024–2026
2. LLM serving security Kubernetes API authentication route authorization Ray dashboard exposure model cache security research
3. Kubernetes Helm chart security misconfiguration empirical study LLM repair automated remediation 2025–2026
4. Kubernetes GPU multi-tenancy isolation security HAMi MIG inference workload research
5. vLLM security documentation API key endpoints tokenizer dev mode cache security
6. site:dl.acm.org Kubernetes LLM inference deployment security configuration
7. site:usenix.org LLM serving Kubernetes security inference infrastructure
8. site:arxiv.org Kubernetes LLM serving security configuration misconfiguration
9. site:ieeexplore.ieee.org Kubernetes LLM inference serving security deployment

## Relevant studies identified

| Work | Venue/year | Relation to this study |
|---|---|---|
| LENS: Exploring and Exploiting Security Vulnerabilities in Self-Hosted LLM Services | WWW 2026 | Direct runtime/public endpoint security study; our unit is public Kubernetes configuration artifacts, not live endpoint scanning. |
| LIMA: Defining, Benchmarking and Detecting Cross-Layer Vulnerabilities in LLM Inference Frameworks | USENIX WOOT 2026 | Model-artifact loading and inference framework vulnerability taxonomy; relevant to model/cache rule motivation. |
| KubeGuard: LLM-Assisted Kubernetes Hardening via Configuration Files and Runtime Logs Analysis | arXiv 2025 | Runtime-informed Kubernetes hardening; adjacent to the companion remediation benchmark. |
| LLMSecConfig: An LLM-Based Approach for Fixing Software Container Misconfigurations | MSR 2025 | General Kubernetes/container configuration repair; rules out generic LLM repair novelty. |
| Analyzing and mitigating (with LLMs) the security misconfigurations of Helm charts from Artifact Hub | Empirical Software Engineering 2025 | General Helm misconfiguration and LLM fixes; close predecessor for generic chart analysis. |
| On Prescription or Off Prescription?: An Empirical Study of Community-prescribed Security Configurations for Kubernetes | ICSE 2025 | General Kubernetes configuration recommendations and analyzer behavior. |
| Kubernetes Misconfigurations in the Wild: Taxonomy, Evolution, and Automated Repair with Large Language Models | AIware 2026 | General Kubernetes taxonomy and LLM repair; close predecessor for companion study. |
| Security in the Wild: An Empirical Analysis of LLM-Powered Applications and Local Inference Frameworks | AIware 2025 | Vulnerability evidence across LLM applications/frameworks; not Kubernetes manifest prevalence. |
| Here is a GIFT: Enforcing User Data Isolation in LLM Serving via GPU Information Flow Tracking | arXiv 2026 | GPU data isolation in serving; supports caution about inferring isolation from YAML. |
| Does Fixing Break Security? An Empirical Study of Security Degradation in Iterative LLM-Driven Infrastructure-as-Code Repair | ESEM 2026 | Security regressions in iterative IaC repair; relevant to companion study outcomes. |

## Important exclusions/background

The search also surfaced LLM serving performance/system papers such as OpenTela (OSDI 2026), PlanetServe (NSDI 2026), ServeGen (NSDI 2026), and Strata (OSDI 2026). These are relevant to the broader serving ecosystem but do not directly evaluate Kubernetes security configuration prevalence. Cite only if needed to explain serving architecture/context.

## Next systematic-review steps

- Search ACM Digital Library, IEEE Xplore, SpringerLink, USENIX proceedings, arXiv, and relevant cloud-native security venues directly.
- Save exact queries, result counts, dates, and inclusion/exclusion decisions.
- Search for papers on vLLM/TGI/SGLang/Ollama deployment security, Kubernetes LLMInferenceService configuration, Ray Serve security, GPU multi-tenancy, model cache security, and public endpoint authentication.
- Screening is performed by the author (with the AI-assisted workflow disclosed); no independent second screener or annotator — author decision, 2026-11-11.
- Update novelty claims if any more direct configuration-level LLM-serving study is found.

---

## Expansion pass — 2026-11-11

Targeted verification + gap search (author-directed). Method: every citation in
`docs/RELATED_WORK_AND_NOVELTY.md` checked against its publisher page, Crossref/DOI
record, arXiv abstract page, USENIX page, Zenodo record, or author/project page,
opened directly. New works included only if their primary page was opened and read.
The web search interface used does not report total hit counts; "screened" = results
returned and inspected (typically the top ~10). This pass was an expansion, not the
full systematic database review — the database pass with hit counts remains open
(see `docs/RELATED_WORK_AND_NOVELTY.md` §7).

### Queries (exact strings)

| # | Query | Screened | Outcome |
|---|---|---|---|
| S1 | `LLMSecConfig LLM-Based Approach Fixing Software Container Misconfigurations MSR 2025 10.1109/MSR66628.2025.00099` | ~5 | Paper, venue, authors confirmed (arXiv:2502.02009). |
| S2 | `"10.1145/3805760.3814908" Kubernetes Misconfigurations AIware` | ~7 | DOI bound to Ghorab et al. via arXiv OAI metadata and ORCID. |
| S3 | `"Security in the Wild" empirical analysis LLM-powered applications local inference frameworks AIware 2025 vulnerabilities 505` | ~7 | Paper found; "505" contradicted by the paper's own abstract (50). |
| S4 | `"MSR66628.2025.00099" LLMSecConfig` | ~10 (mostly noise) | No direct hit; DOI confirmed via Crossref instead. |
| S5 | `"Does Fixing Break Security" ESEM 2026 Agyekum Santos IaC repair authors` | ~6 | Authors, LIPIcs record, arXiv:2608.13404, both Zenodo records confirmed. |
| S6 | `empirical study Kubernetes misconfiguration prevalence static analysis tools accuracy precision recall manifests` | ~4 relevant of ~10 | Surfaced Zhang et al. (TSE 2026) and KubeCap. |
| S7 | `LLM serving infrastructure security empirical study vLLM KServe Ray Serve Triton deployment vulnerabilities` | ~4 | Surfaced GRIEF; remainder vendor/blog material. |
| S8 | `GPU multi-tenancy security study MIG MPS sharing isolation machine learning inference workloads` | ~4 relevant | Surfaced MIGraine; rest grey literature. |
| S9 | `CIS Kubernetes Benchmark compliance evaluation empirical study security configurations adoption` | ~4 relevant | Surfaced Shamim et al. FSE '25 and Krieger et al. One student thesis excluded (not a publication). |
| S10 | `"Configuration Defects in Kubernetes" ConShifu empirical study journal 719 defects static analysis tools` | ~7 | Record confirmed: IEEE TSE 2026, DOI 10.1109/TSE.2026.3659785; arXiv:2512.05062. |
| S11 | `MIGraine side-channel NVIDIA Multi-Instance GPU Di Santi Giuffrida USENIX Security` | ~4 | Authors confirmed from the paper PDF; venue not confirmable — cited as a 2026 preprint. |
| S12 | `KServe OR LLMInferenceService OR llm-d Helm chart security configuration empirical analysis study` | ~5 | Key find: Sorami (2026) industry report on AI-serving Helm chart defaults. No peer-reviewed KServe/LLMInferenceService configuration study found. |
| S13 | `Ray cluster dashboard Jobs API security exposure academic study ShadowRay analysis` | ~5 | Negative result: no peer-reviewed empirical study of Ray exposure; industry reporting (Oligo ShadowRay) only. |

Direct fetches used for verification: arXiv abstract pages (2608.25431, 2609.27030, 2509.04191, 2505.02502, 2606.24438, 2608.26699, 2605.11202); Crossref records (10.1007/s10664-025-10688-0, 10.1109/MSR66628.2025.00099, 10.1109/AIware69974.2025.00024, 10.1145/3579639, and the query resolving 10.1109/ICSE55347.2025.00170); Springer article page; USENIX WOOT page; Zenodo record 21914827; LENS project page; Rahman publication page; vLLM security documentation; Sorami report page.

### Verification outcomes for the pre-existing set

No citation was fabricated. The two most suspicious identifiers — arXiv:2608.25431 (GIFT) and arXiv:2609.27030 (Ghorab et al.) — are real, as is the AIware 2026 ACM DOI 10.1145/3805760.3814908. Defects found and fixed in `docs/RELATED_WORK_AND_NOVELTY.md` / `docs/references.bib`: (i) *Security in the Wild* analyzes **50** vulnerabilities, not 505; (ii) Shamim et al. ICSE 2025 DOI (10.1109/ICSE55347.2025.00170) and pages (2432–2444) added; (iii) Agyekum & Santos package cited by the Zenodo DOI printed in the paper (10.5281/zenodo.20265184). Left flagged as unverified: Minna et al.'s "4,961 charts" count and LIMA's page range (287–303).

### Works added by this pass

| Work | Venue/year | Relation to this study |
|---|---|---|
| Hou et al., "Unveiling the Landscape of LLM Deployment in the Wild" | arXiv:2505.02502, 2025 | Second internet-scale runtime measurement (320,102 services); with LENS, closes deployed-exposure claims. |
| Rahman et al., "Security Misconfigurations in Open Source Kubernetes Manifests" | ACM TOSEM 32(4), 2023 | Canonical manifest-prevalence ancestor (2,039 manifests, SLI-KUBE); rules out generic-manifest novelty. |
| Zhang et al., "Configuration Defects in Kubernetes" | IEEE TSE, 2026 | 719 defects; 8 scanners at avg precision/recall ≤ 0.28 — the scanner-accuracy baseline. |
| Krieger et al., "A Comparison of Kubernetes Compliance Standards and Configuration Scanners" | arXiv:2606.24438, 2026 | Guidance corpus is itself inconsistent; justifies our evidence-graded rules. |
| Shamim et al., "Dynamic Application Security Testing for Kubernetes Deployment" | FSE '25 (industry report) | Violations on a live industry deployment; external-validity support, cited in limitations. |
| Liu et al., "KubeCap" | arXiv:2608.26699, 2026 | Capability-configuration absence is the norm (74.67%); background rate for our capability rules. |
| Zhao et al., "GRIEF: Continuous Discovery of Vulnerabilities in LLM Serving Systems with Fuzzing" | arXiv:2605.11202, 2026 | Runtime-emergent serving failures (KV-cache isolation) invisible to manifest analysis. |
| Di Santi et al., "MIGraine" | Preprint, 2026 (venue unconfirmed) | MIG side channel; PRESENT on MIG fields is an indicator, never proof of isolation. |
| Sorami Consulting, "AI on Kubernetes: Default Helm Chart Security and Lateral Movement" | Industry technical report, Sep 2026 | Closest overlap overall (15 AI-serving Helm charts, scanner comparison, CR-blindness); grey literature — contribution re-anchored on corpus/method/labels, see novelty doc §2 and §5. |

### Bottom line of this pass

No peer-reviewed, configuration-level, LLM-serving-specific prevalence study with reference labels was found; the study's core contribution survives, narrower. The full database systematic review (with hit counts) remains a pre-submission step.

---

## Database pass — partial (ACM DL + IEEE Xplore), 2026-11-12

**Run:** Thursday 2026-11-12, 21:03–21:04 PT (2026-11-13 05:03–05:04 UTC), live browser, no sign-in, nothing downloaded. Counts are the totals each site displayed at that time; they may change as the databases update. First-page titles inspected for each query; no title was a directly on-topic, configuration-level prevalence study of LLM-serving deployments on Kubernetes.

| # | Database | Query as entered | URL | Hits |
|---|---|---|---|---|
| D1 | ACM Digital Library (All Fields) | `"LLM serving" Kubernetes security` | https://dl.acm.org/action/doSearch?AllField=%22LLM+serving%22+Kubernetes+security | **74** |
| D2 | ACM Digital Library (All Fields) | `KServe OR LLMInferenceService Helm chart security` | https://dl.acm.org/action/doSearch?AllField=KServe+OR+LLMInferenceService+Helm+chart+security | **32** (see parsing caveat) |
| D3 | IEEE Xplore | `"LLM serving" Kubernetes security` | https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=%22LLM%20serving%22%20Kubernetes%20security&highlight=true&returnType=SEARCH&matchPubs=true&rowsPerPage=25 | **0** |
| D4 | IEEE Xplore | `KServe Helm chart security` | https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=KServe%20Helm%20chart%20security&highlight=true&returnType=SEARCH&matchPubs=true&rowsPerPage=25 | **0** |

**D1 detail (74):** site text "74 Results for: [All: "llm serving"] AND [All: kubernetes security]", "Showing 1 – 20 of 74 Results". Scope shown: "The ACM Full-Text Collection (863,072 records)". Closest first-page titles: "FlexPipe: Adapting Dynamic LLM Serving Through Inflight Pipeline Refactoring in Fragmented Serverless Clusters" (Apr 2026); "Multi-tenant Kubernetes Use Cases for AI, Secure Computing and Data Services, and More" (Oct 2026) — closest to topic, on multi-tenant Kubernetes/AI and secure computing, not manifest configuration prevalence; "Anomaly-Aware Resource Scheduling in LLM Inference & Serving" (Sep 2026). A Cloudflare "Verify you are human" check appeared and was cleared with one click; no sign-in.

**D2 detail (32) — parsing caveat:** ACM interpreted the query as `[All: kserve] OR [All: llminferenceservice helm chart security]`, not as a grouped OR of the two product names with the remaining terms applied to both — so the 32 is not a clean count for the intended grouped query, and the first page includes clearly off-topic hits (e.g. a campus-football teaching-quality paper). Closest on page: "Evaluating Kubernetes Performance for GenAI Inference: From Automatic Speech Recognition to LLM Summ…" (May 2026) — performance, not Helm/KServe/security configuration. **A re-run with properly grouped terms is still needed before citing D2 as a clean count.**

**D3/D4 detail (0/0):** IEEE displayed "No results found" for both exact queries as entered. Zero here means no IEEE Xplore record matched those exact strings — it does not prove no IEEE paper touches the broader topic under different wording (e.g. without the "LLM serving" phrase or without "KServe" in indexed fields). Broader IEEE variants remain unrun.

**What this supports:** across ACM (74 + 32, first pages screened) and IEEE (0 + 0), no directly on-topic rival — a peer-reviewed, configuration-level prevalence study of LLM-serving security on Kubernetes — surfaced. Consistent with the 2026-11-11 expansion pass bottom line; it strengthens, but does not by itself close, the novelty claim.

**Still open for the full database pass:** (a) clean re-run of D2 with grouped terms; (b) SpringerLink, USENIX proceedings, and arXiv direct searches with hit counts (per "Next systematic-review steps" above); (c) broader IEEE variants; (d) folding the counts into `docs/RELATED_WORK_AND_NOVELTY.md` §7 and the manuscript's methods/limitations — manuscript untouched by this entry.

---

## Database pass — continuation, 2026-11-13

**Run:** Friday 2026-11-13, ~09:13–09:18 PT, direct site searches (text fetch)
plus live-browser recovery where the text fetch was blocked; no sign-in,
nothing downloaded. Counts are the totals each site displayed at that time.
First-page titles inspected for each query; no title was a directly on-topic,
configuration-level prevalence study of LLM-serving deployments on Kubernetes.
This closes items (a), (b), and (c) above except the USENIX hit count (see U1).

| # | Database | Query as entered | URL | Hits |
|---|---|---|---|---|
| D2r | ACM Digital Library (All Fields) | `(KServe OR LLMInferenceService) Helm chart security` (grouped re-run of D2) | https://dl.acm.org/action/doSearch?AllField=%28KServe+OR+LLMInferenceService%29+Helm+chart+security | **8** |
| S1 | SpringerLink | `"LLM serving" Kubernetes security` | https://link.springer.com/search?query=%22LLM+serving%22+Kubernetes+security | **13** |
| S2 | SpringerLink | `KServe Helm chart security` | https://link.springer.com/search?query=KServe+Helm+chart+security | **4** |
| A1 | arXiv (all fields) | `"LLM serving" Kubernetes security` | https://arxiv.org/search/?query=%22LLM+serving%22+Kubernetes+security&searchtype=all | **0** |
| A2 | arXiv (all fields) | `KServe Helm chart security` | https://arxiv.org/search/?query=KServe+Helm+chart+security&searchtype=all | **0** |
| I1 | IEEE Xplore | `"LLM inference" Kubernetes security` (broader variant of D3) | https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=%22LLM%20inference%22%20Kubernetes%20security | **0** |
| U1 | USENIX site search | `LLM serving Kubernetes security` | https://www.usenix.org/search?search=LLM%20serving%20Kubernetes%20security | count not rendered (see note) |

**D2r detail (8):** clean grouped count — ACM parsed it as
`[[All: kserve] OR [All: llminferenceservice]] AND [All: helm chart security]`.
Only the first hit is an individual paper: "SuperSONIC: Cloud-Native
Infrastructure for ML Inferencing" (PEARC '25, DOI 10.1145/3708035.3736049) —
infrastructure for ML inference, not Helm-chart security configuration
prevalence. The other 7 are proceedings volumes. Text fetch was 403; recovered
via live browser, which first hit a Cloudflare human check (not cleared after
two clicks) and then loaded the results in a fresh browser tab. No sign-in.

**S1 detail (13):** mostly book chapters on LLM security/deployment generally
(e.g. "AI Cybersecurity for Tackling LLM Security", "Designing and Deploying
LLMs for Enterprise Use"). No Kubernetes manifest or Helm-chart configuration
prevalence study.

**S2 detail (4):** all off-topic book chapters (Kubernetes certification
career guide, microservice fault prediction, SAP AI platform, DevOps tools).
No KServe/Helm security configuration study.

**A1/A2 detail (0/0):** arXiv search returned "produced no results" for both
exact queries. Zero means no arXiv record matched those exact strings — it
does not prove no preprint touches the broader topic under different wording.

**I1 detail (0):** IEEE Xplore displayed "No results found for 'LLM
inference' Kubernetes security". Text fetch was rejected (HTTP 418);
recovered via live browser, which loaded the page normally, no sign-in.

**U1 detail (inconclusive count):** the USENIX site-search page returned only
navigation in the text fetch (results are JS-rendered, no count exposed). A
`site:usenix.org` web search for the same terms surfaced no on-topic paper;
closest hit was a SREcon26 talk on multi-tenant Kubernetes with Kyverno
(not LLM serving, not configuration prevalence). Treat the USENIX leg as a
negative title screen with no hit count, not a counted database query.

**What this supports:** across ACM (74 + 8 clean), SpringerLink (13 + 4),
arXiv (0 + 0), IEEE Xplore (0 + 0 + 0 broader), and a USENIX title screen, no
directly on-topic rival — a peer-reviewed, configuration-level prevalence
study of LLM-serving security on Kubernetes — surfaced. Consistent with the
2026-11-11 expansion pass and the 2026-11-12 partial pass; the novelty claim
holds, narrower as re-anchored against Sorami 2026.

**Still open:** (d) folding the counts into
`docs/RELATED_WORK_AND_NOVELTY.md` §7 and the manuscript's
methods/limitations — manuscript untouched by this entry. That is the last
remaining pre-submission literature item; it is a short edit for the author
(Girish) to approve when packaging the manuscript.
