// Brute force for Problem B (n <= 16): finds the minimum k by exhaustive
// search over all connected vertex subsets with an odd number of independent
// sets (counted by enumeration, not by the tree DP) and prints one optimal
// family.  Tries k = 1, 2, 3 by enumeration, then falls back to a full
// set-cover DP over edge masks, so it does not assume k <= 2.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    scanf("%d", &n);
    vector<int> eu(n - 1), ev(n - 1), nb(n, 0);
    for (int i = 0; i < n - 1; i++) {
        scanf("%d %d", &eu[i], &ev[i]);
        eu[i]--; ev[i]--;
        nb[eu[i]] |= 1 << ev[i];
        nb[ev[i]] |= 1 << eu[i];
    }
    // indep[m] = 1 iff m is an independent set
    vector<char> indep(1 << n, 1);
    for (int m = 1; m < (1 << n); m++) {
        int v = __builtin_ctz(m);
        indep[m] = indep[m & (m - 1)] && !(nb[v] & m);
    }
    vector<int> good, cov; // good subsets and the edge masks they cover
    for (int m = 1; m < (1 << n); m++) {
        // connected?
        int seen = m & -m;
        for (;;) {
            int nx = seen;
            for (int v = 0; v < n; v++) if (seen >> v & 1) nx |= nb[v] & m;
            if (nx == seen) break;
            seen = nx;
        }
        if (seen != m) continue;
        long long cnt = 0;
        for (int s = m;; s = (s - 1) & m) { cnt += indep[s]; if (!s) break; }
        if (cnt % 2 == 0) continue;
        int c = 0;
        for (int i = 0; i < n - 1; i++)
            if ((m >> eu[i] & 1) && (m >> ev[i] & 1)) c |= 1 << i;
        good.push_back(m); cov.push_back(c);
    }
    int full = (1 << (n - 1)) - 1, g = good.size();
    vector<int> best;
    for (int i = 0; i < g && best.empty(); i++) if (cov[i] == full) best = {good[i]};
    for (int i = 0; i < g && best.empty(); i++)
        for (int j = i + 1; j < g; j++)
            if ((cov[i] | cov[j]) == full) { best = {good[i], good[j]}; break; }
    if (best.empty()) {
        // general set cover over edge masks (BFS)
        vector<int> dist(full + 1, -1), from(full + 1), via(full + 1);
        vector<int> q = {0};
        dist[0] = 0;
        for (size_t h = 0; h < q.size(); h++) {
            int cur = q[h];
            for (int i = 0; i < g; i++) {
                int nx = cur | cov[i];
                if (dist[nx] < 0) { dist[nx] = dist[cur] + 1; from[nx] = cur; via[nx] = good[i]; q.push_back(nx); }
            }
        }
        for (int cur = full; cur; cur = from[cur]) best.push_back(via[cur]);
    }
    printf("%d\n", (int)best.size());
    for (int m : best) {
        printf("%d", __builtin_popcount(m));
        for (int v = 0; v < n; v++) if (m >> v & 1) printf(" %d", v + 1);
        printf("\n");
    }
}
