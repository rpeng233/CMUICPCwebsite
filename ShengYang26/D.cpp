// 2026 ICPC Asia Shenyang Regional, Problem D "Prefix Extrema".
// The lexicographically largest permutation with a prefix maxima and b prefix minima
// has a closed form, so each query is answered in O(1).
#include <bits/stdc++.h>
using namespace std;

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    while (T--) {
        long long n, a, b, k;
        scanf("%lld %lld %lld %lld", &n, &a, &b, &k);
        long long ans;
        if (n == 1) {
            ans = 1;
        } else if (a + b < 3 || a + b > n + 1) {
            ans = -1;
        } else if (b == 1) {
            // 1, then n-a+2..n increasing, then n-a+1..2 decreasing
            if (k == 1) ans = 1;
            else if (k <= a) ans = n - a + k;
            else ans = n - k + 2;
        } else {
            // n-a+1..n increasing, then b-2 values n-a, n-a-1, ..., then 1, then the rest decreasing
            if (k <= a) ans = n - a + k;
            else if (k < a + b - 1) ans = n - k + 1;
            else if (k == a + b - 1) ans = 1;
            else ans = n - k + 2;
        }
        printf("%lld\n", ans);
    }
    return 0;
}
