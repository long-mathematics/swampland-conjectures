"""W17 free thresholds and magnetic characters, Python 3.10+ with SymPy. Run with assertions enabled."""
from itertools import product
from fractions import Fraction as F
import sympy as s

if not __debug__:
    raise SystemExit("Run with assertions enabled (omit -O).")

for p in (5,7):
    for a in range(1,200):
        m=(a+p//2)//p
        j=abs(a-m*p)
        cost=sum((m+((1 if a>=m*p else -1) if i<j else 0))**2 for i in range(p))
        assert cost==((a*a+(p-1 if j else 0)+p-1)//p)
        assert (p*(cost-1)<=a*a)==(j in (0,1))
        if a==2: assert cost-1==1
    for N in range(1,600):
        if N%p:assert any((i*N)%p==2 for i in range(1,p))
U=s.Matrix([[0,1],[1,0]])
G=s.diag(U,s.Matrix([[-2,1],[1,-4]]),U)
I=s.eye(6)
R=s.Matrix([1,1,0,0,0,0]); T=s.Matrix([0,0,0,0,1,1])
def h(v):
    a,b,c,t,n,k=v
    return a*b-c*c+c*t-2*t*t+n*k
def line(v):
    i=next(x for x in v if x%7)
    return tuple(x*pow(int(i),-1,7)%7 for x in v)
def red(v):
    a,b,c,t,n,k=v
    return ((a-b)*4%7,(c-4*t)%7,n%7,k%7)
def Q(z):
    w,d,n,k=z
    return (n*k-w*w-d*d)%7
D0=[v for v in product(range(7),repeat=4) if not Q(v)]
lines={line(v) for v in D0 if any(v)}
assert len(D0)==301 and len(lines)==50
bil=lambda x,y:(x[2]*y[3]+x[3]*y[2]-2*(x[0]*y[0]+x[1]*y[1]))%7
assert all(bil(x,y)!=0 for x in lines for y in lines if x!=y)
assert sum((Q(v)+r*r)%7==0 for v in product(range(7),repeat=4) for r in range(7))==2401
assert sum((a*b+c*d+e*f)%5==0 for a,b,c,d,e,f in product(range(5),repeat=6))==3225
assert sum((a*b+c*d-e*e)%5==0 for a,b,c,d,e in product(range(5),repeat=5))==625
covered=set()
for j,c in product(range(-3,4),repeat=2):
    n=1+(j*(j+1)+c*c-c+2)//2
    y=(j+1,-j,c,1,n,2)
    assert h(y)==2 and n<=14 and not Q(red(y))
    covered.add(line(red(y)))
    for lam in (12,16,25,512):
        D=n+F(1,8)
        assert lam**2>9*D and D*F(17,8)/lam**2<F(1,4)
        assert D*(1+F(9,8)/lam**2)<n+F(1,4)
        assert h((*y[:4],n-1,2))==0
        e0=F(1,4)+(lam+F(n-1,2*lam))**2
        e1=F(1,4*lam**2)
        ext=(lam+F(n,2*lam))**2+F(1,4)
        assert (ext-e0-e1)**2<4*e0*e1
assert len(covered)==49 and lines-covered=={(0,0,1,0)}
Y=(11,-10,14,7,11,28)
assert h(Y)==2 and covered|{line(red(Y))}==lines
# Four times the right norm. Independent bounding box at lambda >= 12.
def norm4(w,c,t):return w*w+(2*c-t)**2+7*t*t
def diff(x,y):return tuple(a-b for a,b in zip(x,y))
z=(21,14,7)
assert norm4(*z)==1225
M=11+F(1,112)
assert M*(F(1,112)+F(1,4))/144<F(1,4)
candidates=[]
for i in range(1,28):
    b=7 if i%7==0 else 1
    C=max(F(1,112*i),(F(1,112)+F(b,i))/(28-i))
    limit=M*(1+C/144)
    assert (limit-F(1225,112))*i*(28-i)/28<F(3,5)
    for x in product(*(range(i*v//28-3,i*v//28+4) for v in z)):
        A=F(norm4(*x),4)
        B=F(norm4(*diff(z,x)),4)
        if A/i+B/(28-i)>limit:continue
        cap=7 if i%7==x[0]%7==0 else 1
        deficit=A/i-(A+cap)//i
        assert deficit>F(1,112)*(1+M/(144*i))
        candidates.append((i,x,deficit))
print("All 50 lines covered. Winding 28 test at lambda >= 12:")
print("Candidates",len(candidates),"minimum deficit",min(v[2] for v in candidates))
print("Numbers by winding",[sum(u[0]==i for u in candidates) for i in range(1,28)])
proj={line(v) for v in product(range(7),repeat=4) if any(v)}
assert all(any(not bil(v,u) for u in lines) for v in proj)
# Golden ratio threshold. Symbolic comparisons in Q(sqrt(5)).
P=(3+s.sqrt(5))/2
gap=s.simplify(1/(4*P-1))
Z=s.Rational(1,2)+gap/4
assert s.simplify((P+s.Rational(1,2))**2/(4*P-1)-s.Rational(1,2)-Z)==0
X=(2,2,0,1,0,0)
assert h(X)==2 and (G*s.Matrix(X))==s.Matrix([2,2,1,-4,0,0])
a,b,c,t=s.symbols("a b c t")
ell=2*(a+b)+c-4*t
assert s.expand(2*ell**2-16*h((a,b,c,t,0,0))-4*(a-b)**2-14*c*c-(4*t-c-ell)**2)==0
# For ell=+2, c=0, t=0 or 1. If e<=Z then |v|<1, |u'|<2,
# so |u|<3 by inverse boost and |w|<2. Hence |n|<8, |k|<4.
hits=[]
for t,D,n,k in product([0,1],range(-3,4,2),range(-8,9),range(-4,5)):
    a=(1+2*t+D)//2;b=a-D
    v=(a,b,0,t,n,k);H=h(v)
    if H not in (0,1):continue
    C=n+s.Rational(D,2)
    test=(C*C-k*k+H-s.Rational(1,4))+(2*C*k+3*k*k-4*H)*P
    assert test>=0
    if test==0:
        hits.append(v)
        assert h(diff(X,v))==H
print("Golden equality charges with ell=2:",len(hits),"mass squared",s.simplify(4*Z))
def refl(a):
    v=s.Matrix(a);q=h(a)
    assert abs(q)==1
    return I-q*v*v.T*G
def word(rows,sign=1):
    M=I
    for v in rows:
        assert h(v)==sign
        M=M*refl(v)
    assert M.T*G*M==G
    return M
u=[(0,1,0,0,-1,1),(1,-1,0,0,0,0),(0,1,-1,0,0,0),(-2,-2,1,-1,1,-1)]
V=s.Matrix(u).T
assert V.T*G*V==-s.Matrix([[2,-1,0,0],[-1,2,-1,0],[0,-1,2,-1],[0,0,-1,2]])
tau=word(u,-1)
assert tau*T==T and tau**5==I
pos=[(2,2,0,1,1,-1),(1,2,0,0,1,-1),(2,2,0,-1,1,-1),
     (2,2,-1,-1,1,-1),(2,3,-2,-1,1,-1),(2,3,-2,0,-1,1)]
assert word(pos)==tau
def rank7(A):
    from sympy.polys.matrices import DomainMatrix
    return DomainMatrix.from_Matrix(A).convert_to(s.GF(7)).rank()
assert rank7(G)==5 and rank7(G*V)==4
assert [pow(7,i,5) for i in range(1,5)]==[2,4,3,1]
ranks=[]
for j in range(7):
    v=s.Matrix([0,0,0,0,j,1])
    ranks.append(rank7(G*s.Matrix.hstack(*(tau**i*v for i in range(5)))))
assert ranks==[5,1,5,5,5,5,4]
print("Ranks of mixed circle orbits for j=0,...,6:",ranks)
# Double enhancement. Pword input uses a,b,n,k,c,-t for readability.
def cv(v):
    a,b,n,k,c,mt=v
    return s.Matrix([a,b,c,-mt,n,k])
e=I[:,0]; f=I[:,1]; t=I[:,2]; v=-I[:,3]; E=I[:,4]; F0=I[:,5]
P0=I[:,[4,5,2,3,0,1]]
Pword=[(1,1,1,1,-1,0),(0,1,-1,-1,0,0),(1,1,-1,0,0,0),
 (1,1,-1,-1,1,0),(1,1,0,-1,0,0),(1,0,1,1,0,0),
 (1,1,-1,-1,-1,0),(1,1,-1,0,0,0),(0,1,-1,-1,0,0)]
assert word(map(cv,Pword))==P0*refl(t)
x=e+3*f+v;y=x-t
def block(c):return word([x-c,x,y+c,y])
A=block(E)*block(-F0)*block(E)
assert A==refl(E-F0)*refl(t)
for j in range(1,7):
    m=t+j*e
    orbit=s.Matrix.hstack(m)
    for g in (A,refl(R),P0*refl(t)):
        orbit=orbit.row_join(g*orbit)
    assert rank7(G*orbit)==5
print("Double enhancement reflection products and ranks verified.")
norms={(-4*i*i-2*i*j-2*j*j)%7 for i,j in product(range(7),repeat=2)}
assert norms=={0,3,5,6} and not norms.intersection({j*j%7 for j in range(1,7)})
print("Order-seven cone level matching verified.")
assert len(hits)==12 and len(candidates)==32
assert min(v[2] for v in candidates)==F(1,12)
for N in range(1,201):
    odd={(2*i+1)**2%(8*N) for i in range(4*N)}
    assert any((-14-i)%(8*N) in odd for i in odd)==(N%49!=0)
print("Circle congruences for N=1 through 200 verified.")
