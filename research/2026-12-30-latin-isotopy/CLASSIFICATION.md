# Two isotopy classes in a fixed order-10 Gram fibre

Aleksandr Gaifi · 30 December 2026 · Computational result, pending independent review

**Result.** Among the 24 column-normalized Latin squares with the particular row Gram matrix specified in [the enumeration dataset](https://doi.org/10.5281/zenodo.25806693), there are exactly **two classes under Latin-square isotopy**. The first has 16 representatives in the list, the second has eight. These counts refer to this list alone.

## Short proof with a finite certificate

An isotopy permutes the rows, columns and symbols independently. An intercalate is an unordered pair of rows and an unordered pair of columns whose four entries have pattern (a,b) in one row and (b,a) in the other. An isotopy maps these rectangles bijectively to rectangles of the same kind.

1. Square 0 has nine intercalates. Square 1 has fifteen. They cannot be isotopic. Counting all 45 × 45 choices is enough to verify this.
2. For every square in the list, [isotopies.json](isotopies.json) supplies three permutations from one of these two representatives. The verifier checks all 100 entries of each image. The images cover the 24 indices exactly once. Thus there are at most two classes.

Together these checks give exactly two. The invariant by itself would not prove that two squares with equal counts are equivalent. The explicit maps supply that missing direction.

The earlier three orbits used only row automorphisms of the Gram matrix, column sorting and symbol reversal. General isotopy permits more transformations. It need not preserve the Gram matrix outside the listed endpoints. This result makes no claim about all order-10 Latin squares or the maximum determinant.

## Check or reproduce

Run from this directory with assertions enabled. Python 3.9+ is sufficient for the classification.

    python3 verify_classes.py

The top-level keys of isotopies.json are representative indices. Inner keys are target indices. Both use zero-based indexing into solutions.json. Each triple (r,c,p) means target[r[i]][c[j]] = p[source[i][j]-1]. Rows and columns are zero-based, symbols are 1 through 10.

To regenerate the maps in a working copy, run python3 isotopy.py, then rerun the verifier. For the earlier exhaustive enumeration, see [README.md](README.md). The certificate check does not require trusting the isotopy search. Completeness of the input list relies on the separate enumeration.

The new code, text and computation were produced by AI at the contributor's request using his previous human–AI research. Historical priority and independent human verification are unconfirmed.
