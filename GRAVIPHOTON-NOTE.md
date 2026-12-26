# G21: conjugation, rigid double octics, and an isogeny test

**26 December update.** [G21 III](research/g21-iii-audit.md) gives a proposed counterexample outside the positive cases considered below.

19 December 2026. Research note and exact certificates; **not a resolution of G21**. [Checker](check_graviphoton.py).

Cecotti and Vafa propose that a rigid Calabi–Yau threefold has real graviphoton
modular invariant, and more generally that this reality holds in consistent
four-dimensional N=2 supergravity with only hypermultiplet matter [1, pp. 4–5].
The geometric claim holds throughout the classified eight-plane rigid double
octics. It is an immediate consequence of published classification and
conjugacy results [2–4]. Here are independent certificates and a criterion
for investigating genuinely new counterexamples.

## 1. Integral period lattice

Let X be a smooth projective complex rigid Calabi–Yau threefold,
Omega a nonzero holomorphic 3-form, and Lambda_X the image of integral
H_3(X,Z) under integration of Omega. Torsion maps to zero. Rigidity
and Hodge decomposition give b_3=2, and the real and imaginary parts
of Omega span H^3(X,R). Thus integration identifies the free homology
with a full lattice in C. Set E_X=C/Lambda_X; rescaling Omega does
not change its isomorphism class. Its j-invariant is real exactly when
the graviphoton invariant of [1] is real (the sign convention for tau
is immaterial for this reality condition).

**Lemma.** If two smooth projective rigid threefolds are birational over C,
their E's are isomorphic. In particular if X is birational to its complex
conjugate, j(E_X) is real.

Proof. Resolve the closure of the graph to a smooth projective W, with
birational morphisms p:W→X and q:W→Y. Pullback of top holomorphic forms
under a birational morphism identifies their spaces: the inverse form
extends off the codimension-two exceptional image by holomorphic
extension on the smooth target. Hence p*Omega_X and q*Omega_Y differ by a
nonzero scalar. For any proper degree-one map of oriented smooth closed
manifolds of equal dimension, the homology pushforward is surjective
over Z: the projection formula gives p_*(PD_W(p*alpha))=PD_X(alpha).
Consequently integration on W gives exactly the period lattice on each
target up to scalar. For complex conjugation the period lattice becomes
its complex conjugate; j(conjugate E)=conjugate j(E). QED.

Equivalently, j(E_X) is real iff Lambda_X admits an anti-complex-linear
automorphism z→u conjugate(z). Equality of covolumes forces |u|=1,
so this automorphism squares to the identity and induces an integral
orientation-reversing involution on the rank-two lattice. This is an
integral criterion: an isomorphism of rational Hodge structures alone
can yield an isogeny rather than an isomorphism.

## 2. All eight-plane rigid double octics

The classification in [2, Prop. 6.1 and §6.1] lists eleven rational
arrangements plus A, B, C (the latter are Nos. 451, 452, 453 in [4,
Prop. 2.3 and Table 2.1]). The classification concerns eight-plane
arrangements with no six planes meeting and no four containing a line.
All eleven rational arrangements and both real embeddings of C have
real defining polynomials. The remaining arrangements A and B, with
coefficients in Q(s), s^2=-3, have their complex conjugates projectively
equivalent [3, Prop. 6.1; 4, Prop. 2.3]. The lemma immediately gives
real j for every rigid threefold in this classification. This does
not include arbitrary octic branch surfaces or general rigid CYs.

For self-contained exact checks, put zeta=(s-1)/2 and use the normalized
equations

    F_A=xyzt(x+y)(x+y+z-t)(zeta*x-y+zeta*z)(y-zeta*z-t)
    F_B=xyzt(x+y+z)(x+z-t)
        *((s-1)*x+(s+1)*y-2*z+2*t)*((s-1)*x+(s-1)*y-2*z+(s+1)*t).

Normalizing two linear factors in A only changes the double cover
by a constant scale over C. With vectors ordered (x,y,z,t), define

    M_A=[[1,0,0,0],[-1,-1,0,0],
         [zeta,zeta+1,zeta,0],[zeta,zeta,zeta,-zeta]]
    M_B=[[0,0,-1,0],[0,0,0,1],[-1,0,0,0],[0,1,0,0]].

Direct substitution gives F_A(M_A w)=-zeta*bar(F_A)(w) and
F_B(M_B w)=zeta^2*bar(F_B)(w), with conjugation on coefficients only.
Both matrices are invertible and M*bar(M)=I. Multiplication of the
double-cover coordinate by a square root of the scalar gives an
isomorphism of the singular covers over C. This suffices for the
birational lemma, irrespective of the choice of resolution.

### Explicit rational equations

A further useful way to certify the same real-period theorem is to
write rational branch polynomials. In coordinates v=(a,b,c,d), set

    P_A=[[2,0,0,0],[-1,s,0,2*s],
         [zeta,(3+s)/2,zeta+1,(3-s)/2],
         [zeta,(3+s)/2,zeta,(3+s)/2]]
    P_B=[[1,s,0,0],[0,0,1,s],[-1,s,0,0],[0,0,1,-s]].

Define

    Q_A=a*(c-d)*(a^2+3*(b+2*d)^2)*((a+c)^2+3*(b+d)^2)
        *(a^2+a*c-3*a*d+3*b^2+3*b*c+3*b*d+c^2+3*d^2)
    e=a-3*b; f=c-d
    Q_B=(a^2+3*b^2)*(c^2+3*d^2)*(c^2+3*(2*b+d)^2)
        *(e^2+3*e*f+3*f^2).

Then det(P_A)=6-6s, det(P_B)=-12 and the polynomial identities are

    F_A(P_A*v)=(s-3)*Q_A(v),
    F_B(P_B*v)=(1+s)^2*Q_B(v).

Thus u^2=Q_A and u^2=Q_B are rational equations for singular covers
isomorphic over C to the original covers. For B the displayed
isomorphism is already defined over Q(s) for the stated normalization.
For A it may involve a quadratic twist. The equations do not make
the eight planes individually rational, do not address arithmetic
descent of a particular smooth crepant resolution, and do not establish
j in Q. They are certificates of the geometric conjugation property,
not claims that [2] or [4] missed a rational split arrangement.

The checker verifies both identities, determinants, conjugation
identities and descent matrices over the exact quadratic field.
It does not rely on numerical periods. The classification itself
is a cited theorem, not a new exhaustive computation.

## 3. A sufficient disproof test beyond real models

Suppose f:X -->> Y is a dominant rational map of degree n between
smooth projective rigid CY threefolds. There is an isogeny E_X→E_Y of
degree n. To see this resolve its graph as before, with p:W→X
birational and q:W→Y generically finite of degree n.

Let L_Z=H^3(Z,Z)/tors. Then p*L_X is saturated in L_W (the integral
cohomological pushforward p_! is a left inverse). By pullback of
top forms and conjugation, p*H^3(X,C)=q*H^3(Y,C) is exactly the
sum of the (3,0) and (0,3) subspaces of H^3(W,C). Hence q*L_Y
lies in p*L_X. The induced integral injection T=(p*)^{-1} q*
satisfies <Talpha,Tbeta>_X=n<alpha,beta>_Y by integration and
the projection formula for q. Both rank-two free lattices have
unimodular alternating cup products by Poincare duality. In integral
symplectic bases det T=n; its transpose on free homology has index n.
The map is compatible with periods (q*Omega_Y is a nonzero constant
times p*Omega_X), giving the claimed degree-n isogeny.

If Y is conjugate to X, reality of j implies that E_X has an
endomorphism of degree n. For nonsquare n this cannot be an integer
multiplication. Thus E_X must have CM, with an endomorphism of
characteristic polynomial t^2-r*t+n, r in Z, r^2<4n. There are only
finitely many candidate orders: their discriminants D satisfy
r^2-4n=m^2 D with m a positive integer. In particular for n=2
the classical modular polynomial has diagonal
Phi_2(j,j)=-(j+3375)^2 (j-1728)(j-8000) [5].
A degree-two dominant rational map to the conjugate, combined with
rigorously excluding these three values, would disprove G21.
No such new example is established here.

## 4. Priority and audit

* [1] is the original physical and geometric target, not a claim that
  every rigid CY admits a real defining model.
* [2] §6.1 gives the exact A/B equations. [3] gives conjugacy of A
  (its arrangement 262 specialization). [4] Proposition 2.3 explicitly
  records conjugacy for both 451 and 452 and §2 identifies 453 as the
  real quadratic pair. Thus do **not** claim priority for the
  all-classified-double-octics reality theorem. We have not established
  priority for the particular rational equations either.
* [4] also explains the rigid quotients of geometrically distinguished
  nonrigid double octics; such quotients are not covered by §2 unless
  their own conjugacy or a real model is proved. A rational isogeny is
  not sufficient to transfer reality without the integral-index test.
* Research-radar's existing notes/octic.md concerns rank-four dyadic
  monodromy and does not supply the rank-two integral period lattice.
  Repository searches for graviphoton and rigid Calabi-Yau gave no
  indexed matches. Literature searches for the theta conjecture,
  nonreal rigid double octics, rigid CY intermediate Jacobians and
  conjugate isogenies found no general resolution. This is a bounded
  search, not an exhaustive priority guarantee.
* The crucial proof uses integral degree-one pushforward, so it
  avoids assuming that rational periods or modular forms determine
  integral lattices. The exact certificate was run successfully.
* The stronger assertion that every rigid CY is birational to its
  conjugate is unproved; also not necessary for real j. Rigidity in
  itself only fixes the rank of the Hodge structure. The universal
  geometric and quantum-gravity conjectures remain open.

## References

1. S. Cecotti and C. Vafa, *Theta-problem and the String Swampland*,
   arXiv:1808.03483v1 (2018), §3, pp. 4–5.
   https://arxiv.org/abs/1808.03483v1
2. S. Cynk and B. Kocel-Cynk, *Classification of double octic
   Calabi–Yau threefolds*, Commun. Contemp. Math. 22 (2020), 1850082.
   arXiv:1612.04364v1, Prop. 6.1, §6.1, pp. 8–13 (preprint).
   https://doi.org/10.1142/S0219199718500827
   https://arxiv.org/abs/1612.04364v1
3. S. Cynk, M. Schütt and D. van Straten, *Hilbert modularity of some
   double octic Calabi–Yau threefolds*, J. Number Theory 210 (2020),
   313–332, Prop. 6.1. https://arxiv.org/abs/1810.04495v1
4. S. Cynk and B. Kocel-Cynk, *Classification of double octic
   Calabi–Yau threefolds defined by an arrangement of eight planes II*,
   arXiv:2602.19413v1 (2026), Prop. 2.3 and Table 2.1, §4.1.
   https://arxiv.org/abs/2602.19413v1
5. S. Arpin, C. Camacho-Navarro, K. Lauter, J. Lim, K. Nelson,
   T. Scholl and J. Sotáková, *Adventures in Supersingularland*,
   Cryptology ePrint Archive 2019/1056, §2.2 (diagonal modular polynomial).
   https://eprint.iacr.org/2019/1056
