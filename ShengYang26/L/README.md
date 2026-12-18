# Problem L. Picky Editor I: test data

> The 21 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh L` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 1 second (official statement; the QOJ / UCup mirror allows 2 s), 1024 MB.
The answer is unique, so outputs are compared exactly (no checker).

Files

- `NN.in` / `NN.ans`: 21 tests, about 9.9 MB in total.
- `gen.py`: deterministic generator (fixed seeds); `python3 gen.py .` rewrites every `NN.in`.
- `validator.py`: `python3 validator.py *.in` checks every input against the constraints
  (1 <= T <= 10^6, T non-empty lines over `[a-z-]`, sum of lengths <= 10^6, strict whitespace).
- `brute.cpp`: literal simulation; after each append it tests every substring of length >= 2
  for being a palindrome. Usable on the tests with short operation strings only.

Regenerating the answers:

    g++ -O2 -std=c++17 -o sol ../L.cpp
    python3 gen.py . && python3 validator.py *.in
    for f in *.in; do ./sol < $f > ${f%.in}.ans; done

Tests

| test | T | sum n | content / target |
|------|---|-------|------------------|
| 01 | 5 | 31 | the sample of the statement |
| 02 | 1 | 1 | a single append |
| 03 | 1 | 1 | a single deletion on the empty string |
| 04 | 5460 | 30948 | every operation string over `{a,b,c,-}` of length 1..6 |
| 05 | 3000 | ~32k | random, two letters (almost every append rejected), 0/20/50% deletions |
| 06 | 3000 | ~61k | random, three letters, 0..60% deletions |
| 07 | 1000 | ~150k | random, 26 letters, lengths up to 300 |
| 08 | 3010 | ~69k | runs of rejected appends followed by deletions: breaks "a hyphen undoes the last operation" |
| 09 | 3008 | ~49k | no two equal adjacent operations: only length-3 palindromes; breaks "compare with the last letter only" |
| 10 | 3007 | ~27k | runs of one letter between distinct letters: only length-2 palindromes; breaks "compare with the second-last letter only" |
| 11 | 3019 | ~107k | delete, then append a letter equal to a deleted one: breaks stacks that keep stale cells |
| 12 | 2010 | ~31k | 75% deletions, long runs of deletions on the empty string: index underflow |
| 13 | 1 | 10^6 | `abcabc...`: nothing rejected, output of length 10^6 |
| 14 | 1 | 10^6 | random 26 letters, 45% deletions, n maximal |
| 15 | 3 | ~7*10^5 | 2*10^5 times `a`; 199999 hyphens; 1.5*10^5 appends then 150001 deletions (answer `-`) |
| 16 | 10^6 | 10^6 | T maximal, one operation per test: per-test initialisation and unbuffered output |
| 17 | ~6*10^4 | ~1.5*10^5 | tiny tests over `{a,b,-}`, most of them ending empty |
| 18 | 1 | 600000 | kept string of length 10^5, then 2.5*10^5 times "delete, append": breaks O(length of S) work per operation |
| 19 | 1 | ~3*10^5 | sawtooth: push i letters, delete i-1, i = 1, 2, ... |
| 20 | 33 | ~18k | whole alphabet cyclically in both orders, letters `a`, `y`, `z` at the ends of the range |
| 21 | 5004 | ~103k | four tests of length 20000 shuffled among 5000 short ones |

Verification

- `L.cpp` equals `brute.cpp` on tests 01-12 and 17, on all 349524 operation strings over
  `{a,b,c,-}` of length 1..9, on all 78125 strings over `{a,b,c,d,-}` of length 7, and on
  300000 random strings of length 1..60 (alphabets of 2, 3, 4 and 26 letters).
- An independent Python simulation agrees with the answers of all tests except 13, 14, 16
  (not run there).
- Three wrong solutions (hyphen as undo; length-2 check only; length-3 check only) each fail
  at least ten of the tests.
- Worst running time of `L.cpp` (g++ -O2): below 0.01 s on every test, at most 7.5 MB of memory.
