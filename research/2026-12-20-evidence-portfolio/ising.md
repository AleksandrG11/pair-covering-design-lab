# Directional correlations in finite disordered Ising cylinders — computational evidence note
20 December 2026 • AI-assisted computational investigation • not peer reviewed

## Question
Holding negative-bond counts and matched pair counts fixed, does directional disorder correlation change the finite-cylinder domain-wall free-energy contrast beyond what is observed after shuffling?

## Evidence
The matched-pair control used 256 samples per mode per geometry, matched directional pair counts, and per-shuffle preservation of the exact negative counts. Twelve contrast intervals were Bonferroni-adjusted. The recorded difference-of-differences was:
| L × H | Difference | Simultaneous 95% interval |
|---|---:|---:|
| 6 × 12 | 2.583638 | [1.823806, 3.343470] |
| 6 × 24 | 5.691873 | [4.600607, 6.783139] |
| 8 × 16 | 3.143111 | [2.335107, 3.951114] |
| 8 × 32 | 6.494501 | [5.288612, 7.700390] |

Recorded gauge/control maximum numerical discrepancy: 2.84e-14. The retrospective square/aspect dose audit recorded 46,080 samples across 90 conditions: 36/36 directional contrasts positive (35/36 simultaneous intervals positive), 18/18 dose interaction contrasts positive (18/18 simultaneous intervals positive). The intervals assume independent seed batches.

## Scope
These are finite synthetic systems; neither thermodynamic-limit behavior nor a new universality class is demonstrated. The summaries are not independent external replication. The next validation is a distinct correlation generator and predeclared finite-size comparisons; do not interpret the result as a theorem or experimental material discovery.

Local summary digests (SHA-256, provenance identifiers, not substitutes for public code): balanced control ed3d659702d907f69edef11f355e959a7ed8e647b659efb47662179e4863e5a8; aspect dose d37b819b53ce63f9982d868cadb65a59d11d476a0e128dbe6c0c27022c2cd16f; square dose 612ee597ab0e6e56c34c49da8e19aa5fb16b4defe14876a470bb7e8755661359.

Literature for comparison (not citations of this work): https://doi.org/10.1103/PhysRevE.110.064108 ; https://doi.org/10.1103/PhysRevE.111.044109 ; https://arxiv.org/abs/2407.03100.
