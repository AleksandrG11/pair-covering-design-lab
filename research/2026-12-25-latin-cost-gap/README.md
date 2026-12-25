# A cost gap for Gram matrices of even-order Latin squares

Paper source (`paper/main.tex`), verifiers (`paper/anc/`) and enumeration programs.

```sh
g++ -O3 -std=c++17 cost16.cpp  -o cost16  && ./cost16 16  > p16.txt   # 20,757 triples (about 7 minutes)
tr ' ' ',' < p16.txt > profiles_cost16.csv
g++ -O3 -std=c++17 cost16m.cpp -o cost16m && ./cost16m 16             # matrices behind the n=192 triples
cd paper/anc && python3 verify_census.py && python3 verify_n192.py && python3 verify_bounds.py
```

`p16.txt` holds the coefficients of det(xI - E). The census is closed under E -> -E, so this is the
same set as for det(xI + E); `cost16m` prints the matrices in the det(xI + E) convention.
`verify_census.py` needs numpy; the other two verifiers use the standard library only.

Joint human-AI work by Aleksandr Gaifi (ORCID 0009-0005-1975-9900). Not peer reviewed.
