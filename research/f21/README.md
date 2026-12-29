# F21 · Self-dual fluxes on products of elliptic curves

[Grimm and Monnee, Conjecture 2](https://arxiv.org/abs/2311.09295v3)
asks for sharp o-minimal definability of self-dual flux vacua with
polynomial degree in the tadpole bound and format controlled by
the number of moduli. We study both the locus of integral pairs
in the algebraic flat bundle and its projection to the base.
They can have quite different descriptions.

**Results of this note, pending independent review.**

* For a fixed tensor variation of **one** elliptic curve, including
  the full primitive fourth cohomology of its fourth power,
  the marked self-dual locus in algebraic de Rham coordinates
  has bounded sharp format and polynomial degree in the bound.
  This covers the [non-semialgebraic example at square two](../../papers/self-dual-semialgebraicity.tex).
  The result includes non-Hodge classes and all cusps.
* For **independently varying** elliptic curves, the projected
  self-dual locus on the product of $k$ Legendre bases has sharp
  format $O(k)$ and degree polynomial in the bound. The polynomial
  can depend on the variation. This includes the
  [four-factor example with a non-semialgebraic projection](../../papers/projected-flux.tex).
* In the original marked bundle of the four-factor example a
  necessary condition is sharp definability of a single real
  analytic $2\times2$ matrix on the complex Legendre base.
  In any sharp expansion that also supports the real arc estimates
  used here, that condition is sufficient. See the
  [comparison argument](comparison.md). We do not assume sharp
  structures can be combined freely.

These statements concern fixed tensor variations. The proofs
do not establish Conjecture 2 for all Calabi–Yau fourfolds.
There are no claims of effective coefficient heights or priority.

**Minimum shell.** The [global classification at square two](../f02/minimum.md)
puts all the marked solutions for four factors on the real axes.
The [real arc argument](arcs.md) therefore covers this shell
without the comparison condition that arises at square four.

## Setting and complexity convention

Let $X=\mathbb P^1\setminus\{0,1,\infty\}$, let
$E_z:y^2=u(u-1)(u-z)$ and let $V_i$ be $H^1(E_{z_i},\mathbb Q)$
on $X^k$. Use a fixed finite direct sum of tensor words in the
$V_i$ of even total degree with Tate twists to a common even
weight. We allow rational $\mathrm{SL}_2^k$-equivariant summands
and a fixed compatible integral lattice. Use a polarization $Q$
with positive Hodge metric. Write

$$
 S_L=\{(z,v): v\text{ integral},\ C_zv=v,\ Q(v,v)\le L\}.
$$

One may exclude zero, or impose a fixed square instead. For the
projected statement excluding zero keeps the problem nontrivial.
By Künneth, the integral primitive cohomology of a product with
the sum polarization in any even degree fits this convention.
For repeated factors the same variable acts on each occurrence.
The algebraic frame is the tensor frame of the de Rham bundles.

We use [BNZ, Definition 1.9](https://arxiv.org/abs/2209.10972v2)
with real parameters and a common sharp filtration. At fixed format
finite unions and intersections cost the sum of degrees.
Projections and complements do not raise format. Adding a variable
raises format by one. In particular polynomially many alternative
labels can be tested separately. All polynomial bounds below are
in $1+L$.

Two ingredients are used throughout.

1. [Long, Theorem 6 and its proof](https://hexagonmath.org/2612.02826v1)
   give polynomially many participating flat labels, with coordinates
   $O_V(1+L)$ on finitely many fixed flat sectors. We explain a
   [short alternative height proof](height.md). On $X^k$ use products
   of fixed simply connected semialgebraic sectors in each factor.
   The individual lifted period maps lie in finite unions of Siegel
   sets on these charts. Alternatively intersect these products with
   the finitely many sectors for the given tensor variation. Markings
   differ by constant matrices on finitely many connected overlap
   components by ordinary o-minimality. This transfers the bound
   to the product charts, even if labels participate only on a
   small part of each chart.
2. [Sharp complexity under compact limits](limits.md) lets us use
   real Pfaffian chains on **open** intervals with polynomial
   degree and bounded chain length, when all the graphs belong to
   a common ordinary o-minimal structure. The proof treats the
   projection of a difference of compact sets by induction on
   dimension. [Lean](Projection.lean) checks the metric and
   set-theoretic core. Our chains are definable on the chosen
   sectors in $\mathbb R_{\mathrm{an},\exp}$.

## 1. The rational stabilizer at one label

Fix a product chart, integral symplectic bases on it and a label
$v$. In these bases let $\tau_i$ be the period ratio in the upper
half-plane, and $\ell_i$ the corresponding complex line.
The weight-one Weil operator $J_i$ is real of determinant one,
squares to $-1$ and acts projectively as the half-turn centered at
$\tau_i$. We use one consistent convention in all factors, so
$J_i$ acts by $i$ on $\ell_i$. Thus the Weil operator on the
tensor space is the action of $J=(J_i)$. A Tate twist has no
effect on this operator.

Write $\mathfrak h$ for the Lie algebra of the stabilizer of $v$
in $\mathrm{SL}_2^k$. We work in the ambient direct sum of tensor
words. The system $Yv=0$ for $Y\in\mathfrak{sl}_2^k$ is rational
linear with entries bounded polynomially in $1+L$ after clearing
fixed denominators. All projections and graph maps of this space
used below have rational bases of polynomial height by minors.
The exponents can depend on the representation.

If the label occurs, $J$ preserves $\mathfrak h$ by conjugation.
Its projection $\mathfrak h_i$ in each coordinate is stable under
the Cartan involution $\operatorname{Ad}(J_i)$. In coordinates
carrying $\tau_i$ to $i\in\mathbb H$, the fixed line consists of
skew matrices, and the negative space consists of symmetric
traceless matrices. A stable subalgebra is zero, the compact
line, a split line, or all of $\mathfrak{sl}_2$. Indeed a
nonzero compact generator acts by rotation on the negative
plane, and that plane brackets onto the compact line.

The following constraints hold for all solutions of the same
label, relative to one chosen solution.

* **Zero or compact projection.** The coordinate $\tau_i$ is fixed.
  If two half-turns at different points occur in this coordinate,
  their quotient is a nontrivial hyperbolic translation with
  positive eigenvalues. To see why its logarithm belongs to the
  projection, form $g=J'J^{-1}$ in the whole product. Each
  coordinate is identity or conjugate to a positive diagonal
  matrix, as seen by moving the geodesic joining the two centers
  to the imaginary axis. The action on tensor words has positive
  eigenvalues. A vector fixed by $g$ is fixed by every $g^t$,
  using the same eigenspaces and positive real powers. Hence
  $\log g\in\mathfrak h$, incompatible with a nonzero hyperbolic
  component in a zero or compact projection.
* **Split line.** Choose an integral traceless generator $A_i$
  of polynomial height. Conjugation by $J_i$ acts as minus one
  on this line, since the compact line has no hyperbolic element.
  Equivalently $\tau_i$ lies on the geodesic whose endpoints are
  the two real eigenlines of $A_i$. In projective coordinates this
  is the relation $\ell_i=A_i\bar\ell_i$. In a basis diagonalizing
  $A_i$ it is just the imaginary axis. The [arc lemma](arcs.md)
  describes this relation and the full period matrix on it.
* **Full projections.** They break up into disjoint blocks. In each
  block there is a root coordinate $b$ and rational matrices $B_i$,
  $B_b=1$, of polynomial height such that the corresponding
  subalgebra consists of $(B_i Y B_i^{-1})_i$ with
  $Y\in\mathfrak{sl}_2$. This subalgebra, extended by zero
  outside the block, lies in $\mathfrak h$. The flag relations are

$$
 \ell_i=B_i\ell_b\ \ (\det B_i>0),\qquad
 \ell_i=B_i\bar\ell_b\ \ (\det B_i<0). \tag{1}
$$

Here are details of the block assertion. Project to the full
coordinates. In this image the radical projects to a solvable
ideal in each simple factor, so is zero. Each simple ideal maps
onto exactly the factors on which it is nonzero, isomorphically,
and two different ideals cannot map onto the same factor. The
derived algebra of $\mathfrak h$ projects onto this semisimple
image and is zero in the one-dimensional factors. This gives
the claimed independent blocks. The graph isomorphisms are
rational by the rational linear equations, or directly by
pairwise projection and testing for dimension three. Every
automorphism of split $\mathfrak{sl}_2$ is conjugation by a
projective matrix. Indeed the twisted two-dimensional representation
is isomorphic to the standard one over $\mathbb C$, so the
intertwining equations have a one-dimensional solution space.
Solving those rational linear equations gives rational invertible
$B_i$ of polynomial height. We use primitive integral representatives.

Conjugation by $J$ preserves each graph ideal, as its supports
in the product are fixed. Thus $J_i$ agrees with
$B_i J_b B_i^{-1}$ up to a central sign. Orientation on the upper
half-plane determines that sign as $\operatorname{sgn}(\det B_i)$,
giving (1). Conversely (1) implies the same relation on the $J_i$.

## 2. Projecting to the moduli

The [arc lemma](arcs.md) gives semialgebraic descriptions of the
split geodesics and all relations (1) on the fixed charts, with
degree polynomial in $1+L$. On the split geodesics it also gives
sharp descriptions of the actual entries of $J_i$. The zero
and compact projections are prescribed by constants.

For each full block replace $J_i$ by
$\operatorname{sgn}(\det B_i)I$ in the test $Jv=v$.
Indeed the removed tuple $(B_iJ_b B_i^{-1})_i$ belongs to the
connected diagonal group which fixes $v$ by the Lie algebra
calculation. It commutes with the remaining operators on the
other blocks and with all central signs. Thus the test after
replacement, together with (1) and the other coordinate constraints,
is **necessary and sufficient**. In particular we did not enlarge
the answer by allowing independent motion along different axes.
The residual tensor equation imposes every coupling between them.
It is polynomial in the remaining matrix entries.

The base uses $2k$ real coordinates, and at most $4k$ auxiliary
coordinates are needed for the remaining $J_i$. Each individual
arc condition has absolute bounded format by the fixed chain
length and dimension. Imposing it in this product adds $O(k)$
to format by cylinders and permutations, the latter implemented
by linear equations and projection. Polynomial equations in these
coordinates have format at most their ambient dimension. The
number of labels, arcs and equations is polynomial in $1+L$ for
each fixed representation and lattice. Unions over the labels
and charts and projection of the auxiliaries give format $O(k)$
and polynomial degree for the locus on the base.

## 3. The original bundle for a single elliptic curve

For $k=1$, a full projection means the whole $\mathrm{SL}_2$
fixes the label. In a tensor word of length $d$, such an invariant
transforms by $\det^{d/2}$ under $\mathrm{GL}_2$, by separating
a scalar and a determinant-one matrix. In particular the de Rham
coordinates of the marked class are algebraic in $z$ by the
Wronskian formula of the [arc lemma](arcs.md). The same argument
works for trivial words. Fixed coordinates give only isolated
points for the label. For a split line use the period matrix in
the arc lemma to convert all flat coordinates to the algebraic frame.
This is precisely the step missing from the
[earlier result in flat markings](../../F21-SHARP-FLUX.md).
Tensor products, inverses of nonsingular matrices and fixed algebraic
changes of frame are semialgebraic operations. This proves the full
marked result for one elliptic parameter.

The one-parameter conclusion pulls back along algebraic maps of
fixed complexity with the algebraic bundle identifications. For
an elliptic scheme in characteristic zero one may first take
finite étale level two and trivialize the quadratic twist relative
to Legendre. Indeed ordering the nonzero two-torsion points gives
the three roots normalized to $0,1,z$ on the quotient line with
origin at infinity. The double covers are then locally isomorphic
with ambiguity the deck involution, giving a finite étale torsor
of these isomorphisms. Projection back along the finite algebraic
map gives the asserted description with fixed-family constants.

This deals with the full primitive bundle for $E_z^4$. The case
of four independent elliptic variables has an additional issue
in its marked bundle. We give the exact requirement under the
specified filtration convention in [comparison.md](comparison.md).

## 4. Verification and boundaries

* [Symbolic checks](check.py) use Python 3 with SymPy. They check
  the Picard–Fuchs, Wronskian and Schwarzian identities, 48
  orientation cases, an irrational-endpoint axis, the matrix
  reconstruction and the anti-isometry tensor of square four.
* [Cuts.lean](Cuts.lean) and [Projection.lean](Projection.lean)
  were checked separately with Lean 4.36.0 and Mathlib. They cover
  metric bounds and a projection recursion within the compact-limit
  argument. The [proof boundary](limits.md#6-checks-and-proof-boundary)
  specifies the remaining mathematical inputs.
* On an open axis one must handle both the possibility of missing
  endpoints and degeneration of the differential equation. The proof
  uses compact exhaustion and the exact projection of differences.
  A single Hausdorff limit of closed intervals would add endpoints.
* Conjugating only one block changes a central sign. Dropping it
  would treat an anti-self-dual tensor as self-dual. The
  [square-four example](comparison.md) uses **two** such signs.
* The projected format bound counts the $k$ independent base
  coordinates. The marked statement uses a fixed ambient tensor
  rank. Neither estimates arithmetic bit complexity. The
  [prior sharp-flux note](../../F21-SHARP-FLUX.md) treats algebraic
  loci in arbitrary fixed variations by different methods.
