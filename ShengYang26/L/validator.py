#!/usr/bin/env python3
"""Input validator for Problem L (Picky Editor I).

usage: python3 validator.py < file.in      (exit 0 = valid)
       python3 validator.py L/*.in         (checks every file)
Strict format: first line T (no leading zeros, 1 <= T <= 10^6), then exactly T
lines, each a non-empty string over [a-z-]; sum of lengths <= 10^6; every line
ends with a single '\n'; nothing else in the file.
"""
import re
import sys

LIM = 10 ** 6


def check(data: bytes) -> str:
    if not data.endswith(b"\n"):
        return "file does not end with a newline"
    lines = data[:-1].split(b"\n")
    if not re.fullmatch(rb"[1-9][0-9]{0,6}", lines[0]):
        return "bad T"
    t = int(lines[0])
    if not 1 <= t <= LIM:
        return "T out of range"
    if len(lines) != t + 1:
        return "expected %d operation lines, found %d" % (t, len(lines) - 1)
    total = 0
    pat = re.compile(rb"[a-z-]+")
    for i, ln in enumerate(lines[1:], 1):
        if not pat.fullmatch(ln):
            return "line %d: empty or illegal character" % (i + 1)
        total += len(ln)
    if total > LIM:
        return "sum of n = %d exceeds 10^6" % total
    return ""


def main():
    if len(sys.argv) == 1:
        err = check(sys.stdin.buffer.read())
        if err:
            print("INVALID:", err)
            sys.exit(1)
        print("ok")
        return
    bad = 0
    for name in sys.argv[1:]:
        with open(name, "rb") as f:
            err = check(f.read())
        if err:
            bad += 1
            print("%s: INVALID: %s" % (name, err))
    print("%d files checked, %d invalid" % (len(sys.argv) - 1, bad))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
