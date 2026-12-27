"""Cross-check W17 wall transport and bulk-exchange saddle. Python 3, scipy."""
from fractions import Fraction as Q
from math import pi, sqrt, exp, cos
from itertools import product
from scipy.integrate import quad
from scipy.special import k1

# Right wall. Half-link flux is measured in units of doubled C.
q = -Q(8,3)
assert 9*q == -24 and q % 1 == Q(1,3)
for i in range(3):
    v = (1,-1,i,i,2*i,0,0,0)
    assert (sum(t*t for t in v)//2) % 3 == 1
    for mismatch in range(-6,7):
        flux = q + Q(mismatch,3)
        residue = (q-flux) % 1
        assert (residue == 0) == (mismatch % 3 == 0)
# Explicit radial field: cylinder for r=1 from 0 to infinity.
side = quad(lambda t: -1.5*(1+t*t)**(-2.5),0,float('inf'))[0]
assert abs(side+1)<1e-12

# L1=H=1. Triangle torus, complex basis (1,exp(2 pi i/3)).
def distance(a,b):
    u,v = a+1/3,b+2/3
    return sqrt(u*u-u*v+v*v)

def coeff(n,N):
    m = n*pi
    return sum(m*k1(m*(r:=distance(a,b)))/(4*pi*pi*r)
               for a,b in product(range(-N,N+1),repeat=2))
A = [0]+[coeff(n,16) for n in range(1,25)]
gap = 2*sum(A[1::2])

# Independent heat calculation. For small times use real images on
# both compact factors. For larger times use dual lattice and odd modes.
def integrand(t):
    if t < 0.08:
        tor = sum(exp(-distance(a,b)**2/(4*t))
                  for a,b in product(range(-6,7),repeat=2))/(4*pi*t)
        dz = sum((-1)**j*exp(-j*j/(4*t))
                 for j in range(-9,10))/sqrt(4*pi*t)
    else:
        tor = (2/sqrt(3))*sum(
            cos(2*pi*(a+2*b)/3)*exp(-16*pi*pi*t*(a*a+a*b+b*b)/3)
            for a,b in product(range(-5,6),repeat=2))
        dz = 2*sum(exp(-pi*pi*n*n*t) for n in range(1,16,2))
    return tor*dz/(4*pi*t)

heat = sum(quad(integrand,a,b,epsabs=2e-13)[0]
           for a,b in [(0,.08),(.08,1),(1,8)])
assert abs(heat-gap)<1e-10
assert gap > 6*pi*k1(pi/sqrt(3))*sqrt(3)/(4*pi*pi)
# On odd grids every 4-neighbour corner path hits the antidiagonal.
# Compute bottleneck with a priority queue, allowing asynchronous motion.
from heapq import heappush, heappop
N=60
def g(i):
    return sum(a*cos(n*pi*i/N) for n,a in enumerate(A))
def energy(i,j):
    return 2*g(0)-g(i-j)-g(i+j)
queue=[(0,0,0)]
seen=set()
while queue:
    cost,i,j=heappop(queue)
    if (i,j) in seen:
        continue
    seen.add((i,j))
    if i==j==N:
        break
    for x,y in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
        if 0<=x<=N and 0<=y<=N and (x,y) not in seen:
            heappush(queue,(max(cost,energy(x,y)),x,y))
assert gap-1e-12<=cost<=gap+sum(n*n*pi*pi*a for n,a in enumerate(A))/(2*N*N)+1e-12
for i in range(N+1):
    assert abs(energy(i,i)+g(2*i)-g(0))<1e-12
print("PASS: doubled wall data, radial transport, exchange and competing self term")
print(f"Bessel {gap:.12f}, heat {heat:.12f}, grid {cost:.12f}, first shell {6*pi*k1(pi/sqrt(3))*sqrt(3)/(4*pi*pi):.12f}")
print(f"Halfway gap {g(0)-g(N//2):.12f}")
# Independent hyperbolic substitution for the graph loss.
from math import cosh,sinh,atanh
for j in range(1,100):
    k = j/100
    t0 = atanh(k)
    for offset in (-t0,-t0/2,0,.1,2):
        t = t0+offset
        # D=2B(cosh(t)-1), divided by 2B
        excess = cosh(t)-1-k*sinh(t)
        assert abs(excess-(sqrt(1-k*k)*cosh(offset)-1))<1e-11
# Check the exact graph area of a conical spike with H=1.
for n in range(1,13):
    r=10.**(-n)
    D=pi*r/(3*(sqrt(1+r*r)+r))
    assert 0<D<=pi*r/3
print("PASS: graph loss and shrinking tents")
