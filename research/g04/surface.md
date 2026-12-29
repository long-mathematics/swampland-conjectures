# A surface-fiber gap needs Picard rank at most 20

This proves the rank cutoff for the first gap in [the volume test](README.md)
when its prefix maximum is one. We work on the smooth nef model carrying
the chart. No global cone covering is needed for the local assertion.

Write $D=D_1$. The prefix condition means $D^2=0$ numerically and
$D\ne0$. The divisor is rational nef effective up to numerical equivalence
by our choice of cone. Threefold log abundance applied to a small
effective multiple gives a semiample representative up to scaling.
Thus $D$ is proportional to a fiber of a contraction to a curve.
The curve is $\mathbb P^1$ since the irregularity vanishes. The smooth
general surface fiber has trivial canonical bundle by adjunction.

If the first gap passes, its initial cubic is $x_1Q(x_2,\ldots,x_r)$.
The quadratic $Q$ has rank $r-1$, for a radical vector would kill the
whole Hessian. Thus restriction of divisors to the general fiber has
rank $r-1$ by intersection on that surface. Every vertical divisor
lies in the one-dimensional radical of $D\cdot(-)\cdot(-)$ on the
threefold. In particular every fiber has irreducible support. Otherwise
two distinct components meeting along a curve have positive mutual
intersection against an ample divisor, while two classes proportional
to $D$ have zero such intersection.

The abelian surface case has $r-1\le4$. A K3 has $r-1\le20$.
We exclude equality in the latter bound below. Simply quoting the
dimension of the space of $(1,1)$ classes would leave a gap of one.

## The equality case forces finite nontrivial monodromy

On the smooth locus twenty independent classes from the total space
span the Néron–Severi space of each fiber. The period line lies in a
constant positive real two-plane in a local marking. The isotropic
line has only two choices there. K3 local Torelli gives isotriviality.
Fixing a relatively ample polarization makes the structure group finite
(the polarized automorphism group is algebraic of finite type with
zero Lie algebra). More explicitly the polarized isomorphism scheme
from the fixed fiber is a finite étale torsor locally trivialized by
the constant polarized family. It gives an algebraic finite cover
trivializing the family over the smooth locus.

Some local monodromy is nonidentity. Otherwise the punctured sphere's
fundamental group acts trivially, the family is a product there, and
birational invariance gives a nonzero holomorphic two-form on the
threefold, contrary to $h^{2,0}=0$.

Let $g$ be such a monodromy. It acts trivially on the Néron–Severi
lattice. On the positive even transcendental lattice $T$ of rank two
it acts by a rotation of order $m=2,3,4$ or $6$, by integrality of
its trace and faithfulness of the cohomological action (K3 Torelli).
Its action on $T^*/T$ is trivial. Indeed the unimodular K3 lattice
surjects onto $T^*$ by restriction since $T$ is primitive, and the
difference of a lift and its translate is integral and orthogonal
to the Néron–Severi lattice. Consequently
$$
3\le |\det T|\le |\det(1-g)| .
$$
The lower bound follows by reducing a positive even binary form
(shortest vector first and off-diagonal at most half its square).
The upper follows from $(1-g)T^*\subset T$. This excludes orders
four and six whose right sides are two and one.

For order two the action on the holomorphic two-form is minus one,
so isolated fixed points are impossible by the two tangent eigenvalues.
The topological Lefschetz number is $2+20-2=20$, giving at least ten
fixed curves. For order three it is $2+20-1=21$, with at most nine
isolated points by [Artebani and Sarti, Theorem 2.2](https://arxiv.org/pdf/0801.3101).
Thus there are at least six fixed curves. Here each smooth fixed
curve contributes its Euler characteristic at most two. We need just
two distinct fixed curves.

## Why each fixed curve forces a component on the given model

Over a disk at this puncture the function field is locally modeled by
the quotient of $S\times\Delta_s$ by $(g,s\mapsto\zeta s)$, where
$S$ is the K3, $\zeta$ primitive of order $m$, and the base coordinate
is $s^m$. Replace $g$ by its inverse if required by the generator.
Only a birational identification is used, via the algebraic
trivializing cover after normalization over the base. Pull back a
nowhere vanishing three-form of the smooth total space. On the product
it has the form
$$
s^b u(s)\,\omega_S\wedge ds,
$$
with $u$ a unit. It has no poles by resolving the rational map to
the smooth proper total space and testing at the generic point of
the central divisor. The coefficient depends only on $s$ by compactness
of $S$.

In fact $0\le b\le m-1$. Extend the divisorial valuation of any
component of the given central fiber to the degree-$m$ local field
extension. The order of the pulled-back form at the extension is
$e-1$ by tame ramification at the generic divisor, where $e\le m$.
On the smooth product its center is over $s=0$, hence the order is
at least $b$ by regularity of the pullback of a local volume form
on a smooth resolution. This proves the bound.

Write $g^*\omega_S=\zeta^a\omega_S$ with $1\le a<m$. Invariance
forces $a+b+1=m$. At a general point of any fixed curve take a local
coordinate $z$ normal to the curve of weight $a$ and an invariant
coordinate along it by linearization. In the quotient use the birational
coordinates $w=z/s^a$ and $t=s^m$ with that invariant coordinate.
The valuation $t=0$ with $w$ generic is divisorial. Indeed upstairs
this is the chart obtained by repeated blowups substituting $z=s^a w$,
and downstairs the cyclic action is solely on $s$. In the volume form
the power upon replacing $dz\wedge ds$ by $dw\wedge dt$ is
$b+a+1-m=0$. The extra local coefficient is a unit. The valuation
therefore has order zero on the original volume form. A divisor
exceptional over a smooth variety has strictly positive discrepancy,
so it must be a component on the given smooth threefold. Distinct
fixed curves give distinct centers on the quotient and hence distinct
valuations. This contradicts irreducibility of the fiber and proves
$r\le20$.
