// Certified finite sum for the distinct period-pair constant. See period-mass.md.
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
using std::gcd;
using std::vector;
using Int = std::int64_t;
using Wide = __int128;
constexpr Int scale = 1000000000000000LL;

int units(int D) {
    return D == 3 ? 3 : D == 4 ? 2 : 1;
}

int phi(int n) {
    int r = n;
    for (int p = 2; p*p <= n; ++p) {
        if (n % p) continue;
        r -= r/p;
        do { n /= p; } while (n % p == 0);
    }
    if (n > 1) r -= r/n;
    return r;
}

int main(int argc, char** argv) {
#ifdef NDEBUG
#error Assertions must be enabled
#endif
    assert(argc == 3);
    int T = std::atoi(argv[1]), P = std::atoi(argv[2]);
    assert(10 <= T && T <= 1000000 && 3 <= P && P <= 30000);
    int n = 3*T;
    vector<int> h(n+1), conductor(n+1, 1), indices;
    vector<Int> H(n+1), K(n+1, scale);
    Int total = 0;

    // Visit all primitive reduced forms to discriminant magnitude 3*T.
    // The signs of B agree on the boundary and are distinct in the interior.
    vector<vector<int>> coprime(1);
    for (int a = 1; a*a <= T; ++a) {
        vector<int> row(a);
        for (int i = 0; i < a; ++i) row[i] = (gcd(a, i) == 1);
        coprime.push_back(row);
        for (int b = 0; b <= a; ++b) {
            int g = gcd(a, b);
            int end = (n+b*b)/(4*a);
            Int term = scale/(a*a);
            int signs = (b == 0 || b == a) ? 1 : 2;
            for (int c = a, D = 4*a*a-b*b; c <= end; ++c, D += 4*a) {
                if (g > 1 && !coprime[g][c % g]) continue;
                int copies = c == a ? 1 : signs;
                assert(H[D] < 9000*scale);
                h[D] += copies;
                H[D] += copies*term;
            }
        }
    }

    // Largest k with D/k^2 a discriminant magnitude.
    for (int k = 2; 3*k*k <= n; ++k)
        for (int d = 3; k*k*d <= n; d += (d % 4 == 3 ? 1 : 3))
            conductor[k*k*d] = k;
    for (int D = 3; D <= n; ++D) if (h[D] && D/gcd(D, 3) <= T) {
        indices.push_back(D);
        total += h[D];
    }

    // Euler factors for the multiplier order of the congruence lattice.
    int primes = 0;
    for (int p = 2; p <= P; ++p) {
        bool prime = true;
        for (int j = 2; j*j <= p; ++j) if (p % j == 0) {
            prime = false;
            break;
        }
        if (!prime) continue;
        ++primes;
        int mod = p == 2 ? 8 : p;
        vector<int> chi(mod, -1);
        if (p == 2) chi = {0, 1, 0, -1, 0, -1, 0, 1};
        else {
            chi[0] = 0;
            for (int j = 1; j <= p/2; ++j) chi[mod-j*j%mod] = 1;
        }
        Int pp = Int(p)*p;
        for (int D : indices) {
            int M = conductor[D] % 3 == 0 ? D/9 : D;
            K[D] -= chi[M % mod]*(K[D]/pp);
        }
    }

    Wide rawLo = 0, rawHi = 0, lo = 0, hi = 0, hLo = 0, hHi = 0;
    Wide tLo = 0, tHi = 0;
    for (int D : indices) {
        int delta = D/(conductor[D]*conductor[D]);
        int f = conductor[D]/gcd(conductor[D], 3);
        int t = D/gcd(D, 3);
        Wide a = 0, b = 0, u = 0, v = 0;
        for (int m = 1; m <= f; ++m) if (f % m == 0) {
            int E = delta*(f/m)*(f/m);
            assert(h[E] > 0);
            Int den = Int(m)*m*m*units(E);
            // For H_* / pi^2 replace each 1/a^2 by 1/(w_b^2 E).
            Wide y = Wide(phi(m))*h[E]*scale;
            Wide z = Wide(den)*E*units(D)*units(D);
            u += y/z;
            v += (y+z-1)/z;
            Wide x = Wide(phi(m))*H[E];
            a += x/den;
            b += (x+Wide(phi(m))*h[E]+den-1)/den;
        }
        assert(0 < a && a <= b && b < 100*scale);
        assert(0 < u && u <= v && v < 100*scale);
        assert(2*primes < K[D] && K[D] < 2*scale && h[D] < 10000);
        Wide den = Wide(2)*t*t*scale;
        lo += h[D]*a*(K[D]-2*primes)/den;
        hi += (h[D]*b*(K[D]+2*primes)+den-1)/den;
        hLo += h[D]*u*(K[D]-2*primes)/den;
        hHi += (h[D]*v*(K[D]+2*primes)+den-1)/den;
        if (conductor[D] == 1) {
            Wide divisor = Wide(2)*units(D)*t*t;
            tLo += Wide(h[D])*(K[D]-2*primes)/divisor;
            tHi += (Wide(h[D])*(K[D]+2*primes)+divisor-1)/divisor;
        }
        rawLo += Wide(scale)*h[D]/(Int(t)*t);
        rawHi += (Wide(scale)*h[D]+Int(t)*t-1)/(Int(t)*t);
    }
    assert(0 < rawLo && rawLo <= rawHi && rawHi < 5*scale);
    assert(0 < lo && lo <= hi && hi < 5*scale);
    assert(0 < hLo && hLo <= hHi && hHi < 5*scale);
    assert(0 < tLo && tLo <= tHi && tHi < 5*scale);
    std::printf("%d %d %d %lld %lld %lld %lld %lld %lld %lld %lld %lld %lld\n", T, P, primes,
                (long long)total, (long long)scale, (long long)rawLo, (long long)rawHi,
                (long long)lo, (long long)hi, (long long)hLo, (long long)hHi,
                (long long)tLo, (long long)tHi);
}
