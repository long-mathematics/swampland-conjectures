"""A rational homogeneous potential with pointwise lattice data on one ray."""
from fractions import Fraction as Q

# P = t^3 (131 s + 149 t)/(19 s + 261 t) at s=t=1.
p,q = Q(131,280), Q(19,280)
d = p-q
v = p*(1-p)-q*(1-q)
g = ((d-v)/2, v/2, (3-d-v)/2)
a,b,c = g
det = a*c-b*b
assert d==Q(2,5) and v==Q(13,70) and a>0 and det>0


def grad(x,y):
    return ((c*x-b*y)/det, (a*y-b*x)/det)


def dot(x,y):
    return a*x[0]*y[0]+b*(x[0]*y[1]+x[1]*y[0])+c*x[1]*y[1]


K = grad(0,Q(13,10))
L = grad(Q(1,4),Q(13,20))
U = (2,2)
T1 = (2/d,0)
T2 = (0,2/(3-d))
assert (dot(K,K),dot(K,L),dot(L,L)) == (Q(3,2),Q(1,2),Q(3,4))
assert (dot(T1,K),dot(T2,K),4*dot(T1,L),4*dot(T2,L)) == (0,1,5,2)
assert tuple((6*x+8*y)/5 for x,y in zip(K,L)) == U
assert (dot(U,K),dot(U,L)) == (Q(13,5),Q(9,5))
assert 2*Q(131,411)-2*Q(19,299) != d  # ratio s/t=2
print("One-ray rates",dot(U,K),dot(U,L))
