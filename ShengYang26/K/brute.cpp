// Brute force straight from the definition: tries all m! bit orders.
// Only for m <= 7 or so and small n.  For every query, the minimum anchored
// set containing a_t is the closure of {a_t} under "every element that some
// order puts on a position of I_{p0}(S) belongs to S".
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
int main() {
    int n, m, q;
    scanf("%d %d %d", &n, &m, &q);
    vector<u64> a(n + 1);
    for (int i = 1; i <= n; i++) scanf("%llu", &a[i]);
    vector<int> p(m);
    iota(p.begin(), p.end(), 0);
    vector<vector<int>> perms;
    do perms.push_back(p); while (next_permutation(p.begin(), p.end()));
    while (q--) {
        int l, r, t;
        scanf("%d %d %d", &l, &r, &t);
        int len = r - l + 1;
        // ord[pi][pos] = index (0..len-1) of the element at that position
        vector<vector<int>> ord;
        for (auto &pp : perms) {
            vector<pair<u64, int>> ks(len);
            for (int i = 0; i < len; i++) {
                u64 key = 0;
                for (int j = 0; j < m; j++) key = key << 1 | ((a[l + i] >> pp[j]) & 1);
                ks[i] = {key, i};
            }
            sort(ks.begin(), ks.end());
            vector<int> o(len);
            for (int i = 0; i < len; i++) o[i] = ks[i].second;
            ord.push_back(o);
        }
        vector<char> inS(len, 0);
        inS[t - l] = 1;
        bool ch = true;
        while (ch) {
            ch = false;
            vector<char> pos(len, 0);
            for (int i = 0; i < len; i++) if (inS[ord[0][i]]) pos[i] = 1;
            for (auto &o : ord)
                for (int i = 0; i < len; i++)
                    if (pos[i] && !inS[o[i]]) { inS[o[i]] = 1; ch = true; }
        }
        int c = 0;
        for (int i = 0; i < len; i++) c += inS[i];
        printf("%d\n", c);
    }
}
