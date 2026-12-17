#!/usr/bin/env python3
"""Deterministic generator of the inputs of Problem D.
Usage (from this folder):  python3 gen.py      writes 01.in .. 16.in
Answers: for f in *.in; do ../D < $f > ${f%.in}.ans; done  (D = compiled ../D.cpp)."""
import random

N = 10**9
TMAX = 10**5
TMID = 10**4   # used where the full T would exceed the 10 MB budget of the folder

def write(idx, cases):
    assert 1 <= len(cases) <= TMAX
    with open(f"{idx:02d}.in", "w") as f:
        f.write(f"{len(cases)}\n")
        for c in cases:
            f.write("%d %d %d %d\n" % c)

def exhaustive(lo, hi):
    return [(n, a, b, k) for n in range(lo, hi + 1) for a in range(1, n + 1)
            for b in range(1, n + 1) for k in range(1, n + 1)]

def clamp(n, a, b, k):
    f = lambda x: min(max(x, 1), n)
    return (n, f(a), f(b), f(k))

def valid_ab(rng, n):
    """a, b with 3 <= a + b <= n + 1 (n >= 2)."""
    s = rng.randint(3, n + 1)
    a = rng.randint(max(1, s - n), min(n, s - 1))
    return a, s - a

def interesting_k(n, a, b):
    ks = {1, 2, 3, n, n - 1, n - 2, a - 1, a, a + 1, a + 2, b, b + 1,
          a + b - 3, a + b - 2, a + b - 1, a + b, a + b + 1, n - a, n - a + 1, n - b}
    return sorted(k for k in ks if 1 <= k <= n)

def main():
    # 01: the sample
    write(1, [(4, 2, 2, 1), (4, 2, 2, 2), (4, 2, 2, 3), (4, 2, 2, 4), (4, 1, 2, 3),
              (8, 3, 7, 6), (9, 3, 7, 6)])
    # 02, 03: every query with n <= 6, and with 7 <= n <= 10
    write(2, exhaustive(1, 6))
    write(3, exhaustive(7, 10))
    # 04: T = 10^5 random queries with n <= 10 (brute-checkable)
    rng = random.Random(4)
    cs = []
    for _ in range(TMAX):
        n = rng.randint(1, 10)
        cs.append((n, rng.randint(1, n), rng.randint(1, n), rng.randint(1, n)))
    write(4, cs)
    # 05: n = 1 only
    write(5, [(1, 1, 1, 1)] * TMID)
    # 06: uniformly random large queries (about half infeasible, a + b > n + 1)
    rng = random.Random(6)
    cs = []
    for _ in range(TMID):
        n = rng.randint(1, N)
        cs.append((n, rng.randint(1, n), rng.randint(1, n), rng.randint(1, n)))
    write(6, cs)
    # 07: maximum-size input: T = 10^5, n = 10^9, random feasible (a, b), random k
    rng = random.Random(7)
    cs = []
    for _ in range(TMAX):
        a, b = valid_ab(rng, N)
        cs.append((N, a, b, rng.randint(1, N)))
    write(7, cs)
    # 08: feasibility boundary: a + b in {2, 3, 4, n, n + 1, n + 2}, n large and small
    rng = random.Random(8)
    cs = []
    while len(cs) < TMID:
        n = rng.choice([N, N - 1, rng.randint(2, 50), rng.randint(2, N)])
        s = rng.choice([2, 3, 4, n, n + 1, n + 2, n + 3, 2 * n])
        lo, hi = max(1, s - n), min(n, s - 1)
        if lo > hi:
            continue
        a = rng.choice([lo, hi, rng.randint(lo, hi)])
        b = s - a
        ks = interesting_k(n, a, b) + [rng.randint(1, n)]
        cs.append((n, a, b, rng.choice(ks)))
    write(8, cs)
    # 09: b = 1 (first element forced to be 1), all a, k at segment borders
    rng = random.Random(9)
    cs = []
    while len(cs) < TMID:
        n = rng.choice([N, rng.randint(1, 30), rng.randint(1, N)])
        a = rng.choice([1, 2, 3, n - 1, n, n // 2, rng.randint(1, n)])
        n, a, b, _ = clamp(n, a, 1, 1)
        ks = interesting_k(n, a, b) + [rng.randint(1, n)]
        cs.append((n, a, b, rng.choice(ks)))
    write(9, cs)
    # 10: a = 1 (first element n), all b
    rng = random.Random(10)
    cs = []
    while len(cs) < TMID:
        n = rng.choice([N, rng.randint(1, 30), rng.randint(1, N)])
        b = rng.choice([1, 2, 3, n - 1, n, n // 2, rng.randint(1, n)])
        n, a, b, _ = clamp(n, 1, b, 1)
        ks = interesting_k(n, a, b) + [rng.randint(1, n)]
        cs.append((n, a, b, rng.choice(ks)))
    write(10, cs)
    # 11: b = 2 (empty middle run) and a = 2, b = 3 and the like, k at borders
    rng = random.Random(11)
    cs = []
    while len(cs) < TMID:
        n = rng.choice([N, rng.randint(2, 40), rng.randint(2, N)])
        if rng.random() < 0.5:
            b = rng.choice([2, 3]); a = rng.choice([1, 2, n - b, n - b + 1, rng.randint(1, n)])
        else:
            a = rng.choice([2, 3]); b = rng.choice([1, 2, n - a, n - a + 1, rng.randint(1, n)])
        n, a, b, _ = clamp(n, a, b, 1)
        ks = interesting_k(n, a, b) + [rng.randint(1, n)]
        cs.append((n, a, b, rng.choice(ks)))
    write(11, cs)
    # 12: feasible (a, b), k exactly at the borders of the four runs, n large
    rng = random.Random(12)
    cs = []
    while len(cs) < TMID:
        n = rng.choice([N, N - 1, rng.randint(2, N)])
        a, b = valid_ab(rng, n)
        cs.append((n, a, b, rng.choice(interesting_k(n, a, b))))
    write(12, cs)
    # 13: n, a, b within 5 of 10^9 (a + b up to 2 * 10^9, just below 2^31)
    rng = random.Random(13)
    cs = [(N, N, N, N), (N, N, N, 1), (N, N, 1, N), (N, 1, N, N), (N, N, 2, 1),
          (N, 2, N, 1), (N, N, 1, 1), (N, 1, N, 1), (N, 1, 1, 1), (N, 1, 2, N),
          (N, 2, 1, N), (N, N - 1, 2, N), (N, 2, N - 1, N), (N, N // 2, N // 2, N),
          (N, N // 2, N // 2 + 1, N), (N, N // 2, N // 2 + 2, N)]
    while len(cs) < TMID:
        n = N - rng.randint(0, 3)
        a = n - rng.randint(0, 5) if rng.random() < 0.7 else rng.randint(1, 6)
        b = n - rng.randint(0, 5) if rng.random() < 0.5 else rng.randint(1, 6)
        n, a, b, _ = clamp(n, a, b, 1)
        ks = interesting_k(n, a, b) + [rng.randint(1, n)]
        cs.append((n, a, b, rng.choice(ks)))
    write(13, cs)
    # 14: medium n (11..2000), feasible, every k region (checked by the explicit
    #     O(n) construction in check_medium.py)
    rng = random.Random(14)
    cs = []
    while len(cs) < 3 * TMID:
        n = rng.randint(11, 2000)
        if rng.random() < 0.85:
            a, b = valid_ab(rng, n)
        else:
            a, b = rng.randint(1, n), rng.randint(1, n)
        cs.append((n, a, b, rng.randint(1, n)))
    write(14, cs)
    # 15: a + b = n + 1 exactly (every element is an extremum), all splits, n large
    rng = random.Random(15)
    cs = []
    while len(cs) < TMID:
        n = rng.choice([N, rng.randint(2, N), rng.randint(2, 100)])
        a = rng.choice([1, 2, n - 1, n, rng.randint(1, n)])
        b = n + 1 - a
        ks = interesting_k(n, a, b) + [rng.randint(1, n)]
        cs.append((n, a, b, rng.choice(ks)))
    write(15, cs)
    # 16: single query (T = 1), the largest one
    write(16, [(N, N // 2, N // 2, N // 2 + N // 2 - 1)])

main()
