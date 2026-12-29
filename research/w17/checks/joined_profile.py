"""Disjoint tapers, signed M5 shift and evolution in a small profile space."""
import sympy as s
import numpy as np


def wedge(a,b):
    out = {}
    for i,u in a.items():
        for j,v in b.items():
            if set(i)&set(j):
                continue
            k = tuple(sorted(i+j))
            out[k] = out.get(k,0)+(-1)**sum(x>y for x in i for y in j)*u*v
    return out


def shift(B):
    def entry(k):
        a = {tuple(i for i in I if i!=k): (-1)**I.index(k)*u
             for I,u in B.items() if k in I}
        return s.Rational(1,2)*wedge(a,B).get(tuple(range(5)),0)
    return s.Matrix([entry(k) for k in range(5)])


# Ordered z, ell, s, x, y. The mixed components contain the primitive.
a, b, c, d, f = s.symbols("a b c d f")
beta = {(2,3,4):a,(1,3,4):b,(1,2,4):c,(1,2,3):d}
assert shift(beta)==s.zeros(5,1)
full = shift({**beta,(0,1,2):f})
assert full == s.Matrix([0,b*f,a*f,0,0])
assert full.subs(b,0)[1]==0 and full.subs({b:1,f:1})[1]!=0
# Match ramps at both ends and test orientation sensitivity.
q,L,D = s.symbols("q L D", positive=True)
ramp = 1-3*q**2+2*q**3
length = L+2*D*s.integrate(ramp,(q,0,1))
assert length == L+D
b_integral = length - (L+2*D*s.integrate(ramp.subs(q,1-q),(q,0,1)))
assert s.simplify(b_integral)==0

rng = np.random.default_rng(871)
for n in [16,64,256,1024]:
    # Neither matrix need preserve the initial vector. The norm of
    # each residual is O(1/sqrt(n)), with O(1) variation on its complement.
    def observable(value):
        M = rng.normal(size=(7,7))+1j*rng.normal(size=(7,7))
        M = (M+M.conj().T)*.1
        M[:,0] /= n**.5
        M[0,:] /= n**.5
        M[0,0] = value
        return M
    P = observable(.17)
    H = observable(2.)
    assert np.linalg.norm(H@P-P@H)>.01
    E,V = np.linalg.eigh(H)
    p,W = np.linalg.eigh(P)
    U = (W*np.exp(2j*np.pi*p))@W.conj().T
    initial = np.eye(7)[:,0]
    for time in (0.,.5,n**.25):
        v = V@(np.exp(-1j*E*time)*(V.conj().T@initial))
        err = np.linalg.norm(U@v-np.exp(2j*np.pi*.17)*v)
        bound = (2*np.pi*np.linalg.norm(P[:,0]-.17*initial)
                 + 2*time*np.linalg.norm(H[:,0]-2*initial))
        assert err < bound+1e-12
print("Disjoint tapers, mixed-term control and noncommuting phase propagation passed.")
