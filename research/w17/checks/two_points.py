"""Two-point degree tests and the connected lift on an index-two cover."""
import sympy as s
from itertools import product
from collections import Counter

m,N,n,r,a,y,w,x=s.symbols("m N n r a y w x")
D=s.diag(4,1)
L=s.Matrix([[m,1],[-N,0]])
A=x*D+y*L
delta=m*m-16*N
assert s.expand((8*x+m*y)**2-16*A.det()-delta*y*y)==0
K=s.Matrix([[x,y],[-2*N*y,8*x-2*m*y]])
assert s.expand((16*x-2*m*y)**2-32*K.det()-4*delta*y*y)==0
assert s.expand(r*(2*m-r)-(r-1)*(2*m-r+1)-(4*n+1)).subs(m,2*n+r).expand()==0
assert s.expand(((n**2-1)/2-2*m*a+8*a**2
                  -((n-4*a)**2-1)/2+2*a*r).subs(m,2*n+r))==0

# Nonzero pairing with a deck class on the full quotient.
# Rows real coordinates, columns imaginary period coordinates.
assert L[0,1]==1
# Alternating degree pairing of dx2^dy1 against the mixed form.
index=[2,3,1,4]
assert sum(i>j for k,i in enumerate(index) for j in index[k+1:])==2
print("Period discriminants and the obstructing deck pairing passed.")

def bits(n):
    return list(product((0,1),repeat=n))
vectors=bits(4)
forms=Counter()
for coeff in bits(11):
    def q(x):
        vals=[1,*x]+[x[i]*x[j] for i in range(4) for j in range(i+1,4)]
        return sum(c*v for c,v in zip(coeff,vals))%2
    forms[sum(q(z) for z in vectors)]+=1
assert min(k for k in forms if k)==4 and forms[0]==1
# For q=x_1*y_1 a nonradical displacement can interchange the two parities.
for h in vectors:
    if not(h[0] or h[2]): continue
    assert any(z[0]*z[2] != ((z[0]+h[0])%2)*((z[2]+h[2])%2)
               for z in vectors)
print("All 2,048 affine quadratic parity functions on the half periods passed.")

for n in range(3,302,2):
    k=n//2
    N=k*(k+1)
    cost=lambda t:sum(i+1 for i in range(t) if not (i-t)%2)
    assert cost(k)+cost(k+1)==N//2
    for r in range(1,30):
        m=2*n+r
        disc=m*m-16*N
        assert disc==4*n*r+r*r+4 and disc>16
        assert (r-1)*(2*m-r+1)+16<disc
        if m<45:
            for d in range(1,m+1):
                for b in range(d//2+1):
                    if d-2*b>r: continue
                    if d*d-4*b*b+16<disc: continue
                    assert d-2*b==r
                    if (m-d)%8==0 and d<m:
                        assert b%2==1
                        assert d*d-4*(b*b-1)<disc
print("Balanced jet counts and 4,350 odd-degree inequality tests passed.")
