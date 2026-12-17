// Interactor for Problem I "Average Game".
//
//   interactor <input> <answer> [strategy] [seed] [logfile]
//
// talks to the contestant on stdin/stdout (see run.py for the plumbing),
// prints the verdict on stderr and exits with 0 (accepted) or 1 (wrong).
// <answer> holds one line "Alice" or "Bob" per test case: the player who can
// force a win. The interactor plays the other player; the result of every
// game is computed exactly (base-k big number arithmetic), independently of
// any winning criterion.
//
// strategies of the interactor:
//   first        indices 1..k
//   last         the last k indices (always uses the contestant's newest number)
//   random       a uniformly random k-subset
//   uselatest    a random k-subset containing the contestant's newest number
//   avoidlatest  a random k-subset avoiding it (when possible)
//   alternate    uselatest / avoidlatest in turn
//   true         the winning strategy of the interactor's role, as if it could win
//   minimax      optimal play by exhaustive search when the case is small
//                enough (otherwise "true"): punishes any mistake immediately
//   mix          (default) a strategy drawn per test case from the seed
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

static mt19937_64 rng;
static FILE* logFile = nullptr;

[[noreturn]] static void wrong(const char* fmt, ...) {
    puts("-1");
    fflush(stdout);
    va_list ap;
    va_start(ap, fmt);
    fprintf(stderr, "WRONG: ");
    vfprintf(stderr, fmt, ap);
    fprintf(stderr, "\n");
    va_end(ap);
    if (logFile) fclose(logFile);
    exit(1);
}

struct Fenwick {
    int n, lg;
    vector<int> t;
    void init(int n_) {
        n = n_;
        t.assign(n + 1, 0);
        lg = 1;
        while ((1 << lg) <= n) lg++;
    }
    void add(int i, int v) { for (i++; i <= n; i += i & -i) t[i] += v; }
    int kth(int k) {  // 1-based k, returns 0-based slot
        int pos = 0;
        for (int s = 1 << lg; s; s >>= 1)
            if (pos + s <= n && t[pos + s] < k) pos += s, k -= t[pos];
        return pos;
    }
};

// ---- exhaustive search for small cases -------------------------------
static int K;
static ll SCALE;
static map<vector<ll>, bool> memo;
static bool aliceWins(vector<ll> s) {
    sort(s.begin(), s.end());
    int m = s.size();
    if (m == 1) return s[0] % SCALE != 0;
    auto it = memo.find(s);
    if (it != memo.end()) return it->second;
    bool aliceToMove = ((m - 1) / (K - 1)) % 2 == 0;
    bool result = !aliceToMove;
    vector<int> idx(K);
    for (int i = 0; i < K; i++) idx[i] = i;
    set<vector<ll>> seen;
    while (true) {
        ll sum = 0;
        vector<char> used(m, 0);
        for (int i : idx) sum += s[i], used[i] = 1;
        vector<ll> t;
        for (int i = 0; i < m; i++) if (!used[i]) t.push_back(s[i]);
        t.push_back(sum / K);
        sort(t.begin(), t.end());
        if (seen.insert(t).second && aliceWins(t) == aliceToMove) { result = aliceToMove; break; }
        int p = K - 1;
        while (p >= 0 && idx[p] == m - K + p) p--;
        if (p < 0) break;
        idx[p]++;
        for (int q = p + 1; q < K; q++) idx[q] = idx[q - 1] + 1;
    }
    return memo[s] = result;
}

static vector<int> randomSubset(int lo, int hi, int cnt) {  // cnt distinct values of [lo,hi]
    int len = hi - lo + 1;
    set<int> s;
    for (int j = len - cnt; j < len; j++) {  // Floyd's algorithm
        int t = rng() % (j + 1);
        if (!s.insert(t).second) s.insert(j);
    }
    vector<int> v;
    for (int x : s) v.push_back(x + lo);
    return v;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: interactor <input> <answer> [strategy] [seed] [logfile]\n"); return 2; }
    FILE* fin = fopen(argv[1], "r");
    FILE* fans = fopen(argv[2], "r");
    if (!fin || !fans) { fprintf(stderr, "cannot open files\n"); return 2; }
    string strategy = argc > 3 ? argv[3] : "mix";
    rng.seed(argc > 4 ? atoll(argv[4]) : 1);
    if (argc > 5) logFile = fopen(argv[5], "w");
    static const char* names[] = {"first", "last", "random", "uselatest", "avoidlatest", "alternate", "true", "minimax"};
    int T;
    if (fscanf(fin, "%d", &T) != 1) return 2;
    printf("%d\n", T);
    fflush(stdout);
    if (logFile) fprintf(logFile, "%d\n", T);
    for (int tc = 1; tc <= T; tc++) {
        int n, k;
        if (fscanf(fin, "%d %d", &n, &k) != 2) return 2;
        vector<ll> a(n);
        string out = to_string(n) + " " + to_string(k) + "\n";
        for (int i = 0; i < n; i++) {
            if (fscanf(fin, "%lld", &a[i]) != 1) return 2;
            out += to_string(a[i]);
            out += i == n - 1 ? '\n' : ' ';
        }
        fputs(out.c_str(), stdout);
        fflush(stdout);
        if (logFile) fputs(out.c_str(), logFile);
        char expect[16], got[16];
        if (fscanf(fans, "%15s", expect) != 1) return 2;
        if (scanf("%15s", got) != 1) wrong("test case %d: no role", tc);
        if (strcmp(got, "Alice") && strcmp(got, "Bob")) wrong("test case %d: bad role '%s'", tc, got);
        if (strcmp(got, expect)) wrong("test case %d: role %s, expected %s", tc, got, expect);
        bool contestantIsAlice = got[0] == 'A';
        int moves = (n - 1) / (k - 1);
        string strat = strategy == "mix" ? names[rng() % 8] : strategy;

        // exhaustive search only when cheap
        bool small = false;
        vector<ll> val;  // values in sequence order, scaled by k^moves
        if (strat == "minimax") {
            // number of move sequences, and the scaled values must fit in 64 bits
            double work = 1, lim = 4e18 / 1e9 / k;
            double sc = 1;
            for (int i = 0; i < moves; i++) sc *= k;
            int m = n;
            for (int i = 0; i < moves && work < 1e9; i++, m -= k - 1) {
                double c = 1;
                for (int j = 0; j < k; j++) c = c * (m - j) / (j + 1);
                work *= c;
            }
            if (sc < lim && work <= 2e5) {
                small = true;
                K = k;
                SCALE = 1;
                for (int i = 0; i < moves; i++) SCALE *= k;
                memo.clear();
                for (ll x : a) val.push_back(x * SCALE);
            } else strat = "true";
        }

        int slots = n + moves;
        Fenwick fw;
        fw.init(slots);
        for (int i = 0; i < n; i++) fw.add(i, 1);
        vector<vector<int>> children(slots);
        int size = n, created = n;
        bool prevUsedLatest = false;  // did the previous move take the then-newest number
        for (int mv = 1; mv <= moves; mv++) {
            bool aliceMoves = mv % 2 == 1;
            vector<int> idx;
            if (aliceMoves == contestantIsAlice) {
                idx.resize(k);
                for (int i = 0; i < k; i++) {
                    ll x;
                    if (scanf("%lld", &x) != 1) wrong("test case %d move %d: unexpected end of output", tc, mv);
                    if (x < 1 || x > size || (i && x <= idx[i - 1]))
                        wrong("test case %d move %d: invalid index %lld", tc, mv, x);
                    idx[i] = (int)x;
                }
            } else {
                string s = strat;
                if (s == "alternate") s = (mv / 2) % 2 ? "uselatest" : "avoidlatest";
                if (mv == 1 && (s == "uselatest" || s == "avoidlatest")) s = "random";
                if (s == "true") {
                    if (!aliceMoves) s = "first";  // Bob: never touch Alice's newest number
                    else if (mv == 1) {
                        // Alice: sum of k numbers with the smallest k-adic order
                        ll best = LLONG_MAX; int u = -1;
                        for (int i = 1; i < n; i++) if (a[i] != a[0]) {
                            ll v = a[i] - a[0]; int e = 0;
                            while (v % k == 0) v /= k, e++;
                            if (e < best) best = e, u = i;
                        }
                        ll sum = 0;
                        for (int i = 1; i < n && (int)idx.size() < k - 1; i++)
                            if (i != u) idx.push_back(i + 1), sum += a[i] - a[0];
                        bool div = true;
                        for (int e = 0; u >= 0 && e <= best && div; e++) { if (sum % k) div = false; sum /= k; }
                        idx.push_back(u >= 0 && div ? u + 1 : 1);
                        sort(idx.begin(), idx.end());
                    } else {
                        for (int i = 1; i < k; i++) idx.push_back(i);
                        idx.push_back(prevUsedLatest || size == k ? size : size - 1);
                    }
                }
                if (s == "minimax" && small) {
                    vector<vector<int>> winning, all;
                    vector<int> c(k);
                    for (int i = 0; i < k; i++) c[i] = i;
                    while (true) {
                        vector<ll> t; ll sum = 0; int p = 0;
                        for (int i = 0; i < size; i++) {
                            if (p < k && c[p] == i) sum += val[i], p++;
                            else t.push_back(val[i]);
                        }
                        t.push_back(sum / k);
                        all.push_back(c);
                        if (aliceWins(t) == aliceMoves) winning.push_back(c);
                        int q = k - 1;
                        while (q >= 0 && c[q] == size - k + q) q--;
                        if (q < 0) break;
                        c[q]++;
                        for (int j = q + 1; j < k; j++) c[j] = c[j - 1] + 1;
                    }
                    auto& pool = winning.empty() ? all : winning;
                    idx = pool[rng() % pool.size()];
                    for (int& x : idx) x++;
                } else if (s == "minimax") s = "true";
                if (s == "first") for (int i = 1; i <= k; i++) idx.push_back(i);
                if (s == "last") for (int i = size - k + 1; i <= size; i++) idx.push_back(i);
                if (s == "random") idx = randomSubset(1, size, k);
                if (s == "uselatest") { idx = randomSubset(1, size - 1, k - 1); idx.push_back(size); }
                if (s == "avoidlatest") idx = size > k ? randomSubset(1, size - 1, k) : randomSubset(1, size, k);
                string line;
                for (int i = 0; i < k; i++) line += to_string(idx[i]), line += i == k - 1 ? '\n' : ' ';
                fputs(line.c_str(), stdout);
                fflush(stdout);
            }
            if (logFile) for (int i = 0; i < k; i++) fprintf(logFile, "%d%c", idx[i], i == k - 1 ? '\n' : ' ');
            prevUsedLatest = idx[k - 1] == size;
            vector<int> slot(k);
            for (int i = 0; i < k; i++) slot[i] = fw.kth(idx[i]);
            for (int s : slot) fw.add(s, -1);
            fw.add(created, 1);
            children[created] = slot;
            created++;
            if (small) {
                ll sum = 0;
                for (int i = k - 1; i >= 0; i--) sum += val[idx[i] - 1], val.erase(val.begin() + idx[i] - 1);
                val.push_back(sum / k);
            }
            size -= k - 1;
        }
        // exact result: final = sum a_i / k^depth_i ; integer iff
        // sum a_i k^(D-depth_i) is divisible by k^D.
        vector<int> depth(slots, 0);
        int D = 0;
        for (int v = slots - 1; v >= n; v--)
            for (int c : children[v]) depth[c] = depth[v] + 1;
        for (int i = 0; i < n; i++) D = max(D, depth[i]);
        vector<int> dig(D + 70, 0);
        for (int i = 0; i < n; i++) {
            int pos = D - depth[i];
            ll x = a[i];
            int carry = 0;
            while (x > 0 || carry) {
                int d = dig[pos] + (int)(x % k) + carry;
                x /= k;
                carry = d >= k;
                dig[pos++] = carry ? d - k : d;
            }
        }
        bool integer = true;
        for (int i = 0; i < D; i++) if (dig[i]) { integer = false; break; }
        if (logFile) fprintf(logFile, "%s\n", integer ? "INTEGER" : "NONINTEGER");
        if (integer == contestantIsAlice)
            wrong("test case %d: contestant (%s) lost the game (interactor strategy %s)", tc, got, strat.c_str());
        puts("1");
        fflush(stdout);
    }
    char extra[16];
    if (scanf("%15s", extra) == 1) { fprintf(stderr, "WRONG: extra output\n"); return 1; }
    fprintf(stderr, "OK: %d test cases\n", T);
    if (logFile) fclose(logFile);
    return 0;
}
