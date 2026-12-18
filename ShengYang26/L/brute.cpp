// Brute force for Problem L: simulates the statement literally.
// After each tentative append every contiguous substring of length >= 2 of the
// whole string is tested for being a palindrome (O(n^3) per operation).
#include <bits/stdc++.h>
using namespace std;

static bool isPal(const string &s, int l, int r) {
    while (l < r) {
        if (s[l] != s[r]) return false;
        l++, r--;
    }
    return true;
}
static bool apf(const string &s) {
    int n = s.size();
    for (int l = 0; l < n; l++)
        for (int r = l + 1; r < n; r++)
            if (isPal(s, l, r)) return false;
    return true;
}
int main() {
    int t;
    if (!(cin >> t)) return 0;
    while (t--) {
        string ops, s;
        cin >> ops;
        for (char c : ops) {
            if (c == '-') {
                if (!s.empty()) s.pop_back();
            } else {
                s.push_back(c);
                if (!apf(s)) s.pop_back();
            }
        }
        cout << (s.empty() ? string("-") : s) << "\n";
    }
}
