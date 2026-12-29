# Counting imaginary self-dual threefold fluxes including escape to the cusps

**F01 and F02 research theorem, pending independent review.**
Use the [smooth resolved even-sign quotient](../f09/threefold.md)
of three ordered elliptic curves, varying independently,
and an independent axiodilaton. Use the entire free integral
three-form lattice of the resolution. Count solutions to
$$
 *_X(F-\tau H)=i(F-\tau H),\qquad 0<Q=2\int_X F\wedge H\le L.
$$
Use the Legendre level cover in each of the four variables.
The count is of pairs, with the label transported by actual
monodromy, keeping both signs. The labels need not be indivisible.
We impose no further source, orientifold or Kähler constraints.
Only the complex structure variables and axiodilaton enter
the isolation test.

## Result

For **both** the number of isolated pairs and the total number
of connected components of the marked solution space the answer is
$$
 \boxed{\frac{2\pi^8}{8!}\,L^8
          +O\!\left(L^{15/2}\log^4(2L)\right).}            \tag{1}
$$
Under the four separate full modular groups, as ordinary
orbits with ordered variables, the corresponding answer is
$$
 \frac{\pi^8}{1296\cdot8!}\,L^8
            +O\!\left(L^{15/2}\log^4(2L)\right).           \tag{2}
$$
These are counts for the full imaginary self-dual equation,
including the $(0,3)$ possibility. They do not count only
supersymmetric solutions or distinct projected points.

The [projection theorem](projection.md) deduces a different
constant for distinct stabilized points and for all connected
components of the projected locus.

**One quarter of the leading count escapes to the cusps.**
Take the reduced imaginary parts $y_j$ in the four variables
and put $t_j=\max(1,y_j)$. For a uniformly sampled marked
isolated pair, the vector $(\log t_j/\log L)_{j=1}^4$
converges in distribution to the following measure.

| Location | Mass |
|---|---:|
| Origin | $3/4$ |
| Each of the four permutations of $(2,1,1,1)$ | $1/16$ |

On the interior portion the period distribution is the
product of the normalized hyperbolic measures on the four
modular regions. Equivalently, count first on any fixed
compact truncation and then let the truncation exhaust the
base. The leading coefficient so obtained is just three
quarters of the global one.

For context, [Douglas, Shiffman and Zelditch, Theorem 1.4](https://arxiv.org/pdf/math-ph/0506015v4#page=7)
use compact support away from a discriminant for their
asymptotic. Passing from a compact count to the entire family
needs separate control. The four exceptional coordinate
patterns below occur also in the arithmetic of integral
hypercubes, compare [Bhargava and Ho, Lemma 6.1 and §9](https://arxiv.org/pdf/2207.03309v2#page=19),
in particular their [equation (55)](https://arxiv.org/pdf/2207.03309v2#page=42)
after reordering slots and bits. Here the region is selected by
the self-dual equation, the square cutoff and the reduced period
of an isolated solution. We include the exceptional patterns and
do not require irreducibility or local solubility of a covering.
The proof below does not use an orbit-counting asymptotic as input.

**Proof map.** This file gives the lattice-to-volume estimate and
the separation of cases. The [volume calculation](measure.md)
and [cusp calculation](boundary.md) evaluate the two main terms.
[Exact symbolic checks](flux_volume.py) accompany both evaluations.

## 1. Labels and reduced centers

By the [integral normalization](../f09/threefold.md#1-resolution-and-integral-tensor-lattice)
the label is a tensor
$v\in(\mathbb Z^2)^{\otimes4}$, in the standard 16 word
coordinates, and $Q=B^{\otimes4}(v,v)$ for the usual skew
matrix $B$. The equation means that the product of the four
elliptic operators $J(z_j)$ fixes $v$. Initially work on a
**single** copy of the full modular region $\mathcal D^4$,
where $|x_j|\le1/2$, $|z_j|\ge1$ and $z_j=x_j+iy_j$ is in
the upper half-plane.

Write $n_x$ for the tensor of upper unitriangular matrices
with top-right entries $x_j$ and $a_y$ for the tensor of
diagonals $(\sqrt{y_j},1/\sqrt{y_j})$. At a solution
$$
 v=n_x a_y h,\qquad C_0 h=h,\quad C_0=B^{\otimes4},\qquad
 0<\|h\|^2=Q\le L.                                        \tag{3}
$$
Use $+$ for the first letter in each slot, $-$ for the second,
writing $w\in\{\pm1\}^4$. The diagonal scale on that word is
$u_w(y)=\prod y_j^{w_j/2}$. The two coefficients of $h$ in
each opposite pair are equal up to the sign
$(-1)^{\#\{\text{minus letters}\}}$. Thus there are eight
free real coordinates before the norm cutoff.

Two facts used throughout hold for real labels too.

* At an isolated solution the map $(x,y,h)\mapsto v$ of (3)
  between 16-dimensional spaces has invertible differential.
  Indeed the inverse-image fiber at $v$ is its self-duality
  locus with $h$ determined by $v,x,y$. Its derivative kernel
  is precisely the kernel in the [tangent calculation](../f09/regions.md#2-exact-tangent-test).
  The fiber is smooth there, and a kernel direction integrates
  to an actual family.
* For any one label its entire solution set upstairs is connected,
  and if isolated consists of a single point. In fact the
  exponential coordinates in the tangent proof cover the whole
  product of upper half-planes. In one slot every point has
  a unique positive symmetric representative of determinant
  one taking $i$ to it, by polar decomposition. Its logarithm
  is symmetric traceless. The solution condition in these
  coordinates about any solution is linear by (2) of that proof.

In particular the nonsingular part of (3) is one-to-one,
also when restricted to subsets of its parameter region.

## 2. Dyadic regions and small word coordinates

Set $R=8\sqrt L$ throughout, and let $Y_j$ be dyadic powers
with $Y_j\le t_j<2Y_j$. Write
$$
 \ell_j=\log_R\sqrt{Y_j},\qquad
 H_w=R u_w(Y)=R^{1+w\cdot\ell}.
$$
At any solution $|v_w|\ll H_w$. If $h_w\ne0$ at an **integral**
solution then
$$
 1\le H_w\le R^2.                                         \tag{4}
$$
Indeed [the integral support bound](../f09/regions.md#3-logarithmic-inequalities-from-integrality)
gives $u_w(t)^{\pm1}\le(5/4)^2\sqrt L$ and passing from $t$
to $Y$ costs at most four. Alternatively, apply upper triangularity
of $n_x^{-1}$ to a nonzero coefficient and its opposite.
In particular $H_w<1$ forces $v_w=0$ as well, since all words
feeding it in (3) have widths at most $H_w$.

From each opposite pair choose as **low** the word of smaller
$H$, resolving ties by a generic strictly positive perturbation
of $\ell$ used for the comparison only. The low set $S$ has
eight elements and is downward closed under $+\mapsto-$.
All other words are **high**. In particular $H_w\le R$ on
$S$ and $H_w\ge R$ off $S$. Fix the eight low coordinates
of $v$ at integer values with $|v_w|\ll H_w$ and impose zero
for $H_w<1$. This leaves
$$
 O\!\left(\prod_{w\in S}\max(1,H_w)\right)                 \tag{5}
$$
choices. Write $z'_j=\sqrt{y_j/Y_j}$, bounded above and
away from zero. Once the low entries are fixed all of $h$
is determined by $x,z'$ through
$$
 h_w=u_w(y)^{-1}(n_x^{-1}v)_w\quad (w\in S)
$$
and the complementary equations. The high coordinates are
therefore an eight-variable function $\Psi(x,z')$.
This change of coordinates on the parameter space of (3)
is nonsingular because the eight low entries are triangular
linear functions of the free coefficients with nonzero diagonal.
It follows that $\det \Psi'\ne0$ exactly at the isolated pairs.

We record uniform estimates with constants independent of
the dyadic region and the fixed low integers.

1. Each $h_w/R$ and its $z'_j$ derivatives are bounded, and
   its $x_j$ derivative is $O(1/Y_j)$. In fact every input in
   the low formula has width at most $H_w$. A term differentiated
   in $x_j$ must have used a minus in place of a plus there,
   with width at most $H_w/Y_j$. Differentiating the diagonal
   scale in $z'$ costs a bounded factor. Transfer these estimates
   to the complementary coordinates by (3).
2. The same bounds hold for $\Psi_w/H_w$ by applying $n_x a_y$
   and the same derivative argument. In particular
   $$
    |\det\Psi'|\ll
        \frac{\prod_{w\notin S}H_w}{\prod_j Y_j}.           \tag{6}
   $$
   For high words with $H_w>R^2$ we also have
   $|\Psi_w|\ll R^2$. Indeed the opposite low word then
   has width below one and its entire lower set is zero.
   Thus only terms with widths at most $R^2$ can contribute
   in the unipotent expansion.

These estimates remain true for bounded real normalized low
coordinates in place of the integers, provided the forced
zeros are retained.

## 3. Uniform lattice error in a region

We use the elementary box estimate for a bounded semialgebraic
set in fixed dimension with uniformly bounded description.
If its coordinate bounds are $O(M_j)$ with $M_j\ge1$, its
integer count differs from volume by
$$
 O\!\left(\sum_i\prod_{j\ne i} M_j\right).                 \tag{7}
$$
To see this, change each integral to a sum in turn. On every
coordinate line the set is a union of boundedly many intervals
and points, each with error at most two. The other coordinates
cost at most their box bounds. The uniform fiber assertion
follows by real quantifier elimination applied once with the
coefficients as parameters, then by the univariate degree
bound. This argument allows strict inequalities, boundary
pieces and linear projections. Here all sets arise from a
fixed finite list of rational formulas with positive denominators
in $x,z'$ and parameters, including the norm cutoff, the
differential test, and their images. For background see the
[real algebraic decomposition used for exact counts](../f09/effective.md#2-components-and-multiplicities).

Apply (7) to the image in high entries for each fixed choice
of the low integers. Use $M_w=\min(H_w,R^2)$ on high entries.
They are at least $R$. Each opposite pair contributes exactly
$R^2$ to the product of its high bound and the low factor in
(5). Thus **all lattice errors together in one dyadic region
cost $O(R^{15})$**.

For isolated solutions the volume for fixed low entries is the
integral of $|\det\Psi'|$ over the allowed parameters, by
injectivity and the change of variables theorem. The image
from singular points has volume zero by the critical value
theorem. The same is true if a period is constrained to a
side of $\mathcal D$ since the parameter dimension drops.
In particular the number of distinct labels admitting a
nonisolated solution in one region, or a solution on a side,
is $O(R^{15})$.

For the nonsingular image, (5) and (6) give a total count
in the region bounded by
$$
 O(R^{16+F(\ell)}+R^{15}),\qquad
 F(\ell)=\sum_{\{w,-w\}} (|w\cdot\ell|-1)_+
                   -2\sum_j\ell_j.                        \tag{8}
$$
Here $a_+=\max(0,a)$ and the sum runs over the eight opposite
pairs. Indeed $\prod_w H_w=R^{16}$, and replacing a low
width less than one by one costs the corresponding positive
part in the exponent.

**When no low width is below one, the full count in the
region is its ordinary 16-dimensional volume plus $O(R^{15})$.**
Here we must also justify replacing the low integer sum by a
low integral. At fixed $x,z'$ the integrand is the absolute
value of the high Jacobian times the parameter restrictions.
As a function of any single low coordinate it has boundedly
many monotone pieces. Indeed the entries and determinant
are of bounded polynomial degree in those coordinates and
the restrictions are semialgebraic of bounded format.
Extend by zero outside the low box. The one-variable sum
and integral differ by at most a constant times the supremum,
by bounded variation. Use (6) for that bound, change the
eight sums to integrals one at a time and integrate $x,z'$
over bounded boxes. This costs at most
$$
 O\!\left(\frac{R^{16}}{\prod_jY_j}\frac{1}{\min_w H_w}\right)
 =O\!\left(\frac{R^{15}}{\sqrt{\prod_j Y_j}}\right).
$$
The last equality uses $\min H_w=R/\sqrt{\prod Y_j}$.
After this replacement the integral is exactly volume in
the original word coordinates, by Fubini over low entries.
The low box can always be taken large enough for all the
real solutions of (3). The arithmetic zeros required above
never enter this replacement.

## 4. Where a second leading term is possible

For an isolated integral solution the supported weights
span $\mathbb R^4$ by testing the diagonal directions in
the tangent equation. Order the four numbers $\ell_j$ as
$a\ge b\ge c\ge d\ge0$. Spanning and (4) imply
$$
 a+b-c-d\le1,\qquad b+c+d-a\le1.                            \tag{9}
$$
If the first fails, each supported word must have opposite
first two signs. If the second fails, at least five opposite
pairs are impossible. Indeed, taking the first sign positive,
the all-positive word and the three with just one of the
last signs negative exceed one, and the one with all three
negative is below minus one.

Conversely, under (9) the rows
$(++--),(+-+-),(+--+),(+---)$ have absolute values at
most one and span. Here we mean they are allowed by (4),
without asserting that each occurs. The remaining four
rows have nonnegative values in decreasing order
$$
 a+b+c+d,\quad a+b+c-d,\quad a+b-c+d,\quad a-b+c+d.
$$
Let $m$ be the number of values strictly greater than one.
It equals the number of low widths strictly below one. Direct
substitution in (8) gives

| $m$ | $F(\ell)$ |
|---:|---|
| 0 | $-2(a+b+c+d)$ |
| 1 | $-a-b-c-d-1$ |
| 2 | $-2d-2$ |
| 3 | $a+b-c-d-3$ |
| 4 | $2a-4$ |

The four spanning rows give $2a\le4$ by adding the first
three and subtracting the fourth. Thus all isolated centers
are in $O(\log^4(2L))$ dyadic regions. The three middle rows
of the table contribute only errors of size $O(R^{15})$
per region. The $m=0$ regions have already been counted
by ordinary volume in §3. The ordinary volume outside their
union is negligible. By the [volume calculation](measure.md)
it is
$$
 O\left(L^8\int_{\prod t_j>R^2}
               \prod_j\frac{dx_j\,dy_j}{y_j^2}\right)
       =O(R^{14}\log^3(2R)).
$$
Indeed $m>0$ implies $\prod Y_j>R^2$, even without assuming
spanning, using the all-positive row. The integral bound
follows by taking logarithms of the $t_j$ and integrating
the exponential tail against the simplex volume density,
allowing also the bounded intervals with $y_j<1$.

The remaining case $m=4$ forces exactly the central pattern
of the [boundary calculation](boundary.md). Its contribution
equals one third of the ordinary main term. This is the
step in which using the real volume for all low entries
without the integer test would miss a leading term.

## 5. From isolated pairs to all components

The same bound on the number of dyadic regions is available
for **representatives** of nonisolated components even when
the weight span is deficient. Indeed start with any solution
in a reduced frame. Keep $x$ and $h$ fixed. In the logarithms
of the $y_j$, hold fixed every coordinate with $y_j<1$,
keep the others nonnegative, and keep $w\cdot\log y$ fixed
for each supported row. This preserves (3) with exactly
the same integral label and stays in the closed reduced
domain. Each right side has size $O(\log(2L))$ by (4) and
the bounded ratio of $y_j$ to $Y_j$.

The resulting nonempty polyhedron has a vertex. For example
minimize the sum of the nonnegative coordinates, then minimize
successively in the compact minimum face. Independent active
rows at a vertex come from a fixed finite collection of
integer vectors. Hence each logarithm there is $O(\log(2L))$.
The line segment to the vertex is in the locus. This gives
the required representative, in one of $O(\log^4(2L))$
dyadic regions.

By §3 each region has at most $O(R^{15})$ labels admitting
a nonisolated solution in that region. One lifted label can
contribute to at most one connected component by §1. Thus all
nonisolated components together cost
$O(R^{15}\log^4(2L))$ even after taking the finite number
of sheets. This reasoning bounds their number without
requiring them to be compact.

## 6. Multiplicity of the period charts and conclusion

For isolated solutions on the open modular region interior
there is no nonidentity projective modular stabilizer in any
variable. There are $6^4$ sheets on the Legendre base, with
each label transported bijectively by the chosen lifts,
as in the [finite chart construction](../f09/effective.md#1-finite-charts-with-exact-gluing).
All sides and fixed vertices contribute altogether
$O(R^{15}\log^4(2L))$ by §§3–4. In the full modular quotient
there is one such region and the central signs identify
exactly $v$ and $-v$ away from the sides. Thus for a
single region before sign identification the coefficient,
in units of $1/8!$, is
$$
 \frac{\pi^8}{864}+4\frac{\pi^8}{10368}
       =\frac{\pi^8}{648}.
$$
Multiplying by $6^4$ or dividing by two proves (1) and (2).
An isolated point in the marked space is itself a component.
Section 5 shows there is no additional main term.

For compact subregions cut out by fixed semialgebraic
conditions the calculation in §3 and the differential in
[the volume computation](measure.md#1-the-differential)
give the product hyperbolic density. In the $m=0$ regions
this accounts for the whole contribution in the limit as
compact truncations grow, by the finite integral in §4.
Thus the vector of logarithmic heights divided by $\log L$
concentrates at zero on this part. The boundary calculation
gives the concentration on each of the other four locations.
Their relative coefficients give the masses stated at the
start.

## 7. Checks and scope

Run [flux_volume.py](flux_volume.py) with Python and SymPy
(tested with 1.14). It verifies the charge and cusp Jacobian
as polynomial identities, checks the orthogonal change of
basis and the diagonalized bulk determinant, evaluates the
six skew integrals, and combines the constants. Its independent
grid test of the region table covers 2757 spanning cases.
The uniform lattice estimates and the continuous proof of
the table are in prose. Independent adversarial review of
the theorem is pending.
