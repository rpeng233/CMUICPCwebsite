#!/usr/bin/env python3
# Brute force for Shenyang 2026 G: the answer is the largest k such that the
# closed halfplanes through two input points containing >= n-k+1 points have
# an intersection of positive area.  Exact (Fractions), by clipping a big
# square with every such halfplane, one at a time.  O(n^3)-ish, small n only.
import sys
from fractions import Fraction as F

def clip(poly, a, b, c):
    # keep a*x + b*y >= c
    out = []
    m = len(poly)
    for i in range(m):
        p, q = poly[i], poly[(i + 1) % m]
        fp = a * p[0] + b * p[1] - c
        fq = a * q[0] + b * q[1] - c
        if fp >= 0:
            out.append(p)
        if (fp > 0 and fq < 0) or (fp < 0 and fq > 0):
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out

def area2(poly):
    s = 0
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        s += p[0] * q[1] - p[1] * q[0]
    return s

def solve(pts):
    n = len(pts)
    hp = []
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            dx, dy = pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]
            # left side: dx*(Y-yi) - dy*(X-xi) >= 0
            cnt = sum(1 for (X, Y) in pts if dx * (Y - pts[i][1]) - dy * (X - pts[i][0]) >= 0)
            hp.append((cnt, -dy, dx, dx * pts[i][1] - dy * pts[i][0]))
    best = 0
    for k in range(1, n + 1):
        B = F(20000)
        poly = [(-B, -B), (B, -B), (B, B), (-B, B)]
        for cnt, a, b, c in hp:
            if cnt >= n - k + 1:
                poly = clip(poly, a, b, c)
                if len(poly) < 3:
                    break
        if len(poly) >= 3 and area2(poly) > 0:
            best = k
        else:
            break
    return best

def main():
    data = sys.stdin.read().split()
    T = int(data[0]); pos = 1
    for _ in range(T):
        n = int(data[pos]); pos += 1
        pts = [(int(data[pos + 2 * i]), int(data[pos + 2 * i + 1])) for i in range(n)]
        pos += 2 * n
        print(solve(pts))

main()
