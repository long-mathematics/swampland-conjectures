"""Exact certificates for the rigid octic arrangements A and B.

Requires SymPy. No numerical periods or numerical field embeddings are used.
The equations are from Cynk--Kocel-Cynk, arXiv:1612.04364v1, section 6.1.
"""
import sympy as S

s = S.sqrt(-3)
zeta = (s - 1) / 2
K = S.QQ.algebraic_field(s)
a, b, c, d = v = S.symbols("a b c d")
x, y, z, t = w = S.symbols("x y z t")

A = [x, y, z, t, x+y, x+y+z-t,
     zeta*x-y+zeta*z, y-zeta*z-t]
B = [x, y, z, t, x+y+z, x+z-t,
     (s-1)*x+(s+1)*y-2*z+2*t, (s-1)*x+(s-1)*y-2*z+(s+1)*t]

MA = S.Matrix([[1,0,0,0], [-1,-1,0,0], [zeta,zeta+1,zeta,0],
               [zeta,zeta,zeta,-zeta]])
MB = S.Matrix([[0,0,-1,0],[0,0,0,1],[-1,0,0,0],[0,1,0,0]])
PA = S.Matrix([[2,0,0,0], [-1,s,0,2*s],
               [zeta,(3+s)/2,zeta+1,(3-s)/2],
               [zeta,(3+s)/2,zeta,(3+s)/2]])
PB = S.Matrix([[1,s,0,0],[0,0,1,s],[-1,s,0,0],[0,0,1,-s]])

QA = (a*(c-d)*(a*a+3*(b+2*d)**2)*((a+c)**2+3*(b+d)**2)
      *(a*a+a*c-3*a*d+3*b*b+3*b*c+3*b*d+c*c+3*d*d))
e = a-3*b
f = c-d
QB = (a*a+3*b*b)*(c*c+3*d*d)*(c*c+3*(2*b+d)**2)*(e*e+3*e*f+3*f*f)

def poly(g, args):
    return S.Poly(g, *args, domain=K)

def check(label, planes, M, P, Q, factor, conj_factor):
    F = S.prod(planes)
    assert K.from_sympy(S.simplify(M.det())) != K.zero
    assert K.from_sympy(S.simplify(P.det())) != K.zero
    assert (M*M.conjugate()-S.eye(4)).applyfunc(S.simplify) == S.zeros(4)
    assert (M*P.conjugate()-P).applyfunc(S.simplify) == S.zeros(4)
    # Conjugate the coefficients only, not the indeterminates.
    Fbar = S.prod(S.conjugate(L).subs(dict(zip(map(S.conjugate,w),w))) for L in planes)
    assert poly(F.subs(dict(zip(w,M*S.Matrix(w))), simultaneous=True)
                -conj_factor*Fbar,w).is_zero
    assert poly(F.subs(dict(zip(w,P*S.Matrix(v))), simultaneous=True)
                -factor*Q,v).is_zero
    assert S.Poly(Q,*v,domain=S.QQ).total_degree() == 8
    print(label, "det(P) =", S.simplify(P.det()),
          "; exact conjugation and rational equation verified")

if __name__ == "__main__":
    check("A", A, MA, PA, QA, s-3, -zeta)
    check("B", B, MB, PB, QB, (1+s)**2, zeta**2)
