"""Two commutator orders on C4 x C4. Optional Singular and Oxford data checks."""
from sympy import I,Matrix,eye,diag,symbols,Poly,gcd,expand
from itertools import product,combinations
import sys,subprocess

Z=diag(1,-1)
S=Matrix([[0,1],[1,0]])
g=diag(*(I**(j//2)*Z for j in range(4)))
h=diag(*(I**(j%2)*S for j in range(4)))
assert g*h==-h*g and g**4==h**4==eye(8)
assert g.det()==h.det()==1
for j in range(4):
    z=Matrix(symbols("x y"))
    def vals(x):
        a,b=x
        return Matrix([a*a+b*b,a*a-b*b,2*a*b])
    for M,i in [(I**(j//2)*Z,1),(I**(j%2)*S,0)]:
        for t in range(3):
            assert expand(vals(M*z)[t]-(-1)**(((t^j)>>i)%2)*vals(z)[t])==0

# The skew matrix of rows killing the two infinitesimal scale vectors.
v=Matrix(symbols("u:4"))
A=Matrix([[0,v[2]-v[3],v[3]-v[1],v[1]-v[2]],
          [v[3]-v[2],0,v[0]-v[3],v[2]-v[0]],
          [v[1]-v[3],v[3]-v[0],0,v[0]-v[1]],
          [v[2]-v[1],v[0]-v[2],v[1]-v[0],0]])
assert A+A.T==Matrix.zeros(4)
assert A*Matrix.ones(4,1)==Matrix.zeros(4,1)
assert (A*v).applyfunc(expand).is_zero_matrix
for i,j in combinations(range(4),2):
    k,l=sorted({0,1,2,3}-{i,j})
    f=A[i,k]*A[j,l]/(A[i,l]*A[j,k])
    assert f.diff(v[i]).cancel()!=0

# The degree of the level-eight map to the theta quartic.
def sl(n):
    return {(a,b,c,d) for a,b,c,d in product(range(n),repeat=4) if (a*d-b*c)%n==1}
assert len(sl(8))==384 and len(sl(4))==48
assert len(sl(8))//len(sl(4))==8
assert len(sl(8))//2//len(sl(2))//16==2
assert 4*4*2*8//(4*8)==8
assert {n%4 for n in (1,-1)}=={1,3}
# Primitive-four incidence test.
t=symbols("t")
a=2+3*t+5*t*t
b=7+22*t+13*t*t
c=17+19*t+23*t*t
d=29+62*t+37*t*t
F=Poly(a*d-b*c,t)
assert F.degree()==4 and gcd(F,F.diff()).degree()==0
assert gcd(F,Poly(a*b*(16*a**4-b**4),t)).degree()==0
print("Both C4 x C4 degree counts, sign weights, marked bases and varying minors passed.")

def check_oxford(path):
    import json,hashlib
    from pathlib import Path
    data=Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest()=="9681ede0a604090a136802a14d7b8700a8ac290a337b98030322f2746d86c39c"
    block=data.decode().split('Num -> 7861,')[1].split('Num -> 7862,')[0]
    records=block.split('"Z4 x Z4",')[1:]
    assert len(records)==3
    for row,phase in zip(records,[-I,I,-1]):
        literal=row.split('H11 ->')[0].strip().rstrip(',')
        literal=literal.replace('{','[').replace('}',']').replace('rt[4]','4')
        M=json.loads('['+literal+']')
        a,b=[Matrix(x).applyfunc(lambda z:z if abs(z)<4 else z*I/4) for x in M[0]]
        assert a*b==phase*b*a
    print("Oxford group (16,2) coordinate lifts have commutators -i, i, -1.")

def smooth(code):
    res=subprocess.run(["Singular","-q"],input=code,text=True,capture_output=True,check=True,timeout=90)
    assert res.stdout.strip().splitlines()==["0","351"]+["0"]*6,res.stdout

if sys.argv[1:]==["--singular"]:
    smooth("""
ring R=32003,(a,b,c,d,e,f,g,h),dp;
ideal I=2*(a^2+b^2)+3*(c^2-d^2)+5*(2*e*f),
11*(a^2-b^2)+13*(c^2+d^2)+19*(2*g*h),
23*(2*a*b)+31*(e^2+f^2)+37*(g^2-h^2),
43*(2*c*d)+47*(e^2-f^2)+53*(g^2+h^2);
ideal J=I+minor(jacob(I),4);ideal K=std(J);dim(K);vdim(K);
dim(std(I+ideal(c,d,a,b)));
dim(std(I+ideal(e,f,a,b)));
dim(std(I+ideal(e,f,c,d)));
dim(std(I+ideal(g,h,a,b)));
dim(std(I+ideal(g,h,c,d)));
dim(std(I+ideal(g,h,e,f)));
exit;
""")
    smooth("""
ring R=32003,(a,b,c,d,e,f,g,h),dp;
ideal I=
2*(a^2+e^2)+3*(a*b+e*f)+5*(b^2+f^2)+7*c*g+11*(c*h+d*g)+13*d*h,
2*(c^2+g^2)+3*(c*d+g*h)+5*(d^2+h^2)+7*e*a+11*(e*b+f*a)+13*f*b,
17*(a^2+e^2)+19*(a*b+e*f)+23*(b^2+f^2)+29*c*g+31*(c*h+d*g)+37*d*h,
17*(c^2+g^2)+19*(c*d+g*h)+23*(d^2+h^2)+29*e*a+31*(e*b+f*a)+37*f*b;
ideal J=I+minor(jacob(I),4);
ideal K=std(J);dim(K);vdim(K);
dim(std(I+ideal(a,b,e,f)));dim(std(I+ideal(c,d,g,h)));
dim(std(I+ideal(a-e,b-f,c-g,d-h)));
dim(std(I+ideal(a+e,b+f,c+g,d+h)));
dim(std(I+ideal(a-e,b-f,c+g,d+h)));
dim(std(I+ideal(a+e,b+f,c-g,d-h)));
exit;
""")
    print("Both projective smoothness tests and all twelve fixed spaces passed.")
elif len(sys.argv)==3 and sys.argv[1]=='--oxford':
    check_oxford(sys.argv[2])
else:
    assert not sys.argv[1:]
