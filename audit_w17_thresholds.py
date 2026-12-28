"""Independently check the winding-28 bounds with exact fractions."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise SystemExit("Run with assertions enabled (omit -O).")


def F(z):
    a,b,c = z
    return Q(a*a,4)+b*b-b*c+2*c*c

z = (21,14,7)
lim = 11+Q(1,112)
eps = Q(1,672)
assert lim*(28+Q(1,112))/512**2 < eps
assert F(z)==Q(1225,4) and lim-F(z)/28==Q(1,14)
good=[]
bad=[]
for i in range(1,28):
    center=tuple(Q(i*v,28) for v in z)
    for d in product(range(-2,3), repeat=3):
        x=tuple(round(v)+h for v,h in zip(center,d))
        fx=F(x)
        exc=fx/i+F(tuple(v-h for v,h in zip(z,x)))/(28-i)-lim
        assert exc==Q(28,i*(28-i))*F(tuple(h-v for v,h in zip(center,x)))-Q(1,14)
        if exc>=eps:
            bad.append(exc)
            continue
        assert i%7 or x[0]%7
        low=fx/i-((fx+1)//i)
        assert low>=Q(1,12)
        good.append((i,x,exc,low))
print('Uniform bound at lambda >= 512: candidates',len(good),'smallest excluded excess',min(bad),
      'smallest positive debt',min(v[3] for v in good))
assert len(good)==30 and min(bad)==eps and min(v[3] for v in good)==Q(1,12)
for item in good: print(*item)

# Sharper finite cutoff. Pick one positive winding i with delta_i<=1/112.
tight=[]
for i in range(1,28):
    alpha = 7 if i%7==0 else 1
    coeff=max(Q(1,112*i),(Q(1,112)+Q(alpha,i))/(28-i))
    assert coeff<=Q(1,20)
    center=tuple(Q(i*v,28) for v in z)
    assert (lim*(1+coeff/12**2)-F(z)/28)*i*(28-i)/28 < Q(3,5)
    for d in product(range(-2,3), repeat=3):
        x=tuple(round(v)+h for v,h in zip(center,d))
        fx=F(x)
        exc=fx/i+F(tuple(v-h for v,h in zip(z,x)))/(28-i)-lim
        if exc>lim*coeff/12**2: continue
        cap=7 if i%7==x[0]%7==0 else 1
        low=fx/i-((fx+cap)//i)
        assert low > Q(1,112)*(1+lim/(i*12**2))
        tight.append((i,x,low))
minimum=min(v[2] for v in tight)
assert len(tight)==32 and minimum==Q(1,12)
print('Winding-dependent bound at lambda >= 12: candidates',len(tight),
      'minimum deficit',minimum)
