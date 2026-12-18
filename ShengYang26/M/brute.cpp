// Brute force for Problem M: after every append, test every suffix of even
// length directly, character by character.  O(n^2) per append in the worst case.
#include <bits/stdc++.h>
using namespace std;
int main() {
    int T;
    if (scanf("%d", &T) != 1) return 0;
    static char buf[300005];
    while (T--) {
        scanf("%300002s", buf);
        string s;
        for (char *q = buf; *q; q++) {
            if (*q == '-') { if (!s.empty()) s.pop_back(); continue; }
            s.push_back(*q);
            int m = s.size();
            bool bad = false;
            for (int p = 1; 2 * p <= m && !bad; p++) {
                bool eq = true;
                for (int i = 0; i < p && eq; i++) eq = s[m - 1 - i] == s[m - 1 - p - i];
                bad = eq;
            }
            if (bad) s.pop_back();
        }
        puts(s.empty() ? "-" : s.c_str());
    }
}
