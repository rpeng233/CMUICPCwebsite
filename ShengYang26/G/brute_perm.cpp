// Definition-level brute force for Shenyang 2026 G, for n <= 8 and small
// coordinates (|x|,|y| <= 10): tries every permutation p and evaluates the
// winding number w_p(Q) at one point Q inside every sector at every vertex of
// the arrangement of the lines through two input points (every face of every
// curve C_p contains such a sector).  Uses no depth / halfplane reasoning.
#include <bits/stdc++.h>
using namespace std;
int main() {
    int T; scanf("%d", &T);
    while (T--) {
        int n; scanf("%d", &n);
        vector<double> x(n), y(n);
        for (int i = 0; i < n; i++) scanf("%lf %lf", &x[i], &y[i]);
        if (n > 8) { puts("-1"); continue; }
        struct L { double a, b, c, dx, dy; };  // a x + b y = c
        vector<L> ls;
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
            double dx = x[j] - x[i], dy = y[j] - y[i];
            ls.push_back({-dy, dx, -dy * x[i] + dx * y[i], dx, dy});
        }
        vector<pair<double, double>> V;
        for (size_t i = 0; i < ls.size(); i++) for (size_t j = i + 1; j < ls.size(); j++) {
            double D = ls[i].a * ls[j].b - ls[i].b * ls[j].a;
            if (fabs(D) < 1e-9) continue;
            double X = (ls[i].c * ls[j].b - ls[i].b * ls[j].c) / D, Y = (ls[i].a * ls[j].c - ls[i].c * ls[j].a) / D;
            bool dup = false;
            for (auto& v : V) if (fabs(v.first - X) < 1e-7 && fabs(v.second - Y) < 1e-7) { dup = true; break; }
            if (!dup) V.push_back({X, Y});
        }
        vector<pair<double, double>> Q;
        const double eps = 1e-5;
        for (auto& v : V) {
            vector<double> ang;
            for (auto& l : ls) if (fabs(l.a * v.first + l.b * v.second - l.c) < 1e-7) {
                double t = atan2(l.dy, l.dx);
                ang.push_back(t); ang.push_back(t + (t <= 0 ? M_PI : -M_PI));
            }
            sort(ang.begin(), ang.end());
            for (size_t i = 0; i < ang.size(); i++) {
                double t1 = ang[i], t2 = (i + 1 < ang.size()) ? ang[i + 1] : ang[0] + 2 * M_PI;
                double t = (t1 + t2) / 2;
                Q.push_back({v.first + eps * cos(t), v.second + eps * sin(t)});
            }
        }
        // c[q][i][j]: signed crossing of the ray from Q in direction +x by the segment P_i -> P_j
        int m = Q.size();
        vector<array<array<signed char, 8>, 8>> c(m);
        for (int q = 0; q < m; q++) for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
            c[q][i][j] = 0;
            if (i == j) continue;
            double qx = Q[q].first, qy = Q[q].second;
            if ((y[i] > qy) == (y[j] > qy)) continue;
            double xi = x[i] + (qy - y[i]) * (x[j] - x[i]) / (y[j] - y[i]);
            if (xi > qx) c[q][i][j] = (y[j] > y[i]) ? 1 : -1;
        }
        vector<int> p(n); iota(p.begin(), p.end(), 0);
        int best = -100;
        do {
            for (int q = 0; q < m; q++) {
                int w = 0;
                for (int i = 0; i < n; i++) w += c[q][p[i]][p[(i + 1) % n]];
                best = max(best, w);
            }
        } while (next_permutation(p.begin() + 1, p.end()));
        printf("%d\n", best);
    }
}
