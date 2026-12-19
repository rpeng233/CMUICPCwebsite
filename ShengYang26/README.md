# The 2026 ICPC Asia Shenyang Regional Contest

Problems A–M of [QOJ contest 4926](https://qoj.ac/contest/4926) (The 5th Universal Cup, Stage 9: Grand Prix of Shenyang).

| file | content |
|------|---------|
| `probs_en.tex/.pdf`, `probs_cn.tex/.pdf` | the 13 statements in English (fragments in `stmt_en/`, transcribed from `statements_official.pdf`) and in Chinese (`stmt_cn/`, translated here); figures in `figs/` |
| `probs_math_en.tex/.pdf`, `probs_math_cn.tex/.pdf` | mathematical problems taken from the problems and their solutions, one entry per statement (fragments in `math_en/`, `math_cn/`), with proofs and IMO-Shortlist-scale labels |
| `probs_algo_en.tex/.pdf`, `probs_algo_cn.tex/.pdf` | each problem without its story, with bounds, target complexity and a solution outline giving the main steps (fragments in `algo_en/`, `algo_cn/`) |
| `X.cpp` | C++17 solution of Problem X |
| `X/` | generator, validator, brute force and README of Problem X; `checker.cpp` for B and H (the output is not unique), `interactor.cpp` and `run.py` for I (interactive) |
| `run_all.sh` | generates all test data and runs every solution on it |

The solutions, the test data and the proofs were written by Devin (Cognition AI), not by the problem setters, and nothing was submitted to the judge.

## Test data: generate it locally, then run everything

No `.in` / `.ans` file is committed (the full set is about 500 MB). The generators are deterministic, so the data is the same on every machine. From this folder:

```
bash run_all.sh            # every problem, about 5 minutes
bash run_all.sh A G K      # only some problems
```

It needs `g++` (C++17), `python3` and `sha256sum`. It first deletes every `X/NN.in` and `X/NN.ans` (file names starting with a digit), so keep your own tests under other names. For each problem X it

1. compiles `X.cpp` into `build/`;
2. runs the generator of `X/`, which writes `X/01.in`, `X/02.in`, ...;
3. checks every input with `X/validator.py`;
4. runs the solution on every input and writes `X/NN.ans` (B and H: the output is checked by `checker.cpp`; I: `gen.py` writes the answers and `run.py` plays every test against `interactor.cpp` with every opponent strategy);
5. compares the files with `X/checksums.sha256`: the inputs of every problem, and the answers of every problem except B and H.

One line is printed per problem, for example

```
K: tests=58 invalid=0 failed=0 checksums=ok worst=1051ms
```

and `ALL OK` at the end when every line has `invalid=0 failed=0 checksums=ok`. `worst` is the longest run of the solution on one test.

A checksum mismatch on an `.ans` file means the solution's output changed; after an intended change of a solution or generator, `bash run_all.sh --record` rewrites the checksum files (only for problems with no invalid input and no failed run).

The brute forces and stress scripts of each problem are described in `X/README.md`.

| problem | tests | time limit |
|---------|------:|-----------:|
| A Minimalism | 29 | 1.5 seconds |
| B Oddly Covered | 62 | 2 seconds |
| C To Cache, or Not to Cache | 26 | 1.5 seconds |
| D Prefix Extrema | 16 | 1 second |
| E Scratch Your Way Up | 30 | 5 seconds |
| F MEX Removal | 21 | 1 second |
| G Winding Number | 40 | 3 seconds |
| H Perfect Puzzle | 156 | 1 second |
| I Average Game | 24 | 2 seconds |
| J Lupus I | 34 | 4 seconds |
| K Lupus II | 58 | 5 seconds |
| L Picky Editor I | 21 | 1 second |
| M Picky Editor II | 49 | 2 seconds |

## Documents

Every document comes in an English (`_en`) and a Chinese (`_cn`) version; a change to one is made to the other in the same commit. Build each with `lualatex` twice (the `_cn` versions need `luatexja` and the font Noto Serif CJK SC, Debian/Ubuntu package `fonts-noto-cjk-extra`).
