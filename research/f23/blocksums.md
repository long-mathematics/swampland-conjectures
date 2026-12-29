# Ninety K3 fibrations of the sextic quotient

**Research result, pending independent review.** As in
[the two elliptic curves](triples.md), let $m\in\mathbb C^*$,
$m^6\ne6^6$, and

$$
 Y_m=\{y\in\mathbb G_m^6:\ \prod y_i=1,\ \sum y_i=m\}.
$$

Choose a partition of the six indices into three nonempty
blocks. Write their sizes as $n_i$, their sums as $s_i$,
and map to the plane $\sum s_i=m$. A surface whose image
is not dense in this plane has zero class in
$\mathrm{CH}^2(Y_m)_{\mathbb Q}$. In fact for each such plane,
with function field $K=\mathbb C(s_1,s_2)$, we have

$$
 \mathrm{CH}^2(Y_m)_{\mathbb Q}\simeq
 \mathrm{CH}_0(S_K)_{\mathbb Q}^{\deg 0}
$$

for the explicit K3 surface below. All Chow groups will have
rational coefficients.

Thus a surface on the smooth Dwork sextic with nonzero
invariant primitive projection must dominate **all 90** planes
of block sums on the quotient. There are 15, 60 and 15 partitions
of types $(4,1,1)$, $(3,2,1)$ and $(2,2,2)$, respectively.
For example **any two** of the six quotient coordinates must
be algebraically independent on the surface. These conditions
are in addition to the ten sum and product tests in
[the elliptic calculation](triples.md#1-the-fibres-and-the-primitive-projection),
which also explains the passage to the projective sextic.
No comparison conjecture is needed.

Even dominant surfaces face a [Jacobian test](#5-a-necessary-jacobian-factor-at-every-partition).
In each partition an image curve in a K3 must have a prescribed
elliptic or simple genus-two Jacobian quotient. Run
**python3 research/f23/blocksums.py** from the repository root
for the intersection graphs and finite-field counts.

## 1. The three K3 families

First take all $s_i\ne0$. Divide each block by its sum. The
fibre has coordinates $x_{ij}$, with $\sum_j x_{ij}=1$ in
each block and $\prod x_{ij}=1/A$, for
$A=\prod_i s_i^{n_i}$. Compactify in
$P=\prod_i \mathbb P^{n_i-1}$ by

$$
 A\prod_{i,j} X_{ij}=\prod_i L_i^{n_i},\qquad
 L_i=\sum_j X_{ij}.
 \tag{1}
$$

Here $x_{ij}=X_{ij}/L_i$. A singleton contributes no variable.
Write $U_A$ for the open fibre and $S_A$ for the minimal
resolution of (1). The surface $S_K$ above uses this construction
at the generic point of the plane.

In the interior the product has a unique critical point at
$x_{ij}=1/n_i$, by logarithmic differentiation. The restricted
logarithmic Hessian is nondegenerate, being a sum of negative
definite forms on the real sum-zero spaces. There is one
ordinary double point exactly when $A=\prod n_i^{n_i}$.

At the boundary consider the coordinate and sum hyperplanes
in each nonsingleton block. They are in linear general position
in that factor. A collection meets precisely when it has fewer
than $n_i$ members in each block. Since $\dim P=3$, there are
at most three at a point, and their equations give part of a
system of local coordinates. At a boundary point at least one
sum and one coordinate vanish. If just one coordinate vanishes
the surface is smooth. Otherwise the local equation is
$xy=u z^{n_i}$ for a unit $u$, where $z=L_i$ and $x,y$ are
the two vanishing coordinates in local charts. This is a rational
double point of type $A_{n_i-1}$.

Thus (1) has only isolated singularities. It is geometrically
connected by the hypersurface sequence, since its ideal is
$K_P$ and $H^1(P,K_P)=0$ by duality. It is normal by the
hypersurface criterion, hence geometrically integral. Adjunction
gives trivial canonical sheaf and the same sequence gives
$H^1(\mathcal O)=0$. Resolution of the rational double points
is crepant and preserves the latter vanishing, so $S_A$ is K3.
For the chain of $(-2)$-curves in the resolution see
[Huybrechts, Chapter 14, p. 283](https://ncatlab.org/nlab/files/HuybrechtsLecturesOnK3.pdf#page=283).

## 2. Divisors at the generic point of the pencil

The boundary curves before resolution are the nonempty
$L_i=X_{jk}=0$, all projective lines. Their strict transforms
and the exceptional curves over the boundary are smooth rational
curves of square $-2$ by adjunction. Their graph is as follows.

* Lines meeting with the same vanishing coordinate and two
  different sums meet transversely at a smooth point. The sums
  are local parameters there.
* Lines meeting with the same sum $L_i$ and different coordinates
  are separated by a chain of $n_i-1$ exceptional curves. The
  two lines attach at opposite ends, once each. For $n_i=2$
  the two points on the single exceptional curve are distinct.
  This also follows by blowing up $xy=z^{n_i}$ at the origin.
  In the $x$ and $y$ charts the strict transforms meet the
  exceptional locus transversely at the two axis directions.
  In the $z$ chart one has $x'y'=z^{n_i-2}$, with a further
  blowup at the origin when $n_i=4$.
* All other pairs are disjoint.

The intersection ranks follow by rational elimination, reproduced
by [blocksums.py](blocksums.py).

| Sizes | Strict transforms | Exceptional curves at the boundary | Rank |
|---|---:|---:|---:|
| 4, 1, 1 | 4 | 18 | 19 |
| 3, 2, 1 | 8 | 15 | 19 |
| 2, 2, 2 | 12 | 12 | 19 |

For transcendental $A$ the geometric Picard number is exactly
19. Here is a countability argument to rule out 20. For each
fixed complex K3 surface there are only countably many smooth
rational curves, since the Picard group is countable and a
curve of negative square is unique in its class. Accordingly
there are only countably many possible lists of divisors of
the rational functions $x_{ij}$ on this fixed K3, since they
are supported on such curves. Each list recovers the functions
up to constants, then exactly by $\sum_j x_{ij}=1$. Indeed
in any one block the $x_{ij}$ are linearly independent over the
constants. Its coordinate forms on $P$ have no linear relation
on (1), since a hyperplane of that multidegree cannot contain
the hypersurface, as also follows from its ideal. The product
then recovers $A$.

There are only countably many complex K3 surfaces of Picard
number 20 up to isomorphism by
[Shioda–Inose, as in Huybrechts, Corollary 14.3.21](https://ncatlab.org/nlab/files/HuybrechtsLecturesOnK3.pdf#page=299).
Thus only countably many parameters have rank 20. Since the
pencils are defined over $\mathbb Q$, any transcendental
exception would imply uncountably many by field automorphisms.
The same conclusion applies over an algebraic closure of a
complex curve function field when $A$ is nonconstant. Indeed
that algebraic closure is abstractly isomorphic to $\mathbb C$
by transcendence degree and sends $A$ to a transcendental
number.

Consequently for nonconstant $A$ along a base curve the
geometric Picard group tensored with $\mathbb Q$ is spanned
by boundary components. By localization on the resolution,
$\mathrm{CH}^1(U_A)=0$ over the curve function field. Here
vanishing over an algebraic closure suffices, by descent to
a finite extension and pushforward after pullback.

For constant $A\ne0$ every divisor class on $U_A$ over a
complex curve function field is generated by classes over
$\mathbb C$. Lift cycles to $S_A$ by strict transform, also
in the case of the interior node. This fixed K3 has
$\operatorname{Pic}^0=0$, so divisor classes on it are
constant after base change. Equivalently, spread a line bundle
on the fixed surface over an open connected curve. Its class
in the Picard scheme is constant since this scheme is discrete,
and one can specialize at a complex point. Restricting and
pushing down gives the assertion.

## 3. Vanishing for vertical surfaces

Start with $(4,1,1)$, writing the four-term sum as $s$ and
the singletons as $p,q$. Both $p,q$ are nonzero. Over $s=0$
the fibre has four nonzero coordinates of sum zero and product
$1/(pq)$. It is geometrically integral of dimension two, since
after scaling it is the product-one quotient of an open Fermat
quartic, as in [the diagonal quotient](triples.md#1-the-fibres-and-the-primitive-projection).
The other fibres are geometrically integral of dimension two
by §1. Thus the map to the $(p,q)$ torus is flat by miracle
flatness. Every surface over a point is a whole fibre and
vanishes by flat pullback from the torus.

Now take the generic point of the line $p+q=m$. Over
$\mathbb C(p)$ adjoining $\gamma$ with
$\gamma^4=1/(p(m-p))$ gives a cyclic extension of degree four,
by the simple pole at zero. Divide the four coordinates by
$\gamma$ to obtain the fixed affine surface $U$ of sum zero
and product one. Its divisor classes over the extension are
generated by constant classes. Indeed pull back to the open
Fermat quartic by the finite étale quotient, use constancy of
the Picard group of the compact K3 as in §2 and push down.
Galois therefore acts on these classes by the fourth-root
scalings of the coordinates. The quotient by those scalings
is the open in the projective plane $\sum X_j=0$ where all
$X_j\ne0$. Its divisor class group is zero. Push-pull for
this finite étale quotient shows that the invariant rational
divisor group modulo rational equivalence is zero. Thus any
surface over that line is generically zero on the fibres as
a divisor. Spreading the equivalence gives only terms over
points, already treated.

Next handle the nonzero sums for this partition by the argument
below. This will complete $(4,1,1)$. For the other two types,
a zero sum of size two gives a surface over a line or point
for a partition of type $(4,1,1)$, by using these coordinates
as the singletons. A zero sum of size three is covered by
[the elliptic result](triples.md#5-vertical-cycles-vanish-in-the-affine-chow-group).
Thus those surfaces vanish. For the remaining argument we
may restrict to nonzero sums by localization.

Over the open plane of nonzero sums all fibres are integral of
dimension two, so flatness and vanishing over points hold as
above. Let $D$ be an irreducible curve in the plane. For
nonconstant $A$ the generic divisor group modulo rational
equivalence vanishes by §2. Spreading out a rational equivalence
leaves only terms over points.

Suppose $A$ is constant. Write $d=\gcd(n_1,n_2,n_3)$ and
$P_0=\prod s_i^{n_i/d}$. Then $D$ lies in $P_0=\alpha$ for
some $\alpha^d=A$. In each case the curve cut out by

$$
 P_0=\alpha,\qquad s_1+s_2+s_3=m
 \tag{2}
$$

is integral in the torus. To see this set $s_1=x,s_2=y$,
$s_3=m-x-y$, in order of decreasing block size.

* For $(4,1,1)$ the discriminant in $y$ is
  $(m-x)^2-4\alpha/x^4$. The numerator is the product of the
  coprime cubics $x^2(m-x)\pm2\sqrt\alpha$, each of odd degree.
  It cannot be a square.
* For $(3,2,1)$ the cubic $x^3 y^2(m-x-y)=\alpha$ has no
  root in $\mathbb C(x)$. Any such $y$ would be integral over
  $\mathbb C[x,x^{-1}]$ by the monic equation, thus a Laurent
  polynomial. Both $y$ and $m-x-y$ would be units, hence
  monomials. Since their sum is $m-x$, the exponents must be
  0 and 1 in some order, incompatible with the product.
* For $(2,2,2)$ one has $xy(m-x-y)=\alpha$, with a simple
  pole in its quadratic discriminant at $x=0$.

In particular (2) is precisely $D$ and generically reduced.
Each divisor class needed on the generic fibre is represented
by a linear combination of constant curves in $U_A$ by §2.
For each curve, take its product with the full two-dimensional
torus translate $P_0=\alpha$ before imposing the sum $m$.
Restoring the scales $s_i$ embeds this product as a closed
threefold in the ambient product-one torus of the six
coordinates. Indeed the nonzero product of the sums to the
specified powers prevents extra points at zero sums. The
threefold has class zero in the torus, so its Cartier
intersection with $\sum y_i=m$ is zero in $Y_m$. By (2) that
intersection is exactly the required spread of the curve.
This kills the vertical surface, up to terms over points
which again vanish.

## 4. Restriction to the generic K3

As in [the localization argument](triples.md#6-the-generic-zero-cycle-problem)
restriction is onto the affine generic zero-cycle group and
the kernel is generated by vertical surfaces. The generic
compactification is smooth after boundary resolution.
All boundary components are split projective lines over $K$
and the graph described in §2 is connected. Indeed the
unresolved lines and their intersections give a connected
graph in each of the three cases, and resolution subdivides
some of its edges. The local charts at the singularities are
split, with the two axis directions rational. Thus all boundary
zero-cycles are multiples of one degree-one class in the
compactification. Quotienting out this class gives exactly
the degree-zero subgroup, as asserted. The isomorphism gives
a description of the remaining Chow group. Determining its
image in invariant primitive cohomology is still open.

## 5. A necessary Jacobian factor at every partition

There is a further restriction even on a surface which
dominates the plane. Put $B=P_0$, $F=\mathbb C(B)$ and view
the plane function field as $K=F(C)$ for the smooth complete
model of the generic curve (2) over $F$. The K3 is defined
over $F$ as $S=S_{B^d}$. The following table gives models
of $C$ with $x=s_1,y=s_2$.

| Sizes | Equation over $F$ | Genus |
|---|---|---:|
| 4, 1, 1 | $w^2=x^4(m-x)^2-4B$ | 2 |
| 3, 2, 1 | $w^2=m^2v^2-4v^3-4B$ | 1 |
| 2, 2, 2 | $xy(m-x-y)=B$ | 1 |

In the first row $w=x^2(s_2-s_3)$. In the second use
$v=xy,\ w=v(2x-m)$. The polynomials are separable at generic
$B$, and the last cubic is smooth by
[the cubic calculation](triples.md#1-the-fibres-and-the-primitive-projection).

**Test.** Given an irreducible surface dominant over the
plane, fix generic $B$ and project the resulting curve to
the K3 by the normalized coordinates $x_{ij}$. For a nonzero
class in $\mathrm{CH}^2(Y_m)$ the image must be a curve.
Over $\overline F$ let $D$ be the smooth complete normalization
of a component of this image. Then

$$
 \operatorname{Jac}(D)\ \text{has a quotient isogenous to}\
 \operatorname{Jac}(C).
 \tag{3}
$$

In particular $g(D)\ge2$ in the first row, and $g(D)\ge1$
in the other two rows. If the original surface has degree one
over the plane, in the first row $D$ must even be isomorphic
to $C$ over $\overline F$. The test uses the **image** on
the K3. It is stronger than a genus lower bound for the curve
before projection, which already covers $C$.

### Proof of the test

The affine zero-cycle group of $U_{B^d}$ over $F$ is zero.
Indeed for $d=1$ the total space over $B$ is the open
$\prod L_i\prod X_{ij}\ne0$ in $P$, since (1) recovers $B$.
This is open in affine three-space by taking the $L_i$ as
denominators. For $d=2$ use in each pair
$t_i=x_{i1}/x_{i2}$. Then
$B^2\prod t_i=\prod(1+t_i)^2$. Put
$h=\prod(1+t_i)/B$, so $t_3=h^2/(t_1t_2)$. This total space
is again open in affine three-space with coordinates $t_1,t_2,h$.
In both cases take closures of cycles and restrict back to
the generic $B$. Thus $\mathrm{CH}_0(S)$ over $F$ is generated
by a boundary point, by the connected boundary argument.

The given surface induces a curve $\Gamma$ in $C\times_F S$,
dominant over $C$, by taking closure from the normalized model.
Its restriction to the generic point of $C$ is the zero-cycle
of §4, before quotienting by the boundary point. If the image
in $S$ is a point, the restriction comes from $\mathrm{CH}_0(S)$,
so vanishes in the affine group.

Otherwise work over a finite extension of $F$ splitting the
geometric components, and enlarge it as needed. Lift each
component of $\Gamma$ to a divisor on $C\times D$ by strict
transform. If its divisorial correspondence is zero, it is
a sum of classes from the factors by
[Milne, Corollary 6.3](https://jmilne.org/math/CourseNotes/AVc.pdf#page=110),
after choosing points over a finite extension. The classes
from $C$ vanish on restriction to the generic point of $C$.
The other classes push down to zero-cycles on the fixed $S$
over the extension. If this happens for all components, trace
back to $F$. Since $C$ is geometrically integral, restriction
to its generic point commutes with this finite pushforward,
and the composite on the original class multiplies by the
extension degree. Thus the class comes from $\mathrm{CH}_0(S)$
over $F$ and again vanishes in §4.

Consequently at least one correspondence, and hence one of
its transposes, induces a nonzero map
$\operatorname{Jac}(D)\to\operatorname{Jac}(C)$.
The geometric components of the image are conjugate, since
the original surface is integral. Both elliptic curves in
the table are simple and the genus-two Jacobian is geometrically
simple by §6. This proves (3). For degree one over the plane
we have a nonconstant map $C\to D$. In genus two the bound
on $g(D)$ forces degree one by Riemann–Hurwitz.

## 6. Absolute simplicity in the first row

Scale $x$ by $m$ and $w$ by $m^3$ to obtain
$w^2=x^4(1-x)^2-u$ with $u=4B/m^6$ transcendental.
It suffices to work over $\overline{\mathbb Q(u)}$.
Indeed an elliptic subvariety after further extension of
algebraically closed fields would spread, with its inclusion,
over a finitely generated algebra of the smaller field.
After shrinking to keep a smooth proper elliptic subgroup,
specialization at a closed point gives one over that field.

Use the smooth family of complete curves over the normal
integral base with coordinate $u$ where $2,3,7,u,729u-16$
are invertible over $\mathbb Z$. The excluded finite branch
collisions follow by differentiating $x^4(1-x)^2$, and the
two points at infinity are smooth. Its Jacobian has a lisse
7-adic Tate module, since the $7^n$-torsion is finite étale.
The generic Galois group surjects onto the base fundamental
group by [Stacks, Tag 0BQM](https://stacks.math.columbia.edu/tag/0BQM).
In particular some Galois element acts as Frobenius at
$(p,u)=(5,2)$, up to choice of path.

The counts over $\mathbb F_5,\mathbb F_{25}$, including both
points at infinity, are 4 and 24 by [direct enumeration](blocksums.py).
The two traces are 2 and 2 by
[Milne, Jacobian Varieties, Theorem 11.1](https://jmilne.org/math/xnotes/JVs.pdf#page=35).
Thus the Frobenius polynomial on the Tate module is

$$
 f(X)=X^4-2X^3+X^2-10X+25 .
$$

For a root $\alpha$ set $t=\alpha+5/\alpha$. Then
$t^2-2t-9=0$, so $t=1\pm\sqrt{10}$ and the discriminant of
$X^2-tX+5$ is $\delta=-9\pm2\sqrt{10}$ with norm 41.
Modulo 7 the element 10 is nonsquare, and 41 is nonsquare.
Thus $t$ has degree two there and $\delta$ is nonsquare in
the quadratic field by its norm. Hence $f$ is irreducible
over $\mathbb Q_7$.

Every positive power of this Frobenius still acts irreducibly.
Indeed the quartic field $L=\mathbb Q(\alpha)$ has only the
one quadratic subfield $L_0=\mathbb Q(\sqrt{10})$. It is
$L_0(\sqrt\delta)$ and is not normal, since its conjugate
quadratic extension differs by the square class of 41,
nonsquare in $L_0$. Two quadratic subfields would make it
biquadratic. If any power $\alpha^n$ lay in a proper subfield
it would be real. Then $\alpha/\bar\alpha$ would be a root
of unity and $t^2/5=2+\alpha/\bar\alpha+\bar\alpha/\alpha$
would be an algebraic integer, impossible by its trace $22/5$
from $L_0$. Thus the four conjugates remain distinct under
every power. By irreducibility of $f$ over $\mathbb Q_7$
they also remain a single orbit there.

An elliptic subvariety over the algebraic closure would be
defined over a finite extension of $\mathbb Q(u)$. Some
positive power of our Galois element would then preserve its
two-dimensional rational Tate module inside that of the
Jacobian. This contradicts the preceding calculation and
proves geometric simplicity.
