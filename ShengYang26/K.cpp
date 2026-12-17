// Shenyang 2026 K "Lupus II".  O((n+q) m^2) worst case.
// Component B of a_t under incomparability (x&y != x and x&y != y); keep one
// representative per class of bits that agree on the whole range.  If, on the
// bits that vary in B, every popcount layer of B is empty or complete, the
// answer is the size of the layer of a_t, otherwise it is |B|.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
typedef long long ll;

static int n, m, q;
static vector<u64> a;
static vector<int> ql, qr, qt, ans;
static vector<int> pre;            // pre[i*m+j] = ones at bit j among a_1..a_i
static ll binom[61][61];

struct Group {
    int L;
    int k;
    u64 cls[60];
    vector<int> qs;
};

static int solveQuery(int id, const int *h, u64 mask) {
    int l = ql[id], r = qr[id], t = qt[id];
    int len = r - l + 1;
    int C[60], nc = 0;
    const int *pr = &pre[(size_t)r * m], *pl = &pre[(size_t)(l - 1) * m];
    for (u64 w = mask; w; w &= w - 1) {
        int j = __builtin_ctzll(w);
        C[nc++] = pr[j] - pl[j];
    }
    sort(C, C + nc, greater<int>());
    int pt = __builtin_popcountll(a[t] & mask);
    // cut after popcount k is a component boundary iff
    //   sum_{j<=k} j*h_j == sum_j max(0, C_j - H),  H = #elements of popcount > k
    int lowCut = -1, highCut = nc;
    {
        ll s = 0, sumC = 0;
        int H = len, p = 0;       // p = number of C_j > H
        for (int k = 0; k < nc; k++) {
            s += (ll)k * h[k];
            H -= h[k];
            while (p < nc && C[p] > H) sumC += C[p++];
            if (s == sumC - (ll)p * H) {
                if (k < pt) lowCut = k;
                else { highCut = k; break; }
            }
        }
    }
    int U = 0, B = 0;
    for (int j = highCut + 1; j <= nc; j++) U += h[j];
    for (int j = lowCut + 1; j <= highCut; j++) B += h[j];
    if (B == 1) return 1;
    int x = 0, y = 0;
    for (int j = 0; j < nc; j++) {
        if (C[j] >= U + B) y++;
        else if (C[j] > U) x++;
    }
    for (int i = 1; i < x; i++) {
        int c = h[i + y];
        if (c != 0 && (ll)c != binom[x][i]) return B;
    }
    return h[pt];
}

static vector<pair<int, int>> ev;
static vector<int> hbuf;

static void finalise(Group &g, int R) {
    if (g.qs.empty()) return;
    u64 mask = 0;
    for (int i = 0; i < g.k; i++) mask |= g.cls[i] & (~g.cls[i] + 1);
    int W = g.k + 1;
    int cnt = g.qs.size();
    ev.clear();
    hbuf.assign((size_t)cnt * W, 0);
    int lo = INT_MAX, hi = 0;
    for (int i = 0; i < cnt; i++) {
        int id = g.qs[i];
        lo = min(lo, ql[id]);
        hi = max(hi, qr[id]);
        ev.push_back({ql[id] - 1, 2 * i + 1});
        ev.push_back({qr[id], 2 * i});
    }
    (void)R;
    sort(ev.begin(), ev.end());
    int hist[61];
    memset(hist, 0, sizeof(int) * W);
    size_t e = 0;
    while (e < ev.size() && ev[e].first < lo) e++;   // prefix before lo is zero
    for (int i = lo; i <= hi; i++) {
        hist[__builtin_popcountll(a[i] & mask)]++;
        while (e < ev.size() && ev[e].first == i) {
            int *h = &hbuf[(size_t)(ev[e].second >> 1) * W];
            if (ev[e].second & 1) for (int j = 0; j < W; j++) h[j] -= hist[j];
            else for (int j = 0; j < W; j++) h[j] += hist[j];
            e++;
        }
    }
    for (int i = 0; i < cnt; i++) ans[g.qs[i]] = solveQuery(g.qs[i], &hbuf[(size_t)i * W], mask);
    g.qs.clear();
}

int main() {
    if (scanf("%d %d %d", &n, &m, &q) != 3) return 1;
    a.resize(n + 1);
    for (int i = 1; i <= n; i++) scanf("%llu", &a[i]);
    ql.resize(q); qr.resize(q); qt.resize(q); ans.assign(q, 0);
    vector<int> head(n + 2, -1), nxt(q, -1);
    for (int i = 0; i < q; i++) {
        scanf("%d %d %d", &ql[i], &qr[i], &qt[i]);
        nxt[i] = head[qr[i]];
        head[qr[i]] = i;
    }
    for (int i = 0; i <= 60; i++) {
        binom[i][0] = 1;
        for (int j = 1; j <= i; j++) binom[i][j] = binom[i - 1][j - 1] + (j <= i - 1 ? binom[i - 1][j] : 0);
    }
    pre.assign((size_t)(n + 1) * m, 0);
    for (int i = 1; i <= n; i++) {
        int *p = &pre[(size_t)i * m], *o = &pre[(size_t)(i - 1) * m];
        for (int j = 0; j < m; j++) p[j] = o[j] + (int)((a[i] >> j) & 1);
    }
    u64 full = (m == 64) ? ~0ULL : ((1ULL << m) - 1);
    // groups[0] is the oldest: left endpoints in [L_g, L_{g+1}) give the same
    // partition of the bits on [left, r]; partitions get coarser with g.
    vector<Group> groups;
    groups.reserve(64);
    for (int r = 1; r <= n; r++) {
        u64 v = a[r];
        int g = (int)groups.size() - 1;
        for (; g >= 0; g--) {
            Group &G = groups[g];
            bool ok = true;
            for (int i = 0; i < G.k; i++) {
                u64 c = G.cls[i] & v;
                if (c != 0 && c != G.cls[i]) { ok = false; break; }
            }
            if (ok) break;
            finalise(G, r - 1);
            int k = G.k;
            for (int i = 0; i < k; i++) {
                u64 c = G.cls[i] & v;
                if (c != 0 && c != G.cls[i]) {
                    G.cls[G.k++] = c;
                    G.cls[i] &= ~v;
                }
            }
        }
        // groups g+1.. were refined; merge equal neighbours (nested, so equal
        // iff same number of classes)
        {
            Group ng;
            ng.L = r; ng.k = 0;
            if (v) ng.cls[ng.k++] = v;
            if (full & ~v) ng.cls[ng.k++] = full & ~v;
            groups.push_back(std::move(ng));
        }
        int w = max(g, 0);
        for (int i = max(g, 0) + 1; i < (int)groups.size(); i++) {
            if (groups[i].k == groups[w].k) continue;   // absorbed (its queries are already done)
            ++w;
            if (w != i) groups[w] = std::move(groups[i]);
        }
        groups.resize(w + 1);
        for (int id = head[r]; id >= 0; id = nxt[id]) {
            int lo = 0, hi = (int)groups.size() - 1;
            while (lo < hi) {
                int mid = (lo + hi + 1) / 2;
                if (groups[mid].L <= ql[id]) lo = mid; else hi = mid - 1;
            }
            groups[lo].qs.push_back(id);
        }
    }
    for (auto &G : groups) finalise(G, n);
    string out;
    for (int i = 0; i < q; i++) { out += to_string(ans[i]); out += '\n'; }
    fputs(out.c_str(), stdout);
    return 0;
}
