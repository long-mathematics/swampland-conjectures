"""Exact exceptional-charge checks for cubic-extrema.md with SageMath."""
from math import isqrt
from sage.all import AA, QQ, QQbar, PolynomialRing

X = PolynomialRing(QQ, "X").gen()


def centered(H, u):
    a, b, c, d = H
    return (a-3*u*b+3*u**2*c-u**3*d, b-2*u*c+u**2*d, c-u*d, d)


def charge(F, H):
    a, b, c, d = H
    i, j, g, f = F
    return i*d-f*a+3*(g*b-j*c)


def check_solution(N, F, H, u, h, x, y):
    assert F[0] % 6 == H[0] % 6 == F[1] % 2 == H[1] % 2 == 0
    assert charge(F, H) == 6*N and h >= 1 and y > 0
    # Check the original one-modulus Kähler equations apart from the real-frame test.
    I = QQbar(-1).sqrt()
    z, tau = QQbar(u)+I*h, QQbar(x)+I*y
    p = F[0]-3*F[1]*z+3*F[2]*z**2-F[3]*z**3
    q = -(H[0]-3*H[1]*z+3*H[2]*z**2-H[3]*z**3)
    dp = -3*F[1]+6*F[2]*z-3*F[3]*z**2
    dq = 3*H[1]-6*H[2]*z+3*H[3]*z**2
    assert p+tau.conjugate()*q == 0
    assert (z-z.conjugate())*(dp+tau*dq) == 3*(p+tau*q)
    a, b, c, d = centered(H, u)
    G = (h**3*d, -h*c, b/h, -a/h**3)
    assert all(i == x*j+y*k for i, j, k in zip(centered(F, u), (a, b, c, d), G))


def possible(F, H):
    """Enumerate a superset of isolated solutions, including zero denominators."""
    def minor(i, j):
        return F[i]*H[j]-F[j]*H[i]

    a = minor(2, 3)
    b = minor(1, 3)-2*X*a
    p = minor(0, 1)-2*X*minor(0, 2)+X**2*(minor(0, 3)+3*minor(1, 2))
    p += -2*X**3*minor(1, 3)+X**4*a
    dp = p.derivative()
    if not b:
        return
    result = 4*b*b*p-a*dp*dp
    assert result.degree() <= 3
    for u in (result or b).roots(AA, multiplicities=False):
        if b(u):
            s = dp(u)/(2*b(u))
            if s < 1:
                continue
        else:
            if dp(u) or p(u)/a < 1:
                continue
            s = (p(u)/a).sqrt()
        assert p(u) == a*s**2 and dp(u) == 2*b(u)*s
        det = -2*b(u)*dp(u)+2*a*s*(dp.derivative()(u)+4*a*s)
        yield u, s, det != 0


def slices():
    """Cubic slices with nonzero discriminant at height greater than 13N/10."""
    found = set()
    for d in (1, 2):
        for c in range(-3*d, 3*d):
            for b in range(-2, 22, 2):
                B = b-QQ(c*c)/d
                if abs(B) >= 2:
                    continue
                for a in range(-126, 127, 6):
                    A = a-3*b*QQ(c)/d+2*QQ(c**3)/d**2
                    if abs(A*A*d*d+4*d*B**3) == 4:
                        assert d == 1
                        found.add((int(A), int(B)))
    assert found == {(0, 1), (0, -1), (2, 0), (-2, 0)}
    return sorted(found)


def bound_discriminant_four(N, ceiling):
    limit = isqrt(12*N*N)
    total = matches = 0
    for a, b in slices():
        H = (a, b, 0, 1)
        for g in range(-limit, limit+1):
            for j in range(-14*N, 14*N+1, 2):
                F = (6*N-3*g*b, j, g, 0)
                assert charge(F, H) == 6*N
                total += 1
                for u, s, simple in possible(F, H):
                    if s > 4 or 3*u**2 > 5:
                        continue
                    aa, bb, cc, _ = centered(H, u)
                    norm = aa**2+3*s*bb**2+3*s**2*cc**2+s**3
                    y2 = (6*N)**2*s**3/norm**2
                    assert y2**2 <= ceiling
                    if y2**2 == ceiling:
                        matches += 1
    assert matches
    print("N =", N, "nonzero discriminant,", total, "planes,", matches, "at maximum")


def solve_t(N, value):
    assert 0 < value < 4*N**3
    roots = (X**2*(3*N-X)-value).roots(AA, multiplicities=False)
    t, = (r for r in roots if 0 < r < 2*N)
    return t


def finite_root(N, ceiling):
    """Rational repeated finite root. Test necessary integrality and height."""
    hits = 0
    for A in range(2, 2*N, 2):
        for d in (-1, 0, 1):
            if d and A % 6:
                continue
            R = 8*QQ(N**3)/A**2-2*QQ(N*d*d)/3-2*QQ(A*d**3)/27
            end = R-8*QQ(N**3)/A**2
            for k in range(end.floor()+1, R.ceil()):
                t = solve_t(N, (R-k)*A**2/2)
                u = (d+(6*N-3*t)/A)/3
                h = (3*t*(2*N-t)).sqrt()/A
                if u*u+h*h <= h:
                    hits += 1
                    assert (t*h)**4 <= ceiling
    print("N =", N, "finite repeated root,", hits, "admissible parameter tuples")


def witnesses():
    for N in range(1, 8):
        if N <= 4:
            l = 3*N//2
            h = (AA(3*(2*N-l))/l).sqrt().sqrt()
            y = l*h
            F = (6*N-30*l, 6*l, -l, 0)
            H = (-18, 8, -3, 1)
            check_solution(N, F, H, AA(-3), h, AA(0), y)
            assert any(u == -3 and s == h*h and simple for u, s, simple in possible(F, H))
        elif N == 5:
            t = solve_t(5, 4*5**3-18)
            u = (10-t)/6
            h = (3*t*(10-t)).sqrt()/6
            y = t*h
            x = -2*t*u-6*u*u
            check_solution(5, (6, -10, 0, -1), (0, 0, 1, 0),
                           -u/(u*u+h*h), h/(u*u+h*h), x, y)
        else:
            k = 182 if N == 6 else 289
            t = solve_t(N, 4*k)
            h = (3*t*(2*N-t)).sqrt()/2
            y = t*h/4
            j = next(j for j in range(6) if ((N+j)**3-3*j*(N+j)**2-k) % 6 == 0)
            F = ((N+j)**3-3*j*(N+j)**2-k, 0, N+j, 1)
            check_solution(N, F, (6*j, 2, 0, 0), N+j-t/2, h, (t*t/4-(N+j)**2)/2, y)
        assert 10*y > 13*N
        print("Witness N =", N, "y =", y)
        if N in (1, 3):
            bound_discriminant_four(N, y**4)
        else:
            assert 2*y >= 3*N
        finite_root(N, y**4)
    h = AA(12).sqrt().sqrt()
    check_solution(2, (0, -2, 0, 1), (-6, 0, 1, 0), AA(0), h, AA(0), h**3/6)
    assert 2*h < 4
    t = solve_t(3, 4*19)
    h = (3*t*(6-t)).sqrt()/2
    assert h > 2 and t*h > 8


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    witnesses()
