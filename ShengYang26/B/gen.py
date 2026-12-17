#!/usr/bin/env python3
"""Deterministic test generator for Problem B "Oddly Covered".

    python3 gen.py <id>        print the input of test <id> to stdout
    python3 gen.py list        print the table of tests (id, n, kind, committed?)
    python3 gen.py write       write every committed .in file (NN.in) here
    python3 gen.py write-big   write the large tests that are not committed

Test 01 is the sample of the statement.  The .ans files are produced by
running ../B.cpp on the .in files (01.ans is the sample output of the
statement); the checker only reads the first number (the optimal k) of an
.ans file.
"""
import random
import sys

N_MAX = 500000

SAMPLE = "7\n1 3\n2 3\n3 4\n4 5\n4 6\n5 7\n"


def path(n, rng):
    return [(i - 1, i) for i in range(1, n)]


def star(n, rng):
    return [(0, i) for i in range(1, n)]


def uniform(n, rng):
    return [(rng.randrange(i), i) for i in range(1, n)]


def deep(w):
    def f(n, rng):
        return [(rng.randrange(max(0, i - w), i), i) for i in range(1, n)]
    return f


def shallow(n, rng):
    hubs = max(1, int(n ** 0.5))
    return [(rng.randrange(min(i, hubs)), i) for i in range(1, n)]


def caterpillar(n, rng):
    spine = (n + 1) // 2
    e = [(i - 1, i) for i in range(1, spine)]
    e += [(rng.randrange(spine), i) for i in range(spine, n)]
    return e


def full_caterpillar(n, rng):
    # every spine vertex carries exactly one leaf
    spine = (n + 1) // 2
    e = [(i - 1, i) for i in range(1, spine)]
    e += [(i - spine, i) for i in range(spine, n)]
    return e


def broom(n, rng):
    h = n // 2
    return [(i - 1, i) for i in range(1, h)] + [(h - 1, i) for i in range(h, n)]


def double_star(n, rng):
    h = n // 2
    return [(0, 1)] + [(0 if i < h else 1, i) for i in range(2, n)]


def spider(leg):
    # legs of length `leg` hanging from vertex 0
    def f(n, rng):
        return [(0 if (i - 1) % leg == 0 else i - 1, i) for i in range(1, n)]
    return f


def kary(k):
    def f(n, rng):
        return [((i - 1) // k, i) for i in range(1, n)]
    return f


def comb(n, rng):
    # spine with a pendant path of two vertices at every spine vertex
    s = (n + 2) // 3
    e = [(i - 1, i) for i in range(1, s)]
    nxt = s
    for i in range(s):
        if nxt < n:
            e.append((i, nxt)); nxt += 1
        if nxt < n:
            e.append((nxt - 1, nxt)); nxt += 1
    return e


def mixed(n, rng):
    # long path whose vertices carry random small subtrees
    h = n // 3
    e = [(i - 1, i) for i in range(1, h)]
    for i in range(h, n):
        e.append((rng.randrange(i) if rng.random() < 0.5 else rng.randrange(max(0, i - 3), i), i))
    return e


KINDS = {
    "path": path, "star": star, "uniform": uniform, "deep2": deep(2),
    "deep5": deep(5), "deep50": deep(50), "shallow": shallow,
    "caterpillar": caterpillar, "full_caterpillar": full_caterpillar,
    "broom": broom, "double_star": double_star, "spider2": spider(2),
    "spider3": spider(3), "spider700": spider(700), "binary": kary(2),
    "ternary": kary(3), "comb": comb, "mixed": mixed,
}

# (kind, n, relabel?)   relabel = random vertex labels, edge order and edge direction
TESTS = [
    None,                               # 01 sample
    ("path", 2, False), ("path", 3, False), ("path", 4, False), ("star", 4, False),
    ("path", 5, True), ("path", 7, True), ("star", 6, True), ("double_star", 6, True),
    ("spider2", 7, True), ("binary", 7, True), ("comb", 9, True), ("uniform", 8, True),
    ("uniform", 10, True), ("uniform", 13, True), ("deep2", 14, True), ("caterpillar", 15, True),
    ("uniform", 16, True), ("uniform", 16, True), ("deep5", 16, True),
    ("uniform", 100, True), ("deep2", 101, True), ("shallow", 300, True), ("mixed", 999, True),
    ("path", 1000, False), ("path", 1001, False), ("star", 2000, True), ("binary", 4095, True),
    ("uniform", 5000, True), ("caterpillar", 5000, True), ("full_caterpillar", 5000, True),
    ("comb", 5001, True), ("spider3", 10000, True), ("deep5", 20000, True), ("broom", 20000, True),
    ("uniform", 50000, True), ("path", 50000, True), ("mixed", 60000, True),
    # ---- large tests, not committed (write-big) ----
    ("path", N_MAX, False), ("path", N_MAX - 1, False), ("path", N_MAX, True), ("path", N_MAX - 1, True),
    ("star", N_MAX, True), ("uniform", N_MAX, True), ("uniform", N_MAX - 1, True),
    ("deep2", N_MAX, True), ("deep5", N_MAX, True), ("deep50", N_MAX, True), ("shallow", N_MAX, True),
    ("caterpillar", N_MAX, True), ("full_caterpillar", N_MAX, True), ("full_caterpillar", N_MAX - 1, True),
    ("broom", N_MAX, True), ("double_star", N_MAX, True),
    ("spider2", N_MAX, True), ("spider3", N_MAX, True), ("spider700", N_MAX, True),
    ("binary", N_MAX, True), ("ternary", N_MAX, True), ("comb", N_MAX, True), ("comb", N_MAX - 1, True),
    ("mixed", N_MAX, True),
]
COMMITTED = 38


def build(idx):
    if idx == 1:
        return SAMPLE
    kind, n, relabel = TESTS[idx - 1]
    rng = random.Random(20261115 * 1000 + idx)
    edges = KINDS[kind](n, rng)
    assert len(edges) == n - 1
    if relabel:
        perm = list(range(1, n + 1))
        rng.shuffle(perm)
        edges = [(perm[a], perm[b]) if rng.random() < 0.5 else (perm[b], perm[a]) for a, b in edges]
        rng.shuffle(edges)
    else:
        edges = [(a + 1, b + 1) for a, b in edges]
    return "%d\n" % n + "".join("%d %d\n" % e for e in edges)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "list"
    if arg == "list":
        for i in range(1, len(TESTS) + 1):
            t = TESTS[i - 1] or ("sample", 7, False)
            print("%02d %-17s n=%-7d %s %s" % (i, t[0], t[1], "relabelled" if t[2] else "natural   ",
                                              "committed" if i <= COMMITTED else "generated"))
    elif arg in ("write", "write-big"):
        ids = range(1, COMMITTED + 1) if arg == "write" else range(COMMITTED + 1, len(TESTS) + 1)
        for i in ids:
            with open("%02d.in" % i, "w") as f:
                f.write(build(i))
    else:
        sys.stdout.write(build(int(arg)))


if __name__ == "__main__":
    main()
