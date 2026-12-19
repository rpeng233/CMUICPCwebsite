# Problem F. MEX Removal — test data

> The 21 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh F` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 1 second, 1024 MB. One answer per test case, so outputs are compared exactly (no checker).

Files

- `NN.in` / `NN.ans` — 21 tests (answers written by `../F.cpp`).
- `gen.py` — deterministic generator: `python3 gen.py` rewrites every `NN.in`, `python3 gen.py 14` only test 14.
- `validator.py` — `python3 validator.py < NN.in` checks the format and every constraint of the statement.
- `brute.cpp` — from the definition: cost of every subset, minimum over all partitions, O(3^n), n <= 16.
- `brute_graph.py` — explicit conflict graph (`d <= |a_i - a_j| < 2d`) and BFS 2-colouring, for mid-size inputs.

Regenerating the answers:

    g++ -O2 -std=c++17 -o F_sol ../F.cpp
    for f in *.in; do ./F_sol < $f > ${f%.in}.ans; done

Solution: the answer is 1 if the conflict graph has no edge, 2 if it is bipartite, 3 otherwise
(proof in `../math_en/F.tex`). The right neighbours of an element are a contiguous block of the
sorted array, so O(n) parity-DSU constraints suffice.

| test | T | sum n | answers | what it targets |
|---|---|---|---|---|
| 01 | 3 | 18 | 2, 3, 1 | the sample of the statement |
| 02 | 1383 | 5940 | 1/2/3 | every non-decreasing array with n <= 5, values 1..6, d = 1, 2, 3 |
| 03 | 5280 | 35112 | 1/2/3 | every non-decreasing array with n = 6, 7, values 1..7, d = 1, 2 |
| 04 | 15000 | 96878 | 1/2/3 | random, n <= 12, spans 2d..12d (all checked by `brute.cpp`) |
| 05 | 100000 | 199844 | 1/2 | maximum T, n = 1, 2, 3, including d = 10^9 and 5*10^8 |
| 06 | 39 | 388 | 1/2/3 | hand-made boundaries: n = 1, values and d at 1 and 10^9, differences exactly d-1, d, 2d-1, 2d, duplicates, 5-cycles, graphs that are exactly one n-cycle (n = 4, 5, 6, 7, 100, 101), instances whose shortest odd cycle has length 7, 17, 19 |
| 07 | 2729 | 83486 | 2/3 | "two paths + two cross edges" family for n = 4..40: a single odd or even cycle of every length; breaks solutions that only look for short odd cycles |
| 08 | 1 | 200000 | 2 | d = 1, a = 1..200000: one long path |
| 09 | 1 | 200000 | 1 | all elements equal |
| 10 | 1 | 40000 | 2 | random over [1, 10^9], d = 5*10^8: ~n^2/4 edges, breaks explicit-edge solutions |
| 11 | 1 | 60000 | 1 | blocks of width < d at distance >= 2d: no edge, although many pairs differ by more than 2d |
| 12 | 1 | 60000 | 2 | three complete clusters: ~n^2/4.5 edges, bipartite, differences in [2d, 3d) present |
| 13 | 1 | 150000 | 3 | the same with four points closing a 5-cycle (~5*10^9 edges) |
| 14 | 1 | 200000 | 3 | one odd cycle of length 199999 through the whole array and no shorter odd cycle |
| 15 | 1 | 60000 | 2 | the same family with the cross edge moved by one position: all cycles even |
| 16 | 1 | 60000 | 3 | dense random points in [1, 3d] |
| 17 | 1 | 60000 | 2 | a path of 2000 complete clusters, bipartite |
| 18 | 1 | 60000 | 3 | the same with four points in the last clusters closing a 5-cycle |
| 19 | 20 | 100000 | 2/3 | 20 cases with n = 5000, the families above mixed, large d |
| 20 | 1 | 50000 | 3 | all values within 3*10^5 of 10^9, d = 10^5 |
| 21 | 14 | 84000 | 1/2/3 | arithmetic progressions with step/d ratios 1/7 .. 2: edges are the index differences k with d <= k*step < 2d |

Verification

- `brute.cpp` agrees with `F.cpp` on tests 01-04, on the cases of 06 with n <= 16, and on 960 000 further
  random cases (n <= 13, four seeds).
- `brute_graph.py` agrees on tests 01-09, 11, 14, 15, 17, 18, 19, 21 and on 40 dense cases with n = 1500 of
  the families of tests 12, 13, 16, 20 (those tests themselves have too many edges for it).
- Largest running time of `F.cpp` over the 21 tests: about 0.02 s (test 05).

The committed data is about 10 MB; several single-case tests are below n = 200000 for that reason
(the solution is linear, the full-size tests are 05, 08, 09, 14).
