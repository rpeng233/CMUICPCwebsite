#!/usr/bin/env python3
"""Input validator for Problem D. Usage: validator.py < file.in  (exit 0 = valid)
or validator.py file1.in file2.in ...   Checks the exact format: first line T,
1 <= T <= 10^5, then T lines "n a b k" with 1 <= n <= 10^9, 1 <= a, b, k <= n,
single spaces, no leading zeros, no trailing spaces, final newline, nothing after."""
import re, sys

INT = re.compile(r'^(0|[1-9][0-9]*)$')

def check(data, name):
    def fail(msg):
        sys.exit(f"{name}: {msg}")
    if not data.endswith("\n"):
        fail("missing final newline")
    lines = data[:-1].split("\n")
    if not INT.match(lines[0]):
        fail("bad T")
    T = int(lines[0])
    if not 1 <= T <= 10**5:
        fail("T out of range")
    if len(lines) != T + 1:
        fail(f"expected {T + 1} lines, got {len(lines)}")
    for i in range(1, T + 1):
        tok = lines[i].split(" ")
        if len(tok) != 4 or not all(INT.match(t) for t in tok):
            fail(f"line {i + 1}: bad format")
        n, a, b, k = map(int, tok)
        if not 1 <= n <= 10**9:
            fail(f"line {i + 1}: n out of range")
        if not (1 <= a <= n and 1 <= b <= n and 1 <= k <= n):
            fail(f"line {i + 1}: a, b, k out of range")

if len(sys.argv) > 1:
    for f in sys.argv[1:]:
        check(open(f).read(), f)
    print(f"{len(sys.argv) - 1} files valid")
else:
    check(sys.stdin.read(), "stdin")
