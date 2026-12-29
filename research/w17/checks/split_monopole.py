"""Exact matrix, generation and radial tests for two smooth sources."""
from fractions import Fraction as Q
from itertools import product
from sympy import Matrix,eye,zeros,diag,trace,kronecker_product,simplify,sinh,cosh,diff,symbols,Rational


def representation():
    e=eye(3)
    S=[Matrix.hat(e[:,i]) for i in range(3)]
    basis=[diag(1,-1,0),diag(0,1,-1)]
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        basis.append(e[:,j]*e[:,k].T+e[:,k]*e[:,j].T)
    def vector(X):
        assert X==X.T and not trace(X)
        v=Matrix([X[0,0],-X[2,2],X[1,2],X[2,0],X[0,1]])
        assert X==sum((x*b for x,b in zip(v,basis)),zeros(3))
        return v
    g=Matrix(5,5,lambda i,j:trace(basis[i]*basis[j]))
    T=[Matrix.hstack(*(vector(s*b-b*s) for b in basis)) for s in S]
    R=[Matrix.hstack(*(b[:,i] for b in basis)) for i in range(3)]
    Rt=[g.inv()*r.T for r in R]
    ant=lambda a,b:a*b+b*a
    D=[ant(s,S[2]) for s in S]
    E=[-ant(t,T[2])/3 for t in T]
    for i,j in product(range(3),repeat=2):
        assert S[i]*R[j]-R[j]*T[i]==sum((S[i][k,j]*R[k] for k in range(3)),zeros(3,5))
    for H,W,Z in [(S,D,e),(T,E,g)]:
        n=Z.rows
        assert all(h.T*Z+Z*h==zeros(n) for h in H)
        assert all(w.T*Z==Z*w for w in W)
        assert sum((h*h for h in H),zeros(n))==-(2 if n==3 else 6)*eye(n)
        assert sum((h*w-w*h for h,w in zip(H,W)),zeros(n))==zeros(n)
    for A,B in [(S,R),(R,T)]:
        assert sum((a*b for a,b in zip(A,B)),zeros(3,5))==zeros(3,5)
    assert sum((a*b for a,b in zip(R,Rt)),zeros(3))==Rational(5,3)*eye(3)
    assert sum((a*b for a,b in zip(Rt,R)),zeros(5))==eye(5)
    assert sum((a*b for a,b in zip(D,R)),zeros(3,5))==-R[2]
    assert sum((a*b for a,b in zip(R,E)),zeros(3,5))==-R[2]
    return S,T,R,Rt,D,E


def rank_brackets(gens):
    n=gens[0].rows
    p=101
    def sparse(A):
        def val(x):
            q=Q(x)
            return q.numerator*pow(q.denominator,-1,p)%p
        return {(i,j):val(x) for (i,j),x in A.todok().items() if x}
    basis={}
    queue=[]
    def add(v):
        v={k:x%p for k,x in v.items() if x%p}
        while v:
            k=min(v)
            if k not in basis:
                t=pow(v[k],-1,p)
                basis[k]={q:(x*t)%p for q,x in v.items()}
                queue.append(basis[k])
                break
            b=v[k]
            for s,y in basis[k].items():
                c=(v.get(s,0)-b*y)%p
                if c:
                    v[s]=c
                else:
                    v.pop(s,None)
    def bracket(a,b):
        out={}
        for (i,j),x in a.items():
            for (k,l),y in b.items():
                if j==k:
                    out[i,l]=out.get((i,l),0)+x*y
                if l==i:
                    out[k,j]=out.get((k,j),0)-x*y
        return out
    gg=[sparse(kronecker_product(a,b)) for b in [eye(n)]+gens
        for a in (Matrix([[0,1],[0,0]]),Matrix([[0,0],[1,0]]))]
    for x in gg:
        add(x)
    for x in queue:
        for y in gg:
            add(bracket(x,y))
        if len(basis)==4*n*n-1:
            break
    return len(basis)


def generate(data):
    S,T,R,Rt,D,E=data
    # i=10 mod 101. A single full-rank evaluation suffices for generic rank.
    r3=rank_brackets([10*s for s in S]+D)
    r5=rank_brackets([10*t for t in T]+E)
    full_D=[diag(d,e) for d,e in zip(D,E)]
    full_S=[(10*s).row_join(r).col_join(rt.row_join(10*t)) for s,t,r,rt in zip(S,T,R,Rt)]
    r8=rank_brackets(full_S+full_D)
    print("Holonomy generation ranks",r3,r5,r8)
    assert (r3,r5,r8)==(35,99,255)
    def central(mats):
        m=mats[0].rows
        eq=[kronecker_product(a,eye(m))-kronecker_product(eye(m),a.T) for a in mats]
        return m*m-Matrix.vstack(*eq).rank()
    assert central(full_D)==2


def radial():
    r,v=symbols("r v",positive=True)
    f=v*cosh(v*r)/sinh(v*r)-1/r
    k=v*r/sinh(v*r)
    assert simplify(diff(k,r)+f*k)==0
    assert simplify(diff(f,r)-(1-k*k)/r**2)==0
    q=(Q(1,2),)*16
    b=q[:6]+tuple(-x for x in q[6:])
    for sign,w in [(1,3),(-1,5)]:
        a=tuple(x+sign*y for x,y in zip(q,b))
        assert a==(1,)*6+(0,)*10 if sign==1 else a==(0,)*6+(1,)*10
        assert sum(x*y for x,y in zip(a,q))/4==Q(w,4)


if __name__=="__main__":
    generate(representation())
    radial()
    print("Moment equations, current closure, stabilizer, monopole and quarter charges passed.")
