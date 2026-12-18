# Problem C. To Cache, or Not to Cache — test data

> The 26 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh C` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 1.5 s, 1024 MB. One answer per test case, so outputs are compared exactly (no checker).

## Files

- `NN.in` / `NN.ans` — 26 tests; answers written by `../C.cpp`.
- `gen.py` — deterministic generator of every `.in` (`python3 gen.py [outdir]`, fixed seeds).
- `validator.py` — checks an input against the statement (`python3 validator.py < NN.in`):
  token layout, `T`, `n`, `m <= min(n, 500)`, `A, B, C`, `B <= C`, `a_i`, sum of `n`.
- `brute.cpp` — tries all `2^n` choices and simulates the LRU cache literally (`n <= 20`).
- `slow.cpp` — the full `O(n m^2)` dynamic programme over all cache states, every transition written out.

Regenerate and check everything:

```
g++ -O2 -std=c++17 -o sol ../C.cpp
python3 gen.py
for f in *.in; do python3 validator.py < $f && ./sol < $f | cmp - ${f%.in}.ans; done
```

## Tests

| test | T | content | targets |
|------|---|---------|---------|
| 01 | 4 | the statement's samples | |
| 02 | 7128 | every sequence with `n <= 4`, every `m <= n`, every `(A,B,C)` in `{1,2,3}^3` with `B <= C` | exhaustive; all cost orders, `A = B`, `A = C`, `B = C` |
| 03 | 17700 | every sequence with `n = 5`, costs `(3,1,4)`, `(2,1,3)`, `(4,1,5)`, `(5,2,6)` | exhaustive, `B < A < C` |
| 04 | 15364 | random, `n <= 12`, costs up to 10 | greedy rules (always cache / cache only on hit) |
| 05 | 15487 | random, `n <= 12`, costs up to `10^9` | same with large values |
| 06 | 100000 | `n = m = 1` | maximum `T`, per-case overhead |
| 07 | 50000 | `n = 2` | many tiny cases, `m` in `{1,2}` |
| 08 | 1 | `n = 10^5`, `m = 1`, `A = B = C = 10^9` | answer `10^14`: 64-bit overflow |
| 09 | 1 | `n = 10^5`, `m = 1`, `B < A < C` | one miss then hits |
| 10 | 1 | `n = 10^5`, `m = 2`, random | everything fits in the cache |
| 11 | 1 | cycle `1 2 3 1 2 3 ...`, `A = 5*10^8`, `B = 1`, `C = 10^9` | caching every request always misses; one address must bypass |
| 12 | 2 | the same cycle with `A = C - 1` and with `A = B + 1` | boundary cost orders |
| 13 | 1 | `m = 500` uniform random, all costs `10^9` | maximum size, overflow |
| 14 | 1 | `m = 500` uniform random, `B < A < C` | maximum size, `O(n m^2)` solutions time out |
| 15 | 1 | `m = 500`, cycle `1..500`, `B < A < C` differing by 1 | no hit possible |
| 16 | 200 | `n = m = 500`: permutations and random | largest total of `m^2` (re-initialisation cost) |
| 17 | 1 | `m = 500` random, `A <= B` | direct access always optimal |
| 18 | 1 | `m = 500`, heavy-tailed (few hot addresses), `A > C` | cache misses cheaper than direct access, yet eviction matters |
| 19 | 1 | `m = 500` random, `B = C < A` | every request through the cache |
| 20 | 1 | runs of equal addresses of length 1..6, `m = 500` | hits inside runs |
| 21 | 1 | hot pair `1, 2` interleaved with noise, costs `(3,1,4)` | noise must bypass the cache |
| 22 | 1 | hot pair that drifts over time, `m = 500` | the cached pair must be replaced at the right moments |
| 23 | 5 | lazy random walk on `m` in `{3,4,5,6,8}` addresses, five cost regimes | small `m`, long sequences |
| 24 | 1 | sawtooth `1..k..1` with random `k <= 500` | structured locality |
| 25 | 95 | medium cases (`n` 500..1500), `m` in `{1,2,3,5,20,100,500}`, all cost regimes | mixed |
| 26 | 50 | periodic sequences of period 3..7 over 3..6 addresses | repeating cache-or-bypass decisions |

## Verification

- `C.cpp` agrees with `brute.cpp` on tests 01-07 and on 60000 further random cases (`n <= 14`).
- `C.cpp` agrees with `slow.cpp` on tests 08-12, 23, 26 and on 20000 further random cases (`n <= 400`, `m <= 40`).
- Worst measured time of `C.cpp` (`g++ -O2`): 0.19 s on test 14; memory about 6 MB.
