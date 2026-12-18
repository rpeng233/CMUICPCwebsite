#!/usr/bin/env python3
"""Input validator for Problem B: python3 validator.py < NN.in
Checks the exact format (single spaces, no blank or trailing lines),
2 <= n <= 5*10^5, 1 <= u, v <= n and that the n-1 edges form a tree."""
import re
import sys


def main():
    data = sys.stdin.read()
    assert data.endswith("\n") and not data.endswith("\n\n"), "bad end of file"
    lines = data[:-1].split("\n")
    assert re.fullmatch(r"[1-9][0-9]*", lines[0]), "bad n"
    n = int(lines[0])
    assert 2 <= n <= 500000, "n out of range"
    assert len(lines) == n, "wrong number of lines"
    parent = list(range(n + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    pat = re.compile(r"([1-9][0-9]*) ([1-9][0-9]*)")
    for line in lines[1:]:
        m = pat.fullmatch(line)
        assert m, "bad edge line %r" % line
        u, v = int(m.group(1)), int(m.group(2))
        assert 1 <= u <= n and 1 <= v <= n, "endpoint out of range"
        ru, rv = find(u), find(v)
        assert ru != rv, "edges contain a cycle (or a loop / repeated edge)"
        parent[ru] = rv
    # n-1 edges without a cycle on n vertices: a tree
    print("ok n=%d" % n)


if __name__ == "__main__":
    main()
