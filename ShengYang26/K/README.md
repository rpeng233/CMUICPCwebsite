# Problem K (Lupus II): test data

> The 58 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh K` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 5 s, 1024 MB. `1 <= n, q <= 2*10^5`, `1 <= m <= 60`, distinct `0 <= a_i < 2^m`, `1 <= l <= t <= r <= n`.
The answer of every query is unique, so outputs are compared exactly (no checker).

## Files

- `NN.in` / `NN.ans`: tests 01-41 and 53 are committed (about 7.8 MB). Tests 42-52 and 54-58
  (full size, 5-9 MB each) are not committed; regenerate them with the commands below.
- `gen.py`: deterministic generator, every test depends only on its id.
  `python3 gen.py <id>` prints one test, `python3 gen.py --all <dir>` writes all 58, `python3 gen.py --list` lists them.
- `validator.py`: `python3 validator.py *.in` checks the format and every constraint of the statement.
- `brute.cpp`: brute force from the definition (all `m!` bit orders, closure of the target); only for `m <= 7` and small `n`.
- `brute_char.cpp`: second reference for any `m`, small `n*q`: component by BFS, then the layer criterion of `../math_en/K.tex`; shares no code with `K.cpp`.
- `verify_math.py`: checks the statement of `../math_en/K.tex` from the definition (all families with `m <= 4`, random ones for `m = 5, 6`).

Regenerate everything (answers come from the solution):

    g++ -O2 -std=c++17 -o K ../K.cpp
    python3 gen.py --all .
    python3 validator.py *.in
    for f in *.in; do ./K < $f > ${f%.in}.ans; done

## Tests

| id | committed | content |
|----|-----------|---------|
| 01 | yes | sample of the statement |
| 02 | yes | n = 1, m = 1 |
| 03 | yes | n = 1, m = 60, value 2^60 - 1 |
| 04 | yes | m = 1, both values, all queries |
| 05 | yes | m = 2, all 4 values, all queries |
| 06 | yes | m = 3, all 8 values, all queries |
| 07 | yes | m = 4, all 16 values in random order, all queries |
| 08 | yes | m = 5, all 32 values grouped by popcount, all queries |
| 09 | yes | m = 6, all 64 values in random order, all 45760 queries |
| 10 | yes | m = 6, 20 random values, all queries |
| 11 | yes | m = 6, complete layers 1, 2, 4 of the 6-cube plus 0 and 63, all queries |
| 12 | yes | m = 6, layers 2 and 3 with one element of layer 3 moved to the end, all queries |
| 13 | yes | m = 6, three pairs of equal bits (a 3-cube with every bit doubled), all queries |
| 14 | yes | m = 6, two stacked 3-bit components and a chain, all queries |
| 15 | yes | m = 5, layers of a 4-subcube with the fifth bit constant 1, plus chain values, all queries |
| 16 | yes | m = 6, antichain (all values of popcount 3) in random order, all queries |
| 17 | yes | m = 6, a chain 0 < 1 < 3 < ... < 63 with a few incomparable values, all queries |
| 18 | yes | m = 60, n = 400: stacked components of mixed kinds, 4000 queries |
| 19 | yes | m = 60, n = 400: complete layers only, 4000 queries on block boundaries |
| 20 | yes | m = 60, n = 400: segments with changing classes of equal bits, 4000 queries |
| 21 | yes | m = 60, n = 400: partition-chain construction, 4000 queries |
| 22 | yes | m = 60, n = 400: random values, 4000 queries |
| 23 | yes | m = 9, all 512 values grouped by popcount, 4000 queries on layer boundaries |
| 24 | yes | m = 30, n = 400: layers 1 and 2 of 20 equal-bit classes, 4000 queries |
| 25 | yes | family cube_pop at n, q about 6000 |
| 26 | yes | family cube_rand at n, q about 6000 |
| 27 | yes | family sorted at n, q about 6000 |
| 28 | yes | family sorted60 at n, q about 6000 |
| 29 | yes | family random60 at n, q about 6000 |
| 30 | yes | family random60_long at n, q about 6000 |
| 31 | yes | family short at n, q about 6000 |
| 32 | yes | family stack_layers at n, q about 6000 |
| 33 | yes | family stack_near at n, q about 6000 |
| 34 | yes | family stack_rand at n, q about 6000 |
| 35 | yes | family stack_mix at n, q about 6000 |
| 36 | yes | family stack_dup at n, q about 6000 |
| 37 | yes | family segments at n, q about 6000 |
| 38 | yes | family segments_few at n, q about 6000 |
| 39 | yes | family chain at n, q about 6000 |
| 40 | yes | family chain_rand at n, q about 6000 |
| 41 | yes | family chain_ends at n, q about 6000 |
| 42 | no | family cube_pop at full size (n, q up to 200000) |
| 43 | no | family cube_rand at full size (n, q up to 200000) |
| 44 | no | family sorted at full size (n, q up to 200000) |
| 45 | no | family sorted60 at full size (n, q up to 200000) |
| 46 | no | family random60 at full size (n, q up to 200000) |
| 47 | no | family random60_long at full size (n, q up to 200000) |
| 48 | no | family short at full size (n, q up to 200000) |
| 49 | no | family stack_layers at full size (n, q up to 200000) |
| 50 | no | family stack_near at full size (n, q up to 200000) |
| 51 | no | family stack_rand at full size (n, q up to 200000) |
| 52 | no | family stack_mix at full size (n, q up to 200000) |
| 53 | yes | family stack_dup at full size (n, q up to 200000) |
| 54 | no | family segments at full size (n, q up to 200000) |
| 55 | no | family segments_few at full size (n, q up to 200000) |
| 56 | no | family chain at full size (n, q up to 200000) |
| 57 | no | family chain_rand at full size (n, q up to 200000) |
| 58 | no | family chain_ends at full size (n, q up to 200000) |

Families (tests 25-41 at n, q about 6000, tests 42-58 at full size):

- `cube_pop`, `cube_rand`: all values of a small cube, grouped by popcount / shuffled; ranges are whole unions of layers (answer = layer size) or miss one element (answer = component size).
- `sorted`, `sorted60`: increasing values, long chains of comparable values, many components of size 1.
- `random60`, `random60_long`: random 60-bit values (one big component), short and long ranges.
- `short`: very short ranges, including `l = t = r`.
- `stack_layers`, `stack_near`, `stack_rand`, `stack_mix`, `stack_dup`: components stacked by inclusion; each is a set of complete layers, complete layers minus one element, random, or a cube whose bits are duplicated (classes of equal bits); queries hit component boundaries and off-by-one ranges.
- `segments`, `segments_few`: the classes of equal bits change along the array, so many different bit partitions are alive in the sweep.
- `chain`, `chain_rand`, `chain_ends`: every prefix and suffix has a different partition (about m partitions per side), the worst case for the number of maximal ranges; `chain_ends` puts the queries on the partition change points.

Wrong solutions these are meant to break: answering the component size always (01, 05-09, 11, 23, `cube_*`, `stack_layers`); ignoring equal or constant bits (13, 15, 24, `stack_dup`, `segments`); using the popcount on all bits instead of the bits that vary in the component (14, 15, `stack_*`); recomputing per query in O(r - l) (`random60_long`, `chain*`); 32-bit values (03, all m = 60 tests).

## Verification

- `K.cpp` against `brute.cpp`: 10000 random small tests, and tests 02, 04-17: no difference.
- `K.cpp` against `brute_char.cpp`: 4000 random tests with larger m, and tests 01-41: no difference.
- Slowest test for `K.cpp` (g++ -O2, one core): 0.89 s (tests 46 and 58), 59 MB.
