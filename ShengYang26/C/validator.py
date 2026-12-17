#!/usr/bin/env python3
"""Input validator for Problem C.  Usage: python3 validator.py < XX.in  (exit 0 = valid).
Checks the exact token layout (single spaces, no trailing blanks, final newline)
and every constraint of the statement."""
import re, sys

def fail(msg):
    print("INVALID:", msg)
    sys.exit(1)

data = sys.stdin.buffer.read().decode("ascii")
if not data.endswith("\n"):
    fail("no final newline")
lines = data[:-1].split("\n")
num = re.compile(r"^(0|[1-9][0-9]*)( (0|[1-9][0-9]*))*$")
for i, l in enumerate(lines):
    if not num.match(l):
        fail("line %d is not a list of integers separated by single spaces" % (i + 1))
if len(lines[0].split()) != 1:
    fail("first line")
T = int(lines[0])
if not 1 <= T <= 10**5:
    fail("T out of range")
if len(lines) != 1 + 2 * T:
    fail("wrong number of lines")
total = 0
for t in range(T):
    head = lines[1 + 2 * t].split()
    if len(head) != 5:
        fail("case %d: header" % (t + 1))
    n, m, A, B, C = map(int, head)
    if not 1 <= n <= 10**5: fail("case %d: n" % (t + 1))
    if not 1 <= m <= min(n, 500): fail("case %d: m" % (t + 1))
    for v in (A, B, C):
        if not 1 <= v <= 10**9: fail("case %d: A, B, C" % (t + 1))
    if B > C: fail("case %d: B > C" % (t + 1))
    a = lines[2 + 2 * t].split()
    if len(a) != n: fail("case %d: length of a" % (t + 1))
    if len(a[0]) > 3 or any(len(x) > 3 or not 1 <= int(x) <= m for x in a):
        fail("case %d: a_i out of range" % (t + 1))
    total += n
if total > 10**5:
    fail("sum of n exceeds 1e5")
print("OK T=%d sum_n=%d" % (T, total))
