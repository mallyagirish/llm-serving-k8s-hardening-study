# Draft related-work paragraph — KV-cache redirection attacks (for author decision)

**Status:** Standalone draft, 2026-11-25. Not inserted into the manuscript.
Suggested placement if adopted: §2.1 (Security of self-hosted LLM services and
inference frameworks), as a closing paragraph. Citation to add to
`docs/references.bib` if adopted: Wang et al., "Cross-Tenant Redirection
Fault Attacks on Paged KV Cache Address Translation in LLM Serving,"
arXiv:2611.25945, submitted 19 November 2026.

---

A further line of work operates below the configuration layer altogether.
Wang et al. demonstrate cross-tenant redirection fault attacks against the
paged KV cache address translation used by modern LLM serving engines,
showing that faults in the mapping between logical cache blocks and physical
memory can redirect one tenant's cached keys and values into another tenant's
context. The attack surface in that work is the serving engine's runtime
memory management: it is neither declared nor excluded by any Kubernetes or
Helm artifact, and no configuration property in our catalog could evidence,
prevent, or remediate it. The relationship to the present study is therefore
complementary rather than overlapping. We assess the declared configuration
posture of published deployment artifacts — what a bundle's authors chose to
expose, permit, and constrain — whereas Wang et al. establish that even a
deployment whose artifacts are configured exactly as intended inherits
cross-tenant isolation risk from the serving runtime itself. Their result
reinforces the evidence boundary drawn in §5.1: static configuration
assessment characterizes the deployment as declared, and a favorable
configuration label cannot certify isolation properties that are decided at
runtime, inside the engine.
