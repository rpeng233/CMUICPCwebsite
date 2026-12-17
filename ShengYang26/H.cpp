// 2026 ICPC Asia Shenyang Regional, Problem H "Perfect Puzzle".
// Cartesian tree of the columns keyed by the row of their rook: the rook that
// is highest among the columns [lo,hi] takes its whole row inside [lo,hi],
// its column down to the bottom, and, on each side, the rows above the
// highest rook of that side.  O(n^2).
#include <bits/stdc++.h>
using namespace std;

int n;
int rookRow[16], rookColor[16];
char board[16][16];

// columns lo..hi, rows from top..n-1 are still uncoloured; parentColor fills
// the rows above the highest rook of this column range.
void solve(int lo, int hi, int top, char parentColor) {
    if (lo > hi) return;
    int best = lo;
    for (int j = lo; j <= hi; j++)
        if (rookRow[j] < rookRow[best]) best = j;
    int row = rookRow[best];
    char color = rookColor[best];
    for (int i = top; i < row; i++)
        for (int j = lo; j <= hi; j++) board[i][j] = parentColor;
    for (int j = lo; j <= hi; j++) board[row][j] = color;
    for (int i = row; i < n; i++) board[i][best] = color;
    solve(lo, best - 1, row + 1, color);
    solve(best + 1, hi, row + 1, color);
}

int main() {
    if (scanf("%d", &n) != 1) return 1;
    for (int i = 0; i < n; i++) {
        char line[32];
        scanf("%31s", line);
        for (int j = 0; j < n; j++)
            if (line[j] != '.') { rookRow[j] = i; rookColor[j] = line[j]; }
    }
    solve(0, n - 1, 0, '?');
    for (int i = 0; i < n; i++) { board[i][n] = 0; puts(board[i]); }
    return 0;
}
