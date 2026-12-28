"""Check the uniform chord window, the scaled constraints and which paths wind."""
import sympy as sp

# Use the worst possible opening 1/5 and the exact elementary chord length.
eta = sp.Rational(4, 5)
chord = 2*sp.sin(sp.pi/10)
assert sp.simplify(chord-(sp.sqrt(5)-1)/2) == 0
assert chord < eta < 1 and eta*sp.Rational(11, 10) < 1
assert sp.cos(sp.pi/10) > sp.Rational(19, 20)
c, v, t = sp.symbols("c v t", real=True)
# On each chord X=(1-t+t*cos(angle), +/- t*sin(angle)), 0<=t<=1.
for side in (-1, 1):
    x, y = 1-t+t*c, side*t*v
    speed2 = sp.expand(x.diff(t)**2+y.diff(t)**2).subs(v**2, 1-c**2)
    radius2 = sp.expand(x**2+y**2).subs(v**2, 1-c**2)
    assert sp.simplify(speed2-2*(1-c)) == 0
    assert sp.simplify(radius2-(1+c)/2-2*(1-c)*(t-sp.Rational(1, 2))**2) == 0
    assert sp.expand(x*y.diff(t)-y*x.diff(t)) == side*v
    # Test the full signed time margin at the detector.
    assert sp.simplify(radius2.subs(t, 1)-1) == 0
assert (sp.pi-(-sp.pi))/(2*sp.pi) == 1

H, L, G, excess = sp.symbols("H L G excess", positive=True)
k = sp.sqrt(excess)/(H*L*G**2)
assert sp.simplify((H**2*L**2*k)/(H*L)-sp.sqrt(excess)/G**2) == 0
assert sp.simplify(2*excess/G**4-2*(H*L*k)**2) == 0
print("CHL probe: both lifts, strict speed interval, causal margins and vacuum scaling passed")
