"""Symbolic variations and exponent checks for the finite magnetostatic segment."""
import sympy as S


def collar():
    # Compare the scalar curvature with the foliation identity directly.
    s, x, y = c = S.symbols("s x phi", real=True)
    n, a, b = (S.Function(name, positive=True)(s, x) for name in ("N", "a", "b"))
    g = [n*n, a*a, b*b]
    I = range(3)
    gam = {}
    for i in I:
        for j in I:
            for k in I:
                gam[i, j, k] = S.simplify(
                    (int(i == j)*S.diff(g[i], c[k]) + int(i == k)*S.diff(g[i], c[j])
                     -int(j == k)*S.diff(g[j], c[i]))/(2*g[i]))
    ric = 0
    for i in I:
        for k in I:
            ric += (S.diff(gam[k, i, i], c[k])-S.diff(gam[k, i, k], c[i])
                    + sum(gam[k, i, i]*gam[l, k, l]-gam[k, i, l]*gam[l, i, k]
                          for l in I))/g[i]
    A, B = S.diff(a, s)/a, S.diff(b, s)/b
    H = A+B
    K = -S.diff(S.diff(b, x)/a, x)/(a*b)
    lap = S.diff((b/a)*S.diff(n, x), x)/(a*b)
    expected = 2*K-(H**2+A*A+B*B+2*S.diff(H, s))/n**2 \
               +2*H*S.diff(n, s)/n**3-2*lap/n
    assert S.simplify(ric-expected) == 0
    print("Direct scalar curvature agrees with the collar equation.")


def matching():
    H, dH, J, K, alpha, beta, w, dw, lap = S.symbols("H dH J K alpha beta w dw lap")
    def residual(N, dN, H, dH, J, K, alpha, beta, lap):
        return (H*dN - N**2*lap - N*(H**2+J+2*dH+2*alpha)/2
                + N**3*(K-beta))
    Q = residual(H*w, dH*w+H*dw, H, dH, J, K, alpha, beta, lap)/H**2
    assert S.cancel(Q-dw+w*w*lap+w*(H*H+J+2*alpha)/(2*H)-H*w**3*(K-beta)) == 0
    s, u, du = S.symbols("s u du")
    Q = residual(S.exp(s)*u, S.exp(s)*(u+du), 2, 0, 2, S.exp(-2*s)*K,
                 S.exp(-2*s)*alpha, S.exp(-4*s)*beta, S.exp(-s)*lap) / S.exp(s)
    assert S.simplify(Q-2*du+u*u*lap+u*(1+S.exp(-2*s)*alpha)
                      -u**3*(K-S.exp(-2*s)*beta)) == 0
    print("Mean-curvature normalization and homothetic flow verified.")


def exponents():
    k = S.symbols("k", positive=True)
    A, B = k*(1-k), 1-k
    assert S.expand(A+B+k**2-1) == 0
    assert S.expand(k**2-1-(1-A)-(-2+k)) == 0
    assert S.expand(1+k*k-2*k-B**2) == 0
    assert S.expand((1-A)-B-k*k) == 0
    # A meridian of radius R^a at fixed optical speed, 0<a<1.
    a = S.symbols("a", positive=True)
    assert S.expand(B**2-a*(1-2*k)-((1-a)*(1-2*k)+k**2)) == 0
    for N in range(1, 41):
        # Half-period neutral centers occur at j+1/2, j=-N,...,N-1.
        neutral = [S.Rational(2*j+1, 2) for j in range(-N, N)]
        pairs = [neutral[2*i:2*i+2] for i in range(N)]
        assert all(sum(p) % 2 == 0 and p[1]-p[0] == 1 for p in pairs)
        assert 2*(2*N+1)+len(neutral) == 2*(3*N+1)
    print("Optical, mass and return-field exponents and handle pairings checked.")


if __name__ == "__main__":
    collar()
    matching()
    exponents()
