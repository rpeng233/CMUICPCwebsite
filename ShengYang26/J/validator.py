#!/usr/bin/env python3
"""Input validator for Shenyang 2026 J "Lupus I".
usage: validator.py < file.in   (exit code 0 and "OK" iff the input is valid)
Checks the exact format (single spaces, no trailing blanks, one final newline)
and 1 <= n, q <= 2*10^5, 1 <= m <= 60, a_i distinct in [0, 2^m), 1 <= l <= r <= n."""
import re
import sys

INT = re.compile(r"0|[1-9][0-9]*")


def fail(msg):
    print("INVALID: " + msg)
    sys.exit(1)


def ints(line, cnt, what):
    tok = line.split(" ")
    if len(tok) != cnt:
        fail("%s: expected %d tokens, got %d" % (what, cnt, len(tok)))
    for t in tok:
        if not INT.fullmatch(t):
            fail("%s: bad token %r" % (what, t))
    return [int(t) for t in tok]


def main():
    data = sys.stdin.buffer.read().decode("ascii")
    if not data.endswith("\n"):
        fail("no final newline")
    lines = data[:-1].split("\n")
    if len(lines) < 2:
        fail("too few lines")
    n, m, q = ints(lines[0], 3, "line 1")
    if not 1 <= n <= 200000:
        fail("n out of range")
    if not 1 <= q <= 200000:
        fail("q out of range")
    if not 1 <= m <= 60:
        fail("m out of range")
    if len(lines) != 2 + q:
        fail("expected %d lines, got %d" % (2 + q, len(lines)))
    a = ints(lines[1], n, "line 2")
    if any(not 0 <= x < (1 << m) for x in a):
        fail("a_i out of range")
    if len(set(a)) != n:
        fail("a_i not distinct")
    for k in range(q):
        l, r = ints(lines[2 + k], 2, "query %d" % (k + 1))
        if not 1 <= l <= r <= n:
            fail("query %d out of range" % (k + 1))
    print("OK")


main()
