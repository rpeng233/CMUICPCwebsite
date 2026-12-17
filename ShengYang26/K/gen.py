#!/usr/bin/env python3
"""Deterministic test generator for Shenyang 2026 K (Lupus II).

usage: python3 gen.py <id>           print test <id> to stdout
       python3 gen.py --all [dir]    write every NN.in into dir (default: .)
       python3 gen.py --list         list ids and descriptions

Test 01 is the sample of the statement.  Every test depends only on its id
(random.Random(id)), so the full-size tests that are not committed can be
regenerated exactly; answers come from K.cpp (see README.md).
"""
import random
import sys
from math import comb

MAXN = 200000


def popcount(x):
    return bin(x).count('1')


def spread(x, bits):
    """place bit i of x at position bits[i]"""
    r = 0
    i = 0
    while x:
        if x & 1:
            r |= 1 << bits[i]
        x >>= 1
        i += 1
    return r


def layer(k, i):
    """all k-bit values of popcount i"""
    if i == 0:
        return [0]
    out = []
    x = (1 << i) - 1
    lim = 1 << k
    while x < lim:
        out.append(x)
        c = x & -x
        r = x + c
        x = (((r ^ x) >> 2) // c) | r
    return out


# ---------------------------------------------------------------- values

def vals_random(rnd, n, m):
    if (1 << m) <= 4 * n:
        return rnd.sample(range(1 << m), n)
    s = set()
    while len(s) < n:
        s.add(rnd.getrandbits(m))
    v = list(s)
    rnd.shuffle(v)
    return v


def vals_stack(rnd, m, sizes, kinds, cap, order):
    """Components stacked by containment.  The bits are cut into groups of the
    given sizes; block j has all bits of earlier groups set, all bits of later
    groups clear, and a pattern on its own group chosen by kinds[j]:
      'rand'   random proper nonempty subsets
      'layers' a few complete popcount layers (minimal anchored sets = layers)
      'near'   complete layers with one element missing (answer = |B|)
      'dup'    random subsets where the group's bits come in equal pairs/triples
      'duplay' complete layers on classes of equal bits
      'one'    a single element (component of size 1)
    Returns (values, block boundaries in the array) ; order is 'blocks'
    (contiguous blocks, shuffled inside) or 'shuffle'."""
    perm = list(range(m))
    rnd.shuffle(perm)
    blocks = []
    lowmask = 0
    pos = 0
    for sz, kind in zip(sizes, kinds):
        bits = perm[pos:pos + sz]
        pos += sz
        cur = set()
        if kind == 'one':
            cur.add(0)
        elif kind == 'rand':
            want = min(cap, (1 << sz) - 2)
            if want >= (1 << sz) // 2:
                allv = list(range(1, (1 << sz) - 1))
                rnd.shuffle(allv)
                cur = set(allv[:want])
            else:
                while len(cur) < want:
                    x = rnd.getrandbits(sz)
                    if 0 < x < (1 << sz) - 1:
                        cur.add(x)
        elif kind in ('layers', 'near'):
            ls = list(range(1, sz))
            rnd.shuffle(ls)
            tot = 0
            for i in ls:
                c = comb(sz, i)
                if tot + c > cap:
                    continue
                tot += c
                cur.update(layer(sz, i))
            if not cur:
                cur.update(layer(sz, 1))
            if kind == 'near' and len(cur) > 2:
                cur.discard(rnd.choice(sorted(cur)))
        elif kind in ('dup', 'duplay'):
            k = max(2, sz // rnd.choice([2, 3]))
            k = min(k, sz)
            cls = [i % k for i in range(sz)]
            rnd.shuffle(cls)
            if kind == 'dup':
                want = min(cap, (1 << k) - 2)
                base = set()
                if want >= (1 << k) // 2:
                    allv = list(range(1, (1 << k) - 1))
                    rnd.shuffle(allv)
                    base = set(allv[:want])
                else:
                    while len(base) < want:
                        x = rnd.getrandbits(k)
                        if 0 < x < (1 << k) - 1:
                            base.add(x)
            else:
                base = set()
                ls = list(range(1, k))
                rnd.shuffle(ls)
                tot = 0
                for i in ls:
                    c = comb(k, i)
                    if tot + c > cap:
                        continue
                    tot += c
                    base.update(layer(k, i))
                if not base:
                    base.update(layer(k, 1))
            for x in base:
                y = 0
                for i in range(sz):
                    if x >> cls[i] & 1:
                        y |= 1 << i
                cur.add(y)
        blk = [lowmask | spread(x, bits) for x in sorted(cur)]
        rnd.shuffle(blk)
        blocks.append(blk)
        for b in bits:
            lowmask |= 1 << b
    if order == 'blocks':
        rnd.shuffle(blocks)
    vals = []
    bounds = [0]
    for blk in blocks:
        vals += blk
        bounds.append(len(vals))
    if order == 'shuffle':
        rnd.shuffle(vals)
    return vals, bounds


def vals_cube_by_popcount(rnd, m, sh=True):
    """all 2^m values, grouped by popcount (layers in random order)"""
    ls = list(range(m + 1))
    if sh:
        rnd.shuffle(ls)
    vals = []
    bounds = [0]
    for i in ls:
        l = layer(m, i)
        rnd.shuffle(l)
        vals += l
        bounds.append(len(vals))
    return vals, bounds


def vals_segments(rnd, n, m, nseg):
    """Array cut into segments; each segment has its own classes of equal bits,
    so the partition of the bits of a range changes all along the array."""
    used = set()
    vals = []
    bounds = [0]
    for s in range(nseg):
        target = (n * (s + 1)) // nseg - len(vals)
        k = rnd.randint(max(2, min(m, 12)), m) if m >= 2 else 1
        while (1 << k) < 4 * target and k < m:
            k += 1
        cls = [i % k for i in range(m)]
        rnd.shuffle(cls)
        got = 0
        tries = 0
        while got < target and tries < 50 * target + 100:
            tries += 1
            x = rnd.getrandbits(k)
            y = 0
            for i in range(m):
                if x >> cls[i] & 1:
                    y |= 1 << i
            if y not in used:
                used.add(y)
                vals.append(y)
                got += 1
        bounds.append(len(vals))
    return vals, bounds


def vals_partition_chain(rnd, n, m):
    """Worst case for the number of maximal ranges through one position.
    Going left from the centre, stage a keeps bits 0..a-1 free and all other
    bits equal; going right, stage b keeps the top b bits free and all other
    bits equal.  Every pair (a, b) with a + b < m gives a different maximal
    range [start of left stage a, end of right stage b].
    Returns (values, left stage starts, right stage ends, centre)."""
    half = n // 2
    na = (m - 1) // 2 + (m - 1) % 2
    nb = (m - 1) // 2
    used = set()

    def stage_vals(a, top, want):
        out = []
        tries = 0
        while len(out) < want and tries < 30 * want + 64:
            tries += 1
            x = rnd.getrandbits(a)
            rest = rnd.getrandbits(1)
            if top:
                y = (x << (m - a)) | (((1 << (m - a)) - 1) if rest else 0)
            else:
                y = x | ((((1 << (m - a)) - 1) << a) if rest else 0)
            if y not in used:
                used.add(y)
                out.append(y)
        return out

    left = []      # stage 1 nearest the centre
    for a in range(1, na + 1):
        left.append(stage_vals(a, False, min(max(1, half // na), 1 << max(0, a - 1))))
    right = []
    for b in range(1, nb + 1):
        right.append(stage_vals(b, True, min(max(1, half // max(nb, 1)), 1 << max(0, b - 1))))
    # pad the outermost stages up to n
    while sum(map(len, left)) < half and len(left[-1]) < half:
        extra = stage_vals(na, False, half - sum(map(len, left)))
        if not extra:
            break
        left[-1] += extra
    tot_r = n - sum(map(len, left))
    while right and sum(map(len, right)) < tot_r:
        extra = stage_vals(nb, True, tot_r - sum(map(len, right)))
        if not extra:
            break
        right[-1] += extra
    vals = []
    lstart = []
    for st in reversed(left):
        lstart.append(len(vals) + 1)
        vals += st
    lstart.reverse()            # lstart[a-1] = 1-based start of left stage a
    centre = len(vals)
    rend = []
    for st in right:
        vals += st
        rend.append(len(vals))  # rend[b-1] = 1-based end of right stage b
    return vals, lstart, rend, centre


# --------------------------------------------------------------- queries

def q_all(n):
    return [(l, r, t) for l in range(1, n + 1) for r in range(l, n + 1) for t in range(l, r + 1)]


def q_random(rnd, n, q):
    out = []
    for _ in range(q):
        l = rnd.randint(1, n)
        r = rnd.randint(1, n)
        if l > r:
            l, r = r, l
        out.append((l, r, rnd.randint(l, r)))
    return out


def q_long(rnd, n, q):
    out = []
    w = max(1, n // 50)
    for _ in range(q):
        l = rnd.randint(1, min(n, w))
        r = rnd.randint(max(l, n - w + 1), n)
        out.append((l, r, rnd.randint(l, r)))
    return out


def q_short(rnd, n, q, w):
    out = []
    for _ in range(q):
        l = rnd.randint(1, n)
        r = min(n, l + rnd.randint(0, w))
        out.append((l, r, rnd.randint(l, r)))
    return out


def q_bounds(rnd, n, q, bounds, jitter=1):
    """ranges whose ends sit on (or one off) the given 0-based cut positions"""
    out = []
    nb = len(bounds)
    for _ in range(q):
        i = rnd.randrange(nb - 1)
        j = rnd.randrange(i + 1, min(nb, i + 1 + rnd.choice([1, 1, 2, 3, nb])))
        l = bounds[i] + 1
        r = bounds[j]
        if rnd.random() < 0.3:
            l += rnd.randint(-jitter, jitter)
        if rnd.random() < 0.3:
            r += rnd.randint(-jitter, jitter)
        l = max(1, min(n, l))
        r = max(1, min(n, r))
        if l > r:
            l, r = r, l
        out.append((l, r, rnd.randint(l, r)))
    return out


def q_mix(rnd, n, q, bounds=None):
    parts = [q_random(rnd, n, q // 4), q_long(rnd, n, q // 4), q_short(rnd, n, q // 8, 40)]
    rest = q - sum(map(len, parts))
    if bounds and len(bounds) > 1:
        parts.append(q_bounds(rnd, n, rest, bounds))
    else:
        parts.append(q_random(rnd, n, rest))
    out = [x for p in parts for x in p]
    rnd.shuffle(out)
    return out


# ----------------------------------------------------------------- tests

def split_sizes(rnd, m, lo, hi):
    sizes = []
    left = m
    while left > 0:
        s = min(left, rnd.randint(lo, hi))
        if left - s < lo and left - s > 0:
            s = left
        sizes.append(s)
        left -= s
    return sizes


def big(kind, n, q, rnd):
    """the full-size families; also used at reduced size for committed tests"""
    if kind == 'cube_pop':                 # all 2^m values grouped by popcount
        m = max(1, n.bit_length() - 1)
        vals, bounds = vals_cube_by_popcount(rnd, m)
        return m, vals, q_bounds(rnd, len(vals), q, bounds)
    if kind == 'cube_rand':                # all 2^m values, random order
        m = max(1, n.bit_length() - 1)
        vals = list(range(1 << m))
        rnd.shuffle(vals)
        return m, vals, q_mix(rnd, len(vals), q)
    if kind == 'sorted':                   # 0..n-1 in order: aligned ranges are subcubes
        m = max(1, (n - 1).bit_length())
        vals = list(range(n))
        qs = []
        for _ in range(q):
            k = rnd.randint(0, m)
            w = 1 << k
            c = rnd.randrange(0, max(1, n // w)) * w
            l, r = c + 1, min(n, c + w * rnd.choice([1, 1, 1, 2, 3]))
            if rnd.random() < 0.25:
                l = max(1, min(n, l + rnd.randint(-1, 1)))
            if rnd.random() < 0.25:
                r = max(1, min(n, r + rnd.randint(-1, 1)))
            if l > r:
                l, r = r, l
            qs.append((l, r, rnd.randint(l, r)))
        return m, vals, qs
    if kind == 'sorted60':                 # the same embedded in 60 bits (many constant / equal bits)
        k = max(1, (n - 1).bit_length())
        cls = [i % k for i in range(60)]
        rnd.shuffle(cls)
        vals = []
        for x in range(n):
            y = 0
            for i in range(60):
                if x >> cls[i] & 1:
                    y |= 1 << i
            vals.append(y)
        m2, _, qs = big('sorted', n, q, rnd)
        return 60, vals, qs
    if kind == 'random60':
        vals = vals_random(rnd, n, 60)
        return 60, vals, q_mix(rnd, n, q)
    if kind == 'random60_long':
        vals = vals_random(rnd, n, 60)
        return 60, vals, q_long(rnd, n, q)
    if kind == 'short':
        vals = vals_random(rnd, n, 60)
        return 60, vals, q_short(rnd, n, q, 3)
    if kind in ('stack_layers', 'stack_near', 'stack_rand', 'stack_mix', 'stack_dup'):
        m = 60
        g = 4 if n > 50000 else 6
        if kind == 'stack_dup':
            g = 2
        sizes = split_sizes(rnd, m, m // g - 2, m // g + 2)
        opts = {'stack_layers': ['layers'], 'stack_near': ['near', 'layers'],
                'stack_rand': ['rand'], 'stack_dup': ['dup', 'duplay'],
                'stack_mix': ['rand', 'layers', 'near', 'dup', 'duplay', 'one']}[kind]
        kinds = [rnd.choice(opts) for _ in sizes]
        order = 'blocks' if kind != 'stack_rand' else 'shuffle'
        vals, bounds = vals_stack(rnd, m, sizes, kinds, n // len(sizes), order)
        return m, vals, q_mix(rnd, len(vals), q, bounds)
    if kind == 'segments':
        vals, bounds = vals_segments(rnd, n, 60, 400 if n > 50000 else 60)
        return 60, vals, q_mix(rnd, len(vals), q, bounds)
    if kind == 'segments_few':
        vals, bounds = vals_segments(rnd, n, 60, 59)
        return 60, vals, q_bounds(rnd, len(vals), q, bounds, jitter=2)
    if kind in ('chain', 'chain_rand'):
        vals, lstart, rend, centre = vals_partition_chain(rnd, n, 60)
        nn = len(vals)
        if kind == 'chain_rand':
            return 60, vals, q_mix(rnd, nn, q, sorted(set([x - 1 for x in lstart] + rend)))
        pairs = [(a, b) for a in range(len(lstart)) for b in range(len(rend))]
        qs = []
        for i in range(q):
            a, b = pairs[i % len(pairs)]
            la = lstart[a]
            ra = lstart[a - 1] - 1 if a > 0 else centre
            lb = rend[b - 1] + 1 if b > 0 else centre + 1
            rb = rend[b]
            if i < 2 * len(pairs):       # make the scan cover the whole maximal range
                l, r = (la, rb) if i < len(pairs) else (ra, lb)
            else:
                l, r = rnd.randint(la, ra), rnd.randint(lb, rb)
            qs.append((l, r, rnd.randint(l, r)))
        return 60, vals, qs
    if kind == 'chain_ends':
        # ~880 maximal ranges that all span almost the whole array: the bulk
        # keeps bits 17..59 equal; 41 single elements at each end split that
        # block one bit at a time, from below on the left and from above on
        # the right.  Each pair (a, b), a + b <= 41, is a maximal range.
        lowb = 17
        if n < 1000:
            lowb = max(1, n.bit_length() - 2)
        blk = 60 - lowb
        na = nb = min(blk - 2, max(1, n // 4))
        used = set()

        def uniq(f):
            while True:
                y = f()
                if y not in used:
                    used.add(y)
                    return y
        left = []
        for a in range(1, na + 1):
            # bits lowb..lowb+a-1 free, bit lowb+a-1 differs from the rest of the block
            def f():
                x = rnd.getrandbits(lowb + a - 1)
                top = rnd.getrandbits(1)
                y = x | ((1 - top) << (lowb + a - 1))
                if top:
                    y |= ((1 << (60 - lowb - a)) - 1) << (lowb + a)
                return y
            left.append(uniq(f))
        right = []
        for b in range(1, nb + 1):
            def f():
                x = rnd.getrandbits(lowb)
                hi = rnd.getrandbits(b - 1) if b > 1 else 0
                rest = rnd.getrandbits(1)
                y = x | (hi << (60 - b + 1)) | ((1 - rest) << (60 - b))
                if rest:
                    y |= ((1 << (blk - b)) - 1) << lowb
                return y
            right.append(uniq(f))
        mid = []
        want = min(n - na - nb, (1 << (lowb + 1)) - 4)

        def g():
            x = rnd.getrandbits(lowb)
            return x | ((((1 << blk) - 1) << lowb) if rnd.getrandbits(1) else 0)
        for _ in range(want):
            mid.append(uniq(g))
        vals = left[::-1] + mid + right
        nn = len(vals)
        pairs = [(a, b) for a in range(0, na + 1) for b in range(0, nb + 1) if a + b <= blk - 2]
        rnd.shuffle(pairs)
        qs = []
        for i in range(q):
            a, b = pairs[i % len(pairs)]
            l = na - a + 1
            r = nn - nb + b
            if a == 0 and i >= len(pairs):
                l = rnd.randint(na + 1, na + max(1, want // 3))
            if b == 0 and i >= len(pairs):
                r = rnd.randint(nn - nb - max(1, want // 3), nn - nb)
            qs.append((l, r, rnd.randint(l, r)))
        return 60, vals, qs
    raise ValueError(kind)


BIG = ['cube_pop', 'cube_rand', 'sorted', 'sorted60', 'random60', 'random60_long', 'short',
       'stack_layers', 'stack_near', 'stack_rand', 'stack_mix', 'stack_dup',
       'segments', 'segments_few', 'chain', 'chain_rand', 'chain_ends']

SMALL = {
    2: 'n = 1, m = 1',
    3: 'n = 1, m = 60, value 2^60 - 1',
    4: 'm = 1, both values, all queries',
    5: 'm = 2, all 4 values, all queries',
    6: 'm = 3, all 8 values, all queries',
    7: 'm = 4, all 16 values in random order, all queries',
    8: 'm = 5, all 32 values grouped by popcount, all queries',
    9: 'm = 6, all 64 values in random order, all 45760 queries',
    10: 'm = 6, 20 random values, all queries',
    11: 'm = 6, complete layers 1, 2, 4 of the 6-cube plus 0 and 63, all queries',
    12: 'm = 6, layers 2 and 3 with one element of layer 3 moved to the end, all queries',
    13: 'm = 6, three pairs of equal bits (a 3-cube with every bit doubled), all queries',
    14: 'm = 6, two stacked 3-bit components and a chain, all queries',
    15: 'm = 5, layers of a 4-subcube with the fifth bit constant 1, plus chain values, all queries',
    16: 'm = 6, antichain (all values of popcount 3) in random order, all queries',
    17: 'm = 6, a chain 0 < 1 < 3 < ... < 63 with a few incomparable values, all queries',
    18: 'm = 60, n = 400: stacked components of mixed kinds, 4000 queries',
    19: 'm = 60, n = 400: complete layers only, 4000 queries on block boundaries',
    20: 'm = 60, n = 400: segments with changing classes of equal bits, 4000 queries',
    21: 'm = 60, n = 400: partition-chain construction, 4000 queries',
    22: 'm = 60, n = 400: random values, 4000 queries',
    23: 'm = 9, all 512 values grouped by popcount, 4000 queries on layer boundaries',
    24: 'm = 30, n = 400: layers 1 and 2 of 20 equal-bit classes, 4000 queries',
}


def small(tid, rnd):
    if tid == 2:
        return 1, [0], [(1, 1, 1)]
    if tid == 3:
        return 60, [(1 << 60) - 1], [(1, 1, 1)]
    if tid == 4:
        return 1, [1, 0], q_all(2)
    if tid in (5, 6, 7, 9):
        m = {5: 2, 6: 3, 7: 4, 9: 6}[tid]
        v = list(range(1 << m))
        rnd.shuffle(v)
        return m, v, q_all(len(v))
    if tid == 8:
        v, _ = vals_cube_by_popcount(rnd, 5)
        return 5, v, q_all(32)
    if tid == 10:
        v = rnd.sample(range(64), 20)
        return 6, v, q_all(20)
    if tid == 11:
        v = layer(6, 1) + layer(6, 2) + layer(6, 4) + [0, 63]
        rnd.shuffle(v)
        return 6, v, q_all(len(v))
    if tid == 12:
        l3 = layer(6, 3)
        rnd.shuffle(l3)
        v = layer(6, 2) + l3[:-1]
        rnd.shuffle(v)
        v.append(l3[-1])
        return 6, v, q_all(len(v))
    if tid == 13:
        v = [spread(x, [0, 2, 4]) | spread(x, [1, 3, 5]) for x in range(8)]
        v += [1, 4]
        rnd.shuffle(v)
        return 6, v, q_all(len(v))
    if tid == 14:
        v = [x for x in range(1, 7)] + [7 | (x << 3) for x in range(1, 7)] + [0, 7, 63]
        rnd.shuffle(v)
        return 6, v, q_all(len(v))
    if tid == 15:
        v = [16 | x for x in layer(4, 1) + layer(4, 3)] + [16, 31, 0]
        rnd.shuffle(v)
        return 5, v, q_all(len(v))
    if tid == 16:
        v = layer(6, 3)
        rnd.shuffle(v)
        return 6, v, q_all(len(v))
    if tid == 17:
        v = [(1 << i) - 1 for i in range(7)] + [2, 5, 6, 40, 48, 57]
        rnd.shuffle(v)
        return 6, v, q_all(len(v))
    if tid == 18:
        m, v, qs = big('stack_mix', 400, 4000, rnd)
        return m, v, qs
    if tid == 19:
        m, v, qs = big('stack_layers', 400, 4000, rnd)
        return m, v, qs
    if tid == 20:
        m, v, qs = big('segments', 400, 4000, rnd)
        return m, v, qs
    if tid == 21:
        m, v, qs = big('chain', 400, 4000, rnd)
        return m, v, qs
    if tid == 22:
        m, v, qs = big('random60', 400, 4000, rnd)
        return m, v, qs
    if tid == 23:
        m, v, qs = big('cube_pop', 512, 4000, rnd)
        return m, v, qs
    if tid == 24:
        cls = [i % 20 for i in range(30)]
        rnd.shuffle(cls)
        base = layer(20, 1) + layer(20, 2)
        v = [sum(1 << i for i in range(30) if x >> cls[i] & 1) for x in base]
        v += [0, (1 << 30) - 1]
        rnd.shuffle(v)
        n = len(v)
        return 30, v, q_long(rnd, n, 2000) + q_random(rnd, n, 2000)
    raise ValueError(tid)


FIRST_MID = 25
FIRST_FULL = FIRST_MID + len(BIG)
LAST = FIRST_FULL + len(BIG) - 1
MID_N = 6000


def describe(tid):
    if tid == 1:
        return 'sample of the statement'
    if tid in SMALL:
        return SMALL[tid]
    if FIRST_MID <= tid < FIRST_FULL:
        return 'family %s at n, q about %d' % (BIG[tid - FIRST_MID], MID_N)
    if FIRST_FULL <= tid <= LAST:
        return 'family %s at full size (n, q up to 200000)' % BIG[tid - FIRST_FULL]
    raise ValueError(tid)


def make(tid):
    if tid == 1:
        return ('7 3 6\n0 5 1 3 2 4 6\n1 7 4\n1 4 2\n2 6 4\n2 4 3\n4 5 5\n4 7 6\n')
    rnd = random.Random(tid)
    if tid in SMALL:
        m, vals, qs = small(tid, rnd)
    elif tid < FIRST_FULL:
        m, vals, qs = big(BIG[tid - FIRST_MID], MID_N, MID_N, rnd)
    else:
        m, vals, qs = big(BIG[tid - FIRST_FULL], MAXN, MAXN, rnd)
    n = len(vals)
    assert 1 <= n <= MAXN and 1 <= len(qs) <= MAXN and 1 <= m <= 60, (tid, n, len(qs), m)
    out = ['%d %d %d' % (n, m, len(qs)), ' '.join(map(str, vals))]
    out += ['%d %d %d' % x for x in qs]
    return '\n'.join(out) + '\n'


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == '--list':
        for t in range(1, LAST + 1):
            print('%02d  %s' % (t, describe(t)))
    elif len(sys.argv) >= 2 and sys.argv[1] == '--all':
        d = sys.argv[2] if len(sys.argv) > 2 else '.'
        for t in range(1, LAST + 1):
            with open('%s/%02d.in' % (d, t), 'w', newline='\n') as f:
                f.write(make(t))
    elif len(sys.argv) == 2:
        sys.stdout.write(make(int(sys.argv[1])))
    else:
        sys.stderr.write(__doc__)
        sys.exit(1)


if __name__ == '__main__':
    main()
