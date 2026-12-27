"""W17 seven-plane checks. Python 3.10+, SymPy, NumPy and SciPy for independent slab integrals."""
from itertools import product, combinations
from math import pi, exp, cos, sqrt
from fractions import Fraction as F
from scipy.integrate import quad
from scipy.special import k1
from collections import Counter

# E8 in doubled coordinates, plus the two local shifts.
roots = []
for i, j in combinations(range(8), 2):
    for s, t in product([-2, 2], repeat=2):
        r = [0]*8
        r[i], r[j] = s,t
        roots.append(tuple(r))
roots += [p for p in product([-1,1], repeat=8) if sum(p)%4 == 0]
assert len(set(roots)) == 240
S0 = (1,-1,0,0,0,0,0,0)
S1 = (0,0,1,1,2,0,0,0)
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def pair(r,v): return dot(r,v)//2
targets = [m for m in roots if pair(m,S0)%3==0 and pair(m,S1)%3]
assert {pair(m,S1)%3 for m in targets} == {1,2}

# Independent dynamic enumeration of shifted E8 shells.
# y=3*(2P)+2S. Bound from |y|^2 <= 56.
def shell(S):
    out = []
    def rec(p,y,e,parity):
        if len(p)==8:
            if sum(p)%4==0:
                out.append((p,y,e))
            return
        for a in range(-6+parity,7,2):
            b=3*a+2*S[len(p)]
            if e+b*b<=56:
                rec(p+(a,), y+(b,), e+b*b,parity)
    for k in [0,1]:
        rec((),(),0,k)
    return out

for i in (0,1,-1):
    S = tuple(a+i*b for a,b in zip(S0,S1))
    central = [r for r in roots if pair(r,S)%3==0]
    assert len(central) == (72 if i else 126)
    if i:
        assert dot(S,S)==8 and max(pair(r,S) for r in roots)==3
        # A8 root lattice via rank and number of roots, no type D8 or E7+A1.
        from sympy import Matrix
        assert Matrix(central).rank()==8
        assert Matrix(central).T*Matrix(central)==72*Matrix.eye(8)
        states = shell(S)
        assert Counter(e for _,_,e in states)=={32:9,56:36}
        for m in targets:
            for _,y,e in states:
                assert (dot(m,y)-4*i*pair(m,S1))%12==0
        # Nine minuscule weights and negative pairwise sums.
        f = [y for _,y,e in states if e==32]
        assert {tuple(-x-y for x,y in zip(p,q)) for p,q in combinations(f,2)}=={
            y for _,y,e in states if e==56}
        print('column',i,'unbroken roots',len(central),'shells',Counter(e for _,_,e in states))
print('Wilson root representatives with zero twist residue:',len(targets))

# Unit D4 weight and possible equivariant determinant mismatches.
C=((2,-1),(-1,2))
u = (F(2,3),F(1,3))
assert [dot(v,u) for v in C]==[1,0]
assert dot(u,(1,0))==F(2,3)
assert { (a-b)%3 for a,b in product(range(3),repeat=2) }=={0,1,2}
for a,b in product(range(3),repeat=2):
    assert ((a-b)%3==0)==(a==b)
    # circle lifted SU(9) x SU(3) block in SU(12)/Z3
    assert ((a-b)%3==0)==all(((3-j)*a+j*b)%3==0 for j in range(4))

# Flux at the Dirichlet magnetic-potential wall. Check integrated
# cosine/cosh formula against derivative of the mixed Green function.
def ratio(k,a):
    return exp(-k*(1-a))*(1+exp(-2*k*a))/(1+exp(-2*k))
for a in [0.0,.1,.5,.85,.95]:
    assert ratio(0,a)==1
    for k in (.1,1,3,6):
        # solve the two-by-two matching system at the source
        import numpy as np
        left,right=np.linalg.solve([[np.cosh(k*a),-np.sinh(k*(1-a))],
                 [k*np.sinh(k*a), k*np.cosh(k*(1-a))]],[0,1])
        assert abs(k*right-ratio(k,a))<1e-11
    val=quad(lambda k:k*ratio(k,a),0,np.inf,epsabs=1e-10)[0]
    # Radius-zero evaluation by images at signed distances 1+-a+2n.
    # Pair successive terms and accelerate the alternating series via trigamma.
    from scipy.special import polygamma
    images = sum((polygamma(1,(1+j*a)/4)-polygamma(1,(3+j*a)/4))/16
                 for j in [1,-1])
    assert abs((images-val)/val)<1e-10
    print('s/H', a, 'scaled axial flux 2pi*(H-s)^2*P(0)',round((1-a)**2*val,9))
    assert abs((1-a)**2*val-1)<2*(1-a)**2

# Positive Fourier coefficients: image counterterm identity and diagonal saddle.
A=[]
for n in range(1,25):
    m=pi*n
    total=0.
    for i,j in product(range(-10,11), repeat=2):
        x,y=i+1/3,j+2/3
        d=sqrt(x*x-x*y+y*y)
        total+=m*k1(m*d)/(4*pi*pi*d)
    A.append(total)
def g(t): return sum(a*cos((n+1)*pi*t) for n,a in enumerate(A))
assert abs(g(0)-g(1)-.166206818671)<1e-10
for i,j in product(range(21),repeat=2):
    x,y=i/20,j/20
    e=2*g(0)-g(x-y)-g(x+y)
    b=e+.5*(g(2*x)+g(2*y))-g(0)
    assert abs(b-sum(a*(cos(n*pi*x)-cos(n*pi*y))**2
                     for n,a in enumerate(A,1)))<1e-12
print('PASS. These calculations do not test the quantum boundary conditions.')
