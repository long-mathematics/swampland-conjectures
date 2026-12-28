"""All raw orders and the permitted translation subspace in the 27-vector model."""
from itertools import permutations
from collections import Counter
from circle_frame import (sy,I,O,mat,H,S,Z,M,R5,chi,chi0,base,c,ce,cf,ev,B,X,e,
                          graph,G5,ge,shear,cat,affine,integral)


def raw(q):
    h=affine(shear(cf*base(q)),O(27,1))
    terms=[ge**j*h*ge**(-j) for j in range(5)]
    charge=[S**j*q for j in range(5)]
    pair=[[a.dot(H*b) for b in charge] for a in charge]
    for i,j in permutations(range(5),2):
        assert B(base(charge[i]),cf*base(charge[j]))==pair[i][j]
    fixed=cat(O(10,1),base(Z*q))
    assert integral(fixed-graph(X))
    singlets=Counter()
    for perm in permutations(range(5)):
        y=I(28)
        for j in perm:
            y=y*terms[j]
        assert y[:27,:27]==I(27)
        a=y[:27,27]-fixed
        assert a[:26,:]==O(26,1)
        val=-sum(j*pair[i][j] for k,i in enumerate(perm) for j in perm[k+1:])/5
        assert a[26]==val
        if perm==tuple(range(5)):
            assert val==(Z*q).dot(H*Z*q)
        singlets[int(5*val%5)]+=1
    print("Singlet numerators among 120 direct matrix products",dict(singlets))
    return singlets


def translations(q):
    # The derivative of the ordered product with respect to a general seed
    # translation is obtained by prefix multiplication on 27 independent columns.
    H0=shear(cf*base(q))
    pref=I(27)
    d=O(27)
    for j in range(5):
        Rj=G5**j
        d+=pref*Rj
        pref=pref*Rj*H0*Rj.inv()
    assert pref==I(27)
    N=sum((R5**j for j in range(5)),O(10))
    assert d[:26,10:]==O(26,17)
    for j in range(10):
        Y=N[:,j]
        expr=graph(Y)+cat(O(10,1),c(Y)*cf*base(Z*q))
        assert d[:26,j]==expr[:26,:]
    cancel=affine(H0,-graph(e)/5)
    assert integral((cancel*ge)**5*ge**-5)
    print("The first 26 components factor through the NS norm on all seed columns.")


def quadratic():
    J=I(16)-S
    assert Z.T*H*Z==H*(3*I(16)+S+S.inv())/5
    assert I(16)+S+S**2+S**3+S**4==O(16)
    assert J*Z==I(16)
    assert ce*cf*base(chi)==base(chi)
    print("Quadratic form of the forward singlet on the whole parent lattice checked.")


if __name__=="__main__":
    assert raw(chi)=={0:120}
    assert raw(chi0)=={j:30 for j in range(1,5)}
    translations(chi)
    translations(chi0)
    quadratic()
