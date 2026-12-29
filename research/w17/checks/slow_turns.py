"""Flux correction, normal speed, residual measure and evolution hierarchy."""
import sympy as s
from fractions import Fraction as Q

sigma,t,x,W,q,c,V,A,B,R = s.symbols("sigma t x W q c V A B R",positive=True)
# Smooth top forms varying with longitudinal coordinate, fixed integral.
# K(d_l beta) includes primitives with both s,x dependence.
l = s.symbols("l", real=True)
f = s.sin(l/W)
beta = V + f*s.cos(sigma) + f**2*s.sin(x)*s.sin(sigma)
primitive = f*s.sin(sigma)-f**2*s.sin(x)*s.cos(sigma)
assert s.simplify(s.diff(primitive,sigma) - (beta-V)) == 0
correction = s.diff(primitive,l)
assert s.simplify(s.diff(beta,l)-s.diff(correction,sigma)) == 0
assert s.diff(beta,l) != 0
assert not s.simplify(W*correction.subs(l,t*W)).has(W)
# Profile w=f*r exp(i s) with fixed normal metric A and curve area B.
# R(l) keeps integral constant. The speed has no dependence on the
# orientation of the loop.
r, N, mu = s.symbols("r N mu",positive=True)
I = 2*s.pi*A*f*f*r*r
R2 = (N*mu*c-I)/(2*s.pi*B)
assert s.cancel((2*s.pi*B*R2+I)/c-N*mu) == 0
assert not s.simplify(W*s.diff(R2,l).subs(l,t*W)).has(W)
# Smooth flare x=W h(q/W), curvature W^-1 times a fixed function.
h = s.Function("h")
profile = W*h(q/W)
curvature = s.diff(profile,q,2)/(1+s.diff(profile,q)**2)**s.Rational(3,2)
assert s.simplify(W*curvature.subs(q,t*W)) == s.diff(h(t),t,2)/(
    1+s.diff(h(t),t)**2)**s.Rational(3,2)
# Distinguish derivative and growing support in the residual estimate.
residual = s.cos(l/W)/W
assert s.integrate(residual**2,(l,0,s.pi*W)) == s.pi/(2*W)
assert -Q(1,2)+Q(1,5)<-Q(1,4)
assert 0 < Q(1,2) < Q(3,4) < 1
print("Mixed correction, flux, flare curvature and integrated residual scaling passed.")
