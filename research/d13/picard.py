"""D13. Project the 126 degree-two null classes of the Picard model.

For each embedding check all-site integrality on a basis of the full
ambient charge lattice whenever the candidate has a ruling lift.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys
from frames import elementary
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'e07'))
from verify import classes


def project(x, k, flip):
    """x = b h - sum m_j e_j. Return degree, block products and F.x."""
    b,j,*d = x
    p = 3*b-j-sum(d)
    y = b-j                 # F=h-e_1
    if flip:
        assert sum(k)==6
        d[0] = y-d[0]       # replace e_2 by F-e_2
    d.append(j)
    products = []
    for v in k:
        products.append(sum(d[:v]))
        d = d[v:]
    return p,tuple(products),y


def lifts(f,a,z,flip,rulings):
    for x in rulings:
        p,products,y = project(x,f.k,flip)
        assert p==2
        if f.mixed and 2-y != z:
            continue
        if all(i==v-t for i,v,t in zip(a,f.k,products)):
            yield x


def weight(f,flip,x):
    c,c0 = f.coefficients()
    p,products,y = project(x,f.k,flip)
    return p*f.s-sum(t*d/v for t,d,v in zip(c,products,f.k))-c0*y/2


def check():
    rulings = tuple(classes(7,2,0))
    assert len(rulings)==126
    basis = [tuple(int(i==j) for i in range(8)) for j in range(8)]
    cases = lifted = trivial = rows = 0
    for f,a,z in elementary():
        if f.n>7:
            continue
        rows += 1
        found = False
        for flip in range(1+int(sum(f.k)==6)):
            cases += 1
            witness = next(lifts(f,a,z,flip,rulings),None)
            d = max(weight(f,flip,x).denominator for x in basis)
            assert d==1 or (d==2 and sum(f.k)==6 and f.s==Q(3,2) and not flip)
            trivial += (d==1)
            if witness:
                found = True
                lifted += 1
                assert d==1 and weight(f,flip,witness)==2
        assert found
    assert (rows,cases,lifted,trivial)==(66,92,77,88)
    print("Rows",rows,"embeddings",cases,"lifting",lifted,
          "integral on all projected classes",trivial)


if __name__=="__main__":
    check()
