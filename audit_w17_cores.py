"""Independent recomputation. Python 3 with NumPy and SymPy, no project imports."""
from itertools import product
from collections import deque
from pathlib import Path
import re
import numpy as np
import sympy as sp


def powers(r):
    return np.array(list(product(range(3),repeat=r)),dtype=np.int64)


def inputs():
    tex = (Path(__file__).resolve().parent/'papers'/'w24-resolution.tex').read_text()
    s = [list(map(int,re.findall(r'-?\d+',re.search(
        r'S_'+str(i)+r'&=\((.*?)\)',tex).group(1)))) for i in range(3)]
    t = np.array(s)
    assert (t@t.T == np.diag([78,36,36])).all()
    return np.array([[1,-1,0,0,0,0,0,0],[0,0,1,1,2,0,0,0]]),t[:,:8],t[:,8:]


def orbit(seed):
    # Reflections in D8 and in the all-positive spinor. All vectors doubled.
    todo, seen = deque([seed]), {seed}
    while todo:
        y = todo.popleft()
        assert sum(y)%4 == 0
        other = [y[i]-sum(y)//4 for i in range(8)]
        nb = [tuple(other),(-y[1],-y[0])+y[2:]]
        nb += [y[:i]+(y[i+1],y[i])+y[i+2:] for i in range(7)]
        for z in nb:
            if z not in seen:
                todo.append(z)
                seen.add(z)
    return np.array(sorted(seen))


def build():
    # Shortest squared norms by parity repair. Store doubled residues throughout.
    c = powers(8)
    values = []
    for p in [0,1]:
        y = (c+3*((p-c)%2)+3)%6-3
        cost = (y*y).sum(axis=1)
        flip = 36-12*np.abs(y).max(axis=1)
        values.append(cost+flip*(y.sum(axis=1)%4!=0))
    d = np.minimum(*values)
    assert (d%8==0).all() and np.bincount(d//8).tolist()==[1,240,2160,2240,1920]
    z = orbit((-4,2,-2,0,-2,-2,0,0))
    assert len(z)==17280 and ((z*z).sum(axis=1)==32).all()
    keys = z%3 @ BASE
    assert np.equal(np.bincount(keys,minlength=6561),9*(d==32)).all()
    return c,d//4,z,keys


def rank(X):
    a = X.copy()%3
    h = 0
    for idx in range(a.shape[1]):
        col = a[:,idx]
        pos = np.flatnonzero(col)
        if len(pos):
            u = a[pos[0]].copy()
            a = (a-col[:,None]*u*u[idx])%3
            h += 1
    assert not a.any()
    return h


def candidates(T,rr=False):
    # Keep the unpaired minima. Only impose the mixed bounds on actual pairs.
    w = powers(len(T))
    k = len(w)//3
    a = C[D==8]
    d = D[((a[:,None,:]+2*(w@T))%3) @ BASE]
    keep = (d[:,:k]==8).all(axis=1)
    if rr:
        keep &= (d>=4).all(axis=1)&((a@T.T%3)==0).all(axis=1)
    a,d = a[keep],d[keep]
    roots = R[(R@T.T%3==0).all(axis=1)]
    assert np.all(((a@roots.T)%3==0).sum(axis=1)==(12 if rr else 0))
    return a,d


def traces(T,a,rr=False):
    # A single ninth-root character in F_19 in place of sorted multiset comparison.
    w = powers(len(T)-1)
    s = T[0]+w@T[1:]
    tab = np.zeros((6561,len(w)),dtype=np.int64)
    np.add.at(tab,KEYS,POW[(Z@s.T)%9])
    left = tab[a@BASE]
    p = powers(len(T))
    shifts = p[:,0,None]+p[:,1:]@w.T
    for b in w:
        n = b@T[1:]
        right = tab[((a+2*n)%3)@BASE]
        factor = POW[(2*(n@s.T)+6*shifts)%9]
        good = ((left[:,None,:]*factor-right[:,None,:])%19==0).all(axis=2)
        want = np.zeros_like(good)
        if rr or not b.any():
            want[:,0] = True
        assert (good==want).all(), (T,b,good.sum(),want.sum())
    print(len(a)*len(w)*len(p),'finite-field comparisons passed')


def exterior():
    # Derive the flux from the 8-area and unit normal in Einstein frame.
    u,A,t,r,q,b,k,du,dA = sp.symbols('u A t r q b k du dA',positive=True)
    flux = 8*sp.exp(-u)*sp.exp(u/8)*sp.exp(A-u/8)*(dA-du/8)
    assert sp.simplify(flux-sp.exp(A-u)*(8*dA-du))==0
    assert sp.expand(8*(1-b)/2-(k-8*b)/2)==(8-k)/2
    for n in range(3,10):
        ca = sp.symbols('c:'+str(9-n))
        mass = (n-1)*t-sum(ca)
        tensions = [t-(n-2)*a-sum(ca) for a in ca]
        assert sp.expand(7*mass-sum(tensions))==8*(n-2)*t
    h = 1+q*(r*r+2*t)/(r*r+t)**2
    y = -r**3*sp.diff(sp.log(h),r)
    assert sp.simplify(h*y-2*q*r**4*(r*r+3*t)/(r*r+t)**3)==0
    assert sp.limit(y,r,sp.oo)==2*q and sp.simplify(y.subs(t,0)-2*q/(1+q/r**2))==0
    print('Einstein flux, source coefficients, ADM densities and radial profiles passed')


def clutch():
    a,r,s = inputs()
    for T,x in [(a, np.array([-2,1,-1,0,-1,-1,0,0])),
                (np.hstack((r,s)),np.array([-2,0,-1,-1,0,0,1,1,-2,-1,0,0,1,0,1,-1]))]:
        roots = R if len(x)==8 else np.vstack([np.hstack([R,R*0]),np.hstack([R*0,R])])
        active = roots[(roots@x)%3!=0]
        assert len(np.unique((active@T.T)%3,axis=0))==3**len(T)
    # Independent Maurer-Cartan contraction. Pauli basis i sigma_j,
    # f' dt ^ omega and (f^2-f) omega^2 give the mixed product.
    I = sp.I
    t,p,q = sp.symbols('t p q',real=True)
    u = sp.Matrix([[sp.cos(t)*sp.exp(I*p),sp.sin(t)*sp.exp(I*q)],
                   [-sp.sin(t)*sp.exp(-I*q),sp.cos(t)*sp.exp(-I*p)]])
    v,w,y = [sp.simplify(u.H*u.diff(j)) for j in (t,p,q)]
    triple = sp.simplify(3*sp.trace(v*(w*y-y*w)))
    ratio = sp.trigsimp(triple/sp.diff(sp.cos(t)**2,t))
    assert ratio in (-6,6)
    for k in [-1,1]:
        assert sp.Matrix([[0,-3*k],[k,1]]).det()==sp.Matrix([[3,0],[k,1]]).det()==3
    # Components indexed by t,w,phi,psi. Independently contract the Pfaffian.
    f,df,dB = sp.symbols('f df dB')
    D = sp.zeros(4)
    D[0,2],D[1,3] = df/2,dB
    D = D-D.T
    assert 2*(D[0,1]*D[2,3]-D[0,2]*D[1,3]+D[0,3]*D[1,2])==-df*dB
    assert sp.integrate((f**2-f),(f,0,1))==-sp.Rational(1,6)
    print('Root labels and pointwise cancellation verified, trace ratio',ratio)


if __name__=='__main__':
    BASE = 3**np.arange(7,-1,-1)
    POW = np.array([pow(4,i,19) for i in range(9)])
    assert len(set(POW))==9 and pow(4,9,19)==1
    C,D,Z,KEYS = build()
    R = orbit((2,2,0,0,0,0,0,0))
    assert len(R)==240
    r,f,g = inputs()
    a,_ = candidates(r,True)
    H = C[D==8]
    assert len(a)*len(H)==230400 and rank(a)==6 and rank(H)==8
    assert ((H@R.T%3==0).sum(axis=1)==72).all()
    # Antipodes in each factor allow pairwise differences to isolate either block.
    u,l = candidates(f)
    v,m = candidates(g)
    assert len(u)==len(v)==144
    i,j = np.where(((l[:,None,:]+m>=10).all(axis=2)) &
                   (((u@f.T)[:,None,:]+v@g.T)%3==0).all(axis=2))
    assert len(i)==5760 and len(set(i))==len(set(j))==144
    assert rank(np.hstack((u[i],v[j])))==11
    print('Both counts, ranks and centrality tests reproduced')
    traces(r,a,True)
    traces(f,u)
    traces(g,v)
    clutch()
    exterior()
