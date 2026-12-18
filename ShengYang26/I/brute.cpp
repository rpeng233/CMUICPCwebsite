// Brute force for Problem I: decides the winner by exhaustive game search
// (no use of the congruence criterion). Reads the input of the problem,
// prints "Alice" or "Bob" for each test case. Only for small cases:
// needs max(a) * k^(2r+1) < 2^62.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
static int k;
static ll scale;
static map<vector<ll>, bool> memo;

// true iff Alice (who wants a non-integer) wins from the multiset s
static bool aliceWins(const vector<ll>& s) {
    int m = s.size();
    if (m == 1) return s[0] % scale != 0;
    auto it = memo.find(s);
    if (it != memo.end()) return it->second;
    bool aliceToMove = ((m - 1) / (k - 1)) % 2 == 0;
    bool result = !aliceToMove;
    vector<int> idx(k);
    for (int i = 0; i < k; i++) idx[i] = i;
    set<vector<ll>> seen;
    while (true) {
        ll sum = 0;
        vector<char> used(m, 0);
        for (int i : idx) sum += s[i], used[i] = 1;
        vector<ll> t;
        for (int i = 0; i < m; i++) if (!used[i]) t.push_back(s[i]);
        t.push_back(sum / k);
        sort(t.begin(), t.end());
        if (seen.insert(t).second) {
            bool w = aliceWins(t);
            if (w == aliceToMove) { result = aliceToMove; break; }
        }
        int p = k - 1;
        while (p >= 0 && idx[p] == m - k + p) p--;
        if (p < 0) break;
        idx[p]++;
        for (int q = p + 1; q < k; q++) idx[q] = idx[q - 1] + 1;
    }
    return memo[s] = result;
}

int main() {
    int T;
    scanf("%d", &T);
    while (T--) {
        int n;
        scanf("%d %d", &n, &k);
        vector<ll> a(n);
        for (auto& x : a) scanf("%lld", &x);
        int moves = (n - 1) / (k - 1);
        scale = 1;
        for (int i = 0; i < moves; i++) scale *= k;
        for (auto& x : a) x *= scale;  // every value of the game is an integer now
        sort(a.begin(), a.end());
        memo.clear();
        puts(aliceWins(a) ? "Alice" : "Bob");
    }
}
