#!/usr/bin/env python3
"""Deterministic generator for Problem A (Minimalism).
Usage: python3 gen.py        writes 01.in, 02.in, ... into this folder.
Answers: for f in *.in; do ../A_binary < $f > ${f%.in}.ans; done"""
import os
import random
from math import prod

LIMIT = 9 * 10**18
HERE = os.path.dirname(os.path.abspath(__file__))
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
tests = []  # (description, list of cases, shuffle); a case is a list of (p, a)


def is_prime(n):
    if n < 2:
        return False
    for q in PR[:12]:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in PR[:12]:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prev_prime(n):
    while not is_prime(n):
        n -= 1
    return n


def next_prime(n):
    while not is_prime(n):
        n += 1
    return n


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


def value(case):
    return prod(p**a for p, a in case)


def add(desc, cases, shuffle=True):
    assert 1 <= len(cases) <= 10, desc
    for c in cases:
        assert 1 <= len(c) <= 15 and 2 <= value(c) <= LIMIT, (desc, c)
    tests.append((desc, cases, shuffle))


def smooth(rng, k, limit=LIMIT, primes=None):
    """random n <= limit with exactly k primes taken from the smallest ones"""
    ps = list(primes or PR[:k])
    ex = [1] * k
    while True:
        i = rng.randrange(k)
        if prod(p ** e for p, e in zip(ps, ex)) * ps[i] > limit:
            break
        ex[i] += 1
    return list(zip(ps, ex))


def best_tau(primes, limit):
    """exponent vector (non-increasing) maximising the number of divisors"""
    best = (0, None)

    def rec(i, cur, tau, emax, ex):
        nonlocal best
        if (tau, -cur) > (best[0], -(value(best[1]) if best[1] else 0)):
            best = (tau, list(zip(primes, ex)))
        if i == len(primes):
            return
        v, e = cur, 0
        while e < emax:
            v *= primes[i]
            e += 1
            if v > limit:
                break
            rec(i + 1, v, tau * (e + 1), e, ex + [e])

    rec(0, 1, 1, 64, [])
    return best[1]


rng = random.Random(20261115)

# 01: the sample, verbatim
add("sample of the statement (n = 20 and the 153600-divisor n)",
    [[(5, 1), (2, 2)],
     [(2, 9), (3, 4), (5, 3), (7, 2), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1), (29, 1), (31, 1), (37, 1)]],
    shuffle=False)

# 02-07: every n from 2 to 61
for b in range(6):
    add("exhaustive small n = %d..%d" % (2 + 10 * b, 11 + 10 * b), [factor(n) for n in range(2 + 10 * b, 12 + 10 * b)])

# 08: T = 1, smallest input
add("T = 1, n = 2 (minimum)", [[(2, 1)]])

# 09-14: random n for the literal brute force
for lo, hi in [(62, 1000), (1000, 30000), (30000, 300000), (300000, 3000000)]:
    add("random n in [%d, %d]" % (lo, hi), [factor(rng.randint(lo, hi)) for _ in range(10)])
add("random smooth n <= 3e6, many divisors", [smooth(rng, rng.randint(2, 6), 3 * 10**6) for _ in range(10)])
add("highly composite n <= 3e6",
    [factor(n) for n in [720720, 1441440, 2162160, 2882880, 1081080, 498960, 665280, 2494800, 2948400, 2827440]])

# 15: prime powers (every divisor works, answer n)
add("prime powers: 2^62, 3^39, 5^27, 7^22, largest prime <= 9e18, p^2, p^3, p^4, 2^1, 3^1",
    [[(2, 62)], [(3, 39)], [(5, 27)], [(7, 22)], [(prev_prime(LIMIT), 1)], [(prev_prime(2999999999), 2)],
     [(prev_prime(2080083), 3)], [(prev_prime(54772), 4)], [(2, 1)], [(3, 1)]])

# 16: q * p^a with q < p (answer n) and the neighbouring shapes that are not
big = prev_prime(LIMIT // 2)
add("n = q p^a with q < p (answer n) and near misses p q^a, q^2 p^a",
    [[(2, 1), (big, 1)], [(2, 1), (3, 39)], [(3, 1), (5, 26)], [(2, 1), (prev_prime(2121320343), 2)],
     [(prev_prime(2080000), 1), (next_prime(2080000), 2)], [(prev_prime(2080000), 2), (next_prime(2080000), 1)],
     [(2, 61), (3, 1)], [(2, 2), (3, 38)], [(2, 2), (prev_prime(LIMIT // 4), 1)], [(3, 2), (prev_prime(10**9), 2)]])

# 17: two primes, interleaving powers
add("two primes: p^a q^b with interleaved powers (2^a 3^b, 2^a 5^b, close primes, far primes)",
    [[(2, 31), (3, 19)], [(2, 20), (3, 26)], [(2, 40), (3, 13)], [(2, 30), (5, 13)], [(3, 20), (5, 13)],
     [(prev_prime(54772), 2), (next_prime(54772), 2)], [(prev_prime(3 * 10**9), 1), (prev_prime(3 * 10**9 - 100), 1)],
     [(2, 1), (3, 1)], [(2, 50), (prev_prime(7993), 1)], [(1000003, 2), (1000033, 1)]])

# 18: products of close primes (squarefree, large common differences)
def close(k, start=None):
    """k consecutive primes, as large as fits (or the first k primes after start)"""
    fit = start is None
    if fit:
        start = int(LIMIT ** (1.0 / k))
    while True:
        ps, q = [], start
        while len(ps) < k:
            q = next_prime(q + 1)
            ps.append(q)
        if not fit or prod(ps) <= LIMIT:
            return [(p, 1) for p in ps]
        start -= 1
add("squarefree products of consecutive primes (2..10 primes, most just below the limit)",
    [close(3), close(4), close(5), close(6), close(7), close(8), close(9), close(10), close(3, 1000), close(2)])

# 19: k = 15
p15 = PR[:15]
def times(m):
    c = []
    for p in p15:
        e = 1
        while m % p == 0:
            m //= p
            e += 1
        c.append((p, e))
    return c
add("k = 15: primorial of 15 primes times 1, 2, 3, 4, 5, 6, 7, 8, 12, 14",
    [times(m) for m in [1, 2, 3, 4, 5, 6, 7, 8, 12, 14]])

# 20: k = 15 with one prime replaced by a larger one, and k = 14, 13
def swap(i, q):
    ps = p15[:]
    ps[i] = q
    return [(p, 1) for p in ps]
add("k = 15 with a swapped-in larger prime; k = 14 and 13 near the limit",
    [swap(14, 53), swap(14, 59), swap(14, 61), swap(14, 67), swap(14, 71), swap(13, 53),
     smooth(rng, 14), smooth(rng, 14), smooth(rng, 13), smooth(rng, 13)])

# 21: the maximum number of divisors, ten times (time limit)
hc = [(2, 9), (3, 4), (5, 3), (7, 2), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1), (29, 1), (31, 1), (37, 1)]
assert best_tau(PR[:15], LIMIT) == hc
add("max divisor count 153600 (n = %d)" % value(hc) + ", ten copies in different prime orders", [hc] * 10)

# 22: other divisor-rich n (best exponent pattern on shifted prime sets / lower limits)
rich = [best_tau(PR[:15], LIMIT // d) for d in (2, 3, 5, 7)]
rich += [best_tau(PR[1:16], LIMIT), best_tau([2] + PR[2:16], LIMIT), best_tau(PR[:3] + PR[4:16], LIMIT),
         best_tau(PR[:15], LIMIT // 11), best_tau(PR[:2] + PR[3:16], LIMIT),
         [(2, 10), (3, 4), (5, 2), (7, 2), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1), (29, 1), (31, 1), (37, 1)]]
add("ten other divisor-rich n (about 60000 to 150000 divisors each)", rich)

# 23-26: random smooth numbers near the limit, k fixed per file
for k in (3, 5, 8, 11):
    add("random smooth n near 9e18 with k = %d primes" % k, [smooth(rng, k) for _ in range(10)])

# 27: boundary values of n
add("boundary: n = 9e18, 9e18 - 1, 9e18 - 2, 9e18 - 3, 9e18 - 4, 2^62, 2^61 * 3, 6^24, 30^12, 210^8",
    [[(2, 18), (3, 2), (5, 18)], [(7589, 1), (16937, 1), (177127, 1), (395309, 1)],
     [(2, 1), (7, 3), (13119533527696793, 1)], [(3, 1), (61, 1), (3145189, 1), (15636684431, 1)],
     [(2, 2), (36017, 1), (41647, 1), (1500000001, 1)], [(2, 62)], [(2, 61), (3, 1)], [(2, 24), (3, 24)],
     [(2, 12), (3, 12), (5, 12)], [(2, 8), (3, 8), (5, 8), (7, 8)]])
assert value(tests[-1][1][1]) == LIMIT - 1 and value(tests[-1][1][4]) == LIMIT - 4

# 28: random mixed: a few small primes with exponents and one or two large primes
def mixed(rng):
    while True:
        k = rng.randint(1, 4)
        ps = rng.sample(PR[:8], k)
        c = [(p, rng.randint(1, 4)) for p in ps]
        rest = LIMIT // value(c)
        if rest < 100:
            continue
        r = rng.choice([1, 2])
        root = int(rest ** (1.0 / r))
        q = prev_prime(rng.randint(max(23, root // 2), root))
        if q in ps:
            continue
        c.append((q, r))
        if value(c) <= LIMIT:
            return c
add("random: small prime powers times one large prime (power 1 or 2)", [mixed(rng) for _ in range(10)])

# 29: random n with 2..6 primes drawn from larger primes
def spread(rng):
    k = rng.randint(2, 6)
    pool = [p for p in range(2, 400) if is_prime(p)]
    return smooth(rng, k, LIMIT, sorted(rng.sample(pool, k)))
add("random smooth n over 2..6 primes below 400", [spread(rng) for _ in range(10)])


def main():
    for idx, (desc, cases, shuffle) in enumerate(tests, 1):
        r = random.Random(1000 + idx)
        out = [str(len(cases))]
        for c in cases:
            c = list(c)
            if shuffle:
                r.shuffle(c)
            out.append(str(len(c)))
            out += ["%d %d" % pa for pa in c]
        with open(os.path.join(HERE, "%02d.in" % idx), "w") as f:
            f.write("\n".join(out) + "\n")
        print("%02d  T=%d  %s" % (idx, len(cases), desc))


if __name__ == "__main__":
    main()
