# D07 and D08 · Fixed classes through a quotient of flop chambers

29 December 2026. Conditional research draft. Independent review pending.

[Derivative and rigidity lemmas](rates.md) · [Endpoint comparisons](comparison.md)
· [The earlier fixed-cone proof](../../papers/brane-distance.tex)

## Statement

Let $X$ be a smooth projective complex threefold with trivial
canonical bundle and $h^1(\mathcal O_X)=0$. Take the slice of volume
one in the **interior of the movable divisor cone**, equipped with the
piecewise cubic vector multiplet metric and divided by the numerical
pseudo-automorphism group. Use the convention $t^3=1$ on a nef model
and $|W|^2=-3tW^2$ for $t^2W=0$. Use the length distance and keep
all internal flop walls. No boundary at which a divisor contracts is
adjoined.

**Covering hypothesis.** There are finitely many small models up to
isomorphism and finitely many rational polyhedral effective nef cones
on those models whose translates cover the movable interior.
For a particular ray it suffices to have a finite system of charts
whose translates cover a tail. The geometric input for all rays
is available **conditionally** from
[Li, v2, Theorem A](https://hexagonmath.org/pdf/2612.03531v2#page=1)
or [Liu, v3, Theorem 1.3](https://jihaoliu.org/abs/2612.0044v3/)
and the threefold model results in [the dependency audit](../f11/README.md).
These recent cone results are hypotheses here. In an independently
known finite covering they are unnecessary. See [the tetraquadric](wehler.md).

**Theorem.** Let $t(s)$ be a unit-speed marked lift of a ray
minimizing between every pair of points of a tail in the quotient.
Then there are $\alpha,\beta>0$, $c>0$ with

$$
 \alpha^2-\alpha\beta+\beta^2=1,\qquad
 \beta/2\le\alpha\le 2\beta ,
$$

and a **fixed** rational curve functional $q$ on the marked divisor
space for which, with $C_q>0$,

$$
 qt(s)=C_q e^{-\beta s}(1+O(e^{-cs})),\qquad
 -(\log qt)'=\beta+O(e^{-cs}).
$$

One always has $-(\log qt)'\ge 1/\sqrt3$ on a tail. If
$2\alpha>\beta$ there is also a fixed rational divisor class $L$
with

$$
 t(s)^2L=C_L e^{-\alpha s}(1+O(e^{-cs})),\qquad
 -(\log(t^2 L))'=\alpha+O(e^{-cs}),\quad C_L>0 .
$$

The square of $t$ here is taken on a nef model at the indicated
point. The functions and derivatives agree across the walls. In
particular either $\beta\ge1$ or this divisor exists with $\alpha\ge1$.

For $\beta>1/\sqrt3$, $q$ is the primitive integral direction of
a genus-one fiber on an adapted small model at **each** late point. Here adapted means that a cone containing
the point also contains the nef class defining the fibration.
When present, $L$ is the primitive direction of a K3 or abelian
surface fiber on such a model. At $\beta=1/\sqrt3$ the geodesic
on a tail is the explicit [gradient ray](rates.md) on a single
model and $q$ may be cut on the surface fiber by a fixed very ample
divisor. A factor clearing denominators or changing the level spacing
does not alter either logarithmic rate. The numerical charges do not
have to be reselected after each crossing.

The result also holds for the ample slice modulo numerical
automorphisms, assuming only the analogous effective nef covering.
In that version all computations take place on $X$ and the model
lemmas simplify. A ray staying on one tail in one fixed finitely
generated nef cone of the marked ample slice is already covered
by [the fixed-cone proof](rates.md) without cone conjectures.

[Further work on integral charges](transport.md) gives nonvanishing
in a mathematical counting theory at a common spacing on both
branches under the same finite chart hypothesis.

**Physical scope.** These are statements about the specified metric
and numerical classes. They give weak tower alignment for the
selected scales under the spectral input of [the rate note](rates.md)
and the brane distance exponents under the realization hypotheses of
[Proposition 8 and §4](../../papers/brane-distance.tex). A single
tower of states across the chambers, fundamental-string status,
and the metric on additional scalar fields are separate issues.
General divergent geodesics need not be eventually minimizing.

## 1. Models and walls

Small modifications identify numerical spaces and integral divisor
lattices by strict transform, with the dual action on charges.
In the threefold setting here the projective minimal models are
smooth and connected by flops. See the
[threefold references in the curve argument](../f13/boundary.md).
A rational effective nef class is numerically semiample by adding
a small effective representative to the klt pair and using threefold
log abundance. Since $h^1=0$, after clearing torsion we can use the
complete systems of actual multiples.

Write $S(t)$ for the square on a nef model. In the movable interior
the volume is locally given by finitely many homogeneous cubics,
is $C^2$, and $S$ is its gradient divided by three. The form
$tUV$ is independent of the incident model and has signature
$(1,r-1)$ where $r$ is the Picard number. For the small-contraction
argument and its hypotheses see [the wall proposition and proof](../../papers/black-hole-cone.tex).
In particular the metric is positive and locally Lipschitz.
$S(t)$ is strictly positive on the nonzero closed effective cone
there. For example a small contraction maps every prime divisor
onto a divisor, and the strict interior property follows from
[Lehmann and Xiao, v1, §3](https://arxiv.org/pdf/1607.05337v1)
or the wall proposition.

The numerical group acts properly discontinuously with finite
stabilizers. Indeed a compact set in the open pointed cone controls
the norms of lattice maps preserving the cone and moving a point
of that set back into it. Vary the point by a uniform small multiple
of each basis vector in both signs and use a strictly positive
functional on the closed cone. Local lifts of minimizing segments
exist also with finite stabilizers. One can lift the two endpoints
and subdivisions successively with adjacent distances realized by
the finite action, then pass to a limit on a dense set and extend
by continuity. In a sufficiently small neighborhood the lifted
distances of nonadjacent subdivision points equal the corresponding
arc lengths, by projection and the triangle inequality. Concatenate
on compact segments and choose one continuous lift, retaining the
same marking thereafter. In the other direction any path between
arbitrarily translated endpoints gives an upper bound on quotient
distance.

### Geodesic equation at internal walls

On the lift a minimizing segment is also minimizing in the marked
space. The curve is locally Lipschitz in vector space coordinates.
Adjoin the logarithmic radial factor. With $F$ the volume, the
ambient metric $-\operatorname{Hess}\log F/2$ splits as the slice
metric and a positive constant times $(d\log F)^2$, by homogeneity.
The constant-radius lift therefore minimizes energy locally in the
open cone.

Almost everywhere its velocity is tangent to the common faces of
all incident chambers. This follows by differentiating the linear
wall equations on their zero sets, using local finiteness. If $W$
is such a velocity, the trilinear forms of the incident cubics agree
on $(W,U,V)$ for arbitrary $U,V$. Indeed they agree on
$(P,U,V)$ all along the common face by the wall proposition, so
agree on its span. One can use a common local polyhedral subdivision.

Consequently the coordinate derivative in the position variable of
the energy density with velocity fixed at $W$ is unambiguous there.
The only possibly different terms use the third derivatives of
$F$ with two velocity slots. The local Lipschitz bound permits
differentiating the energy integral by dominated convergence against
smooth compactly supported variations. The weak Euler equation gives
a locally bounded derivative of the momentum. Inverting the locally
Lipschitz metric gives a $C^{1,1}$ path. Almost everywhere we obtain
exactly (1) of [the derivative proof](rates.md), using any incident
cubic. This argument covers intervals spent in a wall and does not
require finitely many crossings of the path.

In particular for every fixed movable divisor $D$ the function
$\log(S(t)D)$ is $C^1$ on the ray and has locally absolutely continuous
derivative. For a transform of a prime divisor its second derivative
is at most one almost everywhere by (2) of [the rate note](rates.md).
For the square-zero classes used below the same assertion
holds wherever they are nef in an incident model. The pointwise
Hodge argument at a common face uses the common gradient and the
almost everywhere tangent velocity.

## 2. Intrinsic heights

Use integral primitive nef generators for each chart, with no two
proportional. Choose an integral very ample class on each of the
finitely many original models. Let $\mathcal H$ consist of all their
translates. Its elements are big movable and can be represented on
each marked model by strict transforms of prime divisors. Let
$\mathcal L$ and $\mathcal Q$ consist of the translates of the following
finite lists in the original charts.

* For $\mathcal L$ use the primitive square-zero generators.
* For $\mathcal Q$ use the primitive directions of $N^2$ in the
  dual integral lattice for sums $N$ of subsets of generators with
  $N^2\ne0$, $N^3=0$. Use the cubic of that chart.

The elements of $\mathcal L$ are movable on all models. The elements
of $\mathcal Q$ are nonnegative on effective divisors on all models,
by nef intersection and strict transform. At any moving point write

$$
 v=\log\min_{H\in\mathcal H} S(t)H,\qquad
 u=\max\left(\{v/2\}\cup\{-\log(S(t)L): L\in\mathcal L\}\right).
$$

These are invariant. All minima here, and the minimum of $qt$ over
$\mathcal Q$ when nonempty, are attained and locally finite by strict
positivity and lattice discreteness. On an incident model $tD^2\ge0$
for any movable $D$, by intersecting general members of moving
systems and taking limits. The identity

$$
 \langle dh_D,dh_E\rangle=\frac43
 \left(1-\frac{tDE}{(t^2D)(t^2E)}\right),
 \qquad h_D=\log(t^2D)
$$

shows that the height branches have uniformly bounded gradients.

On a reduced chart we can restrict to a finite list of branches for
$v$. Record all the nonnegative integers $D_iD_jH$ for each $H$ in
$\mathcal H$ on this model. Keep one representative of each of
the finitely many componentwise minimal lists by Dickson's lemma.
Every other list dominates a retained list. Since the coefficients
of $t$ are nonnegative, the minimum value is unchanged. In particular
one can choose a minimizing $H$ bounded in reduced coordinates,
even at a tie. This fact controls transverse terms in the metric.

## 3. Dominant scales and separation

At each point choose a chart up to the group, and write
$t=\sum x_iD_i$ there, $x_1\ge x_2\ge\dots\ge0$ after reordering.
Let $N_j=\sum_{i\le j}D_i$ and $k$ be the first index with $N_k^3>0$.
There is no bounded case $k=1$ on a late tail by the distance upper
bound below. As in the proof of Theorem 3 in the earlier draft, set

| Case | Condition | $(y_1,y_2,y_3)$ |
|---|---|---|
| I | $D_1^2\ne0$ | $(x_1,x_1,x_k)$ |
| II | $D_1^2=0$, $k>2$ | $(x_1,x_2,x_k)$ |
| III | $D_1^2=0$, $k=2$ | $(x_1,x_2,x_2)$ |

The product of these three numbers is bounded above and below by
positive constants. Indeed the leading triple of the cubic is
positive and bounds the remaining terms up to constants. See also
[the prefix proof](../d14/ranks.md). Write $(X,Y,Z)$ for their
logarithms. The following estimates are uniform over the charts,
orderings and representations in the finite system.

$$
 v=-Z+O(1),\qquad u=X+O(1),\qquad
 2u-v=X-Y+O(1),\qquad 2v-u=Y-Z+O(1).
 \tag{1}
$$

For $v$ use the local very ample class for the upper bound. Any
$H\in\mathcal H$ pairs by a positive integer with the leading pair,
since $H$ is big. For $u$ in II or III the generator $L=D_1$ has
$t^2L\asymp x_2 x_k$. Any distinct $L'\in\mathcal L$ satisfies
$t^2L'\ge x_1 x_k$ up to a uniform constant. Indeed
$D_1 L' N_k>0$. To check this even for a movable transform, write
$N_k$ as ample plus effective. The effective part contributes
nonnegatively by movability of $L'$ and nefness of $D_1$.
For the ample part use Hodge index. Two nonzero future causal
vectors have strictly positive pairing unless proportional and null.
The primitives are distinct. The intersection with $N_k$ is then
a positive integer. In I the same argument works for all $L'$,
since $D_1^2\ne0$. These observations prove (1).

Whenever $2u-v$ is sufficiently large, $L=D_1$ is the unique active
generator and is **fixed on each connected such interval on the
marked lift**. This follows from local finiteness and continuity.
There is a parallel separation at the other end. For large $2v-u$
we are in I or II and take $q$ the primitive direction of $N_{k-1}^2$.
All nonzero products of pairs in this prefix are on that ray by
Hodge index as in the stabilization proof of Theorem 9, and $qt\asymp x_k$. Put $J=D_1$ in I and
$J=D_1+D_2$ in II. Its square is nonzero on the same ray. If
$q'\in\mathcal Q$ satisfies $q'J=0$, then $q'=q$. Indeed a multiple
of $J$ defines a map to a surface, and a nonzero functional
nonnegative on effective divisors annihilating the base polarization
is proportional to the general fiber. To see this, every rational
divisor of positive degree on the generic curve has an effective
multiple after adding a pullback. Apply this to small ample
perturbations of both signs of a divisor of degree zero. This also
proves the assertion for a genus-one fibration without a section.
Thus any other $q'$ has $q'J\ge1$, whence $q't\ge y_2$.
The selected $q$ is the unique minimizer and so stays fixed on
each connected interval with sufficiently large gap.

## 4. Convergence of the direction

Here are the details that permit the earlier angular argument with
invariant heights. Define $p=(u,v)$ and
$R=\|p\|_*=(u^2-uv+v^2)^{1/2}$. The upper distance estimate of
Theorem 3 of the earlier draft gives $s\le R+C$ on our minimizing
tail. In fact reduce the late point to a fixed chart, use the
logarithmic interpolation there from a fixed chart center, and
connect that center to a fixed lift of the initial point. There
are only finitely many centers. Paths in the nef and big closure
of a model can be displaced by an arbitrarily small ample class
on that model and normalized. This proves the quotient upper bound.
The same comparison bounds the $k=1$ part. Recall that for a
finite list of monomials the interpolation estimate uses
$\sqrt{(X^2+Y^2+Z^2)/2}+O(1)$, equal to $R+O(1)$ by (1).

If $2u-v$ is large, $t=aL+U$ on a reduced chart,
$a=x_1$, $\|U\|_0=O(x_2)$ in an ambient norm. For a bounded active
$H$ chosen in Step 2,

$$
 3a t^2L=1-U^3,\quad U^3=O(x_2^2 x_k),\quad
 t^2H=2aLUH+O(x_2^2),\qquad LUH\asymp x_2 .
$$

The last bound uses the leading pair and bigness.
Consequently the Gram matrix of $du,dv$ on these branches has
first diagonal $4/3$, second diagonal $4/3-O(e^{u-2v})$ and
mixed term $2/3+O(e^{v-2u})$. The two diagonal entries are always
at most $4/3$. When the first gap is bounded the mixed estimate
is simply boundedness. The branch $u=v/2$ has
$R=\sqrt3\,v/2$. At ties the active derivatives along the ray
agree almost everywhere.

The dual matrix for $\|\cdot\|_*$ is
$\tfrac13\left(\begin{smallmatrix}4&2\\2&4\end{smallmatrix}\right)$.
Contracting with the partials $(2u-v,2v-u)/(2R)$ yields
$R'\le1+C/s$ almost everywhere. For the mixed error use boundedness
of $(2u-v)e^{v-2u}$, and for the diagonal terms use their signs.
It follows that $s-O(1)\le R\le s+O(\log s)$. For the angle
$\theta$ in the coordinates $(\sqrt3\,u/2,v-u/2)$, the limit set
lies in $[0,\pi/3]$. On any closed subinterval of its interior
both gaps are linear or larger, and

$$
 R'^2+R^2\theta'^2\le1+C e^{-cs}.
$$

On $[T,2T]$ the nonnegative function $1+C'/s-R'$ has integral
$O(\log T)$. The displayed inequality and Cauchy–Schwarz give
angular variation $O(\sqrt{\log T/T})$ on the indicated subinterval.
Summing over dyadic intervals precludes repeated crossings. Thus
$p(s)/s\to(\alpha,\beta)$ with the stated constraints. The preceding
separation therefore fixes $L$ if $2\alpha>\beta$, and $q$ if
$2\beta>\alpha$.

## 5. Changing charts without losing the charges

From this point on only a finite number of reduced charts are needed
**with the stabilized charges identified**. Indeed in any original
chart the selected $L$, $q$, or pair comes from a finite list.
For each possibility in the orbit of the stabilized data choose
one group element aligning it with the marked data. This leaves
a finite family of charts in the same marked vector space.
We may move either endpoint of a comparison to such a chart,
since distance is measured in the quotient. This assertion about
representatives need not confine the trajectory of the marked lift
to finitely many chambers.

If $q$ is fixed put $m=\min_{H\in\mathcal H}qH>0$ and replace $v$
by $\bar v=v-\log m$. In each aligned chart choose a local ample
$H_i$ scaled so $qH_i=1$. Write $t=A+B$ as in (3) of the
[rate note](rates.md). Since $A^2$ is a multiple of $q$,

$$
 \log(t^2H_i)=\bar v+O(e^{u-2v}),\qquad
 qt=\tfrac13 e^{-\bar v}(1+O(e^{u-2v})).
 \tag{2}
$$

For the first estimate the minimum defining $v$ is at least $m$
times the coefficient of $q$ in $A^2$ by nefness of $A,B$ in the
local model and effectivity of the test divisor. Use a fixed class
attaining $m$ for the reverse bound, with mixed terms
$O(e^{u-v})$ in the finite chart system. The second estimate uses
$t^3=3A^2B+O(e^{u-2v})$ and $qA=0$.

The [endpoint comparisons](comparison.md) now give the needed
exponential accuracy. When both gaps grow linearly they give
$(u,\bar v)=s(\alpha,\beta)+p_0+O(e^{-cs})$. On the two edges
they give respectively $u=2s/\sqrt3+c_0+O(e^{-cs})$ if
$\alpha=2\beta$, and $\bar v=2s/\sqrt3+c_0+O(e^{-cs})$ if
$\beta=2\alpha$. Thus in every case where $q$ was fixed the
mass expansion follows from (2). The divisor expansion holds
whenever $L$ was fixed.

## 6. Instantaneous rates and the critical edge

Use [the rate proof](rates.md). Its semiconcavity estimate holds
for $v$ since all active $H$ have prime representatives and the
wall argument of Step 1 applies. Thus any active $H$ has
$(\log(t^2H))'=\beta+O(e^{-cs})$ when $q$ is fixed. Choose a
bounded active representative in the reduced coordinates. Estimate
(4) of the rate proof is pointwise and applies with this $H$ since
$tH^2\ge0$. This yields the asserted derivative of $\log(qt)$
on the original lift. For a stabilized $L$ use the local nef models
of Steps 2–3. The function $\log(S(t)L)$ is a single marked branch
and the same second derivative inequality applies.

When $\alpha=2\beta$, relation (5) of the rate proof holds in the
adapted nef model at each point. The unit-gradient calculation and
transverse Hessian bound hold there. Since $r'$ is locally absolutely
continuous across walls, the same integral argument gives $r'=1$
on a tail. The resulting formula for $t$ is in the marked vector
space. Choose an adapted nef model at the start of this tail.
Positive combinations of its $t(s_0)$ and $L$ stay nef there.
Consequently the whole remaining ray has that model and the fixed
charge $LH$ of the rate proof works.

This concludes the theorem. A generator of numerical dimension one
or two used in the argument is rational effective and nef in its
adapted model. By log abundance and adjunction its general fiber
is a K3 or abelian surface, respectively a genus-one curve. This
explains the geometric representatives in the statement without
adding a claim about BPS multiplicities or stability.
