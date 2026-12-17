// Second reference for Problem C: the full dynamic programme over all (m+1)^2 cache
// states, every transition written out, O(n m^2).  Independent of the row trick of
// C.cpp; use for medium sizes (n * m^2 up to about 1e9).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int main() {
    int T;
    scanf("%d", &T);
    while (T--) {
        int n, m;
        ll A, B, C;
        scanf("%d %d %lld %lld %lld", &n, &m, &A, &B, &C);
        const ll INF = LLONG_MAX / 4;
        vector<vector<ll>> f(m + 1, vector<ll>(m + 1, INF)), g;
        f[0][0] = 0;
        for (int i = 0; i < n; i++) {
            int a;
            scanf("%d", &a);
            g.assign(m + 1, vector<ll>(m + 1, INF));
            for (int u = 0; u <= m; u++)
                for (int v = 0; v <= m; v++) {
                    if (f[u][v] >= INF) continue;
                    g[u][v] = min(g[u][v], f[u][v] + A);                 // direct
                    if (u == a) g[u][v] = min(g[u][v], f[u][v] + B);      // hit, already MRU
                    else if (v == a) g[a][u] = min(g[a][u], f[u][v] + B); // hit, swap
                    else g[a][u] = min(g[a][u], f[u][v] + C);             // miss, evict v
                }
            f.swap(g);
        }
        ll best = INF;
        for (auto &r : f) for (ll x : r) best = min(best, x);
        printf("%lld\n", best);
    }
}
