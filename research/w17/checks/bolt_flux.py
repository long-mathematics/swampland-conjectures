"""Tangent-space flux identities in 11D and exact brackets at fixed infinity."""
from fractions import Fraction as F
from itertools import combinations, product

import sympy as sp


def sign(i, j):
    return (-1)**sum(x > y for x in i for y in j)


def add(*forms):
    out = {}
    for f in forms:
        for k, c in f.items():
            out[k] = out.get(k, 0) + c
    return {k: c for k, c in out.items() if c != 0}


def scale(c, f):
    return {k: c*v for k, v in f.items()}


def wedge(f, g):
    return add(*({tuple(sorted(i+j)): v*w*sign(i, j)}
                 for i, v in f.items() for j, w in g.items()
                 if set(i).isdisjoint(j)))


def star(f, dim):
    out = {}
    for i, v in f.items():
        j = tuple(sorted(set(dim)-set(i)))
        out[j] = sign(i, j)*(-1 if 0 in i else 1)*v
    return out


def contract(a, f):
    return {tuple(x for x in i if x != a): (-1)**i.index(a)*v
            for i, v in f.items() if a in i}


def pair(f, g):
    return sum(v*g.get(i, 0)*(-1 if 0 in i else 1) for i, v in f.items())


# Generic Euclidean two-form, quaternionic triple and one spectator bivector.
all_dirs = range(11)
base = range(1, 5)
M = dict(zip(combinations(base, 2), sp.symbols('m:6')))
L = scale(-1, star(M, base))
W1 = {(5, 6): 1, (7, 8): 1}
W2 = {(5, 7): 1, (6, 8): -1}
V = {(9, 10): 1}
rho, gamma = sp.symbols("rho gamma")
G = add(wedge(M, W1), scale(gamma, wedge(M, V)), scale(rho, wedge(L, W2)))
dual = star(G, all_dirs)
assert all(0 in k for k in dual)
# dTheta = gamma L. Remaining factors are closed.
cs = add(scale(gamma, wedge(L, contract(0, dual))), scale(sp.S.Half, wedge(G, G)))


def zero(expr):
    assert sp.rem(sp.expand(expr), gamma**2-1-rho**2, gamma) == 0, expr


for coeff in cs.values():
    zero(coeff)
norm = pair(M, M)
zero(pair(G, G)-3*gamma**2*norm)
for i, j in product(all_dirs, repeat=2):
    metric = int(i == j)*(-1 if i == 0 else 1)
    twice_stress = pair(contract(i, G), contract(j, G))-metric*pair(G, G)/3
    twice_ric = 0
    if i == j == 0:
        twice_ric = gamma**2*norm
    if i in base and j in base:
        twice_ric = (4*pair(contract(i, M), contract(j, M))-2*metric*norm
                     + gamma**2*pair(contract(i, L), contract(j, L)))
    zero(twice_ric-twice_stress)
print("generic horizontal two-form, 11D Chern-Simons and 121 Einstein components passed")

# For the existence test use upper endpoint 1/J, already outside the causal
# region, and halve the interval until the bracket is strictly inside.
def bracket(J, Q, Y, E):
    def fields(u):
        q2 = 1+u**2-2*u/J
        B2 = (J*Q*(1-u**2)/u)**2/q2
        c2 = q2/(1-u**2)**2
        return B2, c2
    hi = F(1, J)
    lo = hi
    while True:
        lo /= 2
        B2, c2 = fields(lo)
        if B2*(1-c2) > Y**2+E**2:
            break
    for _ in range(180):
        mid = (lo+hi)/2
        B2, c2 = fields(mid)
        if B2*(1-c2) > Y**2+E**2:
            lo = mid
        else:
            hi = mid
    for u, positive in ((lo, True), (hi, False)):
        B2, c2 = fields(u)
        gamma2 = 1+E**2/(B2*c2)
        assert 0 < gamma2*c2 < 1
        diff = B2*(1-gamma2*c2)-Y**2
        assert (diff > 0) == positive
        assert abs(diff)/Y**2 < F(1, 10**20)


for sample in product((3, 5, 7, 35, 1001), (1, 245, 10**7),
                      (F(1, 11), F(13)), (0, F(117, 13), F(10**5))):
    bracket(*sample)
print("90 rational brackets with positive rest radius passed")
