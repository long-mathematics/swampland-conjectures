# A reflection and a deformation of four forms

This proves seven of the [codimension estimates](dimensions.md) in the
$2^6$ Fermat model. All seven arguments take $y=0$ in the notation of
[critical.md](critical.md). The [checker](reflections.py) uses the
charge and orbit file through [dimensions.py](dimensions.py).

## The reflection step

Write $(a,b,c,d,e,f)=(x_0,x_1,x_2,x_3,x_4,x_5)$. Use a reflection
negating one variable or
$$
 \sigma(d,e)=(\mathrm i e,-\mathrm i d).
$$
In the latter case the substitution on exponent vectors swaps the
two positions and supplies a phase $\mathrm i^{\alpha_d-\alpha_e}$.
Use the same substitution on the flux polynomial $\sum u_\alpha x^\alpha$.
Both operations are involutions and preserve the sum of fourth powers.
The sum of their phase exponents is even, so the two moment equations
transform equivariantly, including conjugation in $L_1$. This also
follows immediately from the phase formula in [critical.md](critical.md).

Split the flux into its even and odd parts. In the 90 quartic variables
the two eigenspaces have dimensions 60 and 30. For a sign change the
odd monomials are those with exponent one there. For the interchange
the trace is the number of labels with equal entries there, namely
$19+10+1=30$. On the fixed subspace the two moments for the odd part
vanish by equivariance, as do all the even ordinary derivatives.
Thus the odd part costs **at most 30 equations** on any family for the
even part in that subspace.

For orbit 2015 negate $a$. The even part is in the span of two
two-pair summands with hyperplane indices $(44,48)$ and $(46,50)$.
For either one, simply impose vanishing on the corresponding linear
subspace. In the four remaining variables, only 12 of the 19 standard
quartics are even in $a$. As in the [joint restriction argument](dimensions.md#dimension-estimates),
after reduction modulo cubes the codimension of each family in the
even subspace is at most 12. Indeed restriction takes the full
quartics and the span of cubes times variables onto their four-variable
counterparts, and one can average the lifts. The local coordinate
change separating the 90 quartic directions from changes of variables
is equivariant by uniqueness, since the two complementary spaces are
preserved. Intersect the two families and impose the odd equations.
The dimension is at least $60-24-30=6$.

## The six cases of charge 20

Denote by $H_k(x,y)$ the formal polynomial
$$
 y^2+\mathrm i^k xy+\mathrm i^{1+2k}x^2.
$$
The following table gives the even part of each flux, up to a nonzero
scalar, in **$u$ coordinates**. The proportionalities are checked
over the Gaussian integers. The letters in the table are arguments of
the flux polynomial.

| Orbit | Reflection | Even part |
|---:|---|---|
|4294, 4300|Negate $b$|$H_0(d,e)(c^2+f^2)$|
|9777|$\sigma$|$H_0(a,b)(f-\mathrm i c)(e-\mathrm i d)$|
|9779|$\sigma$|$H_1(a,b)(f+\mathrm i c)(e-\mathrm i d)$|
|10661|Negate $c$|$H_0(a,f)d(e+b)$|
|11053|Negate $a$|$H_3(c,f)de$|

We construct an even family for each displayed part. We work first
in all 126 quartic coefficients as in [isolation.md](isolation.md).
In the following formulas $x,y$ denote ordinary polynomial variables
in disjoint sets of coordinates. The axiodilaton variable stays zero.

For the factor $H_k(x,y)$ take
$$
 U=x-\eta y,\qquad V=(x^4+y^4)/U,\qquad
 \eta=\zeta^{-1-2k}.
$$
Use the following rules to obtain two additional quadratics $R,S$
from the remaining factors and two leftover linear coordinates $p,t$.

* For $x^2+y^2$ in the table take $R=x^2-y^2$, $S=xy$.
  The quartic on this pair is $R^2+2S^2$.
* A single factor $x$ gives the quadratic $x^2$.
* For $y+\lambda x$ with $\lambda^4=1$ take $s=\lambda x+y$,
  $l=\lambda x-y$ and $B=s^2+3l^2$. This supplies one quadratic
  and one leftover coordinate $l$. We have $x^4+y^4=B^2/8-l^4$.
* Each unused variable is a leftover coordinate with quartic its
  fourth power.

The reflected coordinate is denoted by $t$. For $\sigma$ take
$t=-\mathrm i d-e$. The reflection negates $t$ and fixes all four
forms and $p$. In every case
$$
  F_0=G(U,V,R,S)+\epsilon p^4+\delta t^4,\qquad
  G=UV+\kappa R^2+\lambda' S^2
$$
with nonzero coefficients given by the rules. We claim that one may
**deform all four forms arbitrarily in their respective degrees**
while keeping the two leftover terms fixed. This claim concerns
the even part of the flux alone. We will take the deformations
invariant under the reflection when applying it to the full flux.

## A polynomial proof of the claim

Write $q=(U,V,R,S,p,t)$ with weights $(1,3,2,2,1,1)$, and write
$\Phi(q)=G+\epsilon p^4+\delta t^4$. The polynomial ring in the
original variables is free over the polynomial ring in $q$ with the
following homogeneous bases, multiplied across disjoint sets.

* For $U,V$ take $1,y,y^2$. Substituting $x=U+\eta y$ gives a cubic
  for $y$ with leading coefficient $4\eta^3$.
* For $x^2-y^2,xy$ take $1,x,y,y^2$. Use $x^2=R+y^2$,
  $xy=S$ and $y^3=Sx-Ry$ for spanning. These four elements give the
  full Hilbert series, proving freeness. In detail the source mapping
  onto the polynomial ring in $x,y$ is a direct sum of four shifted
  copies of a polynomial ring on two generators of weight two. Its
  Hilbert series is $(1+2z+z^2)/(1-z^2)^2=1/(1-z)^2$.
* For a single square take $1,x$. For $B,l$ take $1,s$.
  An unused variable contributes only the basis element 1.

In every case there is a unique top basis element of degree four.
Let $\mathcal T$ extract its coefficient. This map is linear over the
ring in $q$ and lowers weighted degree by four. For every original
variable $x_j$ it satisfies
$$
 \mathcal T(\partial_j h)
   =\sum_i \partial_{q_i}\mathcal T(h\,\partial_j q_i).
 \tag{1}
$$
Indeed for a basis element of degree at most four the left side is
zero, and the term inside the derivative on the right has degree
strictly below the weight of $q_i$. Multiplication by any polynomial
in $q$ preserves the identity by the product rule.

On the first four coordinates take the normalized moment functional
$M$ for $G$, with $M(1)=1$ and
$M(\partial_i h)=M(h\,\partial_iG)$. Explicitly the $U,V$ moments
are zero unless the two exponents agree, in which case the value
is their common factorial. For a term $\kappa R^2$ use zero odd
moments and $M(R^{2n})=(2n-1)!!/(2\kappa)^n$, and similarly for $S$.
Take products on the independent sets of coordinates.
For each of $p,t$ take the one-variable quartic moments with the
displayed fourth-power coefficient. For $\epsilon p^4$, fix a
residue $r$ and set
$$
 N_r(p^{r+4k})=\epsilon^{-k}((1+r)/4)_k
$$
with all other values zero. Use residue two on **both** leftover
coordinates for the first functional and residue zero on both
for the second. Denote the resulting two product functionals in
the $q$ coordinates by $M_0,M_1$.

We verify that $M_j\mathcal T$ is $L_j$ up to a separate nonzero
constant for each $j$. First, (1) and integration by parts in the
six $q$ coordinates give
$$
 (M_j\mathcal T)(\partial_k h)
     =(M_j\mathcal T)(h\,\partial_k F_0).
$$
Hence it suffices to compare on standard monomials, with exponents
at most two. The calculation separates over the factors.

1. In $U,V$ the quadratic values on $x^m y^{2-m}$ are $\eta^m$.
   The three scaled flux amplitudes are proportional to
   $1,\eta^{-1},\eta^{-2}$, as required both for the complementary
   and the conjugate label.
2. On the pair with $R=x^2-y^2,S=xy$ the two squares have value one
   and the product has value zero. A single square construction
   selects exponent one.
3. For $B,l$ the second functional on $y,x$ gives
   $1/2,\lambda^{-1}/2$. The first on $x^2y,xy^2$ gives
   $-\lambda^{-2}/2,-\lambda^{-1}/2$. These follow by substituting
   $x=(s+l)/(2\lambda)$, $y=(s-l)/2$, $s^2=B-3l^2$ and extracting
   the coefficient of $s$. These are exactly the two required
   ratios for $y+\lambda x$.
4. Unused variables have the prescribed single residues.

All unlisted standard degrees vanish by the degree shift followed by
the residue conditions. The two linear factors, when present, always
supply a total of two exponents one, giving a common phase in passing
to scaled amplitudes. This proves the comparison.

Now change the first four forms by homogeneous polynomials $D_i$ of
the same degrees, allowing all original variables. Put
$F=G((U,V,R,S)+D)+\epsilon p^4+\delta t^4$. Taylor expansion gives
$$
 h e^{F_0-F}=\sum_{\nu\in\mathbb N^4}
 \frac{hD^\nu}{\nu!}\ e^G\partial^\nu e^{-G}.
$$
The last factor is polynomial in the four forms, so it passes
through $\mathcal T$. Integration by parts transfers the derivatives
to $\mathcal T(hD^\nu)$, with sign $(-1)^{|\nu|}$. The resulting
polynomial has weight $\deg h-4$. For $h=1$ it is zero, proving
vanishing of both moments. For a quartic $h$ it is constant and
the first functional kills it because of its leftover residues.
This proves all ordinary derivative equations. The identities are
coefficientwise in the deformations and give analytic identities by
the quartic convergence estimate in [critical.md](critical.md).

## Dimension

Restrict the perturbations to the even eigenspace. The full first
variation has image the degree-four part of the ideal $(U,V,R,S)$.
Averaging gives its entire even part. Modulo the six cubes the
cokernel is the degree-four part of
$$
 \mathbb C[a,b,c,d,e,f]/(U,V,R,S,p^3,t^3).
$$
Indeed, modulo the four forms the derivatives of $F_0$ span $p^3,t^3$
by the chain rule and independence of $p,t$. The free bases above are
even in $t$. Thus the even dimension of the cokernel equals the
coefficient of $z^4$ in
$$
 (1+z+z^2)^2(1+z)^2(1+z^2),
$$
which is 16. The first two factors with three terms correspond to the
cubic relation for $y$ and the leftover variable $p$. The two factors
with two consecutive terms come from the remaining top basis of
degree two. Only even powers of $t$ contribute.

The rank after projection to the prescribed even variables is
$60-16=44$. Use an injective slice and the local coordinate argument
as for 2015. Imposing the 30 odd equations leaves dimension at least
**14** in each case, more than the ten needed at charge 20.
