# Problem D "Prefix Extrema": test data

> The 16 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh D` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 1 second, 1024 MB. `T <= 10^5` queries `n a b k` with `1 <= n <= 10^9`, `1 <= a, b, k <= n`.
The answer to each query is unique, so outputs are compared exactly (no checker).

| test | T | what it targets |
|------|---|-----------------|
| 01 | 7 | the sample of the statement |
| 02 | 441 | every query with `n <= 6` (includes `n = 1`, `n = 2`) |
| 03 | 2584 | every query with `7 <= n <= 10` |
| 04 | 100000 | random queries with `n <= 10`, full `T` |
| 05 | 10000 | `n = 1` only (answer 1, although `a + b = 2 < 3`) |
| 06 | 10000 | uniformly random large queries, about half infeasible |
| 07 | 100000 | maximum size: full `T`, `n = 10^9`, random feasible `(a, b)`, random `k` |
| 08 | 10000 | feasibility boundary: `a + b` in `{2, 3, 4, n, n+1, n+2, n+3, 2n}` |
| 09 | 10000 | `b = 1` (first element is forced to be 1), `k` at run borders |
| 10 | 10000 | `a = 1` (first element is `n`), all `b`, `k` at run borders |
| 11 | 10000 | `b` in `{2, 3}` (empty or one-element middle run) and `a` in `{2, 3}` |
| 12 | 10000 | feasible `(a, b)` with `k` exactly at the borders of the runs (`a`, `a+1`, `a+b-2`, `a+b-1`, `a+b`, `1`, `n`, ...) |
| 13 | 10000 | `n, a, b` within 5 of `10^9` (`a + b` up to `2 * 10^9`, just below the signed 32-bit limit; breaks unsigned or `a + b + 1`-style arithmetic in 32 bits) |
| 14 | 30000 | medium `n` in `[11, 2000]`, mostly feasible (second check by `check_medium.py`) |
| 15 | 10000 | `a + b = n + 1` exactly (every position is an extremum), all splits |
| 16 | 1 | a single query, `n = 10^9` |

Tests 06 and 08-15 use `T = 10^4` (14: `3 * 10^4`) instead of `10^5` to keep the folder under 10 MB;
the solution is `O(1)` per query, so nothing depends on their size. Set `TMID = 10**5` in `gen.py` to
regenerate them at full size.

## Files

- `gen.py`: deterministic generator (fixed seeds), `python3 gen.py` rewrites `01.in` .. `16.in` in this folder.
- `validator.py`: strict format and constraint check, `python3 validator.py *.in`.
- `brute.cpp`: enumerates all permutations (`n <= 10`) from the lexicographically largest downwards.
- `check_medium.py`: for `n <= 2000` builds the claimed permutation explicitly, counts its prefix
  maxima and minima directly and compares the `k`-th element, `python3 check_medium.py 14.in 14.ans`.

## Reproducing

```
g++ -O2 -std=c++17 -o sol ../D.cpp && g++ -O2 -std=c++17 -o brute brute.cpp
python3 gen.py && python3 validator.py *.in
for f in *.in; do ./sol < $f > ${f%.in}.ans; done
for i in 01 02 03 04 05; do ./brute < $i.in | cmp - $i.ans; done
python3 check_medium.py 14.in 14.ans
```

## Verification done

- `D.cpp` agrees with `brute.cpp` on tests 01-05; tests 02 and 03 together are all 3025 possible
  queries with `n <= 10`.
- `check_medium.py` passes on test 14 (validity of the construction for medium `n`; it does not
  re-check maximality, which for `n > 10` rests on the proof in `../math_en/D.tex`).
- Worst measured time of `D.cpp` over all tests: 0.04 s (limit 1 s), 4 MB.
