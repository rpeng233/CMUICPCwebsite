// Second exact solution of Shenyang 2026 G, independent of G.cpp's sorted
// halfplane intersection: for each k of a binary search, a bounding square is
// clipped by every closed halfplane (through two input points) that contains
// at least n-k+1 input points, one halfplane at a time, in input order.
// Vertices are kept as exact rationals (X/D, Y/D) in 64-bit integers.
// Feasible iff the clipped polygon keeps a vertex strictly inside every later
// halfplane, i.e. has positive area.  O(n^2 * polygon size * log n): slow but
// fine for n = 2000 offline.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
struct Line { ll dx, dy, c; };            // {X : dx*Xy - dy*Xx >= c}
struct Vert { ll X, Y, D; int e; };       // point (X/D, Y/D), D > 0; e = line of the edge leaving it
vector<Line> ls;
vector<int> cntL;
static inline ll side(const Vert& v, const Line& h) { return h.dx * v.Y - h.dy * v.X - h.c * v.D; }
static Vert inter(int a, int b) {
    const Line &p = ls[a], &q = ls[b];
    ll D = p.dx * q.dy - p.dy * q.dx;
    ll X = p.c * q.dx - q.c * p.dx, Y = p.c * q.dy - q.c * p.dy;
    if (D < 0) D = -D, X = -X, Y = -Y;
    return {X, Y, D, -1};
}
int n;
bool feasible(int k) {
    const ll B = 10001;
    // square with edges on lines 0..3 (counterclockwise)
    vector<Vert> poly = {{-B, -B, 1, 0}, {B, -B, 1, 1}, {B, B, 1, 2}, {-B, B, 1, 3}}, nxt;
    vector<ll> f;
    for (int h = 4; h < (int)ls.size(); h++) {
        if (cntL[h] + 2 < n - k + 1) continue;
        int m = poly.size();
        f.resize(m);
        bool pos = false, neg = false;
        for (int i = 0; i < m; i++) { f[i] = side(poly[i], ls[h]); pos |= f[i] > 0; neg |= f[i] < 0; }
        if (!pos) return false;
        if (!neg) continue;
        nxt.clear();
        for (int i = 0; i < m; i++) {
            int j = (i + 1) % m;
            if (f[i] >= 0) {
                if (f[j] < 0) {
                    if (f[i] > 0) { nxt.push_back(poly[i]); Vert v = inter(poly[i].e, h); v.e = h; nxt.push_back(v); }
                    else { Vert v = poly[i]; v.e = h; nxt.push_back(v); }
                } else nxt.push_back(poly[i]);
            } else if (f[j] > 0) { Vert v = inter(poly[i].e, h); v.e = poly[i].e; nxt.push_back(v); }
        }
        poly.swap(nxt);
    }
    return true;
}
int main() {
    int T; scanf("%d", &T);
    while (T--) {
        scanf("%d", &n);
        vector<ll> x(n), y(n);
        for (int i = 0; i < n; i++) scanf("%lld %lld", &x[i], &y[i]);
        const ll B = 10001;
        ls = {{1, 0, -B}, {0, 1, -B}, {-1, 0, -B}, {0, -1, -B}};
        cntL.assign(4, n);
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (i != j) {
            ll dx = x[j] - x[i], dy = y[j] - y[i];
            int c = 0;
            for (int t = 0; t < n; t++) if (dx * (y[t] - y[i]) - dy * (x[t] - x[i]) > 0) c++;
            ls.push_back({dx, dy, dx * y[i] - dy * x[i]});
            cntL.push_back(c);
        }
        int lo = 0, hi = n;
        while (lo < hi) { int mid = (lo + hi + 1) / 2; if (feasible(mid)) lo = mid; else hi = mid - 1; }
        printf("%d\n", lo);
    }
}
