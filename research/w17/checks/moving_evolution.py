"""Reduced Legendre relation, ten-dimensional principal tensor and energy cone."""
from itertools import combinations
import sympy as s

def sym(m):
    return (m+m.T)/2


def skew(m):
    return (m-m.T)/2


def block(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))



# Work in a sheared spatial frame, including density weights.
T = s.Matrix([[1,1,0,0],[0,2,1,0],[0,0,2,1],[0,0,0,3]])
k = T.T*T
f0 = s.Matrix([[0,3,0,0],[-3,0,0,0],[0,0,0,-2],[0,0,2,0]])
f = T.T*f0*T
D0 = s.Matrix([3,2,-1,1])
D = T.det()*T.inv()*D0
M = k-f*k.inv()*f
H2 = (k+f).det()+(D.T*M*D)[0]
star_f0 = s.diag(-2*f0[:2,:2]/3, -3*f0[2:,2:]/2)
H5 = block(s.ones(1),D0.T,-D0,s.eye(4)+star_f0)
assert H2 == T.det()**2 * H5.det()
N, shift = 3, s.Matrix([2,1,-1,-2])
g = block(s.Matrix([[-N*N+(shift.T*k*shift)[0]]]), shift.T*k, k*shift,k)
v = -M*D/s.sqrt(H2)
electric = N*v+f.T*shift
F = block(s.zeros(1),electric.T,-electric,f)
assert s.simplify(-(g+F).det()*H2-N*N*(k+f).det()**2) == 0
assert s.simplify(sym((g+F).inv()) - (g-F*g.inv()*F).inv()) == s.zeros(5)
assert s.simplify(1-(v.T*M.inv()*v)[0]) > 0
# Arbitrary mixed velocity terms in a graph on a ten-dimensional chart.
k0 = s.diag(-1,1,2,1,2)
h = s.diag(1,2,1,3,2)
R = s.Matrix(5,5,lambda i,j:s.Rational((3*i+2*j)%7-3, 29))
U = block(k0+s.Rational(1,11)*skew(s.Matrix(5,5,lambda i,j:(i*j+j*j)%5)),
          R,-R.T,h.inv())
P = U.inv()
S, A = sym(P), skew(P)
assert U.det() < 0 and S[0,0] < 0
assert S == P.T*s.diag(k0,h.inv())*P
K = U[:5,:5]+R*h*R.T
assert U.det()*h.det() == K.det() and S[:5,:5] == sym(K.inv())
# Differentiate explicitly for an independent skew direction.
Z = skew(s.Matrix(10,10,lambda i,j:(i**2+5*j+i*j*j)%11))
delta = skew(-P*Z*P)+s.trace(P*Z)*A/2
def alt(i,j,k,l):
    return A[i,j]*A[k,l]-A[i,k]*A[j,l]+A[i,l]*A[j,k]


for i,j in combinations(range(10),2):
    assert delta[i,j]+(S*Z*S)[i,j] == -sum(
        alt(i,j,k,l)*Z[k,l] for k,l in combinations(range(10),2))
    for k,l in combinations(range(10),2):
        assert alt(i,j,k,l) == -alt(k,j,i,l)
# Independent Maxwell block for each of the nine spatial derivative axes.
pairs = list(combinations(range(9),2))
dim = len(pairs)+9
def symbol(j):
    B = s.zeros(dim)
    for n,(a,b) in enumerate(pairs,9):
        B[n,b] -= int(a==j)
        B[n,a] += int(b==j)
    for i in range(9):
        if i != j:
            B[i,9+pairs.index(tuple(sorted((i,j))))] = -1 if j<i else 1
    return B


for j in range(9):
    L = symbol(j)
    assert L == L.T and L**3 == L and s.trace(L**2) == 16
L = sum((a*symbol(j) for j,a in enumerate([2,1,0,2,1,3,-2,0,1])),s.zeros(dim))
assert L**3 == 24*L
print("Shift, reduced determinant, ten-index tensor and symmetric speed symbols passed.")
