#!/usr/bin/env python3
"""Input validator for Shenyang 2026 E.  Usage: validator.py < test.in  (exit 0 = valid).

Checks the exact format (single spaces, no trailing blanks, final newline) and
1 <= T <= 3000, 1 <= n <= 50, 0 <= a_i <= 3000, sum of S over all tests <= 3000.
"""
import re
import sys

INT = re.compile(r"0|[1-9][0-9]*")


def fail(msg):
    print("INVALID: " + msg)
    sys.exit(1)


def main():
    data = sys.stdin.read()
    if not data.endswith("\n"):
        fail("no final newline")
    lines = data[:-1].split("\n")

    def ints(line, cnt, lo, hi, what):
        toks = line.split(" ")
        if len(toks) != cnt:
            fail("%s: expected %d integers" % (what, cnt))
        vals = []
        for t in toks:
            if not INT.fullmatch(t):
                fail("%s: bad token %r" % (what, t))
            v = int(t)
            if not lo <= v <= hi:
                fail("%s: %d out of [%d, %d]" % (what, v, lo, hi))
            vals.append(v)
        return vals

    t = ints(lines[0], 1, 1, 3000, "T")[0]
    if len(lines) != 1 + 2 * t:
        fail("expected %d lines, found %d" % (1 + 2 * t, len(lines)))
    total = 0
    for c in range(t):
        n = ints(lines[1 + 2 * c], 1, 1, 50, "n of test %d" % (c + 1))[0]
        a = ints(lines[2 + 2 * c], n, 0, 3000, "a of test %d" % (c + 1))
        total += sum(a)
    if total > 3000:
        fail("sum of S is %d > 3000" % total)
    print("OK T=%d sumS=%d" % (t, total))


main()
