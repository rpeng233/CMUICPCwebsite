#!/usr/bin/env python3
"""Test generator for Shenyang 2026 J "Lupus I".

usage: gen.py [--full] [outdir]

Writes NN.in for every test into outdir (default: the folder of this file).
Everything is deterministic (each test has its own fixed seed).
Without --full only the committed tests are written; with --full the
full-size tests that are too large to commit are written as well.
The answers are produced by the solution:  ./J < NN.in > NN.ans
"""
import os
import random
import sys

NMAX = 200000
TESTS = []  # (name, builder, committed)


def test(committed=True):
    def deco(f):
        TESTS.append((f.__name__, f, committed))
        return f
    return deco


# ---------------------------------------------------------------- queries
def q_random(rng, n, q):
    res = []
    for _ in range(q):
        l = rng.randint(1, n)
        r = rng.randint(1, n)
        res.append((min(l, r), max(l, r)))
    return res


def q_short(rng, n, q, maxlen):
    res = []
    for _ in range(q):
        l = rng.randint(1, n)
        res.append((l, min(n, l + rng.randint(0, maxlen))))
    return res


def q_mixed(rng, n, q, maxlen=70):
    res = [(1, n), (1, 1), (n, n)]
    res += q_random(rng, n, (q - 3) // 3)
    res += q_short(rng, n, (q - 3) // 3, maxlen)
    res += q_short(rng, n, q - len(res), 3 * maxlen)
    rng.shuffle(res)
    return res[:q]


def q_all(n):
    return [(l, r) for l in range(1, n + 1) for r in range(l, n + 1)]


# ----------------------------------------------------------------- arrays
def rand_chain(rng, m, length):
    """A chain of `length` distinct masks of m bits (length <= m+1), in increasing order."""
    order = list(range(m))
    rng.shuffle(order)
    sizes = sorted(rng.sample(range(m + 1), length))
    res = []
    for s in sizes:
        x = 0
        for b in order[:s]:
            x |= 1 << b
        res.append(x)
    return res


def chain_blocks(rng, n, m, blk, arrange):
    """Blocks of pairwise comparable values (a chain each); consecutive blocks unrelated.
    Every scan runs to the end of its block: about 2*n*blk comparisons."""
    seen = set()
    a = []
    while len(a) < n:
        c = [x for x in rand_chain(rng, m, min(blk, m + 1)) if x not in seen]
        if arrange == "shuffle":
            rng.shuffle(c)
        elif arrange == "desc":
            c.reverse()
        for x in c:
            seen.add(x)
        a += c
    return a[:n]


def distinct_random(rng, n, m, bits=None):
    seen = set()
    a = []
    while len(a) < n:
        if bits is None:
            x = rng.getrandbits(m)
        else:
            x = 0
            for b in rng.sample(range(m), rng.randint(*bits)):
                x |= 1 << b
        if x not in seen:
            seen.add(x)
            a.append(x)
    return a


def fixed_popcount(rng, n, m, k):
    seen = set()
    a = []
    while len(a) < n:
        x = 0
        for b in rng.sample(range(m), k):
            x |= 1 << b
        if x not in seen:
            seen.add(x)
            a.append(x)
    return a


def crown(rng, n, m, period, top):
    """Low half: an antichain (fixed popcount). High values: all low bits set plus a
    prefix of the high bits, so they are supermasks of every low value and form a chain.
    Every `period` positions a run of `top` high values is inserted: the high values
    are comparable with everything, the low ones only with the high ones."""
    h = m // 2
    low = fixed_popcount(rng, n, h, h // 2)
    full = (1 << h) - 1
    order = list(range(h, m))
    rng.shuffle(order)
    highs = []
    x = full
    highs.append(x)
    for b in order:
        x |= 1 << b
        highs.append(x)
    a = []
    li = 0
    hi = 0
    while len(a) < n:
        for _ in range(period):
            if li < n:
                a.append(low[li])
                li += 1
        for _ in range(top):
            if hi < len(highs):
                a.append(highs[hi])
                hi += 1
    return a[:n]


def emit(n, m, a, qs):
    assert len(a) == n and len(set(a)) == n and all(0 <= x < (1 << m) for x in a)
    assert 1 <= n <= NMAX and 1 <= len(qs) <= NMAX and 1 <= m <= 60
    assert all(1 <= l <= r <= n for l, r in qs)
    out = ["%d %d %d" % (n, m, len(qs)), " ".join(map(str, a))]
    out += ["%d %d" % lr for lr in qs]
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ tests
@test()
def sample(rng):
    return emit(7, 3, [0, 5, 1, 3, 2, 4, 6], [(1, 7), (1, 4), (2, 6), (2, 4), (4, 5), (4, 7)])


@test()
def n1_m1(rng):
    return emit(1, 1, [1], [(1, 1)])


@test()
def n2_m1(rng):
    return emit(2, 1, [1, 0], q_all(2))


@test()
def n1_m60(rng):
    return emit(1, 60, [(1 << 60) - 1], [(1, 1)])


@test()
def all_m2(rng):
    return emit(4, 2, [1, 2, 0, 3], q_all(4))


@test()
def all_m3_sorted(rng):
    return emit(8, 3, list(range(8)), q_all(8))


@test()
def all_m4_shuffled(rng):
    a = list(range(16))
    rng.shuffle(a)
    return emit(16, 4, a, q_all(16))


@test()
def all_m5_gray(rng):
    a = [i ^ (i >> 1) for i in range(32)]
    return emit(32, 5, a, q_all(32))


@test()
def small_random_m6(rng):
    a = distinct_random(rng, 40, 6)
    return emit(40, 6, a, q_all(40))


@test()
def full_chain_m60_asc(rng):
    a = [(1 << k) - 1 for k in range(61)]
    return emit(61, 60, a, q_all(61))


@test()
def full_chain_m60_shuffled(rng):
    a = rand_chain(rng, 60, 61)
    rng.shuffle(a)
    return emit(61, 60, a, q_all(61))


@test()
def powers_of_two_m60(rng):
    # an antichain: only ranges of length 1 have an anchored value
    a = [1 << k for k in range(60)]
    rng.shuffle(a)
    return emit(60, 60, a, q_all(60))


@test()
def antichain_with_zero_and_full(rng):
    # 0 and 2^m-1 are comparable with everything, nothing else is
    a = fixed_popcount(rng, 298, 60, 30)
    a.insert(100, 0)
    a.insert(200, (1 << 60) - 1)
    return emit(300, 60, a, q_all(300))


@test()
def high_bits_only_m60(rng):
    # values differ only in bits 32..59: breaks 32-bit arithmetic
    a = [x << 32 for x in distinct_random(rng, 250, 28, bits=(0, 6))]
    return emit(250, 60, a, q_all(250))


@test()
def chain_blocks_small(rng):
    a = chain_blocks(rng, 400, 12, 13, "shuffle")
    return emit(400, 12, a, q_all(400))


@test()
def two_interleaved_chains(rng):
    # two chains on disjoint bit sets, interleaved: neighbours incomparable,
    # yet every value has far-away comparable ones (comparability is not transitive)
    c1 = [(1 << k) - 1 for k in range(1, 31)]
    c2 = [((1 << k) - 1) << 30 for k in range(1, 31)]
    a = []
    for x, y in zip(c1, c2):
        a += [x, y]
    return emit(60, 60, a, q_all(60))


@test()
def sparse_random_mid(rng):
    n = 20000
    a = distinct_random(rng, n, 60, bits=(0, 3))
    return emit(n, 60, a, q_mixed(rng, n, 20000))


@test()
def dense_random_mid(rng):
    n = 20000
    a = distinct_random(rng, n, 60)
    return emit(n, 60, a, q_mixed(rng, n, 20000))


@test()
def all_m14_shuffled(rng):
    n = 1 << 14
    a = list(range(n))
    rng.shuffle(a)
    return emit(n, 14, a, q_mixed(rng, n, 20000))


@test()
def all_m14_sorted(rng):
    n = 1 << 14
    return emit(n, 14, list(range(n)), q_mixed(rng, n, 20000))


@test()
def chain_blocks_mid_m60(rng):
    n = 20000
    a = chain_blocks(rng, n, 60, 61, "shuffle")
    return emit(n, 60, a, q_mixed(rng, n, 20000, 61))


@test()
def crown_mid(rng):
    n = 20000
    a = crown(rng, n, 60, 700, 1)
    return emit(n, 60, a, q_mixed(rng, n, 20000, 2000))


@test()
def crown_runs_mid(rng):
    n = 20000
    a = crown(rng, n, 60, 2500, 4)
    return emit(n, 60, a, q_mixed(rng, n, 20000, 6000))


@test()
def few_bits_m5_blocks(rng):
    # small m, many short chains
    n = 32
    a = chain_blocks(rng, n, 5, 6, "asc")
    return emit(n, 5, a, q_all(n))


@test()
def max_chain_blocks_m60(rng):
    # worst case of the scan: n/61 chains of 61 values, about 2*60*n comparisons
    n = NMAX
    a = chain_blocks(rng, n, 60, 61, "shuffle")
    # q is kept at 50000 so that the committed data stays below 10 MB
    return emit(n, 60, a, q_mixed(rng, n, 50000, 61))


# ---- full-size tests, regenerated with --full (not committed) ----
@test(False)
def max_all_m17_shuffled(rng):
    n = 1 << 17
    a = list(range(n))
    rng.shuffle(a)
    return emit(n, 17, a, q_mixed(rng, n, NMAX))


@test(False)
def max_all_m17_sorted(rng):
    n = 1 << 17
    return emit(n, 17, list(range(n)), q_mixed(rng, n, NMAX))


@test(False)
def max_dense_random_m60(rng):
    a = distinct_random(rng, NMAX, 60)
    return emit(NMAX, 60, a, q_mixed(rng, NMAX, NMAX))


@test(False)
def max_sparse_random_m60(rng):
    a = distinct_random(rng, NMAX, 60, bits=(0, 4))
    return emit(NMAX, 60, a, q_mixed(rng, NMAX, NMAX))


@test(False)
def max_chain_blocks_m60_asc(rng):
    a = chain_blocks(rng, NMAX, 60, 61, "asc")
    return emit(NMAX, 60, a, [(1, NMAX)] * 1000 + q_mixed(rng, NMAX, NMAX - 1000, 61))


@test(False)
def max_chain_blocks_m60_desc(rng):
    a = chain_blocks(rng, NMAX, 60, 61, "desc")
    return emit(NMAX, 60, a, q_short(rng, NMAX, NMAX, 61))


@test(False)
def max_crown(rng):
    # 60-value chain spread over an antichain: a solution that rescans the range of
    # every query, or that scans without stopping at the first incomparable value, is quadratic
    a = crown(rng, NMAX, 60, 6500, 1)
    return emit(NMAX, 60, a, q_mixed(rng, NMAX, NMAX, 20000))


@test(False)
def max_crown_runs(rng):
    a = crown(rng, NMAX, 60, 60000, 10)
    return emit(NMAX, 60, a, q_random(rng, NMAX, NMAX))


@test(False)
def max_chain_blocks_m20(rng):
    a = chain_blocks(rng, NMAX, 20, 21, "shuffle")
    return emit(NMAX, 20, a, q_mixed(rng, NMAX, NMAX, 21))


def main():
    args = sys.argv[1:]
    full = "--full" in args
    args = [x for x in args if x != "--full"]
    outdir = args[0] if args else os.path.dirname(os.path.abspath(__file__))
    for idx, (name, f, committed) in enumerate(TESTS, 1):
        if not committed and not full:
            continue
        data = f(random.Random(20261115 * 1000 + idx))
        with open(os.path.join(outdir, "%02d.in" % idx), "w") as fh:
            fh.write(data)
        print("%02d %s%s" % (idx, name, "" if committed else "  (not committed)"))


main()
