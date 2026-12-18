| 01 | 5 | 31 | sample |
| 02 | 1 | 1 | n = 1, a letter |
| 03 | 1 | 1 | n = 1, a hyphen |
| 04 | 29523 | 250959 | exhaustive: every operation string over {a,b,-} of length <= 9 |
| 05 | 21844 | 145636 | exhaustive: every operation string over {a,b,c,-} of length <= 7 |
| 06 | 6000 | 96736 | many small random and suffix-retyping cases |
| 07 | 40 | 24000 | 40 cases of length 600: suffix re-typing over 3 letters |
| 08 | 30 | 24000 | 30 cases of length 800: suffix re-typing over 5 letters |
| 09 | 1 | 300000 | random over 2 letters (S never exceeds aba) |
| 10 | 1 | 300000 | random over 3 letters, few deletions |
| 11 | 1 | 300000 | random over 4 letters, few deletions |
| 12 | 1 | 300000 | random over 26 letters, no deletion: S grows to about n |
| 13 | 1 | 300000 | random over 26 letters, 30% deletions |
| 14 | 1 | 300000 | random over 26 letters, more deletions than letters (S empties often) |
| 15 | 1 | 300000 | only hyphens, maximum length |
| 16 | 1 | 300000 | one letter repeated: everything after the first is rejected |
| 17 | 1 | 300000 | abcabc...: greedy cycle, long run of rejections |
| 18 | 1 | 300000 | abcdabcd... |
| 19 | 1 | 300000 | square-free ternary word of length 3e5: every letter accepted (maximum depth, kills O(n^2)) |
| 20 | 1 | 300000 | the same word on other letters |
| 21 | 1 | 300000 | depth 1e5, then delete / re-type the last letter 1e5 times |
| 22 | 1 | 300000 | depth 1e5, then 2e5 appends that are all rejected or accepted once |
| 23 | 1 | 300000 | depth 1.5e5, delete half, type a different square-free word |
| 24 | 1 | 300000 | type 1.5e5 letters, delete them all: answer is empty |
| 25 | 1 | 299999 | type 1.5e5 letters, delete all but one |
| 26 | 1 | 300000 | zig-zag (3 letters, 2 deletions) along a square-free word |
| 27 | 1 | 297998 | random long up/down moves along a square-free word |
| 28 | 1 | 300000 | nested W_{i+1} = W_i s W_i, base 17: rejections with half-lengths 18, 37, ..., about 1.5e5 |
| 29 | 1 | 300000 | nested, base 1: squares of half-length 2^i |
| 30 | 1 | 293054 | nested, base 4577 |
| 31 | 1 | 299992 | w d w d with |w| = 149990: the second d closes one square of half-length |w|+1; then small edits and d again |
| 32 | 1 | 200018 | w d w d with |w| = 100003: the second d closes one square of half-length |w|+1; then small edits and d again |
| 33 | 1 | 131084 | w d w d with |w| = 65536: the second d closes one square of half-length |w|+1; then small edits and d again |
| 34 | 1 | 131082 | w d w d with |w| = 65535: the second d closes one square of half-length |w|+1; then small edits and d again |
| 35 | 1 | 65550 | w d w d with |w| = 32769: the second d closes one square of half-length |w|+1; then small edits and d again |
| 36 | 1 | 298012 | near-square w d w' d, w' differs from w in its first letter (|w| = 149000): d must be accepted |
| 37 | 1 | 298012 | near-square, w' differs from w in the middle letter (|w| = 149000) |
| 38 | 1 | 140014 | near-square w d w' d, w' differs from w in its first letter (|w| = 70001): d must be accepted |
| 39 | 1 | 140014 | near-square, w' differs from w in the middle letter (|w| = 70001) |
| 40 | 1 | 8206 | near-square w d w' d, w' differs from w in its first letter (|w| = 4097): d must be accepted |
| 41 | 1 | 8206 | near-square, w' differs from w in the middle letter (|w| = 4097) |
| 42 | 1 | 230084 | w de w de w: periods of length |w|+2 |
| 43 | 300000 | 300000 | T = 3e5, every case a single letter |
| 44 | 300000 | 300000 | T = 3e5, every case a single hyphen |
| 45 | 300000 | 300000 | T = 3e5, random single characters |
| 46 | 100000 | 300000 | T = 1e5, length 3 |
| 47 | 28000 | 294544 | about 2.8e4 short cases |
| 48 | 190 | 299782 | mixed cases of length <= 3000 (table reuse across test cases) |
| 49 | 149 | 298298 | the same w d w d case 149 times |
