"""M5 shift, flux normalization, loop two-form and opposite orientations."""
import sympy as s
import numpy as np
from itertools import combinations
from math import pi


def wedge(a,b):
    ans = {}
    for i,v in a.items():
        for j,w in b.items():
            if set(i)&set(j):
                continue
            k = tuple(sorted(i+j))
            ans[k] = ans.get(k,0) + (-1)**sum(x>y for x in i for y in j)*v*w
    return ans


p, q = s.symbols("p q", nonzero=True)
B = {(2,3,4):p, (0,1,4):q}
for k in range(5):
    d = {tuple(i for i in a if i!=k): (-1)**a.index(k)*v for a,v in B.items() if k in a}
    assert wedge(d,B).get(tuple(range(5)),0) == (2*p*q if k==4 else 0)
for k in combinations([2,3,4],2):
    assert not wedge({k:1},{(2,3,4):p})
m, N, c, mu = s.symbols("m N c mu", positive=True)
Lambda = 2*s.pi/mu**2 * (m*mu/(2*s.pi*c))
assert s.simplify(Lambda*N*mu*c-m*N) == 0

# Nonconstant conformal metric. Check the derivative by differentiating
# theta directly, and the rotation identity via a separate scalar change.
n = 1024
t = np.arange(n)*2*pi/n
def deriv(x):
    return np.fft.ifft(np.fft.fft(x,axis=0)*(1j*np.fft.fftfreq(n,1/n))[:,None],
                       axis=0).real


def dot(a,b):
    return (a*b).sum(axis=1)


def scalar(f):
    return 2*pi*f.mean()


def metric(w):
    x,y = w.T
    return 2+x+y*y+x*y


def theta(w,u):
    return scalar(metric(w)*dot(deriv(w),u))


def action(w):
    return theta(w,deriv(w))


def D(w,u):
    x,y = w.T
    grad = np.stack([1+y,2*y+x],axis=1)
    a = deriv(w)
    res = (2*metric(w)[:,None]*deriv(u)+dot(grad,a)[:,None]*u+
           dot(grad,u)[:,None]*a-dot(a,u)[:,None]*grad)
    return res-res.mean(axis=0)


rng = np.random.default_rng(919)
modes = np.stack([f(i*t) for i in range(1,8) for f in (np.cos,np.sin)],axis=1)
w,u,v = [modes@rng.normal(size=(14,2))*.04 for _ in range(3)]
eps = 1e-5
dt = (theta(w+eps*u,v)-theta(w-eps*u,v)-theta(w+eps*v,u)+theta(w-eps*v,u))/(2*eps)
assert abs(dt-scalar(dot(D(w,u),v))) < 2e-9
di = (action(w+eps*v)-action(w-eps*v))/(2*eps)
assert abs(di+scalar(dot(D(w,deriv(w)),v))) < 2e-8
area = lambda a: scalar(a[:,0]*deriv(a)[:,1])
assert abs(area(w)+area(w[::-1])) < 1e-10 and abs(area(w)) > .001
assert abs(action(w)-action(w[::-1])) < 1e-10
print("Five shift entries, flux normalization, analytic derivative and reversed loops passed.")
