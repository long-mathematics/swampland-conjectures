"""Check the order-five formula directly in the two little-group variables.

Pure Python. Use sparse polynomials in X,Y, not an unrefined evaluation.
Index i of a twisted series represents the physical exponent i-1.
"""
from collections import Counter
from itertools import product
from math import isqrt

N = 101
one = {(0,0):1}
x = {(1,0):1}
y = {(0,1):1}
vec = {(1,1):1}
alt = {(2,0):1,(0,2):1,(0,0):-2}
delta = {(0,0):4,(1,0):-2,(0,1):-2,(1,1):1}

def add(a,b,d=1):
    for key,v in b.items():
        w = a.get(key,0)+d*v
        if w:
            a[key]=w
        else:
            a.pop(key,None)

def mac(a,b,c,d=1):
    for (j,k),u in c.items():
        for (r,s),v in b.items():
            label = (j+r,k+s)
            w = a.get(label,0)+u*v*d
            if w:
                a[label]=w
            else:
                a.pop(label,None)

def times(a,k,coeff,den=False):
    indices = range(k,len(a)) if den else range(len(a)-1,k-1,-1)
    for i in indices:
        for j,(d,c) in enumerate(coeff,1):
            if j*k>i:
                break
            mac(a[i],a[i-j*k],c,-d if den else d)

def build(twist):
    a = [dict(one)]+[{} for _ in range(N)]
    for k in range(1,N+1):
        if k%5:
            if twist:
                c = x if k%5 in (twist,5-twist) else y
                times(a,k,[(-1,c),(1,one)])
                times(a,k,[(-1,one)],True)
        else:
            times(a,k,[(-1,vec),(1,alt),(-1,vec),(1,one)],True)
            if not twist:
                for c in (x,y,x,y):
                    times(a,k,[(-1,c),(1,one)])
                    times(a,k,[(-1,one)],True)
    return a

def H(n):
    return sum(n//d*(0,1,-1,-1,1)[d%5] for d in range(1,n+1) if n%d==0)

def reduce_spin(p):
    a = Counter()
    for (r,s),v in p.items():
        a[s]+=2**r*v
    return {j:v for j,v in a.items() if v}

def evaluate(p,X,Y):
    return sum(v*X**r*Y**s for (r,s),v in p.items())

def test():
    a,b,osc = build(1),build(2),build(None)
    assert a[1] != b[1] and a[:1]+a[2:] == b[:1]+b[2:]
    for n in range(1,N):
        f=a[n+1]
        assert evaluate(f,-2,-2)>0
        zero = n%5 in (2,3)
        assert (not reduce_spin(f)) == zero
        s=evaluate(f,2,2)
        assert (s==0 if zero else s>0 if n%5==4 else s<0)
        if zero:
            p={}
            for j in range(0,n,5):
                assert H(n-j)>0
                mac(p,osc[j],delta,H(n-j))
            assert f==p, n
            assert evaluate(f,-2,-2)%16==0
    print('Two-variable twisted characters through n =',N-1)
    print('Left polarization counts at n=1..10:',[evaluate(p,-2,-2) for p in a[2:12]])

    # Unrelated combinatorial check from the two nontrivial A4 cosets up to sign.
    # v_i = a_i - d/5,  sum a_i = d. Each |a_i| <= sqrt((2N+d^2)/5).
    for d in (1,2):
        cap=isqrt((2*N+d*d)//5)
        c=Counter()
        for w in product(range(-cap,cap+1),repeat=4):
            u=w+(d-sum(w),)
            n=(5*sum(z*z for z in u)-d*d)//2
            if n<=N:
                c[n]+=1
        for n in range((d*(5-d))//2,N+1,5):
            assert c[n]==5*H(n)
        print('Weight counts in coset',d,sorted(c.items())[:4])

if __name__=='__main__':
    test()
