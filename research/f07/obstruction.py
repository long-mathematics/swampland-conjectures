"""Reduced Hodge potential of the 435/4 Fermat flux, through degree five.

Python 3, NumPy, SciPy and SymPy. No external data or network calls.
Read README.md for the normalization and the tensor contractions.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement as multiset, product
from math import lcm
from pathlib import Path
import sys

import numpy as np
from scipy.sparse import csr_matrix
import sympy as sp

if not __debug__:
    raise RuntimeError("run with assertions enabled")

root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/"research"))
from referee_f07 import add, compute, exact_rank, invert, lift, signed_terms, verify

pairs=list(multiset(range(11),2))
triples=list(multiset(range(11),3))
p=1009
zeros=(0,0,0,0)


def height(a):
    return int(np.abs(a).max()) if a.size else 0


def reduce_coeff(t):
    # Leading axis indexes coefficients of 1,u,u^2,u^3, with u^4=u^2-1.
    for k in (6,5,4):
        t[k-2]+=t[k]
        t[k-4]-=t[k]
    return t[:4]


def ring(X,Y,componentwise=False):
    # Each reduced component has at most sixteen contributions.
    if X.dtype!=object and Y.dtype!=object:
        bound=16*height(X)*height(Y)*(1 if componentwise else X.shape[-1])
        assert bound<2**62
    t=[sum((X[i]*Y[k-i] if componentwise else X[i]@Y[k-i])
           for i in range(4) if 0<=k-i<4) for k in range(7)]
    return np.stack(reduce_coeff(t))


def columns(X,Y):
    # Contract the middle index. Promote large dot products to Python ints.
    out=np.zeros((4,X.shape[2],Y.shape[2]),dtype=object)
    for i in range(X.shape[2]):
        idx=np.flatnonzero(np.any(X[:,:,i],axis=0))
        if not len(idx):
            continue
        x=X[:,idx,i]
        y=Y[:,idx,:]
        cutoff=(2**62-1)//(16*height(x)*len(idx))
        large=np.max(abs(y),axis=(0,1))>cutoff
        if not large.all():
            out[:,i,~large]=ring(x,y[:,:,~large])
        if large.any():
            out[:,i,large]=ring(x.astype(object),y[:,:,large].astype(object))
    return out


def encode(a):
    # The last exponent follows from the homogeneous degree. Total degree <=30.
    return sum(x*32**i for i,x in enumerate(a[:-1]))


def grid(d):
    # All monomials of degree d, represented by five separators.
    return np.sort(np.array([encode(tuple(y-x-1 for x,y in zip((-1,)+m,m+(d+5,))))
                             for m in combinations(range(d+5),5)],dtype=np.int64))


def products(X,Y,basis,other,target,which):
    # Products X_i Y_j for the requested pairs of polynomial columns.
    assert 16*height(X)*height(Y)*len(basis)<2**62
    result=np.zeros((4,len(target),len(which)),dtype=np.int64)
    for col,(i,j) in enumerate(which):
        a=np.flatnonzero(np.any(X[:,:,i],axis=0))
        b=np.flatnonzero(np.any(Y[:,:,j],axis=0))
        v=ring(X[:,a,i][:,:,None],Y[:,b,j][:,None,:],True)
        keys=(basis[a,None]+other[b]).ravel()
        idx=np.searchsorted(target,keys)
        assert np.array_equal(target[idx],keys)
        # For a fixed output monomial, a basis exponent determines its partner.
        np.add.at(result[:,:,col],(slice(None),idx),v.reshape(4,-1))
    return result


def moment(z,d):
    # d arguments of degree six. We multiply by 6^(d-2).
    out={}
    for j in multiset(range(6),d-2):
        m=tuple(j.count(i) for i in range(6))
        for a,w in z.items():
            c=1
            for i,k in enumerate(m):
                for r in range(k):
                    c*=a[i]+1+6*r
            key=encode(a)+6*encode(m)
            assert key not in out
            out[key]=tuple(c*v for v in w)
    return out


def apply(z,d,left,right,X):
    # Sparse matrix M[l,r] = moment(l+r). Return M X.
    values=moment(z,d)
    keys=np.array(sorted(values),dtype=np.int64)
    weights=np.array([values[k] for k in keys],dtype=np.int64)
    assert 16*height(weights)*height(X)*len(right)<2**62
    idx,ptr,entries=[],[0],[]
    for a in left:
        loc=np.searchsorted(keys,a+right)
        hits=np.flatnonzero(keys[loc.clip(max=len(keys)-1)]==a+right)
        idx.append(hits)
        ptr.append(ptr[-1]+len(hits))
        entries.append(loc[hits])
    assert ptr[-1]<2**31
    ix=np.concatenate(idx).astype(np.int32)
    offsets=np.array(ptr,dtype=np.int32)
    data=weights[np.concatenate(entries)]
    M=[csr_matrix((w,ix,offsets),shape=(len(left),len(right))) for w in data.T]
    Y=[csr_matrix(v) for v in X]
    t=[sum(M[i]@Y[k-i] for i in range(4) if 0<=k-i<4) for k in range(7)]
    return np.stack([v.toarray() for v in reduce_coeff(t)])


def solve(H,R,pivot):
    # Find H[:,pivot] D = R. Modular reconstruction proposes columns only.
    roots=[x for x in range(p) if (x**4-x**2+1)%p==0]
    assert len(roots)==4
    V=np.array([[x**j%p for j in range(4)] for x in roots],dtype=np.int64)
    W=invert(V,p)
    A=H[:,:,pivot].copy()
    M=A[:,pivot,:].copy()
    E=R[:,pivot,:].copy()
    assert height(M)<1000
    images=(V@M.reshape(4,-1)%p).reshape(M.shape)
    inv=np.array([invert(h,p) for h in images])
    residue=np.zeros(E.shape,dtype=object)
    modulus=1
    solved={}
    for _ in range(10):
        assert height(E)<10**8
        rhs=(V@E.reshape(4,-1)%p).reshape(E.shape)
        roots_step=inv@rhs%p
        step=(W@roots_step.reshape(4,-1)%p).reshape(E.shape)
        error=E-ring(M,step)
        assert not (error%p).any()
        E=error//p
        residue+=modulus*step.astype(object)
        modulus*=p
        for j in range(len(pairs)):
            if j in solved:
                continue
            data=[lift(q,modulus) for q in residue[:,:,j].flat]
            if None in data:
                continue
            den=int(sp.ilcm(*[v.q for v in data]))
            nums=np.array([int(v*den) for v in data],dtype=object).reshape(4,-1)
            if height(nums)>=10**12:
                continue
            nums=nums.astype(np.int64)
            # Verify every row in Z[u], including the nonpivot rows.
            if np.array_equal(ring(A,nums),den*R[:,:,j].astype(object)):
                solved[j]=(den,nums)
        if len(solved)==len(pairs):
            break
    assert len(solved)==66
    den=[solved[j][0] for j in range(66)]
    assert lcm(*den)==2304757
    print("All 66 correction columns checked over the original field.")
    return np.stack([solved[j][1] for j in range(66)],axis=2),den


def fourth(z,b2,square,D,den,R):
    raw=columns(square,apply(z,4,b2,b2,square))
    correction=columns(D,R)
    count=0
    for i,j,k,l in multiset(range(11),4):
        v=raw[:,pairs.index((i,j)),pairs.index((k,l))]
        for a,b,c in [(j,k,l),(k,j,l),(l,j,k)]:
            t=pairs.index((i,a))
            w=correction[:,t,pairs.index((b,c))]
            assert not (w%den[t]).any()
            v=v-w//den[t]
        assert not v.any()
        count+=1
    assert count==1001
    print("All 1001 corrected quartic entries vanish.")


def fifth(z,b,b2,X,square,D,den,pivot):
    b3=grid(18)
    cube=products(X,square,b,b2,b3,[(k,pairs.index((i,j))) for i,j,k in triples])
    E5=columns(cube,apply(z,5,b3,b2,square))
    E4=columns(cube,apply(z,4,b3,b[pivot],D))
    short=apply(z,3,b2,b[pivot],D)
    E3=[]
    for i in range(11):
        mixed=products(X,D,b,b[pivot],b2,[(i,j) for j in range(len(pairs))])
        E3.append(columns(mixed,short))
    E3=np.stack(E3,axis=1)
    common=lcm(*den)**2

    def split(t,i,j):
        return tuple(v for k,v in enumerate(t) if k!=i and k!=j),pairs.index((t[i],t[j]))

    out={}
    count=0
    for m in multiset(range(11),5):
        abc,xy=split(m,3,4)
        raw=E5[:,triples.index(abc),xy]
        c=-raw*common
        for i,j in combinations(range(5),2):
            abc,xy=split(m,i,j)
            assert np.array_equal(E5[:,triples.index(abc),xy],raw)
            c+=E4[:,triples.index(abc),xy]*(common//den[xy])
        for i in range(5):
            f=m[:i]+m[i+1:]
            for j in (1,2,3):
                ab,xy=split(f,0,j)
                yx=pairs.index(ab)
                c-=E3[:,m[i],xy,yx]*(common//(den[xy]*den[yx]))
        count+=1
        if c.any():
            out[m]=tuple(Fraction(v,common) for v in c)
    assert count==3003 and len(out)==6
    print("Nonzero symmetric entries out of 3003, in the power basis:")
    for k,v in out.items():
        print(k,*(str(a) for a in v))
    return out


def form(entries):
    # Twice the symmetric matrix of the quadratic after factoring z^3,
    # without the overall 1/(5! 6^3). A single good reduction suffices
    # for nonvanishing of both determinants.
    assert set(entries)=={(i,j,10,10,10) for i,j in multiset((3,7,10),2)}
    def image(x):
        return sum(t.numerator*pow(t.denominator,-1,p)*pow(160,j,p)
                   for j,t in enumerate(x))%p
    a,b,c,d,e,f=[image(entries[k]) for k in sorted(entries)]
    M=sp.Matrix([[20*a,20*b,5*c],[20*b,20*d,5*e],[5*c,5*e,2*f]]).applyfunc(lambda x:x%p)
    assert M==sp.Matrix([[923,90,282],[90,269,725],[282,725,760]])
    assert M.det()%p and M[:2,:2].det()%p and M[2,2]
    print("Modulo 1009:",M,"determinants",M.det()%p,M[:2,:2].det()%p)


def main():
    terms=signed_terms(root/"papers"/"fermat-curve.tex")
    assert terms==signed_terms(root/"papers"/"physical-tadpole.tex")
    mon=[m for m in product(range(5),repeat=6) if sum(m)==6]
    z=compute(terms)
    verify(z,mon)
    matchings = [(0,1,2,4,3,5), (0,1,2,5,3,4),
                 (0,2,1,5,3,4), (0,3,1,5,2,4)]
    assert all(any(all(a[m[j]]+a[m[j+1]]==4 for j in (0,2,4))
                   for m in matchings) for a in z)
    A,B,C,t=sp.symbols("A B C t")
    U=sp.Symbol("U")
    factors=sp.prod(C-U**i*A-U**(12-i)*t*B for i in (1,3,5,7,9,11))
    expected=A**6+B**6+C**6-6*t*A*B*C**4+9*t**2*A**2*B**2*C**2-2*t**3*A**3*B**3
    diff=sp.Poly(factors+(1-t**6)*B**6-expected,U)
    assert diff.rem(sp.Poly(U**4-U**2+1,U)).is_zero
    print("Four matching supports and moving-plane factorization checked.")
    kernel=exact_rank(mon,z)
    free=sorted(kernel)
    assert free==[27,61,66,234,236,302,376,391,395,410,425]
    pivot=sorted(set(range(426))-set(free))
    X=np.array([[kernel[i].get(j,zeros) for i in free] for j in range(426)],
               dtype=np.int64).transpose(2,0,1)
    assert [int(X[0,i,k]) for k,i in enumerate(free)]==[1]*7+[3,1,1,57]
    b=np.array(list(map(encode,mon)),dtype=np.int64)
    b2=np.unique((b[:,None]+b[None,:]).ravel())
    H=np.array([[z.get(add(i,j),zeros) for j in mon] for i in mon],
               dtype=np.int64).transpose(2,0,1)
    assert not ring(H,X).any()
    square=products(X,X,b,b,b2,pairs)
    R=apply(z,3,b,b2,square)
    assert not ring(X.transpose(0,2,1),R).any()
    print("All cubic entries vanish.")
    D,den=solve(H,R,pivot)
    fourth(z,b2,square,D,den,R[:,pivot,:])
    form(fifth(z,b,b2,X,square,D,den,pivot))


if __name__=="__main__":
    main()
