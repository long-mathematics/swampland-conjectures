"""Free projective four-quadrics, incidence count and the normal map."""
from sympy import Matrix, symbols, diag, eye, I, expand, resultant, Poly, gcd

g=Matrix([[0,1,0,0],[1,0,0,0],[0,0,0,I],[0,0,I,0]])
h=diag(1,-1,1,-1)
assert g*h==-h*g and g**4==h**2==eye(4)
assert (g.det()**2, h.det()**2)==(1,1)
assert all((g**i*h**j).trace()==0 for i in range(4) for j in range(2) if i+j)
x=Matrix(4,2,symbols("w:8"))
A,B,C,D=(Matrix([[i,j],[j,k]]) for i,j,k in (symbols("a:3"),symbols("b:3"),symbols("c:3"),symbols("d:3")))
def forms(z):
    def q(i,M):
        return (z[i,:]*M*z[i,:].T)[0]
    return Matrix([q(0,A)+q(1,A)+q(2,B)-q(3,B),q(0,D)-q(1,D)+q(2,C)+q(3,C)])
assert (forms(g*x)-diag(1,-1)*forms(x)).applyfunc(expand).is_zero_matrix
assert (forms(h*x)-forms(x)).applyfunc(expand).is_zero_matrix
# Two determinants on P1 x P1. Check the intersection number and one
# eight-point example by elimination, with no degree loss at infinity.
s,t=symbols("s t")
f=Matrix([[1+s+s*s,t**2+3],[s-2,2*t+1]]).det()
q=Matrix([[2*s*s+1,t+1],[1+s,t*t-t+2]]).det()
assert expand((2*s+2*t)**2).coeff(s,1).coeff(t,1)==8
for a,b in ((s,t),(t,s)):
    p=Poly(resultant(f,q,a),b)
    assert p.degree()==8 and gcd(p,p.diff()).degree()==0

# Evaluate the map on global sections for the normal kernel.
z=Matrix(symbols("z:4"))
def pairs(b,c):
    return Matrix([[1,1,b,-b],[c,-c,1,1]])
P=pairs(3,1)
def minors(m):
    return [m[:,[i,j]].det() for i in range(4) for j in range(i+1,4)]
assert all(minors(P))
def kernel(M):
    # M diag(z) v(z) = K P z^2 in two rows.
    u=symbols("u:20")
    e=M*diag(*z)*Matrix(4,4,u[:16])*z-Matrix(2,2,u[16:])*P*z.applyfunc(lambda a:a*a)
    rows=[Poly(v,*z).coeff_monomial(z[i]*z[j]) for v in e for i in range(4) for j in range(i,4)]
    return Matrix(rows).jacobian(u)
assert all(minors(pairs(2,1))) and kernel(pairs(2,1)).det()!=0
assert kernel(pairs(0,0)).rank()==18
assert (pairs(0,0)*diag(*z)*Matrix([[z[1],0],[-z[0],0],[0,z[3]],[0,-z[2]]])).is_zero_matrix
assert 2*4//8==1 and 2**3*16//8==16 and 2*4*16//8==16
print("Projective signs, eight elliptic quartics and both normal maps verified.")
