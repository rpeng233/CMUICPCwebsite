# Problem B "Oddly Covered" — test data

> The 62 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh B` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 2 seconds, 1024 MB, `2 <= n <= 5*10^5`.
Several outputs are accepted, so outputs are judged by `checker.cpp`.

## Files

| file | purpose |
|------|---------|
| `NN.in`, `NN.ans` | tests 01–38 (committed); `01` is the sample of the statement with the official sample output, every other `.ans` is the output of `../B.cpp` |
| `gen.py` | deterministic generator of all 62 tests (seeded by the test number) |
| `validator.py` | checks an input against the statement: exact format, `2 <= n <= 5*10^5`, `1 <= u, v <= n`, the edges form a tree |
| `checker.cpp` | output checker |
| `brute.cpp` | exhaustive search for `n <= 16`, independent of the solution's idea (does not assume `k <= 2`, counts independent sets by enumeration) |
| `stress.py` | cross-check of the solution against the brute force through the checker |

Tests 39–62 have `n = 5*10^5` or `5*10^5 - 1` (about 6.9 MB per input) and are not committed, to keep the folder below 10 MB.
Regenerate them with

```
python3 gen.py write-big
g++ -O2 -std=c++17 -o sol ../B.cpp
for i in $(seq 39 62); do ./sol < $i.in > $i.ans; done
```

`python3 gen.py write` rewrites the committed inputs 01–38, `python3 gen.py <id>` prints one input.

## Checker

```
g++ -O2 -std=c++17 -o checker checker.cpp
./checker NN.in <contestant output> NN.ans     # exit code 0 = accepted, 1 = wrong answer, reason on stderr
```

The checker reads only the first number of `NN.ans` (the optimal `k`).
It rejects an output unless `k` is optimal, every `c_i` is in `[1, n]`, the vertices of each set are distinct and in range,
each set induces a connected subgraph with an odd number of independent sets, every edge has both endpoints in some set,
the sum of the `c_i` is at most `2*10^6`, and nothing follows the last set.

## Stress test

```
g++ -O2 -std=c++17 -o sol ../B.cpp && g++ -O2 -std=c++17 -o brute brute.cpp
python3 stress.py ./sol ./brute ./checker 4000
```

runs all 18248 labelled trees with `n <= 7` and 4000 random trees with `8 <= n <= 14`.

## Tests

`natural` = vertices numbered along the construction; `relabelled` = random vertex labels, random edge order and edge direction.
`k` is the optimal answer.

| test | n | k | shape | targets |
|------|---|---|-------|---------|
| 01 | 7 | 2 | sample, natural | sample of the statement |
| 02 | 2 | 1 | path, natural | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3); minimum n |
| 03 | 3 | 1 | path, natural | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3); smallest tree with a non-leaf |
| 04 | 4 | 2 | path, natural | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3); smallest tree with k = 2 |
| 05 | 4 | 1 | star, natural | maximum degree, always odd (2^(n-1)+1); smallest star that is not a path |
| 06 | 5 | 1 | path, relabelled | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3) |
| 07 | 7 | 2 | path, relabelled | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3) |
| 08 | 6 | 1 | star, relabelled | maximum degree, always odd (2^(n-1)+1) |
| 09 | 6 | 2 | double_star, relabelled | two adjacent hubs |
| 10 | 7 | 1 | spider2, relabelled | legs of length 2 at one centre |
| 11 | 7 | 1 | binary, relabelled | complete binary tree |
| 12 | 9 | 1 | comb, relabelled | spine with a pendant path of two vertices at every vertex |
| 13 | 8 | 2 | uniform, relabelled | random tree, parent uniform among earlier vertices |
| 14 | 10 | 2 | uniform, relabelled | random tree, parent uniform among earlier vertices |
| 15 | 13 | 2 | uniform, relabelled | random tree, parent uniform among earlier vertices |
| 16 | 14 | 1 | deep2, relabelled | random tree of depth about n/2 (parent among the 2 previous vertices) |
| 17 | 15 | 2 | caterpillar, relabelled | path with random pendant leaves |
| 18 | 16 | 2 | uniform, relabelled | random tree, parent uniform among earlier vertices |
| 19 | 16 | 2 | uniform, relabelled | random tree, parent uniform among earlier vertices |
| 20 | 16 | 2 | deep5, relabelled | random deep tree (parent among the 5 previous vertices) |
| 21 | 100 | 2 | uniform, relabelled | random tree, parent uniform among earlier vertices |
| 22 | 101 | 2 | deep2, relabelled | random tree of depth about n/2 (parent among the 2 previous vertices) |
| 23 | 300 | 2 | shallow, relabelled | about sqrt(n) hubs with many leaves each |
| 24 | 999 | 2 | mixed, relabelled | long path carrying random subtrees |
| 25 | 1000 | 2 | path, natural | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3) |
| 26 | 1001 | 1 | path, natural | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3) |
| 27 | 2000 | 1 | star, relabelled | maximum degree, always odd (2^(n-1)+1) |
| 28 | 4095 | 1 | binary, relabelled | complete binary tree |
| 29 | 5000 | 2 | uniform, relabelled | random tree, parent uniform among earlier vertices |
| 30 | 5000 | 2 | caterpillar, relabelled | path with random pendant leaves |
| 31 | 5000 | 2 | full_caterpillar, relabelled | path with one leaf at every vertex: maximum number of non-leaves shared by both sets |
| 32 | 5001 | 1 | comb, relabelled | spine with a pendant path of two vertices at every vertex |
| 33 | 10000 | 2 | spider3, relabelled | legs of length 3 at one centre |
| 34 | 20000 | 2 | deep5, relabelled | random deep tree (parent among the 5 previous vertices) |
| 35 | 20000 | 1 | broom, relabelled | path ending in a star |
| 36 | 50000 | 2 | uniform, relabelled | random tree, parent uniform among earlier vertices |
| 37 | 50000 | 1 | path, relabelled | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3) |
| 38 | 60000 | 2 | mixed, relabelled | long path carrying random subtrees |
| 39 (generated) | 500000 | 1 | path, natural | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3) |
| 40 (generated) | 499999 | 2 | path, natural | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3) |
| 41 (generated) | 500000 | 1 | path, relabelled | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3) |
| 42 (generated) | 499999 | 2 | path, relabelled | deepest tree (recursion depth); the number of independent sets is a Fibonacci number, even exactly when n = 1 (mod 3) |
| 43 (generated) | 500000 | 1 | star, relabelled | maximum degree, always odd (2^(n-1)+1) |
| 44 (generated) | 500000 | 2 | uniform, relabelled | random tree, parent uniform among earlier vertices |
| 45 (generated) | 499999 | 2 | uniform, relabelled | random tree, parent uniform among earlier vertices |
| 46 (generated) | 500000 | 2 | deep2, relabelled | random tree of depth about n/2 (parent among the 2 previous vertices) |
| 47 (generated) | 500000 | 2 | deep5, relabelled | random deep tree (parent among the 5 previous vertices) |
| 48 (generated) | 500000 | 2 | deep50, relabelled | random tree, parent among the 50 previous vertices |
| 49 (generated) | 500000 | 2 | shallow, relabelled | about sqrt(n) hubs with many leaves each |
| 50 (generated) | 500000 | 2 | caterpillar, relabelled | path with random pendant leaves |
| 51 (generated) | 500000 | 2 | full_caterpillar, relabelled | path with one leaf at every vertex: maximum number of non-leaves shared by both sets |
| 52 (generated) | 499999 | 2 | full_caterpillar, relabelled | path with one leaf at every vertex: maximum number of non-leaves shared by both sets |
| 53 (generated) | 500000 | 1 | broom, relabelled | path ending in a star |
| 54 (generated) | 500000 | 2 | double_star, relabelled | two adjacent hubs |
| 55 (generated) | 500000 | 2 | spider2, relabelled | legs of length 2 at one centre |
| 56 (generated) | 500000 | 1 | spider3, relabelled | legs of length 3 at one centre |
| 57 (generated) | 500000 | 1 | spider700, relabelled | about 714 legs of length 700 |
| 58 (generated) | 500000 | 2 | binary, relabelled | complete binary tree |
| 59 (generated) | 500000 | 2 | ternary, relabelled | complete ternary tree |
| 60 (generated) | 500000 | 1 | comb, relabelled | spine with a pendant path of two vertices at every vertex |
| 61 (generated) | 499999 | 2 | comb, relabelled | spine with a pendant path of two vertices at every vertex |
| 62 (generated) | 500000 | 2 | mixed, relabelled | long path carrying random subtrees |
