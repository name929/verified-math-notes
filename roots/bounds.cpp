// For each reversal class, count sign changes on the two open intervals.
// Coefficients of input vectors are in ascending order. The two signs
// differ by a common factor (-1)^(N-1) in the reversed orientation.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <limits>
static_assert(std::numeric_limits<int>::digits >= 31, "32-bit int required");

int binom[13][13];

template<int N> void check(int goal) {
    int a[N];
    std::int64_t hist[N] = {};
    for (int first = 2; first <= N; ++first) {
        for (int last = 1; last < first; ++last) {
            a[0] = first;
            a[N-1] = last;
            int k = 1;
            for (int j = 1; j <= N; ++j)
                if (j != first && j != last) a[k++] = j;
            do {
                int s1 = 0, s2 = 0, v = 0, m = 0;
                for (int j = 0; j < N; ++j) {
                    int u = 0, w = 0;
                    for (int i = j; i < N; ++i) {
                        int h = (i % 2 == 0 ? 1 : -1) * binom[i][j];
                        u += a[i] * h;
                        w += a[N-1-i] * h;
                    }
                    if (u) {
                        v += (s1*u < 0);
                        s1 = (u > 0 ? 1 : -1);
                    } else if (!s1) ++m;
                    if (w) {
                        v += (s2*w < 0);
                        s2 = (w > 0 ? 1 : -1);
                    }
                }
                assert(v+m < N);
                ++hist[v+m];
                if (v+m >= goal) {
                    for (int x : a) std::putchar('a'+x-1);
                    std::putchar('\n');
                }
            } while (std::next_permutation(a+1, a+N-1));
        }
    }
    for (int i=0; i<N; ++i)
        if (hist[i]) std::fprintf(stderr,"%d %d %lld\n",N,i,(long long)hist[i]);
}
int main() {
    for (int i = 0; i <= 12; ++i)
        for (int j = 0; j <= i; ++j)
            binom[i][j] = (j==0 || j==i) ? 1 : binom[i-1][j]+binom[i-1][j-1];
    check<11>(4);
    check<12>(5);
}
