#!/usr/bin/env python3
"""Exhaustive check of the statement in math_en/M.tex on small cases.

For every square-free word w over an alphabet of 3 letters (length <= 45) and
of 4 letters (length <= 18), and every letter c of the alphabet:
  (a) wc has at most one suffix that is a square;
  (b) if the square suffix has half-length p, then for every l with
      p/2 <= l <= p the nearest earlier occurrence of the length-l suffix of wc
      ends exactly p positions before the end (d(l) = p).
It also reports one example where d(l) != p for some l < p/2, which shows that
the range in (b) cannot be extended.
"""
import sys


def run(alpha, maxlen):
    stats = {"words": 0, "with_square": 0, "pairs": 0}
    counter = [None]

    def d(x, l):
        m = len(x)
        suf = x[m - l:]
        for dist in range(1, m - l + 1):
            if x[m - dist - l:m - dist] == suf:
                return dist
        return None

    def rec(w):
        stats["words"] += 1
        for c in alpha:
            x = w + c
            m = len(x)
            sq = [p for p in range(1, m // 2 + 1) if x[m - 2 * p:m - p] == x[m - p:]]
            assert len(sq) <= 1, (w, c, sq)
            if sq:
                p = sq[0]
                stats["with_square"] += 1
                for l in range(1, p + 1):
                    if 2 * l >= p:
                        stats["pairs"] += 1
                        assert d(x, l) == p, (w, c, p, l)
                    elif d(x, l) != p and counter[0] is None:
                        counter[0] = (x, p, l, d(x, l))
            elif m <= maxlen:
                # only letters on canonical first use, to cut symmetric copies
                used = len(set(w))
                if alpha.index(c) <= used:
                    rec(x)

    rec("")
    return stats, counter[0]


if __name__ == "__main__":
    for alpha, maxlen in (("abc", 45), ("abcd", 18)):
        stats, ce = run(alpha, maxlen)
        print("alphabet %s, |w| <= %d: %d square-free words (up to renaming), %d pairs (w,c) with a square suffix,"
              " %d checks of d(l) = p; all passed" % (alpha, maxlen, stats["words"], stats["with_square"], stats["pairs"]))
        print("  example outside the range of (b): wc = %s, p = %d, l = %d, d(l) = %d" % ce)
