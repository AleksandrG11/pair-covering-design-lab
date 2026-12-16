# Publication readiness and deduplication register — 13 December 2026

This is a release-management record, not an additional research paper. One result family has one public record. Follow-up proofs, verifiers, and expanded numerical controls do not count as new independent discoveries. A public GitHub note is not journal acceptance.

## Existing external submissions: preserve and do not duplicate

- Order-10 Latin determinant witness: https://hexagonmath.org/2612.01277v1, https://doi.org/10.5281/zenodo.25070622, [catalogue issue #1](https://github.com/icyklop/ai-math-catalogue/issues/1). Machine-checked witness, not maximality. Catalogue issue still open with no independent response as of this pass.
- Covering lower-bound candidates: [catalogue issue #2](https://github.com/icyklop/ai-math-catalogue/issues/2), still open with no independent response. Do not repost or send reminder comments unless substantive evidence warrants it. Existing Hexagon covering comparison record: https://hexagonmath.org/2612.01382v1.

## New public research notes, pinned versions

Public certXiv audit endpoint returned passed=true for all nine pinned manuscripts, with no findings and 8 automatically extracted DOI/arXiv references resolved. This was a TCB-3 preliminary text/reference audit only. Zero detected citations on some manuscripts means no identifier was extracted, not a full bibliography verification. No article was submitted or accepted, no replay or external scientific assessment was performed. [Exact service responses](certxiv_preflight_2026-12-13.json).

| Priority | Record | Evidence type | Extracted references resolved | Suitable next venue | Remaining requirement |
|---|---|---|---:|---|---|
| A | [latin-alternating-cycle-obstruction](https://github.com/AleksandrG11/pair-covering-design-lab/blob/b3f9137fb5f4230a995dc58bda4d6d481c699f08/research/2026-12-13-latin-alternating-cycle-obstruction/README.md) | Analytical structural theorem; unit/weighted cycles and figure-eight proof | 0 | Hexagon; certXiv after standalone verifier/repository packaging | Review mathematical proof and citation coverage; author approval |
| A | [ising-winding-analytic](https://github.com/AleksandrG11/pair-covering-design-lab/blob/944c4ba05c45dba646f345efa8edd965fe684522/research/2026-12-13-ising-winding-analytic/README.md) | Analytical coefficients, arbitrary segment length, finite root certificates | 1 | certXiv after packaging the two offline Python verifiers; appropriate mathematical physics venue | Full combinatorial derivation review; exact code/data already public; author approval |
| A | [latin-cost16-classification](https://github.com/AleksandrG11/pair-covering-design-lab/blob/a2a08fe7e4118569ea0dfe2185945b3e6013646d/research/2026-12-13-latin-cost16-classification/README.md) | Conditional finite classification, determinant upper bounds, extended census | 0 | Hexagon; certXiv only after full archive replay packaging | Complete public source archive and reproducibility; novelty review |
| B | [white-dwarf-pair-vetting](https://github.com/AleksandrG11/pair-covering-design-lab/blob/5c49a7e91699d413f36b6611be9f79ec78c898fa/research/2026-12-13-white-dwarf-pair-vetting/README.md) | Negative novelty screen and two residual candidates | 3 | Data/technical note or astronomical catalogue research with explicit limitations | Reproduce upstream selection; further catalogue checks and author approval |
| B | [qmugs-composition-comparators](https://github.com/AleksandrG11/pair-covering-design-lab/blob/f43797c4c66af3caf0fd6fd038de4e17b462e369/research/2026-12-13-qmugs-composition-comparators/README.md) | Retrospective transfer and comparator/ablation results | 1 | Research data note after raw fitting pipeline release | Scaffold and external-data validation; no pairwise superiority |
| C | [weo-revision-decomposition](https://github.com/AleksandrG11/pair-covering-design-lab/blob/63d28546b196663346aae9fe9d301f1125e3fef2/research/2026-12-13-weo-revision-decomposition/README.md) | Negative result for point-forecast correction | 0 | Negative-results/data note after outlier/vintage audit | Large inflation errors need audit; no broad forecasting claim |
| B | [population-grid-aggregation](https://github.com/AleksandrG11/pair-covering-design-lab/blob/a7a2a15e993f82bd67d163fabe8dc16851ce2dc4/research/2026-12-13-population-grid-aggregation/README.md) | Descriptive conditional permutation sensitivity | 2 | Geography research-data note after raw input pipeline release | Exact public source provenance and independent replication |
| B | [seismic-magnitude-marks](https://github.com/AleksandrG11/pair-covering-design-lab/blob/799a44ea3c3abb4c689af93090a98b438bd6b41e/research/2026-12-13-seismic-magnitude-marks/README.md) | Small mixed retrospective conditional magnitude classification gains | 1 | Reproducible computational note after full pipeline release | No event warning; no uncertainty intervals or external replay |
| A | [order192-gram-obstruction](https://github.com/AleksandrG11/pair-covering-design-lab/blob/0eb97e11ee5428cd90c6fd606f7b6ad7a29f722e/research/2026-12-13-order192-gram-obstruction/README.md) | Three explicit square-determinant rational Gram obstructions | 0 | Merge as a focused section of the cost-16 submission, not an additional count | Exact Hasse calculations public; enumeration completeness separate |

A = strongest next manuscript candidates (mathematical proofs or exact certificates); B = empirical research notes requiring complete reproduction and stronger validation; C = negative diagnostic, not an improved method. Prioritization is a recommendation, not external approval.

## Author-controlled publication steps

- [certXiv author interface](https://certxiv.org/submit) and [author connector documentation](https://certxiv.org/developers): account authorization, exact manuscript approval, licensing and any required guardian consent must occur through the service. Its AI review and machine replay are not human peer review. For TCB-2 the replay requires a suitable public repository, standalone Python checker and its data, with declared time limits. The existing shared research repository is not assumed to meet every sandbox requirement.
- [Hexagon](https://hexagonmath.org/about): appropriate mathematics scope; verify account allowance and contributor consent. Do not create duplicate records.
- [Zenodo versioning](https://zenodo.org/help/versioning): use new versions for the same result; DOI deposition does not certify a proof.

No license has been selected, no irreversible external submission made, and no fictitious journal receipt or new DOI assigned. The complete research index remains [README.md](README.md).


## 16 December 2026 — verified review status

| Result family | Latest observable external status | Next acceptance gate |
|---|---|---|
| Order-10 Latin determinant | [Catalogue #1](https://github.com/icyklop/ai-math-catalogue/issues/1) remains open; supplementary [Lean proof and build evidence](https://github.com/icyklop/ai-math-catalogue/issues/1#issuecomment-7668593379) submitted by the project. | Independent confirmation of the witness and literature priority. |
| C(36,7,2) and C(49,8,2) | [Catalogue #2](https://github.com/icyklop/ai-math-catalogue/issues/2) open; [analytic replay](https://github.com/icyklop/ai-math-catalogue/issues/2#issuecomment-7662146746) supplied by the project, not an independent review. | Review reductions and known bounds before claiming either conclusion. |
| C(55,8,2) | [Catalogue #4](https://github.com/icyklop/ai-math-catalogue/issues/4), filed 15 December, open with no comments at inspection; distinct candidate. [Pinned review package](https://github.com/AleksandrG11/pair-covering-design-lab/tree/bcee854f0a692f1580621596c8dac31d5f2e7ff7/research/2026-12-15-c55-review). | Independent review of structural exclusions and completeness; establish historical priority. |
| Two non-isomorphic 36-block examples | [Review thread #1](https://github.com/AleksandrG11/pair-covering-design-lab/issues/1) still awaits external response. Existing 36-block counts predate the project. | Independent incidence-matrix comparison; no new numerical bound claimed. |
| QEC distance revision (separate project) | [PR #10944](https://github.com/unitaryfoundation/qldpc-challenge/pull/10944), open. [External review on 16 December](https://github.com/unitaryfoundation/qldpc-challenge/pull/10944#issuecomment-7776005423) identifies a dangling partial certificate. | Rebind existing certificate without changing its lower bound or solver provenance; run official checks and await maintainer decision. |
| Circulant conjecture | [Open Math Agents #190999](https://github.com/lefttosolve2/open-math-agents/issues/190999) closed as previously known; credit belongs to the earlier result and its reviewers. [Our separate later numerical update](https://github.com/lefttosolve2/open-math-agents/issues/190999#issuecomment-7649873472) is not the reviewed finding. | Do not count closure as acceptance of our witness or as our discovery. |

The QEC revision concerns a witnessed upper bound of 92 for an existing code, not construction of a new code or proof of an exact distance. Direct computation from the PR's fixed data verified CSS commutation, ranks 340 and 340, and nontrivial logical operators of weights 98 and 92. This computation is project-side verification, not official CI. No new acceptance, journal review, prize, citation count or view count is asserted here. The three catalogue suggestions are distinct; do not duplicate them.
