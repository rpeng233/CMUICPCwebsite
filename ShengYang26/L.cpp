// Problem L. Picky Editor I  (2026 ICPC Asia Shenyang Regional)
// A palindrome of length >= 2 has a palindrome of length 2 or 3 at its centre,
// so an append is rejected iff the letter equals one of the last two kept
// letters.  The string is kept as a stack; O(n) time and memory.
#include <bits/stdc++.h>
using namespace std;

int main() {
    size_t cap = 1 << 16, len = 0;
    char *in = (char *)malloc(cap);
    for (;;) {
        size_t got = fread(in + len, 1, cap - len, stdin);
        len += got;
        if (got == 0) break;
        if (len == cap) in = (char *)realloc(in, cap *= 2);
    }
    size_t pos = 0;
    auto skip = [&]() {
        while (pos < len && (in[pos] == ' ' || in[pos] == '\n' || in[pos] == '\r' || in[pos] == '\t')) pos++;
    };
    skip();
    long long t = 0;
    while (pos < len && in[pos] >= '0' && in[pos] <= '9') t = t * 10 + (in[pos++] - '0');
    // every operation writes at most one character, every test one newline or "-\n"
    char *out = (char *)malloc(len + 2 * (size_t)t + 16);
    size_t o = 0;
    while (t--) {
        skip();
        size_t base = o;
        while (pos < len) {
            char c = in[pos];
            if (c == '-') {
                if (o > base) o--;
            } else if (c >= 'a' && c <= 'z') {
                if (!((o > base && out[o - 1] == c) || (o > base + 1 && out[o - 2] == c))) out[o++] = c;
            } else {
                break;
            }
            pos++;
        }
        if (o == base) out[o++] = '-';
        out[o++] = '\n';
    }
    fwrite(out, 1, o, stdout);
    return 0;
}
