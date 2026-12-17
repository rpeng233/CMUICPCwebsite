// Checker for Problem H "Perfect Puzzle" (no testlib needed).
// Usage: checker <input> <contestant output> [<answer file, ignored>]
// Exit code 0 = accepted, 1 = wrong answer; the reason is printed on stderr.
#include <bits/stdc++.h>
using namespace std;

static void wa(const string& why) { fprintf(stderr, "wrong answer: %s\n", why.c_str()); exit(1); }

int n;
vector<string> rooks, color;
int solutions = 0;
bool usedCol[16], usedColor[16];

void countSolutions(int row) {
    if (solutions > 1) return;
    if (row == n) { solutions++; return; }
    for (int j = 0; j < n; j++) {
        int c = color[row][j] - '1';
        if (usedCol[j] || usedColor[c]) continue;
        usedCol[j] = usedColor[c] = true;
        countSolutions(row + 1);
        usedCol[j] = usedColor[c] = false;
    }
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: checker in out [ans]\n"); return 2; }
    ifstream in(argv[1]), out(argv[2]);
    in >> n;
    rooks.resize(n);
    for (auto& s : rooks) in >> s;
    string token;
    while (out >> token) color.push_back(token);
    if ((int)color.size() != n) wa("expected n lines");
    for (auto& s : color) {
        if ((int)s.size() != n) wa("line of wrong length");
        for (char ch : s) if (ch < '1' || ch > '0' + n) wa("character out of range");
    }
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            if (rooks[i][j] != '.' && rooks[i][j] != color[i][j])
                wa("rook " + string(1, rooks[i][j]) + " is not on a cell of its colour");
    for (char c = '1'; c < '1' + n; c++) {
        // vertical and horizontal convexity
        for (int i = 0; i < n; i++) {
            int first = -1, last = -1, cnt = 0;
            for (int j = 0; j < n; j++) if (color[i][j] == c) { if (first < 0) first = j; last = j; cnt++; }
            if (cnt && last - first + 1 != cnt) wa(string("colour ") + c + " is not convex in a row");
        }
        for (int j = 0; j < n; j++) {
            int first = -1, last = -1, cnt = 0;
            for (int i = 0; i < n; i++) if (color[i][j] == c) { if (first < 0) first = i; last = i; cnt++; }
            if (cnt && last - first + 1 != cnt) wa(string("colour ") + c + " is not convex in a column");
        }
        // four-connectivity
        int total = 0, si = -1, sj = -1;
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (color[i][j] == c) { total++; si = i; sj = j; }
        if (!total) wa(string("colour ") + c + " is unused");
        vector<vector<bool>> seen(n, vector<bool>(n, false));
        vector<pair<int,int>> stack{{si, sj}};
        seen[si][sj] = true;
        int reached = 0;
        while (!stack.empty()) {
            auto [x, y] = stack.back(); stack.pop_back(); reached++;
            static const int dx[] = {1, -1, 0, 0}, dy[] = {0, 0, 1, -1};
            for (int d = 0; d < 4; d++) {
                int u = x + dx[d], v = y + dy[d];
                if (u < 0 || v < 0 || u >= n || v >= n || seen[u][v] || color[u][v] != c) continue;
                seen[u][v] = true; stack.push_back({u, v});
            }
        }
        if (reached != total) wa(string("colour ") + c + " is not four-connected");
    }
    countSolutions(0);
    if (solutions != 1) wa("the puzzle has more than one solution");
    fprintf(stderr, "ok\n");
    return 0;
}
