# Problem A. Minimalism — test data

> The 29 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh A` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 1.5 s, 1024 MB. One answer per test case, so outputs are compared exactly (no checker).

Files:

- `NN.in` / `NN.ans` — 29 tests (list below); answers written by `../A.cpp`.
- `gen.py` — deterministic generator, `python3 gen.py` rewrites every `NN.in`.
- `validator.py` — `python3 validator.py < NN.in` checks the layout, `1 <= T <= 10`, `1 <= k <= 15`,
  distinct primes (deterministic Miller-Rabin), `a_i >= 1`, `2 <= n <= 9e18`.
- `brute.cpp` — two brute forces: the literal definition (loop over every `m`, used when `n <= 3e6`)
  and, for larger `n` or with any argument, a direct label check of every divisor `g` weighted by `phi(n/g)`.
- `stress.py` — `python3 stress.py <A binary> <brute binary> [rounds]`, random cross-check.
- `verify_math.py` — small-case check of the statement in `../math_en/A.tex`.

The primes of a test case are given in shuffled order (the statement does not promise sorted input),
except in the sample.

| test | T | target |
|------|---|--------|
| 01 | 2 | sample of the statement (n = 20 and the 153600-divisor n) |
| 02 | 10 | exhaustive small n = 2..11 |
| 03 | 10 | exhaustive small n = 12..21 |
| 04 | 10 | exhaustive small n = 22..31 |
| 05 | 10 | exhaustive small n = 32..41 |
| 06 | 10 | exhaustive small n = 42..51 |
| 07 | 10 | exhaustive small n = 52..61 |
| 08 | 1 | T = 1, n = 2 (minimum) |
| 09 | 10 | random n in [62, 1000] |
| 10 | 10 | random n in [1000, 30000] |
| 11 | 10 | random n in [30000, 300000] |
| 12 | 10 | random n in [300000, 3000000] |
| 13 | 10 | random smooth n <= 3e6, many divisors |
| 14 | 10 | highly composite n <= 3e6 |
| 15 | 10 | prime powers: 2^62, 3^39, 5^27, 7^22, largest prime <= 9e18, p^2, p^3, p^4, 2^1, 3^1 |
| 16 | 10 | n = q p^a with q < p (answer n) and near misses p q^a, q^2 p^a |
| 17 | 10 | two primes: p^a q^b with interleaved powers (2^a 3^b, 2^a 5^b, close primes, far primes) |
| 18 | 10 | squarefree products of consecutive primes (2..10 primes, most just below the limit) |
| 19 | 10 | k = 15: primorial of 15 primes times 1, 2, 3, 4, 5, 6, 7, 8, 12, 14 |
| 20 | 10 | k = 15 with a swapped-in larger prime; k = 14 and 13 near the limit |
| 21 | 10 | max divisor count 153600 (n = 8976124847866176000), ten copies in different prime orders |
| 22 | 10 | ten other divisor-rich n (about 60000 to 150000 divisors each) |
| 23 | 10 | random smooth n near 9e18 with k = 3 primes |
| 24 | 10 | random smooth n near 9e18 with k = 5 primes |
| 25 | 10 | random smooth n near 9e18 with k = 8 primes |
| 26 | 10 | random smooth n near 9e18 with k = 11 primes |
| 27 | 10 | boundary: n = 9e18, 9e18 - 1, 9e18 - 2, 9e18 - 3, 9e18 - 4, 2^62, 2^61 * 3, 6^24, 30^12, 210^8 |
| 28 | 10 | random: small prime powers times one large prime (power 1 or 2) |
| 29 | 10 | random smooth n over 2..6 primes below 400 |
