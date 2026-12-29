"""The two octic counts. Pass --singular to repeat the projective smoothness check."""
import subprocess
import sys
from itertools import product
from sympy import symbols, Matrix, Poly, expand, gcd, prod

r,p=symbols('r p')
coeff=[(2,3,5),(7,11,13),(17,19,23),(29,31,37)]
def pair(j):
    a,b,c=coeff[j]
    A,B,C=coeff[j+2]
    M=Matrix([[a,c*r],[C*r,A]])
    L=M.adjugate()*Matrix([-b,-B])
    assert (M*L-M.det()*Matrix([-b,-B])).applyfunc(expand).is_zero_matrix
    return M.det(),L[0]*L[1]
de,ue=pair(0)
do,uo=pair(1)
w=r*(1+4*r*r)
q4=(2+5*r)**2*(7+13*r)**2-3**2*11**2*w
q8=(de*do)**2-w*ue*uo
for deg,f,ex in [(8,q8,de*do*ue*uo),(4,q4,(2+5*r)*(7+13*r))]:
    F=Poly(f,r)
    assert F.degree()==deg and gcd(F,F.diff()).degree()==0
    assert gcd(F,Poly(ex*w*(1-16*r**4),r)).degree()==0

# q = exp(pi i t/8). Coefficient-zero theta ratios.
N=160
def series(res):
    return sum(p**(2*j*j) for j in range(-10,11) if j%8 in res)
A,B,C=series([0,4]),series([1,3]),series([2])
assert all(e[0]>=N for e,v in Poly(B**4-A*C*(A*A+4*C*C),p).terms())
# Index on the full level curve and residual shear preserving partial level.
sl={(a,b,c,d) for a,b,c,d in product(range(8),repeat=4) if (a*d-b*c)%8==1}
assert len(sl)==384 and len(sl)//2//6//4==8
for m in (2,4):
    k=8//m
    assert sum(k*b%8==0 for b in range(8))==k
    assert all(m*((j+k)**2-j*j)%16==0 for j in range(8))
    assert len({tuple((m*i*j)%8 for j in range(k)) for i in range(k)})==k
assert 8*8//4==16 and 4*(8//2)//2==8
# Join special point: any two columns on either even or odd quartic are independent.
# Actual variables on the even span are x0^2+x4^2, x2*x6,
# x2^2+x6^2 and x0*x4. Diagonalize each pair by sum and difference.
D=Matrix([[-2*r,-2*r,1,-1],[1,-1,-2*r,-2*r]])
assert expand(prod(D[:,[i,j]].det() for i in range(4) for j in range(i+1,4))**2
              -(16*r*r*(1-16*r**4)**2)**2)==0
print("Octic theta identity, two separable eliminants, marking degrees and join test passed.")
if sys.argv[1:]==["--singular"]:
    code="""
ring R=32003,(a,b,c,d,e,f,g,h),dp;
ideal I=
2*(a^2+e^2)+3*(b*h+d*f)+5*c*g,
7*(b^2+f^2)+11*(c*a+g*e)+13*d*h,
2*(c^2+g^2)+3*(d*b+h*f)+5*e*a,
7*(d^2+h^2)+11*(e*c+a*g)+13*f*b;
ideal J=I+minor(jacob(I),4);
ideal K=std(J);dim(K);vdim(K);
dim(std(I+ideal(a,c,e,g)));dim(std(I+ideal(b,d,f,h)));
dim(std(I+ideal(a-e,b-f,c-g,d-h)));
dim(std(I+ideal(a+e,b+f,c+g,d+h)));
dim(std(I+ideal(a-e,b+f,c-g,d+h)));
dim(std(I+ideal(a+e,b-f,c+g,d-h)));
exit;
"""
    res=subprocess.run(["Singular","-q"],input=code,text=True,capture_output=True,check=True,timeout=100)
    assert res.stdout.strip().splitlines()==["0","351"]+["0"]*6,res.stdout
    print("Characteristic 32003: no projective singularity or fixed points.")
else:
    assert not sys.argv[1:]
