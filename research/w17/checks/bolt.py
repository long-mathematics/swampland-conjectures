"""Independent Ricci test in five coordinates, Euclidean duality and causal signs."""
from itertools import product, permutations

import sympy as s

t, r, x, y, phi = s.symbols("t r x y phi", real=True)
a, Q, mass, c = s.symbols("a Q m c", real=True)
coords = (t, r, x, y, phi)
dim = len(coords)
inds = range(dim)
dt, dr, dx, dy, dp = s.eye(dim).columnspace()
P = r**2-a**2
S = 1-x*x
Sigma = P+a*a*S
Delta = P-2*mass*r+Q**2
eta = dy+a*S*dp
chi = P*dp-a*dy


def sq(w):
    return w*w.T


h = Sigma/Delta*sq(dr)+Sigma/S*sq(dx)+(Delta*sq(eta)+S*sq(chi))/Sigma
C = Q*r/Sigma*eta-c*dy
potential = -Q*x/Sigma*chi
g = h-sq(dt+C)


def exterior(w):
    return (w.jacobian(coords).T-w.jacobian(coords)).applyfunc(s.factor)


L = exterior(C)
F = exterior(potential)
# Orientation dr dx dy dphi on the base, sqrt(det h) = Sigma.
base = h[1:, 1:]
inv = base.inv(method="DM").applyfunc(s.factor)
assert s.factor(base.det()-Sigma**2) == 0
raised = (inv*F[1:, 1:]*inv).applyfunc(s.factor)
dual = s.zeros(4)
for i, j, k, l in permutations(range(4)):
    dual[i, j] += Sigma*s.LeviCivita(i, j, k, l)*raised[k, l]/2
assert (dual+L[1:, 1:]).applyfunc(s.factor) == s.zeros(4)
print("base Hodge dual and orientation passed")

# Compute all connection derivatives from the two-jet, then contract, with
# no use of the submersion Ricci formulas. Only r and x change the metric.
active = (1, 2)
dg = {i:g.diff(coords[i]) for i in active}
ddg = {(i, j):dg[i].diff(coords[j]) for i in active for j in active}
zero = s.zeros(dim)


def at(values):
    def val(z):
        return z.xreplace(values)
    G, M = val(g), val(F)
    I = G.inv()
    D = [val(dg.get(i, zero)) for i in inds]
    DD = [[val(ddg.get((i, j), zero)) for j in inds] for i in inds]
    DI = [-I*Dm*I for Dm in D]
    triples = list(product(inds, repeat=3))
    def bracket(D, l, j, k):
        return D[j][l, k]+D[k][l, j]-D[l][j, k]
    Ga = {(i,j,k):sum(I[i,l]*bracket(D,l,j,k) for l in inds)/2 for i,j,k in triples}
    def dconn(n, i, j, k):
        if n not in active:
            return 0
        return sum(DI[n][i,l]*bracket(D,l,j,k)+I[i,l]*bracket(DD[n],l,j,k)
                   for l in inds)/2
    Ric = s.Matrix(dim, dim, lambda j, k:sum(
        dconn(i, i, j, k)-dconn(k, i, j, i)
        +sum(Ga[i,i,l]*Ga[l,j,k]-Ga[i,k,l]*Ga[l,j,i] for l in inds)
        for i in inds))
    norm = -(I*M*I*M).trace()/2
    stress = s.Rational(3, 2)*M*I*M.T-G*norm/2
    assert Ric == stress, (values, Ric-stress)
    assert norm != 0
    assert 1+(I[0, 0]) == (val(C).T*I*val(C))[0]


for sample in [(5, 0, 1, 2, 1, 0), (7, 2, 3, 5, 2, -2),
               (12, -3, 5, 7, 6, 4), (6, 3, -1, 4, 2, 2)]:
    rr, xx, aa, qq, mm, cc = sample
    at({r:s.Integer(rr), x:s.Rational(xx, 5), a:s.Integer(aa),
        Q:s.Integer(qq), mass:s.Integer(mm), c:s.Rational(cc, 5)})
print("all five-dimensional Einstein components at four rational sample points passed")

R, d, b, J, w = s.symbols("R d b J w", positive=True)
D0 = R**2-a**2
charge2 = R**2+a**2-2*R*d
assert s.factor(Delta.subs({mass:R-d, Q:s.sqrt(charge2)})-(r-R)*(r-R+2*d)) == 0
assert s.factor(P-D0*r/R-(r-R)*(r+a**2/R)) == 0
assert s.factor(1-charge2*R**2/D0**2-(2*d*R**3-3*a**2*R**2+a**4)/D0**2) == 0
poly = (w+2*d)*P.subs(r, R+w)-w*(R+w+a**2/R)**2
target = 2*d*D0+(4*d*R-3*a**2-a**4/R**2)*w+2*(d-a**2/R)*w**2
assert s.factor(poly-target) == 0
threshold = (3*a**2*R**2-a**4)/(2*R**3)
assert s.factor((4*d*R-3*a**2-a**4/R**2).subs(d,threshold)-3*a**2*D0/R**2) == 0
assert s.factor(2*(threshold-a**2/R)-a**2*D0/R**3) == 0
# On the bolt the smooth magnetic field integrates to 4 pi Q, up to orientation.
assert s.factor(F[2, 4].subs(r,R)-s.diff(-Q*x*D0/(R**2-a**2*x**2), x)) == 0
assert s.factor(potential[4].subs({r:R, x:-1})-potential[4].subs({r:R, x:1})-2*Q) == 0
print("causal polynomial, smooth collapse and magnetic period passed")
