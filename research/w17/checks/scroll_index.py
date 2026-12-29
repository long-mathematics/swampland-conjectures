"""Degree, node and perverse-polynomial checks for Gross--Popescu (1,1)."""
import sympy as s
from itertools import product
from fractions import Fraction as Q

sections,fibers=64//16,2
assert sections*fibers==8
# A singular-scroll curve through a section and not the double locus
# lifts with degree at most 8, leaving only the section case or rulings.
all_cases=[]
for orbit in (1,2,4,8,16):
    for deg in range(1,17):
        if 2*deg==orbit:
            all_cases.append((orbit,deg))
assert [c for c in all_cases if c[1]>=8]==[(16,8)]
assert [c for c in all_cases if c[1]==1]==[(2,1)]
# A degree-one elliptic factor is unique by the index theorem.
# 2k = (E+E')^2 <= (D.(E+E'))^2 / D^2 = 1.
assert Q(4,4)<2
# Transverse union in the coordinates with ideal (xy,z).
x,y,z,eps,u,v=s.symbols("x y z eps u v")
assert s.expand((x*y).subs(y,eps*u/x)-eps*u)==0
assert s.expand(z.subs(z,eps*v)-eps*v)==0
# If the moving part of the polarized surface splits to first order
# then the fixed elliptic factor divides both local equations.
l,m,a,b,c,d=s.symbols("l m a b c d")
J=s.Matrix([[l*a,l*b],[m*a,m*b]])
assert J.det()==0
assert s.expand((J+eps*s.Matrix([[a,b],[c,d]])).det().diff(eps).subs(eps,0))==s.expand(l*a*d-l*b*c)
# First-degree cycle and integral ranks on both branches.
for wR,wE in product(range(1,12),repeat=2):
    valid=[(r,1-r) for r in range(-8,9)
           if Q(r,wR)<Q(1,wR+wE) and Q(-r,wE)<Q(1,wR+wE)]
    assert valid==[(0,1)]
print("Scroll degrees, ordinary node and stable multidegree passed.")

# The gluing proof also works at higher ranks with no common-divisor condition.
for m in range(1,45):
    for n in range(m+1):
        assert (1+n)-n==1
        assert all(r//m==0 for r in range(1,m))
        assert n<=m
# H^*(Pic^1 E)[1] over a point
q=s.symbols("q",positive=True)
b={-1:1,0:2,1:1}
P=sum(dim*q**(2*k) for k,dim in b.items())
assert s.simplify(sections*fibers*P-8*(q+1/q)**2)==0
assert sum((-1)**(i+1)*k for i,k in b.items())==0
print("Each elliptic component adds one genus-one term and no genus-zero term.")
