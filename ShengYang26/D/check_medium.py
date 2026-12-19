#!/usr/bin/env python3
"""Second, independent check for inputs with n <= 2000 (used on 14.in):
builds the candidate permutation explicitly as a list, verifies by direct counting
that it has a prefix maxima and b prefix minima, and compares its k-th element with
the answer file.  Usage: check_medium.py file.in file.ans
(Optimality of the candidate is what brute.cpp checks for n <= 10 and what the proof
in math_en/D.tex shows in general.)"""
import sys

def build(n, a, b):
    if n == 1:
        return [1]
    if a + b < 3 or a + b > n + 1:
        return None
    if b == 1:
        return [1] + list(range(n - a + 2, n + 1)) + list(range(n - a + 1, 1, -1))
    rest = list(range(n - a, 0, -1))          # n-a, ..., 1
    rest.remove(1)
    rest.insert(b - 2, 1)                     # 1 becomes the (b-1)-st of the tail
    return list(range(n - a + 1, n + 1)) + rest

def counts(p):
    a = b = 0
    mx, mn = 0, len(p) + 1
    for x in p:
        if x > mx: mx = x; a += 1
        if x < mn: mn = x; b += 1
    return a, b

inp = open(sys.argv[1]).read().split()
ans = open(sys.argv[2]).read().split()
T = int(inp[0]); assert len(ans) == T
cache = {}
for i in range(T):
    n, a, b, k = map(int, inp[1 + 4 * i: 5 + 4 * i])
    assert n <= 2000
    if (n, a, b) not in cache:
        p = build(n, a, b)
        if p is not None:
            assert sorted(p) == list(range(1, n + 1)) and counts(p) == (a, b), (n, a, b)
        cache[(n, a, b)] = p
        if len(cache) > 2000: cache.clear(); cache[(n, a, b)] = p
    p = cache[(n, a, b)]
    exp = -1 if p is None else p[k - 1]
    assert int(ans[i]) == exp, (n, a, b, k, ans[i], exp)
print("ok", T)
