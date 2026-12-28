"""Independent deterministic checks for the revised D07 manuscript.

Run with Python 3 and SymPy, with assertions enabled. These tests cover
finite identities and stress the interval schedule. They cannot establish
a spectrum hypothesis, recurrence, or an infinite trajectory by sampling.
"""
from fractions import Fraction as F
from itertools import combinations
from math import ceil, log
import sympy as sp

if not __debug__:
    raise RuntimeError("The checks require enabled assertions")


def nine():
    # Use the quadratic BEFORE taking the admissible half of each sign branch.
    c, u, t = sp.symbols("c u t", real=True)
    h = sp.sqrt(2)
    lo, hi = -h / 4, 5*h / 8
    assert sp.expand((3*c-h)**2-7*(1-c*c)-16*(c-lo)*(c-hi)) == 0
    assert 3*lo < h < 3*hi
    assert -sp.sqrt(8)*lo == 1
    assert 3*(h/3) == h
    assert (hi-lo)/2 == 7*h/16 and (h/3-lo)/2 == 7*h/24
    # Vertical geodesic normalization, for the exceptional and generic charges.
    p, q = sp.symbols("p q", real=True)
    norm2 = p**2*sp.exp(-t)+q**2*sp.exp(t)
    rate = 3*c/sp.sqrt(14)-u*sp.diff(norm2,t)/norm2/sp.sqrt(2)
    assert sp.simplify(rate.subs(q,0)-3*c/sp.sqrt(14)-u/sp.sqrt(2)) == 0
    assert sp.simplify(rate.subs(p,0)-3*c/sp.sqrt(14)+u/sp.sqrt(2)) == 0
    assert sp.sqrt(sp.Rational(91,1000))-sp.Rational(9,10)/sp.sqrt(14)>0
    # Both elliptic orbits are excluded even modulo 11^2.
    for k in (3,4):
        assert all((x*x+k*y*y-77)%121 for x in range(121) for y in range(121))
    print("Angular sign branches, vertical rates, figure slope and regular axis passed")


def chamber():
    # Independently enumerate the physical weights in log-radius coordinates.
    # For each weight difference, testing every extreme ray is sufficient.
    nrays = 0
    for n, dimension in zip(range(3,8), (6,10,16,27,56)):
        d = 11-n
        r = F(1,d-2)
        rays = [[1]*n, [-2]+[1]*(n-1), [-1,-1]+[2]*(n-2)]
        rays += [[0]*j+[1]*(n-j) for j in range(3,n)]
        for i, v in enumerate(rays):
            walls = [sum(v[:3])] + [b-a for a,b in zip(v,v[1:])]
            assert min(walls) == 0 and [j for j,k in enumerate(walls) if k] == [i]
            S = sum(v)
            w = v[:] + [-sum(x) for x in combinations(v,2)]
            w += [-sum(x) for x in combinations(v,5)]
            if n == 7:
                w += [-S-x for x in v]
            assert len(w) == dimension and max(w) == v[-1]
            rate = (v[-1]+S*r)**2/(sum(x*x for x in v)+S*S*r)
            expected = [9*r/n,r,r+F(1,n-1)][i] if i<3 else r+F(1,n-i)
            assert rate == expected and rate >= r and (rate == r) == (i == 1)
            nrays += 1
        print("d =",d,"  weights =",dimension,"  chamber rays =",n)
    assert nrays == 25


def adjoint():
    a,b,c,d,p,q = sp.symbols("a b c d p q")
    h = sp.Matrix([[a,b],[c,d]])
    J = sp.Matrix([[0,1],[-1,0]])
    w = sp.Matrix([p,q])
    def N(v):
        return v*v.T*J
    assert N(w).trace() == 0 and N(w)**2 == sp.zeros(2)
    assert (N(h*w)-h*N(w)*h.adjugate()).applyfunc(sp.expand) == sp.zeros(2)
    assert sp.expand(sum(z*z for z in N(w))-(p*p+q*q)**2) == 0
    print("Integral adjoint map, equivariance and norm identity passed")


def schedule():
    # Construct gaps in [m,m+1] via the first
    # admissible denominator. Verify the construction using exact rationals
    # and Taylor enclosures for exp(m/2), rather than floating-point rounding.
    def exp_bounds(x):
        term = total = F(1)
        for j in range(1,96):
            term *= x/j
            total += term
        ratio = x/96
        assert 0 < ratio < 1
        return total, total+term*ratio/(1-ratio)

    for power in (2,3,5):
        # Each pair is a convergent (numerator, denominator).
        seq = [(0,1),(0,1),(1,2),(1,7)]
        ms = []
        for _ in range(96):
            p0,q0 = seq[-4]
            p1,q1 = seq[-2]
            Q = seq[-1][1]
            # Model thresholds, monotone selection only. Interval certificates
            # below do not depend on logarithmic approximation of the times.
            m = max(4,int((2*log(Q)*(16 if power==5 else 1))**(1/power)))
            ms.append(m)
            left = exp_bounds(F(m,2))[1]
            right = exp_bounds(F(m+1,2))[0]
            a = ceil((Q*left-q0)/q1)
            p,q = a*p1+p0,a*q1+q0
            assert a >= 1 and Q*left <= q <= Q*right
            assert abs(p*q1-p1*q)==1
            seq.append((p,q))
        assert ms==sorted(ms) and ms[-1]>4
        for j in range(4,len(seq)-4):
            p,q = seq[j]
            # Endpoint and midpoint certificates in the coordinate y=exp(t).
            # Test the exact bound at both ends of each half-interval using
            # a later convergent of the same parity as a finite mock endpoint.
            Q = seq[j+1][1]
            for k, left, right in [(j-1,q*q,q*Q),(j,q*Q,Q*Q)]:
                P,D = seq[k]
                x = F(*seq[k+4])
                E = seq[k+2][1]
                assert abs(D*x-P) < F(1,E)
                for y in (left,right):
                    L2 = y*(P-D*x)**2+F(D*D,y)
                    bound = F(y,E*E)+F(D*D,y)
                    uniform = (F(seq[j-1][1],q)**2+F(q,Q) if k==j-1
                               else F(q,Q)+F(Q,seq[j+2][1])**2)
                    assert L2 <= bound <= uniform
        print("Schedule exponent",power,"  96 gaps, last stage",ms[-1])


if __name__ == "__main__":
    nine()
    chamber()
    adjoint()
    schedule()
    print("All independent revision checks passed")
