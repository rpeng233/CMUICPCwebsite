#!/usr/bin/env python3
"""Deterministic generator of the test inputs of Shenyang 2026 E.

Usage:  python3 gen.py [outdir]     writes 01.in, 02.in, ... (default: this folder)
The .ans files are produced by the reference solution:  ../E.cpp
"""
import os
import random
import sys

SMAX = 3000
TMAX = 3000
NMAX = 50


def split(total, parts, rng):
    """Random composition of `total` into `parts` non-negative integers."""
    cuts = sorted(rng.randint(0, total) for _ in range(parts - 1))
    cuts = [0] + cuts + [total]
    return [cuts[i + 1] - cuts[i] for i in range(parts)]


def tests():
    T = []  # list of (description, list of cases)

    # 1: the sample
    T.append(("sample of the statement", [[0, 1], [1, 3, 7, 15, 31]]))

    # 2: all arrays with n <= 4 and entries <= 2 (120 cases), then all n <= 2, entries <= 6
    cs = []
    for n in range(1, 5):
        for code in range(3 ** n):
            cs.append([(code // 3 ** j) % 3 for j in range(n)])
    for x in range(7):
        cs.append([x])
    for x in range(7):
        for y in range(7):
            cs.append([x, y])
    T.append(("exhaustive: all n<=4 with a_i<=2, all n<=2 with a_i<=6", cs))

    # 3: random small
    rng = random.Random(3)
    cs = []
    for _ in range(400):
        n = rng.randint(1, 6)
        cs.append(split(rng.randint(0, 7), n, rng))
    T.append(("400 random small cases (n<=6, S<=7)", cs))

    # 4: n = 1 for every a_1 = 0..76 (sum 2926), answer 1 + a_1/2
    T.append(("n=1, a_1 = 0..76", [[x] for x in range(77)]))

    # 5: n = 1, a_1 = 3000
    T.append(("n=1, a_1=3000 (maximum a_i)", [[SMAX]]))

    # 6: T = 3000, every S = 0, n = 50
    T.append(("T=3000, n=50, all a_i=0 (answers 1..50)", [[0] * NMAX for _ in range(TMAX)]))

    # 7: T = 3000, every S = 1, n = 50, the 1 at a random place
    rng = random.Random(7)
    cs = []
    for _ in range(TMAX):
        a = [0] * NMAX
        a[rng.randrange(NMAX)] = 1
        cs.append(a)
    T.append(("T=3000, n=50, S=1 each", cs))

    # 8: T = 3000, n = 1, mixture of 0 and 1 and 2
    rng = random.Random(8)
    cs = [[1] for _ in range(1000)] + [[2] for _ in range(1000)] + [[0] for _ in range(1000)]
    rng.shuffle(cs)
    T.append(("T=3000, n=1, a_1 in {0,1,2}", cs))

    # 9: worst case for O(n S^2): everything at the last level
    T.append(("n=50, a=(0,...,0,3000): worst case of the intended O(nS^2)", [[0] * 49 + [SMAX]]))

    # 10: everything at the first level
    T.append(("n=50, a=(3000,0,...,0)", [[SMAX] + [0] * 49]))

    # 11: everything in the middle
    T.append(("n=50, a_25=3000", [[0] * 24 + [SMAX] + [0] * 25]))

    # 12: both ends
    T.append(("n=50, a_1=a_50=1500", [[1500] + [0] * 48 + [1500]]))

    # 13: uniform
    T.append(("n=50, all a_i=60", [[60] * NMAX]))

    # 14: increasing
    a = [i * SMAX // (NMAX * (NMAX + 1) // 2) for i in range(1, NMAX + 1)]
    a[-1] += SMAX - sum(a)
    T.append(("n=50, a_i increasing, S=3000", [a]))

    # 15: decreasing
    T.append(("n=50, a_i decreasing, S=3000", [a[::-1]]))

    # 16: random composition, max
    rng = random.Random(16)
    T.append(("n=50, random composition of 3000", [split(SMAX, NMAX, rng)]))

    # 17: a_49 = 1, a_50 = 2999 (level n-1 non-empty under the heavy last level)
    T.append(("n=50, a_49=1, a_50=2999", [[0] * 48 + [1, 2999]]))

    # 18: n = 2 with large values
    T.append(("n=2, a=(1500,1500)", [[1500, 1500]]))

    # 19: n = 2, (0, 3000)
    T.append(("n=2, a=(0,3000)", [[0, SMAX]]))

    # 20: n = 3 thirds
    T.append(("n=3, a=(1000,1000,1000)", [[1000, 1000, 1000]]))

    # 21: alternating 0 / 120
    T.append(("n=50, a alternating 0,120", [[0, 120] * 25]))

    # 22: alternating 120 / 0
    T.append(("n=50, a alternating 120,0", [[120, 0] * 25]))

    # 23: one big case hidden among 2999 empty ones (per-test reinitialisation cost)
    cs = [[0] * NMAX for _ in range(TMAX)]
    cs[1777] = [0] * 49 + [SMAX]
    T.append(("T=3000: 2999 cases with S=0 and one a=(0,...,0,3000)", cs))

    # 24: 30 cases with S = 100 each, random shapes
    rng = random.Random(24)
    cs = [split(100, rng.randint(1, NMAX), rng) for _ in range(30)]
    T.append(("30 cases with S=100, random n", cs))

    # 25: 3 cases with S = 1000, heavy tails
    T.append(("3 cases with S=1000: tail-heavy, head-heavy, n=50 uniform 20",
              [[0] * 49 + [1000], [1000] + [0] * 49, [20] * 50]))

    # 26: random medium, many tests
    rng = random.Random(26)
    cs = []
    left = SMAX
    while left > 0 and len(cs) < TMAX:
        s = min(left, rng.randint(0, 40))
        cs.append(split(s, rng.randint(1, NMAX), rng))
        left -= s
    T.append(("random cases with S<=40 until the total reaches 3000", cs))

    # 27: geometric
    a = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
    T.append(("n=12, powers of two then 953", [a + [SMAX - sum(a)]]))

    # 28: two heavy adjacent levels at the end
    T.append(("n=50, a_49=a_50=1500", [[0] * 48 + [1500, 1500]]))

    # 29: 1 in each of the first 49 levels, rest in the last
    T.append(("n=50, a=(1,...,1,2951)", [[1] * 49 + [SMAX - 49]]))

    # 30: n = 50 with S just 50 * 1 and T = 60
    T.append(("T=60, n=50, all a_i=1", [[1] * NMAX for _ in range(60)]))
    return T


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    for idx, (desc, cases) in enumerate(tests(), 1):
        assert 1 <= len(cases) <= TMAX and sum(map(sum, cases)) <= SMAX, desc
        with open(os.path.join(out, "%02d.in" % idx), "w") as f:
            f.write("%d\n" % len(cases))
            for a in cases:
                assert 1 <= len(a) <= NMAX and min(a) >= 0
                f.write("%d\n%s\n" % (len(a), " ".join(map(str, a))))
        if "--list" in sys.argv:
            print("| %02d | %s |" % (idx, desc))


main()
