#!/usr/bin/env python3
"""Input validator for Problem H: validator.py < file.in (exit 0 iff valid)."""
import sys

def main():
    data = sys.stdin.read()
    assert data.endswith("\n") and "\r" not in data, "line endings"
    lines = data[:-1].split("\n")
    assert lines[0].isdigit() and str(int(lines[0])) == lines[0], "n"
    n = int(lines[0])
    assert 2 <= n <= 9, "2 <= n <= 9"
    assert len(lines) == n + 1, "number of lines"
    seen, cols = {}, set()
    for i, s in enumerate(lines[1:]):
        assert len(s) == n, "row length"
        digits = [(j, ch) for j, ch in enumerate(s) if ch != "."]
        assert all("1" <= ch <= str(n) for _, ch in digits), "bad character"
        assert len(digits) == 1, "exactly one rook per row"
        j, ch = digits[0]
        assert ch not in seen, "digit repeated"
        assert j not in cols, "two rooks in a column"
        seen[ch] = (i, j)
        cols.add(j)
    assert len(seen) == n

if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print("invalid:", e, file=sys.stderr)
        sys.exit(1)
