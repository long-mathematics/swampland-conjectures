# Passing sharp complexity through compact limits

This lemma is used to handle the ends of [real period arcs](README.md)
without imposing regularity of differential equations at a puncture.
The approximating sets need no common parameterization. The key
point is to recover the projection of a difference of compact sets
**exactly**, including the nonclosed part.

We use [Binyamini, Novikov and Zak (BNZ), Definitions 1.6 and 1.9,
Lemma 1.21 and Theorem 1.16](https://arxiv.org/abs/2209.10972v2).
Allow real parameters. In estimates below, bounded format and
polynomial degree mean format $O_F(1)$ and degree
$\operatorname{poly}_F(D+1)$, with $F$ the input format and $D$
the sum of the input degrees. No estimate on coefficient heights
is intended.

## Transfer lemma

Let $\mathcal S$ be a sharply o-minimal expansion of the reals.
Let $\mathcal R$ be any o-minimal expansion of the reals. It need
not expand $\mathcal S$. Work in closed cubes $I^n=[-1,1]^n$.

Call a compact $\mathcal R$-definable $K\subset I^n$ **approximable
at $(F,D)$** if it is a Hausdorff limit of compact
$\mathcal S$-definable subsets of $I^n$ of format at most $F$ and
degree at most $D$. Include the empty set at bounded cost, using
an isolated empty set in the space of compacts.

**Claim.** The real field expanded by any collection of these
compact sets is sharply o-minimal. A single resulting sharp
filtration assigns each of the given sets bounded format and
polynomial degree in terms of its approximation bounds.

In particular the target structure needs only ordinary o-minimality.
The approximants must have a uniform bound, including when
exhausting an open domain. Arbitrary sequences of polynomials of
growing degree would not suffice.

## 1. Compact operations

Each of the following preserves approximability at bounded format
and polynomial degree. All limits taken in the argument are
$\mathcal R$-definable. For an additional Hausdorff limit of
approximable sets with uniform bounds and definable limit, choose
one approximant within $1/j$ of the $j$th set. The diagonal sequence
has the same bounds.

* Finite binary unions, Cartesian products and coordinate projections
  of compact sets commute with Hausdorff limits. The same holds for
  continuous semialgebraic maps of fixed complexity on compact cubes.
* For $K\cap L$, approximate $K,L$ by $K_j,L_j$ within $\delta_j$
  with $\delta_j\downarrow0$. Use the points of $K_j$ within
  $2\delta_j$ of $L_j$. Every common point is approximated, and all
  subsequential limits belong to both sets.
* For any fixed $\epsilon>0$ the closed cut
  $K[\epsilon,L]=\{x\in K:\operatorname{dist}(x,L)\ge\epsilon\}$
  is approximated by $K_j[\epsilon-2\delta_j,L_j]$ for $j$ large.
  The relaxed inequality keeps all limits on the threshold, and
  every subsequential limit satisfies the original inequality.
  If $L$ is empty use the entire $K$. The cost is independent of
  $\epsilon$.
* In particular $\overline{K\setminus L}$ is approximable by taking
  the increasing limit of the closed cuts as $\epsilon\downarrow0$.
  More generally the closure of an increasing union of uniformly
  approximable compact sets and the intersection of a decreasing
  sequence of such sets inherit the bounds when the result is
  definable. This follows by compactness and diagonal selection.

All operations on approximants above have first-order formulas of
bounded size in the two inputs, using polynomial distance tests.
For example, a lower bound on distance excludes an existentially
quantified point in the other set. Thus the sharp axioms on the
source give the asserted complexity. Compactness turns the pointwise
approximation and subsequential limit checks into Hausdorff
convergence, also when the answer is empty.

## 2. A projection with a strict inequality

Suppose $K,L\subset I^{n+1}$ are approximable. Let $\pi$ drop the
last coordinate. Put

$$
 Y=\pi(K\setminus L),\qquad
 C=\overline{Y}=\pi(\overline{K\setminus L}),\qquad
 Y_j=\pi(K[1/j,L]),\quad j\ge1 .
$$

The $Y_j$ are compact and increase to $Y$. Set

$$
 Z=\bigcap_{j\ge1}\overline{C\setminus Y_j}.
$$

Here and below the sequence notation is only for the limit.
The same intersection results from all positive real thresholds,
so $Z$ is $\mathcal R$-definable. By §1, $C$ and $Z$ are compact
and approximable at bounded format and polynomial degree.
Also $C\setminus Z\subset Y$ since every missing point belongs
to every $C\setminus Y_j$.

**Dimension drop.** If $C\ne\varnothing$, then $\dim Z<\dim C$.
For $L\ne\varnothing$ use the definable function on $C$

$$
 b(y)=\max\{\operatorname{dist}(x,L):x\in K,\ \pi x=y\}.
$$

Each fibre is nonempty compact since $\pi K$ is compact. The
function is positive precisely on $Y$. At each point of $Y$ where
$b$ is continuous relative to $C$, a relative neighborhood lies in
some $Y_j$. Thus $Z$ is contained in the union of $C\setminus Y$
and the relative discontinuity locus of $b$. Both have dimension
less than $\dim C$ by ordinary o-minimal cell decomposition and
the frontier theorem. For the discontinuity assertion, take
top-dimensional continuity cells and remove the closures of the
other cells at their frontiers. If $L$ is empty, $Y=C$ and $Z$
is empty directly.

We have the exact identity

$$
 Y=(C\setminus Z)\ \cup\
 \pi\big((K\cap\pi^{-1}Z)\setminus L\big). \tag{1}
$$

The second projection has closure inside $Z$ since $Z$ is closed.
Apply (1) again with $K$ replaced by $K\cap(Z\times I)$. By the
dimension drop we obtain $Y$ as a union of at most $n+1$ differences
of approximable compact sets. Each step uses a bounded list of
the operations in §1. Iterating at most $n+1$ times still has
bounded format and polynomial degree since $n\le F$.

Simply approximating the projection by compact subsets recovers
only its closure in the limit. For instance, the projection of
$\{(x,t):0\le x\le1,\ t=x,\ t>0\}$ is $(0,1]$. Adding the origin
as an extra isolated witness in another fibre can also produce a
point in $Y$ where there is no locally uniform positive threshold.
The recursion keeps all points of $Z$ for further testing. It
never assumes that the discarded part of $C$ is exactly $Z$.

## 3. Verification of the filtration

Use the presharp filtration generated as in BNZ Lemma 1.21 from
the named compact sets at their approximation costs, increasing
the format to at least the ambient dimension and at least one.
Include the polynomial zero sets with their required costs.
Only the one-dimensional component axiom (P1) remains to be shown.

Compactify each real coordinate by the semialgebraic homeomorphism

$$
 \kappa(x)=x/(1+\sqrt{1+x^2}),\qquad
 \kappa^{-1}(t)=2t/(1-t^2),\quad -1<t<1 .
$$

We claim by induction that after this change every set of presharp
cost $(F,D)$ is a union of $O_F(1)$ differences of approximable
compact sets with the asserted bounds. Images of compact generators
are handled by §1. Polynomial equations are treated by substituting
the inverse, clearing denominators and deleting the cube boundary.
The cleared degree is at most $2n\deg P$ in $n$ variables. All
closed semialgebraic tests here are their own approximants.

Binary union, intersection, complement relative to the open cube
and products with an open interval reduce by Boolean algebra to
differences of compact sets. For instance the complement of
$K\setminus L$ in the closed cube is $(I^n\setminus K)\cup L$.
Normalize finite Boolean formulas by distributing them. The number
of terms may grow as a function of format. It is independent of
degree because **each internal operation in the presharp tree
raises format by one** and each node has arity at most two.
For projection, distribute over the union and apply §2. Products
and projections commute with the coordinatewise compactification.

In dimension one each approximating compact set has at most
$\operatorname{poly}_F(D+1)$ components. A Hausdorff limit of
unions of at most $M$ compact intervals has at most $M$ components,
by taking a common subsequence of endpoints, with points allowed
as intervals. Boolean operations on the bounded list can only cut
at the endpoints. This proves (P1). Ordinary o-minimality was
available because all named sets belonged to $\mathcal R$.

Finally BNZ Theorem 1.16 changes the presharp filtration to a sharp
one with the claimed reduction of format and degree. This last
step allows arbitrary finite unions at fixed format and total
degree, which we will use for many different flux labels.

## 4. Application to Pfaffian functions on open intervals

Consider real analytic chains on open intervals with

$$
 f_i'=P_i(t,f_1,\ldots,f_i),\qquad i=1,\ldots,k .
$$

Suppose the graphs are definable in a common ordinary o-minimal
structure. For our application that structure can be
$\mathbb R_{\mathrm{an},\exp}$ by the period map on the finitely
many marking sectors. At fixed chain length the graphs admit a
common sharp filtration with bounded format and degree polynomial
in $1+\sum_i\deg P_i$.

Indeed restrict first to compact subintervals inside each domain.
These are restricted Pfaffian chains. After affine rescaling the
same format and degree bounds work independently of the subinterval.
Here we use the restricted Pfaffian complexity theorem in the
form stated in [BNZ §1.5.3](https://arxiv.org/abs/2209.10972v2),
including the polynomial degrees of the chain equations in the
degree, and the reduction of that filtration to a sharp one.
See also [Binyamini and Vorobjov, Theorem 1](https://arxiv.org/abs/2004.06411v2).
Coordinate compactification costs only a fixed semialgebraic map.
The compactified **closure** of the graph over the open interval
is the Hausdorff limit of these compact graphs under exhaustion.
The transfer lemma applies to these closures simultaneously.
Restrict back to the original open interval and finite output
coordinates. Continuity on the interval gives exactly the original
graph. No analytic extension across either endpoint is required.

The proof also works for exhaustion of open boxes by compact
subboxes under the corresponding multivariable assumptions. It
makes no assertion that arbitrary real analytic graphs have the
required uniform approximation bounds.

This is a research argument pending independent review. In
particular the statement concerns the existence of a sharp
filtration. It gives neither an algorithm for taking definable
limits nor bounds for the precision of real parameters.

## 5. The open-box consequence and its precise scope

Take the real field generated by real analytic Pfaffian chains on
arbitrary open boxes, with polynomial differential equations and
no requirement of analytic continuation to the boundary. The
argument of §4 proposes a sharp filtration for this structure,
with bounded format for bounded dimension and chain length, and
polynomial degree in the differential and output polynomial
degrees. This consequence deserves independent checking in its
own right.

Here are details of the ordinary o-minimality input and the
choice of language.

1. The structure is o-minimal by the
   [Pfaffian closure theorem of Speissegger](https://arxiv.org/abs/math/9710220).
   Induct on chain entries. With earlier entries in the closure,
   the graph of the next one on the box is a closed leaf relative
   to the open cylinder, for the equation
   $dy-\sum P_i(x,y)\,dx_i=0$ with earlier entries substituted.
   It has the Rolle property. Along any path with endpoints on
   the graph subtract the solution evaluated at the base path.
   The difference $u$ satisfies $u'-a(t)u$ equal to the pullback
   of the form, with $a$ continuous by divided differences. An
   integrating factor and Rolle's theorem give a zero.
2. Take as generators the compactified closures of all these
   graphs. They are definable in the box structure by ordinary
   closure. Conversely restricting the closures to the interior
   of each domain recovers the graphs. Thus these generate
   exactly the structure in question. Exhaustion, rescaling
   compact subboxes and the diagonal argument apply to any fixed
   number of variables. Bounded rescalings of the values on each
   compact box may use different real constants at each stage.
   This changes neither chain length nor the polynomial degree
   bound. All the generators are assigned costs simultaneously.
3. This conclusion pertains to polynomial triangular differential
   systems on boxes. Speissegger's much larger iterative closure
   allows arbitrary definable coefficients. It is used here for
   ordinary o-minimality only. The argument gives no sharp
   filtration for arbitrary Rolle leaves or for arbitrary
   analytic coefficients. In particular a holomorphic differential
   equation on a complex region need not be a triangular real
   Pfaffian chain in the two real variables.

For comparison, [Binyamini, Carmon and Novikov, Theorem A](https://arxiv.org/abs/2609.20668v1)
treat restricted elementary functions with unrestricted real
exponential and give further preparation and term information.
The present method only changes the filtration. It does not
provide preparation or an effective representation by terms.

## 6. Checks and proof boundary

[Projection.lean](Projection.lean) checks (1), the existence and
threshold properties of the fibre maximum when $L$ is nonempty,
the inclusion in the frontier and relative discontinuity sets,
and finite expansion assuming a decreasing rank.
[Cuts.lean](Cuts.lean) checks the uniform margin on a compactum,
the relaxed-level approximation with error $2\delta$, the
distance estimate on moving nonempty sets and the expression
of an intersection as a zero superlevel set. Its two-sided
distance test also handles empty level sets.

These files were checked in Lean 4.36.0 with Mathlib. Neither
formalizes o-minimal dimension theory, the BNZ theorem, restricted
Pfaffian estimates or the entire transfer proof. The use of a
common source filtration and its uniformity in the differential
degrees are important to audit. An estimate with arbitrary
dependence on the individual differential equation would not
give the polynomial flux bounds in the main note.
