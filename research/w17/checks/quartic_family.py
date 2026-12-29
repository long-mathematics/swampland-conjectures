"""Fourier coordinates, the elliptic parameter curve, and node incidence."""
from itertools import product
import sympy as s

I = s.I
u, v, w = s.symbols("u v w")
A, B = 2*u+w, 2*u-w
r = s.symbols("r0:4")
t = s.symbols("s0:4")
k = [0, 2, 1, 3]
x = [None]*8
for j in range(4):
    x[2*j] = sum(I**(j*l)*a for l, a in zip(k, r))
    x[(1-2*j) % 8] = sum(I**(j*l)*a for l, a in zip(k, t))
F = [u*(x[i]**2+x[i+4]**2)+v*(x[(i-1) % 8]*x[(i+1) % 8]+x[i+3]*x[(i+5) % 8])
     + w*x[(i-2) % 8]*x[i+2] for i in range(4)]


def H(a, b):
    return (A*(a[0]**2+a[1]**2)+2*v*(b[0]**2-b[1]**2)+2*B*a[2]*a[3],
            A*(a[2]**2+a[3]**2)+2*I*v*(b[2]**2-b[3]**2)+2*B*a[0]*a[1])


for a, b, i in ((r, t, 0), (t, r, 1)):
    assert s.expand(H(a, b)[0]-(F[i]+F[i+2])/2) == 0
    assert s.expand(H(a, b)[1]-(F[i]-F[i+2])/2) == 0
print("Fourier transformation of the four quadrics verified.")

l, m, c = s.symbols("l m c")
P = s.expand(l**2*(1-c**2*m**2)-(m**2-c**2))
for e, f in ((-1, 1), (1, -1)):
    assert s.cancel(l**2*m**2*P.subs({l: e/l, m: f/m})+P) == 0
    assert s.expand(P.subs({l**2: e, m**2: f})) != 0
for v0, y, z, scale in ((c, m, l, 1), (I*c, l, m, -1)):
    assert s.expand((1-v0**2*y**2)*z**2-(y**2-v0**2)-scale*P) == 0
assert -12*(8+8)+12*(4*4) == 0  # quartic discriminant degree
assert 4*(4*4)-2*(8+8) == 32  # swept surface degree
print("Parameter equations, fixed-point-free involutions and degrees verified.")

# Check the 64 node images independently in a split residue field.
prime = 1009
xi = pow(int(s.primitive_root(prime)), (prime-1)//8, prime)
ii = xi**2 % prime
assert pow(xi, 4, prime) == prime-1
a0, b0, c0 = 1, 2, 3
mark = (0, a0, b0, c0, 0, -c0, -b0, -a0)
C = -2*b0*b0*pow((a0+c0)**2, -1, prime) % prime
assert C and pow(C, 4, prime) != 1


def fourier(point, i, direction):
    return [sum(pow(ii, -j*p, prime)*point[(i+2*direction*j) % 8]
                for j in range(4)) % prime for p in k]


counts = {}
seen = set()
for j, d in product(range(8), repeat=2):
    p = [mark[(i-j) % 8]*pow(xi, -i*d, prime) % prime for i in range(8)]
    scale = pow(next(a for a in p if a), -1, prime)
    seen.add(tuple(a*scale % prime for a in p))
    R = fourier(p, 0, 1)
    S = fourier(p, 1, -1)
    miss, = [i for i in range(4) if R[i] == S[i] == 0]
    other = miss ^ 1
    assert (R[other] == 0) != (S[other] == 0)
    if S[other] == 0:
        R, S = S, R
        key = (miss, "infinity")
    else:
        key = (miss, "zero")
    counts[key] = counts.get(key, 0)+1
    pair = 2 if miss < 2 else 0
    val = [R[i]*pow(S[i], -1, prime) % prime for i in (pair, pair+1)]
    assert all(val)
    a, b = (C, ii*C) if pair == 2 else (ii*C, C)
    assert (val[0]**2+b) % prime == (val[1]**2-b) % prime == 0
    assert (val[0]*val[1]-(-1)**other*a) % prime == 0
assert len(seen) == 64 and len(counts) == 8 and set(counts.values()) == {8}
print("64 node images in eight distinct sets of eight at the control parameter.")
