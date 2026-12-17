// 2026 ICPC Asia Shenyang Regional, Problem I "Average Game" (interactive).
// r = (n-1)/(2(k-1)) rounds. Bob wins iff all a_i are congruent modulo k^(r+1).
// For x in Z[1/k] let nu(x) be the largest e with x in k^e Z.
// Bob: always answers with indices 1..k (never touches Alice's newest number
//      except in the forced last move).
// Alice: with b_i = a_i - a_1, first makes a number whose nu is smaller than
//      that of every other number, then every move takes the number of
//      smallest nu: Bob's newest number if he used hers, otherwise her own
//      (and then she leaves Bob's newest number alone).
#include <bits/stdc++.h>
using namespace std;

static int readInt() {
    int x;
    if (scanf("%d", &x) != 1) exit(0);
    return x;
}

int main() {
    int T = readInt();
    while (T--) {
        int n = readInt(), k = readInt();
        vector<long long> b(n + 1);
        for (int i = 1; i <= n; i++) b[i] = readInt();
        for (int i = n; i >= 1; i--) b[i] -= b[1];
        long long r = (n - 1) / (2LL * (k - 1));
        int best = INT_MAX, u = -1;  // smallest nu among the nonzero b_i
        for (int i = 2; i <= n; i++) {
            if (b[i] == 0) continue;
            long long v = b[i];
            int e = 0;
            while (v % k == 0) v /= k, e++;
            if (e < best) best = e, u = i;
        }
        if (u == -1 || best >= r + 1) {
            puts("Bob");
            fflush(stdout);
            string line;
            for (int i = 1; i <= k; i++) line += to_string(i), line += i == k ? '\n' : ' ';
            for (long long j = 0; j < r; j++) {
                for (int i = 0; i < k; i++)
                    if (readInt() == -1) return 0;
                fputs(line.c_str(), stdout);
                fflush(stdout);
            }
            if (readInt() != 1) return 0;
            continue;
        }
        puts("Alice");
        // first move: index 1 and k-1 others different from u; if the sum is
        // divisible by k^(best+1), index 1 is replaced by u.
        vector<int> pick;
        long long sum = 0;
        for (int i = 2; i <= n && (int)pick.size() < k - 1; i++)
            if (i != u) pick.push_back(i), sum += b[i];
        bool divisible = true;
        for (int e = 0; e <= best && divisible; e++) {
            if (sum % k != 0) divisible = false;
            sum /= k;
        }
        pick.push_back(divisible ? u : 1);
        sort(pick.begin(), pick.end());
        for (int i = 0; i < k; i++) printf("%d%c", pick[i], i == k - 1 ? '\n' : ' ');
        fflush(stdout);
        int size = n - (k - 1);
        string prefix;
        for (int i = 1; i < k; i++) prefix += to_string(i), prefix += ' ';
        for (long long j = 1; j <= r; j++) {
            int last = 0;
            for (int i = 0; i < k; i++) {
                last = readInt();
                if (last == -1) return 0;
            }
            bool usedMine = last == size;
            size -= k - 1;
            if (j == r) break;
            printf("%s%d\n", prefix.c_str(), usedMine ? size : size - 1);
            fflush(stdout);
            size -= k - 1;
        }
        if (readInt() != 1) return 0;
    }
    return 0;
}
