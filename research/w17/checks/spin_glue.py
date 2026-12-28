"""Test the RNS lattice with both spin structures against the GS answer.

k is the original internal twist. d gives the A*/A label of P.
z gives rho.P modulo five. Squared momenta are in hundredths.
"""
from collections import Counter
from itertools import product
from math import isqrt
import characters
N = 30


def calc():
    characters.N = N+1
    a=characters.build(1)
    target={n:(characters.evaluate(a[n+1],-2,-2),characters.evaluate(a[n+1],2,2)) for n in range(1,N+1)}
    cap=40*N+100
    radius=isqrt(cap)
    # Eight transverse bosons and four bosonized fermions.
    part=[1]+[0]*(cap//200)
    for m in range(1,len(part)):
        for _ in range(12):
            for j in range(m,len(part)):part[j]+=part[j-m]
    cases=Counter()
    for k in range(5):
        # Spin and external weights, with both GSO projections.
        f=Counter()
        for ramond in range(2):
            shifts=(4*k,8*k,0,0)
            choices=[range(-radius+((radius+5*ramond+t)%10),radius+1,10) for t in shifts]
            for y in product(*choices):
                sq=sum(i*i for i in y)
                if sq>cap:continue
                a1,a2,a3,a4=[(u-t-5*ramond)//10 for u,t in zip(y,shifts)]
                if (a1+a2+a3+a4+ramond)%2!=1: continue
                c=(2*a1+4*a2+3*ramond)%5
                f[sq,c,ramond]+=1
        for d in range(5):
            # Enumerate the glued left A4 weight before imposing the g projector.
            W=(2,1,0,-1,-2)
            choices=[range(-radius+((radius-2*d+2*k*t)%10),radius+1,10) for t in W[:4]]
            bos=Counter()
            for z in product(*choices):
                z=(*z,-sum(z))
                sq=sum(i*i for i in z)
                if sq>cap:continue
                c=(sum(t*(i-2*k*t) for t,i in zip(W,z))//10-k)%5
                bos[sq,c]+=1
            vals=Counter()
            for (sq,c),occ in bos.items():
                for (fsq,fc,i),fo in f.items():
                    p=sq+fsq
                    if p>cap:continue
                    assert (p-100)%40==0,(p,k,d)
                    for j in range(1+(cap-p)//200):
                        n=(p-100)//40+5*j
                        vals[n,(c+fc)%5,i]+=occ*fo*part[j]
            for z in range(5):
                for n in range(1,N+1):
                    x, y = vals[n,z,0], vals[n,z,1]
                    actual = x+y, x-y
                    if (n-d*(5-d)//2-k*z-4*k*k)%5:
                        assert actual==(0,0)
                        continue
                    cases[n,actual]+=1
                    if k or d or z:
                        assert actual==target[n],(n,d,k,z,actual,target[n])
                    else:
                        assert actual[1]==-4*target[n][1]
    assert sum(cases.values())==125*(N//5)
    print("All 125 right cosets through n =",N,"matched in both signs")

if __name__ == "__main__":
    calc()
