#!/usr/bin/env python3
"""Second, independent reference for mid-size inputs: builds the conflict graph explicitly
(i ~ j iff d <= |a_i - a_j| < 2d) and 2-colours it by BFS.  O(n + edges) per test, so only
for inputs with few edges or n up to a few thousand.  Uses the characterisation
(answer 1: no edge; 2: bipartite; 3: otherwise), which brute.cpp checks from the definition.
Usage: python3 brute_graph.py < XX.in | cmp - XX.ans"""
import sys
from bisect import bisect_left
from collections import deque


def solve(d, a):
    n = len(a)
    adj = [range(bisect_left(a, a[i] + d), bisect_left(a, a[i] + 2 * d)) for i in range(n)]
    back = [[] for _ in range(n)]
    edges = 0
    for i in range(n):
        edges += len(adj[i])
        for j in adj[i]:
            back[j].append(i)
    if edges == 0:
        return 1
    colour = [-1] * n
    for s in range(n):
        if colour[s] >= 0:
            continue
        colour[s] = 0
        queue = deque([s])
        while queue:
            u = queue.popleft()
            for v in list(adj[u]) + back[u]:
                if colour[v] < 0:
                    colour[v] = colour[u] ^ 1
                    queue.append(v)
                elif colour[v] == colour[u]:
                    return 3
    return 2


def main():
    data = sys.stdin.buffer.read().split()
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        n, d = int(data[pos]), int(data[pos + 1])
        a = [int(x) for x in data[pos + 2:pos + 2 + n]]
        pos += 2 + n
        out.append(solve(d, a))
    print("\n".join(map(str, out)))


main()
