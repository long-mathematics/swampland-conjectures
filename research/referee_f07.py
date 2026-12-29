#!/usr/bin/env python3
"""Independent F07 referee check. Python 3, NumPy, SymPy. No project imports.
Run python referee_f07.py fermat-curve.tex [repo/papers/physical-tadpole.tex].
"""
import re
import sys
from functools import lru_cache
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

import numpy as np
import sympy as sp


def signed_terms(path):
    source = Path(path).read_text().split("G_b={}&",1)[1].split(r"\end{align*}",1)[0]
    source = re.sub(r"[\s&\\]", "", source)
    pattern = re.compile(r"([-+])([CT])_\{([0-5]{6})\}\^\{([0-5]{2,3})\}")
    assert pattern.sub("", "+"+source) == ""
    terms = [(1 if s=="+" else -1, t, tuple(map(int,p)), tuple(map(int,h)))
             for s,t,p,h in pattern.findall("+"+source)]
    assert len(terms)==38
    return terms


coords = sp.symbols("x:6")
U,R = sp.symbols("u r")
ring = sp.ZZ[U,R]
relations = sp.groebner([U**4-U**2+1,R**3-2],U,R,domain=sp.ZZ)


@lru_cache(None)
def reduce_coeff(c):
    return relations.reduce(sp.sympify(c))[1]


def jacobian(term):
    sign,kind,p,h = term
    y = [coords[j] for j in p]
    assert sorted(p)==list(range(6))
    rows=[]
    if kind=="C":
        assert len(h)==3
        for k,m in enumerate(h):
            a,b=y[2*k:2*k+2]
            w=U**(2*m+1)
            rows.extend((a-w*b,sum(reduce_coeff(w**j)*a**(5-j)*b**j for j in range(6))))
        degree=1
    else:
        assert len(h)==2
        sign *= -sp.Matrix([sp.eye(6).row(j) for j in p]).det()
        for k,m in enumerate(h):
            y[3*k+2] *= reduce_coeff(U**(2*m))
            a,b,c = y[3*k:3*k+3]
            d=R*b*c
            rows.extend((a**2-d,a**4+d*a**2+d**2))
        left=y[1]**3+y[2]**3
        right=U**3*(y[4]**3+y[5]**3)
        rows.extend((left+right,left-right))
        degree=12
    diff=sum(rows[k]*rows[k+1] for k in (0,2,4))-sum(x**6 for x in coords)
    assert all(reduce_coeff(c)==0 for c in sp.Poly(diff,*coords,domain=ring).coeffs())
    # Work in a sparse multivariate polynomial ring, without substituting
    # closed formulas for individual classes. Expand by exterior products.
    base=sp.ZZ.poly_ring(*coords,U,R)
    have={0:base.one}
    for row in sp.Matrix(rows).jacobian(coords).tolist():
        nxt=defaultdict(lambda:base.zero)
        for j,d in enumerate(row):
            if d==0:continue
            val=base.convert(d)
            for mask,c in have.items():
                if mask&(1<<j):continue
                nxt[mask|(1<<j)]+=(-1)**(mask>>(j+1)).bit_count()*c*val
        have=nxt
    poly=defaultdict(int)
    for exp,c in have[63].terms():
        a=exp[:6]
        if max(a)<=4:
            poly[a]+=int(c)*int(sign)*reduce_coeff(U**exp[6]*R**exp[7])/sp.Integer(216)
    return int(sign)*degree,poly


def compute(terms):
    degrees=[]
    coeff=defaultdict(int)
    for term in terms:
        deg,poly=jacobian(term)
        degrees.append(deg)
        for a,c in poly.items(): coeff[a]+=c
    print("Signed geometric degrees:",Counter(degrees),"sum",sum(degrees),flush=True)
    assert sum(degrees)==-27 and (45-sum(degrees))//6==12
    z={}
    for a,c in coeff.items():
        if not c: continue
        v=sp.Poly(c,U,domain=sp.ZZ)
        assert v.degree()<4 and sum(a)==12
        z[tuple(4-x for x in a)]=tuple(int(v.nth(j)) for j in range(4))
    assert len(z)==367 and all(4<=a[0]+a[1]+a[5]<=8 for a in z)
    print("367 coefficients in Z[u], support valid",flush=True)
    return z


def mul(v,w):
    t=[0]*7
    for i,x in enumerate(v):
        for j,y in enumerate(w): t[i+j]+=x*y
    for k in (6,5,4):
        t[k-2]+=t[k]
        t[k-4]-=t[k]
    return tuple(t[:4])


def add(v,w):
    return tuple(x+y for x,y in zip(v,w))


def verify(z,B):
    zero=(0,0,0,0)
    soc=zero
    for a,c in z.items():
        soc=add(soc,mul(c,z[tuple(4-x for x in a)]))
    assert soc==(-1305,0,0,0)
    counts=Counter()
    for m in B:
        x,y,w=[z.get(add(m,d),zero) for d in [(0,0,3,3,0,0),(0,0,0,3,3,0),(0,0,3,0,3,0)]]
        unit_i=(0,0,0,1)
        assert x==mul(unit_i,add(y,w))
        if m==(1,0,1,0,0,4):assert (x,y,w)==((-1,0,0,0),unit_i,zero)
        if m==(0,4,1,0,1,0):assert (x,y,w)==((-1,0,0,0),zero,unit_i)
        if any(y): assert m[2]+m[4]==1
        if any(w): assert m[3]+m[4]==1
        if any(x+y+w): counts[m[2:5]]+=1
    assert sum(counts.values())==49
    print("Two-row (YZ,XZ) minor in the three-parameter slice is -1.")
    print("Socle",soc,"Q=435/4. Active rows",sorted(counts.items()),flush=True)


def rref(a,p):
    a=a.copy()%p
    piv=[]
    for j in range(a.shape[1]):
        k=len(piv)
        if k==len(a):break
        candidates=np.flatnonzero(a[k:,j])
        if not len(candidates):continue
        i=k+candidates[0]
        a[[i,k]]=a[[k,i]]
        a[k]=a[k]*pow(int(a[k,j]),-1,p)%p
        affected=np.flatnonzero(a[:,j])
        affected=affected[affected!=k]
        a[affected,j:]=(a[affected,j:]-a[affected,j,None]*a[k,j:])%p
        piv.append(j)
    return a,piv


def invert(a,p):
    n=len(a)
    a,piv=rref(np.hstack([a,np.eye(n,dtype=np.int64)]),p)
    assert piv==list(range(n))
    return a[:,n:]


def lift(v,d):
    """Try rational reconstruction from a residue modulo d."""
    limit=sp.integer_nthroot(d//2,2)[0]
    a,b,c,e=d,v,0,1
    while b>limit:
        q=a//b
        a,b,c,e=b,a-q*b,e,c-q*e
    if abs(e)>limit or sp.igcd(b,e)!=1:return None
    return sp.Rational(b,e)


def exact_rank(B,z):
    p=1009
    roots=[x for x in range(p) if (x**4-x**2+1)%p==0]
    assert len(roots)==4
    V=np.array([[x**j%p for j in range(4)] for x in roots],dtype=np.int64)
    W=invert(V,p)
    A=np.array([[z.get(add(m,n),(0,)*4) for n in B] for m in B],dtype=np.int64)
    assert A.shape==(426,426,4)
    H=((A@V.T)%p).transpose(2,0,1)
    _,P=rref(H[0],p)
    F=sorted(set(range(426))-set(P))
    assert len(P)==415 and roots[0]==160
    print("Independent lower bound mod",p,"at u =",roots[0],":",len(P),flush=True)
    inv=np.array([invert(h[np.ix_(P,P)],p) for h in H])
    # Reconstruct 11 null vectors. Modular lifts are only candidates until
    # the exact check on all 426 rows over Z[u].
    A=A.transpose(2,0,1).copy()
    def apply(M,Y):
        t=[sum(M[i]@Y[k-i] for i in range(4) if 0<=k-i<4) for k in range(7)]
        for k in (6,5,4):
            t[k-2]+=t[k]
            t[k-4]-=t[k]
        return np.stack(t[:4])
    D=A[:,P][:,:,P].copy()
    E=-A[:,P][:,:,F].copy()
    # E starts below 1000 in absolute value, and a step with 0<=X<=1008
    # keeps |E| below 10^7 since the u-reduction adds at most 16 products
    # per component. NumPy intermediate sums are safely within int64.
    assert np.abs(A).max()<1000
    residue=np.zeros(E.shape,dtype=object)
    modulus=1
    solved={}
    indices=[[(j,A[:,i,j].tolist()) for j in range(426) if A[:,i,j].any()] for i in range(426)]
    for step in range(1,4):
        vals=(V@E.reshape(4,-1)%p).reshape(E.shape)
        ans=inv@vals%p
        X=(W@ans.reshape(4,-1)%p).reshape(E.shape)
        res=E-apply(D,X)
        assert not (res%p).any()
        E=res//p
        assert np.abs(E).max()<10**7
        residue+=modulus*X.astype(object)
        modulus*=p
        for col,f in enumerate(F):
            if f in solved: continue
            data=[lift(q,modulus) for q in residue[:,:,col].flat]
            if None in data:continue
            den=int(sp.ilcm(*[x.q for x in data]))
            v=np.array([int(q*den) for q in data],dtype=object).reshape(4,-1)
            coeff={i:c for i,c in zip(P,v.T.tolist()) if any(c)}
            coeff[f]=[den,0,0,0]
            def annihilates(row):
                s=(0,0,0,0)
                for i,zv in row:
                    if i in coeff:s=add(s,mul(zv,coeff[i]))
                return not any(s)
            if all(annihilates(row) for row in indices):
                solved[f]=coeff
                print("Exact null vector",f,"support",len(coeff),"digit lifts",step,flush=True)
        if len(solved)==len(F):break
    assert len(solved)==len(F)==11
    for j in F:
        for k in F:assert (k in solved[j])==(k==j)
    print("All 11 vectors checked by integer arithmetic in the cyclotomic ring. Rank exactly 415.")
    return solved


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run Python with assertions enabled.")
    terms=signed_terms(sys.argv[1] if len(sys.argv)>1 else "fermat-curve.tex")
    if len(sys.argv)>2: assert terms==signed_terms(sys.argv[2])
    B=[m for m in product(range(5),repeat=6) if sum(m)==6]
    z=compute(terms)
    verify(z,B)
    exact_rank(B,z)
