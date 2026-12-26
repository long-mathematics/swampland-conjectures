"""Independent G21 finite check via O^3/(pi^3), with no matrix inversions."""
from itertools import product
# a+b*pi, where pi=zeta-1, a mod 9 and b mod 3. pi² = -3-3*pi
def plus(x,y): return tuple(((a+c)%9,(b+d)%3) for (a,b),(c,d) in zip(x,y))
def neg(x): return tuple(((-a)%9,(-b)%3) for a,b in x)
def pi(x): return tuple(((-3*b)%9,a%3) for a,b in x)
def conj(x): return tuple(((a-3*b)%9,(-b)%3) for a,b in x)
def zeta(t,j):
    for _ in range(j%3):
        a,b=t
        t=((a-3*b)%9,(a+b)%3)
    return t
def h(x): return tuple(zeta(t,j) for j,t in enumerate(x))
def p(x): return (x[2],x[0],x[1])
def c(x,j): return tuple(zeta(t,j if i==0 else 0) for i,t in enumerate(conj(x)))
def eligible(x,n):
    a,b=zip(*x)
    if n==0: return True
    if n==1: return sum(a)%3==0
    return len({i%3 for i in a})==1 and (n==2 or sum(b)%3==0)
for n in range(4):
    L={x for x in product(list(product(range(9),range(3))),repeat=3) if eligible(x,n)}
    I={pi(x) for x in L}
    assert len(L)==27*len(I)
    classes={}
    for x in sorted(L):
        if x not in classes:
            for y in I: classes[plus(x,y)]=x
    M=sorted(set(classes.values()))
    assert len(M)==27 and set(classes)==L
    def add(x,y): return classes[plus(x,y)]
    def sub(x,y): return classes[plus(x,neg(y))]
    def P(x): return classes[p(x)]
    def H(x): return classes[h(x)]
    def curve(x,j,s):
        # pi/bar(pi)=-zeta, zeta=1 in M
        t=c(x,j)
        return classes[t if s<0 else neg(t)]
    def act(f,x): return lambda v: add(x,f(v))
    def thrice(f): return all(f(f(f(t)))==t for t in M)
    ok=[]
    for x in M:
        F=act(P,x)
        if not thrice(F): continue
        for y in M:
            G=act(H,y)
            if thrice(G) and all(F(G(t))==G(F(t)) for t in M):
                ok.append((x,y))
    steps=[]
    size=len(ok)
    for j in range(3):
        if any(c(t,j) not in L for t in L): continue
        def works(x,y):
            F=act(P,x)
            G=act(H,y)
            for s in (-1,1):
                for v in M:
                    # Check c F c^-1 = G^j F, c G c^-1 = G^-1 on M.
                    def C(t): return add(curve(t,j,s),v)
                    def Gpow(t):
                        for _ in range(j): t=G(t)
                        return t
                    if all(C(F(t))==Gpow(F(C(t))) and C(G(t))==G(G(C(t))) for t in M):
                        return True
            return False
        ok=[(x,y) for x,y in ok if not works(x,y)]
        steps.append(len(ok))
    print(n,size,steps)
    assert not ok

