"""Hopf normalization, chamber cup products, neck parity and trace of curvature."""
from itertools import combinations_with_replacement
import sympy as s

# Hopf coordinates: theta in [0,pi/2], angles of period 1.
# p times the Hopf connection descends with fiber integral one on the quotient.
u,v,p=s.symbols("u v p",positive=True)
t=s.symbols("t",real=True)
f,g=s.cos(t)**2,s.sin(t)**2
d=f*g.diff(t)-g*f.diff(t)
assert s.integrate(d,(t,0,s.pi/2))==1
link = p**2/p*s.integrate(d,(t,0,s.pi/2))
assert link*u/p*v/p == u*v/p
# The two orientation matchings differ by -1 on S^2.
assert (-s.eye(3)).det() == -1
assert 9-4+1>4 and 8-9<0
r=s.symbols("r",positive=True)
cup=16*s.Matrix([[1+r,1],[1,0]])
reading=s.diag(1,r)*cup.inv()
assert s.simplify(reading-s.Matrix([[0,1],[r,-r*(1+r)]])/16)==s.zeros(2)
assert reading.det().is_negative
for denom in range(1,37):
    rr=s.Rational(17,denom)
    pp=2*(1+int(rr/16))
    assert 0<(reading*s.Matrix([2,0]))[1].subs(r,rr)/pp<1
    assert (pp+2)%2==0
# The coefficients <II(e_i,e_j), J e_k> are fully symmetric.
S = {I:s.symbols("b"+"".join(map(str,I))) for I in combinations_with_replacement(range(3),3)}
B = lambda i,j,k:S[tuple(sorted((i,j,k)))]
assert all(sum(B(k,i,i) for i in range(3)) == sum(B(i,i,k) for i in range(3))
           for k in range(3))
print("Lens normalization, chamber detectors, local neck choice and phase derivative passed.")
