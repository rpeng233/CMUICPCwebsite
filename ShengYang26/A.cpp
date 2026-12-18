// 2026 ICPC Asia Shenyang Regional, Problem A "Minimalism".
// The divisors of n dividing m are the divisors of g = gcd(n, m), and exactly
// phi(n/g) values of m in [1, n] have gcd(n, m) = g.  The labels of the
// divisors of g start at 1, and the second one is the label of the smallest
// prime factor of g.  So for every prime p of n, with c = label(p) - 1, walk
// the labels 1, 1+c, 1+2c, ... keeping the lcm of the divisors seen; the
// prefix ending at a divisor d is the divisor set of d iff lcm = d and the
// prefix has tau(d) terms.  O(tau(n) (log tau(n) + omega(n)^2)) per test.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    while (T--) {
        int k;
        scanf("%d", &k);
        vector<ull> p(k);
        vector<int> a(k);
        for (int i = 0; i < k; i++) scanf("%llu %d", &p[i], &a[i]);
        vector<int> stride(k + 1);
        stride[0] = 1;
        for (int i = 0; i < k; i++) stride[i + 1] = stride[i] * (a[i] + 1);
        int D = stride[k];
        // code of a divisor: sum of e_i * stride_i
        vector<ull> val(D), phi(D); // phi[code] = phi(n / divisor)
        vector<int> tau(D);
        val[0] = 1; tau[0] = 1;
        for (int i = 0; i < k; i++)
            for (int c = stride[i]; c < stride[i + 1]; c++) {
                val[c] = val[c - stride[i]] * p[i];
                int e = c / stride[i];
                tau[c] = tau[c % stride[i]] * (e + 1);
            }
        phi[D - 1] = 1;
        for (int c = D - 2; c >= 0; c--) {
            // lowest prime whose exponent can be raised
            int i = 0;
            while ((c / stride[i]) % (a[i] + 1) == a[i]) i++;
            int e = (c / stride[i]) % (a[i] + 1);
            // n/d has exponent a_i - e >= 1 of p_i, n/(d p_i) has a_i - e - 1
            phi[c] = phi[c + stride[i]] * (e == a[i] - 1 ? p[i] - 1 : p[i]);
        }
        vector<int> ord(D);
        iota(ord.begin(), ord.end(), 0);
        sort(ord.begin(), ord.end(), [&](int x, int y) { return val[x] < val[y]; });
        vector<int> pos(D);
        for (int i = 0; i < D; i++) pos[ord[i]] = i;
        ull ans = phi[0]; // g = 1
        vector<int> ex(k);
        for (int q = 0; q < k; q++) {
            int c = pos[stride[q]]; // common difference
            fill(ex.begin(), ex.end(), 0);
            int lcm = 0, len = 1;
            for (int j = c; j < D; j += c) {
                int code = ord[j];
                len++;
                for (int i = 0; i < k; i++) {
                    int e = (code / stride[i]) % (a[i] + 1);
                    if (e > ex[i]) { lcm += (e - ex[i]) * stride[i]; ex[i] = e; }
                }
                if (lcm == code && tau[code] == len) ans += phi[code];
            }
        }
        printf("%llu\n", ans);
    }
    return 0;
}
