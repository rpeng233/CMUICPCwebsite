// Brute force for Problem F: straight from the definition.
// cost(S) = mex of floor((a_x - a_y)/d) over pairs of S; best[mask] = min over the group containing the lowest
// element of mask.  O(3^n) per test, intended for n <= 13.
#include <bits/stdc++.h>
using namespace std;
int main() {
    int T; scanf("%d", &T);
    while (T--) {
        int n; long long d; scanf("%d %lld", &n, &d);
        vector<long long> a(n);
        for (auto &x : a) scanf("%lld", &x);
        if (n > 16) { puts("-1"); continue; }
        int full = 1 << n;
        vector<int> cost(full, 0), best(full, INT_MAX);
        for (int m = 1; m < full; m++) {
            set<long long> s;
            for (int i = 0; i < n; i++) if (m >> i & 1)
                for (int j = i; j < n; j++) if (m >> j & 1) s.insert((a[j] - a[i]) / d);
            int c = 0; while (s.count(c)) c++;
            cost[m] = c;
        }
        best[0] = 0;
        for (int m = 1; m < full; m++) {
            int low = m & -m, rest = m ^ low;
            for (int sub = rest;; sub = (sub - 1) & rest) {
                best[m] = min(best[m], cost[sub | low] + best[rest ^ sub]);
                if (!sub) break;
            }
        }
        printf("%d\n", best[full - 1]);
    }
}
