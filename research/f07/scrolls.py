"""Check the coordinate identities in ten.md over the rationals and Q(w)."""
from itertools import combinations
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def red(x):
    # Last variable w. Replace w^3 by 1 and w^2 by -1-w.
    h = {}
    for z, a in x.items():
        for t, v in enumerate([(1, 0), (0, 1), (-1, -1)][z[-1] % 3]):
            key = z[:-1]+(t,)
            h[key] = h.get(key, 0)+v*a
    return x.ring.from_dict(h)


def factor(x, y, z, U, H, w):
    return (2+w)/9*((x+y+z)*(3*U**2+H)+3*w*U*(x*y+y*z+z*x)
                    +w**2*(x**2*y+y**2*z+z**2*x)-3*x*y*z
                    -3*(2*w+1)*U**3-3*w*U*H)


def check_forms():
    _, X, Y, Z, q, k, l, w = ring("X,Y,Z,q,k,l,w", QQ)
    U, g = X+w**2*Y+w*Z, 1+q+q*q
    P, Q, R = [U-(1-q)*x for x in (X, w**2*Y, w*Z)]
    assert not red(g*U**3-3*P*Q*R-(1-q)**2*(X**3+Y**3+Z**3-3*q*X*Y*Z))
    D, E = X+q*Y+Z, Y+q*X+Z
    L, N = X+w*Y+w*Z, X+w*Y+w**2*q*Z
    A = D*((Y+w**2*q*X+w*Z)*(Y+w*q*X+w**2*Z)
           - (1-q**3)*(3*k*X**2+3*k**2*X*E+k**3*E**2))
    B = (X+w*q*Y+w**2*Z)*((X+w**2*q*Y+w*Z)*E
           + (w*q**2+q-w-1)*(3*l*L**2+9*l**2*L*N+9*l**3*N**2))
    a = -3*k*g*(1+(1+2*q)*k+g*k**2)
    b = -3*l*g*(2+w+3*l*(3+2*w+w*q)+9*l**2*(1+w+w*q))
    j, t = q-w, q-w**2
    C, F, G, I = 1+j*k, 1+t*k, l+QQ(1, 3), j*l-(2*w+1)/3
    tri_A = [(w*C, k*j), ((w-1)*k, F), ((2*w+1)*F, t*C)]
    tri_B = [((w-1)*G, l*t), ((2*w+1)*l, I), (w*I, G*j)]
    for tri, vs, z, target in [(tri_A, (P, Q, R), a, A), (tri_B, (Q, P, R), b, B)]:
        (x, d), (y, e), (v, f) = tri
        den = red(d*e*f)
        assert not red(x*y*v*g-3*den)
        M = [red(x*e*f*vs[0]), red(y*d*f*vs[1]), red(v*d*e*vs[2])]
        # Reduce before taking products to keep polynomial degrees small.
        xx, yy, zz = M
        W = red(den*U)
        m = red(xx+yy+zz)
        n = red(xx+w*yy+w**2*zz)
        r = red(xx+w**2*yy+w*zz)
        X0 = red((1-w)*W/3+(2+w)*m/9)
        val = red(-n**3/27 + X0*(red(n*r)/3 + red(X0*(3*W-m))))
        assert not red(red(z*g*val)-red((1-q)**2*red(den**3)*target))
    print("Both cubic specializations verified.", flush=True)


def check_scroll():
    _, x, y, z, U, H, s, v, r, w = ring("x,y,z,U,H,s,v,r,w", QQ)

    def pair(X, Y, Z, T, H, w=w):
        m = w-1
        return (-Y**3+X*Y*Z+X**2*T+X*H,
                -Z**3/27+m*T*(Y*Z-w*X*T-(m+2)*H)/9)

    L, M, N = (x+y+z)/3, (x+w*y+w**2*z)/3, (x+w**2*y+w*z)/3
    a, b = (1-w)/3, (2+w)/3
    X, Y, Z, T = a*U+b*L, M, 3*N, 3*(U-L)
    f, g = pair(X, Y, Z, T, H)
    assert not red(f-factor(x, y, z, U, H, w))
    assert not red(f+g-(U**3+U*H-x*y*z))
    f1, g1 = pair(b*T/3, Z/3, 3*w*Y, 3*(2+w)*X, H, w**2)
    assert not red(f1-g) and not red(g1-f)
    c = 2+w
    pt = [x, r*x+s, c*r**2*x+3*r*s+v, -(1+w)*r**3*x-c*r**2*s-r*v]
    f2, g2 = pair(*pt, -s*v)
    assert not red(f2+s**3) and not red(g2+v**3/27)
    rows = [[u.diff(h) for h in (x, s, v)] for u in pt] + [[0, 1, 0], [0, 0, 1]]
    for i, j, k in combinations(range(6), 3):
        (a, b, c), (d, e, f), (g, h, t) = [rows[z] for z in (i, j, k)]
        det = red(a*(e*t-h*f)-b*(d*t-f*g)+c*(d*h-e*g))
        assert all(z[7] <= 3 for z in det)
    print("Normal forms, plane formulas and Pluecker degree checked.", flush=True)



def check_quadratic():
    # Scale the matrix by C. The xz term in the quadratic polynomial
    # gives half its coefficient in the matrix.
    F, r, t, m, d, e, R, T = ring("r,t,m,d,e,R,T", QQ)
    D = 1-r**2-t**2-m**2+2*r*t*m
    C = d**2+e**2+2*d*e*(m-2*r*t)
    u, v = m*C+2*d*e*D, (2*r*t-m)*C
    A = [[C, r*C, u, t*C], [r*C, C, t*C, v],
         [u, t*C, C, r*C], [t*C, v, r*C, C]]

    def det(M):
        if not M:
            return F.one
        return sum((-1)**i*x*det([z[:i]+z[i+1:] for z in M[1:]])
                   for i, x in enumerate(M[0]))

    J = [[(-1)**(i+j)*det([z[:i]+z[i+1:] for z in A[:j]+A[j+1:]])
          for j in range(4)] for i in range(4)]

    def value(cols):
        return sum(x*y*c for x, row in zip(cols, J) for y, c in zip(cols, row))

    S = [0, e, 0, d]
    assert D*value(S) == det(A)
    for L, scale, rel in [([e*R, -e, d*R, -d], R**2-1, R**2+2*r*R+1),
                          ([-d, e*T, -e, d*T], 2*T+2*t, T**2+2*t*T+1)]:
        # Reduce in the selected root. The monomial order of F gives
        # r,t precedence, so perform the monic substitution explicitly.
        x, b = (R, r) if rel == R**2+2*r*R+1 else (T, t)
        for l0 in [L, [i-scale*j for i, j in zip(L, S)]]:
            v = value(l0)
            while v.degree(x) >= 2:
                h = v.degree(x)
                top = F.from_dict({m: a for m, a in v.items() if m[F.index(x)] == h})
                v -= (top//x**2)*(x**2+2*b*x+1)
            assert not v
    print("Four null covectors and the residual coefficient checked.", flush=True)



def check_center():
    _, X, Y, Z, V, H, w = ring("X,Y,Z,V,H,w", QQ)
    U = X+w**2*Y+w*Z+V
    P, Q, R = U-X, U-w**2*Y, U-w*Z
    S = U**3+U*H-3*P*Q*R
    A = (2+w)/3*P*(3*U**2+H-(2+w)*P*Q-3*w*R**2+3*(w-1)*R*U)
    B = (1-w)/3*Q*(3*U**2+H+(w-1)*P*Q+3*(w+1)*R**2-3*(w+2)*R*U)
    F = red(-S**2+2*A*B)
    assert F.subs(V, 0).subs(H, 0) == -X**6-Y**6+Z**6
    assert F.diff(H).coeff(X**4) == -2
    assert F.diff(V).coeff(X**4*Y*w) == -6
    assert F.diff(V).coeff(X**4*Y) == -6
    print("Two transverse tangent coefficients verified.", flush=True)


if __name__ == "__main__":
    check_scroll()
    check_forms()
    check_quadratic()
    check_center()
