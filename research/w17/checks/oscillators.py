"""Test the signed quadrupole on complete low oscillator levels, including statistics."""
from itertools import combinations
from math import lcm
import sympy as s
import quadrupole as q


def monomials(level,start=0):
    if not level:
        yield ()
        return
    for j in range(start,16*level):
        n,i=divmod(j,16)
        for v in monomials(level-n-1,j+int(i>=8)):
            yield (j,)+v


def mul(A,B):
    C={}
    for j,col in B.items():
        v={}
        for l,b in col.items():
            for i,a in A.get(l,{}).items():
                v[i]=v.get(i,0)+a*b
        if any(v.values()):
            C[j]={i:c for i,c in v.items() if c}
    return C


def add(A,B,z):
    C={}
    for j in A.keys()|B.keys():
        v=A.get(j,{}).copy()
        for i,c in B.get(j,{}).items():
            v[i]=v.get(i,0)+z*c
        if any(v.values()):
            C[j]={i:c for i,c in v.items() if c}
    return C


def supercharge(basis,G):
    # Creation monomials alpha_(-m), S_(-m), without norm factors.
    # The odd derivation sends a boson to m times a fermion, and conversely
    # a fermion to a boson with coefficient one, up to G's signed permutation.
    tr=[next((i,int(G[i,j])) for i in range(16) if G[i,j]) for j in range(16)]
    out={}
    for v,l in basis.items():
        col={}
        for j,b in enumerate(v):
            n,t=divmod(b,16)
            odd=t>=8
            i,a=tr[t]
            dest=16*n+i
            others=v[:j]+v[j+1:]
            if not odd and dest in others:
                continue
            sign=sum(k%16>=8 for k in v[:j])
            if not odd:
                # Normal-order the resulting fermionic creator from the front.
                sign=sum(k%16>=8 and k<dest for k in others)
            m=basis[tuple(sorted(others+(dest,)))]
            col[m]=col.get(m,0)+(-1)**sign*a*(1 if odd else n+1)
        out[l]=col
    return out


def one_particle(G):
    H=s.diag(1,-1,*([0]*14))
    coeff={}
    recon=s.zeros(16)
    for S in combinations(range(8),4):
        B=s.eye(16)
        for i in S:
            B=B*G[i]
        coeff[S]=int((B*H).trace())
        recon+=coeff[S]*B
    assert recon==16*H
    return coeff


def verify(level,G,coeff):
    basis={v:i for i,v in enumerate(monomials(level))}
    assert len(basis)==(0,16,144,960)[level]
    I={j:{j:2*level} for j in basis.values()}
    D=[supercharge(basis,g) for g in G]
    for i in range(8):
        for j in range(i+1):
            assert add(mul(D[i],D[j]),mul(D[j],D[i]),1)==(I if i==j else {})
    L=lcm(*range(1,level+1))
    T={}
    for v,i in basis.items():
        entry=sum(((t%16==0)-(t%16==1))*(L//(1+t//16)) for t in v)
        if entry:
            T[i]={i:entry}
    # Four graded commutators, evaluating a tree of increasing index subsets.
    def check(U,S=()):
        if len(S)==4:
            val=coeff[S]*level*L
            assert U==({j:{j:val} for j in basis.values()} if val else {})
            return
        for j in range(S[-1]+1 if S else 0,5+len(S)):
            V=add(mul(D[j],U),mul(U,D[j]),(-1)**(1+len(S)))
            check(V,S+(j,))
    check(T)
    print("Level",level,"has",len(basis),"states. All 70 four-charge projections agree.")


if __name__=="__main__":
    G=q.matrices()[1:9]
    coeff=one_particle(G)
    for n in range(1,4):
        verify(n,G,coeff)
