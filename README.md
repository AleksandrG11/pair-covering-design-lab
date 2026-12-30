# Pair Covering Design Lab

A small, reproducible Python research demonstration for constructing and checking pair-covering designs. Given v points, find k-element blocks such that every unordered pair appears in at least one block.

This public prototype is AI-assisted and was prepared as a portfolio demonstration; it is not a release of any private research code. It makes no claim of a new mathematical record, optimality, peer review, or original discovery. The greedy method and counting bounds are standard mathematical ideas, not invented here.

## Al G. • Research notes

[Swap symbols in a Latin square](https://aleksandrg11.github.io/pair-covering-design-lab/latin.html) · [Compare three covering bounds](https://aleksandrg11.github.io/pair-covering-design-lab/bounds.html) · [Explore GDP forecast errors](https://aleksandrg11.github.io/pair-covering-design-lab/growth.html)

[Try the 36-meeting puzzle](https://aleksandrg11.github.io/pair-covering-design-lab/) · Pick two people to see when they meet. Cancel one meeting and see which pairs miss out. Both schedules cover every pair. Whether fewer meetings could work is a separate question. [Paper](https://hexagonmath.org/2612.01382v4) · [MathWorld](https://mathworld.wolfram.com/CoveringDesign.html)

[Same block count, different designs](research/2026-12-11-coverings/comparison.md) · A short proof, two datasets and a reproducible comparison.

[Research index](research/README.md) · Mathematical certificates, open questions and scientific benchmarks.

[Five citable research materials and review questions](research/CITABLE_RESULTS.md) · [External recognition evidence](research/EXTERNAL_RECOGNITION_2026-12-16.md) · [Full research inventory](research/PUBLIC_RESEARCH_REGISTER_2026-12-16.md).

## Quick start

Requires Python 3.9+; no external dependencies.

```sh
python3 covering_lab.py greedy 7 3
python3 covering_lab.py verify 7 3 examples/fano.json
python3 -m unittest discover -v
```

## What it does

- Exhaustive-candidate deterministic greedy baseline for small instances.
- Independent pair enumeration to check coverage and report exact missing pairs.
- Rejects malformed and duplicate blocks.
- Computes counting and nested-ceiling (Schönheim) lower bounds.
- Includes a known seven-block Fano plane as a verification fixture.
- Bounds exhaustive candidate enumeration at 100,000 blocks by default; large research instances need more scalable methods.

The verifier accepts a JSON array of blocks with 1-based point labels. Exit code 0 means complete coverage, 1 means incomplete coverage, and 2 means invalid input. The greedy command emits a valid construction, not a certificate of optimality.

## Architecture

```text
Parameters -> greedy candidate selection -> block list
                                             |
                            independent coverage verifier
                                             |
                           missing pairs / JSON result
```

## Potential next steps

Bitset acceleration, scalable candidate generation, local improvement and reproducible benchmark comparisons. An optional Grok integration could assist with experiment planning and interpreting structured reports; the mathematical verification should remain deterministic and model-independent. No Grok API integration is implemented in this prototype.

## References

- [Covering design (definition)](https://en.wikipedia.org/wiki/Covering_design)
- [La Jolla Covering Repository](https://ljcr.dmgordon.org/) — independent reference constructions and bounds.

