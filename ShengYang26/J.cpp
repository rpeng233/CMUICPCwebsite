// Shenyang 2026 J "Lupus I".
// x is anchored in b iff every other element of b is a submask or a supermask of x.
// For every i find the nearest incomparable element on each side by a plain scan
// (total work <= 2*n*m, since the indices whose scan passes a fixed position form a chain),
// then count, offline with a Fenwick tree, the i in [l,r] with Lf[i] < l and Rg[i] > r.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;

static inline bool comparable(ull x, ull y) {
    ull c = x & y;
    return c == x || c == y;
}

int main() {
    int n, m, q;
    if (scanf("%d %d %d", &n, &m, &q) != 3) return 0;
    vector<ull> a(n + 2);
    for (int i = 1; i <= n; i++) scanf("%llu", &a[i]);
    vector<int> Lf(n + 2), Rg(n + 2);
    for (int i = 1; i <= n; i++) {
        int j = i - 1;
        while (j >= 1 && comparable(a[i], a[j])) j--;
        Lf[i] = j;
        j = i + 1;
        while (j <= n && comparable(a[i], a[j])) j++;
        Rg[i] = j;
    }
    // i counts for (l,r) iff Lf[i] < l <= i and i <= r < Rg[i].
    vector<vector<int>> addAt(n + 2), delAt(n + 2), qs(n + 2);
    for (int i = 1; i <= n; i++) {
        addAt[Lf[i] + 1].push_back(i);
        delAt[i + 1].push_back(i);
    }
    vector<int> ql(q), qr(q), ans(q);
    for (int k = 0; k < q; k++) {
        scanf("%d %d", &ql[k], &qr[k]);
        qs[ql[k]].push_back(k);
    }
    vector<int> bit(n + 2, 0);
    auto upd = [&](int p, int v) { for (; p <= n + 1; p += p & -p) bit[p] += v; };
    auto get = [&](int p) { int s = 0; for (; p > 0; p -= p & -p) s += bit[p]; return s; };
    for (int l = 1; l <= n; l++) {
        for (int i : addAt[l]) { upd(i, 1); upd(Rg[i], -1); }
        for (int i : delAt[l]) { upd(i, -1); upd(Rg[i], 1); }
        for (int k : qs[l]) ans[k] = get(qr[k]);
    }
    string out;
    for (int k = 0; k < q; k++) { out += to_string(ans[k]); out += '\n'; }
    fputs(out.c_str(), stdout);
    return 0;
}
