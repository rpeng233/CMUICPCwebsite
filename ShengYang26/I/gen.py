#!/usr/bin/env python3
"""Generator of the test data of Problem I "Average Game".

  python3 gen.py            writes 01.in/01.ans ... into this folder

Deterministic (fixed seeds). XX.ans holds, per test case, the player who can
force a win ("Alice" or "Bob"), computed from the criterion
"Bob wins iff all a_i are congruent modulo k^(r+1), r = (n-1)/(2(k-1))";
brute.cpp confirms it on the small tests (see README.md).
"""
import itertools, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
MAXA = 10**9
tests = []  # (description, list of (n, k, a))


def winner(n, k, a):
    r = (n - 1) // (2 * (k - 1))
    diffs = [x - a[0] for x in a if x != a[0]]
    if not diffs:
        return "Bob"
    if (r + 1) > 32:  # k^(r+1) > 10^9 >= |difference|
        return "Alice"
    mod = k ** (r + 1)
    return "Bob" if all(d % mod == 0 for d in diffs) else "Alice"


def add(desc, cases):
    for n, k, a in cases:
        assert len(a) == n and (n - 1) % (2 * (k - 1)) == 0 and all(1 <= x <= MAXA for x in a)
    assert len(cases) <= 10**4 and sum(c[0] for c in cases) <= 2 * 10**5, desc
    tests.append((desc, cases))


def stepped(rng, n, step, base=None, top=MAXA):
    """n values base + step*t within [1, top]"""
    cnt = (top - 1) // step + 1
    if base is None:
        base = rng.randint(1, min(step, top))
    cnt = (top - base) // step + 1
    return [base + step * rng.randrange(cnt) for _ in range(n)]


def shapes(k, limit):
    """all (n, r) with n = 1 + 2r(k-1) <= limit"""
    r = 1
    while 1 + 2 * r * (k - 1) <= limit:
        yield 1 + 2 * r * (k - 1), r
        r += 1


# 01: the samples
add("the two samples of the statement", [(7, 2, [1, 1, 4, 5, 1, 4, 1]), (5, 3, [19, 19, 1, 1, 1])])

# 02-06: exhaustive small cases
add("exhaustive: n=3, k=2, all arrays over 1..9 (729 cases)",
    [(3, 2, list(t)) for t in itertools.product(range(1, 10), repeat=3)])
add("exhaustive: n=5, k=2, all arrays over {1,2,5,9} (1024 cases; mod 8 decides)",
    [(5, 2, list(t)) for t in itertools.product([1, 2, 5, 9], repeat=5)])
add("exhaustive: n=5, k=3, all arrays over {1,4,10,19} (1024 cases; mod 9 decides)",
    [(5, 3, list(t)) for t in itertools.product([1, 4, 10, 19], repeat=5)])
add("exhaustive: n=7, k=2, all arrays over {1,9,17} (2187 cases; mod 16 decides)",
    [(7, 2, list(t)) for t in itertools.product([1, 9, 17], repeat=7)])
add("exhaustive: n=7, k=4, all arrays over {1,9,17} (2187 cases; composite k, mod 16 decides)",
    [(7, 4, list(t)) for t in itertools.product([1, 9, 17], repeat=7)])


def structured(rng, n, k, r, kind):
    """arrays around the boundary of the criterion"""
    full = k ** (r + 1)
    if kind == 0:   # all congruent mod k^(r+1): Bob
        if full >= MAXA:
            return [rng.randint(1, MAXA)] * n
        return stepped(rng, n, full)
    if kind == 1:   # congruent mod k^r only
        step = k ** r
        if step >= MAXA:
            step = k ** rng.randint(0, 3)
        return stepped(rng, n, step)
    if kind == 2:   # one element off, at a random / first / last position
        a = structured(rng, n, k, r, 0)
        pos = rng.choice([0, n - 1, rng.randrange(n)])
        e = rng.randint(0, r)
        while k ** e >= MAXA:
            e -= 1
        d = k ** e * rng.choice([1, 1, k - 1, rng.randint(1, k)])
        a[pos] = a[pos] + d if a[pos] + d <= MAXA else a[pos] - d
        if a[pos] < 1:
            a[pos] = 1
        return a
    if kind == 3:   # step a proper divisor multiple of k^r (composite k matters)
        step = k ** r
        ds = [d for d in range(2, k) if k % d == 0] or [1]
        step *= rng.choice(ds)
        if step >= MAXA:
            step = rng.choice(ds)
        return stepped(rng, n, step)
    if kind == 4:   # small values
        top = rng.choice([2, 3, k, k * k, 30])
        return [rng.randint(1, top) for _ in range(n)]
    return [rng.randint(1, MAXA) for _ in range(n)]


def many(seed, ks, limit_n, total, maxcases=10**4):
    rng = random.Random(seed)
    cases, used = [], 0
    while len(cases) < maxcases:
        k = rng.choice(ks)
        sh = list(shapes(k, limit_n))
        if not sh:
            continue
        n, r = rng.choice(sh)
        if used + n > total:
            break
        used += n
        cases.append((n, k, structured(rng, n, k, r, rng.randrange(6))))
    return cases


# 07-08: small cases the interactor can search exhaustively
add("3000 random small cases searchable by the minimax interactor (n=7,k=2; n=9,k=3; n=2k-1, k<=10), structured around k^r / k^(r+1)",
    [c for c in many(7, [2, 2, 2, 3, 3, 3, 4, 5, 6, 7, 8, 9, 10], 19, 10**5)
     if (c[1] == 2 and c[0] <= 7) or (c[1] == 3 and c[0] <= 9) or c[0] == 2 * c[1] - 1][:3000])
add("3000 random small cases, n <= 13, k in 2..7, structured around k^r / k^(r+1)",
    many(8, [2, 3, 4, 5, 6, 7], 13, 10**5, 3000))
# 09: composite k
add("composite k (4,6,8,9,10,12,16,18,30,36,100), n <= 400: steps k^r times a proper divisor of k",
    many(9, [4, 6, 8, 9, 10, 12, 16, 18, 30, 36, 100], 400, 4 * 10**4, 1500))
# 10: T = 10^4
rng = random.Random(10)
add("T = 10^4 cases with n=3, k=2: values near 10^9, differences multiples of 2 or 4",
    [(3, 2, [MAXA - rng.choice([2, 4, 4, 8]) * rng.randrange(50) for _ in range(3)]) for _ in range(10**4)])

# 11: the boundary for every (k, r) with k^(r+1) <= 10^9
rng = random.Random(11)
cases = []
for k in list(range(2, 41)) + [100, 1000]:
    for n, r in shapes(k, 2500):
        if k ** (r + 1) > MAXA:
            break
        for kind in (0, 1, 2, 2, 2):
            cases.append((n, k, structured(rng, n, k, r, kind)))
rng.shuffle(cases)
cut, used = [], 0
for c in cases:
    if used + c[0] <= 4 * 10**4:
        cut.append(c); used += c[0]
add("boundary: k in 2..40, 100, 1000 and every r with k^(r+1) <= 10^9: all congruent mod k^(r+1) (Bob), mod k^r only (Alice), one element off", cut)

# 12-18: maximum size
N = 199999
rng = random.Random(12)
add("max: n=199999, k=2 (99999 rounds), random values up to 10^9", [(N, 2, [rng.randint(1, MAXA) for _ in range(N)])])
add("max: n=199999, k=2, all equal (Bob plays 99999 moves)", [(N, 2, [7] * N)])
add("max: n=199999, k=2, all equal except the last element (first k numbers have equal values)", [(N, 2, [5] * (N - 1) + [6])])
add("max: n=199999, k=2, a_1 differs from all the others, which are equal", [(N, 2, [MAXA] + [1] * (N - 1))])
rng = random.Random(16)
add("max: n=199999, k=100000 (one round), random values 1..9", [(N, 10**5, [rng.randint(1, 9) for _ in range(N)])])
add("max: n=199999, k=100000, a_1 = 10^9 and the others 1 or 100001 (differences about -10^9, the sum of k of them about -10^14 needs 64 bits)",
    [(N, 10**5, [MAXA] + [1 + 10**5 * rng.randrange(2) for _ in range(N - 1)])])
rng = random.Random(18)
add("max: n=199997, k=3 (49999 rounds), values 1..3", [(199997, 3, [rng.randint(1, 3) for _ in range(199997)])])

# 19: largest k with k^2 <= 10^9
k = 31622
rng = random.Random(19)
add("k=31622, n=63243 (r=1, k^2 = 999950884 <= 10^9): values in {x, x+k^2} (Bob), then the same with one element moved by k (Alice)",
    [(2 * k - 1, k, [5 + k * k * rng.randrange(2) for _ in range(2 * k - 1)]),
     (2 * k - 1, k, [5 + k * k * rng.randrange(2) for _ in range(2 * k - 2)] + [5 + k])])

# 20: k = 2 with r = 28, 29 and around
rng = random.Random(20)
cases = []
for r in (26, 27, 28, 29, 30, 31, 40, 100, 1000):
    n = 1 + 2 * r
    for e in (r - 1, r, r + 1, 28, 29):
        if 2 ** e < MAXA:
            cases.append((n, 2, stepped(rng, n, 2 ** e)))
            a = [3] * n
            a[rng.randrange(n)] += 2 ** e
            cases.append((n, 2, a))
add("k=2, r in {26..31, 40, 100, 1000}: differences multiples of 2^(r-1), 2^r, 2^(r+1), 2^28, 2^29 (Bob only up to r=28)", cases)

# 21: overflow of k^(r+1)
rng = random.Random(21)
add("n=60001, k=2: two values differing by 2^29 (Alice; k^(r+1) = 2^30001 overflows any fixed width)",
    [(60001, 2, [1 + 2 ** 29 * rng.randrange(2) for _ in range(60001)])])

# 22: cancelling sums among the first numbers
rng = random.Random(22)
cases = []
for k in (2, 3, 4, 5, 6, 7, 10, 50):
    for n, r in list(shapes(k, 3000))[::max(1, len(list(shapes(k, 3000))) // 12)]:
        mid = 10**6
        x = k ** rng.randint(0, 3) * rng.randint(1, 5)
        pat = [mid, mid + x, mid - x]
        a = [pat[i % 3] for i in range(n)]
        cases.append((n, k, a))
        a = [mid] * n
        for i in range(k - 1):       # a_2..a_k sum to zero relative to a_1 when k is odd
            a[1 + i] = mid + (x if i % 2 == 0 else -x)
        a[n - 1] = mid + k * x
        cases.append((n, k, a))
        a = [MAXA] + [MAXA - k ** rng.randint(0, 2) * rng.randint(1, 9) for _ in range(n - 1)]  # a_1 is the maximum
        cases.append((n, k, a))
cut, used = [], 0
for c in cases:
    if used + c[0] <= 6 * 10**4:
        cut.append(c); used += c[0]
add("sums of the first numbers cancel relative to a_1 (patterns m, m+x, m-x); a_1 the maximum (negative differences)", cut)

# 23: medium k, long game
rng = random.Random(23)
add("n=199981, k=11 (9999 rounds): all values congruent mod 11^3 (Alice)", [(199981, 11, stepped(rng, 199981, 11 ** 3, top=4000))])

# 24: T = 10^4 with the sum of n at the limit
add("many cases (sum of n = 7*10^4): random shapes, k in 2..12, n <= 61", many(24, list(range(2, 13)), 61, 7 * 10**4))


def main():
    for i, (desc, cases) in enumerate(tests, 1):
        name = os.path.join(HERE, "%02d" % i)
        with open(name + ".in", "w") as f:
            f.write("%d\n" % len(cases))
            for n, k, a in cases:
                f.write("%d %d\n%s\n" % (n, k, " ".join(map(str, a))))
        with open(name + ".ans", "w") as f:
            for n, k, a in cases:
                f.write(winner(n, k, a) + "\n")
        print("%02d  T=%d  sum n=%d  Bob=%d  %s" % (i, len(cases), sum(c[0] for c in cases),
              sum(winner(*c) == "Bob" for c in cases), desc))


if __name__ == "__main__":
    main()
