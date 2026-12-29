"""Exact check of the four-dimensional cubic flag formulas in SageMath.

Run with sage -python research/d14/flags.py. All permutations are tested.
We differentiate logarithms directly in the inverse of the actual metric.
The leading monomial comparisons prove the limits for all strictly ordered
relative sizes in each example without a bound on the ratios.
"""
from collections import Counter
from functools import lru_cache
from itertools import accumulate, combinations, permutations
from sage.all import PolynomialRing, QQ, ZZ, matrix, prod, vector


def check(name, r, cubic, totals):
    R = PolynomialRing(QQ, r, 'x', order='degrevlex')
    x = R.gens()
    F = R(cubic(*x))
    def grad(P):
        return vector(R,[P.derivative(a) for a in x])
    def hess(P):
        return matrix(R,r,lambda i,j:P.derivative(x[i]).derivative(x[j]))
    assert F.degree()==3 and all(c>0 for c in F.coefficients())
    H = hess(F)
    det = H.det()
    A = grad(F).column()*grad(F).row()-F*H
    assert all(A[:i,:i].det()(*([1]*r))>0 for i in range(1,r+1))
    adj = A.adjugate()
    den = A.det()
    variables = tuple(range(r))
    @lru_cache(None)
    def nu(S):
        args = [int(i in S) for i in variables]
        if F(*args):
            return 3
        return 2 if any(c(*args) for c in grad(F)) else 1

    @lru_cache(None)
    def mu(S):
        args = [int(i in S) for i in variables]
        return matrix(QQ,r,lambda i,j:H[i,j](*args)).rank()-int(nu(S)==1)

    @lru_cache(None)
    def data(P):
        g = grad(P)
        sq = 2*F**2*g.dot_product(adj*g)
        lap = 2*F**2*P*(adj*hess(P)).trace()-sq
        return (den*P**2).dict(),sq.dict(),lap.dict()

    def jumps(func):
        a = [0]+[int(func(frozenset(order[:j]))) for j in range(1,r+1)]
        return tuple(v-u for u,v in zip(a,a[1:]))

    def prefixes(a):
        return list(accumulate(a[i] for i in order))

    def upper(poly,a):
        bd = prefixes(a)
        for exps in poly:
            assert all(i<=j for i,j in zip(prefixes(exps),bd)), (name,order,a,exps)

    def leading(poly):
        a = max(poly,key=lambda v:tuple(v[i] for i in order))
        upper(poly,a)
        return a

    def expect(P,N,C):
        bottom,sq,lap = data(P)
        a = leading(bottom)
        for top,wanted in [(sq,N),(lap,C)]:
            upper(top,a)
            assert QQ(top.get(a,0))/bottom[a]==wanted, (name,order,P,wanted)
        totals['functions']+=1

    for order in permutations(variables):
        d,b = jumps(nu),jumps(mu)
        assert tuple(leading(F.dict())[i] for i in order)==d
        assert tuple(leading(det.dict())[i] for i in order)==b
        slots = [i for i,k in zip(order,d) for _ in range(k)]
        assert len(slots)==3
        totals['orders']+=1
        totals['pattern '+''.join(str(v) for v in d if v)]+=1
        expect(F,6,-2*r)
        for i,k,m in zip(order,d,b):
            if not k:
                continue
            idx = slots.copy()
            idx.remove(i)
            expect(H[idx[0],idx[1]],QQ(2)/k,-QQ(2)/k)
            expect(F.derivative(x[i]),2+QQ(2)/k,-QQ(2)*(m+1)/k)
            if k==1:
                assert r-1-m>=0
                assert 4*(1+QQ(1+m)/2) in ZZ
    print(name, 'rank',r,'tested')


def elementary(*x):
    return sum(prod(c) for c in combinations(x,3))


if __name__=='__main__':
    totals=Counter()
    for rank,name,cubic in [
        (1,'quintic',lambda x:x**3),
        (2,'two and four',lambda x,y:x**3+6*x*x*y),
        (2,'bicubic',lambda x,y:x*y*(x+y)),
        (2,'line times surface',lambda x,y:x*y*y),
        (3,'two two three',lambda x,y,z:3*x*y*z+(x+y)*z*z),
        (3,'three factors',lambda x,y,z:x*y*z),
        (3,'three factors changed basis',lambda x,y,z:(x+y)*(x+z)*(y+z)),
        (3,'three factors second basis',lambda x,y,z:(x+y+z)*(y+z)*z),
        (4,'tetraquadric',elementary),
        (4,'Lorentzian factor',lambda x,y,z,t:x*(y*z+z*t+t*y)),
        (4,'diagonal exceptions',lambda x,y,z,t:(x+y+z+t)**3-y**3-z**3-t**3),
        (5,'two multilinear equations',elementary),
    ]:
        check(name,rank,cubic,totals)
    print(dict(sorted(totals.items())))
