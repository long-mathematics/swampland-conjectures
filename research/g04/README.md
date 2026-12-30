# G04 · A finite test for volume growth across flop chambers

29 December 2026 · Research draft awaiting independent review

[Delgado et al., (4.2)](https://arxiv.org/pdf/2412.03640v3) ask for
at most Euclidean ball growth up to subpower losses. [Gendler, van de
Heisteeg and Wu, §§5.1–5.2 and Appendix B](https://arxiv.org/pdf/2612.13855v1)
give the box comparison and the quadratic, linear and finite regimes
for finitely generated Kähler sectors. We use their logarithmic
coordinates. The argument below gives an exact test by simultaneous
initial forms, accounts for the quotient even when there are infinitely
many marked chambers, and separates the geometric rank bounds from
the asymptotic integration. In particular it does not require one
leading monomial for the Hessian determinant on an entire ordered sector.

The [coefficient theorem](leading.md) sharpens the estimates below to
two-term asymptotics and an [exact exponential tail](tail.md).
See the [worked examples](examples.md) and [checks](coefficients.py).

## Statement

Take a smooth complex projective threefold with trivial canonical
bundle and $h^1(\mathcal O)=0$, of Picard rank $r$. Use the unit-volume
slice in the **interior** of the movable divisor cone with the
piecewise cubic vector multiplet metric, modulo the numerical
pseudo-automorphism group. Assume the threefold cone covering in
[the F11 note](../f11/README.md), so there are finitely many small
models up to isomorphism and rational polyhedral nef fundamental
domains on each effective nef cone. The same result holds on the
ample slice modulo numerical automorphisms using just its rational
polyhedral effective nef domain.

For each fixed center and large radius $R$ the volume satisfies
$$
c R^d\le {\rm Vol}(B_R)\le C R^d,
\qquad 0\le d\le\min(2,r-1).
$$
For $r\ge4$, $d\le1$. Thus the compactifiability bound holds in
these sectors without slack. In particular $d=0$ is equivalent to
finite total volume, including when the diameter is infinite.
[Surface fibers](surface.md) and [curve fibers](genus-one.md) give
the additional cutoffs $r\le20$ and $r\le11$ respectively for
divergence of those types. In particular the total volume is finite
for $r\ge21$. The theorem concerns neither the
full hypermultiplet space nor the geometry of an unquotiented
infinite sequence of marked chambers. We use the numerical group as
specified, without assuming it exhausts a physical duality group.

## The test

Triangulate each full-dimensional fundamental cone with integral nef
generators. In each simplicial cone and each ordering of its generators
write
$$
P=\sum_{i=1}^r x_iD_i,\quad x_1\ge\cdots\ge x_r>0,\quad
F(x)=P^3=\sum_\alpha c_\alpha x^\alpha.
$$
Use only nonzero coefficients, which are positive. For each $1\le j<r$
let $q_j$ be the maximum of $\alpha_1+\cdots+\alpha_j$ in this
support. For a set $S$ of gaps retain precisely the terms attaining
**all** the maxima indexed by $S$, giving a cubic $F_S$.
Compute
$$
d=\max\{|S|:\det(\partial_i\partial_j F_S)\not\equiv0\}
$$
over all charts, orders and sets. The empty set qualifies by Hodge
index. In fact only the first and last gaps need be tested.

Here and below take the unit-volume metric
$\|V\|^2=-3PV^2$ for $P^2V=0$. A constant rescaling does not affect
the exponent. The full-dimensional open pieces of the chosen domains
cover the quotient up to null sets and have disjoint images up to
null sets. Indeed the marked chamber interiors are ample cones on
small models by [Kawamata](https://arxiv.org/pdf/alg-geom/9701006).
An identification carrying one ample class to another is induced by
an isomorphism, by the section rings (perturb inside the open overlap
to a rational point). Thus one takes one model per isomorphism class,
then its automorphism domain. The group is countable on the lattice
and walls have zero measure. Proper discontinuity in the interior
also follows directly from preservation of a pointed closed full cone
and a lattice. If $P,gP$ range in a compact interior set, then
$P\pm\epsilon e_i$ stay in the cone for a uniform $\epsilon$ and a
fixed lattice basis. Hence the $ge_i$ are bounded by pointedness.
The metric on the movable interior is well defined and positive on
internal walls by the [F12 wall calculation](../../papers/black-hole-cone.tex).
Rank one has just one point and we use counting volume.

## Controlling even paths that leave a chosen chart

For every nonzero integral movable class $E$ the function $P^2 E$
is positive on the movable interior. This is the volume derivative
divided by three, positive by [Lehmann–Xiao, Theorem 1.8](https://arxiv.org/pdf/1607.05337).
Write $E=(P^2 E)P+E_0$. On each nef model $PE^2\ge0$ by intersecting
two general moving representatives without common divisors, then
passing to limits. Hence $-PE_0^2\le(P^2 E)^2$. Hodge index gives
$$
|d\log(P^2E)(V)|\le 2\|V\|/\sqrt3 .
$$
This is the divisor estimate of Gendler et al. in our normalization.
It persists across walls by the continuous first derivatives of the
tensions. At a fixed lift of the center the pairings with all such $E$
have a common strictly positive lower bound by compactness of the
unit directions and lattice discreteness. At any lift of a point of
$B_R$ the lower bound is therefore $c_0 e^{-2R/\sqrt3}$, since the
group permutes the whole test set. One may take an infimum over
translated endpoints and approximating paths. Applying the bound to
$D_i$ and using $1=\sum x_i P^2D_i$ yields
$\log x_1\le 2R/\sqrt3+O(1)$, even for shortcuts outside the chart.

## Exact density in gap coordinates

Set $u_j=\log(x_j/x_{j+1})\ge0$, $t_j=e^{-u_j}$ and
$a_j(\alpha)=\sum_{i\le j}\alpha_i$. A monomial attaining every
prefix maximum exists. Indeed the support is M-convex by
[Brändén–Huh, Corollary 4.7](https://arxiv.org/pdf/1902.03719v8).
Choose a lexicographic maximum $\alpha$. If another exponent has
larger sum on a prefix, exchange a surplus unit of the other exponent
inside the prefix against a deficit using symmetric exchange. An
exchange with a position outside the prefix would increase $\alpha$
lexicographically. An internal exchange, changing just the other
exponent in the iteration, reduces the sum of absolute differences
and preserves the prefix discrepancy. This cannot continue.

Thus
$$
F=x_r^3 e^{\sum q_j u_j} H(t),\qquad
H(t)=\sum c_\alpha\prod_j t_j^{q_j-a_j(\alpha)}
$$
where $H$ is bounded above and away from zero on the closed cube.
At $F=1$,
$$
\log x_1=\sum_j (1-q_j/3)u_j-\tfrac13\log H(t).
$$
Hence $u_j=O(R+1)$ throughout the ball whenever $q_j<3$.
The other gaps may be arbitrarily large.

Use probabilities $p_\alpha=c_\alpha x^\alpha/F$ and mean $\mu$
of the exponent vector. The probabilities are rational functions
of $t$ with denominator $H$. For a variation of log coordinates $w$
the unit-slice condition is $\mu\cdot w=0$. On this tangent space
the metric is
$$
-\tfrac12 w^T A w,\qquad
A=\mathbb E[\alpha\alpha^T]-\operatorname{diag}\mu
=\operatorname{diag}(x)\,F''\,\operatorname{diag}(x)/F.
$$
Write $w$ as the lift of gap velocities by taking successive differences
$w_i-w_{i+1}=\dot u_i$ and subtracting a common constant to enforce
the tangent condition. This is uniformly bounded as a linear map,
since $\sum\mu_i=3$. In particular the gap metric is bounded above
by a constant Euclidean metric. All points with $\sum u_i\le c_1 R$
lie in the ball for small fixed $c_1$ and large $R$, by a straight
gap path and a fixed path to the chart center.

The metric matrix in gaps extends analytically across the closed cube
and is positive semidefinite there. On a face with $t_j=0$ precisely
for $j\in S$, the probabilities are exactly those of $F_S$ at the
remaining gaps (set missing gaps to zero in $u$ when evaluating
$F_S$). Since $A\mathbf1=2\mu$ and $\mathbf1^TA\mathbf1=6$, the
tangent determinant is positive precisely when $A$ is nonsingular.
This occurs somewhere in the relative interior of the face exactly
when $\det F_S''$ is not the zero polynomial. Indeed scaling the
first $j$ variables for $j\in S$ only scales $F_S$ by a character,
and an open ordering sector cannot lie in the zero set of a nonzero
polynomial.

## Integration without a generic-direction assumption

Let $J(t)$ be the determinant of the gap metric, so the volume density
is $\sqrt J\,du$. Write it as a polynomial divided by a power of $H$.
If a face fails the test, its numerator vanishes identically there.
For each surviving numerator monomial $t^b$ the set of indices with
$b_j=0$ therefore passes the test. None of these indices can have
$q_j=3$, since then the retained form would omit variables. The
monomial's contribution to the upper bound by a sum of absolute
square roots is integrable in each $u_j$ with $b_j>0$, and costs
$O(1+R)$ per zero exponent. This proves the upper bound, even near
finite-distance walls. Conversely choose a passing face with $d$
zero coordinates and a compact neighborhood of a positive-density
point in its relative interior. In the $d$ long directions take all
gaps between a sufficiently large constant and $c_1R/(2r)$. Density
is bounded below and the region lies inside the ball. This proves
the matching lower bound.

## Why only two gaps matter

At a passing face the Hessian has signature $(1,r-1)$ at a suitable
positive point by the limiting metric above. For any selected gap the
initial form has bidegree $(q_j,3-q_j)$ across the cut. Both degrees
are positive. The variables in the degree-one block span a totally
isotropic subspace for its Hessian, hence there is just one such
variable. Thus $q_j=1$ forces $j=1$, and $q_j=2$ forces $j=r-1$.
If both occur at different gaps, the form is trilinear of degrees
$(1,1,1)$ on the three blocks, forcing $r=3$. This proves all asserted
growth bounds and gives a short exact algorithm. See [tests](verify.py).

## Implementation without enumerating orders

For each variable $x_i$, test whether its maximum exponent is one
(first gap) or its minimum exponent is one (last gap). For either
test the retained form is $x_iQ$, where $Q$ is the coefficient of
$x_i$ to the first power. The Hessian is generically invertible
exactly when the quadratic matrix of $Q$ on the other variables
has full rank. Indeed a radical vector kills the entire Hessian,
and in the invertible case the Schur complement is $-2Q/x_i$.
When $r=3$, also test distinct first and last variables meeting the
two conditions and occurrence of the squarefree monomial. This
suffices for the simultaneous face. Thus only $r$ ordinary matrix
ranks and the support are needed per cone.

Run `python verify.py` with SymPy to compare this rule against full
symbolic enumeration on seven small cubics and check the type IV
congruence obstruction. For a chart with cubic $x_0^2 x_1+x_0 x_1^2$
run `python verify.py --cubic 1,0,0,1 1,0,1,1`. The input must already
be a full-dimensional nef chart. The program cannot verify the
geometric hypotheses or completeness of a list of charts.

## A criterion in terms of contractions

Equivalently the volume diverges precisely if one of the included
models $Y$ admits either of the following contractions with connected
fibers.

1. A map to a curve with rank $r-1$ restriction of numerical divisors
   to a general surface fiber.
2. A map to a surface with base Picard rank $r-1$.

Growth is quadratic precisely when $r=3$ and there is a map of the
second kind whose base itself maps onto a curve. Otherwise divergence
is linear. The necessity follows from the two gap arguments. In the
simultaneous case the contraction of the sum of the first two
generators factors the first generator's map by construction.

For sufficiency in case 1, take the fiber and complete to an independent
list by ample integral classes. Their restrictions span the image on
the fiber, which contains a positive class and is nondegenerate by
surface Hodge index. This gives the first-gap matrix rank. In case 2,
take pullbacks of independent ample classes spanning the base divisor
space and complete by an ample divisor on $Y$. The last-gap quadratic
is proportional to the base intersection form by projection, hence
nondegenerate. In the flag case use a fiber of the base-to-curve map
and an ample class on the base for the two pullbacks. The mixed term
is positive, giving both gaps. These cones need not lie in a chosen
fundamental domain. By [Looijenga, Theorem 3.8](https://webspace.science.uu.nl/~looij101/conepaper.pdf)
only finitely many numerical group elements identify points in the
interior of any one such cone. Apply the Siegel property to the full
dimensional rational cone in the rational hull of the movable cone
(or the nef cone for one chamber). The pointwise stabilizer of its
ambient face is trivial in the numerical image. Thus the lower bounds
survive quotienting by bounded multiplicity. This sufficiency argument
needs no global covering assumption.
