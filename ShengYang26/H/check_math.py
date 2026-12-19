#!/usr/bin/env python3
"""Checks the statement and the Lemma of ../math_en/H.tex on every rook placement
with n <= 7: the owner colouring is the union of the three rectangles, every
colour is a convex four-connected region, the rooks are the unique selection,
and the colouring equals the output of the solution (binary ./sol if present).
"""
import itertools, os, subprocess

def owner_colouring(n, row):            # row[j] = row of the rook of column j (0-based)
    own = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if row[j] <= i:
                own[i][j] = j
                continue
            a = b = j
            while a > 0 and row[a - 1] > i: a -= 1
            while b < n - 1 and row[b + 1] > i: b += 1
            cand = [k for k in (a - 1, b + 1) if 0 <= k < n]
            assert cand and all(row[k] <= i for k in cand)
            own[i][j] = max(cand, key=lambda k: row[k])
    return own

def rectangles(n, row, c):
    s = row[c]
    left = 1 + max([-1] + [k for k in range(c) if row[k] < s])
    right = -1 + min([n] + [k for k in range(c + 1, n) if row[k] < s])
    dl = min([n] + [row[k] for k in range(left, c)])
    dr = min([n] + [row[k] for k in range(c + 1, right + 1)])
    cells = {(i, c) for i in range(s, n)}
    cells |= {(i, j) for i in range(s, dl) for j in range(left, c)}
    cells |= {(i, j) for i in range(s, dr) for j in range(c + 1, right + 1)}
    return cells

def convex_connected(cells):
    for (i, j) in cells:
        for (x, y) in cells:
            if i == x and any((i, k) not in cells for k in range(min(j, y), max(j, y))): return False
            if j == y and any((k, j) not in cells for k in range(min(i, x), max(i, x))): return False
    start = next(iter(cells)); seen = {start}; stack = [start]
    while stack:
        i, j = stack.pop()
        for d in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if d in cells and d not in seen: seen.add(d); stack.append(d)
    return seen == cells

def selections(n, own):
    return sum(1 for p in itertools.permutations(range(n)) if len({own[i][p[i]] for i in range(n)}) == n)

total = 0
for n in range(1, 8):
    for row in itertools.permutations(range(n)):
        own = owner_colouring(n, row)
        for c in range(n):
            region = {(i, j) for i in range(n) for j in range(n) if own[i][j] == c}
            assert region == rectangles(n, row, c), (row, c)
            assert convex_connected(region)
            assert own[row[c]][c] == c
        assert selections(n, own) == 1, row
        if n >= 2 and os.path.exists("./sol"):
            grid = [["."] * n for _ in range(n)]
            for j in range(n): grid[row[j]][j] = str(j + 1)
            inp = "%d\n" % n + "".join("".join(r) + "\n" for r in grid)
            out = subprocess.run(["./sol"], input=inp.encode(), capture_output=True).stdout.decode().split()
            assert out == ["".join(str(own[i][j] + 1) for j in range(n)) for i in range(n)], row
        total += 1
print("checked", total, "placements")
