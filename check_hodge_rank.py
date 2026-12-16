"""Independent finite checks for the rank paper. Standard Python 3, no inputs."""
from fractions import Fraction as F
from math import gcd,isqrt
from itertools import product
from random import Random
import cmath

def check_binary():
    rng=Random(1216)
    for _ in range(5000):
        A,C=rng.randint(1,200),rng.randint(1,200)
        B=rng.randrange(-isqrt(A*C-1),isqrt(A*C-1)+1)
        E,H,x,y=[rng.randint(-300,300) for i in range(4)]
        G=-(A*x*x+2*B*x*y+C*y*y+2*E*x+2*H*y)
        D=A*C-B*B
        X,Y=D*y+A*H-B*E,A*x+B*y+E
        assert D>0 and X*X+D*Y*Y==(A*H-B*E)**2+D*(E*E-A*G)
    print('5000 binary completions passed')

def square_dist(mod,dim):
    single=[0]*mod
    for i in range(mod): single[(i*i)%mod]+=1
    vals=[1]+[0]*(mod-1)
    for _ in range(dim):
        nxt=[0]*mod
        for x,n in enumerate(vals):
            for y,m in enumerate(single):
                if m: nxt[(x+y)%mod]+=m*n
        vals=nxt
    return vals

def check_eight():
    # Jacobi eight-square formula compared with direct theta multiplication,
    # primitive inversion, and a p-adic calculation at the bad prime.
    limit=350
    reps=[1]+[0]*limit
    for k in range(8):
        reps=[reps[i]+2*sum(reps[i-j*j] for j in range(1,isqrt(i)+1)) for i in range(limit+1)]
    prim=[0]*(limit+1)
    for n in range(1,limit+1):
        prim[n]=reps[n]-sum(prim[n//(d*d)] for d in range(2,isqrt(n)+1) if n%(d*d)==0)
        assert reps[n]==16*sum((-1)**(n+d)*d**3 for d in range(1,n+1) if n%d==0)
    bad=square_dist(256,8)
    sub=square_dist(64,8)
    def primitive_two(n):
        return F(bad[n%256]-(256*sub[n//4%64] if n%4==0 else 0),256**7)
    for n in range(1,limit+1):
        odd=n
        while odd%2==0: odd//=2
        product_odd=F(1)
        p=3
        while p<=odd:
            if odd%p==0:
                product_odd*=1+F(1,p**3)
                while odd%p==0: odd//=p
            p+=2
        assert 16*n**3*primitive_two(n)*product_odd==prim[n],n
    print('350 eight-square shells, primitive densities and Jacobi formula passed')

def check_gauss():
    # Direct enumeration in two nonsingular binary blocks, including a bad prime.
    for A,B,C in [(2,1,3),(1,0,7),(6,2,4),(4,0,4)]:
        for b in range(1,18):
            roots=[cmath.exp(2j*cmath.pi*j/b) for j in range(b)]
            for a in range(b):
                if gcd(a,b)!=1: continue
                for u,v in [(0,0),(1,2),(6,6)]:
                    S=sum(roots[(a*(A*x*x+2*B*x*y+C*y*y)+u*x+v*y)%b] for x,y in product(range(b),repeat=2))
                    assert abs(S)**2<=min(b**4,4*(A*C-B*B)*b*b)+1e-6
    print('Twisted Gauss bounds passed')
def check_exponents():
    for r in range(5,5001):
        k=1-F(4,r)
        delta=F(r-4,8*r)
        eta=k*delta
        assert eta==F((r-4)**2,8*r*r)
        assert F(r,4)+r*delta<=F(r,2)-1-eta
        assert F(r,2)-1-eta>F(1,2)
    print('Exponent tests passed for ranks 5 through 5000')
def check_generic_vectors():
    # Z^(r-1) + Z of length M, omitting the first summand.
    # Covolume M is possible even with new minimum M and rank r.
    for r in (2, 3, 5, 8):
        for j in range(2, 14):
            T = 2**j
            omitted = sum(F(T**r, 2**i) for i in range(j+1, 32))
            assert F(T**(r-1), 2) <= omitted < T**(r-1)
            assert omitted > 1  # the tail need not be bounded independently of T
    print('Generic-sublattice tail tests passed')

def check_bad_primes():
    # A2 + <1,3,6> has rank 5, Gram determinant 54 and bad primes 2,3.
    # Direct enumeration vs the imprimitive correction at finite powers.
    for p, last in ((2, 4), (3, 3), (5, 2)):
        counts = [[1]]
        for a in range(1, last+1):
            m = p**a
            total, primitive = [0]*m, [0]*m
            for x, y, z, u, v in product(range(m), repeat=5):
                residue = (2*(x*x+x*y+y*y)+z*z+3*u*u+6*v*v) % m
                total[residue] += 1
                if x%p or y%p or z%p or u%p or v%p:
                    primitive[residue] += 1
            if a >= 2:
                for n in range(m):
                    correction = 0
                    if n%(p*p) == 0:
                        correction = p**5 * counts[a-2][n//(p*p)]
                    assert primitive[n] == total[n] - correction
            counts.append(total)
    print('Rank-five primitive correction at 2, 3 and 5 passed')

if __name__=='__main__':
    check_binary()
    check_eight()
    check_gauss()
    check_exponents()
    check_generic_vectors()
    check_bad_primes()
