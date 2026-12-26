#!/usr/bin/env python3
"""Independent G21 check. Run python3 check_elliptic_integrals.py with mpmath and sympy >= 1.14.
All topology here is exact. Elliptic-integral continuation and quadrature are
numerical cross-checks, independent of the Taylor certificate in the paper.
"""
from math import gcd
if not __debug__: raise RuntimeError("run without -O")
import sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp, smith_normal_form
from mpmath import mp

mp.dps = 55
ii = mp.j
num = mp.mpf
p = mp.mpc('-.05','-.12')
ell = mp.findroot(lambda x: x**6+2*x**5+31*x**4-4*x**3+31*x**2+2*x+1,
                  mp.mpc('-.036','-.178'))
L = ell*ell
M = -(3*ell+1)/(ell+3)
k = -(3+L)/(1+3*L)
centers = (mp.mpf(1),mp.mpf(0),L,M)
radii = tuple(map(num, ('.2','.007','.007','.06')))
alpha = sp.Matrix([0,0,0,0, 0,-1,-1,-2, 0,0,1,0, -1,-1,0,1])
beta = sp.Matrix([0,-1,-3,1, 0,1,1,2, 0,-1,0,0, 1,0,0,-2])

def periods(t,par,with_x=False):
    """Take the larger nonzero root R. Put m = (other root)/R.
    The cycles are the lifts of doubled segments [0,m] and [m,1]
    in x/R. This is a local basis, subject to integral basis changes.
    """
    q,scale = par
    u=t/scale
    A=u*u+3*(q+1)*u+q
    B=(u-1)**3*(u-q*q)
    delta=mp.sqrt(A*A-B)
    R=max((-A+delta,-A-delta), key=abs)
    m=B/(R*R)
    c=4/mp.sqrt(R)
    x,y=c*mp.ellipk(m), ii*c*mp.ellipk(1-m)
    if with_x:
        return mp.matrix([[x,y],[R*(x-c*mp.ellipe(m)),ii*c*R*mp.ellipe(1-m)]])
    return x,y

surfaces=((ell,num(1)),(k,L))
ident=(1,0,0,1)

def mul(U,V):
    a,b,c,d=U
    e,f,g,h=V
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def step(prev,next_pair):
    """Match nearby bases by real-linear coordinates, then round to integers."""
    x,y=next_pair
    z,w=prev
    det=x.real*y.imag-y.real*x.imag
    coords=((z.real*y.imag-z.imag*y.real)/det,(w.real*y.imag-w.imag*y.real)/det,
            (x.real*z.imag-x.imag*z.real)/det,(x.real*w.imag-x.imag*w.real)/det)
    U=tuple(int(mp.nint(a)) for a in coords)
    a,b,c,d=U
    if a*d-b*c!=1 or max(abs(v-r) for v,r in zip(coords,U))>num('.15'):
        return None
    return U

class Transport:
    def __init__(self):
        self.old=[periods(p,par) for par in surfaces]
        self.t=p
        self.trans=[ident,ident]
    def move(self,t,depth=0):
        pts=[periods(t,par) for par in surfaces]
        changes=[step(pair,new) for pair,new in zip(self.old,pts)]
        if None in changes:
            assert depth<25
            self.move((t+self.t)/2,depth+1)
            return self.move(t,depth+1)
        self.trans=[mul(ch,tr) for ch,tr in zip(changes,self.trans)]
        self.old,self.t=pts,t
        return [(x*a+y*c,x*b+y*d) for (x,y),(a,b,c,d) in zip(pts,self.trans)]

def panels(a,b,cut):
    mid=(a+b)/2
    if abs(a-b) > cut*min(abs(mid-c) for c in centers):
        yield from panels(a,mid,cut)
        yield from panels(mid,b,cut)
    else:
        yield a,b

def integrate(order,polygon,scale,cut):
    """New paths. Stems along center rays, regular polygons with smaller radii."""
    absc,weight=mp.gauss_quadrature(order,'legendre')
    nodes=[((x+1)/2,w/2) for x,w in zip(absc,weight)]
    data=[]
    for c,r in zip(centers,radii):
        offset=scale*r*(p-c)/abs(p-c)
        path=[p]+[c+offset*mp.expjpi(num(2*j)/polygon) for j in range(polygon)]+[c+offset,p]
        state=Transport()
        D=[0]*4
        for u,v in zip(path,path[1:]):
            for a,b in panels(u,v,cut):
                for x,w in nodes:
                    X,Y=state.move(a+x*(b-a))
                    for j in range(4):
                        D[j]+=(b-a)*w*X[j//2]*Y[j%2]
        state.move(p)
        data.append(([sp.Matrix(2,2,T) for T in state.trans],mp.matrix([D[:2],D[2:]])))
    return data

def mp_mat(B):
    return mp.matrix([[int(x) for x in row] for row in B.tolist()])

def normalize(data,idx,n):
    mon=[T[idx] for T,D in data]
    N=mon[1]-sp.eye(2)
    d=next(v for v in N.columnspace())
    d=d/gcd(*d)
    S=d.row_join((mon[2]-sp.eye(2))*d/n)
    assert all(x.is_Integer for x in S) and abs(S.det())==1
    W=periods(p,surfaces[idx],True)
    fac=(mp_mat(S.inv()*N)*W**(-1))[0,0]
    return S, [S.inv()*T*S for T in mon], fac

def inter(T,w,v):
    """Intersect two chord fans, with distinct hubs, inside the base disk.
    A label exits at its boundary point and starts at the hub. Point order
    for each petal is A+, B+, B-, A-. Only alternating chords intersect.
    The sign uses the orientation from the hub to the endpoint of each chord.
    """
    B=sp.kronecker_product(sp.Matrix([[0,1],[-1,0]]),sp.Matrix([[0,1],[-1,0]]))
    def arms(vec,offs):
        ans=[]
        for j,U in enumerate(T):
            lab=vec[4*j:4*j+4,:]
            ans += [(4*j+offs[0],lab),(4*j+offs[1],-U*lab)]
        assert sum((y for x,y in ans),sp.zeros(4,vec.cols))==sp.zeros(4,vec.cols)
        return ans
    def cross(A,B,C,D):
        inside=lambda z: 0<(z-A)%16<(B-A)%16
        return int(inside(C))-int(inside(D))
    def calc(h,g):
        P=arms(w,[0,3])
        Q=arms(v,[1,2])
        return sum((2*cross(P[h][0],a,Q[g][0],b)*(c.T*B*d)
                   for a,c in P for b,d in Q if a!=P[h][0] and b!=Q[g][0]),sp.zeros(w.cols,v.cols))
    pairing=calc(0,0)
    assert all(pairing==calc(h,g) for h in range(8) for g in range(8))
    return pairing


def check_topology(A,C):
    T=[sp.kronecker_product(a,c) for a,c in zip(A,C)]
    for group in (A,C):
        print('Normalized integral monodromies', [B.tolist() for B in group])
        inf=(group[3]*group[2]*group[1]*group[0]).inv()
        assert inf.trace()==2 and gcd(*(inf-sp.eye(2)))==1
    E=sp.Matrix.hstack(*(U-sp.eye(4) for U in T))
    assert E*alpha==E*beta==sp.zeros(4,1)
    D,U,V=smith_normal_decomp(E,domain=sp.ZZ)
    assert U*E*V==D and D.rank()==4 and abs(V.det())==1
    K=V[:,4:]
    # Evaluate the chord formula on all 12 nullspace generators at once.
    G=inter(T,K,K)
    assert G==-G.T
    assert list(smith_normal_form(G,domain=sp.ZZ).diagonal())==[4,4]+[0]*10
    a,b=(V.inv()*u for u in [alpha,beta])
    a=a[4:,:]
    b=b[4:,:]
    g=(a.T*G*b)[0]
    assert abs(g)==4
    print('Pairing by oriented chords', g, '  Smith invariants of pushforwards 4,4,0^10')
    return K,(G*b)/g,(-G*a)/g

def solve(data,check):
    S,A,x=normalize(data,0,2)
    R,C,y=normalize(data,1,6)
    assert [list(T) for T in A]==[[1,0,6,1],[1,-1,0,1],[1,0,2,1],[1,-2,0,1]]
    assert [list(T) for T in C]==[[5,-2,8,-3],[1,-1,0,1],[1,0,6,1],[7,-2,18,-5]]
    vals=[z for _,D in data for z in mp_mat(S.T)*D*mp_mat(R)]
    def P(v):
        return mp.fsum(int(a)*z for z,a in zip(vals,v))
    u,v=P(alpha),P(beta)
    print('Integral-basis periods',mp.nstr(u,33),mp.nstr(v,33))
    print('Rescaled periods',mp.nstr(x*y*u,33),mp.nstr(x*y*v,33))
    print('Ratio',mp.nstr(v/u,33))
    assert abs(v/u-mp.mpc('.040113893','.595097293'))<num('1e-9')
    assert abs(x*y*u-mp.mpc('4.144601619247','-4.104217373057'))<num('1e-12')
    assert abs(x*y*v-mp.mpc('2.608664753664','2.301805068597'))<num('1e-12')
    if check:
        K,qa,qb=check_topology(A,C)
        assert all(r.is_Integer for r in list(qa)+list(qb))
        err=max(abs(P(K[:,j])-u*int(qa[j])-v*int(qb[j])) for j in range(K.cols))/abs(u)
        print('Largest relative residual of all graph periods',mp.nstr(err,5))
        assert err<num('1e-29')
        images=[1728*mp.kleinj((j+d*(v/u))/h) for d in (1,2,4) for h in [4//d] for j in range(h)]
        print('Minimum |Im j| in seven candidates',mp.nstr(min(abs(z.imag) for z in images),20))
        assert min(abs(z.imag) for z in images)>413
    return u,v

def exact_checks():
    x,u,b=sp.symbols('x u b')
    A=u**2+3*(b+1)*u+b
    B=(u-1)**3*(u-b**2)
    h=(2*A*A.diff(u)-B.diff(u))/(4*(A**2-B))
    r=(A*B.diff(u)-2*B*A.diff(u))/(4*B*(A**2-B))
    mu=-(3*b+1)/(b+3)
    assert sp.factor(h-1/(4*u)-1/(2*(u-mu)))==0
    assert sp.factor(r-(u+b*mu)/(4*u*(u-1)*(u-b**2)*(u-mu)))==0
    H=x**3+2*A*x**2+B*x
    T=sp.Matrix([1,x])
    K=sp.Matrix([(-2*h-4*A*r)*x-2*r*x**2,2*B*r*x-2*h*x**2])
    N=sp.Matrix([[-h,r],[-B*r,h]])
    ident=-H.diff(u)*T-2*H*N*T-2*H*K.diff(x)+K*H.diff(x)
    assert all(sp.factor(w)==0 for w in ident)
    gaps=[min(abs((10000*c+401*j)**2+(5951*j)**2-16*10**8) for c in range(-4,5))
          for j in range(1,7)]
    assert gaps==[3495202,78140808,223936818,34556768,69080050,15532728]
    print('Exact differential identity and six squared-distance gaps passed.')

if __name__=='__main__':
    exact_checks()
    print('ell =',mp.nstr(ell,30))
    a,b=solve(integrate(18,8,num('.8'),num('.75')),False)
    c,d=solve(integrate(27,11,num('.625'),num('.54')),True)
    print('Discrepancy between period ratios',mp.nstr(abs(b/a-d/c),6))
    assert abs(b/a-d/c)<num('1e-23')
