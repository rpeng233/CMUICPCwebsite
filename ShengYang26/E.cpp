// Shenyang 2026 E "Scratch Your Way Up".  O(n S^2) time, O(S) memory.
// Level i is cleared (r+1) times when r blanks are drawn at level i+1.
// P_r[l] = Pr[l blanks drawn at level i by its (r+1)-st clear]; before that clear the
// pool holds one prize and (a_i + r - k) blanks, so the number of blanks drawn in that
// visit is uniform.  E_i[r] = r + 1 + sum_l P_r[l] (l + E_{i-1}[l]).
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
static const u64 MOD = 998244353ULL;
static const u64 BIG = 8ULL * MOD * MOD;

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    const int MAXV = 3005;
    vector<u64> inv(MAXV + 1);
    inv[1] = 1;
    for (int i = 2; i <= MAXV; i++) inv[i] = (MOD - (MOD / i) * inv[MOD % i] % MOD) % MOD;
    while (T--) {
        int n;
        scanf("%d", &n);
        vector<int> a(n + 1);
        for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
        vector<int> suf(n + 2, 0);  // suf[i] = a_i + ... + a_n
        for (int i = n; i >= 1; i--) suf[i] = suf[i + 1] + a[i];
        // w[l] = l + E_{i-1}[l], for l = 0..suf[i]
        vector<u64> w(suf[1] + 2), e, P, Q;
        for (int l = 0; l <= suf[1]; l++) w[l] = l;
        for (int i = 1; i <= n; i++) {
            int R = suf[i + 1], ai = a[i];
            e.assign(R + 1, 0);
            P.assign(ai + R + 2, 0);
            Q.assign(ai + R + 2, 0);
            for (int l = 0; l <= ai; l++) P[l] = inv[ai + 1];
            for (int r = 0; r <= R; r++) {
                int top = ai + r;  // l ranges over 0..top
                u64 acc = 0, pre = 0;
                const u64 *iv = inv.data() + (top + 2);  // iv[-k] = inv[top+2-k]
                const u64 *pw = w.data();
                const u64 *pp = P.data();
                u64 *pq = Q.data();
                if (r < R) {
                    for (int k = 0; k <= top; k++) {
                        u64 p = pp[k];
                        acc += p * pw[k];
                        if (acc >= BIG) acc -= BIG;
                        pre = (pre + p * iv[-k]) % MOD;
                        pq[k] = pre;
                    }
                    pq[top + 1] = pre;
                } else {
                    for (int k = 0; k <= top; k++) {
                        acc += pp[k] * pw[k];
                        if (acc >= BIG) acc -= BIG;
                    }
                }
                e[r] = (acc + r + 1) % MOD;
                P.swap(Q);
            }
            printf("%llu%c", e[0], i == n ? '\n' : ' ');
            for (int l = 0; l <= R; l++) w[l] = (e[l] + l) % MOD;
        }
    }
    return 0;
}
