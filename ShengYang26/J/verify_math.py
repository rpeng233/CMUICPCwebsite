#!/usr/bin/env python3
"""Checks the three claims of math_en/J.tex by program.
Exhaustive over all sequences of distinct subsets for m <= 3 (n <= 5; all n for m <= 2),
random sequences for m = 4, 5.  usage: verify_math.py"""
import itertools
import random


def less(x, y, p):
    for b in p:
        if (x >> b & 1) != (y >> b & 1):
            return (y >> b & 1) == 1
    raise AssertionError


def comparable(x, y):
    return x & y == x or x & y == y


def check(a, m, perms):
    n = len(a)
    for l in range(n):
        for r in range(l, n):
            blk = a[l:r + 1]
            anchored = 0
            for x in blk:
                ranks = {1 + sum(1 for y in blk if y != x and less(y, x, p)) for p in perms}
                is_anch = len(ranks) == 1
                assert is_anch == all(comparable(x, y) for y in blk), (a, l, r, x)  # part (1)
                anchored += is_anch
            assert anchored <= m + 1  # part (2)
    total = 0
    for i in range(n):
        j = i - 1
        while j >= 0 and comparable(a[i], a[j]):
            j -= 1
        total += i - 1 - j
    assert total <= m * (n - 1), a  # part (3)
    return total


def main():
    cnt = 0
    for m in (1, 2, 3):
        perms = list(itertools.permutations(range(m)))
        best = {}
        for n in range(1, min(1 << m, 5) + 1):
            for a in itertools.permutations(range(1 << m), n):
                t = check(list(a), m, perms)
                best[n] = max(best.get(n, 0), t)
                cnt += 1
        print("m=%d exhaustive, max of the sum in (3) by n: %s" % (m, best))
    rng = random.Random(1)
    for m in (4, 5):
        perms = list(itertools.permutations(range(m)))
        for _ in range(1500 if m == 4 else 300):
            n = rng.randint(1, 9)
            s = set()
            while len(s) < n:
                x = rng.getrandbits(m)
                if s and rng.random() < 0.6:
                    y = rng.choice(sorted(s))
                    x = (x | y) if rng.random() < 0.5 else (x & y)
                s.add(x)
            a = sorted(s)
            rng.shuffle(a)
            check(a, m, perms)
            cnt += 1
    for m in range(1, 12):  # the chain of the remark
        a = [(1 << k) - 1 for k in range(m + 1)]
        tot = sum(i for i in range(m + 1))
        assert tot == m * (m + 1) // 2 and all(comparable(x, y) for x in a for y in a)
    print("all claims hold on %d sequences" % cnt)


main()
