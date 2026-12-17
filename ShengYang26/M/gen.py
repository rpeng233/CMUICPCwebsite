#!/usr/bin/env python3
"""Deterministic test generator for Problem M (Picky Editor II).

    python3 gen.py            writes 01.in, 02.in, ... into this folder
    python3 gen.py stress S   prints one small random input (seed S) to stdout

The .ans files are produced by the solution (see README.md).
"""
import os
import random
import sys

LIM = 300000
HERE = os.path.dirname(os.path.abspath(__file__))


def ternary(n, letters="abc"):
    """Prefix of length n of the square-free fixed point of a->abc, b->ac, c->b."""
    w = "a"
    img = {"a": "abc", "b": "ac", "c": "b"}
    while len(w) < n:
        w = "".join(img[ch] for ch in w)
    tr = {"a": letters[0], "b": letters[1], "c": letters[2]}
    return "".join(tr[ch] for ch in w[:n])


def simulate(ops):
    """Reference simulation, quadratic; only for small strings."""
    s = []
    for ch in ops:
        if ch == "-":
            if s:
                s.pop()
            continue
        s.append(ch)
        m = len(s)
        if any(s[m - 2 * p:m - p] == s[m - p:] for p in range(1, m // 2 + 1)):
            s.pop()
    return "".join(s)


def nested(base_len, seps, letters="abc"):
    """W_0 = square-free word, W_{i+1} = W_i s_i W_i with a new letter s_i.
    After every completed W_i s_i W_i the letter s_i is tried again; it would
    close a square of half-length |W_i|+1 and must be rejected."""
    ops = ternary(base_len, letters)
    for s in seps:
        ops = ops + s + ops + s
    return ops


def rnd_ops(rng, n, alpha, phyph):
    return "".join("-" if rng.random() < phyph else rng.choice(alpha) for _ in range(n))


def guided(rng, n, alpha, phyph, pcopy):
    """Random case that follows the current content: sometimes re-types a
    suffix of S (which creates long squares), sometimes random letters."""
    ops = []
    s = []

    def feed(chunk):
        for ch in chunk:
            ops.append(ch)
            if ch == "-":
                if s:
                    s.pop()
                continue
            s.append(ch)
            m = len(s)
            if any(s[m - 2 * p:m - p] == s[m - p:] for p in range(1, m // 2 + 1)):
                s.pop()

    while len(ops) < n:
        r = rng.random()
        if r < phyph:
            feed("-" * rng.randint(1, 3))
        elif r < phyph + pcopy and s:
            k = rng.randint(1, len(s))
            feed(s[len(s) - k:])
        else:
            feed(rng.choice(alpha))
    return "".join(ops[:n])


def stress(seed):
    rng = random.Random(seed)
    t = rng.randint(1, 6)
    cases = []
    for _ in range(t):
        n = rng.randint(1, rng.choice([4, 10, 30, 80]))
        alpha = "abcdefgh"[:rng.randint(1, 6)]
        if rng.random() < 0.5:
            cases.append(rnd_ops(rng, n, alpha, rng.choice([0, 0.1, 0.3, 0.6])))
        else:
            cases.append(guided(rng, n, alpha, rng.choice([0, 0.1, 0.3]), rng.choice([0.1, 0.3, 0.6])))
    return cases


def build():
    rng = random.Random(20261115)
    tests = []

    def add(cases, what):
        assert 1 <= len(cases) <= LIM and all(len(c) >= 1 for c in cases)
        assert sum(len(c) for c in cases) <= LIM, what
        tests.append((cases, what))

    add(["aa", "abab-", "--", "abcabc", "icpc-ec-shenyang"], "sample")
    add(["a"], "n = 1, a letter")
    add(["-"], "n = 1, a hyphen")
    for alpha, top in (("ab-", 9), ("abc-", 7)):
        ex = []
        for ln in range(1, top + 1):
            for x in range(len(alpha) ** ln):
                s = ""
                for _ in range(ln):
                    s += alpha[x % len(alpha)]
                    x //= len(alpha)
                ex.append(s)
        add(ex, "exhaustive: every operation string over {%s} of length <= %d" % (",".join(alpha), top))
    add([c for sd in range(2500) for c in stress(10**6 + sd)][:6000], "many small random and suffix-retyping cases")
    add([guided(rng, 600, "abc", 0.1, 0.4) for _ in range(40)], "40 cases of length 600: suffix re-typing over 3 letters")
    add([guided(rng, 800, "abcde", 0.05, 0.3) for _ in range(30)], "30 cases of length 800: suffix re-typing over 5 letters")
    add([rnd_ops(rng, LIM, "ab", 0.2)], "random over 2 letters (S never exceeds aba)")
    add([rnd_ops(rng, LIM, "abc", 0.05)], "random over 3 letters, few deletions")
    add([rnd_ops(rng, LIM, "abcd", 0.02)], "random over 4 letters, few deletions")
    add([rnd_ops(rng, LIM, "abcdefghijklmnopqrstuvwxyz", 0.0)], "random over 26 letters, no deletion: S grows to about n")
    add([rnd_ops(rng, LIM, "abcdefghijklmnopqrstuvwxyz", 0.3)], "random over 26 letters, 30% deletions")
    add([rnd_ops(rng, LIM, "abcdefghijklmnopqrstuvwxyz", 0.55)], "random over 26 letters, more deletions than letters (S empties often)")
    add(["-" * LIM], "only hyphens, maximum length")
    add(["a" * LIM], "one letter repeated: everything after the first is rejected")
    add([("abc" * LIM)[:LIM]], "abcabc...: greedy cycle, long run of rejections")
    add([("abcd" * LIM)[:LIM]], "abcdabcd...")
    add([ternary(LIM)], "square-free ternary word of length 3e5: every letter accepted (maximum depth, kills O(n^2))")
    add([ternary(LIM, "zqm")], "the same word on other letters")
    w = ternary(100000)
    add([w + ("-" + w[-1]) * 100000], "depth 1e5, then delete / re-type the last letter 1e5 times")
    add([w + ("c" if w[-1] != "c" else "b") * 200000], "depth 1e5, then 2e5 appends that are all rejected or accepted once")
    w = ternary(150000)
    add([w + "-" * 75000 + ternary(75000, "bca")], "depth 1.5e5, delete half, type a different square-free word")
    add([w + "-" * 150000], "type 1.5e5 letters, delete them all: answer is empty")
    add([w + "-" * 149999], "type 1.5e5 letters, delete all but one")
    # zig-zag: grow by 3, shrink by 2 over a square-free word: every position is rewritten
    t = ternary(LIM)
    ops, depth = [], 0
    while sum(map(len, ops)) + 5 <= LIM:
        ops.append(t[depth:depth + 3] + "--")
        depth += 1
    add(["".join(ops)], "zig-zag (3 letters, 2 deletions) along a square-free word")
    ops, depth, tot = [], 0, 0
    while True:
        up = rng.randint(1, 2000)
        down = rng.randint(0, min(depth + up, 1500))
        if tot + up + down > LIM:
            break
        ops.append(t[depth:depth + up] + "-" * down)
        depth += up - down
        tot += up + down
    add(["".join(ops)], "random long up/down moves along a square-free word")
    # squares of every scale
    add([nested(17, "defghijklmnopq")[:LIM]], "nested W_{i+1} = W_i s W_i, base 17: rejections with half-lengths 18, 37, ..., about 1.5e5")
    add([nested(1, "defghijklmnopqrstu")[:LIM]], "nested, base 1: squares of half-length 2^i")
    add([nested(4577, "defghi")[:LIM]], "nested, base 4577")
    for p in (149990, 100003, 65536, 65535, 32769):
        w = ternary(p)
        add([w + "d" + w + "d" + "-" + "d" + "e" + "-" * 3 + w[-3:] + "d"],
            "w d w d with |w| = %d: the second d closes one square of half-length |w|+1; then small edits and d again" % p)
    for p in (149000, 70001, 4097):
        w = ternary(p)
        w2 = "e" + w[1:]
        add([w + "d" + w2 + "d" + w[:10]], "near-square w d w' d, w' differs from w in its first letter (|w| = %d): d must be accepted" % p)
        mid = p // 2
        w3 = w[:mid] + "e" + w[mid + 1:]
        add([w + "d" + w3 + "d" + w[:10]], "near-square, w' differs from w in the middle letter (|w| = %d)" % p)
    # x y x: the word itself retyped after a short gap, and overlapping retypes
    w = ternary(99990)
    add([w + "de" + w + "de" + w[:30000] + "-" * 100], "w de w de w: periods of length |w|+2")
    # many test cases
    add(["a"] * LIM, "T = 3e5, every case a single letter")
    add(["-"] * LIM, "T = 3e5, every case a single hyphen")
    add([rng.choice("ab-") for _ in range(LIM)], "T = 3e5, random single characters")
    add([rnd_ops(rng, 3, "abc-", 0.25) for _ in range(100000)], "T = 1e5, length 3")
    add([rnd_ops(rng, rng.randint(1, 20), "abc", 0.15) for _ in range(28000)][:28000], "about 2.8e4 short cases")
    cs, tot = [], 0
    while True:
        ln = rng.randint(1, 3000)
        if tot + ln > LIM:
            break
        kind = rng.randint(0, 3)
        if kind == 0:
            cs.append(rnd_ops(rng, ln, "abc", 0.1))
        elif kind == 1:
            cs.append(ternary(ln, rng.choice(["abc", "bca", "xyz"])))
        elif kind == 2:
            cs.append(nested(3, "defghijklm")[:ln])
        else:
            cs.append(rnd_ops(rng, ln, "abcdefgh", 0.4))
        tot += ln
    add(cs, "mixed cases of length <= 3000 (table reuse across test cases)")
    w = ternary(1000)
    add([w + "d" + w + "d"] * 149, "the same w d w d case 149 times")
    return tests


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "stress":
        cs = stress(int(sys.argv[2]))
        sys.stdout.write("%d\n%s\n" % (len(cs), "\n".join(cs)))
        sys.exit(0)
    tests = build()
    for i, (cases, what) in enumerate(tests, 1):
        with open(os.path.join(HERE, "%02d.in" % i), "w") as f:
            f.write("%d\n%s\n" % (len(cases), "\n".join(cases)))
    with open(os.path.join(HERE, "tests.md"), "w") as f:
        for i, (cases, what) in enumerate(tests, 1):
            f.write("| %02d | %d | %d | %s |\n" % (i, len(cases), sum(map(len, cases)), what))
    print(len(tests), "tests written")
