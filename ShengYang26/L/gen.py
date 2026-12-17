#!/usr/bin/env python3
"""Deterministic generator of the test inputs of Problem L (Picky Editor I).

usage: python3 gen.py [outdir]     writes 01.in ... into outdir (default: .)
Answers: for f in *.in; do ../L_binary < $f > ${f%.in}.ans; done  (see README)
"""
import itertools
import os
import random
import sys

LIM = 10 ** 6
LET = "abcdefghijklmnopqrstuvwxyz"


def rnd_ops(rng, n, alpha, p_del):
    return "".join("-" if rng.random() < p_del else rng.choice(alpha) for _ in range(n))


def t01(rng):  # the sample
    return ["aa", "abab-", "--", "abcabc", "icpc-ec-shenyang"]


def t02(rng):
    return ["a"]


def t03(rng):
    return ["-"]


def t04(rng):  # every operation string over {a,b,c,-} of length 1..6
    return ["".join(p) for k in range(1, 7) for p in itertools.product("abc-", repeat=k)]


def t05(rng):  # two letters: almost every append is rejected
    return [rnd_ops(rng, rng.randint(1, 20), "ab", rng.choice([0.0, 0.2, 0.5])) for _ in range(3000)]


def t06(rng):  # three letters
    return [rnd_ops(rng, rng.randint(1, 40), "abc", rng.choice([0.0, 0.1, 0.3, 0.6])) for _ in range(3000)]


def t07(rng):  # full alphabet, medium lengths
    return [rnd_ops(rng, rng.randint(1, 300), LET, rng.choice([0.0, 0.05, 0.3, 0.5])) for _ in range(1000)]


def t08(rng):  # a deletion is not an undo of the last (possibly rejected) operation
    res = ["aa-", "aba-", "abb-", "abab--", "abcc-", "abca-", "abcb--", "aab--", "aaaa-", "abababab---"]
    for _ in range(3000):
        s = []
        for _ in range(rng.randint(1, 12)):
            s.append(rng.choice("ab") * rng.randint(1, 4))  # rejected repeats
            s.append("-" * rng.randint(0, 2))
        res.append("".join(s))
    return res


def t09(rng):  # length-3 palindromes only (no equal adjacent operations)
    res = ["aba", "abab", "abcb", "abcbc", "abcab", "abcac", "ababababab", "abcbabcba"]
    for _ in range(3000):
        n = rng.randint(3, 30)
        s = [rng.choice("abcd")]
        while len(s) < n:
            c = rng.choice("abcd")
            if c != s[-1]:
                s.append(c)
        res.append("".join(s))
    return res


def t10(rng):  # length-2 palindromes only: runs of one letter between distinct blocks
    res = ["aa", "abb", "abcc", "abccc", "zz", "azz", "abcabcc"]
    for _ in range(3000):
        res.append("".join(c * rng.randint(1, 3) for c in rng.sample(LET, rng.randint(1, 8))))
    return res


def t11(rng):  # a deleted letter must not block a later append (stale stack cells)
    res = ["ab-b", "abc-c", "abc--c", "abc--b", "abc---c", "abc-b", "ab-a", "abc--a", "a-a", "ab--b", "ab--a",
           "abc---a", "abc---b", "abcd--c", "abcd--d", "abcd--b", "abcd---c", "ab-ba", "abc-ca"]
    for _ in range(3000):
        s = []
        for _ in range(rng.randint(1, 10)):
            s.append(rnd_ops(rng, rng.randint(1, 5), "abc", 0.0))
            s.append("-" * rng.randint(1, 4))
            s.append(rng.choice("abc"))
        res.append("".join(s))
    return res


def t12(rng):  # many deletions on an empty string (index underflow)
    res = ["--", "-a", "--a", "---a---", "a--a", "a---b", "-a-a-a-", "ab----ab", "-" * 50, "-" * 49 + "z"]
    for _ in range(2000):
        res.append(rnd_ops(rng, rng.randint(1, 30), "abz", 0.75))
    return res


def t13(rng):  # one test, n = 10^6, nothing rejected: output of length 10^6
    return ["abc" * (LIM // 3) + "a"]


def t14(rng):  # one test, n = 10^6, random letters with 45% deletions
    return [rnd_ops(rng, LIM, LET, 0.45)]


def t15(rng):  # all a / all hyphens / push 1.5*10^5 then delete more than that
    k = 150000
    return ["a" * 200000, "-" * 199999, ("abcdefghijklmnopqrstuvwxyz" * 8000)[:k] + "-" * (k + 1)]


def t16(rng):  # T = 10^6 tests of one operation each (per-test overhead, output flushing)
    return [rng.choice("-az" + LET) for _ in range(LIM)]


def t17(rng):  # about 6*10^4 tiny tests, most of them ending empty
    res = []
    total = 0
    while total < 150000:
        s = rnd_ops(rng, rng.randint(1, 4), "ab", 0.4)
        res.append(s)
        total += len(s)
    return res


def t18(rng):  # long kept string, then 2.5*10^5 times "delete, append": kills O(|S|) work per operation
    k = 100000
    body = []
    while len(body) < k:
        c = rng.choice("abcd")
        if (not body or body[-1] != c) and (len(body) < 2 or body[-2] != c):
            body.append(c)
    return ["".join(body) + "".join("-" + rng.choice("abcd") for _ in range(250000))]


def t19(rng):  # sawtooth of growing amplitude: push i letters, delete i-1, for i = 1, 2, ...
    s = []
    total = 0
    i = 1
    while total + 2 * i - 1 <= 300000:
        s.append("".join(LET[(j + i) % 26] for j in range(i)))
        s.append("-" * (i - 1))
        total += 2 * i - 1
        i += 1
    return ["".join(s)]


def t20(rng):  # whole alphabet cyclically, both orders, first/last letters, 26 tests
    res = [LET * 300, LET[::-1] * 300, "az" * 500, "zay" * 500, "zzzzzzzzzz", "yzyzyzyz", "z-z-z-z"]
    for c in LET:
        res.append(c + c + "-" + c)
    return res


def t21(rng):  # mixed test sizes: a few long tests among thousands of short ones
    res = []
    for _ in range(4):
        res.append(rnd_ops(rng, 20000, "abc", rng.choice([0.1, 0.3])))
    for _ in range(5000):
        res.append(rnd_ops(rng, rng.randint(1, 8), "abcd", 0.25))
    rng.shuffle(res)
    return res


TESTS = [t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13, t14, t15, t16, t17, t18, t19, t20, t21]


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for i, f in enumerate(TESTS, 1):
        rng = random.Random(20261115 * 100 + i)
        cases = f(rng)
        assert 1 <= len(cases) <= LIM and sum(map(len, cases)) <= LIM and all(cases), f.__name__
        with open(os.path.join(out, "%02d.in" % i), "w") as fh:
            fh.write("%d\n" % len(cases))
            fh.write("\n".join(cases))
            fh.write("\n")


if __name__ == "__main__":
    main()
