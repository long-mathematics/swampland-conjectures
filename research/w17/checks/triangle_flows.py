"""Finite parts of the obstruction for every shear on the parameter five-sphere."""
from itertools import combinations, product
from missing_label import sy, edge, edges, null, rank5

labels=range(5)
triples=list(combinations(labels,3))
fours=list(combinations(labels,4))
def partitions(a):
    if not a:
        yield []
        return
    for p in partitions(a[1:]):
        yield [[a[0]]]+p
        for i in range(len(p)):
            yield p[:i]+[[a[0]]+p[i]]+p[i+1:]

def winding_rows():
    proper=[p for p in partitions(list(labels)) if len(p)>1]
    assert len(proper)==51
    for l in labels:
        rows=[]
        for i in labels:
            a,b,c,d=[edge(i,(i+j)%5) for j in range(1,5)]
            a-=d
            b-=d
            c-=d
            rows.extend([-c+b-2*a,3*a-2*b+l*(c-b)])
        H=null(sy.Matrix.vstack(*rows))
        assert H.cols==(2 if l else 3)
        for p in proper:
            J=[n for n,(i,j) in enumerate(edges)
               if not any(i in s and j in s for s in p)]
            assert H.cols-rank5(H[J,:])==int(not l and max(map(len,p))==4)
    for x in labels:
        a,b=-x,(x-1)*3
        assert (a+2*b)%5==4
        if (a*b)%5:
            assert b*pow(a,-1,5)%5 in (1,3,4)
    print("All 51 proper partitions and all projected row parameters passed.")

# Degree-one characters are columns on (f_0,...,f_4,c). In exterior degree four
# the 15 monomials are split into three orbits, with reordering signs.
E=sy.eye(6)
basis4=list(combinations(range(6),4))
def wedge(vs):
    coeff={():1}
    for v in vs:
        out={}
        for s,x in coeff.items():
            for i in range(6):
                if i in s:
                    continue
                z=tuple(sorted(s+(i,)))
                out[z]=(out.get(z,0)+(-1)**sum(j>i for j in s)*x*int(v[i]))%5
        coeff=out
    return sy.Matrix([coeff.get(s,0) for s in basis4])

G=E[:,[1,2,3,4,0,5]]
G4=sy.Matrix.hstack(*(wedge([G[:,i] for i in s]) for s in basis4))
Norm=sum((G4**i for i in labels),sy.zeros(15))
assert rank5(Norm)==3 and rank5(sy.eye(15)-G4)==12
assert not any((Norm*(sy.eye(15)-G4))%5)

def coeff(t,i,j):
    return [0,1,t,-t,-1][(j-i)%5]

def characters(t):
    x={}
    for i in labels:
        x[i,(i+1)%5]=E[:,5]-t*(E[:,i]+E[:,(i-1)%5])
        x[i,(i+2)%5]=E[:,i]
    x.update({(j,i):v for (i,j),v in x.items()})
    for i in labels:
        assert not any(sum((coeff(t,i,j)*x[i,j] for j in labels
                            if i!=j),sy.zeros(6,1))%5)
    L=sy.Matrix.vstack(*(x[s].T for s in edges))
    assert rank5(L)==6
    const=sy.ones(6,1)
    const[5]=1+2*t
    assert const[5]%5 and L*const%5==sy.ones(10,1)
    return x,L

def cycle(x,P):
    a=[x[i,j] for i,j in zip(P,P[1:]+P[:1])]
    return [v-a[-1] for v in a[:-1]]

cases={1:((0,1,2),(0,3,4),2),
       3:((0,1,2),(0,3,4),1),
       4:((0,1,3),(0,2,4),3)}
def angular(t,x):
    T,T1,q=cases[t]
    assert set(T+T1)==set(labels)
    a=wedge([x[i,i+1] for i in range(4)])
    assert not any((Norm*a-wedge(cycle(x,tuple(labels))))%5)
    w=wedge(cycle(x,T)+cycle(x,T1))
    assert any(Norm*a%5) and not any(Norm*(a-q*w)%5)
    # For a shift choice on the ten roots, the cycle sums in the two
    # distances can be removed by a balanced flow exactly on this line.
    for i,j in product(labels,repeat=2):
        M=sy.Matrix.vstack(*(x[s,(s+d)%5].T for d in (1,2) for s in labels))
        summ=sy.diag(sy.ones(1,5),sy.ones(1,5))*M
        assert (rank5(summ.row_join(sy.Matrix([i,j])))==1)==((i+2*t*j)%5==0)
    print("Ratio",t,"angular transfer coefficient",q,"and circuit splitting passed.")
def inertia(t,L):
    def group(J):
        return null(L[[i for i,s in enumerate(edges) if not set(s)<=set(J)],:])
    def inside(T,P):
        return set(T)<=set(P)
    def mon(i,j):
        return coeff(t,i,j)*(sy.eye(5)[:,i]-sy.eye(5)[:,j])
    def total(W):
        return sum(W,sy.zeros(5,1))
    lines={T:group(T) for T in triples}
    assert all(H.cols==1 for H in lines.values())
    B=sy.Matrix.hstack(*lines.values())
    assert rank5(B)==6
    # A separate coincident pair adds no line. On a fixed triple, windings
    # of the two outsiders about the triple and about each other give
    # independent order-five inertia directions on the two-coordinate quotient.
    for T in triples:
        i,j=[a for a in labels if a not in T]
        assert rank5(L[[k for k,s in enumerate(edges)
                      if len(set(s)&set(T))==1],:])==5
        a=total(mon(i,k) for k in T)
        b=total(mon(j,k) for k in T)
        d=mon(i,j)
        assert rank5(a.row_join(b)[[i,j],:])==2
        assert not any((a+b+d)[[i,j],:]%5)
        assert a[i]%5==(-coeff(t,i,j))%5 and b[j]%5==coeff(t,i,j)%5

    rels=[]
    for P in fours:
        A=group(P)
        assert A.cols==3
        F=[i for i,T in enumerate(triples) if inside(T,P)]
        B0=B[:,F]
        assert rank5(B0)==3 and rank5(A.row_join(B0))==3
        rel=null(B0)
        assert rel.cols==1 and all(int(a)%5 for a in rel)
        assert rank5(sy.Matrix([[B0[i,k]*B0[j,k] for k in range(4)]
                                  for i in range(6) for j in range(i,6)]))==4
        z=sy.zeros(len(triples),1)
        for i,a in zip(F,rel):
            z[i]=a
        rels.append(z)
        e=next(i for i in labels if i not in P)
        assert sum(coeff(t,e,j) for j in P)%5==0
    assert rank5(sy.Matrix.hstack(*rels))==4
    # All compatible values on the ten triangle lines are restrictions
    # from K*. The only invariant missing from the norms is c.
    norms=sum((G**i for i in labels),sy.zeros(6))
    assert rank5(G-E)==4 and rank5(norms)==1
    assert rank5(norms.row_join(E[:,5]))==2 and G[:,5]==E[:,5]
    print("Ratio",t,"triple and four-label restrictions, matching and global class passed.")

if __name__=="__main__":
    winding_rows()
    for t in cases:
        x,L=characters(t)
        angular(t,x)
        inertia(t,L)
