"""Internal NS scalar gap and uniform cylinder estimates. Exact rational bounds."""
from fractions import Fraction as F
from itertools import product
from math import factorial

# In a nonzero twist the two complex left bosons and NS fermions have signs
# chosen to minimize each energy. On the right all momentum weights are fifths.
rho=(2,-2,0,4,-4)
assert sum(rho)==0 and sum(x*x for x in rho)==40
for k in range(1,5):
    shifts=[min(k*i%5,-k*i%5) for i in (2,4)]
    assert sorted(shifts)==[1,2]
    assert sum(F(j*(5-j),50)+F(j*j,50) for j in shifts)==F(3,10)
    assert sorted((k*r)%5 for r in rho)==list(range(5))
# Untwisted weights through 2/5. Five times a weight has equal residues.
short=[]
for p in product(range(-4,5), repeat=4):
    v=p+(-sum(p),)
    if len(set(j%5 for j in v))==1 and sum(j*j for j in v)<=20:
        short.append(sum(j*j for j in v))
assert sorted(short)==[0]+[20]*10
print("NS-NS scalar weights have no entry in (0,2/5). The untwisted gap occurs.")

tau=F(3,5)
c=F(1,4)
z=F(2,5)-c
vacopen=1-tau*tau*c/z
vacclosed=1+c/z
assert vacopen==F(2,5) and vacclosed==F(8,3)
assert vacopen/vacclosed==F(3,20)
assert 2*c*(tau-1/tau)==-F(8,15)

# Machin formula and the alternating series. Bounds are inclusive.
def atan(r):
    p=F(1,r)
    L=sum((-1)**i*p**(2*i+1)/(2*i+1) for i in range(10))
    return L,L+p**21/21
a,b=atan(5)
c1,d=atan(239)
assert F(31415926,10**7)<16*a-4*d<16*b-4*c1<F(31415927,10**7)
def exp_pos(q):
    assert 0<=q<=10
    n=64
    s=sum(q**i/factorial(i) for i in range(n))
    return s,s+q**n/factorial(n)/(1-q/(n+1))
def epi(r):
    if r<0:
        lo,hi=epi(-r)
        return 1/hi,1/lo
    return exp_pos(F(31415926,10**7)*r)[0],exp_pos(F(31415927,10**7)*r)[1]
assert F(3,20)*epi(-F(8,15))[0]>F(1,36)
K=F(20,3)*epi(F(5,6))[1]
assert K<92
T=F(18,5)
N=(epi(1/(2*T))[0]-K*epi(-(T-tau)/2)[1])*epi(-T/2)[0]
assert N>F(1,400)
assert K*epi((1-tau)/2)[1]<172
print("g > 1/6. Z(3/5) < 92 g², Z(1) < 172 g², N(h < 1/2) > g²/400.")

# Change between open and closed zero-mode measures at t=1/s.
# Four free bosonic oscillator factors give t² under S.
assert -F(3,2)+2==F(1,2)
assert -F(1,2)-2==-F(5,2)
assert F(1,1)/(F(3,2)-1)==2 and F(1,1)/(F(5,2)-1)==F(2,3)
print("The two long-cylinder measures have integrals 2 and 2/3.")
