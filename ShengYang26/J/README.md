# Problem J "Lupus I" — test data

> The 34 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh J` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Solution: `../J.cpp` (C++17). A value is anchored in a range iff every other value of the
range is a submask or a supermask of it. For every `i` a plain scan finds the nearest
incomparable value on each side (at most `2*m*(n-1)` comparisons in total, because the
indices whose scan passes a fixed position form a chain), and the queries are counted
offline with a Fenwick tree: `O(n*m + (n+q) log n)` time, `O(n+q)` memory.
Limits: 4 s, 1024 MB. Measured worst case: 0.20 s, 41 MB (test 31, `g++ -O2`).

The answer of every query is unique, so outputs are compared exactly (no checker).

## Files

| file | purpose |
|------|---------|
| `NN.in`, `NN.ans` | tests 01–25 (committed) |
| `gen.py` | deterministic generator: `python3 gen.py [--full] [outdir]` |
| `validator.py` | `python3 validator.py < NN.in` prints `OK` iff the input meets the statement's format and constraints |
| `brute.cpp` | brute force from the definition (all `m!` permutations, sort, compare ranks); for `m <= 7`, `n <= 12` |
| `verify_math.py` | checks the claims of `../math_en/J.tex` on small cases |

Regenerating everything:

```
g++ -O2 -std=c++17 -o J ../J.cpp
python3 gen.py --full .            # 01..34.in
for f in *.in; do python3 validator.py < $f; ./J < $f > ${f%.in}.ans; done
```

Tests 26–34 are full size (`n = q = 2*10^5`, 3–6.5 MB each) and are not committed, to keep
the folder below 10 MB; `gen.py --full` rebuilds them byte for byte (fixed seeds).
For the same reason test 25 has `q = 50000`.

## Tests

`all (l,r)` means the queries are all `n(n+1)/2` ranges.

| # | n | m | q | content / target |
|---|---|---|---|------------------|
| 01 | 7 | 3 | 6 | the sample |
| 02 | 1 | 1 | 1 | smallest input |
| 03 | 2 | 1 | 3 | `m = 1`, both values |
| 04 | 1 | 60 | 1 | single value `2^60-1` |
| 05 | 4 | 2 | all | all values of `m = 2` |
| 06 | 8 | 3 | all | all values of `m = 3`, sorted |
| 07 | 16 | 4 | all | all values of `m = 4`, shuffled |
| 08 | 32 | 5 | all | all values of `m = 5` in Gray-code order (neighbours always comparable) |
| 09 | 40 | 6 | all | random values |
| 10 | 61 | 60 | all | full chain `0, 1, 3, ..., 2^60-1` in increasing order: answers up to 61 |
| 11 | 61 | 60 | all | a random full chain, shuffled |
| 12 | 60 | 60 | all | the powers of two (an antichain): answer 1 only for ranges of length 1 |
| 13 | 300 | 60 | all | antichain plus the values `0` and `2^60-1`, which are comparable with everything |
| 14 | 250 | 60 | all | values that differ only in bits 32..59 (breaks 32-bit arithmetic) |
| 15 | 400 | 12 | all | blocks of 13 pairwise comparable values |
| 16 | 60 | 60 | all | two chains on disjoint bits, interleaved: neighbours incomparable, comparability not transitive |
| 17 | 20000 | 60 | 20000 | random values with at most 3 bits set |
| 18 | 20000 | 60 | 20000 | uniformly random values |
| 19 | 16384 | 14 | 20000 | all values of `m = 14`, shuffled (`n = 2^m`) |
| 20 | 16384 | 14 | 20000 | all values of `m = 14`, sorted |
| 21 | 20000 | 60 | 20000 | blocks of 61 pairwise comparable values, shuffled inside a block |
| 22 | 20000 | 60 | 20000 | antichain with one value of a 31-chain of supermasks every 700 positions |
| 23 | 20000 | 60 | 20000 | the same with runs of 4 chain values every 2500 positions |
| 24 | 32 | 5 | all | small `m`, chains in increasing order |
| 25 | 200000 | 60 | 50000 | maximum `n`: chain blocks of 61 values, the worst case of the scans (about `2*60*n` comparisons) |
| 26* | 131072 | 17 | 200000 | all values of `m = 17`, shuffled |
| 27* | 131072 | 17 | 200000 | all values of `m = 17`, sorted |
| 28* | 200000 | 60 | 200000 | uniformly random values |
| 29* | 200000 | 60 | 200000 | random values with at most 4 bits set |
| 30* | 200000 | 60 | 200000 | chain blocks in increasing order; 1000 queries `(1,n)` |
| 31* | 200000 | 60 | 200000 | chain blocks in decreasing order; short queries |
| 32* | 200000 | 60 | 200000 | antichain with a 31-chain spread every 6500 positions: 31 values are comparable with everything, so rescanning each query range, or scanning without stopping at the first incomparable value, is quadratic |
| 33* | 200000 | 60 | 200000 | antichain with runs of 10 chain values every 60000 positions; random long queries |
| 34* | 200000 | 20 | 200000 | chain blocks of 21 values, `m = 20` |

`*` = not committed, written by `gen.py --full`.

## Verification

- `J.cpp` against `brute.cpp` (definition, all `m!` permutations): 3000 random inputs with
  `m <= 7`, `n <= 12` and all ranges as queries (60195 queries), no difference.
- `J.cpp` against a direct `O(length^2)` evaluation of the submask/supermask criterion per
  query on tests 01–25, no difference.
- every `.in` (01–34) passes `validator.py`.
