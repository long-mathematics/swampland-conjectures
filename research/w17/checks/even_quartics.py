"""The order-two subgroup in the C4 x C4 quotient with commutator -1."""
import subprocess
import sys
from itertools import combinations
from sympy import Matrix,prod,symbols,expand,zeros

# On the resolution the transverse product needs one factor from each P^1.
x,y=symbols("x y")
H=symbols("h:4")
p=prod(x*y+2*h*(x+y) for h in H)
for h in H:
    p=expand(p).coeff(h,1)
assert p==expand(16*(x+y)**4)
assert expand((x-y)*p).coeff(x,3).coeff(y,2)==32

# Four distinct directions represented in a fixed affine chart.
a=symbols("a:4")
M=Matrix(4,4,lambda j,k:a[j]-a[k])
assert M.rank()==2
for i,j in combinations(range(4),2):
    assert M[i,i]==M[j,j]==0 and M[i,j]==-M[j,i]!=0
# Quotient by the image induces isomorphisms from each omitted-coordinate
# three-space modulo its given column.  Test in the function field.
A=Matrix([[1]*4,list(a)])
L=Matrix.hstack(*A.nullspace()).T
assert (L*M).applyfunc(lambda z:z.cancel())==zeros(2,4)
for i,j in combinations(range(4),2):
    assert L[:,[i,j]].det().cancel()!=0
t=symbols("t")
f=(1+t*t,1-t*t,2*t)
l=[s.diff(t)/s for s in f]
assert ((l[0]-l[2])/(l[1]-l[2])-(1-t*t)**2/(1+t*t)**2).cancel()==0
for j in range(4):
    assert sorted(i^j^3 for i in range(4) if i!=j)==[0,1,2]
# Homology in the fixed convention.  Test the infinite progression by periods.
assert (2*2)%4==0
for d in range(1,9):
    sectors={d%4,-d%4}
    if d%2==0:
        sectors.add(0)
    assert {i for i in range(4) if i%2==d%2}-sectors==({2} if not d%4 else set())
print("32 rank drops, variable normal directions and the remaining degree classes passed.")

if sys.argv[1:]==["--singular"]:
    code="""
ring R=32003,(s,t,u,v),dp;
matrix M[4][4]=2*(1+s^2),3*(1-t^2),5*2*u,0,
11*(1-s^2),13*(1+t^2),0,19*2*v,
23*2*s,0,31*(1+u^2),37*(1-v^2),
0,43*2*t,47*(1-u^2),53*(1+v^2);
ideal I=minor(M,3);
ideal K=std(I);
dim(K); vdim(K);
ideal L=std(K+minor(jacob(I),4));dim(L);
ideal P=std(K+ideal(s*t*u*v*(1-s^4)*(1-t^4)*(1-u^4)*(1-v^4)));dim(P);
exit;
"""
    r=subprocess.run(["Singular","-q"],input=code,text=True,capture_output=True,
                     check=True,timeout=90)
    assert r.stdout.strip().splitlines()==["0","32","-1","-1"],r.stdout
    print("Affine chart has 32 simple solutions, all away from the omitted divisors.")
else:
    assert not sys.argv[1:]
