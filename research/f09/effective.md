# Exact flux counts and the degree of an isolated cusp height

**F02 and F09 research theorem, pending independent review.**
We give a finite algorithm valid at every integer square budget
$L\ge2$ on the [Legendre products](regions.md) and the
[smooth threefold family](threefold.md). It counts marked
connected components, isolated pairs, the distinct base points
of isolated pairs, and components and isolated points of the
entire projection, separately. It handles either self-duality
or Hodge classes. The algorithm in period coordinates uses
only real algebraic operations. The estimate in §3 gives a
smaller certificate for the threefold model, where each
isolated squared cusp height has degree at most **three**.

## 1. Finite charts with exact gluing

In each variable work on the closed full modular region
$$
 \mathcal D=\{x+iy:\ |x|\le1/2,\ x^2+y^2\ge1,\ y>0\}.
$$
Use six sheets, given by representatives $s$ of the left
cosets of the projective level-two group in the projective
modular group, with fixed determinant-one lifts. A coordinate
$z$ in a sheet represents $sz$ upstairs. Store integral
coefficients in the **reduced frame**, so the corresponding
label in that lift is $sv$, using the tensor actions. Use
one such choice for each of the $k$ independent variables.
On this level cover keep signs of the fluxes.

Gluing labels requires the actual Legendre monodromy, especially
for odd numbers of slots in one group. In the standard frame take
$$
 \Gamma^0=\{(a,b;c,d)\in\mathrm{SL}_2(\mathbb Z):
 a,d\equiv1\bmod4,\quad b,c\equiv0\bmod2\}.
$$
Here $(a,b;c,d)$ denotes the matrix written by rows.
See [Zavyalov, Corollary 3.6 and the description preceding it](https://bogdanzavyalov.com/refs/notes/Big_Monodromy.pdf#page=7)
for the Legendre family. The image projects bijectively to
the projective level-two group. Inverting and transposing
preserves the stated subgroup. One can also see the lift
by the trace-two local monodromies at $0,1$ in the two period
frames with vanishing cycles the two basis vectors. Their
shears by $\pm2$ lie in $\Gamma^0$ and generate projectively.
Indeed the two base loops generate the fundamental group of
the twice punctured affine line. The two choices of sign over
each projective element are distinguished by the diagonal
entries modulo four.

From sheet $s$ to sheet $s'$ allow exactly those matrices
$g$ meeting $\mathcal D$ on both ends for which
$s' g s^{-1}\in\Gamma^0$. Apply $z'=gz$ and $v'=gv$.
All these transformations can be listed in advance. If
the lower left entry $c$ is nonzero,
$$
 \sqrt3/2\le y'=\frac{y}{|cz+d|^2}\le\frac{1}{c^2y}.
$$
Thus $|c|=1$, $y\le2/\sqrt3$ and $|d|\le2$.
The inverse gives $|a|\le2$, and the determinant determines
$b$. For $c=0$ only translations of size at most one can
meet. Include both signs before the congruence test, all
edges and vertices, and all products of these identifications.
For the ordered quotient by the four full modular groups in
the threefold problem, just use one sheet per variable and
keep all signs of the transitions.

In each sheet enumerate integral words in the box
$$
 |v_\omega|\le 2^{2p} L
$$
by [the coefficient bound](regions.md#3-logarithmic-inequalities-from-integrality).
For the four-slot case $4L$ suffices. Apply the exact
linear primitive equations, sector restrictions, and
$0<Q(v)\le L$. For each retained label the equations after
clearing the positive denominators are polynomial. Indeed
self-duality uses products of the matrices $J(z)$ from
[the flux equation](threefold.md#2-the-three-form-equation).
Hodge type uses the sum of their separate slot actions,
one sector at a time. Multiply by the product of slot
denominators to clear fractions also in this sum.
Coordinate pairs $x_j,y_j$ serve as the variables throughout,
including when several slots share the same variable.
The number of variables and degrees are bounded independently
of $L$ for the given family. An optional cusp restriction in
a chosen frame is also semialgebraic for algebraic cutoffs.
In a different sheet apply the fractional linear transformation
to the specified frame.

## 2. Components and multiplicities

Use a sign-invariant cylindrical algebraic decomposition.
For the construction see [Basu, Theorem 2.4](https://www.math.purdue.edu/~sbasu/raag_survey2011.pdf#page=6).
For marked counts take separate copies of the solution cells
for each label. For the whole projection take their union in
each sheet, retaining a cell just once. Connect cells in the
same copy when one meets the closure of the other, in either
direction. Connect cells across the indicated gluings whenever
some points are identified, testing the label action in the
marked problem. All these questions are first-order over the
reals. For example membership in a closure asks for points
within each positive distance. Cell descriptions can be used
as semialgebraic formulas with real algebraic constants.
Compute the connected components of this finite graph.

Here are details that justify this procedure at boundaries.

* Each cell is connected. A connected cell and a connected
  cell meeting its closure have connected union, and gluings
  preserve connectivity. Conversely the unions from distinct
  graph components are relatively closed in the disjoint
  collection of charts since there are finitely many cells
  and all incidences have been tested. They are saturated
  for the gluing relation.
* The finite chart map is a closed quotient map in the
  indicated relative topology. Indeed the closed modular
  domain and its translates are locally finite upstairs.
  For a compact set of periods this follows by the same
  imaginary-part estimate, bounding $c,d$ for a transformation
  into $\mathcal D$, then bounding the remaining translation.
  Thus closedness can be checked in these finitely many
  local lifts. For marked pairs the integral labels are locally
  discrete, with only finitely many at bounded square on a
  compact set of solution points by positivity of the Hodge
  metric. For an open cusp cut work relatively in the
  preimage of the cut. No boundary point omitted by the cut
  is used as a connecting cell.

For either graph a component is a single isolated point
exactly when all its cells are points. The fibers of the
chart map are finite. For the distinct images of isolated
**marked** pairs first extract the point components in the
marked graph and then identify their base points. This avoids
counting an isolated label as a topologically isolated point
of a projection containing another positive-dimensional
branch through the same point. Indeed in full primitive
fourth cohomology of four curves a constant point-class
difference product of square four already projects onto
the whole base.

By [the tangent test](regions.md#2-exact-tangent-test) marked
isolates have multiplicity one upstairs. Finite orbifold
weights, if desired, are a separate convention. No step
requires the Legendre modular function to be semialgebraic
in algebraic base coordinates. The analytic uniformization
is used for the topology and local multiplicity only.
This is a termination result. The large finite box need
not be practical as a direct search.

## 3. Threefold model and a height of degree at most three

In the [pure four-slot lattice](threefold.md), one can test
isolated self-dual labels by the [spectral criterion](minimum.md#1-a-spectral-isolation-test-for-all-squares).
It gives at most one solution upstairs for each reduced
integral label. To count Hodge isolates test the Hodge
condition there, since Hodge and self-dual isolation agree
at a Hodge point. The sign of each eigenspace, the plane
involutions and the periods can be recovered over the real
algebraic numbers. In particular $6^4(8L+1)^{16}$ bounds
the number of isolated pairs on the Legendre base.

Write $D=A^*A$ as in that criterion, and denote by
$P_+,P_-$ the two eigenspace sums of **positive and negative
metric sign** for the form $R=B\otimes B$ on the source.
Each has dimension two. Here the two signs refer to definiteness of the spaces.
All the eigenvalues are nonnegative.
Use the two multisets $\Lambda_+,\Lambda_-$ of eigenvalues
with multiplicities. They are disjoint by isolation.
Let $C$ be the involution of this splitting, and set
$$
 r=\prod_{\lambda\in\Lambda_+,\ \mu\in\Lambda_-}
             (\lambda-\mu),\qquad
 f_-(u)=\prod_{\mu\in\Lambda_-}(u-\mu).
$$
Every eigenvalue is an algebraic integer in $[0,L]$.
Galois conjugation permutes them. Up to interchanging the
two sides there are at most three partitions into pairs.
Thus $r$ and $C$ up to overall sign have at most three
joint conjugates. More precisely the subgroup preserving
the unordered splitting fixes $r$ and $\bigwedge^2 C$.
The number $r$ is nonzero with $|\sigma r|\le L^4$.

In the reduced frame the positive metric is
$$
 G=RC=\frac1{y_1y_2}
 \begin{pmatrix}1&-x_1\\-x_1&x_1^2+y_1^2\end{pmatrix}
 \otimes
 \begin{pmatrix}1&-x_2\\-x_2&x_2^2+y_2^2\end{pmatrix}.
$$
The ratios of the appropriate off-diagonal entries to the
first diagonal entry give $-x_1,-x_2$. Holding the first
letter in slot $j$ fixed and varying the other gives a
two-by-two principal minor of determinant $1/y_j^2$.
The restriction of $R$ to this coordinate plane vanishes.
Consequently
$$
 [\mathbb Q(r,1/y_j^2):\mathbb Q]\le3,\qquad
 U_j=r/y_j^2\ \text{is an algebraic integer}.                \tag{1}
$$
For integrality let $\Pi$ be the positive projector.
The operator $f_-(D)$ kills $P_-$ and has determinant $r$
on $P_+$. Hence $\bigwedge^2 f_-(D)=r\,\bigwedge^2\Pi$.
On the indicated plane the restricted form $RC$ equals
$2R\Pi$. Its two-row determinant times $r$ is therefore
integral over $\mathbb Z$. This proves (1). On the target
use $D'=AA^*$ to obtain the other two heights.

Every conjugate satisfies the stronger bound
$$
 |\sigma(1/y_j^2)|\le 1/y_j^2\le4/3.                         \tag{2}
$$
In fact $C^\sigma$ is a different choice of signs on the
same mutually orthogonal real eigenspaces, possibly the same
choice as $C$. Thus $CC^\sigma$ is orthogonal for $G$.
The conjugate minor of $RC=G$ is the minor of
$G(CC^\sigma)$. It pairs the coordinate bivector with its
orthogonal image for the induced exterior-square metric,
so Cauchy–Schwarz gives (2).

## 4. Explicit gaps for boundary counts

Take the fixed cutoff
$$
 Y=\sqrt{16+\sqrt2}.
$$
No isolated height equals $Y$. Indeed the inverse square at
that value would have a strictly larger positive conjugate,
contradicting (2). For any isolated solution, in any variable
in its reduced frame,
$$
 |y_j-Y|\ \ge\ \frac{1}{16\cdot25^5 L^{24}}.                \tag{3}
$$
The nonzero algebraic integer $r-(16+\sqrt2)U_j$ has degree
at most six and every conjugate is bounded by $25 L^4$ by
(1)–(2). Its absolute value is therefore at least
$(25L^4)^{-5}$ by the integral norm. Divide by
$|U_j|\le4L^4/3$, then by $y_j+Y\le11$ when within one of
$Y$, giving (3). Larger separations already suffice.

For the rational cutoff $Y=4$ equality is possible. Otherwise
the same proof in degree at most three gives
$$
 |y_j-4|\ \ge\ \frac{1}{16\cdot23^2 L^{12}}.               \tag{4}
$$
More generally for any fixed real algebraic $Y>3$, clear
the fixed denominators of $Y^2$ and apply the same norm
argument in degree at most $3[\mathbb Q(Y^2):\mathbb Q]$.
One gets an effective inverse polynomial gap from all
unequal heights. Equal heights can be detected exactly.

In a chosen cusp at height above three the ordinary imaginary
part in that cusp frame already equals the reduced height,
since translation alone suffices for full modular reduction.
Thus the gaps apply without selecting a global branch of
the inverse Legendre map.

## 5. Cubic degree is attained at square eight

Here is an [exact example](cubic.py) beyond the hexagonal
minimum. In the convention of the spectral criterion take
$$
 A=\begin{pmatrix}
 0&-1&-1&1\\
 1&0&0&1\\
 -1&0&0&-1\\
 1&0&1&0
 \end{pmatrix}.
$$
This is the **map**, so the coefficient matrix is $AR$.
The characteristic polynomial of $D$ is
$x(x^3-8x^2+16x-4)$. Its three nonzero roots lie respectively
in $(0,1),(2,3),(4,5)$ by sign changes. The eigenvalues are
simple. Since $A$ has rank three, the criterion gives a unique
isolated solution of square eight. It is outside Hodge type,
since a Hodge map on the real negative plane of the extreme
types would have equal singular values there by complex
linearity, contradicting simple spectrum.

Let $a$ be the root of $2a^3-2a^2-2a+1=0$ between $0.4$ and
$0.41$. Set $u=1+2a-3a^2$, $h=1-2a^2$, $y=\sqrt u$.
The two source periods and then the two target periods are
$$
 (-a+iy,\ 2a^2+a+ihy),\qquad(a+iy,\ -a+iy).
$$
One checks $A C_P=C_H A$ directly after clearing the positive
denominators, as done by the script in the cubic field.
The target periods are already reduced and
$$
 4u^3+16u^2-37=0 .
$$
This cubic is irreducible modulo three. Thus the reduced
squared height has degree exactly three. These periods are
not imaginary quadratic since their real parts have degree
three. In particular restricting the search for isolated
self-dual pairs to CM elliptic curves would miss solutions
already at the next even square after the minimum.

## 6. A uniform separation for all independent Legendre products

For the larger family in §1 one can still use logarithmic
truncation order at fixed algebraic boundaries. We give a
less economical bound that does not use the spectral argument.
For fixed $p,k$ write $m=2k$, $d=4p$, $D=(d+1)^m$ and
$$
 H=2^{2p}L(3^{2p}+6p+1).
$$
Each isolated coordinate is a root of a nonzero integer
polynomial of degree at most $D$ and coefficient one-norm
at most
$$
 H_* = D!\left(1+(1+H)^{md+1}\right)^D.                   \tag{5}
$$
Indeed at an isolated solution choose $m$ cleared equations
$f_i$ with independent derivatives by the tangent test.
The degree is at most $d$ and coefficient one-norm at most
$H$. For the product condition the largest row sum of
polynomial one-norms in one numerator matrix is three. For
the infinitesimal circle condition each summand has that
bound, and there are at most $2p$ summands. Multiplication
by the clearing monomials preserves the norm. Use the
integral word box of §1.

Consider the deformation $f_i(X)=u X_i^{d+1}$ in $m$ real
variables. The root has a branch for all sufficiently small
$u$ by the implicit function theorem. For nonzero $u$, list
the $D$ monomials of individual degrees at most $d$. Multiply
this list by any one coordinate, then reduce, replacing any
factor $X_i^{d+1}$ by $t f_i(X)$ with $t=1/u$. Total degree
strictly drops at each replacement. After at most $md+1$
steps along each branch we have linear combinations of the
listed monomials with entries in $\mathbb Z[t]$ of one-norm
at most $(1+H)^{md+1}$. No uniqueness of normal forms is
needed. Evaluation on the deformed root gives a nonzero
eigenvector, since the constant monomial is one. The
corresponding coordinate is an eigenvalue. The characteristic
polynomial in $Z,t$ is monic in $Z$ and has one-norm bounded
by (5) by determinant expansion. Its top coefficient in
$t$, a nonzero polynomial in $Z$, vanishes on the original
coordinate by taking $u\to0$ after dividing by the highest
power of $t$. This proves the claim.

For a fixed real algebraic cutoff $Y$ and coordinate
$\xi\ne Y$, remove from this integer polynomial every factor
of the primitive minimal polynomial of $Y$. The quotient
is integral by Gauss's lemma and still vanishes on $\xi$.
Its one-norm is at most $C_Y H_*$, where an effective
constant suffices since the degree is bounded. For instance
take the largest one-norm operator bound for division with
remainder by any of the finitely many possible powers of
the fixed polynomial through degree $D$.
Call the quotient $P$ and this height bound $K$.

If the minimal polynomial of $Y$ has positive leading
coefficient $a$, degree $s$, and all conjugates of modulus
at most $M\ge1$, the nonzero integral resultant gives
$$
 |P(Y)|\ge a^{-D}(K M^D)^{-(s-1)} .
$$
Within distance one of $Y$ the derivative is bounded by
$DK(M+1)^D$. Dividing the two estimates gives an explicit
inverse polynomial lower bound in $L$ for $|\xi-Y|$, taking
its minimum with one. Apply the [strict boundary rule](README.md#3-certified-counts)
and minimize over the finitely many selected cutoffs.
The order is $O_{p,k,Y}(\log(2+L))$ for every such grouping.
The small degree in §3 gives far better constants when
applicable.
