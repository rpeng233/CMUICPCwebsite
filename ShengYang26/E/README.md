# Problem E. Scratch Your Way Up — test data

> The 30 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh E` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 5 seconds, 1024 MB. The answer is unique, so outputs are compared token by token (no checker).

Files:

- `NN.in` / `NN.ans` — 30 tests; the `.ans` files are the output of `../E.cpp`.
- `gen.py` — deterministic generator of all inputs: `python3 gen.py` rewrites `01.in` ... `30.in` here (`--list` prints the table below).
- `validator.py` — `python3 validator.py < NN.in` checks the format and the constraints
  (1 <= T <= 3000, 1 <= n <= 50, 0 <= a_i <= 3000, sum of S <= 3000).
- `brute.py` — exact expectation over the full Markov chain (level, tickets left in every pool) with fractions;
  usable for S up to about 12. It does not use the recurrence of `E.cpp`.

Reference solution `../E.cpp`: O(n S^2) time, O(S) memory; the worst tests (09, 17, 23, 28, 29) take about 0.6 s.

Verification: `E.cpp` agrees with `brute.py` on tests 02 and 03 (576 cases) and on 3000 further random cases
(n <= 7, S <= 12); with the official sample output (test 01, whose second case has S = 57 and is out of reach of the brute);
and with the closed form for n = 2 (see `../math_en/E.tex`) for all a_1, a_2 <= 40.

| test | content |
|------|---------|
| 01 | sample of the statement |
| 02 | exhaustive: all n<=4 with a_i<=2, all n<=2 with a_i<=6 |
| 03 | 400 random small cases (n<=6, S<=7) |
| 04 | n=1, a_1 = 0..76 |
| 05 | n=1, a_1=3000 (maximum a_i) |
| 06 | T=3000, n=50, all a_i=0 (answers 1..50) |
| 07 | T=3000, n=50, S=1 each |
| 08 | T=3000, n=1, a_1 in {0,1,2} |
| 09 | n=50, a=(0,...,0,3000): worst case of the intended O(nS^2) |
| 10 | n=50, a=(3000,0,...,0) |
| 11 | n=50, a_25=3000 |
| 12 | n=50, a_1=a_50=1500 |
| 13 | n=50, all a_i=60 |
| 14 | n=50, a_i increasing, S=3000 |
| 15 | n=50, a_i decreasing, S=3000 |
| 16 | n=50, random composition of 3000 |
| 17 | n=50, a_49=1, a_50=2999 |
| 18 | n=2, a=(1500,1500) |
| 19 | n=2, a=(0,3000) |
| 20 | n=3, a=(1000,1000,1000) |
| 21 | n=50, a alternating 0,120 |
| 22 | n=50, a alternating 120,0 |
| 23 | T=3000: 2999 cases with S=0 and one a=(0,...,0,3000) |
| 24 | 30 cases with S=100, random n |
| 25 | 3 cases with S=1000: tail-heavy, head-heavy, n=50 uniform 20 |
| 26 | random cases with S<=40 until the total reaches 3000 |
| 27 | n=12, powers of two then 953 |
| 28 | n=50, a_49=a_50=1500 |
| 29 | n=50, a=(1,...,1,2951) |
| 30 | T=60, n=50, all a_i=1 |
