#!/usr/bin/env python3
"""Deterministic generator of the tests of Problem F (MEX Removal).

Usage:  python3 gen.py            writes 01.in, 02.in, ... into this folder
        python3 gen.py 14         writes only 14.in
The .ans files are produced by the reference solution:
        g++ -O2 -std=c++17 -o F ../F.cpp && for f in *.in; do ./F < $f > ${f%.in}.ans; done
"""
import itertools
import os
import random
import sys

MAXN = 200000
MAXV = 10**9
HERE = os.path.dirname(os.path.abspath(__file__))


def write(idx, cases):
    assert 1 <= len(cases) <= 10**5
    assert sum(len(a) for _, a in cases) <= MAXN
    out = [str(len(cases))]
    for d, a in cases:
        a = sorted(a)
        assert 1 <= d <= MAXV and len(a) >= 1 and 1 <= a[0] and a[-1] <= MAXV
        out.append("%d %d" % (len(a), d))
        out.append(" ".join(map(str, a)))
    with open(os.path.join(HERE, "%02d.in" % idx), "w") as f:
        f.write("\n".join(out) + "\n")


def two_paths(n, d, link1, link2):
    """Gaps 0.9d everywhere (i ~ i+2 only: two disjoint paths), except gap d after
    positions link1 and link2 (two cross edges).  The cross edges close a cycle of
    length link2 - link1 + 2 when link2 >= link1 + 2; it is odd, and it is the shortest
    odd cycle, iff link2 - link1 is odd (checked by BFS for n <= 33).  Adjacent links
    give a bipartite graph."""
    assert d % 10 == 0
    a, x = [], 1
    for i in range(n):
        a.append(x)
        x += d if i in (link1, link2) else d * 9 // 10
    return a


def clusters(n, d, count, rng, step_num=3, step_den=2):
    """count clusters of width < d/2 with centres 1.5d apart: consecutive clusters
    are completely joined, nothing else is: a bipartite graph with ~n^2/count edges."""
    a = []
    for i in range(n):
        k = i * count // n
        a.append(1 + k * d * step_num // step_den + rng.randrange(0, d // 2))
    return a


def t01():
    return [(2, [1, 2, 3, 5]), (3, [1, 3, 4, 6, 6, 8]), (9, [2, 5, 5, 6, 7, 8, 9, 9])]


def t02():  # every non-decreasing array with n <= 5, values 1..6, d = 1..3
    cases = []
    for d in (1, 2, 3):
        for n in range(1, 6):
            for a in itertools.combinations_with_replacement(range(1, 7), n):
                cases.append((d, list(a)))
    return cases


def t03():  # every non-decreasing array with n = 6, 7, values 1..7, d = 1, 2
    cases = []
    for d in (1, 2):
        for n in (6, 7):
            for a in itertools.combinations_with_replacement(range(1, 8), n):
                cases.append((d, list(a)))
    return cases


def t04():  # random small, checkable by the brute force
    rng = random.Random(4)
    cases = []
    for _ in range(15000):
        n = rng.randint(1, 12)
        d = rng.choice([1, 2, 3, 4, 5, 7, 10, 100, 1000])
        span = rng.choice([2, 3, 4, 5, 8, 12]) * d
        cases.append((d, [rng.randint(1, span) for _ in range(n)]))
    return cases


def t05():  # T = 10^5 with n = 1, 2, 3
    rng = random.Random(5)
    cases = []
    total = 0
    for i in range(100000):
        n = 1 if total + 3 + (100000 - i - 1) > MAXN else rng.randint(1, 3)
        total += n
        d = rng.choice([1, 2, 3, 5, 10, 10, 20, 10**9, 5 * 10**8][:7 if i % 20 else 9])
        span = min(MAXV, 4 * d)
        cases.append((d, [rng.randint(1, span) for _ in range(n)]))
    return cases


def t06():  # hand-made boundaries
    B = MAXV
    return [
        (1, [1]), (B, [B]), (B, [1]), (1, [B]),
        (B, [1, B]), (B - 1, [1, B]), (1, [1, B]), (1, [B - 1, B]), (1, [B - 2, B]),
        (5 * 10**8, [1, 5 * 10**8, B]), (5 * 10**8, [1, 5 * 10**8 + 1, B]),
        (5 * 10**8, [1, 5 * 10**8 + 1, B, B]),
        (333333333, [1, 333333334, 500000000, 666666667, B]),
        (250000000, [1, 250000001, 375000001, 500000001, 750000001]),  # 5-cycle 0,1,1.5,2,3
        (2, [1, 3, 4, 5, 7]),                                          # the same 5-cycle
        (2, [1, 3, 4, 5]), (2, [1, 4, 5, 7]),
        (10, two_paths(4, 10, 0, 2)), (10, two_paths(5, 10, 0, 3)),   # graph = one n-cycle
        (10, two_paths(6, 10, 0, 4)), (10, two_paths(7, 10, 0, 5)),
        (10, two_paths(100, 10, 0, 98)), (10, two_paths(101, 10, 0, 99)),
        (7, [3, 3, 3, 3]), (7, [3, 10]), (7, [3, 9]), (7, [3, 16]), (7, [3, 17]),
        (7, [3, 10, 17]), (7, [3, 10, 16]), (7, [3, 10, 17, 24]),
        (1, [1, 2, 3]), (1, [1, 1, 2, 2, 3, 3]), (1, [1, 3, 5, 7]), (1, [1, 2, 4, 5]),
        (3, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),      # steps 3,4,5: 5-cycle
        (5, list(range(2, 42, 2))),                # steps 3,4 of an AP: shortest odd cycle 7
        (1000, [1637, 1761, 3400, 3480, 4443, 5439, 5908, 6868, 7596, 8076, 9068, 9871, 10710,
                11141, 11892, 12873, 13634, 14286, 15020, 16173, 17852, 18711, 18827, 19706,
                20060]),                           # shortest odd cycle 19 (found by search)
        (1000, [1752, 2404, 2852, 4070, 4558, 5437, 5553, 6207, 6995, 7065, 7987, 8547, 9301,
                9507, 10159, 10736, 11725, 12641, 13491, 13524, 14322, 14820, 15066, 16148]),
    ]


def t07():  # two-path family, all link positions for small n: odd cycles of every length
    cases = []
    for n in range(4, 41):
        for l1 in range(0, n - 1, 3):
            for l2 in range(l1 + 1, n - 1, 2 if n % 2 else 1):
                cases.append((10, two_paths(n, 10, l1, l2)))
    rng = random.Random(7)
    rng.shuffle(cases)
    while sum(len(a) for _, a in cases) > MAXN:
        cases.pop()
    return cases


def t08():
    return [(1, list(range(1, MAXN + 1)))]


def t09():
    return [(1, [1] * MAXN)]


def t10():  # random over the whole range, d = 5e8
    rng = random.Random(10)
    return [(5 * 10**8, [rng.randint(1, MAXV) for _ in range(50000)])]


def t11():  # answer 1: blocks of width < d separated by >= 2d
    rng = random.Random(11)
    d = 100
    return [(d, [1 + (i // 50) * 3 * d + rng.randrange(0, d) for i in range(60000)])]


def t12():  # three complete clusters: ~n^2/4.5 edges, bipartite
    rng = random.Random(12)
    return [(1000, clusters(60000, 1000, 3, rng))]


def t13():  # the same with four points that close a 5-cycle
    rng = random.Random(13)
    d = 1000
    a = clusters(150000 - 4, d, 3, rng)
    return [(d, a + [1, 1 + d, 1 + 2 * d, 1 + 3 * d])]


def t14():  # one odd cycle through the whole array (length n - 1), no shorter odd cycle
    return [(10, two_paths(MAXN, 10, 0, MAXN - 3))]


def t15():  # the same with the second link moved by one: all cycles even
    return [(10, two_paths(60000, 10, 0, 60000 - 4))]


def t16():  # dense random points in [1, 3d]
    rng = random.Random(16)
    return [(1000, [rng.randint(1, 3000) for _ in range(60000)])]


def t17():  # a path of 2000 clusters, bipartite
    rng = random.Random(17)
    return [(100, clusters(60000, 100, 2000, rng))]


def t18():  # the same with two extra points in the last clusters closing a 5-cycle
    rng = random.Random(18)
    d = 100
    a = clusters(60000 - 4, d, 2000, rng)
    base = 1 + 1996 * 150
    return [(d, a + [base, base + d, base + 2 * d, base + 3 * d])]


def t19():  # 20 medium cases of mixed families
    rng = random.Random(19)
    cases = []
    for k in range(20):
        n = 5000
        kind = k % 5
        if kind == 0:
            d = rng.randint(1, 50)
            cases.append((d, [rng.randint(1, rng.randint(2, 6) * d) for _ in range(n)]))
        elif kind == 1:
            d = 10 * rng.randint(1, 20000)
            l1 = rng.randrange(0, n // 2)
            cases.append((d, two_paths(n, d, l1, rng.randrange(l1 + 1, n - 1))))
        elif kind == 2:
            d = rng.randint(2, 10**4) * 2
            cases.append((d, clusters(n, d, rng.randint(2, 60), rng)))
        elif kind == 3:
            d = rng.randint(10**5, 10**6)
            cases.append((d, [rng.randint(1, MAXV) for _ in range(n)]))
        else:
            d = rng.randint(2, 10**4) * 2
            a = clusters(n - 1, d, rng.randint(4, 60), rng)
            cases.append((d, a + [rng.randint(1, max(a))]))
    return cases


def t20():  # values at the top of the range
    rng = random.Random(20)
    return [(10**5, [MAXV - rng.randrange(0, 3 * 10**5) for _ in range(50000)])]


def t21():  # arithmetic progressions: edge set {k : d <= k*step < 2d}
    cases = []
    for step, d in [(1, 1), (1, 2), (2, 5), (1, 7), (3, 10), (7, 10), (10, 10), (9, 10),
                    (11, 10), (20, 10), (19, 10), (4, 1000), (999, 1000), (500, 1000)]:
        n = min(6000, (MAXV - 1) // step)
        cases.append((d, [1 + i * step for i in range(n)]))
    return cases


TESTS = [t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13, t14, t15, t16,
         t17, t18, t19, t20, t21]

if __name__ == "__main__":
    wanted = [int(x) for x in sys.argv[1:]] or range(1, len(TESTS) + 1)
    for i in wanted:
        write(i, TESTS[i - 1]())
