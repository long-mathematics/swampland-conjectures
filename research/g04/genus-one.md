# A genus-one gap needs Picard rank at most 11

This supplies the last-gap bound in [the volume test](README.md).
We give the details since replacing a genus-one fibration by its
Jacobian can change component monodromy. We assume no section and
use no six-dimensional vector count.

Let $Y$ be the smooth projective threefold carrying the nef chart.
When $q_{r-1}=2$, the sum of the first $r-1$ nef divisors has numerical
dimension two. Each is rational effective up to numerical equivalence
and semiample up to scaling by threefold log abundance. Take the Stein
factorization $f:Y\to B$ of the product of their maps. Its base is a
normal projective surface. All $r-1$ classes come from $B$ so
$\rho(B)\ge r-1$. Equality holds since pullback is injective and misses
ample classes, by restriction to a general fiber. That fiber is a
smooth genus-one curve by adjunction.

We prove the following more general statement. For such a contraction
with $\rho(Y)=\rho(B)+1$, $B$ has Du Val singularities and nef
anticanonical class. Hence $\rho(Y)\le11$. Only smoothness, projectivity,
trivial canonical bundle and $h^1(\mathcal O_Y)=0$ are used on $Y$.

## Equidimensionality and the base

Every vertical divisor is numerically a pullback since its degree on
the general fiber is zero. No prime divisor can lie over a point.
Otherwise intersect it with a fixed ample divisor of $Y$ and every
pullback from $B$. The resulting zero pairings say its downstairs
numerical class pairs to zero with all divisors, by projection and the
positive general fiber degree of the ample divisor. Surface intersection
is nondegenerate by Hodge index on a resolution, whereas a nonzero
effective divisor cannot be numerically zero. Thus $f$ is equidimensional.
Over a given prime curve there is only one dominating prime divisor:
if two groups of geometric components meet in a general fiber, the
divisor of one group has positive intersection with a meeting component
of the other, contrary to numerical pullback. Connectedness ensures
such a meeting across any nontrivial partition. In particular monodromy
acts transitively on geometric components over the general point of a
discriminant curve.

## Reducedness in codimension one

At a general point of a discriminant curve cut by a transverse
smooth disk. The resulting surface is smooth by generic smoothness
along the curve, or by Bertini using a general base curve. Its canonical
bundle is trivial locally over the disk by adjunction. Thus the
genus-one fibration is relatively minimal. Transitivity makes all
component multiplicities equal. Their common value is one. Indeed
if the fiber is $mZ_0$ with $Z_0$ reduced, then $Z_0$ is connected
of arithmetic genus one by adjunction, and its dualizing sheaf has
degree zero on each component since $Z_0$ is numerically trivial
there. A nonzero section exists by duality and is nowhere vanishing:
on the normalization of each component it is zero or nowhere zero,
and connectedness propagates nonvanishing. Hence adjunction gives
$\mathcal O_{Z_0}(Z_0)$ trivial. But the normalized base change
taking an $m$-th root of the disk coordinate is étale locally on
the total surface: the coordinate is a unit times a local equation
of $Z_0$ to the $m$-th power. On $Z_0$ it gives the torsor of
trivializations of this normal line compatible with its $m$-th power.
The line is trivial and units are constant there, so there are $m$
disjoint copies. Stein factorization requires the new central fiber
to be connected. Thus $m=1$.

## Why the base is Du Val

By [Ambro, Theorem 0.2](https://arxiv.org/pdf/math/0308143) the base
is of klt type. The surface quotient singularity theorem gives local
charts $U/G$ with $U$ a ball in two variables and $G$ finite linear
acting freely off the origin (equivalently one may use étale local
charts). Normalize the pullback of $Y$ to $U$. The resulting cover
$Y'\to Y$ locally is étale by purity: away from the central fiber it
is étale and that fiber has codimension two. Thus $Y'$ is smooth,
and $G$ acts freely. The morphism to $U$ is flat by miracle flatness,
with connected fibers by Stein factorization and geometric connectedness
of the general fiber.

Here is a detail about the possibly nonreduced central curve $Z$.
It has $h^0(\mathcal O_Z)=h^1(\mathcal O_Z)=1$. Locally the derived
direct image of the structure sheaf is represented by a complex of
vector bundles in degrees zero and one, by proper flat cohomology and
base change for a family of curves. Its unit splits in the derived
category by restricting to a finite flat multisection and taking the
normalized trace. Such a multisection is obtained by a relative
hyperplane containing no central component and shrinking the base
(proper and quasi-finite, then flat by Cohen–Macaulayness). The
remaining summand has zero degree-zero cohomology by Stein factorization.
Write the complement as $M[-1]$ with $M=R^1 f'_*
\mathcal O_{Y'}$. It has a length-one locally free resolution,
since the original complex has Tor amplitude $[0,1]$ and this passes
to direct summands. It is locally free of rank one away from an
isolated set by the preceding reducedness result, étaleness off the
central point and cohomology and base change. It cannot have
point-supported torsion by the depth lemma on the regular surface.
Thus it is torsion free. Relative duality identifies the derived
dual of the full complex with its shift by one, since the relative
dualizing line is trivial locally. Taking degree zero gives
$M\simeq\mathcal O\oplus\mathcal Ext^1(M,\mathcal O)$.
Torsion freeness and rank one give $M\simeq\mathcal O$, proving
the fiber dimensions by derived base change.

The free finite action on $Z$ gives $\chi(\mathcal O_{Z/G})=0$:
Euler characteristic multiplies under finite étale covers of proper
curves, also for a nonreduced curve by filtering by the nilradical
and applying curve Riemann–Roch to the locally free pushforward,
which has torsion determinant. Hence the invariant part of $H^1$
is one-dimensional. By duality $G$ acts trivially on $H^0(\omega_Z)$.
By adjunction this line carries the determinant character of the base
tangent representation or its inverse, since the pulled-back volume
form is invariant. Thus $G\subset\mathrm{SL}_2$ and the base is Du Val.

## The discriminant in codimension one

There is now a section locally over each such transverse disk through
a smooth point of the reduced fiber. On the smooth family the invariant
differential line is $\mathcal O_B(-K_B)$ by the volume form and
connectedness. The elliptic invariants $c_4,c_6,\Delta$ of the
Jacobian are sections of its powers $4,6,12$. They extend regularly
in codimension one with minimal orders: the section just constructed
identifies the disk family with the relatively minimal regular model,
and the nowhere zero relative dualizing generator is a minimal
differential. These invariants agree off the central point independently
of the section, by translation invariance. Normality extends the
sections over the remaining finite set. For the local orders see the
[Miranda, Table IV.3.1](https://www.math.colostate.edu/~miranda/BTES-Miranda.pdf#page=45).
The reduced possibilities are $I_n$, II, III, IV, having discriminant
orders $n,2,3,4$, respectively. On $I_n$ the invariant $c_4$ is a
unit. All starred types have unequal multiplicities.

## Excluding a negative anticanonical intersection

Suppose $K_B C=k>0$ on an irreducible curve. This is a positive integer.
Every nonzero section of $-aK_B$ for $a>0$ must vanish on $C$, and
$C^2<0$ since the discriminant is not identically zero. In particular
$c_4$ vanishes there, even if it vanishes everywhere. Hence the type
is additive. On the minimal crepant resolution the strict transform
has square at least $-2-k$ by adjunction, and $C^2$ is at least this
square, strictly greater if it meets a singularity by negative
definiteness of the exceptional matrix. If $d$ is the coefficient of
$C$ in the discriminant, intersecting gives
$$
12k\le -dC^2\le4(k+2).
$$
Thus $k=1$, $d=4$, $C^2=-3$. The curve is a smooth rational curve
in the smooth locus, the generic type is IV, and the residual
discriminant is disjoint from $C$.

### Why a transitive type IV cannot occur here

Over a dense open of $C$ the three components of a type IV fiber form
a finite permutation system. We show that it has trivial local
monodromy around every missing point, including possible isolated
degenerations of the torsor. This step is needed since the absence of
a section need not preserve separate components globally.

For background on component permutations without a section see
[Braun and Morrison](https://arxiv.org/abs/1401.7844). Take a small bidisk with $C$ given by the first coordinate zero.
Off $C$ the map is a smooth proper submersion there, shrinking to
avoid any other isolated critical values. Indeed the divisorial
critical values were accounted for in the discriminant and there are
only finitely many remaining points. The inverse images of small
circles of fixed first-coordinate radius, as the second coordinate
varies, form a differentiable fiber bundle over the **whole** second
disk by Ehresmann. Their first homology has trivial monodromy.

At a nearby good value of the second coordinate, a section disk
through a smooth point of any one component gives a loop over the
circle. Its class in first homology depends only on the component.
For sections through points in the same smooth component locus use
a path there, local submersion charts, and shrink the radius as
needed. Homology is unchanged by changing the radius over the
punctured transverse disk. The three classes are distinct. If two
coincide, cap the difference of the two section disks by a chain on
the boundary. The resulting integral two-cycle has intersection
vector $e_i-e_j$ with the three central components. In a sufficiently
small disk the surface has second homology generated by the components:
a triangulated neighborhood of the central fiber retracts to that
fiber, contains a smaller disk preimage by properness, and the outer
annulus is a product in the radial direction by submersion. Thus the
vector must be in the integer image of the matrix with diagonal $-2$
and off-diagonal $1$ for type IV. Every vector in that image has
all entries congruent modulo three, unlike $e_i-e_j$.

Local section disks vary continuously along the good part of $C$,
using the same submersion charts. The injection of component labels
into the homology local system therefore precludes permutations around
a missing point. The permutation system extends over $\mathbb P^1$,
where it is trivial. This contradicts transitivity.

We have proved that $-K_B$ is nef. On the crepant resolution the
anticanonical square is nonnegative. Holomorphic one- and two-forms
there vanish by pulling back along the dominant rational map from
$Y$ and resolving indeterminacy. Noether's formula gives
$b_2=10-K^2\le10$, proving the bound.
