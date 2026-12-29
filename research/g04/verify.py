"""Exact tests in Sage's Python (SymPy). Run with --cubic for a custom chart."""
from itertools import combinations, permutations, product
from functools import lru_cache
import sympy as s
import argparse


def subsets(n):
    for j in range(n+1):
        yield from combinations(range(n), j)


def fast_exponent(poly, variables):
    """Two outer cuts per generator and a simultaneous test at rank three."""
    n = len(variables)
    F = s.Poly(poly, *variables)
    if not (F.is_homogeneous and F.total_degree() == 3 and
            all(c > 0 for c in F.coeffs())):
        raise ValueError('expected a homogeneous cubic with positive coefficients')
    if n == 1:
        return 0
    first, last = set(), set()
    best = 0
    for i,x in enumerate(variables):
        lo = min(a[i] for a in F.monoms())
        hi = max(a[i] for a in F.monoms())
        if hi == 1:
            first.add(i)
        if lo == 1:
            last.add(i)
        if hi == 1 or lo == 1:
            rest = tuple(y for y in variables if y != x)
            Q = s.diff(poly,x).subs(x,0)
            if s.hessian(Q,rest).rank() == n-1:
                best = 1
    if n == 3 and any(i!=j for i in first for j in last):
        if F.coeff_monomial((1,1,1)):
            return 2
    return best


def exponent(poly, variables):
    """Exhaust all prefix sets. Input must come from independent nef generators."""
    n = len(variables)
    F = s.Poly(poly, *variables)
    assert F.is_homogeneous and F.total_degree() == 3 and all(
        c > 0 for c in F.coeffs())
    support = F.monoms()

    @lru_cache(None)
    def passes(indices):
        expr = sum(F.coeff_monomial(a) * s.prod(x**k for x,k in zip(variables,a))
                   for a in indices)
        return s.expand(s.hessian(expr, variables).det(method='berkowitz')) != 0

    assert passes(tuple(support))
    best = 0
    for order in permutations(range(n)):
        sums = {a: tuple(sum(a[i] for i in order[:j]) for j in range(1,n))
                for a in support}
        top = tuple(map(max,zip(*sums.values())))
        assert top in sums.values()
        for cut in subsets(n-1):
            face = tuple(a for a in support if all(sums[a][i]==top[i] for i in cut))
            if passes(face):
                assert all((i == 0 and top[i] == 1) or
                           (i == n-2 and top[i] == 2) for i in cut)
                assert len(cut)<2 or n==3
                best = max(best,len(cut))
    return best


def checks():
    x,y,z,w = s.symbols('x y z w')
    for name, F, vs, expected in [
        ('one ray', x**3,(x,),0),
        ('interior binary sector',(x+y)*(x+2*y)*(x+3*y),(x,y),0),
        ('bicubic',x*y*(x+y),(x,y),1),
        ('STU',x*y*z,(x,y,z),2),
        ('tetraquadric',x*y*z+x*y*w+x*z*w+y*z*w,(x,y,z,w),1),
        ('linear times ternary quadratic', x*(y*z+z*w+y*w),(x,y,z,w),1),
        ('positive interior chart', (x+y+z)*(x+2*y+z)*(x+y+2*z),(x,y,z),0),
    ]:
        d = exponent(F,vs)
        print(name,d)
        assert d == expected == fast_exponent(F,vs)
    # Type IV section-difference vectors cannot be capped.
    M = s.ones(3)-3*s.eye(3)
    residues = {tuple(int(x%3) for x in M*s.Matrix(v))
                for v in product(range(3),repeat=3)}
    assert residues == {(i,i,i) for i in range(3)}
    for i,j in permutations(range(3),2):
        assert tuple(((k==i)-(k==j))%3 for k in range(3)) not in residues
    # All additive orders 2..4 and k <= 8, including the unique equality.
    assert [(k,d) for k in range(1,9) for d in (2,3,4)
            if 12*k <= d*(k+2)] == [(1,4)]
    print('Type IV and discriminant tests passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--cubic', nargs='+', metavar='COEFF,I,J,K',
                        help='terms c*x_i*x_j*x_k with positive integer c and zero-based indices')
    args = parser.parse_args()
    if not args.cubic:
        checks()
    else:
        terms = [list(map(int,term.split(','))) for term in args.cubic]
        assert all(len(t)==4 and t[0]>0 and min(t[1:])>=0 for t in terms)
        n = max(max(t[1:]) for t in terms)+1
        X = s.symbols('x:'+str(n))
        print(fast_exponent(sum(c*X[i]*X[j]*X[k] for c,i,j,k in terms),X))
