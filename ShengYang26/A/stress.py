#!/usr/bin/env python3
"""Random cross-check of ../A.cpp against brute.cpp.
Usage: python3 stress.py <solution binary> <brute binary> [rounds]
Round types: literal brute (n <= 3e6, loop over m) and divisor-mode brute
(any n <= 9e18 with at most ~3000 divisors)."""
import random
import subprocess
import sys
from math import prod

sol, brute = sys.argv[1], sys.argv[2]
rounds = int(sys.argv[3]) if len(sys.argv) > 3 else 300
LIMIT = 9 * 10**18
PRIMES = [p for p in range(2, 2000) if all(p % q for q in range(2, int(p**0.5) + 1))]
rng = random.Random(4926)


def factor(n):
    res, q = [], 2
    while q * q <= n:
        if n % q == 0:
            a = 0
            while n % q == 0:
                n //= q
                a += 1
            res.append((q, a))
        q += 1
    if n > 1:
        res.append((n, 1))
    return res


def big_case():
    while True:
        k = rng.randint(1, 7)
        ps = rng.sample(PRIMES[: rng.choice([8, 12, 30, 300])], k)
        ex = [1] * k
        limit = 10 ** rng.randint(3, 18) * 9
        if prod(ps) > limit:
            continue
        while True:
            i = rng.randrange(k)
            if prod(p**e for p, e in zip(ps, ex)) * ps[i] > limit or rng.random() < 0.05:
                break
            ex[i] += 1
        if prod(e + 1 for e in ex) <= 3000:
            return list(zip(ps, ex))


def run(cases, mode):
    lines = [str(len(cases))]
    for c in cases:
        c = list(c)
        rng.shuffle(c)
        lines.append(str(len(c)))
        lines += ["%d %d" % x for x in c]
    data = ("\n".join(lines) + "\n").encode()
    a = subprocess.run([sol], input=data, capture_output=True).stdout
    b = subprocess.run([brute] + mode, input=data, capture_output=True).stdout
    if a != b:
        open("fail.in", "wb").write(data)
        print("MISMATCH, input saved to fail.in")
        sys.exit(1)


cnt_lit = cnt_div = 0
for r in range(rounds):
    hi = rng.choice([100, 2000, 50000, 400000])
    cases = [factor(rng.randint(2, hi)) for _ in range(10)]
    run(cases, [])
    run(cases, ["div"])
    cnt_lit += 10
    cases = [big_case() for _ in range(10)]
    run(cases, ["div"])
    cnt_div += 10
print("all equal: %d cases against the literal brute, %d large cases against the divisor brute" % (cnt_lit, cnt_div))
