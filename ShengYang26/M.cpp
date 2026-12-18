// Shenyang 2026, Problem M "Picky Editor II".
// The stored string S is always square-free, so an append can only create a
// square that is a suffix.  In a square-free string two equal substrings of
// length d end more than d positions apart; hence for each k the only possible
// half-length p in [2^k, 2^(k+1)) is the distance to the latest earlier
// occurrence of the suffix of length 2^k.  For each k a hash table maps the
// hash of a length-2^k substring to the end of its latest occurrence, with a
// "previous occurrence" link so that a deletion restores the table.
// O(n log n) time and memory, polynomial hashing modulo 2^61-1, random base.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
typedef __uint128_t u128;

static const u64 MOD = (1ULL << 61) - 1;
static inline u64 mulmod(u64 a, u64 b) {
    u128 t = (u128)a * b;
    u64 r = (u64)(t & MOD) + (u64)(t >> 61);
    return r >= MOD ? r - MOD : r;
}

static const int LOGT = 24;
static const u64 TMASK = (1ULL << LOGT) - 1;
static vector<u64> tkey;   // 0 = empty slot
static vector<int> tval;   // end position of the latest occurrence, 0 = none

static inline u64 mix(u64 x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    x ^= x >> 31;
    return x ? x : 1;
}
// slot of key (inserted with value 0 if absent)
static inline int slotOf(u64 key) {
    u64 i = (key * 0x9e3779b97f4a7c15ULL) >> (64 - LOGT);
    while (tkey[i] != key) {
        if (tkey[i] == 0) { tkey[i] = key; tval[i] = 0; break; }
        i = (i + 1) & TMASK;
    }
    return (int)i;
}

int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    const int MAXN = 300000, LV = 19;
    mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count() ^ (u64)(size_t)&T);
    u64 B = rng() % (MOD - 1000) + 500;
    u64 salt = rng();
    vector<u64> pw(MAXN + 2), H(MAXN + 2);
    pw[0] = 1;
    for (int i = 1; i <= MAXN + 1; i++) pw[i] = mulmod(pw[i - 1], B);
    tkey.assign(1ULL << LOGT, 0);
    tval.assign(1ULL << LOGT, 0);
    // for position i and level k: slot in the table and previous occurrence
    vector<int> slotAt((size_t)LV * (MAXN + 2)), prevAt((size_t)LV * (MAXN + 2));
    vector<char> buf(MAXN + 5), S(MAXN + 5);
    int cur[LV];
    string out;
    for (int tc = 1; tc <= T; tc++) {
        if (scanf("%300002s", buf.data()) != 1) return 0;
        int len = 0;
        H[0] = 0;
        u64 tsalt = mix(salt + (u64)tc);
        for (const char *q = buf.data(); *q; q++) {
            char c = *q;
            if (c == '-') {
                if (len == 0) continue;
                for (int k = 0; (1 << k) <= len; k++) {
                    size_t id = (size_t)k * (MAXN + 2) + len;
                    tval[slotAt[id]] = prevAt[id];
                }
                len--;
                continue;
            }
            int m = len + 1;
            u64 hm = mulmod(H[len], B) + (u64)(c - 'a' + 1);
            if (hm >= MOD) hm -= MOD;
            H[m] = hm;
            auto sub = [&](int l, int r) {  // hash of positions l+1..r
                u64 x = H[r] + MOD - mulmod(H[l], pw[r - l]);
                return x >= MOD ? x - MOD : x;
            };
            bool bad = false;
            int levels = 0;
            for (int k = 0; (1 << k) <= m; k++) {
                u64 h = sub(m - (1 << k), m);
                int s = slotOf(mix((h ^ tsalt) + (u64)k * 0x632be59bd9b4e019ULL));
                cur[k] = s;
                levels = k + 1;
                int j = tval[s];
                if (j > 0) {
                    int p = m - j;
                    if (2 * p <= m && sub(m - 2 * p, m - p) == sub(m - p, m)) { bad = true; break; }
                }
            }
            if (bad) continue;
            for (int k = 0; k < levels; k++) {
                size_t id = (size_t)k * (MAXN + 2) + m;
                slotAt[id] = cur[k];
                prevAt[id] = tval[cur[k]];
                tval[cur[k]] = m;
            }
            S[m] = c;
            len = m;
        }
        if (len == 0) out += '-';
        else out.append(S.data() + 1, len);
        out += '\n';
    }
    fwrite(out.data(), 1, out.size(), stdout);
    return 0;
}
