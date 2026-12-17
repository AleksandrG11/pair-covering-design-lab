# Reproduction package — consolidated QEC preprint v0.3

[Published manuscript and complete archive](https://doi.org/10.5281/zenodo.25308524) | [Latest-version DOI](https://doi.org/10.5281/zenodo.25306486) | [Full mathematical argument](manuscript_v03.md)

## Reproduce the numerical evidence

Requirements: Python 3.8 or later; no third-party packages. Run with assertions enabled.

```sh
python3 replay_all.py
```

The replay runs both verification programs in separate Python processes and compares the resulting JSON objects with the archived outputs. It exits nonzero if a script fails, a result differs, or the case counts change.

| Family | Cases | Field characteristics |
|---|---:|---|
| Strict ternary 3+3 | 5 | 3 |
| Generalized 2+4 | 9 | 2, 3, 5, 7 |

The checks establish finite ranks, connectivity and properties of explicit logical witnesses, including corrupted-witness negative controls. They do **not** exhaustively compute minimum distances or independently certify the infinite proofs.

## Cite

Gaifi, A. (2026). *Unbounded Distance Degradation in Fixed-Degree Covers of Bivariate Bicycle Quantum Codes* (Version 0.3). Zenodo. https://doi.org/10.5281/zenodo.25308524

The [CITATION.cff](CITATION.cff) supplies machine-readable citation metadata. The manuscript and DOI record contain the contribution and review statement. External review and historical priority remain unestablished.
