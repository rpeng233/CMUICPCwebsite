# Problem H. Perfect Puzzle: test data

> The 156 tests of this problem are not committed. Generate them locally and run the solution on them with `bash ../run_all.sh H` (see `../README.md`); `checksums.sha256` records the expected files. Sentences below about "committed" tests date from before the data was removed from the repository.

Limits: 1 second, 1024 MB, `2 <= n <= 9`.
Any valid colouring is accepted, so the `.ans` files (the output of `../H.cpp`) are only one valid answer each and outputs must be judged with the checker.

## Files

- `NNN.in` / `NNN.ans`: 156 tests (three-digit names because there are more than 99).
- `gen.py`: deterministic generator; `python3 gen.py` rewrites every `.in` in the current folder and prints the list of tests.
- `validator.py`: `python3 validator.py < NNN.in` exits with 0 exactly when the file satisfies the constraints of the statement.
- `checker.cpp`: `./checker NNN.in <output> [NNN.ans]` exits with 0 for a correct output and 1 otherwise, with the reason on stderr.
  It checks the format, that every rook stands on its own colour, that every colour is a convex four-connected region, and that the puzzle has exactly one solution (search over all placements).
  It does not use testlib and does not read the answer file.
- `brute.cpp`: for `n <= 4`, enumerates every colouring, prints the first valid one and, on stderr, the number of valid colourings.
- `check_math.py`: checks the statement and the Lemma of `../math_en/H.tex` on every placement with `n <= 7`.

## How to run

```
g++ -O2 -std=c++17 -o sol ../H.cpp
g++ -O2 -std=c++17 -o checker checker.cpp
for f in *.in; do python3 validator.py < $f && ./sol < $f > out && ./checker $f out; done
```

## Tests

In "n=k" families the colours of the rooks are a random permutation unless said otherwise.

| Tests | Target |
|---|---|
| 001 | the sample of the statement |
| 002-005 | every placement and every numbering of the rooks, n=2 |
| 006-041 | every placement and every numbering of the rooks, n=3 |
| 042-065 | every placement n=4, random colours |
| 066 | n=5 main diagonal (tree is a right path) |
| 067 | n=5 anti-diagonal (tree is a left path) |
| 068 | n=5 balanced tree |
| 069 | n=5 zigzag outside-in (tree is a zigzag path) |
| 070 | n=5 zigzag inside-out (top rook in the middle column) |
| 071 | n=5 cyclic shift by one |
| 072 | n=5 cyclic shift by n-1 |
| 073 | n=5 two diagonal blocks swapped |
| 074 | n=5 adjacent transpositions |
| 075 | n=5 top rook in the last column, rest increasing |
| 076 | n=5 bottom rook in the first column, rest increasing |
| 077-080 | n=5 random |
| 081 | n=6 main diagonal (tree is a right path) |
| 082 | n=6 anti-diagonal (tree is a left path) |
| 083 | n=6 balanced tree |
| 084 | n=6 zigzag outside-in (tree is a zigzag path) |
| 085 | n=6 zigzag inside-out (top rook in the middle column) |
| 086 | n=6 cyclic shift by one |
| 087 | n=6 cyclic shift by n-1 |
| 088 | n=6 two diagonal blocks swapped |
| 089 | n=6 adjacent transpositions |
| 090 | n=6 top rook in the last column, rest increasing |
| 091 | n=6 bottom rook in the first column, rest increasing |
| 092-095 | n=6 random |
| 096 | n=7 main diagonal (tree is a right path) |
| 097 | n=7 anti-diagonal (tree is a left path) |
| 098 | n=7 balanced tree |
| 099 | n=7 zigzag outside-in (tree is a zigzag path) |
| 100 | n=7 zigzag inside-out (top rook in the middle column) |
| 101 | n=7 cyclic shift by one |
| 102 | n=7 cyclic shift by n-1 |
| 103 | n=7 two diagonal blocks swapped |
| 104 | n=7 adjacent transpositions |
| 105 | n=7 top rook in the last column, rest increasing |
| 106 | n=7 bottom rook in the first column, rest increasing |
| 107-110 | n=7 random |
| 111 | n=8 main diagonal (tree is a right path) |
| 112 | n=8 anti-diagonal (tree is a left path) |
| 113 | n=8 balanced tree |
| 114 | n=8 zigzag outside-in (tree is a zigzag path) |
| 115 | n=8 zigzag inside-out (top rook in the middle column) |
| 116 | n=8 cyclic shift by one |
| 117 | n=8 cyclic shift by n-1 |
| 118 | n=8 two diagonal blocks swapped |
| 119 | n=8 adjacent transpositions |
| 120 | n=8 top rook in the last column, rest increasing |
| 121 | n=8 bottom rook in the first column, rest increasing |
| 122-125 | n=8 random |
| 126 | n=9 main diagonal (tree is a right path) |
| 127 | n=9 anti-diagonal (tree is a left path) |
| 128 | n=9 balanced tree |
| 129 | n=9 zigzag outside-in (tree is a zigzag path) |
| 130 | n=9 zigzag inside-out (top rook in the middle column) |
| 131 | n=9 cyclic shift by one |
| 132 | n=9 cyclic shift by n-1 |
| 133 | n=9 two diagonal blocks swapped |
| 134 | n=9 adjacent transpositions |
| 135 | n=9 top rook in the last column, rest increasing |
| 136 | n=9 bottom rook in the first column, rest increasing |
| 137-156 | n=9 random |

The largest input has 9 rows, so there are no time or memory stress tests; what the data separates is correct constructions from incorrect ones.
"Tree" is the Cartesian tree of the columns keyed by the row of their rook, which is the recursion of `../H.cpp`.
