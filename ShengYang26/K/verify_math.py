#!/usr/bin/env python3
"""Checks the statement of math_en/K.tex from the definition (part (2) first,
then part (1) on random families).

For every family F of at least two distinct subsets of {1..m} (all of them
for m <= 4, random ones for m = 5, 6) that satisfies the three hypotheses
  (i)   the incomparability graph of F is connected,
  (ii)  no element lies in all members or in none,
  (iii) no two elements lie in exactly the same members,
the minimal nonempty anchored subfamilies are computed from all m! orders
and compared with the claim: they are the nonempty layers if every layer
has 0 or C(m,k) members, and F is the only nonempty anchored subfamily
otherwise.

usage: python3 verify_math.py [number of random families for m = 5 and 6]
"""
import itertools
import random
import sys
from math import comb


def atoms(F, m, perms):
    n = len(F)
    orders = []
    for p in perms:
        key = lambda x: tuple((x >> b) & 1 for b in p)
        orders.append(sorted(range(n), key=lambda i: key(F[i])))
    # position of element i in order 0; anchored sets <-> sets of positions
    comp = list(range(n))            # union-find over elements

    def find(x):
        while comp[x] != x:
            comp[x] = comp[comp[x]]
            x = comp[x]
        return x
    # S is anchored iff for all p the elements on the positions of S (order 0)
    # are in S.  Minimal anchored set of x = closure; elements sharing a
    # position in two orders are in the same atom, and that is all.
    for o in orders[1:]:
        for a, b in zip(orders[0], o):
            ra, rb = find(a), find(b)
            if ra != rb:
                comp[ra] = rb
    groups = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(F[i])
    return sorted(sorted(g) for g in groups.values())


def hypotheses(F, m):
    n = len(F)
    if n < 2:
        return False
    for b in range(m):
        col = [(x >> b) & 1 for x in F]
        if min(col) == max(col):
            return False
    cols = [tuple((x >> b) & 1 for x in F) for b in range(m)]
    if len(set(cols)) != m:
        return False
    seen = {0}
    st = [0]
    while st:
        u = st.pop()
        for v in range(n):
            if v not in seen and (F[u] & F[v]) not in (F[u], F[v]):
                seen.add(v)
                st.append(v)
    return len(seen) == n


def check(F, m, perms):
    at = atoms(F, m, perms)
    cnt = [0] * (m + 1)
    for x in F:
        cnt[bin(x).count('1')] += 1
    if all(c in (0, comb(m, k)) for k, c in enumerate(cnt)):
        want = sorted(sorted(x for x in F if bin(x).count('1') == k) for k in range(m + 1) if cnt[k])
    else:
        want = [sorted(F)]
    return at == want


def main():
    nrand = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    total = 0
    for m in range(1, 5):
        perms = list(itertools.permutations(range(m)))
        cntm = 0
        for mask in range(1 << (1 << m)):
            F = [x for x in range(1 << m) if mask >> x & 1]
            if not hypotheses(F, m):
                continue
            cntm += 1
            assert check(F, m, perms), (m, F)
        print('m = %d: all %d families satisfying (i)-(iii) agree' % (m, cntm))
        total += cntm
    rnd = random.Random(2026)
    for m in (5, 6):
        perms = list(itertools.permutations(range(m)))
        done = 0
        full = 0
        while done < nrand:
            if rnd.random() < 0.5:
                # unions of layers, possibly with one element removed
                ls = [k for k in range(1, m) if rnd.random() < 0.5]
                F = [x for x in range(1 << m) if bin(x).count('1') in ls]
                if F and rnd.random() < 0.4:
                    F.remove(rnd.choice(F))
            else:
                F = rnd.sample(range(1 << m), rnd.randint(2, min(1 << m, 24)))
            if not hypotheses(F, m):
                continue
            done += 1
            assert check(F, m, perms), (m, F)
        print('m = %d: %d random families agree' % (m, done))
    # part (1): components occupy the same consecutive positions in every order
    for m in (3, 4, 5):
        perms = list(itertools.permutations(range(m)))
        for _ in range(2000):
            F = rnd.sample(range(1 << m), rnd.randint(2, min(1 << m, 12)))
            n = len(F)
            comp = [-1] * n
            c = 0
            for s in range(n):
                if comp[s] < 0:
                    comp[s] = c
                    st = [s]
                    while st:
                        u = st.pop()
                        for w in range(n):
                            if comp[w] < 0 and (F[u] & F[w]) not in (F[u], F[w]):
                                comp[w] = c
                                st.append(w)
                    c += 1
            seqs = set()
            for p in perms:
                o = sorted(range(n), key=lambda i: tuple((F[i] >> b) & 1 for b in p))
                seq = tuple(comp[i] for i in o)
                seqs.add(seq)
                # consecutive: each component is one run
                runs = [seq[0]] + [seq[i] for i in range(1, n) if seq[i] != seq[i - 1]]
                assert len(runs) == len(set(runs)), (m, F)
            assert len(seqs) == 1, (m, F)
        print('part (1), m = %d: 2000 random families agree' % m)
    print('OK')


if __name__ == '__main__':
    main()
