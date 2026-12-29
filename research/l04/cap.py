"""Exact certificate for the 1,939 cap. No external LP solver needed."""
from fractions import Fraction as Q
from math import lcm

def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x,y in zip(a,b))

types = ("12", "8", "7", "6", "5", "4", "3", "32", "322", "3222", "1p")
Y = (248, 133, 105, 78, 52, 28, 8, 9, 11, 13, 27)
# Hamada-Loges, 2507.20949v1, Table 4, rows 1,2,9, with N^(1 perp).
L1 = (9,5,4,3,2,1,0,0,0,0,1)
L2 = tuple(Q(i,3) for i in (26,14,11,8,5,3,1,1,1,2,3))
L9 = tuple(Q(i,6) for i in (51,27,21,16,11,6,2,2,3,4,6))

# Each tuple contains the magnitudes of the component squares.
clusters = [(12,), (8,), (7,), (6,), (5,), (4,), (3,),
            (3,2), (3,2,2), (3,2,2,2), ()]
P = tuple(sum((Q(b-1,2)+(b==12) for b in C),Q(0)) for C in clusters)
assert P == tuple(Q(i,2) for i in (13,7,6,5,4,3,2,3,4,5,0))

# For non-E marks use half the available current budget. At most two
# E marks, each worth 13/2, can be horizontal.
budget = [k*P[0]+Q(20-8*k,2) for k in range(3)]
assert max(budget)==15
rows, factors = (L1,L2,L9,P), (128,261,162,26)
adj = tuple(dot(factors,col)-20*y for col,y in zip(zip(*rows),Y))
assert adj == (0,18,14,17,0,30,7,0,0,87,11)
gap = 29*20-sum(factors)
cap = 20*273+26*(max(budget)-1)
assert (gap,cap)==(3,5824)

# All nonzero contributions to cap - gap*T are at least seven.
units = [20] + [z for z in adj if z]
for mult, row in zip(factors, rows):
    units.append(Q(mult,lcm(*(Q(x).denominator for x in row))))
assert min(units)==7
assert [cap-gap*T for T in (1939,1940,1941,1942)] == [7,4,1,-2]
# Equality is possible at the level of just these five inequalities.
N = (191,0,0,0,110,0,1,219,81,0,0)
assert [dot(row,N) for row in rows] == [1939,1939,1939,1953]
assert 29*1939-dot(Y,N)==273
print("T <= 1939. The five aggregate inequalities admit T=1939.")
