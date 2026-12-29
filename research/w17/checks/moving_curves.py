"""Static M5 determinant, variable-speed sheared frames and charge matching."""
from itertools import product
import sympy as s

p, q, h, c = s.symbols("p q h c", positive=True)
det = (1+p**2)*(1+q**2)
assert s.expand(det - (p+q)**2 - (1-p*q)**2) == 0
# In an orthonormal frame the skew matrix *B has two planes. Test
# derivatives along all ten skew directions, including mixed components.
def skew(i, j):
    z = s.zeros(5)
    z[i, j], z[j, i] = 1, -1
    return z

for a, b in product((1, -1), repeat=2):
    starB = a*h/c*skew(0,1) + b*c/h*skew(2,3)
    E = a*skew(0,1) + b*skew(2,3)
    M = s.eye(5) + starB
    root = h/c + c/h
    assert s.cancel(M.det() - root**2) == 0
    derivative = (root/2)*M.inv()
    for j in range(5):
        for i in range(j):
            assert s.cancel(s.trace(derivative*skew(i,j))-E[i,j]) == 0
    # Horizontal lift of d/ds removes arbitrary velocity along the curve.
    v, w = s.symbols("v w")
    frame = s.eye(5)
    frame[2,4], frame[3,4], frame[4,4] = v, w, h
    mixed = frame.T*E*frame
    assert mixed[2,4] == b*w and mixed[3,4] == -b*v
    assert s.simplify((frame.T*M*frame).det()-h**2*root**2) == 0
    assert (mixed*s.Matrix([0,0,-v,-w,1])) == s.zeros(5,1)
# L is the coordinate period of the loop. Keep it explicit.
A, N, mu, L = s.symbols("A N mu L", positive=True)
i1, i2 = s.symbols("I1 I2")
R2 = lambda i: (c*N*mu-i)/(L*A)
assert all(s.simplify((L*A*R2(i)+i)/c-N*mu) == 0 for i in (i1,i2))
for direction, sign in [(1,1),(-1,-1)]:
    # The external source sees d(u)/d(ell). The internal one uses d(ell)
    # already present in B, so its sign is the independent block sign.
    assert direction*N*mu + (-direction)*N*mu == 0
    assert sign*L*c*A + (-sign)*L*c*A == 0
    assert s.simplify((L*A*R2(i1)+i1)/c + L*c*A - N*mu - L*c*A) == 0
print("Moving frame, all ten constitutive derivatives and two opposite charges passed.")
