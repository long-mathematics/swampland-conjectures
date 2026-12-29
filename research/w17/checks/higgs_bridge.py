"""Round filling of the two charged mouths."""
from sympy import Matrix, diff, diag, simplify, symbols

r,a,m,C,k,b,S,w,g = symbols("r a m C k b S w g", positive=True)
lam = m*m - C*C*a*a
A = C*C*r+2*m+a*a/r
W = -r*diff(A, r)/A
assert simplify(W-(a*a/r-C*C*r)/A) == 0
assert simplify(1-W**2-4*lam/A**2-4*(m*A-2*lam)/A**2) == 0
assert simplify(-r*diff(W, r)/A-(1-W**2-4*lam/A**2)/(2*A)) == 0
assert simplify(W.subs(r, a/(8*C))-63*a*C/(65*a*C+16*m)) == 0
D = (1-w*w-4*lam/S**2)/(2*S)
acc = (1-g*g)*D-g*g*b
vel2 = g*g*(D+b)/(2*k*k*S)
assert simplify(2*(1-w*w-2*S*acc)/S**2-8*k*k*(lam/(k*k*S**4)+vel2)) == 0
y = symbols("y", real=True)
half = S-b*y*y/2
assert simplify(diff(half, y, 2)+b) == 0
mid = vel2.subs({g:1, w:diff(half, y), S:half})
assert simplify(mid.subs(y, -y)-mid) == 0
x,n,t = [Matrix(symbols(f"{s}:3")) for s in ("x","n","t")]
R = diag(1, 1, -1)
assert simplify((R*x).dot((R*n).cross(R*t))+x.dot(n.cross(t))) == 0
print("One exterior: charged collars, bridge curvature, reflection and flux sign passed.")
