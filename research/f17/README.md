# F17 · When can rank-two attractors accumulate?

**Conditional classification.** In an effective odd weight at least
three, the dimension of the orbit of the top line gives a test. Except
for the everywhere rank-two case, the possibilities outside
positive-dimensional strict special subvarieties are as follows.

* If the orbit dimension differs from the dimension of the base, there
  are only finitely many rank-two points.
* If the dimensions agree, there are either none or an analytically
  dense set of rank-two points. **One such point suffices for density.**
  In the dense case every rank-two plane is CM.

Here and throughout, the test is for the set after the stated
exclusion. In particular, **there are only finitely many non-CM
rank-two points after the exclusion**, with no level restriction.
The proof assumes one finiteness statement below. It does not give
an algorithm to find the first point or a numerical bound.

## Setup

Let $S$ be a smooth connected complex quasi-projective variety of
dimension $q>0$, with a polarized integral variation $V$ of effective
odd weight $w\ge3$ and $h^{w,0}=1$. Let $G$ be the generic
Mumford–Tate group, $D$ the connected period domain of this datum
and $\check D$ its complex flag orbit. We work with flat markings,
continuing along paths when two flags are compared. Put

$$
 \ell_s=V_s^{w,0},\qquad
 R=\{s:\ell_s\oplus\bar\ell_s\text{ is defined over }\mathbb Q\}.
$$

Let $E$ be the union of all positive-dimensional strict special
subvarieties, in the sense of
[Baldi, Klingler and Ullmo, §4](https://arxiv.org/abs/2107.08838v4).
Write $A=R\setminus E$. CM here concerns the rational plane at the
point. The complement need not be CM. Our standing assumption is
$R\ne S$. If $R=S$, the complement of the countable union $E$ is
dense and uncountable by Baire. A zero-dimensional connected base
gives a finite answer in all cases.

Let $\pi:D\to\mathbb P(V_{\mathbb C})$ remember the top line. The
dimension used in the test is

$$
 m=\dim_{\mathbb C}G_{\mathbb C}\cdot\ell
   =\operatorname{rank}d\pi
   =\sum_{j=1}^{w}a_j,\qquad
 a_j=\dim_{\mathbb C}\mathfrak g^{-j,j} v,\quad 0\ne v\in\ell,
$$

where $\mathfrak g=\operatorname{Lie}(G_{\mathbb C})$ is graded at
any flag of $D$. The equality follows by differentiating the orbit
map. The displayed images lie in distinct Hodge summands, and the
ranks are constant by homogeneity. Thus $m$ is intrinsic to the
generic Hodge datum. The actual variation may have smaller rank or
ramification.

## The only conjectural input

For each irreducible closed $Z\subset S$ let $d(Z)$ be the complex
dimension of the flag orbit of its generic Mumford–Tate group. Put
$e(Z)=d(Z)-\dim Z$. Assume the following.

> **(O)** There are only finitely many irreducible closed $Z$ with
> $e(Z)<e(Y)$ for every irreducible closed $Y$ strictly containing $Z$.

For geometric variations in the sense of
[Goel, Theorem 1.1(2), v3](https://hexagonmath.org/2612.05291v3),
this is the case $X=S$ of the asserted bound for $e$-optima. It is
enough to assume finiteness for this base. We have not certified that
external proof. No degree bound for Galois orbits, comparison over a
number field or level hypothesis enters this deduction.

Every such optimum is special. An enlargement keeping the generic
group would decrease $e$. Consequently

$$
 \Xi=\bigcup_{e(Z)<e(S)} Z
$$

is a **finite union of proper special subvarieties** under (O).
Indeed, among the irreducible enlargements of each $Z$ in this union,
minimize the integer $e$, then maximize the dimension. This gives a
proper optimum still in the union. In particular $\Xi\setminus E$
is finite.

## 1. Two independent dimension bounds

Neither bound uses (O). Fix $s\in A$ and set $d_s=d(\{s\})$. Let
$P_s$ be its rational plane. The orthogonal projector onto $P_s$ is
a rational Hodge endomorphism. Its local Hodge locus through $s$ is
isolated. Here are the details.

* If it were a generic tensor, it would remain Hodge on the universal
  cover. On the top line its eigenvalue belongs to $\{0,1\}$ and equals
  $1$ at the initial point. Hence the whole base would be rank two.
* A positive-dimensional Hodge germ of a nongeneric rational tensor
  through $s$ puts $s$ in $E$. Clear denominators and apply
  [Cattani, Deligne and Kaplan, Theorem 1.1](https://doi.org/10.1090/S0894-0347-1995-1273413-2)
  to the tensor construction of weight zero. A component carrying the
  tensor gives a positive-dimensional algebraic locus. Its special
  closure is proper since the tensor is nongeneric. The same reasoning
  applies to finite tuples.

**Horizontal bound.** We have $q\le a_1$. On the horizontal tangent
bundle of $D$ the differential of $\pi$ has rank $a_1$. Choose $a_1$
local coordinates on the target, after a linear coordinate change,
whose differentials are injective together on that image near the
flag. For a local lift $f$ of the period map, fix these coordinates
of $\pi f$ at their values at $s$. If $q>a_1$, the resulting analytic
germ contains a nonconstant analytic curve through $s$. Horizontality
forces the derivative of the whole top line to vanish along the curve.
The line is constant there, so the projector is Hodge throughout,
a contradiction. This argument does not require $df_s$ to be injective.

**Orbit bound.** The point group preserves $P_s$. Motion of the top
line in its flag orbit can therefore have only grade $-w$. It follows
by taking tangent spaces that

$$
 d(S)-d_s\ \ge\ \sum_{j=1}^{w-1}a_j\ \ge\ a_1\ \ge\ q. \tag{1}
$$

If $a_w>0$, choose $X$ of grade $-w$ with $Xv=\bar v$, and $Y$
of grade $-1$ with $Yv\ne0$. Then
$[\bar Y,X]v=\overline{Yv}\ne0$. Thus $a_{w-1}>0$. Since $w\ge3$,
this is an additional term in (1). We obtain

$$
 m\ne q,\ s\in A\quad\Longrightarrow\quad d(S)-d_s>q.
$$

All these points lie in $\Xi\setminus E$, proving finiteness under
(O). If $m<q$ the horizontal bound already gives emptiness. If
$m=q$ and $A\ne\varnothing$, then $a_1=q$ and all higher $a_j$
vanish. In particular the Lie algebra of the generic group has no
grade $-w$ since only the top line can be its source. At any rank-two
point its subgroup acting on the plane has no grade $\pm w$. The
Mumford–Tate group of the plane is the image of the point group,
so its entire Lie algebra preserves the two complex lines. Its
connected group is a torus. This proves the assertion about CM.

## 2. Why one point gives density when $m=q$

Fix $s\in A$ and assume $m=q$. Near $s$ the map $\pi f$ into the
smooth complex line orbit has an isolated fibre at $\ell_s$ by the
projector argument. It has generic rank $q$. For example, a
holomorphic map between equidimensional complex manifolds with an
isolated point of a fibre is finite as a germ there, so its Jacobian
is generically nonsingular. Equivalently one can shrink a closed
coordinate ball around $s$ until the boundary avoids $\ell_s$.
Nearby fibres inside this ball are compact analytic sets in its
interior and hence finite. A generic point of maximal differential
rank in the ball must then have rank $q$.

The full-rank locus of the top-line map is thus analytically open
and dense on the connected base. Changes of marking preserve this
rank. By (O) we may intersect it with $S\setminus\Xi$ and still have
an open dense set. Choose any $x$ in that set. Continue a marking from
$s$ to $x$. Take $g_0\in G(\mathbb R)^+$ carrying $f(s)$ to $f(x)$,
where the superscript denotes the identity component. In arbitrarily
small neighborhoods of $g_0$ there are $g\in G(\mathbb Q)$ in this
component. This is the rational approximation step used in
[Khelifa and Urbanik, §4.2, p. 14](https://arxiv.org/abs/2303.16179v2).
Indeed a connected reductive group over $\mathbb Q$ is unirational.
A dominant rational parametrization has a real submersion point
and rational points approximate it, so the closure of the rational
subgroup contains an open set and hence the identity component.

The inverse function theorem for the top-line map near $x$ now gives
points $t$ approaching $x$ with

$$
 \pi f(t)=g\ell_s,\qquad t\notin\Xi.
$$

Since $g$ is rational and real, the extreme plane at $t$ is $gP_s$.
This gives rank two. The next step matters because $E$ can itself
be dense.

### Excluding every positive-dimensional special subvariety

The point group at $t$ preserves the plane and has no grade $-w$.
Its complex flag orbit through $f(t)$ therefore fixes the top line.
Here we use connectedness of the complex group and the vanishing
of the differential of its line orbit. Since $t\notin\Xi$,

$$
 d_t\ge d(S)-q.
$$

The fibre of the line map on $\check D$ is smooth of dimension
$d(S)-q$, by homogeneity. Thus the flag orbit of the point group
agrees **locally** with this fibre at $f(t)$.

Suppose a positive-dimensional proper special $Z$ contains $t$.
Choose a local branch of $Z$ there. Its generic tensors stay Hodge
up to $t$ by closedness in a flat marking. Thus the point group is
contained in the generic group of this branch, and the latter's
flag orbit $\check D_Z$ through $f(t)$ has dimension $d(Z)$.
One can see constancy of this flag type by continuing the Hodge
circle to $t$ inside the generic group. Its weights on the Lie
algebra are locally constant. Equivalently use the closed flag
orbit containing the flags on the branch. As $t\notin\Xi$,

$$
 d(Z)\ge d(S)-q+\dim Z>d(S)-q. \tag{2}
$$

Translate back by $g^{-1}$. The orbit $g^{-1}\check D_Z$ contains
an open piece of the top-line fibre over $\ell_s$ at $g^{-1}f(t)$.
It contains $f(s)$ as well. To see this, take a small connected
coordinate slice of that fibre through $f(s)$. For $g$ sufficiently
close to $g_0$ this slice contains $g^{-1}f(t)$. The translated
orbit is closed analytic in the flag variety, so containing an
open piece forces it to contain the whole slice. Closedness here
follows because the flag stabilizer in the complex group is the
parabolic of the Hodge cocharacter.

By (2) the translated orbit through $f(s)$ has codimension less than
$q$ in $\check D$. Its local preimage through $s$ has positive
dimension by the analytic dimension theorem, including at a
ramification point. A nongeneric rational tensor defining $Z$,
translated by $g^{-1}$, is Hodge on this preimage. Indeed the
weight-zero tensor belongs to the zeroth filtration step on the
entire translated complex orbit, which suffices on real Hodge
structures by rationality. It is still nongeneric since $g$ belongs
to the generic rational group. This contradicts $s\notin E$ by
the Hodge-locus argument in §1.

Consequently the points $t$ belong to $A$. They approximate each
$x$ in an open dense set, proving analytic density on $S$. For
this direction it suffices to assume that $\Xi$ is contained in a proper closed analytic
subset. Without any control on $\Xi$, the same inverse function
argument still proves density of $R$, with no exclusion.

## 3. Checks and limits

* **Full symplectic monodromy.** For weight three with Hodge numbers
  $(1,h,h,1)$ and full symplectic monodromy, $a_1=a_2=h$ and
  $a_3=1$, since the symplectic group is transitive on projective
  lines. If $A$ is nonempty then $q\le h$. The drop is at least
  $2h$, hence strict. This recovers conditional finiteness for the
  fourteen hypergeometric curves of the [counting paper](../../papers/rank-two-attractors-v2.tex).
* **Weight three in general.** If $A$ is infinite under (O), then
  $\mathfrak g^{-2,2}=\mathfrak g^{-3,3}=0$. For grade $-2$, its
  action from $(2,1)$ to $(0,3)$ is dual, up to sign, to the
  zero action from $(3,0)$ to $(1,2)$ by the polarization. Thus
  every generic adjoint grade has absolute value at most one.
  A single nonzero higher grade suffices for finiteness even with
  additional level-one factors.
* **Symmetric cube.** For the symmetric cube of the elliptic
  variation over $Y(3)$ the line orbit is the twisted cubic,
  $m=q=1$ and $E$ is empty. The CM points are exactly the
  rank-two points and are dense, as in Proposition 4 of the
  counting paper. Ramifying a finite cover over a CM point
  preserves this conclusion.
* **Dummy parameters.** Pulling this example back to a product with
  a positive-dimensional variety gives $m<q$. Every CM fibre now
  belongs to $E$. This tests why the dimension of the base, the
  exclusion and the isolated-fibre argument must be kept together.
* **Weight one.** The two terms $a_{w-1}$ and $a_1$ in the bracket
  argument would no longer be distinct positive grades. In rank
  two and weight one the whole family is automatically rank two.
  The classification here is for $w\ge3$.

The exact checks in [check_rank_two.py](../../check_rank_two.py)
reproduced the discriminant formula for 19,432 primitive CM forms.
These checks cover an example, leaving the general proof to review.

The [earlier level-three implication](../comparison.md) uses
Theorem 1.1(1) of the external announcement. The present argument
uses the second part instead. This is a conditional research note.
The deduction, in particular the transport past the union $E$, and
the external finiteness assertion await independent audit.
