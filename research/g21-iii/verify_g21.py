#!/usr/bin/env python3
"""Rigorous Kummer period certificate. Python 3.9+, standard library only."""
from math import comb, gcd
from sys import argv
if not __debug__:
    raise RuntimeError('run without -O')
# The second run only changes precision, Taylor order and subdivision.
variant = __name__ == '__main__' and argv[1:] == ['--refine']
if __name__ == '__main__' and argv[1:] and not variant:
    raise SystemExit('usage: python3 verify_g21.py [--refine]')
Q = 1 << (376 if variant else 320)
N = 56 if variant else 48
FACTOR = 9 if variant else 7

def ceil(n,d):
    return (n+d-1)//d

class B:
    """Complex l1 ball. Center coordinates and radius in units 1/Q."""
    __slots__ = ('x','y','r')
    def __init__(self,x,y=0,r=0):
        self.x,self.y,self.r=x,y,r
    def size(self):
        return abs(self.x)+abs(self.y)+self.r
    def lower(self):
        return max(abs(self.x),abs(self.y))-self.r
    def __neg__(self):
        return B(-self.x,-self.y,self.r)
    def __add__(a,b):
        return B(a.x+b.x,a.y+b.y,a.r+b.r)
    def __sub__(a,b):
        return B(a.x-b.x,a.y-b.y,a.r+b.r)
    def __mul__(a,b):
        err=ceil(a.size()*b.r+(abs(b.x)+abs(b.y))*a.r,Q)+2
        return B((a.x*b.x-a.y*b.y)//Q,(a.x*b.y+a.y*b.x)//Q,err)
    def times(a,n):
        return B(a.x*n,a.y*n,a.r*abs(n))
    def div(a,n):
        assert n>0
        return B(a.x//n,a.y//n,ceil(a.r,n)+2)
    def inv(a):
        den=a.x*a.x+a.y*a.y
        assert a.lower()>0
        z=B(a.x*Q**2//den,-a.y*Q**2//den)
        return B(z.x,z.y,ceil(2*Q*(ONE-a*z).size(),a.lower()))
    def widen(a,e):
        return B(a.x,a.y,a.r+e)
    def __repr__(a):  # display only
        # The radius refers to the internal center, before printing.
        return '(%+.12f%+.12fi, internal radius %.2g)'%(a.x/Q,a.y/Q,a.r/Q)

ZERO,ONE,I=B(0),B(Q),B(0,Q)
def mul(*args):
    p=ONE
    for a in args: p=p*a
    return p
def root():
    c=[1,2,31,-4,31,2,1]
    z=B(-36*Q,-178*Q).div(1000)
    def coefficient(j):
        return sum((mul(*([z]*(i-j))).times(c[i]*comb(i,j))
                    for i in range(j,7)),ZERO)
    for _ in range(8):
        u=z-coefficient(0)*coefficient(1).inv()
        z=B(u.x,u.y)
    # Rouche with Euclidean radius 1/r, then enlarge to an l1 ball.
    r=1<<280
    assert coefficient(1).lower()*r**5 > sum(
        coefficient(j).size()*r**(6-j) for j in (0,2,3,4,5,6))
    z=z.widen(2*Q//r)
    assert (z-B(-36*Q,-178*Q).div(1000)).size()*1000 < Q
    return z

ell=root()
a=ell*ell
def mu(x):
    return -(x.times(3)+ONE)*(x+ONE.times(3)).inv()
m=mu(ell)
k=-(a+ONE.times(3))*(a.times(3)+ONE).inv()
p=B(-50*Q,-120*Q).div(1000)
points=[ONE,ZERO,a,m]
radii=[200,7,7,60]

def poly(*factors):
    out=[ONE]
    for f in factors:
        new=[ZERO]*(len(out)+len(f)-1)
        for i,u in enumerate(out):
            for j,v in enumerate(f):
                new[i+j]=new[i+j]+u*v
        out=new
    return out

def polynomials(z,g,l):
    # Local variable s: u=z+g*s. D(s)Y'=P(s)Y, D(0)=1.
    M=mu(l)
    A=[z,g]; C=[z-ONE,g]; E=[z-l*l,g]; F=[z-M,g]; R=[z+l*M,g]
    D=poly(A,C,E,F)
    inv=D[0].inv()
    D=[ONE]+[v*inv for v in D[1:]]
    f=g*inv.div(4)
    H=poly([f],C,E,[F[0]+z.times(2),g.times(3)])
    T=poly([f],R)
    U=poly([-f],C,C,C,E,R)
    return D,H,T,U

def solution(z,g,l):
    D,H,T,U=polynomials(z,g,l)
    W=(1+ceil(z.size(),Q))**2
    def norm(f):
        return sum(v.size()*(2**j) for j,v in enumerate(f))
    dep=norm(D)-Q
    row=norm(H)+max(W*norm(T),ceil(norm(U),W))
    if dep*(N+1)+2*row >= Q*(N+1):
        return None
    out=[]
    for c,d in ((ONE,ZERO),(ZERO,ONE)):
        X,Y=[c],[d]
        for n in range(N):
            u=v=ZERO
            for j in range(min(n,3)+1):
                u=u-H[j]*X[n-j]
                v=v+H[j]*Y[n-j]
            for j in range(min(n,1)+1):
                u=u+T[j]*Y[n-j]
            for j in range(min(n,5)+1):
                v=v+U[j]*X[n-j]
            for j in range(1,min(n,4)+1):
                h=D[j].times(n+1-j)
                u=u-h*X[n+1-j]
                v=v-h*Y[n+1-j]
            X.append(u.div(n+1))
            Y.append(v.div(n+1))
        # For q>N, |coefficient q|_W <= R*2^(N-q)/Q, by induction.
        R=max(ceil(max(X[N-j].size(),ceil(Y[N-j].size(),W)),2**j)
              for j in range(6))
        out.append((sum(X,ZERO).widen(R),sum(Y,ZERO).widen(W*R),X,R))
    return out

def integrate(x,y):
    _,_,X,A=x
    _,_,Y,C=y
    acc=ZERO
    for n in range(N+1):
        s=ZERO
        for i in range(n+1):
            s=s+X[i]*Y[n-i]
        acc=acc+s.div(n+1)
    def norm(F,w):
        return sum(t.size()*w**i for i,t in enumerate(F))
    drop=ceil(norm(X,4)*norm(Y,4),Q*4**(N+1))
    return acc.widen(drop+ceil(A*C+A*norm(Y,1)+C*norm(X,1),Q))

def tr(M):
    return tuple(zip(*M))
def mm(A,B):
    return [[sum((x*y for x,y in zip(row,col)),ZERO) for col in tr(B)] for row in A]
def plus(A,B):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(A,B)]
def step(z,h,depth=0):
    assert depth<24
    if h.size()*FACTOR < min((z-u).lower() for u in points):
        X=solution(z,h,ell)
        Y=solution(z*a.inv(),h*a.inv(),k)
        if X and Y:
            yield tr([r[:2] for r in X]),tr([r[:2] for r in Y]),[
                [h*integrate(x,y) for y in Y] for x in X]
            return
    half=h.div(2)
    yield from step(z,half,depth+1)
    yield from step(z+half,half,depth+1)

Id=[[ONE,ZERO],[ZERO,ONE]]
def loop(j):
    t=points[j]
    r=B(Q*radii[j]).div(1000)
    path=[p]+[t+r*x for x in (-I,ONE,I,-ONE,-I)]+[p]
    A,C,D=Id,Id,[[ZERO,ZERO],[ZERO,ZERO]]
    count=0
    for x,y in zip(path,path[1:]):
        for F,G,L in step(x,y-x):
            D=plus(D,mm(mm(tr(A),L),C))
            A,C=mm(F,A),mm(G,C)
            count+=1
    print('loop',j,'steps',count,flush=True)
    return A,C,D

def determinant(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inverse(A):
    s=determinant(A).inv()
    return [[s*A[1][1],-s*A[0][1]],[-s*A[1][0],s*A[0][0]]]

def basis(F,n,expected):
    D=[plus(M,[[-ONE,ZERO],[ZERO,-ONE]]) for M in F]
    P=mm(D[1],D[2])
    u=-P[0][0]-P[1][1]
    assert (u-ONE.times(n)).size()*1000<Q
    v=[[r[0]] for r in D[1]]
    w=mm(D[2],v)
    V=[[x[0],y[0].div(n)] for x,y in zip(v,w)]
    for M,E in zip(F,expected):
        U=mm(mm(inverse(V),M),V)
        assert max((x-ONE.times(y)).size() for x,y in zip(flat(U),E))*1000<Q
    print('trace test',n,'and integral monodromies passed')
    return V

def flat(M):
    return [x for row in M for x in row]
A=[(1,0,6,1),(1,-1,0,1),(1,0,2,1),(1,-2,0,1)]
C=[(5,-2,8,-3),(1,-1,0,1),(1,0,6,1),(7,-2,18,-5)]
alpha=[(0,0,0,0),(0,-1,-1,-2),(0,0,1,0),(-1,-1,0,1)]
beta=[(0,-1,-3,1),(0,1,1,2),(0,-1,0,0),(1,0,0,-2)]
def endpoints(V):
    out=[]
    for x,y,v in zip(A,C,V):
        out.append(v)
        out.append(tuple(-sum(x[2*i+r]*y[2*j+s]*v[2*r+s]
                             for r in range(2) for s in range(2))
                         for i in range(2) for j in range(2)))
    assert all(sum(col)==0 for col in zip(*out))
    return out
def pair(x,y):
    return x[0]*y[3]-x[1]*y[2]-x[2]*y[1]+x[3]*y[0]

def matrix_checks(group,widths):
    # Including the inverse of the total transport (the loop at infinity).
    a,b,c,d=1,0,0,1
    for u,v,w,z in group:
        a,b,c,d=u*a+v*c,u*b+v*d,w*a+z*c,w*b+z*d
    for (u,v,w,z),n in zip(group+[(d,-b,-c,a)],widths):
        assert u*z-v*w==1 and u+z==2
        assert gcd(u-1,v,w,z-1)==n

def index():
    matrix_checks(A,[6,1,2,2,1])
    matrix_checks(C,[2,1,6,2,1])
    x,y=endpoints(alpha),endpoints(beta)
    n=sum(pair(x[r],y[s])-pair(x[s],y[r]) for s in range(8) for r in range(s))
    assert abs(n)==4
    assert sum(pair(x[r],y[s]) for s in range(8) for r in range(s))==-8
    for i in (0,1):
        assert sum(pair(x[r],y[r]) for r in range(i,8,2))==6
    print('absolute intersection downstairs',abs(n))

def domain(tau):
    words=[[0,0],[0,-3],[1,2,0],[1,3],[0,0],[1,1],[0]]
    j=0
    for d in (1,2,4):
        h=4//d
        for t in range(h):
            z=(tau.times(d)+ONE.times(t)).div(h)
            word=words[j]
            z=z-ONE.times(word[0])
            for b in word[1:]:
                z=-z.inv()-ONE.times(b)
            # Interior of the modular domain and off the imaginary axis.
            x=abs(z.x)-z.r
            y=z.y-z.r
            assert y>0 and 100*x>Q and 100*(abs(z.x)+z.r)<46*Q
            assert 10000*(x*x+y*y)>106**2*Q*Q
            print('d,h,t',d,h,t,'reduced',z)
            j+=1
    assert j==7
def geometry():
    # The rational sectors in the proof follow from these enclosures.
    for z,x,y in [(a,-31,12),(m,-311,161)]:
        assert x*Q<1000*(z.x-z.r) and 1000*(z.x+z.r)<(x+1)*Q
        assert y*Q<1000*(z.y-z.r) and 1000*(z.y+z.r)<(y+1)*Q
    assert ell.x+ell.r<0 and ell.y+ell.r<0 and ell.size()<Q
    for j,t in enumerate(points):
        r=B(Q*radii[j]).div(1000)
        for dx in (r,-r):
            for dy in (r,-r):
                z=t+dx+I*dy-p
                x,y,e=z.x,z.y,z.r
                assert [x>e and 2*(y+e)<x-e,
                        x>e and x+e<2*(y-e) and y+e<4*(x-e),
                        x>e and 4*(x+e)<y-e,
                        x<-e and y>e][j]
        q=t-I*r-p
        if j==0:
            assert q.x-q.r>abs(q.y)+q.r
        else:
            assert q.y>q.r

def reflection(tau):
    # Independent of the modular reductions. Compare squared lengths.
    z0=B(401*Q,5951*Q).div(10000)
    assert (tau-z0).size()*50000<Q
    assert 0<8*(tau.x-tau.r) and 8*(tau.x+tau.r)<Q
    assert 7*(tau.y-tau.r)>4*Q and 6*(abs(tau.x)+tau.r)<Q
    exact=[3495202,78140808,223936818,34556768,69080050,15532728]
    for b in range(1,7):
        assert min(abs((10000*c+401*b)**2+(5951*b)**2-16*10**8)
                   for c in range(-4,5))==exact[b-1]>3000000
    print('length test passed')

def main():
    print('ell',ell)
    geometry()
    index()
    F,G,L=zip(*(loop(j) for j in range(4)))
    U,V=basis(F,2,A),basis(G,6,C)
    values=[flat(mm(mm(tr(U),M),V)) for M in L]
    def period(W):
        return sum((x.times(y) for x,y in zip(flat(values),flat(W))),ZERO)
    x,y=period(alpha),period(beta)
    print('scaled periods',x,y)
    tau=y*x.inv()
    print('ratio',tau)
    assert (tau-B(40113893*Q,595097293*Q).div(10**9)).size()*10**9<Q
    reflection(tau)
    domain(tau)
    print('PASS: all seven candidates have nonreal j.')
if __name__=='__main__':
    main()
