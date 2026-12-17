#!/usr/bin/env python3
"""Deterministic generator of the test inputs of Problem C.
Usage:  python3 gen.py [outdir]     writes 01.in, 02.in, ... (default: this folder).
The .ans files are produced by running ../C.cpp on each input."""
import itertools, os, random, sys

out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
N = 10**5
G = 10**9
tests = []

def add(cases):
    assert 1 <= len(cases) <= 10**5 and sum(len(c[4]) for c in cases) <= N
    tests.append(cases)

def case(m, A, B, C, a):
    assert B <= C and 1 <= m <= min(len(a), 500) and all(1 <= x <= m for x in a)
    return (m, A, B, C, a)

def costs(rng, hi):
    """Random (A, B, C) with B <= C, over all relative orders of A."""
    B = rng.randint(1, hi); C = rng.randint(B, hi)
    k = rng.randint(0, 6)
    if k == 0: A = rng.randint(1, B)
    elif k == 1: A = rng.randint(C, hi)
    elif k == 2: A = (B + C) // 2
    elif k == 3: A = min(hi, B + 1)
    elif k == 4: A = max(1, C - 1)
    else: A = rng.randint(B, C)
    return A, B, C

# 01: the samples
add([case(2, 1, 2, 3, [1, 1]), case(2, 2, 1, 3, [1, 1, 1, 2]),
     case(3, 4, 1, 2, [1, 2, 2, 3, 1]), case(3, 3, 1, 4, [1, 2, 2, 3, 1])])

# 02: every sequence with n <= 4, every m, every (A,B,C) in {1,2,3}^3 with B <= C
triples = [(A, B, C) for A in (1, 2, 3) for B in (1, 2, 3) for C in (1, 2, 3) if B <= C]
cs = []
for n in range(1, 5):
    for m in range(1, n + 1):
        for a in itertools.product(range(1, m + 1), repeat=n):
            for (A, B, C) in triples:
                cs.append(case(m, A, B, C, list(a)))
add(cs)

# 03: every sequence with n = 5, four cost triples with B < A < C and around it
cs = []
for m in range(1, 6):
    for a in itertools.product(range(1, m + 1), repeat=5):
        for (A, B, C) in ((3, 1, 4), (2, 1, 3), (4, 1, 5), (5, 2, 6)):
            cs.append(case(m, A, B, C, list(a)))
add(cs)

# 04 / 05: random small cases (n <= 12), small and huge costs
for seed, hi in ((4, 10), (5, G)):
    rng = random.Random(seed); cs = []; left = N
    while left >= 12:
        n = rng.randint(1, 12); m = rng.randint(1, min(n, rng.choice((2, 3, 4, 12))))
        cs.append(case(m, *costs(rng, hi), [rng.randint(1, m) for _ in range(n)])); left -= n
    add(cs)

# 06: T = 1e5 with n = 1 (one-digit costs keep the file small)
rng = random.Random(6)
add([case(1, *costs(rng, 9), [1]) for _ in range(N)])

# 07: T = 5e4 with n = 2 (one-digit costs)
rng = random.Random(7)
cs = []
for _ in range(N // 2):
    m = rng.randint(1, 2)
    cs.append(case(m, *costs(rng, 9), [rng.randint(1, m), rng.randint(1, m)]))
add(cs)

# 08: one address only, costs at the maximum (answer 1e14 needs 64 bits)
add([case(1, G, G, G, [1] * N)])
# 09: m = 1, B < A < C: one miss then hits
add([case(1, G - 1, G - 2, G, [1] * N)])

# 10: two addresses, random
rng = random.Random(10)
add([case(2, 5, 3, 9, [rng.randint(1, 2) for _ in range(N)])])

# 11: cycle 1 2 3 1 2 3 ..., B < A < C (caching everything always misses)
add([case(3, 500000000, 1, G, [i % 3 + 1 for i in range(N)])])
# 12: same cycle with A just under C and A just over B
add([case(3, G - 1, 1, G, [i % 3 + 1 for i in range(N // 2)]),
     case(3, 2, 1, G, [i % 3 + 1 for i in range(N // 2)])])

# 13: m = 500 uniform random, all costs maximal
rng = random.Random(13)
add([case(500, G, G, G, [rng.randint(1, 500) for _ in range(N)])])
# 14: m = 500 uniform random, B < A < C
rng = random.Random(14)
add([case(500, 600000000, 1, G, [rng.randint(1, 500) for _ in range(N)])])
# 15: m = 500, cyclic 1..500
add([case(500, 999999999, 999999998, G, [i % 500 + 1 for i in range(N)])])

# 16: 200 cases with n = m = 500 (largest total of m^2): permutations and random
rng = random.Random(16)
cs = []
for t in range(200):
    if t % 2 == 0:
        a = list(range(1, 501)); rng.shuffle(a)
    else:
        a = [rng.randint(1, 500) for _ in range(500)]
        a[rng.randrange(500)] = 500
    cs.append(case(500, *costs(rng, G), a))
add(cs)

# 17: A <= B (direct access always optimal), m = 500
rng = random.Random(17)
add([case(500, 7, 7, 1000, [rng.randint(1, 500) for _ in range(N)])])
# 18: A >= C, skewed distribution (few hot addresses), m = 500
rng = random.Random(18)
add([case(500, G, 1, 999999999, [min(500, int(rng.paretovariate(0.7))) for _ in range(N - 1)] + [500])])
# 19: B = C < A: every request goes through the cache
rng = random.Random(19)
add([case(500, G, 123456789, 123456789, [rng.randint(1, 500) for _ in range(N)])])

# 20: runs of equal addresses of random lengths
rng = random.Random(20)
a = []
while len(a) < N:
    a += [rng.randint(1, 500)] * rng.randint(1, 6)
add([case(500, 400000000, 100000000, 900000000, a[:N - 1] + [500])])

# 21: two hot addresses interleaved with noise (noise should bypass the cache)
rng = random.Random(21)
a = []
while len(a) < N:
    a += [1, 2][:rng.randint(1, 2)] if rng.random() < 0.7 else [rng.randint(3, 500)]
add([case(500, 3, 1, 4, a[:N - 1] + [500])])

# 22: hot pair that drifts: the cached pair has to be replaced at the right moments
rng = random.Random(22)
a = []; p, q = 1, 2
while len(a) < N:
    for _ in range(rng.randint(2, 40)):
        r = rng.random()
        a.append(p if r < 0.4 else q if r < 0.8 else rng.randint(1, 500))
    p, q = q, rng.randint(1, 500)
add([case(500, 700000000, 300000000, G, a[:N - 1] + [500])])

# 23: lazy random walk on few addresses, several cost regimes
rng = random.Random(23)
cs = []
for (m, A, B, C) in ((3, 3, 1, 4), (4, 5, 2, 6), (5, 2, 1, 100), (6, 99, 1, 100), (8, 50, 49, 51)):
    x = 1; a = []
    for _ in range(N // 5):
        x = (x - 1 + rng.choice((-1, 0, 1))) % m + 1; a.append(x)
    a[-1] = m
    cs.append(case(m, A, B, C, a))
add(cs)

# 24: sawtooth 1..k..1 with random k
rng = random.Random(24)
a = []
while len(a) < N:
    k = rng.randint(2, 500); a += list(range(1, k + 1)) + list(range(k - 1, 1, -1))
add([case(500, 800000000, 200000000, 900000000, a[:N - 1] + [500])])

# 25: about 100 medium cases, all cost regimes, m from 1 to 500
rng = random.Random(25)
cs = []; left = N
while left > 0:
    n = min(left, rng.randint(500, 1500)); m = rng.choice((1, 2, 3, 5, 20, 100, 500)); m = min(m, n)
    a = [rng.randint(1, m) for _ in range(n)]; a[-1] = m
    cs.append(case(m, *costs(rng, rng.choice((5, 1000, G))), a)); left -= n
add(cs)

# 26: periodic patterns of period 3..7 over few addresses (cache-or-bypass decisions repeat)
rng = random.Random(26)
cs = []
for t in range(50):
    m = rng.randint(3, 6); per = [rng.randint(1, m) for _ in range(rng.randint(3, 7))]
    a = (per * 2000)[:2000]; a[-1] = m
    cs.append(case(m, *costs(rng, rng.choice((6, G))), a))
add(cs)

for i, cs in enumerate(tests, 1):
    with open(os.path.join(out, "%02d.in" % i), "w") as f:
        f.write("%d\n" % len(cs))
        for (m, A, B, C, a) in cs:
            f.write("%d %d %d %d %d\n" % (len(a), m, A, B, C))
            f.write(" ".join(map(str, a)) + "\n")
print("wrote %d tests" % len(tests))
