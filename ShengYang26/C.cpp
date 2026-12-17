// 2026 ICPC Asia Shenyang Regional, Problem C "To Cache, or Not to Cache".
// State after each request: (u, v) = (most recently used, least recently used) cached
// address, 0 for an empty cell.  A request a rewrites only the row (a, *):
//   (a,x) <- min( (a,x) + min(A,B),  (x,a) + B,  min_y (x,y) + C ),
// and every other state gains A (kept as a global offset).  O(n m) time, O(m^2) memory.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll INF = LLONG_MAX / 4;
static ll d[501][501], rowMin[501], fresh[501];

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    while (T--) {
        int n, m;
        ll A, B, C;
        scanf("%d %d %lld %lld %lld", &n, &m, &A, &B, &C);
        for (int u = 0; u <= m; u++) {
            fill(d[u], d[u] + m + 1, INF);
            rowMin[u] = INF;
        }
        d[0][0] = 0;
        rowMin[0] = 0;
        ll offset = 0;  // true value = stored value + offset
        ll stay = min(A, B) - A, hit = B - A, miss = C - A;
        for (int i = 0; i < n; i++) {
            int a;
            scanf("%d", &a);
            ll best = INF;
            const ll *row = d[a];
            for (int x = 0; x <= m; x++) {
                ll v = INF;
                if (x != a) {
                    if (row[x] < INF) v = row[x] + stay;
                    if (d[x][a] < INF) v = min(v, d[x][a] + hit);
                    if (rowMin[x] < INF) v = min(v, rowMin[x] + miss);
                }
                fresh[x] = v;
                best = min(best, v);
            }
            memcpy(d[a], fresh, sizeof(ll) * (m + 1));
            rowMin[a] = best;
            offset += A;
        }
        ll answer = INF;
        for (int u = 0; u <= m; u++) answer = min(answer, rowMin[u]);
        printf("%lld\n", answer + offset);
    }
    return 0;
}
