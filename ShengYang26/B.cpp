// Shenyang 2026, Problem B "Oddly Covered".
// State of a vertex in a rooted subgraph: (x, y) = parities of the numbers of
// independent sets of its subtree without / with the vertex, stored as 2x+y.
// If the whole tree has an odd number of independent sets, the answer is 1.
// Otherwise two subgraphs suffice: both hold every non-leaf, the leaves are
// split so that no vertex ever gets state (0,0) in either subgraph.
#include <bits/stdc++.h>
using namespace std;


int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<int> eu(n - 1), ev(n - 1), deg(n + 1, 0), start(n + 2, 0), adj(2 * (n - 1));
    for (int i = 0; i < n - 1; i++) {
        if (scanf("%d %d", &eu[i], &ev[i]) != 2) return 0;
        deg[eu[i]]++; deg[ev[i]]++;
    }
    for (int v = 1; v <= n; v++) start[v + 1] = start[v] + deg[v];
    {
        vector<int> pos(start.begin(), start.end());
        for (int i = 0; i < n - 1; i++) {
            adj[pos[eu[i]]++] = ev[i];
            adj[pos[ev[i]]++] = eu[i];
        }
    }
    int root = 1;
    while (deg[root] != 1) root++;
    vector<int> order, par(n + 1, 0);
    order.reserve(n);
    order.push_back(root);
    for (int i = 0; i < n; i++) {
        int u = order[i];
        for (int j = start[u]; j < start[u + 1]; j++) {
            int v = adj[j];
            if (v != par[u]) { par[v] = u; order.push_back(v); }
        }
    }
    string out;
    // parity of the number of independent sets of the whole tree
    {
        vector<char> x(n + 1, 1), y(n + 1, 1);
        for (int i = n - 1; i >= 1; i--) {
            int v = order[i], u = par[v];
            x[u] &= x[v] ^ y[v];
            y[u] &= x[v];
        }
        if (x[root] ^ y[root]) {
            out += "1\n" + to_string(n);
            for (int v = 1; v <= n; v++) { out += ' '; out += to_string(v); }
            out += '\n';
            fputs(out.c_str(), stdout);
            return 0;
        }
    }
    // Two subgraphs, 0 and 1.  In the frame of a vertex u: seen[c][u] is a
    // bitmask of the child states of u in subgraph c (bit 1: some child is
    // (0,1), bit 2: some child is (1,1)); flip[v] says that the two subgraphs
    // are exchanged inside the subtree of v relative to the frame of par[v].
    vector<char> seen0(n + 1, 0), seen1(n + 1, 0), flip(n + 1, 0);
    int rootState0 = 0, rootState1 = 0;
    for (int i = n - 1; i >= 1; i--) {
        int v = order[i], u = par[v];
        int s0, s1;
        if (deg[v] == 1) {
            s0 = 3; s1 = 2; // leaf: present in subgraph 0, absent from subgraph 1
        } else {
            // state of v from its children: x = no child (1,1), y = no child (0,1)
            s0 = ((seen0[v] & 2) ? 0 : 2) | ((seen0[v] & 1) ? 0 : 1);
            s1 = ((seen1[v] & 2) ? 0 : 2) | ((seen1[v] & 1) ? 0 : 1);
        }
        // (0,1) goes to subgraph 0 of the parent, (1,1) to subgraph 1
        if (s0 == 3 || s1 == 1) { flip[v] = 1; swap(s0, s1); }
        if (u == root) { rootState0 = s0; rootState1 = s1; }
        if (s0 == 1) seen0[u] |= 1;
        if (s0 == 3) seen0[u] |= 2;
        if (s1 == 1) seen1[u] |= 1;
        if (s1 == 3) seen1[u] |= 2;
    }
    vector<int> part[2];
    part[0].reserve(n); part[1].reserve(n);
    // the root is a leaf; it stays out of a subgraph in which its only
    // neighbour has state (1,0)
    if (rootState0 != 2) part[0].push_back(root);
    if (rootState1 != 2) part[1].push_back(root);
    for (int i = 1; i < n; i++) {
        int v = order[i];
        flip[v] ^= flip[par[v]];
        if (deg[v] == 1) part[(int)flip[v]].push_back(v);
        else { part[0].push_back(v); part[1].push_back(v); }
    }
    out += "2\n";
    for (int c = 0; c < 2; c++) {
        out += to_string(part[c].size());
        for (int v : part[c]) { out += ' '; out += to_string(v); }
        out += '\n';
    }
    fputs(out.c_str(), stdout);
    return 0;
}
