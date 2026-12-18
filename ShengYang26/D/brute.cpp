// Brute force for Problem D: for every query, enumerate all permutations of 1..n
// (n <= 10) from the lexicographically largest downwards and keep, for each pair
// (a, b), the first one met with a prefix maxima and b prefix minima.
#include <bits/stdc++.h>
using namespace std;

static vector<vector<int>> best[11]; // best[n][a*(n+1)+b] = permutation or empty
static bool done[11];

static void build(int n) {
    done[n] = true;
    best[n].assign((n + 1) * (n + 1), {});
    vector<int> p(n);
    for (int i = 0; i < n; i++) p[i] = n - i;
    do {
        int a = 0, b = 0, mx = 0, mn = n + 1;
        for (int i = 0; i < n; i++) {
            if (p[i] > mx) { mx = p[i]; a++; }
            if (p[i] < mn) { mn = p[i]; b++; }
        }
        auto &s = best[n][a * (n + 1) + b];
        if (s.empty()) s = p;
    } while (prev_permutation(p.begin(), p.end()));
}

int main() {
    int T;
    scanf("%d", &T);
    while (T--) {
        long long n, a, b, k;
        scanf("%lld %lld %lld %lld", &n, &a, &b, &k);
        if (n > 10) { fprintf(stderr, "brute: n too large\n"); return 1; }
        if (!done[n]) build(n);
        auto &s = best[n][a * (n + 1) + b];
        if (s.empty()) puts("-1");
        else printf("%d\n", s[k - 1]);
    }
}
