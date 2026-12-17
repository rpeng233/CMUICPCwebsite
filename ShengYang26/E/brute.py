#!/usr/bin/env python3
"""Brute force for Shenyang 2026 E: exact expectation over the full Markov chain.

The state is (current level, blank tickets per level, prize tickets per level); the
expected number of remaining turns is computed with exact fractions by memoised
recursion (every play is finite, so the state graph is acyclic).  The answer for
level i is the expected length of the game restricted to levels 1..i.
Only for tiny inputs (sum of a_i up to about 8).
"""
import sys
from fractions import Fraction
from functools import lru_cache

MOD = 998244353
sys.setrecursionlimit(1000000)


def solve_prefix(a):
    m = len(a)

    @lru_cache(maxsize=None)
    def go(x, blanks, prizes):
        if x == m:
            return Fraction(0)
        b, p = blanks[x], prizes[x]
        tot = b + p
        assert tot > 0
        res = Fraction(1)
        if p:
            np_ = prizes[:x] + (p - 1,) + prizes[x + 1:]
            res += Fraction(p, tot) * go(x + 1, blanks, np_)
        if b:
            nb = list(blanks)
            npz = list(prizes)
            nb[x] -= 1
            if x == 0:
                nx = 0
            else:
                nx = x - 1
                nb[nx] += 1
                npz[nx] += 1
            res += Fraction(b, tot) * go(nx, tuple(nb), tuple(npz))
        return res

    return go(0, tuple(a), tuple([1] * m))


def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        n = int(data[pos]); pos += 1
        a = [int(v) for v in data[pos:pos + n]]; pos += n
        row = []
        for i in range(1, n + 1):
            f = solve_prefix(a[:i])
            row.append(f.numerator % MOD * pow(f.denominator, MOD - 2, MOD) % MOD)
        out.append(" ".join(map(str, row)))
    print("\n".join(out))


main()
