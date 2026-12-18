// Checker for Problem B "Oddly Covered".
// Usage: ./checker <input> <contestant output> <answer file>
// Exit code 0 = accepted, 1 = wrong answer (reason on stderr).
// Only the first number k of the answer file is used (the optimal k).
#include <bits/stdc++.h>
using namespace std;

[[noreturn]] static void wa(const string& msg) {
    fprintf(stderr, "wrong answer: %s\n", msg.c_str());
    exit(1);
}

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage: checker in out ans\n"); return 2; }
    FILE* fin = fopen(argv[1], "r");
    FILE* fout = fopen(argv[2], "r");
    FILE* fans = fopen(argv[3], "r");
    if (!fin || !fout || !fans) { fprintf(stderr, "cannot open files\n"); return 2; }
    int n;
    if (fscanf(fin, "%d", &n) != 1) return 2;
    vector<vector<int>> adj(n + 1);
    vector<pair<int, int>> edges(n - 1);
    for (auto& e : edges) {
        if (fscanf(fin, "%d %d", &e.first, &e.second) != 2) return 2;
        adj[e.first].push_back(e.second);
        adj[e.second].push_back(e.first);
    }
    // root the tree at 1
    vector<int> par(n + 1, 0), order;
    order.push_back(1);
    for (int i = 0; i < (int)order.size(); i++) {
        int u = order[i];
        for (int v : adj[u]) if (v != par[u]) { par[v] = u; order.push_back(v); }
    }
    long long kAns, k;
    if (fscanf(fans, "%lld", &kAns) != 1) return 2;
    if (fscanf(fout, "%lld", &k) != 1) wa("cannot read k");
    if (k != kAns) wa("k = " + to_string(k) + ", optimal is " + to_string(kAns));
    vector<int> stamp(n + 1, 0);
    vector<char> covered(n + 1, 0); // covered[v]: edge (v, par[v])
    vector<char> x(n + 1), y(n + 1);
    long long total = 0;
    for (int i = 1; i <= k; i++) {
        long long c;
        if (fscanf(fout, "%lld", &c) != 1) wa("cannot read c_i");
        if (c < 1 || c > n) wa("c_i out of range");
        total += c;
        if (total > 2000000) wa("sum of c_i exceeds 2e6");
        vector<int> s(c);
        for (auto& v : s) {
            long long t;
            if (fscanf(fout, "%lld", &t) != 1) wa("unexpected end of output");
            if (t < 1 || t > n) wa("vertex out of range");
            if (stamp[t] == i) wa("repeated vertex in a set");
            stamp[t] = i;
            v = (int)t;
        }
        // connected: exactly one vertex of the set has its parent outside it
        int tops = 0;
        for (int v : s) if (par[v] == 0 || stamp[par[v]] != i) tops++;
        if (tops != 1) wa("set " + to_string(i) + " is not connected");
        // parity of the number of independent sets, bottom-up in BFS order
        for (int v : s) { x[v] = 1; y[v] = 1; }
        int top = 0;
        for (int j = n - 1; j >= 0; j--) {
            int v = order[j];
            if (stamp[v] != i) continue;
            int u = par[v];
            if (u == 0 || stamp[u] != i) { top = v; continue; }
            x[u] &= x[v] ^ y[v];
            y[u] &= x[v];
            covered[v] = 1;
        }
        if (!(x[top] ^ y[top])) wa("set " + to_string(i) + " has an even number of independent sets");
    }
    for (int v = 2; v <= n; v++)
        if (!covered[v]) wa("edge " + to_string(v) + "-" + to_string(par[v]) + " is not covered");
    char extra[8];
    if (fscanf(fout, "%1s", extra) == 1) wa("trailing output");
    fprintf(stderr, "ok k = %lld, sum of c_i = %lld\n", k, total);
    return 0;
}
