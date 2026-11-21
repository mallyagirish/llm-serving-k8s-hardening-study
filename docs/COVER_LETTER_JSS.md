# Cover letter — Journal of Systems and Software submission

Approved by the author 2026-11-21 (author list, contact email, and
competing-interest declaration confirmed as below). Track still to be
decided at submission: regular JSS vs. the RASE Special Issue
(deadline May 31, 2027). If the SI is chosen, name the special issue
and its guest editors in the first paragraph; the rest is unchanged.

---

Dear Editor-in-Chief,

I am submitting the manuscript "Security-Relevant Configuration Patterns
in Public Kubernetes-Based LLM Inference Stacks: A Reproducible
Empirical Study" for consideration as a Research Article in the
Journal of Systems and Software.

Kubernetes has become a common deployment substrate for large language
model (LLM) inference, yet the extent to which security-relevant
controls are represented in the publicly published deployment
configurations for these systems is not well characterized. This paper
reports a reproducible empirical study of that question. We assembled a
pinned corpus of 202 rendered or collected configuration bundles from
27 source entries, identified 105 primary bundles containing in-scope
LLM inference workloads across 10 upstream project clusters, and
defined 28 rules spanning authentication, networking, secrets and
RBAC, GPU isolation, workload hardening, model storage, resource
management, and observability. Each primary bundle was assessed
against each rule, yielding 2,940 bundle–rule labels with four
outcomes (PRESENT, ABSENT, uncertain, not applicable).

Three findings anchor the contribution. First, uncertainty is
substantial and must be reported, not hidden: 23.71% of all labels
(33.48% of non-NA labels) are uncertain, and three authentication
rules were non-estimable from static artifacts for nearly all bundles.
Second, the absence of controls is systematic where it is measurable:
all 80 assessable bundles for the NetworkPolicy rule lacked an
included policy selecting the inference workload, and all 22 assessable
scaled bundles for the PodDisruptionBudget rule lacked a matching PDB
under the study predicate. Third, a conservative scanner implementing
13 of the 28 rules reproduced the reference labels with precision
99.80%, recall 99.39%, and F1 99.59% across 989 assessable
bundle–rule units — while the paper is explicit that the reference
labels are an AI-assisted, author-validated set, not independently
double-annotated ground truth, and that the observations describe the
sampled public artifacts, not deployed production clusters.

The study contributes a pinned LLM-inference configuration corpus, an
evidence-oriented 28-rule assessment framework, and a reproducible
characterization that makes applicability and uncertainty explicit. The
corpus, rules, and scanner are released with the paper so the results
can be re-run and extended.

This manuscript is original work, has not been published elsewhere,
and is not currently under consideration by another journal. All
authors have approved the manuscript for submission.

The author declares no competing interests.

Thank you for considering this manuscript. I am happy to provide any
additional material the reviewers may need, including the full corpus
and labeling artifacts.

Sincerely,
Girish Mallya
Independent Researcher, Bellevue, WA, USA
girishm60@gmail.com
Google Scholar: https://scholar.google.com/citations?user=Vjjz2ncAAAAJ
