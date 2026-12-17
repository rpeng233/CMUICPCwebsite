#!/usr/bin/env python3
# Input validator for Shenyang 2026 G.  Usage: validator.py < test.in  (exit code 0 = valid)
import sys, re
from math import gcd

def fail(msg):
    print("INVALID:", msg); sys.exit(1)

def main():
    raw = sys.stdin.buffer.read().decode('ascii')
    if not raw.endswith('\n') or raw.endswith('\n\n'):
        fail("file must end with exactly one newline")
    lines = raw[:-1].split('\n')
    num = re.compile(r'^(0|-?[1-9][0-9]*)$')
    def ints(line, k):
        tok = line.split(' ')
        if len(tok) != k or any(not num.match(t) for t in tok):
            fail("bad line %r" % line)
        return [int(t) for t in tok]
    pos = 0
    (T,) = ints(lines[pos], 1); pos += 1
    if not 1 <= T <= 100: fail("T out of range")
    total = 0
    for tc in range(T):
        if pos >= len(lines): fail("unexpected end of file")
        (n,) = ints(lines[pos], 1); pos += 1
        if not 3 <= n <= 2000: fail("n out of range")
        total += n
        if total > 2000: fail("sum of n exceeds 2000")
        if pos + n > len(lines): fail("unexpected end of file")
        pts = []
        for i in range(n):
            x, y = ints(lines[pos], 2); pos += 1
            if not (-10**4 <= x <= 10**4 and -10**4 <= y <= 10**4): fail("coordinate out of range")
            pts.append((x, y))
        if len(set(pts)) != n: fail("case %d: repeated point" % (tc + 1))
        for i in range(n):
            xi, yi = pts[i]
            seen = set()
            for j in range(i + 1, n):
                dx, dy = pts[j][0] - xi, pts[j][1] - yi
                g = gcd(dx, dy)
                dx //= g; dy //= g
                if dx < 0 or (dx == 0 and dy < 0): dx, dy = -dx, -dy
                key = dx * 40009 + dy
                if key in seen: fail("case %d: three collinear points" % (tc + 1))
                seen.add(key)
    if pos != len(lines): fail("trailing data")
    print("OK T=%d sum_n=%d" % (T, total))

main()
