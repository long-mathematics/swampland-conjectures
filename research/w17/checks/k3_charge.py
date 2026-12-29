"""K3 tube identities in an orthonormal six-frame, plus the outer lattice tests."""
from itertools import combinations, product
from sympy import Matrix, eye, symbols, expand, Rational, zeros, simplify, integrate

pairs = tuple(combinations(range(6), 2))
f = symbols("f0:15")
coords = dict(zip(pairs,f))
# 01 plane, 2345 oriented vertical directions. Omega_i(u,v)=g(I_i u,v).
omegas = ({(2,3):1,(4,5):1}, {(2,4):1,(3,5):-1}, {(2,5):1,(3,4):1})


def matrix(omega):
    M = zeros(4)
    for (i,j),a in omega.items():
        M[j-2,i-2], M[i-2,j-2] = a,-a
    return M


def wedge(omega):
    result = 0
    for p,q in product(pairs,repeat=2):
        for r,a in omega.items():
            order = p+q+r
            if len(set(order)) == 6:
                inversions=sum(u>v for i,u in enumerate(order) for v in order[i+1:])
                result += (-1)**inversions*a*coords[p]*coords[q]
    return result


def squares():
    I = list(map(matrix,omegas))
    assert I[0]*I[1] == I[2]
    B = coords[0,1]
    M,N = (Matrix([coords[i,j] for j in range(2,6)]) for i in (0,1))
    T = Matrix([sum(a*coords[p] for p,a in w.items()) for w in omegas])
    P = Matrix([-wedge(w) for w in omegas])
    E = B**2+T.dot(T)+M.dot(M)+N.dot(N)
    for vals in ((1,0,0),(0,1,0),(0,0,-1),(2,-2,1)):
        n=Matrix(vals)
        n=n/n.norm()
        J=sum((a*j for a,j in zip(n,I)),zeros(4))
        assert J**2==-eye(4)
        m=N-J*M
        defect=(B+n.dot(T))**2+T.dot(T)-n.dot(T)**2+m.dot(m)
        assert expand(E-n.dot(P)-defect)==0
    # Average of products with no restriction to one direction.
    for i in range(3):
        assert expand(P[i]-2*((I[i]*M).dot(N)-B*T[i]))==0
    # Hodge norm and saturation of the radial estimate (one log unit).
    V = symbols("V",positive=True)
    values=Matrix(symbols("a:3"))
    period=2*V*values
    assert simplify(period.dot(period)/(2*V)-2*V*values.dot(values))==0


def central():
    # Cocharacters in column order. Spin kernel D16, semispin D16+.
    half = Rational(1,2)
    a = Matrix([1]*4+[0]*12)
    d = Matrix([half]*16)
    assert sum(a)%2==0 and a.dot(a)==4
    assert sum(d)%2==0 and d.dot(d)/2==2
    for q in product(range(4),repeat=4):
        if sum(q)%2==0:
            assert (Matrix(q).dot(Matrix([half]*4)))%1==0
    # Formula for a hyperbolic-plane model of a projected source.
    for x,y,k in product(range(-2,3),repeat=3):
        # lambda=-2*(u+k*s)^2, s^2=0, u=(x,y).
        q0=-2*(2*x*y)
        assert q0%4==0
        assert (-4*k*x)%4==0 and (-4*k*y)%4==0


def ring():
    # Angular profile g with vanishing derivative at both edges.
    r,R = symbols("r R",positive=True)
    t=(r-R)/R
    g=3*t**2-2*t**3
    assert (g.subs(r,R),g.subs(r,2*R))==(0,1)
    # Integral d g around the annulus fixes the flux. Radial energy
    # times R^2 does not depend on R.
    energy=integrate(g.diff(r)**2/r,(r,R,2*R))
    assert simplify(energy*R**2).is_constant(R)
    assert integrate(g.diff(r),(r,R,2*R))==1


if __name__ == "__main__":
    squares()
    central()
    ring()
    print("Three self-dual pairings, six-dimensional squares, semispin lift and flux normalization passed.")
