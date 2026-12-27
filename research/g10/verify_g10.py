"""G10: numerical checks for papers/conifold-geodesics.pdf.

The proof is analytic and does not use this file.  The checks are
 1. the exact Weil-Petersson metric of the mirror quintic near its conifold point, from hypergeometric
    series and the unique Hermitian form invariant under both monodromies;
 2. two geodesics on one sheet of the infinite cover with the same end points, and the tie between a
    smooth geodesic and the path through the conifold point;
 3. a separate Clairaut quadrature for the logarithmic model, also used for the asymptotic constants.
Needs mpmath, numpy and scipy.  Floating point throughout: diagnostics, not certified enclosures.
"""
import sys
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq, minimize_scalar
import warnings; warnings.filterwarnings('ignore')   # round-off notices from quad at the tolerance floor
mp.mp.dps=40
A=[mp.mpf(k)/5 for k in (1,2,3,4)]
N=260

# ---------- periods.  x=psi^{-5}, y=1-x.  Operator: th^4 - x prod(th+a), th=x d/dx ----------
def mul(p,q): return [sum(p[i]*q[k-i] for i in range(k+1)) for k in range(4)]
def frobenius0():
    out=[[mp.mpf(1),0,0,0]]; cur=out[0]
    for n in range(N):
        for a in A: cur=mul(cur,[n+a,1,0,0])
        m=mp.mpf(n+1)
        for _ in range(4): cur=mul(cur,[1/m,-1/m**2,1/m**3,-1/m**4])
        out.append(cur)
    return out
JET=frobenius0()
def basis0(x):
    """d^k/dx^k (rows) of the four Frobenius solutions at x=0 (columns)"""
    L=mp.log(x); R=mp.zeros(4,4)
    for n,p in enumerate(JET):
        for k in range(4):
            if k: p=[(n-k+1)*p[0]]+[(n-k+1)*p[j]+p[j-1] for j in (1,2,3)]
            for j in range(4):
                R[k,j]+=x**(n-k)*sum(p[i]*L**(j-i)/mp.factorial(j-i) for i in range(j+1))
    return R
STIR={0:[1],1:[0,1],2:[0,1,1],3:[0,1,3,1],4:[0,1,7,6,1]}
E=[mp.mpf(1)]
for a in A: E=[(E[i] if i<len(E) else 0)*a+(E[i-1] if i else 0) for i in range(len(E)+1)]
POL=[]                                    # operator = sum_m POL[m](y) d_y^m
for m in range(5):
    c0=STIR[4][m]; c1=sum(E[k]*(STIR[k][m] if m<len(STIR[k]) else 0) for k in range(5))
    pol=[mp.mpf(0)]*(m+2)
    for i in range(m+1): pol[i]+=c0*mp.binomial(m,i)*(-1)**i
    for i in range(m+2): pol[i]-=c1*mp.binomial(m+1,i)*(-1)**i
    POL.append([(-1)**m*v for v in pol])
POL[4][0]=mp.mpf(0)                       # simple zero of the leading coefficient at y=0
def act(n,log=False):
    """operator on y^n, or the non-logarithmic part of the operator on y^n log y"""
    out={}
    for m,pol in enumerate(POL):
        if log: f=sum(mp.fprod(n-j for j in range(m) if j!=i) for i in range(m)) if m else mp.mpf(0)
        else: f=mp.ff(n,m) if n>=m else mp.mpf(0)
        if f:
            for i,u in enumerate(pol): out[n-m+i]=out.get(n-m+i,0)+f*u
    return out
ROW=[act(n) for n in range(N+1)]
def series(init,src={}):
    c=[mp.mpf(v) for v in init]+[mp.mpf(0)]*(N-2); res=dict(src)
    for n in range(N+1):
        if n>2: c[n]=-res.get(n-3,0)/ROW[n][n-3]
        for k,v in ROW[n].items(): res[k]=res.get(k,0)+c[n]*v
    return c
tau2=-act(1,True).get(-1,0)/act(2,True)[-1]
T=series([0,1,tau2]); src={}
for n,v in enumerate(T):
    for k,u in act(n,True).items(): src[k]=src.get(k,0)+v*u
assert all(abs(v)<1e-25 for k,v in src.items() if k<0)
SER=[series([1,0,0]),T,series([0,0,1]),series([0,0,0],{k:v for k,v in src.items() if k>=0})]
def basis1(y):
    """same as basis0 for f0, t, f2, t log y + g at y=0"""
    R=mp.zeros(4,4); D=lambda c,k: sum(c[n]*mp.ff(n,k)*y**(n-k) for n in range(k,N+1))
    for k in range(4):
        for j in range(4): R[k,j]=(-1)**k*D(SER[j],k)
        for j in range(k+1):
            l=mp.log(y) if j==0 else (-1)**(j-1)*mp.factorial(j-1)/y**j
            R[k,3]+=(-1)**k*mp.binomial(k,j)*D(T,k-j)*l
    return R
def hermitian():
    tr=lambda x: basis1(1-x)**-1*basis0(x)
    C=tr(mp.mpf('0.5')); assert mp.norm(C-tr(mp.mpf('0.45')))<1e-25
    M0=mp.zeros(4,4); M1=mp.eye(4); tp=2j*mp.pi; M1[1,3]=tp
    for j in range(4):
        for i in range(j+1): M0[i,j]=tp**(j-i)/mp.factorial(j-i)
    M0=C*M0*C**-1; P=M0*M1
    assert mp.norm(P**5-mp.eye(4))<1e-20                       # order five at psi=0
    idx=[(i,j) for i in range(4) for j in range(4)]; eq=[]
    for M in (M0,M1):                                          # conj(M) H M^T = H
        for r in range(4):
            for s in range(4): eq.append([mp.conj(M[r,i])*M[s,j]-((r,s)==(i,j)) for i,j in idx])
    U,S,V=mp.svd_c(mp.matrix(eq)); assert S[15]<1e-30<1e-3<S[14]     # unique
    H=mp.matrix(4,4)
    for k,(i,j) in enumerate(idx): H[i,j]=mp.conj(V[15,k])
    H=H/H[0,0]; assert mp.norm(H-H.H)<1e-25 and max(abs(H[i,3]) for i in (0,2,3))<1e-25
    return np.array([[float(mp.re(H[i,j])) for j in range(4)] for i in range(4)])
H=hermitian(); a2=2*H[1,3]
CO=np.array([[float(v) for v in s[:60]] for s in SER]); PW=np.arange(60)

# ---------- metrics in the cover coordinate w=log y : Lam |dw|^2, returns Lam and dLam/dw ----------
def quintic(w):
    pw=np.exp(w)**PW; S=[(CO*PW**k)@pw for k in range(3)]; F=[]
    for k in range(3):
        v=S[k].astype(complex); v[3]+=w*S[k][1]+(k*S[k-1][1] if k else 0); F.append(v)
    q=lambda a,b: a.conj()@H@b
    e,a,b,d,g=q(F[0],F[0]).real,q(F[0],F[1]),q(F[1],F[1]).real,q(F[0],F[2]),q(F[1],F[2])
    return abs(a)**2/e**2-b/e,(d*a.conj()+a*b)/e**2-2*abs(a)**2*a/e**3-g/e+b*a/e**2
def model(w): r2=np.exp(2*w.real); return -w.real*r2,(-2*w.real-1)*r2/2+0j
def rhs(m):
    def f(t,z):
        L,d=m(z[0]+1j*z[1]); c,s=np.cos(z[2]),np.sin(z[2])
        return [c,s,(-s*d.real-c*d.imag)/L,np.sqrt(L)]
    return f
def shoot(m,rho,al,dense=False):
    """from y=rho at angle al to the inward radius, until |y|=rho again: sweep, length, min|y|"""
    ev=lambda t,z: z[0]-np.log(rho)
    ev.terminal=True; ev.direction=1
    r=solve_ivp(rhs(m),(0,400),[np.log(rho),0,np.pi-al,0],events=ev,rtol=1e-11,atol=1e-13,method='DOP853',max_step=.5,dense_output=dense)
    z=r.y_events[0][0]; return (z[1],z[3],np.exp(r.y[0].min()))+((r,) if dense else ())
def tip(m,rho,th,cut=-30.):
    """distance from rho e^{i th} to the conifold point, by bisection on the side of passage"""
    e1=lambda t,z: np.cos(z[2]); e2=lambda t,z: z[0]-cut
    e1.terminal=e2.terminal=True; e1.direction=1; lo,hi=-.05,.05
    for _ in range(60):
        al=(lo+hi)/2
        r=solve_ivp(rhs(m),(0,200),[np.log(rho),th,np.pi-al,0],events=(e1,e2),rtol=1e-12,atol=1e-14,method='DOP853',max_step=.5)
        z=r.y[:,-1]
        if len(r.t_events[1]): break
        if np.sin(z[2])>0: hi=al
        else: lo=al
    return z[3]+quad(lambda s: np.sqrt(m(s+1j*z[1])[0]),-80,z[0])[0]

# ---------- logarithmic model by quadrature: metric (1+eta log 1/r)|dw|^2, r<=1 ----------
def clairaut(eta,al):
    F=lambda s: np.sqrt(1-eta*s)*np.exp(s); c=np.sin(al)
    s0=brentq(lambda s: F(s)-c,-60,0,xtol=1e-15)
    def g(x):
        # F(s)^2/c^2-1 written to avoid cancellation
        q=np.expm1(2*x*x+np.log1p(-eta*x*x/(1-eta*s0))); return 2*x/np.sqrt(q) if x>0 else 0
    X=np.sqrt(-s0); return 2*sum(quad(g,a,b,limit=400,epsabs=1e-14,epsrel=1e-13)[0] for a,b in ((1e-9,X/2),(X/2,X)))+2*1e-9*2/np.sqrt(2)
def bypass(eta):
    """length of 1 -> is -> -1 with s=pi eta/4, minus the length of the diameter, in units of eta^2"""
    s=np.pi*eta/4
    h=lambda x: np.sqrt(1+s*s)*np.sqrt(1-eta*.5*np.log(x*x+s*s*(1-x)**2))-np.sqrt(1-eta*np.log(x))
    pts=[0,s*1e-3,s,10*s,.1,1]; return 2*sum(quad(h,a,b,limit=400,epsabs=1e-17,epsrel=1e-12)[0] for a,b in zip(pts,pts[1:]))/eta**2

if __name__=='__main__':
    print(f't = y + {mp.nstr(tau2,12)} y^2 + ...   (simple zero)')
    b0=quintic(np.log(1e-9)+0j)[0]/1e-18/a2+np.log(1e-9)
    print(f'metric = a^2 (log 1/|y| + b),  a^2 = {a2:.10f} (E(0)=1),  b(0) = {b0:.6f}')
    w=-3+.7j; h=1e-5; f=lambda z: quintic(z)[0]
    assert abs(((f(w+h)-f(w-h))-1j*(f(w+1j*h)-f(w-1j*h)))/(4*h)-quintic(w)[1])<1e-11
    r0=np.exp(-7.17)
    d=max(abs(shoot(model,r0,al)[0]-clairaut(1/7.17,al)) for al in (1e-4,1e-3,1e-2,.05)); assert d<1e-8
    print(f'integrator against Clairaut quadrature: {d:.1e}')
    for rho in (.01,.001):
        S=lambda al: shoot(quintic,rho,al)
        mx=minimize_scalar(lambda x:-S(np.exp(x))[0],bounds=(np.log(1e-4),np.log(.1)),method='bounded',options=dict(xatol=1e-7))
        am=np.exp(mx.x); print(f'\nmirror quintic, |y| = {rho}: largest sweep pi + {-mx.fun-np.pi:.6f} at alpha = {am:.5f}')
        for tg in (.05,.1):
            g=lambda x: S(np.exp(x))[0]-np.pi-tg
            al=[np.exp(brentq(g,np.log(1e-13),mx.x,xtol=1e-13)),np.exp(brentq(g,mx.x,np.log(.3),xtol=1e-13))]
            for a in al:
                t,l,r=S(a); print(f'  q at pi + {tg}: alpha = {a:.6e}  sweep-pi = {t-np.pi:.10f}  length = {l:.12f}  min|y| = {r:.3e}')
        D=tip(quintic,rho,0); g=lambda a:(lambda r: r[1]-D-tip(quintic,rho,r[0]))(S(a))
        at=brentq(g,am,3*am,xtol=1e-9); t,l,r=S(at)
        assert g(.9*at)>0>g(1.1*at)
        print(f'  tie with the path through the conifold point: sweep = pi + {t-np.pi:.6f}, both lengths {l:.12f}, difference {g(at):.1e}')
    print('\nasymptotics in the logarithmic model')
    for eta in (1e-1,1e-2,1e-3,1e-4):
        x=(clairaut(eta,eta**2)-np.pi)/(np.pi*eta/2); y=(clairaut(eta,np.pi*eta)-np.pi)/(np.pi*eta/2)
        print(f'  eta = {eta:.0e}: (sweep-pi)/(pi eta/2) = {x:.5f} at alpha=eta^2 (limit 1), {y:.5f} at alpha=pi eta (limit -3); bypass gain/eta^2 = {bypass(eta):.5f} (limit {-np.pi**2/16:.5f})')
