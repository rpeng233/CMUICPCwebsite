// Test generator for Shenyang 2026 G "Winding Number".
//   gen <id>            writes official test <id> (03..NTESTS) to stdout, deterministically
//   gen stress <seed>   writes a random file of small cases (for cross-checking with brute.py)
//   gen perm <seed>     writes a random file of tiny cases, n <= 7, |coord| <= 5 (for brute_perm.cpp)
// Tests 01 and 02 are hand-written (01 = the sample of the statement).
// Every point set is passed through a filter that drops a candidate point
// equal to an earlier point or collinear with two earlier points.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<int, int> P;
const int LIM = 10000;

mt19937_64 rng;
ll rnd(ll l, ll r) { return l + (ll)(rng() % (unsigned long long)(r - l + 1)); }

struct Set {
    vector<P> pts;
    // try to add p; false if out of range, duplicate, or collinear with two earlier points
    bool add(P p) {
        if (abs(p.first) > LIM || abs(p.second) > LIM) return false;
        vector<P> dirs;
        dirs.reserve(pts.size());
        for (auto& q : pts) {
            int dx = q.first - p.first, dy = q.second - p.second;
            if (dx == 0 && dy == 0) return false;
            int g = __gcd(abs(dx), abs(dy));
            dx /= g; dy /= g;
            if (dx < 0 || (dx == 0 && dy < 0)) dx = -dx, dy = -dy;
            dirs.push_back({dx, dy});
        }
        sort(dirs.begin(), dirs.end());
        for (size_t i = 1; i < dirs.size(); i++)
            if (dirs[i] == dirs[i - 1]) return false;
        pts.push_back(p);
        return true;
    }
    int size() const { return pts.size(); }
};

// uniformly random in [-R, R]^2 shifted by (cx, cy)
void addRandom(Set& s, int n, int R, int cx = 0, int cy = 0) {
    int target = s.size() + n, fails = 0;
    while (s.size() < target && fails < 200000)
        if (!s.add({cx + (int)rnd(-R, R), cy + (int)rnd(-R, R)})) fails++;
}

// n points in strictly convex position (a lattice polygon with n edges, primitive edge vectors)
vector<P> convexPolygon(int n) {
    int m = n + (n & 1);  // even number of edges
    vector<P> v;
    for (int r = 1; (int)v.size() < m / 2; r++) {
        // primitive vectors in the upper half plane with max(|a|,|b|) == r
        for (int a = -r; a <= r && (int)v.size() < m / 2; a++)
            for (int b = 0; b <= r && (int)v.size() < m / 2; b++) {
                if (max(abs(a), b) != r) continue;
                if (b == 0 && a < 0) continue;
                if (__gcd(abs(a), b) != 1) continue;
                v.push_back({a, b});
            }
    }
    int h = v.size();
    for (int i = 0; i < h; i++) v.push_back({-v[i].first, -v[i].second});
    auto half = [](P p) { return (p.second > 0 || (p.second == 0 && p.first > 0)) ? 0 : 1; };
    sort(v.begin(), v.end(), [&](P a, P b) {
        if (half(a) != half(b)) return half(a) < half(b);
        return (ll)a.first * b.second - (ll)a.second * b.first > 0;
    });
    vector<P> poly;
    ll x = 0, y = 0, mnx = 0, mxx = 0, mny = 0, mxy = 0;
    for (auto& d : v) {
        poly.push_back({(int)x, (int)y});
        x += d.first; y += d.second;
        mnx = min(mnx, x); mxx = max(mxx, x); mny = min(mny, y); mxy = max(mxy, y);
    }
    int sx = (int)((mnx + mxx) / 2), sy = (int)((mny + mxy) / 2);
    for (auto& p : poly) p.first -= sx, p.second -= sy;
    if ((int)poly.size() > n) poly.pop_back();
    return poly;
}

void addConvex(Set& s, int n) {
    for (auto& p : convexPolygon(n)) s.add(p);
}

// rounded points on a circle of radius R around (cx, cy), with a phase
void addCircle(Set& s, int n, double R, double phase = 0.1, int cx = 0, int cy = 0) {
    for (int i = 0; i < n; i++) {
        double t = phase + 2 * M_PI * i / n;
        P p = {cx + (int)llround(R * cos(t)), cy + (int)llround(R * sin(t))};
        for (int tries = 0; tries < 50 && !s.add(p); tries++) {
            p.first = cx + (int)llround(R * cos(t)) + (int)rnd(-2, 2);
            p.second = cy + (int)llround(R * sin(t)) + (int)rnd(-2, 2);
        }
    }
}

// (i, i^2 mod p): no three collinear for a prime p
void addModP(Set& s, int p, int cnt, int ox, int oy) {
    for (int i = 0; i < cnt; i++) s.add({ox + i, oy + (int)((ll)i * i % p)});
}

// noisy points close to a parabola (thin, almost convex position)
void addParabola(Set& s, int n, int noise) {
    int target = s.size() + n, fails = 0;
    while (s.size() < target && fails < 200000) {
        int x = (int)rnd(-LIM, LIM);
        int y = (int)((ll)x * x / 5000) - LIM + (int)rnd(0, noise);
        if (!s.add({x, y})) fails++;
    }
}

// points close to the line y = x (a thin strip of the given width)
void addStrip(Set& s, int n, int width) {
    int target = s.size() + n, fails = 0;
    while (s.size() < target && fails < 400000) {
        int x = (int)rnd(-LIM + width, LIM - width);
        if (!s.add({x, x + (int)rnd(-width, width)})) fails++;
    }
}

void shuffleSet(Set& s) {
    for (int i = s.size() - 1; i > 0; i--) swap(s.pts[i], s.pts[rnd(0, i)]);
}

vector<Set> cases;
void emit() {
    int total = 0;
    printf("%d\n", (int)cases.size());
    for (auto& s : cases) {
        printf("%d\n", s.size());
        for (auto& p : s.pts) printf("%d %d\n", p.first, p.second);
        total += s.size();
    }
    if (cases.empty() || cases.size() > 100 || total > 2000) { fprintf(stderr, "bad test: T=%d sum=%d\n", (int)cases.size(), total); exit(1); }
    for (auto& s : cases) if (s.size() < 3) { fprintf(stderr, "bad test: n<3\n"); exit(1); }
}

Set randomSmall(int n, int R) {
    Set s;
    addRandom(s, n, R);
    while (s.size() < 3) addRandom(s, 1, R + 3);
    return s;
}

const int NTESTS = 40;

void official(int id) {
    rng.seed(20261115ULL * 1000 + id);
    Set s;
    switch (id) {
    case 3: {  // all point sets inside [0,2]^2 and [0,3]^2 flavours: tiny exhaustive-like
        for (int t = 0; t < 100; t++) cases.push_back(randomSmall((int)rnd(3, 6), (int)rnd(1, 3)));
        break; }
    case 4: {  // T = 100, n = 3..8, tiny coordinates
        for (int t = 0; t < 100; t++) cases.push_back(randomSmall((int)rnd(3, 8), (int)rnd(2, 5)));
        break; }
    case 5: {  // T = 100, n = 20 each, small coordinates (many parallel and concurrent lines)
        for (int t = 0; t < 100; t++) cases.push_back(randomSmall(20, (int)rnd(8, 30)));
        break; }
    case 6: {  // T = 100, n = 20 each, full coordinate range
        for (int t = 0; t < 100; t++) cases.push_back(randomSmall(20, LIM));
        break; }
    case 7: {  // T = 100: n = 3 triangles, including extreme corners and thin triangles
        cases.push_back(Set()); cases.back().add({-LIM, -LIM}); cases.back().add({LIM, LIM}); cases.back().add({LIM, LIM - 1});
        cases.push_back(Set()); cases.back().add({-LIM, -LIM}); cases.back().add({LIM, -LIM}); cases.back().add({-LIM, LIM});
        cases.push_back(Set()); cases.back().add({0, 0}); cases.back().add({1, 0}); cases.back().add({0, 1});
        while (cases.size() < 100) cases.push_back(randomSmall(3, (int)rnd(1, LIM)));
        break; }
    case 8: {  // mixed sizes 3..40, mixed ranges
        int sum = 0;
        while (cases.size() < 100) {
            int n = (int)rnd(3, 37); if (sum + n > 2000 - 3 * (99 - (int)cases.size())) n = 3;
            int Rs[] = {3, 6, 10, 50, 1000, LIM};
            int R = Rs[rnd(0, 5)];
            Set t = randomSmall(n, R);
            sum += t.size(); cases.push_back(t);
        }
        break; }
    case 9: addRandom(s, 2000, LIM); cases.push_back(s); break;         // max n, uniform
    case 10: addRandom(s, 1999, LIM); cases.push_back(s); break;        // odd n, uniform
    case 11: addRandom(s, 2000, 1500); cases.push_back(s); break;        // max n, dense small box
    case 12: addConvex(s, 2000); shuffleSet(s); cases.push_back(s); break;   // convex position, even n
    case 13: addConvex(s, 1999); shuffleSet(s); cases.push_back(s); break;   // convex position, odd n
    case 14: addModP(s, 1999, 1999, -1000, -1000); shuffleSet(s); cases.push_back(s); break;  // (i, i^2 mod p)
    case 15: addModP(s, 1997, 1997, -LIM, LIM - 1996); addRandom(s, 3, LIM); cases.push_back(s); break;  // mod p in a corner + 3 far points
    case 16: {  // three far clusters of equal size (centerpoint bound n/3)
        addRandom(s, 666, 900, -9000, -9000); addRandom(s, 667, 900, 9000, -9000); addRandom(s, 667, 900, 0, 9000);
        shuffleSet(s); cases.push_back(s); break; }
    case 17: {  // three far clusters of unequal size
        addRandom(s, 1000, 1200, -8700, -8700); addRandom(s, 700, 900, 9000, -9000); addRandom(s, 300, 500, 0, 9500);
        shuffleSet(s); cases.push_back(s); break; }
    case 18: {  // two far clusters
        addRandom(s, 1000, 1000, -9000, -9000); addRandom(s, 1000, 1000, 9000, 9000);
        shuffleSet(s); cases.push_back(s); break; }
    case 19: addParabola(s, 2000, 0); addParabola(s, 2000 - s.size(), 40); shuffleSet(s); cases.push_back(s); break;   // on a parabola (convex chain)
    case 20: addParabola(s, 2000, 40); shuffleSet(s); cases.push_back(s); break;  // noisy parabola
    case 21: addStrip(s, 2000, 1000); shuffleSet(s); cases.push_back(s); break;     // strip of width 2000 along y = x
    case 22: addStrip(s, 2000, 3); addRandom(s, 2000 - s.size(), LIM); shuffleSet(s); cases.push_back(s); break;  // very thin strip + filler
    case 23: {  // concentric circles (onion), 20 layers of 100
        for (int l = 0; l < 20; l++) addCircle(s, 100, 500.0 * (l + 1), 0.01 * l);
        shuffleSet(s); cases.push_back(s); break; }
    case 24: addCircle(s, 1999, 9990, 0.3); shuffleSet(s); cases.push_back(s); break;  // one big circle, odd n (answer (n-1)/2)
    case 25: addCircle(s, 2000, 9990, 0.3); shuffleSet(s); cases.push_back(s); break;  // one big circle, even n
    case 26: {  // convex polygon plus a heavy off-centre cluster (deepest region far from centroid and from the hull centre)
        addConvex(s, 600); addRandom(s, 1400, 1000, 2000, 1500);
        shuffleSet(s); cases.push_back(s); break; }
    case 27: {  // big circle plus one centre point and few inner points (deepest region is not at an input point)
        addCircle(s, 1990, 9990, 0.7); addRandom(s, 10, 50);
        shuffleSet(s); cases.push_back(s); break; }
    case 28: {  // triangle hull, everything else near one vertex
        s.add({-LIM, -LIM}); s.add({LIM, -LIM}); s.add({0, LIM}); addRandom(s, 1997, 1400, -8000, -8500);
        shuffleSet(s); cases.push_back(s); break; }
    case 29: {  // corner points and a small central cluster
        s.add({-LIM, -LIM}); s.add({LIM, -LIM}); s.add({LIM, LIM}); s.add({-LIM, LIM - 1}); addRandom(s, 1996, 1200);
        shuffleSet(s); cases.push_back(s); break; }
    case 30: {  // gaussian-like: sum of uniforms
        int fails = 0;
        while (s.size() < 2000 && fails < 100000) {
            int x = (int)((rnd(-LIM, LIM) + rnd(-LIM, LIM) + rnd(-LIM, LIM)) / 3), y = (int)((rnd(-LIM, LIM) + rnd(-LIM, LIM) + rnd(-LIM, LIM)) / 3);
            if (!s.add({x, y})) fails++;
        }
        cases.push_back(s); break; }
    case 31: {  // two cases of 1000: convex + uniform
        Set a, b; addConvex(a, 1000); shuffleSet(a); addRandom(b, 1000, LIM);
        cases.push_back(a); cases.push_back(b); break; }
    case 32: {  // 10 cases of 200: assorted structures
        for (int t = 0; t < 10; t++) {
            Set a;
            switch (t) {
            case 0: addConvex(a, 200); break;
            case 1: addCircle(a, 199, 9000, 0.2); addRandom(a, 1, 10); break;
            case 2: addModP(a, 199, 199, 0, 0); addRandom(a, 1, 500); break;
            case 3: addRandom(a, 200, 40); break;
            case 4: addParabola(a, 200, 5); break;
            case 5: addStrip(a, 200, 10); break;
            case 6: addRandom(a, 67, 100, -9000, -9000); addRandom(a, 67, 100, 9000, -9000); addRandom(a, 66, 100, 0, 9000); break;
            case 7: addCircle(a, 100, 9000, 0.0); addCircle(a, 100, 4500, 0.5); break;
            case 8: addRandom(a, 200, LIM); break;
            default: addCircle(a, 5, 9000, 0.4); addRandom(a, 195, 30, 100, 100); break;
            }
            while (a.size() < 200) addRandom(a, 1, LIM);
            shuffleSet(a); cases.push_back(a);
        }
        break; }
    case 33: {  // 40 cases of 50: small boxes (heavy degeneracy: parallel lines, concurrency)
        for (int t = 0; t < 40; t++) { Set a; addRandom(a, 50, 25 + t); while (a.size() < 50) addRandom(a, 1, 200); cases.push_back(a); }
        break; }
    case 34: {  // 5 mod-p sets, p = 397 or 401 (dense grids)
        int ps[] = {397, 397, 401, 401, 401};
        for (int t = 0; t < 5; t++) { Set a; addModP(a, ps[t], t < 2 ? 397 : 401, -200 + 50 * t, -200); shuffleSet(a); cases.push_back(a); }
        break; }
    case 35: {  // regular-like polygons with n = 3..62 (answers floor((n-1)/2), both parities)
        for (int n = 3; n <= 62; n++) { Set a; addCircle(a, n, 9999, 0.05 * n); while (a.size() < n) addRandom(a, 1, 100); cases.push_back(a); }
        break; }
    case 36: {  // star: large circle of 3 points + cluster, n = 2000 (answer close to n/2)
        addCircle(s, 3, 9990, 1.0); addRandom(s, 1997, 5000);
        shuffleSet(s); cases.push_back(s); break; }
    case 37: {  // four clusters at the corners
        addRandom(s, 500, 600, -9400, -9400); addRandom(s, 500, 600, 9400, -9400); addRandom(s, 500, 600, 9400, 9400); addRandom(s, 500, 600, -9400, 9400);
        shuffleSet(s); cases.push_back(s); break; }
    case 38: {  // five clusters on a pentagon, unequal sizes
        int sz[] = {700, 500, 400, 250, 150};
        for (int c = 0; c < 5; c++) addRandom(s, sz[c], 150 + sz[c], (int)(9000 * cos(1.2566 * c + 0.3)), (int)(9000 * sin(1.2566 * c + 0.3)));
        shuffleSet(s); cases.push_back(s); break; }
    case 39: {  // half convex polygon (a convex chain of 1000) + 1000 uniform
        vector<P> poly = convexPolygon(2000);
        for (int i = 0; i < 1000; i++) s.add(poly[i]);
        addRandom(s, 2000 - s.size(), LIM); shuffleSet(s); cases.push_back(s); break; }
    case 40: {  // max n in the extreme box corners region: coordinates use the full range, x sorted
        addRandom(s, 2000, LIM); sort(s.pts.begin(), s.pts.end()); cases.push_back(s); break; }
    default: fprintf(stderr, "no such test\n"); exit(1);
    }
    // single-set tests: top up with uniform points if the filter dropped some
    if (id >= 9 && id <= 30 && id != 10 && id != 13 && id != 14 && id != 24) { int before = s.size(); addRandom(cases[0], 2000 - before, LIM); if (before < 2000) fprintf(stderr, "test %d: topped up %d points\n", id, 2000 - before); }
    if (id >= 36 && id <= 40) { int before = cases[0].size(); addRandom(cases[0], 2000 - before, LIM); if (before < 2000) fprintf(stderr, "test %d: topped up %d points\n", id, 2000 - before); }
    emit();
}

int main(int argc, char** argv) {
    if (argc >= 3 && string(argv[1]) == "stress") {
        rng.seed(atoll(argv[2]) * 7919 + 13);
        int T = (int)rnd(1, 30);
        for (int t = 0; t < T; t++) {
            int Rs[] = {1, 2, 3, 4, 6, 10, 30, 1000, LIM};
            int R = Rs[rnd(0, 8)];
            int n = (int)rnd(3, 14);
            int kind = (int)rnd(0, 9);
            Set a;
            if (kind == 0) addCircle(a, n, max(R, 5), 0.1 * rnd(0, 60));
            else if (kind == 1 && n >= 4) addConvex(a, n);
            else if (kind == 2) { addModP(a, 13, min(n, 13), 0, 0); }
            else addRandom(a, n, R);
            while (a.size() < 3) addRandom(a, 1, R + 3);
            shuffleSet(a);
            cases.push_back(a);
        }
        emit();
        return 0;
    }
    if (argc >= 3 && string(argv[1]) == "perm") {
        rng.seed(atoll(argv[2]) * 104729 + 7);
        int T = 20;
        for (int t = 0; t < T; t++) cases.push_back(randomSmall((int)rnd(3, 7), (int)rnd(1, 5)));
        emit();
        return 0;
    }
    if (argc < 2) { fprintf(stderr, "usage: gen <id 3..%d> | gen stress <seed> | gen perm <seed>\n", NTESTS); return 1; }
    official(atoi(argv[1]));
    return 0;
}
