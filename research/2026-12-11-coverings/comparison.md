# Same block count, different designs

**Al G. · Research notes · 12 December 2026**

Imagine assigning 58 students to 36 workshops with 11 seats each. Every pair of students should meet at least once. Two schedules achieve this. Could one simply be the other with different names and a different order of workshops?

The [original note](https://hexagonmath.org/2612.01382v1) compared two constructions with an archived table listing 37 blocks. [Hossein Farahani’s earlier release](https://doi.org/10.5281/zenodo.24793008) already achieved 36 for both problems. That rules out claiming an improved block count. It leaves the question of equivalence.

## One count settles both comparisons

Count the pairs that meet **exactly once**. Renaming the students preserves each pair's meeting count. Reordering workshops does too. Therefore, schedules with different totals cannot be equivalent.

| Students | Seats | All pairs covered in each schedule | Exactly once here | Exactly once in Farahani v1.5.1 |
|---:|---:|---:|---:|---:|
| 58 | 11 | 1,653 | 1,436 | 1,438 |
| 63 | 12 | 1,953 | 1,659 | 1,658 |

For 63 students even the attendance frequencies agree. In both schedules nine students attend six workshops and 54 attend seven. Counting meetings instead of attendance reveals a difference of just **one pair** in the totals.

This proves non-isomorphism for each comparison. Equal totals alone would leave the question open. Neither optimality nor a classification of all schedules follows.

## Check the result

Download the original ZIP from [Zenodo record 24793008](https://zenodo.org/records/24793008). From this directory run the following with Python 3.10 or later.

```sh
python3 anc/compare.py /path/to/covering-designs-v1.5.1.zip
```

The [script](anc/compare.py) checks the ZIP digest, validates all four block lists and counts unordered pairs. The input files here are [58 points](anc/cover_58_11_36.json) and [63 points](anc/cover_63_12_36.json).

**Independent check requested.** Can you recover the four totals by a different method, such as multiplying an incidence matrix by its transpose? Please share the method, file version and counts in the [review thread](https://github.com/AleksandrG11/pair-covering-design-lab/issues/1). Corrections and earlier examples are welcome.

Al G. is the project byline. The linked deposit lists Aleksandr Gaifi. AI tools generated this comparison, code and text from the cited data. Independent human review remains open.
