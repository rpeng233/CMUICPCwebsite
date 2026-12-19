#!/usr/bin/env python3
"""Checks the statement of math_en/A.tex on small cases.
(1) for n <= 2000: the count of progressive m in [1, n] by the definition equals
    the sum of phi(n/g) over progressive divisors g.
(2) for n <= 200000: all divisors of n are progressive  <=>  n = p^a or n = q p^a, q < p."""
from math import gcd

N1, N2 = 2000, 200000
divs = [[] for _ in range(N2 + 1)]
for d in range(1, N2 + 1):
    for m in range(d, N2 + 1, d):
        divs[m].append(d)
phi = list(range(N2 + 1))
for p in range(2, N2 + 1):
    if phi[p] == p:
        for m in range(p, N2 + 1, p):
            phi[m] -= phi[m] // p


def is_ap(L):
    return all(L[i] - L[i - 1] == L[1] - L[0] for i in range(2, len(L)))


def progressive_divisors(n):
    lab = {d: i + 1 for i, d in enumerate(divs[n])}
    return [g for g in divs[n] if is_ap([lab[e] for e in divs[g]])]


def shape(n):
    f, q, m = [], 2, n
    while q * q <= m:
        if m % q == 0:
            a = 0
            while m % q == 0:
                m //= q
                a += 1
            f.append((q, a))
        q += 1
    if m > 1:
        f.append((m, 1))
    return len(f) == 1 or (len(f) == 2 and f[0][1] == 1)  # f sorted by prime


for n in range(2, N1 + 1):
    ds = divs[n]
    direct = sum(1 for m in range(1, n + 1) if is_ap([i + 1 for i, d in enumerate(ds) if m % d == 0]))
    assert direct == sum(phi[n // g] for g in progressive_divisors(n)), n
print("(1) verified for 2 <= n <= %d" % N1)
cnt = 0
for n in range(2, N2 + 1):
    allgood = len(progressive_divisors(n)) == len(divs[n])
    assert allgood == shape(n), n
    cnt += allgood
print("(2) verified for 2 <= n <= %d (%d such n)" % (N2, cnt))
