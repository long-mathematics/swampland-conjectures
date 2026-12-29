"""Independent projection of the two node sets on P1 and the smoothing rank."""
from random import Random
from itertools import product, permutations
from sympy import symbols, expand

p=1009
rng=Random(417)
def section(d):
    return {(i,j):rng.randrange(p) for i,j in product(range(d+1),repeat=2)}

def add(*terms):
    out={}
    for a,f in terms:
        for ij,c in f.items():
            out[ij]=(out.get(ij,0)+a*c)%p
    return out

def mul(f,g):
    out={}
    for (i,j),a in f.items():
        for (k,l),b in g.items():
            key=i+k,j+l
            out[key]=(out.get(key,0)+a*b)%p
    return out

def rank(cols):
    pivots={}
    for column in cols:
        v={k:c for k,c in column.items() if c%p}
        while v:
            first=min(v)
            if first not in pivots:
                inv=pow(v[first],-1,p)
                pivots[first]={k:c*inv%p for k,c in v.items()}
                break
            t=v[first]
            for k,c in pivots[first].items():
                v[k]=(v.get(k,0)-t*c)%p
                if not v[k]:
                    del v[k]
    return len(pivots)

def multiples(f,d):
    for i,j in product(range(13-d),repeat=2):
        yield {(k+i,l+j):a for (k,l),a in f.items()}

def determinant(a):
    det=1
    for i in range(len(a)):
        k=next((j for j in range(i,len(a)) if a[j][i]),None)
        if k is None:
            return 0
        if k!=i:
            a[k],a[i]=a[i],a[k]
            det=-det
        det=det*a[i][i]%p
        inv=pow(a[i][i],-1,p)
        for j in range(i+1,len(a)):
            t=a[j][i]*inv%p
            for k in range(i,len(a)):
                a[j][k]=(a[j][k]-t*a[i][k])%p
    return det

def evaluate(f,d,s):
    y=[0]*(d+1)
    for (i,j),a in f.items():
        y[j]=(y[j]+a*pow(s,i,p))%p
    return y

def trim(a):
    while a and not a[-1]:
        a.pop()
    return a

def gcd(a,b):
    a,b=trim(a[:]),trim(b[:])
    while b:
        while len(a)>=len(b):
            t=a[-1]*pow(b[-1],-1,p)%p
            for i,c in enumerate(reversed(b)):
                a[-1-i]=(a[-1-i]-t*c)%p
            trim(a)
        a,b=b,a
    return [(c*pow(a[-1],-1,p))%p for c in a]

def eliminant(f,d,g,e):
    # Homogeneous resultant in the second P1, degree 2de in the first.
    n=2*d*e
    values=[]
    for s in range(n+1):
        a,b=evaluate(f,d,s),evaluate(g,e,s)
        mat=[[0]*i+a+[0]*(e-1-i) for i in range(e)]
        mat.extend([0]*i+b+[0]*(d-1-i) for i in range(d))
        values.append(determinant(mat))
    # Interpolate in the binomial basis.
    poly,step=[0]*(n+1),[1]
    for i in range(n+1):
        for j,c in enumerate(step):
            poly[j]=(poly[j]+values[0]*c)%p
        values=[(y-x)%p for x,y in zip(values,values[1:])]
        step=[(y-i*x)*pow(i+1,-1,p)%p for x,y in zip(step+[0],[0]+step)]
    return trim(poly)

def nodes():
    u,v,w,z,x=map(section,(3,1,3,5,4))
    t=mul(u,v)
    xx=add((1,x),(1,t))
    y1=add((1,mul(v,z)),(-1,mul(u,w)))  # twice the ordinate
    y2=add((1,mul(v,z)),(1,mul(u,w)))
    c1=add((1,mul(w,z)),(-3,mul(t,x)),(-1,mul(t,t)))
    c2=add((1,mul(w,z)),(3,mul(t,x)),(2,mul(t,t)))
    A=eliminant(y1,6,c1,8)
    B=eliminant(y2,6,c2,8)
    C=eliminant(u,3,z,5)
    D=eliminant(v,1,w,3)
    for a,n in zip((A,B,C,D),(96,96,30,6)):
        assert len(a)==n+1
        assert gcd(a,[i*a[i]%p for i in range(1,len(a))])==[1]
    assert gcd(C,D)==[1]
    for a,y,q in ((A,y1,x),(B,y2,xx)):
        assert len(gcd(a,C))==31 and len(gcd(a,D))==7
        assert gcd(a,eliminant(y,6,q,4))==[1]
    assert len(gcd(A,B))==37
    first=list(multiples(y1,6))+list(multiples(c1,8))
    second=list(multiples(y2,6))+list(multiples(c2,8))
    r1,r2=rank(first),rank(second)
    r=rank(first+second+list(multiples(t,4)))
    assert (r1,r2,r)==(74,74,133)
    assert rank(second+list(multiples(t,4)))==133
    assert 169+r-r1-r2==154
    assert 169-r1==95 and r-r2==59
    print("Orders of eliminants, common factors and differential ranks checked:",
          96,96,30,6,154,95,59)

def local():
    x,y,u,v,w,z,X,Y=symbols("x y u v w z X Y")
    y1,y2=(v*z-u*w)/2,(v*z+u*w)/2
    t=u*v
    f=w*z-3*x*x-3*x*t-t*t
    g=y1**2-x**3-f*x
    W=Y**2-(X+x)**3-f*(X+x)-g
    assert expand(W.subs({X:t,Y:y2}))==0
    assert expand(W.diff(x)+3*X*(X-t))==0
    assert expand(f+3*(x+t)**2-(w*z+3*t*x+2*t*t))==0
    # For degree a, two kinds of common points by split of Y2 +/- Y1.
    for a in range(1,4):
        neg,pos=2*a*(2+a),2*(4-a)*(6-a)
        assert pos-neg==24*(2-a)
        assert pos+neg==32+4*(2-a)**2
        assert 96-pos-neg>0
    assert sum((2*(6-2*i-3*j)+1)**2 for i in range(4) for j in range(4-i)
               if 2*i+3*j<=6)-1-(6+2+9+25+49)==243
    for n,r,a,b in ((156,2,5,89),(96,1,4,148)):
        assert (3+r,243-n+r)==(a,b)
        assert 2*(a-b)==-480+2*n

def intersections():
    # Bases for the resolved two-section model: P, P2, O, horizontal and vertical.
    P,R,O,h,v=range(5)
    def record(*indices,value):
        for tup in permutations(indices):
            triple[tup]=value
    I=[[int(i==j) for i in range(5)] for j in range(5)]
    def cubic(a,b,c):
        return sum(a[i]*b[j]*c[k]*t for (i,j,k),t in triple.items())
    for degree in range(1,4):
        triple={}
        opposite=2*degree*(2+degree)
        same=2*(4-degree)*(6-degree)
        for section in (P,R,O):
            record(section,h,v,value=1)
            for base in (h,v):
                record(section,section,base,value=-2)
        for base in (h,v):
            record(P,R,base,value=degree)
        record(O,O,O,value=8)
        record(P,P,P,value=8-96)
        record(P,P,R,value=-4*degree+opposite-same)
        # No need for RRR or RRP since at most one input below contains R.
        q,b=[1,0,-1,-2,-2],[0,1,-1,-2,-2]
        assert cubic(q,q,q)==-48
        assert cubic(q,q,b)==12*(degree-2)
        assert cubic(q,q,I[h])==-4 and cubic(q,b,I[v])==degree-2
        for a,c in product((q,I[O],I[h],I[v]),repeat=2):
            assert 4*cubic(b,a,c)==(2-degree)*cubic(q,a,c)
    print("Surviving divisor products and quarter harmonic charge checked.")

if __name__=="__main__":
    local()
    intersections()
    nodes()
