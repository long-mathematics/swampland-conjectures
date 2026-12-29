"""Free Fock estimate: shell measure, reflection phases, weights and scaling."""
from fractions import Fraction as Q
import numpy as np

rng = np.random.default_rng(2647)
def vector(n):
    return rng.normal(size=n) + 1j*rng.normal(size=n)


# A non-diagonal unitary spatial reflection in a finite mode space.
n = 12
U = np.linalg.qr(vector(n*n).reshape(n,n))[0]
R = U @ np.diag([1,-1]*6) @ U.conj().T
assert np.allclose(R.conj().T @ R,np.eye(n)) and np.allclose(R,R.conj().T)
path = np.array([vector(n) for _ in range(23)])
other = (R @ path.T).T
def order_phase(steps):
    return np.tril((steps.conj() @ steps.T).imag,-1).sum()


assert abs(order_phase(path)) > 1
assert np.isclose(order_phase(path),order_phase(other))
f = path.sum(axis=0)
assert abs(np.vdot(f,R@f).imag) < 1e-11
assert abs(np.vdot(f,1j*R@f).imag) > .01
# Check shell Cauchy-Schwarz with several open masses, two angular
# components, and a nontrivial internal mode weight.
for w in [.01,.33,1,3,20,500]:
    count = 1 + int(w)
    masses = np.linspace(0,w,count)
    b = vector(count)
    weights = (1+masses**2)**4
    c = vector(count)
    c /= np.sqrt(np.sum(abs(c)**2 / weights))
    T = 2.
    x = T*w
    K = min(x,(1+x)**-6)
    f = c*K
    pair = np.sqrt(w)*np.vdot(f,b)
    energy = w*w*np.vdot(b,b).real
    assert abs(pair)**2 <= T*energy*(1+1e-12)
    assert np.sum(abs(f)**2) <= (1+w*w)**4 * K**2*(1+1e-12)
# One oscillator on a superposition, with creation evaluated in a
# larger space so the commutator is not truncated at the top state.
for count in (1,2,3,10,41):
    v = vector(count)
    v = v/np.linalg.norm(v)
    lower,raise_ = np.zeros((2,count+1),complex)
    lower[:count-1] = np.sqrt(np.arange(1,count))*v[1:]
    raise_[1:] = np.sqrt(np.arange(1,count+1))*v
    def sq(b):
        return np.vdot(b,b).real
    assert np.isclose(sq(raise_)-sq(lower),1)
    assert sq(lower+raise_) <= 4*sq(lower)+2+1e-12

r,t = Q(1,8), Q(1,4)
assert 2*r - 3*t == 2*r+t-1 == -Q(1,2)
assert 2*(r+t-1) < -Q(1,2)
print("Relative Weyl phases, weighted shells, bosonic energy inequality and powers passed.")
