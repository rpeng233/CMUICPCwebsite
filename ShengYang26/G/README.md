# Problem G "Winding Number": test data

> The 40 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh G` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 3 seconds, 1024 MB. `T <= 100`, `3 <= n <= 2000`, sum of `n` at most 2000,
`|x|, |y| <= 10^4`, points distinct, no three collinear. One integer per test case, so
answers are compared exactly (no checker).

## Files

| file | purpose |
|------|---------|
| `NN.in`, `NN.ans` | tests 01..40; answers written by `../G.cpp` |
| `gen.cpp` | `gen <id>` rewrites test `<id>` (03..40) byte for byte; `gen stress <seed>` and `gen perm <seed>` write random small files for cross-checks. Tests 01 (the sample) and 02 are hand-written |
| `validator.py` | `python3 validator.py < NN.in`: strict format, all constraints, distinctness, no three collinear |
| `brute.py` | exact brute force (Fractions): clips a square by every halfplane, for each k; small n |
| `brute_perm.cpp` | brute force from the definition: every permutation, winding number at a point of every face; n <= 8, coordinates at most 10 in absolute value |
| `slow.cpp` | second exact solution (incremental clipping in 64-bit integers, no angular sort); runs all 40 tests |
| `math_check.py` | check of the statement of `../math_en/G.tex` on small circular configurations |

Build and regenerate:

```
g++ -O2 -std=c++17 -o gen gen.cpp && g++ -O2 -std=c++17 -o sol ../G.cpp
for i in $(seq 3 40); do f=$(printf "%02d" $i); ./gen $i > $f.in; done
for f in *.in; do ./sol < $f > ${f%.in}.ans; python3 validator.py < $f; done
```

## Solution

For a fixed point Q the largest winding number equals the smallest number of input points in an
open halfplane whose boundary passes through Q (the halfplane depth of Q), so the answer is the
largest depth of a point of the plane. Depth at least k holds on a set of positive area iff the
closed halfplanes bounded by lines through two input points and containing at least n-k+1 input
points have an intersection of positive area. `G.cpp` counts the points on each side of every
line by an angular sweep around each point, sorts the halfplanes by direction once, and binary
searches k with a deque halfplane intersection that tests strict containment in exact integers.
Time O(n^2 log n).

## Tests

| test | T | content | targets |
|------|---|---------|---------|
| 01 | 2 | sample of the statement | |
| 02 | 6 | hand-made: triangle, convex quadrilateral, triangle with an inner point, pentagon, corner points of the box with a centre point, 6 points | smallest cases, extreme coordinates |
| 03 | 100 | n = 3..6, coordinates in [-3,3] | tiny near-exhaustive |
| 04 | 100 | n = 3..8, coordinates in [-5,5] | tiny; also checked by `brute_perm.cpp` |
| 05 | 100 | n = 20, coordinates up to 8..30 | many parallel and concurrent lines |
| 06 | 100 | n = 20, full range | T at its maximum with sum n = 2000 |
| 07 | 100 | n = 3 only: thin and huge triangles | answer 1, overflow |
| 08 | 100 | n = 3..37, mixed ranges | mixed |
| 09 | 1 | n = 2000 uniform | maximum size |
| 10 | 1 | n = 1999 uniform | odd n |
| 11 | 1 | n = 2000 in the box [-1500,1500]^2 | dense, many equal directions |
| 12, 13 | 1 | 2000 / 1999 points in strictly convex position (lattice polygon) | answer floor((n-1)/2); breaks "depth of an input point" |
| 14 | 1 | (i, i^2 mod 1999), 1999 points | dense grid-like set, heavy degeneracy |
| 15 | 1 | (i, i^2 mod 1997) in a corner plus 3 far points | |
| 16 | 1 | three far clusters of equal size | answer about n/3 (centerpoint bound), far from n/2 |
| 17 | 1 | three clusters of sizes 1000 / 700 / 300 | answer limited by the smaller clusters |
| 18 | 1 | two far clusters | long thin configuration |
| 19 | 1 | points on a rounded parabola (convex chain), topped up near it | |
| 20 | 1 | noisy parabola | thin, almost convex |
| 21 | 1 | strip of width 2000 along y = x | |
| 22 | 1 | very thin strip along y = x plus uniform filler | |
| 23 | 1 | 20 concentric circles of 100 points | onion layers |
| 24 | 1 | one circle, 1985 points (n < 2000) | deepest region is a tiny cell at the centre |
| 25 | 1 | one circle topped up to 2000 points | |
| 26 | 1 | convex polygon of 600 plus an off-centre cluster of 1400 | deepest region away from the centroid and from the hull centre |
| 27 | 1 | circle plus a few points near the centre | |
| 28 | 1 | triangle hull, everything else near one vertex | |
| 29 | 1 | the four box corners and a central cluster | extreme coordinates |
| 30 | 1 | bell-shaped distribution | |
| 31 | 2 | convex 1000 + uniform 1000 | |
| 32 | 10 | n = 200 each: convex, circle, mod p, small box, parabola, strip, clusters, two circles, uniform, 5 far points with a cluster | assorted structures |
| 33 | 40 | n = 50 each in boxes of side 50..130 | heavy degeneracy at medium size |
| 34 | 5 | (i, i^2 mod p), p = 397, 397, 401, 401, 401 | several dense sets in one file |
| 35 | 60 | rounded regular polygons, n = 3..62 | answers floor((n-1)/2), upper end of the binary search for both parities |
| 36 | 1 | 3 far points and a wide cluster | |
| 37 | 1 | four clusters at the corners | |
| 38 | 1 | five clusters on a pentagon, sizes 700 / 500 / 400 / 250 / 150 | |
| 39 | 1 | convex chain of 1000 plus 1000 uniform | |
| 40 | 1 | n = 2000 uniform, sorted by x | input order |

Sets that are filtered for collinear triples and come out short are topped up with uniform
points (only tests 25 and 27, by 14 and 12 points).

## Verification

- `G.cpp` against `brute_perm.cpp` (definition of the winding number, all permutations):
  300 files of `gen perm`, 6000 cases, n = 3..7, |coordinates| <= 5, no difference; also test 04.
- `G.cpp` against `brute.py`: 2000 files of `gen stress` (seeds 1..2000), 30364 cases,
  n = 3..14, coordinate ranges from 1 up to the full 10^4, no difference; also tests 03, 04, 07.
- `G.cpp` against `slow.cpp`: all 40 tests, identical answers.
- every `.in` passes `validator.py`.
- `math_check.py 1 3000`: 3000 exhaustive cases (n <= 8) and 3000 construction cases (n <= 60) pass.
- Worst time of `G.cpp` (g++ -O2): 0.95 s (test 17), 42 MB; limit 3 s, 1024 MB.
