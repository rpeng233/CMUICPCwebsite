#!/usr/bin/env python3
"""Input validator of Problem F: python3 validator.py < XX.in   (exit code 0 = valid).
Checks the exact format (single spaces, no blank lines, final newline) and all constraints."""
import re
import sys

INT = re.compile(r"^(0|[1-9][0-9]*)$")


def fail(msg):
    print("INVALID: " + msg)
    sys.exit(1)


def ints(line, count, where):
    parts = line.split(" ")
    if len(parts) != count or not all(INT.match(p) for p in parts):
        fail("%s: expected %d integers separated by single spaces" % (where, count))
    return [int(p) for p in parts]


data = sys.stdin.read()
if not data.endswith("\n"):
    fail("no final newline")
lines = data[:-1].split("\n")
(T,) = ints(lines[0], 1, "line 1")
if not 1 <= T <= 10**5:
    fail("T out of range")
if len(lines) != 1 + 2 * T:
    fail("expected %d lines, found %d" % (1 + 2 * T, len(lines)))
total = 0
for t in range(T):
    n, d = ints(lines[1 + 2 * t], 2, "test %d header" % (t + 1))
    if not 1 <= n <= 2 * 10**5:
        fail("test %d: n out of range" % (t + 1))
    if not 1 <= d <= 10**9:
        fail("test %d: d out of range" % (t + 1))
    a = ints(lines[2 + 2 * t], n, "test %d array" % (t + 1))
    if a[0] < 1 or a[-1] > 10**9:
        fail("test %d: a_i out of range" % (t + 1))
    if any(a[i] > a[i + 1] for i in range(n - 1)):
        fail("test %d: array is not non-decreasing" % (t + 1))
    total += n
if total > 2 * 10**5:
    fail("sum of n exceeds 200000")
print("OK T=%d sum_n=%d" % (T, total))
