"""G05: exact checks for papers/semisimple-duality.pdf (standard library only).

String charge lattice of F-theory on a rational elliptic surface B: I_{1,9} with basis l,e1..e9,
form diag(1,-1^9), canonical class K=-3l+sum e_i, fibre class f=-K, f.f=0.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd
N=10; G=[1]+[-1]*9
dot=lambda x,y: sum(g*a*b for g,a,b in zip(G,x,y))
def e(i): return tuple(int(j==i) for j in range(N))
add=lambda x,y,c=1: tuple(a+c*b for a,b in zip(x,y))
f=(3,)+(-1,)*9; K=tuple(-c for c in f)
alpha=[add(add(add(e(0),e(1),-1),e(2),-1),e(3),-1)]+[add(e(i),e(i+1),-1) for i in range(1,9)]
O=e(9)                                                     # zero section
mat=lambda F: [list(c) for c in zip(*[F(e(j)) for j in range(N)])]
mul=lambda A,B: [[sum(A[i][k]*B[k][j] for k in range(N)) for j in range(N)] for i in range(N)]
I=[[int(i==j) for j in range(N)] for i in range(N)]
app=lambda A,x: tuple(sum(A[i][j]*x[j] for j in range(N)) for i in range(N))
isom=lambda A: all(dot(app(A,e(i)),app(A,e(j)))==dot(e(i),e(j)) for i in range(N) for j in range(N))
def rank(M):
    M=[[Q(x) for x in r] for r in M]; r=0
    for c in range(len(M[0])):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]: q=M[i][c]/M[r][c]; M[i]=[a-q*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
def nullvec(M):
    """basis vector of a one-dimensional kernel"""
    n=len(M[0]); M=[[Q(x) for x in r] for r in M]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; M[r]=[x/M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i!=r: M[i]=[a-M[i][c]*b for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
    fr=[c for c in range(n) if c not in piv]; assert len(fr)==1; v=[Q(0)]*n; v[fr[0]]=Q(1)
    for i,c in enumerate(piv): v[c]=-M[i][fr[0]]
    return v
def trans(u):
    """Eichler transvection of the null vector f, u orthogonal to f"""
    assert dot(u,f)==0 and dot(u,u)%2==0
    return mat(lambda x: add(add(x,u,dot(x,f)),f,-dot(x,u)-dot(x,f)*(dot(u,u)//2)))
def main():
    assert dot(K,K)==0 and all(dot(a,a)==-2 and dot(a,f)==0 for a in alpha) and dot(O,O)==-1 and dot(O,K)==-1
    # affine E8: null combination equals f with marks 3;1..  (marks solved from the Gram matrix)
    gram=[[dot(a,b) for b in alpha] for a in alpha]; m=nullvec(gram); s=min(x for x in m); m=[x/s for x in m]
    assert tuple(sum(c*a[i] for c,a in zip(m,alpha)) for i in range(N))==f and sorted(m)==[1,2,2,3,3,4,4,5,6]
    print('affine E8 marks',[int(x) for x in m],'sum m_i alpha_i = f')
    fin=[a for a in alpha if dot(a,O)==0]; assert len(fin)==8
    g8=[[-dot(a,b) for b in fin] for a in fin]
    def det(M):
        M=[[Q(x) for x in r] for r in M]; d=Q(1)
        for c in range(len(M)):
            p=next(i for i in range(c,len(M)) if M[i][c]); 
            if p!=c: M[c],M[p]=M[p],M[c]; d=-d
            d*=M[c][c]
            for i in range(c+1,len(M)): q=M[i][c]/M[c][c]; M[i]=[a-q*b for a,b in zip(M[i],M[c])]
        return d
    assert det(g8)==1; print('roots orthogonal to f and the zero section: E8, determinant 1')
    T=[trans(a) for a in fin]
    for A in T:
        assert isom(A) and app(A,f)==f and sum(A[i][i] for i in range(N))==N
        D=[[A[i][j]-I[i][j] for j in range(N)] for i in range(N)]; D2=mul(D,D)
        assert any(any(r) for r in D2) and not any(any(r) for r in mul(D2,D))
        s=app(A,O); assert dot(s,s)==-1 and dot(s,f)==1
    assert all(mul(A,B)==mul(B,A) for A in T for B in T)
    assert mul(T[0],T[1])==trans(add(fin[0],fin[1]))
    print('eight commuting isometries fixing f, unipotent of index 3, trace 10, sending sections to sections')
    M=[[A[i][j]-I[i][j] for j in range(N)] for A in T for i in range(N)]
    assert rank(M)==9; v=nullvec(M); c=v[0]/f[0]; assert all(x==c*y for x,y in zip(v,f))
    print('common fixed space = span(f); f.f = 0, so f lies in every invariant hyperplane: no invariant complement')
    # translations are products of reflections: t_a = s_{a'} s_a with a'=f-a
    refl=lambda a: mat(lambda x: add(x,a,dot(x,a)))
    for a in fin:
        P=mul(refl(add(f,a,-1)),refl(a)); assert P in (trans(a),trans(tuple(-x for x in a)))
    # fundamental simplex: J.alpha_i>=0, J.O>=0
    F=alpha+[O]; verts=[]
    for k in range(N):
        v=nullvec([[G[j]*F[i][j] for j in range(N)] for i in range(N) if i!=k]); s=dot(v,F[k]); v=[x/s for x in v]
        n=dot(v,v); assert n>=0 and v[0]>0; verts.append((k,n))
    print('vertices of the simplex: norms',[str(n) for _,n in verts],' ideal vertices:',sum(n==0 for _,n in verts))
    assert rank(F)==10
    # Coxeter data
    print('angles with the wall J.O=0:',[ (i,dot(a,O)) for i,a in enumerate(alpha) if dot(a,O)])
    # anomaly count for the smooth Schoen model
    Tn,H,V=9,19+1,8; assert H-V==273-29*Tn; print('H-V =',H-V,'= 273-29T at T=9; a.a = 9-T =',9-Tn)
    # orbit of a string charge: O spans everything, f spans a line
    orb=[O]+[app(A,O) for A in T]+[app(mul(A,A),O) for A in T]; assert rank(orb)==10; print('orbit of the E-string charge spans the lattice over Q; orbit of f is {f}')
main()
