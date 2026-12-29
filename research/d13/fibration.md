# D13 · A single pencil suffices

29 December 2026. Research draft. Independent review pending.

[General theorem](polar.md) · [Tests from one ray](nocover.md) ·
[Scalar spectrum](spectrum.md)

Let $X$ be a smooth complex projective threefold with a rational
effective klt boundary $\Delta$ such that $K_X+\Delta\equiv0$.
Assume the ample square equation in [the volume theorem](polar.md)
on a tail, with nonzero **rational** slope $e$.

**Theorem.** Suppose either

1. $e$ is positive on every nonzero nef class, or
2. some divisor admitting a pencil has degree zero against $e$.

Then the volume, tension and scalar spectrum conclusions of the
volume theorem hold, under the same metric hypotheses, **without
the threefold cone conjecture**. In (2) a pencil means two independent
sections of a line bundle. Fixed components are allowed. Equivalently
one may take a rational divisor of positive Iitaka dimension orthogonal
to $e$. No common polyhedral cover of different rays is needed.

We use the [face tests](nocover.md). In (1) they give the last row.
The limit $L$ there is big and nef, hence numerically semiample.
For instance the nef cone is locally rational polyhedral at $L$.
Write $L=A+E$ by Kodaira's lemma with $A$ ample and $E$ effective.
For small $\epsilon>0$ use the cone theorem for the klt pair with
boundary $\Delta+\epsilon E$, with the ample perturbation
$\epsilon A/2$. Only finitely many rational curve rays can obstruct
nefness in a neighborhood of $L$. Decompose $L$ into a positive sum
of rational big nef classes there and use base point freeness on
the pair $(X,\Delta)$.

The rest proves (2). The argument refines the
[descent to a geometric generic fiber for F13](../f13/boundary.md).

## 1. From a pencil to a fibration

Remove the common divisorial part of the pencil. The moving class
$U$ is nonzero and $eU=0$ by nonnegativity on effective divisors.
Run a minimal model program for the klt pair with boundary
$\Delta+\epsilon U$ for a sufficiently small positive rational
$\epsilon$, using an effective member for $U$. There are no divisorial
contractions. Indeed a negative extremal ray is $U$-negative and
so its curves are in the fixed locus, which has no divisor. This
remains true on every small modification. The steps are crepant for
$K_X+\Delta$, which stays numerically trivial. Threefold termination
and abundance give a projective $\mathbb Q$-factorial klt small model
$Y$ where the transform of $U$ is numerically semiample. For the
threefold input see [Gachet et al., v2, §2, Remark 2.6](https://arxiv.org/pdf/2406.07307v2#page=9).
One may use abundance at both boundaries, since a numerically
trivial semiample log divisor is rationally trivial.

Identify divisor classes by strict transform and dual classes by
duality. The functional $e$ remains nonnegative on effective divisors.
The morphism $f:Y\to Z$ from $U$ after Stein factorization has
connected fibers and base dimension one or two. A big class would
pair strictly positively with $e$. Denote by $F$ its geometric
generic fiber. It is a curve or a normal klt surface, and in the
latter case is a klt Calabi–Yau pair with the restricted boundary.
Here we use the general fiber of a klt pair in characteristic zero.
The numerical triviality restricts by spreading curves to closed
fibers, or one may use rational triviality.

On any smooth common resolution $\pi:W\to X$, $\tau:W\to Y$, let

$$
 \ell(Q)=e\cdot\pi_*Q .
$$

It is nonnegative on effective divisors and equals $e\cdot\tau_*Q$
under the identification. It vanishes on pullbacks from $Z$.

## 2. Two ways to obtain a map to a surface

The functional $e$ on $Y$ factors through
$V=\operatorname{im}(N^1(Y)_{\mathbb Q}\to N^1(F)_{\mathbb Q})$.
Indeed a rational divisor ample on the generic fiber has nonnegative
pairing. Extend a nonzero section of a multiple by clearing its
vertical poles with pullbacks from $Z$. Ampleness and existence of
sections of sufficiently large multiples can be tested after extending
the field. Apply this observation to $\delta A\pm Q$, where $A$
is ample and $Q$ restricts to a numerically trivial class. Let
$\delta$ decrease to zero.

If the base is already a surface, we retain this fibration.
Otherwise $F$ is a surface. The surface intersection form on $V$
is nondegenerate by Hodge index since $V$ contains an ample class.
Write

$$
 e\cdot Q=R\cdot Q|_F,\qquad 0\ne R\in V.
$$

The rational class $R$ is nef on the entire geometric generic fiber.
For any integral curve on that fiber, sum its conjugates over a finite
Galois extension and close the descended divisor on $Y$. It is
effective and $\mathbb Q$-Cartier. Its pairing is the number of
summands times the intersection with $R$, since $R$ is invariant.
We separate $R^2>0$ in Step 4.

If $R^2=0$, a positive multiple of $R$ is numerically represented
by a globally generated line bundle. Here are details that do not
use any recent numerical abundance preprint.

* Apply [Totaro, v2, Theorem 4.1 and Lemma 3.1](https://arxiv.org/pdf/0901.3361v2#page=12)
  to the klt surface pair. The algebraically closed geometric generic
  field is abstractly isomorphic to $\mathbb C$ by characteristic and
  transcendence degree. One can equally transport all data via such
  an isomorphism.
* To check effectivity of the rational class, take an integral ample
  $A_F$ and cover $R+s A_F$, $s>0$, by the translates of Totaro's
  effective nef domain. For each translate record the pairings of
  its integral generators with $R$ and with $A_F$. These nonnegative
  lists have bounded denominators. Retain representatives of the
  finitely many componentwise minimal lists, by Dickson's lemma.
  Transporting the coefficients of $R+sA_F$ to a list below the
  given one preserves its square and does not increase its intersection
  with $R+s A_F$. Hodge index forces equality of the two classes.
  Thus a finite union of closed cones suffices and contains $R$ by
  taking the limit. Choose rational coefficients, then use Lemma 3.1.

Over a finite Galois extension take the tensor product of all conjugates
of the generated bundle. It descends by permutation of the factors,
is still generated by global sections by base change, and is still
numerically a positive multiple of $R$. Its image on the generic
surface is a curve. Choose two sections defining a nonconstant
pencil there with no common zero, possible over the infinite base
field by avoiding the curve with the center of projection.
View this as a rational pencil on $Y$, removing fixed components.
Its divisor $T$ restricts to the chosen class and has $eT=0$.
Combine it with the map to the base curve. The resulting map has
two-dimensional image. Resolve the pencil and use Stein factorization.
On this resolution both the pullback of the original base polarization
and the moving pencil have zero $\ell$, since removing effective fixed
divisors cannot increase $\ell$. Their sum pulls back an ample class
on the new normal surface, by finiteness of the last Stein map.

## 3. A surface base gives volume exponent one half

On a smooth common resolution $W$ we now have $g:W\to S$ with connected
curve fibers and $D=g^*A$, $A$ ample, $\ell(D)=0$.
Let $J'=\pi^*J_t$, $H'=\pi^*H$. Then

$$
 (J')^2= (H')^2+t\ell
$$

as functionals, by projection. The mixed intersection estimate with
the nef class $D+t^{-1}H'$ gives

$$
 B^2 (D+t^{-1}H')^3\le ((J')^2(D+t^{-1}H'))^3=O(1).
$$

Here $D^2 H'>0$ since the general fiber is not contracted by $\pi$.
Hence $B=O(\sqrt t)$, giving the first row of the table. Moreover
$\ell$ is a positive multiple of the degree on the general fiber by
the factorization argument of Step 2 on $W$. Thus $\pi^*L$ has degree
zero on that fiber since $eL=0$.

To see numerical semiampleness, flatten $g$ by a projective modification
of the base and resolve the base. Concretely take the graph closure of
the map to the Hilbert scheme of $W$ from the smooth fibration locus,
resolve this closure to $S'$ and pull back the universal family.
This family is flat with integral generic fiber and so integral, with
a birational map to $W$ given by evaluation. Resolve its total space. Denote the resulting
maps by $\sigma:W'\to X$ and $g':W'\to S'$. Connectedness follows
from the geometrically connected smooth generic fiber and normality
of the base. The nef class $\sigma^*L$ is trivial on **all** curves
in fibers. Indeed on the flat family every curve component of a fiber
has degree zero. The degree of the one-cycle of the fiber is constant
by flatness, and all component degrees are nonnegative. Curves
contracted in the resolution have zero degree as well.

By [Lehmann, v3, Theorem 1.2](https://arxiv.org/pdf/1109.4382v3#page=1),
$\sigma^*L\equiv(g')^*M$. Here $M$ is nef by lifting curves and big
since $L^2=e\ne0$. On a smooth surface the nef cone near a big nef
class is locally rational polyhedral. Write the class as ample plus
effective and test only the finitely many components of the latter
in a small neighborhood. Express $M$ as a positive sum of big nef
rational classes. Their pullbacks are nef, have effective
representatives and individually vanish on all $\sigma$-contracted
curves. They therefore descend
numerically to nef rational classes on $X$. Indeed subtract the
pullback of the pushforward and apply the negativity lemma to the
exceptional difference and its negative. Pushing down effective
representatives shows effectivity numerically. Add a sufficiently
small multiple of each representative separately to the klt boundary
and apply threefold log abundance. Thus $L$ is a positive sum of
numerically semiample rational classes. The product morphism and
Stein factorization realize it as required.

## 4. A big class on the generic surface gives exponent one

Suppose $R^2>0$ in Step 2. On the common resolution let $G$ be
the geometric generic surface over the base curve, with map $h:G\to F$.
For any divisor class $Q$ on $X$ we have

$$
 eQ=h^*R\cdot(\pi^*Q)|_G .
$$

Indeed the two pullbacks of $Q$ and its strict transform differ only
on divisors exceptional over $Y$. On $G$ their restrictions are
exceptional for $h$ or empty. The square of $(\pi^*J_t)|_G$ is
constant and positive, equal to that of $(\pi^*H)|_G$ by the zero
slope of the fiber class. Hodge index gives

$$
 eJ_t\ge\sqrt{R^2\cdot ((\pi^*H)|_G)^2}>0 .
$$

Consequently $B\ge t eJ_t\gg t$. Using the pullback of a base
polarization in the normalized mixed intersection estimate of Step 3
gives $B=O(t)$ since the cube there is at least of order $t^{-2}$.
Thus $p=\rho=1$. Now $eL=0$ implies $(\pi^*L)|_G\equiv0$ by Hodge
index with the big class $h^*R$. On every fiber the intersection of
$\pi^*L$ with a fixed ample class is zero, hence on each irreducible
component it is zero by nefness. Restricting to the normalization of
each surface component and using Hodge index gives numerical triviality
on all its curves. Apply Lehmann's Theorem 1.2 again. The class
$\pi^*L$ comes numerically from the curve. Hence $L$ is proportional
to the pushforward of a general fiber and is nef. Log abundance with
a small multiple of this effective divisor gives numerical
semiampleness on $X$.

This completes the two alternatives. In particular the remaining
geometric issue for a cone-free result by this method is a rational
$e$ orthogonal to a nonzero nef class but to **no** divisor admitting
a pencil. One must derive a pencil, replace it with another argument,
or find a counterexample. The fractional example in the bundle note
does have a pencil, but its generic ruled surface does not meet the
klt Calabi–Yau hypothesis.
