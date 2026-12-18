# Problem I "Average Game": test data

> The 24 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh I` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Interactive problem. `XX.in` is the input the interactor sends (the format of
the statement); `XX.ans` holds one line per test case, `Alice` or `Bob`: the
player who can force a win, which is the role a correct program must choose.
The moves are not in the `.ans` files: the interactor plays the other role and
computes the result of each game exactly.

## Files

| file | purpose |
|------|---------|
| `gen.py` | deterministic generator of all `XX.in` / `XX.ans` (`python3 gen.py`) |
| `validator.py` | checks an input against the constraints of the statement (`python3 validator.py < XX.in`) |
| `interactor.cpp` | the interactor: `interactor <in> <ans> [strategy] [seed] [logfile]`, contestant on stdin/stdout, verdict on stderr, exit code 0 = accepted |
| `run.py` | wires a solution to the interactor and runs the tests |
| `brute.cpp` | exhaustive game search (independent of the criterion); prints the winner of every test case of an input; small cases only |
| `replay.py` | replays a transcript written by the interactor with exact fractions and checks its verdict |

## How to run

```
g++ -O2 -std=c++17 -o sol ../I.cpp
g++ -O2 -std=c++17 -o interactor interactor.cpp
python3 run.py ./sol                        # every test, every interactor strategy
python3 run.py ./sol -s random -n 5 12.in   # one test, one strategy, seeds 1..5
```

The interactor refuses a wrong role, an invalid move (indices not strictly
increasing or out of range) and a lost game by printing `-1`. The value of the
last number is not computed in floating point: it equals the sum of
`a_i / k^(depth of a_i)`, and the interactor adds the base-`k` digits of the
`a_i` at the right positions and checks that the digits after the radix point
are zero.

Interactor strategies (third argument; `run.py` uses all of them):
`first` (indices 1..k), `last` (last k indices, always uses the contestant's
newest number), `random`, `uselatest`, `avoidlatest`, `alternate`,
`true` (the winning strategy of the interactor's own role),
`minimax` (optimal play by exhaustive search when the case has at most
2*10^5 move sequences, otherwise `true`; it punishes the first mistake of the
contestant), `mix` (one of the above per test case, from the seed).
The tests 01-07 consist of cases small enough for `minimax`.

## Tests

| test | cases | sum of n | Bob wins | what it targets |
|------|-------|----------|----------|-----------------|
| 01 | 2 | 12 | 1 | the two samples of the statement |
| 02 | 729 | 2187 | 51 | exhaustive: n=3, k=2, all arrays over 1..9 (729 cases) |
| 03 | 1024 | 5120 | 34 | exhaustive: n=5, k=2, all arrays over {1,2,5,9} (1024 cases; mod 8 decides) |
| 04 | 1024 | 5120 | 244 | exhaustive: n=5, k=3, all arrays over {1,4,10,19} (1024 cases; mod 9 decides) |
| 05 | 2187 | 15309 | 129 | exhaustive: n=7, k=2, all arrays over {1,9,17} (2187 cases; mod 16 decides) |
| 06 | 2187 | 15309 | 129 | exhaustive: n=7, k=4, all arrays over {1,9,17} (2187 cases; composite k, mod 16 decides) |
| 07 | 3000 | 35148 | 526 | 3000 random small cases searchable by the minimax interactor (n=7,k=2; n=9,k=3; n=2k-1, k<=10), structured around k^r / k^(r+1) |
| 08 | 3000 | 29852 | 515 | 3000 random small cases, n <= 13, k in 2..7, structured around k^r / k^(r+1) |
| 09 | 192 | 39946 | 35 | composite k (4,6,8,9,10,12,16,18,30,36,100), n <= 400: steps k^r times a proper divisor of k |
| 10 | 10000 | 30000 | 6749 | T = 10^4 cases with n=3, k=2: values near 10^9, differences multiples of 2 or 4 |
| 11 | 346 | 40000 | 65 | boundary: k in 2..40, 100, 1000 and every r with k^(r+1) <= 10^9: all congruent mod k^(r+1) (Bob), mod k^r only (Alice), one element off |
| 12 | 1 | 199999 | 0 | max: n=199999, k=2 (99999 rounds), random values up to 10^9 |
| 13 | 1 | 199999 | 1 | max: n=199999, k=2, all equal (Bob plays 99999 moves) |
| 14 | 1 | 199999 | 0 | max: n=199999, k=2, all equal except the last element (first k numbers have equal values) |
| 15 | 1 | 199999 | 0 | max: n=199999, k=2, a_1 differs from all the others, which are equal |
| 16 | 1 | 199999 | 0 | max: n=199999, k=100000 (one round), random values 1..9 |
| 17 | 1 | 199999 | 0 | max: n=199999, k=100000, a_1 = 10^9 and the others 1 or 100001 (differences about -10^9, the sum of k of them about -10^14 needs 64 bits) |
| 18 | 1 | 199997 | 0 | max: n=199997, k=3 (49999 rounds), values 1..3 |
| 19 | 2 | 126486 | 1 | k=31622, n=63243 (r=1, k^2 = 999950884 <= 10^9): values in {x, x+k^2} (Bob), then the same with one element moved by k (Alice) |
| 20 | 60 | 11872 | 16 | k=2, r in {26..31, 40, 100, 1000}: differences multiples of 2^(r-1), 2^r, 2^(r+1), 2^28, 2^29 (Bob only up to r=28) |
| 21 | 1 | 60001 | 0 | n=60001, k=2: two values differing by 2^29 (Alice; k^(r+1) = 2^30001 overflows any fixed width) |
| 22 | 55 | 59995 | 4 | sums of the first numbers cancel relative to a_1 (patterns m, m+x, m-x); a_1 the maximum (negative differences) |
| 23 | 1 | 199981 | 0 | n=199981, k=11 (9999 rounds): all values congruent mod 11^3 (Alice) |
| 24 | 1950 | 69942 | 311 | many cases (sum of n = 7*10^4): random shapes, k in 2..12, n <= 61 |

All 24 tests are committed (about 10 MB); `python3 gen.py` regenerates them
byte for byte.

## Wrong solutions the data rejects

Each of these variants of `../I.cpp` fails at least one test with `run.py`:
modulus `k^r` or `k^(r+2)` instead of `k^(r+1)`; "Bob only if all numbers are
equal"; Alice's first move without the replacement of index 1 by the index of
smallest order, or always with it; the divisibility test of the first sum
against `k` instead of `k^(m+1)`; Alice always taking Bob's newest number;
Alice always taking the number before the last; Bob taking the last `k`
numbers; 32-bit sums.
