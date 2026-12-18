#!/usr/bin/env python3
"""Deterministic generator of the tests of Problem H.

    python3 gen.py            (run inside H/, with ../H.cpp compiled to ./sol)

writes NN.in for every test and the list of tests to stdout; the .ans files
are produced by the solution (any valid colouring is accepted, see checker.cpp).
A test is (columns, colours): the rook of row i stands in column columns[i]
and has colour colours[i] (both 0-based here).
"""
import itertools, random

tests = []  # (description, columns, colours)

def add(desc, cols, colours=None):
    n = len(cols)
    tests.append((desc, list(cols), list(colours) if colours else list(range(n))))

rng = random.Random(20261115)

def shuffled(n):
    p = list(range(n)); rng.shuffle(p); return p

def balanced(lo, hi, out):
    # rows listed top-down so that the Cartesian tree over the columns is balanced (BFS order)
    queue = [(lo, hi)]
    while queue:
        a, b = queue.pop(0)
        if a > b: continue
        m = (a + b) // 2
        out.append(m); queue.append((a, m - 1)); queue.append((m + 1, b))
    return out

add("sample", [0, 2, 1, 3], [0, 2, 3, 1])
for n in (2, 3):
    for cols in itertools.permutations(range(n)):
        for colours in itertools.permutations(range(n)):
            add("exhaustive n=%d" % n, cols, colours)
for cols in itertools.permutations(range(4)):
    add("every placement n=4, random colours", cols, shuffled(4))
for n in range(5, 10):
    ident = list(range(n))
    add("n=%d main diagonal (tree is a right path)" % n, ident)
    add("n=%d anti-diagonal (tree is a left path)" % n, ident[::-1], shuffled(n))
    add("n=%d balanced tree" % n, balanced(0, n - 1, []), shuffled(n))
    zig = []
    lo, hi = 0, n - 1
    while lo <= hi:
        zig.append(lo); lo += 1
        if lo <= hi: zig.append(hi); hi -= 1
    add("n=%d zigzag outside-in (tree is a zigzag path)" % n, zig, shuffled(n))
    add("n=%d zigzag inside-out (top rook in the middle column)" % n, zig[::-1], shuffled(n))
    add("n=%d cyclic shift by one" % n, [(i + 1) % n for i in range(n)], shuffled(n))
    add("n=%d cyclic shift by n-1" % n, [(i - 1) % n for i in range(n)], shuffled(n))
    half = n // 2
    add("n=%d two diagonal blocks swapped" % n, [(i + half) % n for i in range(n)], shuffled(n))
    add("n=%d adjacent transpositions" % n,
        [i + 1 if i % 2 == 0 and i + 1 < n else (i - 1 if i % 2 == 1 else i) for i in range(n)], shuffled(n))
    add("n=%d top rook in the last column, rest increasing" % n, [n - 1] + list(range(n - 1)), shuffled(n))
    add("n=%d bottom rook in the first column, rest increasing" % n, list(range(1, n)) + [0], shuffled(n))
    for _ in range(4 if n < 9 else 20):
        add("n=%d random" % n, shuffled(n), shuffled(n))

if __name__ == "__main__":
    for idx, (desc, cols, colours) in enumerate(tests, 1):
        n = len(cols)
        rows = [["."] * n for _ in range(n)]
        for i in range(n):
            rows[i][cols[i]] = str(colours[i] + 1)
        with open("%03d.in" % idx if len(tests) > 99 else "%02d.in" % idx, "w") as f:
            f.write("%d\n" % n + "".join("".join(r) + "\n" for r in rows))
        print("%d\t%s" % (idx, desc))
