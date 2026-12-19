#!/usr/bin/env python3
# Check of the statement of math_en/G.tex on small cases, in exact arithmetic:
# points on a circle of circumference 1 (multiples of 1/M, M odd, so that no
# two are opposite); max over all tours of turns(p) == depth, and the tour of
# the proof (blocks of step `depth`) attains it.
import sys, random
from fractions import Fraction as F
from itertools import permutations
from math import gcd

def frac(u): return u - (u.numerator // u.denominator)
def step(a, b):
    d = frac(b - a)
    return d if d < F(1, 2) else d - 1

def turns(xs, p):
    return sum(step(xs[p[i]], xs[p[(i + 1) % len(p)]]) for i in range(len(p)))

def half(xs, t):
    return sum(1 for x in xs if 0 < frac(x - t) < F(1, 2))

def depth(xs):
    crit = sorted(set([frac(x) for x in xs] + [frac(x + F(1, 2)) for x in xs]))
    cand = list(crit) + [(crit[i] + crit[i + 1]) / 2 for i in range(len(crit) - 1)] + [(crit[-1] + crit[0] + 1) / 2]
    return min(half(xs, t) for t in cand), cand

def construct(xs):
    n = len(xs)
    d, cand = depth(xs)
    if d == 0: return list(range(n)), 0
    t = next(t for t in cand if half(xs, t) == d and all(frac(x - t) not in (0, F(1, 2)) for x in xs))
    order = sorted(range(n), key=lambda i: frac(xs[i] - t - F(1, 2)))
    g = gcd(n, d)
    tour = []
    for i in range(g - 1, -1, -1):
        for j in range(1, n // g + 1):
            tour.append(order[(i + j * d) % n])
    assert sorted(tour) == list(range(n))
    return tour, d

def main():
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    cases = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    big = 0
    for it in range(cases):
        n = random.randint(2, 8)
        M = random.choice([2 * n + 1, 2 * n + 3, 31, 101, 1001])
        xs = [F(v, M) + random.randint(-2, 2) for v in random.sample(range(M), n)]
        d, _ = depth(xs)
        best = max(turns(xs, (0,) + p) for p in permutations(range(1, n)))
        tour, d2 = construct(xs)
        assert best == d == d2 and turns(xs, tour) == d, (xs, best, d)
    # the construction alone on larger configurations
    for it in range(cases):
        n = random.randint(2, 60)
        M = random.choice([2 * n + 1, 2 * n + 7, 1001])
        xs = [F(v, M) for v in random.sample(range(M), n)]
        tour, d = construct(xs)
        assert turns(xs, tour) == d
        big += 1
    print("ok: %d exhaustive cases (n <= 8), %d construction cases (n <= 60)" % (cases, big))

main()
