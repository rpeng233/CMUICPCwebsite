// Second reference, for any m <= 60 and small n*q: applies the structure
// theorem (math_en/K.tex) directly, with nothing shared with K.cpp.
// Per query, O(len^2 + len * m^2):
//   1. B = connected component of a_t in the incomparability graph (BFS);
//   2. drop the bits constant on B, keep one bit per class of equal columns;
//   3. if every popcount layer of B on those x bits has 0 or C(x,k) elements,
//      answer = size of the layer of a_t, else answer = |B|.
// It was itself checked against brute.cpp (all m! orders) for m <= 6.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int main() {
    int n, m, q;
    if (scanf("%d %d %d", &n, &m, &q) != 3) return 1;
    vector<u64> a(n + 1);
    for (int i = 1; i <= n; i++) if (scanf("%llu", &a[i]) != 1) return 1;
    while (q--) {
        int l, r, t;
        if (scanf("%d %d %d", &l, &r, &t) != 3) return 1;
        vector<u64> b(a.begin() + l, a.begin() + r + 1);
        int len = b.size();
        vector<char> in(len, 0);
        vector<int> st = {t - l};
        in[t - l] = 1;
        while (!st.empty()) {
            int u = st.back(); st.pop_back();
            for (int v = 0; v < len; v++) {
                if (in[v]) continue;
                u64 c = b[u] & b[v];
                if (c != b[u] && c != b[v]) { in[v] = 1; st.push_back(v); }
            }
        }
        vector<u64> B;
        for (int i = 0; i < len; i++) if (in[i]) B.push_back(b[i]);
        vector<int> keep;
        for (int j = 0; j < m; j++) {
            bool z = false, o = false;
            for (u64 v : B) { if (v >> j & 1) o = true; else z = true; }
            if (!(z && o)) continue;
            bool dup = false;
            for (int k : keep) {
                bool same = true;
                for (u64 v : B) if (((v >> j) ^ (v >> k)) & 1) { same = false; break; }
                if (same) { dup = true; break; }
            }
            if (!dup) keep.push_back(j);
        }
        int x = keep.size();
        vector<long long> cnt(x + 1, 0);
        auto pc = [&](u64 v) { int c = 0; for (int j : keep) c += v >> j & 1; return c; };
        for (u64 v : B) cnt[pc(v)]++;
        bool full = true;
        for (int k = 0; k <= x && full; k++) {
            if (!cnt[k]) continue;
            // C(x,k) capped
            long double c = 1;
            for (int i = 1; i <= k; i++) c = c * (x - k + i) / i;
            if (fabsl(c - (long double)cnt[k]) > 0.5) full = false;
        }
        printf("%lld\n", full ? cnt[pc(a[t])] : (long long)B.size());
    }
}
