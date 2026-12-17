// Shenyang 2026 G "Winding Number".
// Answer = max over points Q of the halfplane (Tukey) depth of Q, i.e. the
// largest k such that the closed halfplanes bounded by lines through two
// input points and containing at least n-k+1 points have an intersection of
// positive area.  Binary search on k; halfplanes are sorted by angle once.
// O(n^2 log n) time, exact integer arithmetic.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

struct Line {
    int dx, dy;  // primitive direction; halfplane is {X : cross(d, X) >= c}
    int c;
    int cnt;     // number of input points strictly to the left
};

static inline int half(int dx, int dy) { return (dy > 0 || (dy == 0 && dx > 0)) ? 0 : 1; }
static inline ll cross(const Line& a, const Line& b) { return (ll)a.dx * b.dy - (ll)a.dy * b.dx; }

// is the intersection point of a and b (cross(a,b) > 0) strictly inside h?
static inline bool strictIn(const Line& h, const Line& a, const Line& b) {
    ll D = cross(a, b);
    ll num = (ll)a.c * cross(h, b) - (ll)b.c * cross(h, a);
    return num > (ll)h.c * D;
}

int n;
vector<Line> ls;
vector<int> dq;

bool feasible(int k) {
    int thr = n - 1 - k;
    int hd = 0, tl = 0;  // dq[hd..tl)
    for (int idx = 0; idx < (int)ls.size(); idx++) {
        const Line& h = ls[idx];
        if (h.cnt < thr) continue;
        if (tl > hd) {
            const Line& b = ls[dq[tl - 1]];
            if (b.dx == h.dx && b.dy == h.dy) continue;
        }
        while (tl - hd >= 2 && !strictIn(h, ls[dq[tl - 2]], ls[dq[tl - 1]])) tl--;
        while (tl - hd >= 2 && !strictIn(h, ls[dq[hd]], ls[dq[hd + 1]])) hd++;
        if (tl > hd && cross(ls[dq[tl - 1]], h) <= 0) return false;
        dq[tl++] = idx;
    }
    while (tl - hd > 2 && !strictIn(ls[dq[hd]], ls[dq[tl - 2]], ls[dq[tl - 1]])) tl--;
    while (tl - hd > 2 && !strictIn(ls[dq[tl - 1]], ls[dq[hd]], ls[dq[hd + 1]])) hd++;
    return tl - hd >= 3;
}

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    while (T--) {
        scanf("%d", &n);
        vector<int> x(n), y(n);
        for (int i = 0; i < n; i++) scanf("%d %d", &x[i], &y[i]);
        int kmax = (n - 1) / 2;
        int minCnt = n - 1 - kmax;
        ls.clear();
        vector<pair<int, int>> dir;
        vector<int> ord;
        for (int i = 0; i < n; i++) {
            dir.assign(n, {0, 0});
            ord.clear();
            for (int j = 0; j < n; j++)
                if (j != i) {
                    dir[j] = {x[j] - x[i], y[j] - y[i]};
                    ord.push_back(j);
                }
            sort(ord.begin(), ord.end(), [&](int a, int b) {
                int ha = half(dir[a].first, dir[a].second), hb = half(dir[b].first, dir[b].second);
                if (ha != hb) return ha < hb;
                return (ll)dir[a].first * dir[b].second - (ll)dir[a].second * dir[b].first > 0;
            });
            int m = n - 1, p = 0;
            for (int a = 0; a < m; a++) {
                if (p < a + 1) p = a + 1;
                int ja = ord[a];
                // advance p while ord[p mod m] is strictly to the left of i->ja
                while (p < a + m) {
                    int jb = ord[p % m];
                    ll cr = (ll)dir[ja].first * dir[jb].second - (ll)dir[ja].second * dir[jb].first;
                    if (cr > 0) p++; else break;
                }
                int cnt = p - a - 1;
                if (cnt >= minCnt) {
                    int dx = dir[ja].first, dy = dir[ja].second;
                    int g = __gcd(abs(dx), abs(dy));
                    dx /= g; dy /= g;
                    ls.push_back({dx, dy, dx * y[i] - dy * x[i], cnt});
                }
            }
        }
        const int B = 10001;
        ls.push_back({1, 0, -B, n});
        ls.push_back({0, 1, -B, n});
        ls.push_back({-1, 0, -B, n});
        ls.push_back({0, -1, -B, n});
        sort(ls.begin(), ls.end(), [](const Line& a, const Line& b) {
            int ha = half(a.dx, a.dy), hb = half(b.dx, b.dy);
            if (ha != hb) return ha < hb;
            ll cr = cross(a, b);
            if (cr != 0) return cr > 0;
            return a.c > b.c;
        });
        dq.assign(ls.size() + 1, 0);
        int lo = 1, hi = kmax;  // k = 1 is always feasible (interior of the hull)
        while (lo < hi) {
            int mid = (lo + hi + 1) / 2;
            if (feasible(mid)) lo = mid; else hi = mid - 1;
        }
        printf("%d\n", lo);
    }
    return 0;
}
