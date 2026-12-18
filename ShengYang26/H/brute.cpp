// Brute force for Problem H (n <= 4): enumerates every colouring of the
// non-rook cells, keeps those that satisfy the statement (same tests as the
// checker, written independently as a full search), prints the first valid
// colouring on stdout and the number of valid colourings on stderr.
#include <bits/stdc++.h>
using namespace std;

int n;
char rooks[8][8], color[8][8];
long long validCount = 0;
string firstValid;

bool regionsOk() {
    for (int c = 0; c < n; c++) {
        char ch = '1' + c;
        vector<pair<int,int>> cells;
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (color[i][j] == ch) cells.push_back({i, j});
        // convexity: between two cells of one row / column everything has the colour
        for (auto [a, b] : cells) for (auto [x, y] : cells) {
            if (a == x) for (int k = min(b, y); k <= max(b, y); k++) if (color[a][k] != ch) return false;
            if (b == y) for (int k = min(a, x); k <= max(a, x); k++) if (color[k][b] != ch) return false;
        }
        // connectivity by repeated relaxation
        vector<int> comp(cells.size());
        iota(comp.begin(), comp.end(), 0);
        for (bool changed = true; changed;) {
            changed = false;
            for (size_t p = 0; p < cells.size(); p++) for (size_t q = 0; q < cells.size(); q++)
                if (abs(cells[p].first - cells[q].first) + abs(cells[p].second - cells[q].second) == 1 && comp[p] != comp[q]) {
                    comp[p] = comp[q] = min(comp[p], comp[q]); changed = true;
                }
        }
        for (int v : comp) if (v != 0) return false;
    }
    return true;
}

int countPlacements() {
    vector<int> perm(n);
    iota(perm.begin(), perm.end(), 0);
    int cnt = 0;
    do {
        int mask = 0;
        for (int i = 0; i < n; i++) mask |= 1 << (color[i][perm[i]] - '1');
        if (mask == (1 << n) - 1) cnt++;
    } while (next_permutation(perm.begin(), perm.end()));
    return cnt;
}

void rec(int pos) {
    if (pos == n * n) {
        if (countPlacements() == 1 && regionsOk()) {
            if (!validCount) for (int i = 0; i < n; i++) firstValid += string(color[i], color[i] + n) + "\n";
            validCount++;
        }
        return;
    }
    int i = pos / n, j = pos % n;
    if (rooks[i][j] != '.') { color[i][j] = rooks[i][j]; rec(pos + 1); return; }
    for (int c = 0; c < n; c++) { color[i][j] = '1' + c; rec(pos + 1); }
}

int main() {
    scanf("%d", &n);
    if (n > 4) { fprintf(stderr, "brute: n <= 4 only\n"); return 2; }
    for (int i = 0; i < n; i++) scanf("%7s", rooks[i]);
    rec(0);
    fputs(firstValid.c_str(), stdout);
    fprintf(stderr, "%lld\n", validCount);
    return validCount ? 0 : 1;
}
