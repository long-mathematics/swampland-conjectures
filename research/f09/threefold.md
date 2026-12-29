# The free flux lattice of a smooth Calabi–Yau threefold family

**F01, F02 and F09 research calculation, pending independent review.**
Take three independently varying elliptic curves $E_i$ with their
origins. Resolve the quotient of their product by the order-four
group of even sign changes using the iterated Kummer construction.
Call the result $X$. We use its full free integral middle lattice
and an independent axiodilaton. There are four period variables.

The construction and the rational tensor description are classical.
See [Cynk and Hulek, Propositions 2.1–2.2 and Lemma 2.4](https://arxiv.org/pdf/math/0509424v3#page=3),
including the attribution to Borcea for three factors.
We give the **integral normalization**, identify the flux equations,
and apply the [height analysis](regions.md) to this smaller lattice.
A [companion calculation](minimum.md) determines the first square
at which isolation occurs and gives complete counts at that square.

The [global counting theorem](../f02/threefold.md) gives the
leading constants for both isolated pairs and all marked components.
It includes a separate contribution escaping to the cusps.

## 1. Resolution and integral tensor lattice

Let $S$ be the Kummer surface of $E_1\times E_2$. Blow up the
16 two-torsion points, then take the quotient by simultaneous
negation. The involution $\iota$ induced by negating the first
curve has fixed locus the eight disjoint rational curves obtained
from $E_1[2]\times E_2$ and $E_1\times E_2[2]$. Indeed away from
the exceptional curves this follows by lifting to the double
cover. On the exceptional lines the two fixed directions are
the axes, giving exactly the indicated intersections.

Blow up $S\times E_3$ in the 32 disjoint rational curves fixed by
$(\iota,-1)$ and take the quotient by this lifted involution.
At both steps, locally at the center the action negates the
two normal coordinates. In a blow-up chart they are $(u,ut)$,
and the quotient chart has coordinates $(u^2,t)$. Thus the
quotient is smooth and the invariant top form descends without
zeros, since $du\wedge d(ut)=\frac12 d(u^2)\wedge dt$.
The constructions are projective. Invariant forms give
$h^{1,0}(X)=h^{2,0}(X)=0$.

For completeness these quotients are simply connected. In each
step the map from the blown-up space onto the quotient induces
a surjection of fundamental groups. Every loop can be moved off
the branch locus, and if necessary composed with a conjugate
of a small meridian so that it lifts to a loop. That meridian
is null in the full quotient. The blow-up does not change the
fundamental group, by the tubular neighborhood description with
simply connected projective fibers and normal spheres. In the
first step both elliptic generators, in the sense of the two
factor groups, can be carried by the strict transforms of the
axes through zero. Their images factor through projective lines.
In the second step the remaining fundamental group comes from
$\{s\}\times E_3$ for a fixed point $s$ of $\iota$. Its strict
transform again maps through a projective line.

Write $V_i=H^1(E_i,\mathbb Z)$ and $T=V_1\otimes V_2\otimes V_3$
with the cup form from the product. We claim an isometry of
integral Hodge structures
$$
 H^3(X,\mathbb Z)/{\rm tors}\ \simeq\ T.                    \tag{1}
$$
Use both quotient pullbacks, undoing the blow-ups on the
relevant cohomology. In the second step blowing up the rational
curves adds nothing in degree three, since the extra terms are
their $H^1(-1)$. Thus pullback lands integrally in
$H^2(S,\mathbb Z)^-\otimes V_3$ where the minus space is for
$\iota$ and Künneth is torsion-free. In the first step the
exceptional divisor classes are fixed by the first negation.
In the original surface the only summand anti-invariant for it
and invariant for simultaneous negation is $V_1\otimes V_2$.
This gives an integral injection $\phi$ into $T$. The finite
quotient maps identify rational cohomology with the invariants,
so the rank is eight. Each degree-two pullback multiplies the
middle cup pairing by two, and the inverse identifications on
the blow-up summands preserve it. Consequently
$$
 \langle\phi a,\phi b\rangle_T=4\langle a,b\rangle_X.
$$
Both middle lattices are unimodular by integral Poincaré duality
on free parts, so the image has index $4^4=2^8$.

To determine the image, allow the **full** family of ordered
elliptic curves with origins before restricting to Legendre
markings. No choice of a two-torsion point or of its ordering
enters either resolution step. The blow-ups of the whole centers,
quotients and pullbacks commute with the isomorphisms in the
three modular groups. In more detail, on the connected product
of upper half-planes the image in the trivialized tensor lattice
is constant since it is the image of a map of local systems.
Changing the three period frames by any independent elements
of $\mathrm{SL}_2(\mathbb Z)$ gives the same geometric construction
with those new frames. Hence the image is stable under all three
groups. In each slot the integral algebra they generate contains
both off-diagonal matrix units by subtracting the identity from
a unipotent, then the diagonal ones by multiplication. Products
over slots give all matrix units on $T$. A stable sublattice
therefore equals $cT$, because every coordinate can be isolated
and moved to every other position. The index forces $c=2$.
Thus $\phi/2$ gives (1), also on the level cover.

In particular $h^{2,1}=3$. Differentiating the tensor top line
in the three variables hits the three independent next-grade
directions. The family varies in all the complex structure
directions, as contraction with the volume form identifies
$H^1(T_X)$ with $H^{2,1}(X)$.

## 2. The three-form equation

Use an integral column frame $(e,f)$ in which a holomorphic
elliptic line is spanned by $(z,1)^t$ and the cup matrix is
$-B$ for $B=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$.
The elliptic star operator has eigenvalue $-i$ on this line and
$i$ on its conjugate. Its matrix is
$$
 J(z)=\frac1y\begin{pmatrix}-x&x^2+y^2\\-1&x\end{pmatrix},
 \qquad z=x+iy .
$$
The threefold has primitive middle cohomology since $H^5=0$.
The cup form on $T$ is $B^{\otimes3}$, including the regrouping
sign. The star operator on it is $-J_1\otimes J_2\otimes J_3$,
as is also seen from its eigenvalue $i^{a-b}$ on type $(a,b)$.

For integral three-form labels $F,H$ in the free lattice let
$\tau$ be the axiodilaton and put $G=F-\tau H$. Consider the
imaginary self-dual equation $*_X G=iG$ of
[Giddings, Kachru and Polchinski, (2.31) and §2.2.3](https://arxiv.org/pdf/hep-th/0105097v2#page=10).
In the fourth slot with period $\tau$ take
$$
 v=F\otimes e+H\otimes f.
$$
Its coefficient on the antiholomorphic vector $(\bar\tau,1)^t$
is $-G/(\tau-\bar\tau)$, and that on the holomorphic vector is
the conjugate coefficient. Thus the equation is exactly
$$
 (J_1\otimes J_2\otimes J_3\otimes J(\tau))v=v,\qquad
 Q(v)=B^{\otimes4}(v,v)=2\int_X F\wedge H.                 \tag{2}
$$
The right-hand side fixes the order and sign used here.
At a solution $\int G\wedge *_X\bar G=2\operatorname{Im}\tau
\int F\wedge H$. Requiring $G$ of type $(2,1)$, removing
the $(0,3)$ part, is exactly the Hodge condition on $v$.

This is the *pure four-slot* sublattice of the larger product
calculation. Point-class differences and constant components of
the primitive fourth cohomology of an abelian fourfold are absent.
We count solutions of (2), optionally with the Hodge condition.
The parameter space is ordered. We specify level or modular
identifications in each count. We impose no additional restrictions
from orientifold flux quantization, localized sources, tadpole
cancellation, Kähler moduli or quantum corrections. In particular
the free integral lattice here concerns the smooth resolution.
Compare the orbifold conventions of
[Betzler and Plauschinn, §3](https://arxiv.org/pdf/1905.08823v1#page=13).

## 3. How far can isolated solutions go?

For pure four-slot tensors the largest possible reduced imaginary
part in any specified variable, at $0<Q\le L$, has order
$$
 L^2\quad\text{for (2)},\qquad
 L\quad\text{with the Hodge condition}.                    \tag{3}
$$
The same estimates hold if the specified variable is a geometric
modulus, with the axiodilaton treated exactly.
The general [joint height theorem](regions.md) and its proof apply
by setting every other sector to zero. Here are sharp checks.

Write $b_i=\log t_i/\log((5/4)^4L)$ in the notation there.
Supported rows have four entries $\pm1$ and satisfy
$|w\cdot b|\le1$. They have to span by the diagonal tangent
directions. Up to sign there are just eight possibilities.
Of the 70 four-element subsets exactly 58 span. The
[cofactor calculation](minimum.py) gives maximum inverse row
one-norm two. For attainment use the rows
$$
 (+---),\quad (+--+),\quad (+-+-),\quad (++--)
$$
with coefficients $1,2,3,4$ and their self-dual complementary
coefficients at the central periods. The Gram determinant
of (2)'s infinitesimal test in symmetric directions, computed
before the common derivative factor, is $21743271936$.
Using powers $(2,1,1,1)$ as in [the general construction](regions.md#5-the-four-factor-self-dual-column)
gives periods $i(T^2,T,T,T)$ and integral labels of square
$60T$ for every positive integer $T$.

For Hodge tensors suppose $b_4>1$. Write each row with final
sign positive. The sum in the first three positions must be
strictly negative. Of each opposite pair of triples at most
one is available. To span we need all four possibilities,
so no signed sum in three positions is zero. If the largest
of $b_1,b_2,b_3$ exceeds the sum of the others, its sign
is always negative, contradicting span. Otherwise the strict
triangle inequalities hold. The four triples are then the
all-negative one and the three with just one positive sign.
The all-negative triple has no other available complementary
word pair of the same parity of minus signs. But cancellation
of any of its single flips in the Hodge equation needs another
source word at distance two. This is impossible, proving
$b_4\le1$.

For attainment in the Hodge case take at the center the
symmetric word coefficients $(3,0,1,0,3)$ by number of minus
letters. They give a Hodge tensor of square 24 and tangent
Gram determinant $1358954496$, checked in the script.
Transport by $\operatorname{diag}(\sqrt T,1/\sqrt T)$
in just one slot after scaling by $\sqrt T$. This makes the
period $iT$ there, with integral coefficients and square $24T$.
More generally for $T=a/b$ with positive integers $a,b$
one may scale by $\sqrt{ab}$ instead, obtaining square $24ab$.
