"""G09: numerical checks for papers/infinite-distance-geodesics.pdf.

Type IIA on X=[P1|1 1; P4|4 1].  F = cubic + constant + 16 Li3(q1) + terms of degree one in q2 (curve counts from
curve_counts.py); higher degrees in q2 are dropped, an error of relative size below 1e-6 at Im t2=2.
The program integrates geodesics of the full metric in (t1,t2) near the flop locus t1=0, on the cover log t1,
and finds two geodesics with the same end points.  Floating point: a diagnostic, not part of the proof.
"""
import numpy as np, sys
from scipy.integrate import solve_ivp, quad
from scipy.optimize import root, brentq
pi=np.pi; Z3=1.2020569031595942
GV1=[640,2144,120,-32,3]
KAP=np.zeros((2,2,2)); KAP[1,1,1]=5
for a in ((0,1,1),(1,0,1),(1,1,0)): KAP[a]=4
def Li(s,x):   # Li_s(e^x), |x|<2pi, principal branch in log(-x)
    zeta={3:Z3,2:pi**2/6,1:None,0:-.5,-1:-1/12,-2:0.,-3:1/120,-4:0.,-5:-1/252,-6:0.,-7:1/240,-8:0,-9:-1/132}
    f=1.; o=0; H=[0,1,1.5]
    for k in range(0,10):
        if k: f*=k
        o+= x**k/f*(H[s-1]-np.log(-x)) if k==s-1 else zeta[s-k]*x**k/f
    return o
def prep(t):
    """F_ij, F_ijk, plus F, F_i"""
    y=t; F=-np.einsum('ijk,i,j,k',KAP,t,t,t)/6; F1=-np.einsum('ijk,j,k->i',KAP,t,t)/2; F2=-np.einsum('ijk,k->ij',KAP,t)+0j; F3=-KAP+0j
    c=-1j/(8*pi**3); F=F+c*84*Z3; F1=F1+0j; tp=2j*pi
    x=tp*t[0]; e=np.exp(x)
    F+=c*16*Li(3,x); F1[0]+=c*16*tp*Li(2,x); F2[0,0]+=c*16*tp**2*(-np.log(-np.expm1(x))); F3[0,0,0]+=c*16*tp**3*(-e/np.expm1(x))
    for d1,n in enumerate(GV1):
        q=n*np.exp(tp*(d1*t[0]+t[1])); d=np.array([d1,1.])
        F+=c*q; F1+=c*tp*d*q; F2+=c*tp**2*np.outer(d,d)*q; F3+=c*tp**3*np.einsum('i,j,k->ijk',d,d,d)*q
    return F,F1,F2,F3
def geom(t):
    F,F1,F2,F3=prep(t); y=t.imag
    E=(1j*(2*(F-F.conjugate())-2j*np.dot(y,F1+F1.conj()))).real
    Ei=1j*(F1-F1.conj()-2j*F2@y); Eij=2*np.einsum('m,mij->ij',y,F3); Eb=-2*F2.imag
    g=-Eb/E+np.outer(Ei,Ei.conj())/E**2
    dg=-1j*F3/E+np.einsum('kl,j->jkl',Eb,Ei)/E**2+(np.einsum('kj,l->jkl',Eij,Ei.conj())+np.einsum('k,jl->jkl',Ei,Eb))/E**2-2*np.einsum('k,l,j->jkl',Ei,Ei.conj(),Ei)/E**3
    return E,g,dg
def rhs(s,z):
    w,t2,a,b=z[:4]; t1=np.exp(w); v=np.array([t1*a,b]); E,g,dg=geom(np.array([t1,t2]))
    acc=-np.linalg.solve(g.T,np.einsum('j,k,jkl->l',v,v,dg))      # g_{i lbar} acc^i = -dg_{jk lbar} v v
    return [a,b,acc[0]/t1-a*a,acc[1]]
def flow(z0,dense=False):
    r=solve_ivp(rhs,(0,1),z0,rtol=1e-11,atol=1e-14,method='DOP853',dense_output=dense); return r
def length(z0):
    t=np.array([np.exp(z0[0]),z0[1]]); v=np.array([t[0]*z0[2],z0[3]]); return np.sqrt((v@geom(t)[1]@v.conj()).real)
def fixed(rho,Y,al,x0):
    """angle al fixed; unknown speed and transverse velocity; returns sweep when |t1|=rho, t2=iY again"""
    def F(x,full=False):
        v=-x[0]*np.exp(-1j*al); z0=np.array([np.log(rho)+0j,1j*Y,v,rho*(x[1]+1j*x[2])]); r=flow(z0); z=r.y[:,-1]; e=(z[1]-1j*Y)/rho
        if full: return z[0].imag,length(z0),np.exp(r.y[0].real.min()),z0,r
        return [z[0].real-np.log(rho),e.real,e.imag]
    s=root(F,x0,options=dict(xtol=1e-12,eps=1e-7)); assert np.abs(s.fun).max()<1e-8,(al,s.fun)
    return s.x,F(s.x,True)

def sweep(rho,Y,al,x=(2.,0,0)): return fixed(rho,Y,al,np.array(x))
if __name__=='__main__':
    t=np.array([.03+.02j,.1+2j]); h=1e-5; E,g,dg=geom(t); I=np.eye(2)*h
    K=lambda t:-np.log(geom(t)[0]); D=lambda u,v:(K(t+u+v)-K(t+u-v)-K(t-u+v)+K(t-u-v))/(4*h*h)
    num=np.array([[(D(I[i],I[j])+D(1j*I[i],1j*I[j])+1j*D(I[i],1j*I[j])-1j*D(1j*I[i],I[j]))/4 for j in (0,1)] for i in (0,1)])
    G=lambda t:geom(t)[1]
    dn=np.array([(G(t+I[j])-G(t-I[j])-1j*(G(t+1j*I[j])-G(t-1j*I[j])))/(4*h) for j in (0,1)])
    print('metric against d dbar K: %.0e;  its derivative: %.0e'%(np.abs(num-g).max()/abs(g).max(),np.abs(dn-dg).max()/np.abs(dg).max()))
    for Y,als in ((2.,(.03,.018,.01,.006,.0035,.002,.0012,.0007,.0005)),(10.,(.02,.01,.005,.0025,.0012,.0006,.0003,.00015,.0001)),
                  (30.,(.006,.003,.0015,.0007,.00035,.00017,.00008,.00004,.00002,.00001))):
        rho=1e-3; red=lambda r:(lambda G:(G[0,0]-abs(G[0,1])**2/G[1,1]).real)(geom(np.array([r+0j,1j*Y]))[1])
        A=(red(1e-8)-red(1e-7))/np.log(10); L=red(1e-7)/A-np.log(1e7)+np.log(1/rho); E0=geom(np.array([1e-9+0j,1j*Y]))[0]
        print(f'\nIm t2={Y:g}: log coefficient a^2={A:.6e} (16/(pi E)={16/(pi*E0):.6e}), L={L:.2f}, pi/(2L)={pi/2/L:.4f}',flush=True)
        x=np.array([2.,0,0]); tab=[]
        for al in als:                                 # continuation in the starting angle
            x,r=fixed(rho,Y,al,x)
            if r[0]<0: break                           # passed the flop locus on the other side: another sheet
            tab.append((al,r[0]-pi,x.copy()))
        print('   sweep-pi:',', '.join(f'{a:.5f}: {t:.5f}' for a,t,_ in tab),flush=True)
        k=max(range(len(tab)),key=lambda i:tab[i][1]); tg=round((tab[k][1]+tab[-1][1])/2,5)
        for i in range(len(tab)-1):
            (a,ta,xa),(b,tb,_)=tab[i],tab[i+1]
            if (ta-tg)*(tb-tg)<0:
                st=[xa]
                def f(la):
                    st[0],r=fixed(rho,Y,np.exp(la),st[0]); return r[0]-pi-tg
                la=brentq(f,np.log(b),np.log(a),xtol=1e-10); x2,r=fixed(rho,Y,np.exp(la),st[0])
                print(f'   alpha={np.exp(la):.6e}  sweep=pi+{r[0]-pi:.10f}  length={r[1]:.10e}  min|t1|/rho={r[2]/rho:.2e}  max|t2-iY|/rho={np.abs(r[4].y[1]-1j*Y).max()/rho:.3f}',flush=True)
