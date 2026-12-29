"""Reduced wave system, constraint propagation, limiting flux and matching signs."""
import sympy as s

a, v, l, d, q, mu, e, k = s.symbols("a v l delta q mu e k", positive=True)
f, g, h, b, E = s.symbols("f g h b E", real=True)
z = a+v
theta = z+l
B2 = d**3*b**2/e**2
F2 = d**2*f**2/(16*s.pi)
S = 8*s.pi*F2/d
Fa = S*(2*E-1)+B2
Fv = -S+B2
Fl = -S*(1+2*d*h**2)-B2
assert s.expand(Fa+Fv+Fl - (d/2*(2*E-3-2*d*h**2)*f**2+B2)) == 0
assert s.expand(Fa+Fv-d*(E-1)*f**2-2*B2) == 0
assert s.expand((Fa*2/d)-(2*E-1)*f**2-2*d**2*b**2/e**2) == 0
physical_B = mu**2*d**2*b/q
assert s.factor((physical_B**2/(mu**2*d)).subs(q, e*mu)-B2) == 0
current = 2*q*mu*s.sqrt(d)*h*F2
assert s.factor((-4*s.pi*current*q/(mu**3*d**s.Rational(5,2))).subs(q, e*mu)
                +e**2*h*f**2/2) == 0
V = h**2+(1-E)/d
rhs = {a:Fa-a*theta, v:Fv-v*theta, l:Fl-l*theta, f:g, g:-theta*g+V*f,
       h:-d*b-l*h, b:-z*b-e**2*h*f**2/2, E:-2*a*E}
res = z*l+a*v-B2-d**2*(g**2-V*f**2)/2
assert s.factor(sum(s.diff(res, y)*dy for y,dy in rhs.items())+2*theta*res) == 0

x = s.symbols("x", positive=True)
u, y = s.Function("u")(x), s.Function("y")(x)
assert s.limit(V.subs(E, (1+d)*s.exp(-d*u)), d, 0) == h**2+u-1
assert s.simplify(((x**k*y).diff(x,2)+(x**k*y).diff(x)/x-k**2*x**(k-2)*y)
                  -x**k*(y.diff(x,2)+(2*k+1)*y.diff(x)/x)) == 0
# Compact test of the limiting flux formula at many angular numbers
for j in range(1,8):
    fixture = x**j*(1-x)**3
    t = s.symbols("t", positive=True)
    bs = s.integrate((fixture**2/x).subs(x,t),(t,x,1))*j/2
    assert s.integrate(bs*x-j*x*fixture**2/4,(x,0,1)) == 0
# Wronskian used on either side of the matching sphere
f1,f2,g1,g2,u1,u2 = s.symbols("f1 f2 g1 g2 u1 u2")
eq = lambda w, wp, U: -wp/x+(k**2/x**2+U-1)*w
assert s.expand(g2*f1-g1*f2+x*(eq(f2,g2,u2)*f1-eq(f1,g1,u1)*f2)
                -x*(u2-u1)*f1*f2) == 0
r = s.symbols("r", positive=True)
ratio = s.Rational(1,2)+s.Rational(3,2)*r/(1+r)
assert (1-ratio/2).simplify().is_positive and (2*ratio-1).simplify().is_positive
print("Scaled currents, radial Einstein constraint, scalar limit, flux and matching passed.")
