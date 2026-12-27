"""Checks for F12. Standard library only. Exact where stated, otherwise double precision.

Conventions: vol(D)=D^3, Phi(D)=D^2, so q=Phi(D) has components (1/3) d vol / d t_a.
Intersection numbers are taken from the published examples named below. For a positive
rescaling of h, the inverse squared radius u rescales with h at the same projective point.
"""
from fractions import Fraction as Q
from math import sqrt
import random
random.seed(12)

def phi(K,t):
    n=len(t); return [sum(K[a][b][c]*t[b]*t[c] for b in range(n) for c in range(n)) for a in range(n)]
def form(K,t):
    n=len(t); return [[sum(K[a][b][c]*t[c] for c in range(n)) for b in range(n)] for a in range(n)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def vol(K,t): return dot(phi(K,t),t)
def tensor(n,entries):
    K=[[[0]*n for _ in range(n)] for _ in range(n)]
    for idx,v in entries.items():
        i,j,k=idx
        for p in {(i,j,k),(i,k,j),(j,i,k),(j,k,i),(k,i,j),(k,j,i)}: K[p[0]][p[1]][p[2]]=v
    return K
def close(a,b,e=1e-9): return all(abs(x-y)<=e*(1+abs(x)+abs(y)) for x,y in zip(a,b))

# ---------------------------------------------------------------- example A: a flop
# P^4[4,1,1,1,1] x P^1, h11=2 (arXiv:2108.08309, section 7.1). Phase II differs by 64 flopped curves.
KI =tensor(2,{(0,0,0):2,(0,0,1):4})
KII=tensor(2,{(0,0,0):2,(0,0,1):4,(1,1,1):-64})
def volA(t): return vol(KI if t[1]>=0 else KII,t)
def phiA(t): return phi(KI if t[1]>=0 else KII,t)
def inverseA(q):
    a,b=q
    if 2*a>=b: x=sqrt(b)/2; return (x,(2*a-b)/(8*sqrt(b)))
    c=4*a-b; x=sqrt(c)/2; y=(2*a-c)/(8*sqrt(c)); return (x+4*y,-y)       # X'=X+4Y, Y'=-Y
def MA(q):
    a,b=q
    return sqrt(b)*(6*a-b)/8 if 2*a>=b else sqrt(4*a-b)*(2*a+b)/8
def exampleA():
    # exact: value, Phi and the form D.a.b agree on the flop wall Y=0; the form is nondegenerate there
    w=(Q(1),Q(0)); assert phi(KI,w)==phi(KII,w) and form(KI,w)==form(KII,w)
    f=form(KI,w); assert f[0][0]*f[1][1]-f[0][1]**2==-16
    # exact: D^2=0 on both outer walls of the movable cone
    assert phi(KI,(0,1))==[0,0] and phi(KII,(4,-1))==[0,0]
    lo=hi=0
    for _ in range(4000):
        b=random.uniform(.01,10); a=random.uniform(b/4*1.0001,b*3)        # interior of the dual of the effective cone
        t=inverseA((a,b)); assert t[0]>0 and t[0]+4*t[1]>0                # interior of the movable cone
        assert close(phiA(t),(a,b)) and abs(volA(t)-MA((a,b)))<1e-8*(1+volA(t))
        lo+=t[1]<0; hi+=t[1]>=0
        for _ in range(5):                                                # q.D >= M(q)^(2/3) vol(D)^(1/3)
            y=random.uniform(-1,1); x=random.uniform(max(0,-4*y)+1e-6,6); d=(x,y)
            assert a*x+b*y>=MA((a,b))**(2/3)*volA(d)**(1/3)*(1-1e-12)
        q2=(random.uniform(b/4,b*2),b*random.uniform(.5,1))
        if q2[1]<4*q2[0]:
            s=(a+q2[0],b+q2[1]); assert MA(s)**(2/3)>=(MA((a,b))**(2/3)+MA(q2)**(2/3))*(1-1e-12)
    print(f'A: 4000 charges solved, {hi} attractors in phase I and {lo} in phase II; closed form of M, minimum and superadditivity hold')
    # a flow that crosses the flop: h in phase I, q in phase II
    h=(1.,1.); q=(3.,10.); prev=None; crossings=[]
    for k in range(4001):
        s=k/4000; H=((1-s)*h[0]+s*q[0],(1-s)*h[1]+s*q[1]); t=inverseA(H)
        assert t[0]>0 and t[0]+4*t[1]>0
        if prev and prev[1]>0>=t[1]: crossings.append(s)
        prev=t
    assert len(crossings)==1
    cross=crossings[0]
    assert abs((1-cross)/cross-4)<.02
    assert 1+Q(10,4)==2*(1+Q(3,4))
    print('A: flow h=(1,1) -> q=(3,10) crosses the flop wall once, at r^2 = 4')

# ---------------------------------------------------------------- example B: a divisorial wall
# hypersurface with kappa_112=3, kappa_122=7, kappa_222=14 (arXiv:2212.10573, appendix C.2)
KB=tensor(2,{(0,0,1):3,(0,1,1):7,(1,1,1):14})

def exit_regressions():
    """Theorem 3(b). Compute the first zero of a defining form in exact arithmetic."""
    walls_a=((0,1),(4,-1))
    walls_b=((1,0),(-2,1))

    def ray(h,q,u):
        return tuple(Q(x)+u*y for x,y in zip(h,q))

    def exit_point(h,q,walls):
        assert all(dot(h,e)>0 for e in walls)
        zeros=[-Q(dot(h,e))/dot(q,e) for e in walls if dot(q,e)<0]
        u=min(zeros)  # u=1/r^2 increases inward
        assert u>0 and all(1/u>=1/z for z in zeros)
        assert min(dot(ray(h,q,u/2),e) for e in walls)>0
        H0=ray(h,q,u)
        assert min(dot(H0,e) for e in walls)==0
        assert min(dot(ray(h,q,2*u),e) for e in walls)<0
        return u,H0

    def ma_squared(H):
        a,b=H
        return b*(6*a-b)**2/64 if 2*a>=b else (4*a-b)*(2*a+b)**2/64

    # Unit-volume vacuum, integral charge on the opposite ray. Use 1-2u=t^2.
    vacuum=(Q(1,2),Q(1,4))
    assert volA(vacuum)==1
    h=phiA(vacuum); q=(-3,-2)
    u0,H0=exit_point(h,q,walls_a)
    assert u0==Q(1,2) and H0==(0,0) and ma_squared(H0)==0
    for k in range(1,12):
        t=Q(1,2**k); H=ray(h,q,(1-t*t)/2)
        D=tuple(t*x for x in vacuum)
        assert tuple(phiA(D))==H and volA(D)==t**3
        assert ma_squared(H)==t**6 and tuple(x/t for x in D)==vacuum
    print('3(b) apex: q=(-3,-2), r^2=2, H0=0, Y stays at the unit-volume vacuum (exact)')

    # Nonzero exit of zero volume, even with positive central charge.
    h=(1,1); q=(1,-1)
    u0,H0=exit_point(h,q,walls_a)
    assert u0==1 and H0==(2,0) and ma_squared(H0)==0
    vacuum_ray=(Q(1,2),Q(1,8))
    assert phiA(vacuum_ray)==list(h) and dot(vacuum_ray,q)>0
    last=Q(0)
    for k in range(1,12):
        t=Q(1,2**k); b=t*t; H=ray(h,q,1-b)
        D=(t/2,(4-3*b)/(8*t))
        assert tuple(phiA(D))==H and volA(D)**2==ma_squared(H)
        # Y_2^6 = D_2^6 / vol(D)^2. Its exact expression grows as b^(-4).
        sixth=D[1]**6/volA(D)**2
        assert sixth==(4-3*b)**6/(4096*b**4*(12-7*b)**2) and sixth>last
        last=sixth
    # Both forms can have positive roots. The earliest root gives the larger radius.
    u0,H0=exit_point(h,(-2,-1),walls_a)
    assert u0==Q(3,7)<1 and H0==(Q(1,7),Q(4,7)) and ma_squared(H0)==0
    print('3(b) zero-volume nonzero exits: H0=(2,0) with divergent Y, and (1/7,4/7) with two competing roots (exact)')

    # Positive-volume divisorial exit in B: H0=(5/14)*Phi(0,1).
    h=(1,3); q=(3,4)
    u0,H0=exit_point(h,q,walls_b)
    wall=(0,1); scale=Q(5,14)
    assert u0==Q(1,2) and H0==tuple(scale*x for x in phi(KB,wall))
    assert scale**3*vol(KB,wall)**2==Q(125,14)>0
    # A positive-area boundary charge can have an invertible chamber Jacobian:
    # metric extension alone does not certify an interior limiting scalar.
    jacobian=[[2*x for x in row] for row in form(KB,wall)]
    assert jacobian==[[6,14],[14,28]]
    assert jacobian[0][0]*jacobian[1][1]-jacobian[0][1]*jacobian[1][0]==-28
    reflect=lambda v:(v[1]-v[0],v[1])
    assert reflect(H0)==H0 and reflect(q)==(1,4)
    assert all(dot(reflect(q),e)>0 for e in walls_b)
    print('3(b) positive-volume exit: H0=(5/2,5), M(H0)^2=125/14, Weyl reflection fixes H0 (exact)')
    print('3(c) boundary charge (7,14): chamber Jacobian determinant -28 at (0,1) (exact)')

def outside():
    """PR #42 near-exit checks with the analytic inverse in A and wall class in B."""
    def normalized(q,u):
        H=(1+u*q[0],1+u*q[1])
        m=MA(H)
        return m,[x/m**(1/3) for x in inverseA(H)]

    _,y0=normalized((-1,-1),0)
    m,y=normalized((-1,-1),1-1e-9)
    assert m<1e-12 and close(y,y0,1e-6)
    m,y=normalized((1,-1),1-1e-9)
    assert m<1e-3 and max(map(abs,y))>1e3
    H0=(Q(5,2),Q(5))
    assert H0[1]==2*H0[0] and tuple(H0[0]*x/7 for x in phi(KB,(0,1)))==H0
    print('Near first exit: constant scalar for q=-h, growing scalar for q=(1,-1), finite wall in B')

def exampleB():
    # wall t1=0: a divisor E with q.E = q2-2q1 shrinks to a curve; wall t2=0: D^2 is proportional to (0,1)
    p=phi(KB,(Q(0),Q(1))); assert p==[7,14] and p[1]-2*p[0]==0 and phi(KB,(Q(1),Q(0)))==[0,3]
    for _ in range(3000):
        q1=random.uniform(.01,5); q2=random.uniform(2.0001*q1,12*q1)
        # 6xy+7y^2=q1, 3x^2+14xy+14y^2=q2 with u=x/y: 3q1u^2+(14q1-6q2)u+(14q1-7q2)=0
        A,B,C=3*q1,14*q1-6*q2,14*q1-7*q2; roots=[(-B+e*sqrt(B*B-4*A*C))/(2*A) for e in (1,-1)]
        pos=[u for u in roots if u>0]; assert len(pos)==1
        y=sqrt(q1/(6*pos[0]+7)); assert close(phi(KB,(pos[0]*y,y)),(q1,q2),1e-8)
    print('B: 3000 charges with q2>2q1>0: exactly one attractor in the cone')
    h,q=(Q(1),Q(3)),(Q(3),Q(4)); e=lambda v:v[1]-2*v[0]
    tau=-e(h)/e(q); assert e(q)<0 and tau==Q(1,2); print('B: q=(3,4) lies outside; from h=(1,3) the tension of the string on E vanishes at r^2 =',1/tau)
    w=lambda v:(v[1]-v[0],v[1]); assert w(w(q))==q and e(w(q))>0; print('B: its Weyl image',tuple(int(x) for x in w(q)),'lies inside')

# ---------------------------------------------------------------- example C: h11=3, two divisorial walls
# arXiv:2212.10573, appendix C.5, eq. (C.40): T_a are the dual coordinates, Phi=2T
def TC(t):
    a,b,c=t; return (b*c+c*c, a*c+2*b*c+2*c*c, a*b+b*b+2*a*c+4*b*c+4*c*c)
def JC(t):
    a,b,c=t; return ((0,c,b+2*c),(c,2*c,a+2*b+4*c),(b+2*c,a+2*b+4*c,2*a+4*b+8*c))
def solve(A,y):
    M=[list(r)+[v] for r,v in zip(A,y)]
    for i in range(3):
        p=max(range(i,3),key=lambda r:abs(M[r][i])); M[i],M[p]=M[p],M[i]
        for r in range(3):
            if r!=i:
                k=M[r][i]/M[i][i]; M[r]=[x-k*z for x,z in zip(M[r],M[i])]
    return [M[i][3]/M[i][i] for i in range(3)]
def exampleC():
    for x in ((Q(0),Q(2),Q(3)),(Q(5),Q(1),Q(7))):
        J=JC(x); assert all(J[i][j]==J[j][i] for i in range(3) for j in range(3))
    s=TC((Q(0),Q(2),Q(3))); assert s[1]==2*s[0]
    s=TC((Q(2),Q(0),Q(3))); assert s[2]==2*s[1]
    n=0
    for _ in range(1500):
        T1=random.uniform(.1,3); T2=2*T1+random.uniform(.05,5); T3=2*T2+random.uniform(.05,8); q=(T1,T2,T3)
        t=[1.,1.,1.]; base=TC(t)                                          # follow the straight line of dual coordinates
        for k in range(1,201):
            H=[b+(z-b)*k/200 for b,z in zip(base,q)]
            for _ in range(6):
                r=[z-v for z,v in zip(H,TC(t))]; d=solve(JC(t),r); t=[x+y for x,y in zip(t,d)]
            assert min(t)>0 and close(TC(t),H,1e-8)
        n+=1
    print(f'C: {n} flows from one vacuum stay in the open cone and end at the attractor')

exampleA(); exampleB(); exit_regressions(); outside(); exampleC(); print('all checks passed')
