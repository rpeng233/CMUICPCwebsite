#!/usr/bin/env python3
"""Input validator for Shenyang 2026 K (Lupus II).

usage: python3 validator.py < XX.in      (exit code 0 = valid)
       python3 validator.py XX.in YY.in ...

Checks the exact format: single spaces, no leading zeros, no trailing
whitespace, final newline, and
  1 <= n, q <= 2*10^5, 1 <= m <= 60,
  0 <= a_i < 2^m, a_i pairwise distinct,
  1 <= l <= t <= r <= n.
"""
import re
import sys

INT = re.compile(r'^(0|[1-9][0-9]*)$')


def fail(msg):
    raise ValueError(msg)


def ints(line, k, what):
    parts = line.split(' ')
    if len(parts) != k:
        fail('%s: expected %d integers, got %d tokens' % (what, k, len(parts)))
    for p in parts:
        if not INT.match(p):
            fail('%s: bad token %r' % (what, p))
    return [int(p) for p in parts]


def validate(data):
    if not data.endswith('\n'):
        fail('missing final newline')
    lines = data[:-1].split('\n')
    if len(lines) < 2:
        fail('too few lines')
    n, m, q = ints(lines[0], 3, 'line 1')
    if not (1 <= n <= 200000):
        fail('n out of range')
    if not (1 <= q <= 200000):
        fail('q out of range')
    if not (1 <= m <= 60):
        fail('m out of range')
    if len(lines) != 2 + q:
        fail('expected %d lines, got %d' % (2 + q, len(lines)))
    a = ints(lines[1], n, 'line 2')
    for v in a:
        if not (0 <= v < (1 << m)):
            fail('a_i out of range: %d' % v)
    if len(set(a)) != n:
        fail('a_i not pairwise distinct')
    for i in range(q):
        l, r, t = ints(lines[2 + i], 3, 'line %d' % (3 + i))
        if not (1 <= l <= t <= r <= n):
            fail('line %d: need 1 <= l <= t <= r <= n' % (3 + i))


def main():
    if len(sys.argv) > 1:
        bad = 0
        for f in sys.argv[1:]:
            try:
                validate(open(f, newline='').read())
            except ValueError as e:
                bad += 1
                print('%s: INVALID: %s' % (f, e))
        print('%d files checked, %d invalid' % (len(sys.argv) - 1, bad))
        sys.exit(1 if bad else 0)
    try:
        validate(sys.stdin.read())
    except ValueError as e:
        print('INVALID: %s' % e)
        sys.exit(1)
    print('OK')


if __name__ == '__main__':
    main()
