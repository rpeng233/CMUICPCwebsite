#!/usr/bin/env python3
"""Replays a transcript written by the interactor (its 5th argument) with
exact rational arithmetic and checks the INTEGER / NONINTEGER result of every
game. Usage: replay.py <logfile>. Meant for small and medium tests."""
import sys
from fractions import Fraction


def main():
    tok = open(sys.argv[1]).read().split("\n")
    pos = 0
    T = int(tok[pos]); pos += 1
    for _ in range(T):
        n, k = map(int, tok[pos].split()); pos += 1
        seq = [Fraction(x) for x in tok[pos].split()]; pos += 1
        assert len(seq) == n
        for _ in range((n - 1) // (k - 1)):
            idx = list(map(int, tok[pos].split())); pos += 1
            assert len(idx) == k and all(1 <= idx[i] and (i == 0 or idx[i - 1] < idx[i]) for i in range(k)) and idx[-1] <= len(seq)
            chosen = set(idx)
            mean = sum(seq[i - 1] for i in idx) / k
            seq = [x for i, x in enumerate(seq, 1) if i not in chosen] + [mean]
        assert len(seq) == 1
        want = "INTEGER" if seq[0].denominator == 1 else "NONINTEGER"
        assert tok[pos] == want, "interactor says %s, exact value %s" % (tok[pos], seq[0])
        pos += 1
    print("replay OK: %d games" % T)


if __name__ == "__main__":
    main()
