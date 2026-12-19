# Problem M. Picky Editor II — test data

> The 49 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh M` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 2 seconds, 1024 MB. The answer is unique, so outputs are compared exactly (no checker).

## Files

- `NN.in` / `NN.ans` — tests; `01` is the sample of the statement.
- `gen.py` — deterministic generator of all 49 inputs (`python3 gen.py`); `python3 gen.py stress SEED` prints one small random input.
- `validator.py` — checks an input against the constraints of the statement (`python3 validator.py *.in`).
- `brute.cpp` — brute force: after each append every suffix of even length is compared letter by letter.
- `make_data.sh` — regenerates all inputs, recomputes the answers with `../M.cpp`, validates, and compares with `checksums.sha256` (SHA-256 of all 49 inputs and answers).
- `verify_math.py` — exhaustive small-case check of the statement in `../math_en/M.tex`.

The 49 tests take 19 MB. To keep the folder under 10 MB, 30 of them are committed (9.7 MB)
and the 19 marked "no" below are listed in `.gitignore`; `sh make_data.sh` recreates them
byte for byte (checked against `checksums.sha256`).

## Tests

| test | T | sum of n | what it targets | committed |
|---|---|---|---|---|
| 01 | 5 | 31 | sample | yes |
| 02 | 1 | 1 | n = 1, a letter | yes |
| 03 | 1 | 1 | n = 1, a hyphen | yes |
| 04 | 29523 | 250959 | exhaustive: every operation string over {a,b,-} of length <= 9 | yes |
| 05 | 21844 | 145636 | exhaustive: every operation string over {a,b,c,-} of length <= 7 | yes |
| 06 | 6000 | 96736 | many small random and suffix-retyping cases | yes |
| 07 | 40 | 24000 | 40 cases of length 600: suffix re-typing over 3 letters | yes |
| 08 | 30 | 24000 | 30 cases of length 800: suffix re-typing over 5 letters | yes |
| 09 | 1 | 300000 | random over 2 letters (S never exceeds aba) | no |
| 10 | 1 | 300000 | random over 3 letters, few deletions | yes |
| 11 | 1 | 300000 | random over 4 letters, few deletions | no |
| 12 | 1 | 300000 | random over 26 letters, no deletion: S grows to about n | no |
| 13 | 1 | 300000 | random over 26 letters, 30% deletions | yes |
| 14 | 1 | 300000 | random over 26 letters, more deletions than letters (S empties often) | no |
| 15 | 1 | 300000 | only hyphens, maximum length | yes |
| 16 | 1 | 300000 | one letter repeated: everything after the first is rejected | no |
| 17 | 1 | 300000 | abcabc...: greedy cycle, long run of rejections | yes |
| 18 | 1 | 300000 | abcdabcd... | no |
| 19 | 1 | 300000 | square-free ternary word of length 3e5: every letter accepted (maximum depth, kills O(n^2)) | yes |
| 20 | 1 | 300000 | the same word on other letters | no |
| 21 | 1 | 300000 | depth 1e5, then delete / re-type the last letter 1e5 times | yes |
| 22 | 1 | 300000 | depth 1e5, then 2e5 appends that are all rejected or accepted once | no |
| 23 | 1 | 300000 | depth 1.5e5, delete half, type a different square-free word | yes |
| 24 | 1 | 300000 | type 1.5e5 letters, delete them all: answer is empty | yes |
| 25 | 1 | 299999 | type 1.5e5 letters, delete all but one | no |
| 26 | 1 | 300000 | zig-zag (3 letters, 2 deletions) along a square-free word | yes |
| 27 | 1 | 297998 | random long up/down moves along a square-free word | yes |
| 28 | 1 | 300000 | nested W_{i+1} = W_i s W_i, base 17: rejections with half-lengths 18, 37, ..., about 1.5e5 | yes |
| 29 | 1 | 300000 | nested, base 1: squares of half-length 2^i | yes |
| 30 | 1 | 293054 | nested, base 4577 | no |
| 31 | 1 | 299992 | w d w d with |w| = 149990: the second d closes one square of half-length |w|+1; then small edits and d again | yes |
| 32 | 1 | 200018 | w d w d with |w| = 100003: the second d closes one square of half-length |w|+1; then small edits and d again | no |
| 33 | 1 | 131084 | w d w d with |w| = 65536: the second d closes one square of half-length |w|+1; then small edits and d again | yes |
| 34 | 1 | 131082 | w d w d with |w| = 65535: the second d closes one square of half-length |w|+1; then small edits and d again | no |
| 35 | 1 | 65550 | w d w d with |w| = 32769: the second d closes one square of half-length |w|+1; then small edits and d again | yes |
| 36 | 1 | 298012 | near-square w d w' d, w' differs from w in its first letter (|w| = 149000): d must be accepted | yes |
| 37 | 1 | 298012 | near-square, w' differs from w in the middle letter (|w| = 149000) | no |
| 38 | 1 | 140014 | near-square w d w' d, w' differs from w in its first letter (|w| = 70001): d must be accepted | no |
| 39 | 1 | 140014 | near-square, w' differs from w in the middle letter (|w| = 70001) | yes |
| 40 | 1 | 8206 | near-square w d w' d, w' differs from w in its first letter (|w| = 4097): d must be accepted | yes |
| 41 | 1 | 8206 | near-square, w' differs from w in the middle letter (|w| = 4097) | yes |
| 42 | 1 | 230084 | w de w de w: periods of length |w|+2 | no |
| 43 | 300000 | 300000 | T = 3e5, every case a single letter | no |
| 44 | 300000 | 300000 | T = 3e5, every case a single hyphen | no |
| 45 | 300000 | 300000 | T = 3e5, random single characters | yes |
| 46 | 100000 | 300000 | T = 1e5, length 3 | no |
| 47 | 28000 | 294544 | about 2.8e4 short cases | yes |
| 48 | 190 | 299782 | mixed cases of length <= 3000 (table reuse across test cases) | yes |
| 49 | 149 | 298298 | the same w d w d case 149 times | no |

## What the tests are meant to break

- Quadratic solutions (testing every half-length at each append): tests 19--31 keep S at depth 1e5--3e5 while appending.
- Solutions that test only short periods, or only periods found near the end: tests 28--35 and 42 contain squares whose half-length is up to 149991; in tests 28--30 a rejection happens at every scale.
- Solutions that decide from a matching suffix of length 2^k without comparing the two halves: tests 36--41 (the last |w| or |w|/2 letters of the two halves agree, the halves differ; the letter must be accepted).
- Solutions that do not restore their tables on deletion: tests 06--08, 21, 23--27, 31.
- Solutions that are slow to reset between test cases: tests 43--49.
- Fixed-base hashing modulo 2^64 is not attacked specifically (the classical Thue--Morse attack needs a string with squares, which S never contains).
