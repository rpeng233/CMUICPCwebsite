#!/usr/bin/env python3
"""Cross-check of ../B.cpp against brute.cpp through checker.cpp.

    python3 stress.py <B binary> <brute binary> <checker binary> [random cases]

Runs every labelled tree with n <= 7 vertices (all Pruefer sequences) and
then random trees with 8 <= n <= 14 vertices.  For each tree the brute
force's own output and the solution's output are both passed to the checker
with the brute force's k as the optimum."""
import itertools
import os
import random
import subprocess
import sys
import tempfile


def prufer_to_edges(seq, n):
    deg = [1] * n
    for x in seq:
        deg[x] += 1
    edges = []
    for x in seq:
        leaf = min(v for v in range(n) if deg[v] == 1)
        edges.append((leaf, x))
        deg[leaf] -= 1
        deg[x] -= 1
    a, b = [v for v in range(n) if deg[v] == 1]
    edges.append((a, b))
    return edges


def main():
    sol, brute, chk = sys.argv[1:4]
    rounds = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
    tmp = tempfile.mkdtemp()
    fin, fout, fans = (os.path.join(tmp, x) for x in ("in", "out", "ans"))
    count = {1: 0, 2: 0}

    def run(n, edges):
        text = "%d\n" % n + "".join("%d %d\n" % (a + 1, b + 1) for a, b in edges)
        open(fin, "w").write(text)
        ans = subprocess.run([brute], input=text, capture_output=True, text=True).stdout
        out = subprocess.run([sol], input=text, capture_output=True, text=True).stdout
        open(fans, "w").write(ans)
        open(fout, "w").write(out)
        for f in (fans, fout):
            r = subprocess.run([chk, fin, f, fans], capture_output=True, text=True)
            if r.returncode != 0:
                print("FAIL", f, r.stderr, text)
                sys.exit(1)
        count[int(ans.split()[0])] += 1

    total = 0
    for n in range(2, 8):
        for seq in itertools.product(range(n), repeat=n - 2):
            run(n, prufer_to_edges(seq, n))
            total += 1
    print("all labelled trees with n <= 7:", total, "ok")
    rng = random.Random(1)
    for _ in range(rounds):
        n = rng.randint(8, 14)
        mode = rng.randrange(3)
        if mode == 0:
            edges = prufer_to_edges([rng.randrange(n) for _ in range(n - 2)], n)
        else:
            w = 1 + rng.randrange(3)
            perm = list(range(n))
            rng.shuffle(perm)
            edges = [(perm[rng.randrange(max(0, i - w), i)], perm[i]) for i in range(1, n)]
        run(n, edges)
    print("random trees with 8 <= n <= 14:", rounds, "ok")
    print("optimal k = 1:", count[1], " k = 2:", count[2])


if __name__ == "__main__":
    main()
