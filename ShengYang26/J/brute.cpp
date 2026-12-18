// Brute force for Shenyang 2026 J "Lupus I", straight from the definition:
// for every query, sort the subarray under each of the m! permutations and
// count the values whose rank never changes. Intended for m <= 7, n <= ~12.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
int main() {
    int n, m, q;
    scanf("%d %d %d", &n, &m, &q);
    vector<ull> a(n + 1);
    for (int i = 1; i <= n; i++) scanf("%llu", &a[i]);
    while (q--) {
        int l, r;
        scanf("%d %d", &l, &r);
        vector<ull> b(a.begin() + l, a.begin() + r + 1);
        int k = b.size();
        vector<int> p(m), rk(k, -1);
        vector<bool> ok(k, true);
        iota(p.begin(), p.end(), 0);
        do {
            vector<int> idx(k);
            iota(idx.begin(), idx.end(), 0);
            sort(idx.begin(), idx.end(), [&](int x, int y) {
                for (int i = 0; i < m; i++) {
                    int bx = b[x] >> p[i] & 1, by = b[y] >> p[i] & 1;
                    if (bx != by) return bx < by;
                }
                return false;
            });
            for (int t = 0; t < k; t++) {
                if (rk[idx[t]] == -1) rk[idx[t]] = t;
                else if (rk[idx[t]] != t) ok[idx[t]] = false;
            }
        } while (next_permutation(p.begin(), p.end()));
        printf("%d\n", (int)count(ok.begin(), ok.end(), true));
    }
}
