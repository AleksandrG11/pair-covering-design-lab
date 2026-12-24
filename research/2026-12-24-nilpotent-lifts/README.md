# Positive-rate nilpotent lifts have bounded minimum distance

[Paper (PDF)](nilpotent-lifts.pdf) · [LaTeX source](main.tex) · Aleksandr Gaifi, 24 December 2026

## Results

- CSS codes lifted from a fixed-size protograph by boundedly many permutations generating a nilpotent group of bounded class, with rate bounded below, have minimum distance bounded independently of the lift size.
- For the main affine-permutation family of K. Kasai ([arXiv:2611.28847](https://arxiv.org/abs/2611.28847)): d_t < 2^1670 for every t. This proves the existence of a finite size-independent distance upper bound, one of the two assertions of the conjecture there. The improvement of distance towards a bound is not addressed, and the constant is far from sharp.

The tools (polynomial growth of nilpotent groups, separator arguments) are classical.

## Reproduce

```sh
python3 anc/bound.py
git clone https://github.com/kasaikenta/apm-pp-distance-extensions.git
git -C apm-pp-distance-extensions checkout 02401b9
python3 anc/check_family.py apm-pp-distance-extensions
```

## Authorship and use of AI

The author initiated and directed the project. AI systems substantially produced the argument, the programs and the text. Not peer reviewed and not formalised in a proof assistant.
