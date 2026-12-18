// 2026 ICPC Asia Shenyang Regional, Problem F "MEX Removal".
// Every operation costs at least 1 and the classes of floor(a_i/d) mod 3 cost 1 each, so the answer is 1, 2 or 3.
// Conflict graph: i ~ j iff d <= |a_i - a_j| < 2d.  Answer 1 iff it has no edge; answer 2 iff it is bipartite
// (if no difference lies in [2d,3d) the graph is bipartite anyway, so the "one operation of cost 2" case is covered).
// The right neighbours of i are a contiguous block [lo,hi) of the sorted array: they must all get the same colour,
// opposite to the colour of i.  These O(n) constraints go into a parity DSU.  O(n alpha(n)) per test.
#include <bits/stdc++.h>
using namespace std;

static int par[200005];
static unsigned char rel[200005];

static int find(int x) {
    int root = x, parity = 0;
    while (par[root] != root) { parity ^= rel[root]; root = par[root]; }
    while (par[x] != root) {
        int next = par[x], nextParity = parity ^ rel[x];
        par[x] = root; rel[x] = (unsigned char)parity;
        parity = nextParity; x = next;
    }
    return root;
}

// colour(x) xor colour(y) must equal diff; false on contradiction
static bool unite(int x, int y, int diff) {
    int rx = find(x), ry = find(y);
    int px = rel[x], py = rel[y];
    if (rx == ry) return (px ^ py) == diff;
    par[rx] = ry; rel[rx] = (unsigned char)(px ^ py ^ diff);
    return true;
}

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    vector<long long> a;
    while (T--) {
        int n; long long d;
        scanf("%d %lld", &n, &d);
        a.resize(n);
        for (auto &x : a) scanf("%lld", &x);
        for (int i = 0; i < n; i++) { par[i] = i; rel[i] = 0; }
        bool anyEdge = false, bipartite = true;
        int lo = 0, hi = 0, linked = 0; // pairs (k,k+1) with k < linked are already tied together
        for (int i = 0; i < n && bipartite; i++) {
            while (lo < n && a[lo] - a[i] < d) lo++;
            while (hi < n && a[hi] - a[i] < 2 * d) hi++;
            if (lo >= hi) continue;
            anyEdge = true;
            if (!unite(i, lo, 1)) bipartite = false;
            for (int k = max(lo, linked); k + 1 < hi && bipartite; k++)
                if (!unite(k, k + 1, 0)) bipartite = false;
            linked = max(linked, hi - 1);
        }
        puts(!anyEdge ? "1" : bipartite ? "2" : "3");
    }
    return 0;
}
