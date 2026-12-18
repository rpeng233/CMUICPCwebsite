#!/usr/bin/env python3
"""Input validator for Problem A (Minimalism).
Usage: python3 validator.py < file.in      (exit code 0 = valid)
Checks: exact line/token layout, 1 <= T <= 10, 1 <= k <= 15, p_i distinct primes,
a_i >= 1, 2 <= n = prod p_i^a_i <= 9 * 10^18."""
import sys

LIMIT = 9 * 10**18


def is_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for q in small:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:  # deterministic below 3.3e24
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


def fail(msg):
    print("INVALID: " + msg)
    sys.exit(1)


def integer(tok):
    if not tok.isdigit() or (len(tok) > 1 and tok[0] == "0") or len(tok) > 20:
        fail("bad integer token %r" % tok)
    return int(tok)


def main():
    data = sys.stdin.read()
    if not data.endswith("\n"):
        fail("no final newline")
    lines = data[:-1].split("\n")
    pos = 0

    def line(cnt):
        nonlocal pos
        if pos >= len(lines):
            fail("unexpected end of file")
        toks = lines[pos].split(" ")
        pos += 1
        if len(toks) != cnt:
            fail("line %d: expected %d tokens" % (pos, cnt))
        return [integer(t) for t in toks]

    (T,) = line(1)
    if not 1 <= T <= 10:
        fail("T out of range")
    for _ in range(T):
        (k,) = line(1)
        if not 1 <= k <= 15:
            fail("k out of range")
        n = 1
        seen = set()
        for _ in range(k):
            p, a = line(2)
            if p < 2 or p > LIMIT or a < 1 or a > 63:
                fail("p or a out of range")
            if p in seen:
                fail("repeated prime %d" % p)
            seen.add(p)
            if not is_prime(p):
                fail("%d is not prime" % p)
            n *= p**a
            if n > LIMIT:
                fail("n exceeds 9e18")
        if n < 2:
            fail("n < 2")
    if pos != len(lines):
        fail("trailing data")
    print("OK")


main()
