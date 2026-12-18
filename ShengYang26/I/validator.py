#!/usr/bin/env python3
"""Input validator for Problem I. Usage: validator.py < XX.in  (exit 0 = valid)."""
import sys


def main():
    data = sys.stdin.read()
    lines = data.split("\n")
    assert lines[-1] == "", "file must end with a newline"
    lines.pop()
    for ln in lines:
        assert ln == ln.strip() and "  " not in ln and ln != "", "bad whitespace"
    T = int(lines[0])
    assert len(lines[0].split()) == 1 and 1 <= T <= 10**4
    assert len(lines) == 1 + 2 * T, "wrong number of lines"
    total = 0
    for t in range(T):
        head = lines[1 + 2 * t].split()
        assert len(head) == 2
        n, k = int(head[0]), int(head[1])
        assert 3 <= n < 2 * 10**5 and k >= 2
        assert (n - 1) % (2 * (k - 1)) == 0, "(n-1) not divisible by 2(k-1)"
        a = lines[2 + 2 * t].split()
        assert len(a) == n
        for x in a:
            assert x == str(int(x)) and 1 <= int(x) <= 10**9
        total += n
    assert total <= 2 * 10**5, "sum of n too large"


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, ValueError, IndexError) as e:
        print("INVALID:", e, file=sys.stderr)
        sys.exit(1)
