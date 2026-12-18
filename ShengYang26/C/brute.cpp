// Brute force for Problem C: tries all 2^n choices (direct / cache) and simulates the
// two-cell LRU cache literally.  Use only for n <= 20 per test case.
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
        vector<int> a(n);
        for (auto &x : a) scanf("%d", &x);
        ll best = LLONG_MAX;
        for (int mask = 0; mask < (1 << n); mask++) {
            deque<int> cache;  // front = most recently used
            ll cost = 0;
            for (int i = 0; i < n; i++) {
                if (!(mask >> i & 1)) { cost += A; continue; }
                auto it = find(cache.begin(), cache.end(), a[i]);
                if (it != cache.end()) {
                    cost += B;
                    cache.erase(it);
                } else {
                    cost += C;
                    if (cache.size() == 2) cache.pop_back();
                }
                cache.push_front(a[i]);
            }
            best = min(best, cost);
        }
        printf("%lld\n", best);
    }
}
