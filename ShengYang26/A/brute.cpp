// Brute force for Problem A, two independent modes.
//   n <= 3e6 : literal definition, loop over every m in [1, n].
//   otherwise: for every divisor g of n list the labels of its divisors
//              directly and add phi(n/g) (phi by trial over the given primes).
// Usage: ./brute < in > out      (add any argument to force the second mode)
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
int main(int argc, char**) {
    int T; scanf("%d", &T);
    while (T--) {
        int k; scanf("%d", &k);
        vector<ull> p(k); vector<int> a(k);
        ull n = 1;
        for (int i = 0; i < k; i++) { scanf("%llu %d", &p[i], &a[i]); for (int j = 0; j < a[i]; j++) n *= p[i]; }
        vector<ull> d = {1};
        for (int i = 0; i < k; i++) {
            size_t s = d.size(); ull pw = 1;
            for (int j = 1; j <= a[i]; j++) { pw *= p[i]; for (size_t t = 0; t < s; t++) d.push_back(d[t] * pw); }
        }
        sort(d.begin(), d.end());
        ull ans = 0;
        auto ap = [&](const vector<int>& L) {
            for (size_t i = 2; i < L.size(); i++) if (L[i] - L[i-1] != L[1] - L[0]) return false;
            return true;
        };
        if (n <= 3000000ULL && argc == 1) {
            for (ull m = 1; m <= n; m++) {
                vector<int> L;
                for (size_t i = 0; i < d.size(); i++) if (m % d[i] == 0) L.push_back(i + 1);
                if (ap(L)) ans++;
            }
        } else {
            for (ull g : d) {
                vector<int> L;
                for (size_t i = 0; i < d.size() && d[i] <= g; i++) if (g % d[i] == 0) L.push_back(i + 1);
                if (!ap(L)) continue;
                ull r = n / g, ph = r;
                for (int i = 0; i < k; i++) if (r % p[i] == 0) ph = ph / p[i] * (p[i] - 1);
                ans += ph;
            }
        }
        printf("%llu\n", ans);
    }
}
