# D03, D07 and D08 · Nonvanishing despite exceptional fibers

29 December 2026. Proof draft. Independent adversarial review pending.

[Integral charge transport and common plane](transport.md) · [Open part of the moduli space](fibers.md) · [Signs](orientation.md) ·
[Numerical rates](quotient.md)

Let $f:X\to B$ be a projective surjection with connected fibers
from a smooth connected projective complex threefold with
$K_X\simeq\mathcal O_X$, $h^1(\mathcal O_X)=0$, to a normal
projective surface. Let $F$ be the integral class of the general
genus-one fiber. The map need not be equidimensional. Let $U$
be the smooth part of $B$ away from the two-dimensional fibers,
$V=f^{-1}U$, and $M_m$ the projective moduli scheme of stable sheaves of
class $mF$ and Euler characteristic one as in [the fiber proof](fibers.md).

**Theorem.** For every positive even $m$ there is an orientation
on $M_m$ whose perverse sheaf of vanishing cycles $\phi_m$ satisfies

$$
 \dim\mathbb H^{-1}(M_m,\phi_m)\ge \rho(B),\qquad
 \dim\mathbb H^0(M_m,\phi_m)\ge 2,\qquad
 \dim\mathbb H^1(M_m,\phi_m)\ge \rho(B).
 \tag{1}
$$

Use rational coefficients. Here $\rho(B)$ is the Picard number
for Cartier divisors modulo numerical equivalence. The same holds
for all positive $m$ if $H^1(U,\mathbb Z/2)=0$. More generally (1)
holds whenever the orientation is ordinary on the open $V\subset M_m$.
In the flat case over a smooth surface
[the stronger calculation](fibers.md) gives all multiplicities
without a condition on first cohomology of the base.

## Proof

The input about sheaves is entirely on an open set and in the
choice of orientation. By [the first argument](fibers.md) and
[the sign calculation](orientation.md) there is an open immersion
$j:V\hookrightarrow M_m$ with $j^*\phi_m=\mathbb Q_V[3]$.
The composite
$$
 H_c^{k+3}(V,\mathbb Q)
 \longrightarrow \mathbb H^k(M_m,\phi_m)
 \longrightarrow H^{k+3}(V,\mathbb Q)
 \tag{2}
$$
is the usual forgetful map. This follows from extension by zero,
restriction and properness of $M_m$. In particular its rank is a
lower bound even if the exceptional part is singular, large or
meets the closure of $V$. It is not necessary to assert that
intersection cohomology splits off from the vanishing cycles.

For degree two on $V$ choose very ample Cartier divisors spanning
$N^1(B)_{\mathbb Q}$ with representatives avoiding the finite
complement of $U$. Their pullbacks give compact divisors on $V$
and hence classes in $H_c^2(V)$. To see independence after
forgetting support, intersect their pullbacks with the compact
curves obtained by pulling back a second such set and intersecting
with a fixed very ample divisor $H$ on $X$. The pairing matrix is
$$
 (HF)\,(D_i D'_j)_B
$$
by projection. The surface pairing is nondegenerate on these
numerical classes. Pull back to a resolution, where the subspace
contains a class of positive square and Hodge index applies.
This proves rank at least $\rho(B)$, also in degree four by
duality on the smooth open $V$ or the same pairing matrix.

Finally the natural map
$H_c^3(V)\to H^3(V)$ factors through $H^3(X)$. A nonzero holomorphic
volume form $\Omega$ on $X$ and its conjugate give classes in
$H^3(X,\mathbb C)$ vanishing upon restriction to $E=X\setminus V$.
For instance triangulate compatibly with a smooth algebraic
stratification of $E$, integrating on the smooth simplices. The
form restricts to zero on every stratum of complex dimension at
most two. Equivalently the Hodge filtration in level three on
$H^3(E)$ vanishes by proper cohomological descent. Thus the two
classes lift to $H^3(X,E;\mathbb C)=H_c^3(V,\mathbb C)$.
Their restrictions to $V$ are independent. Indeed pairing with
the two compactly supported lifts gives the same nonsingular
skew pairing as on $X$, since
$\int_X\Omega\wedge\bar\Omega\ne0$. Extension of coefficients
does not change rank. This gives the middle bound in (1).

The same proof shows that **any** projective moduli space with
this open part and any constructible complex restricting to the
ordinary shifted constant sheaf there satisfies these three bounds.
This last observation does not imply the orientation exists. That
was the role of the separate argument.

## Interpreting the levels through flops

For the [quotient rate theorem](quotient.md) suppose
$\beta>1/\sqrt3$. At each sufficiently late point $q$ is the
fixed primitive numerical direction of a genus-one fiber on
an adapted smooth model. In the finite reduced chart system there
are finitely many defining prefix sums. Use one connected fibration
from a multiple of each such sum. Write the numerical class of
its general fiber as $k_i q$ in aligned coordinates. All $k_i$
are positive integers. With
$$
 K=2\,\operatorname{lcm}_i k_i
$$
every charge $nKq$, $n\ge1$, has a class with (1) on **each**
adapted model selected this way. Indeed use
$m=nK/k_i$. The numerical direction and the level spacing are
independent of time. This estimate needs no identification of
torsion lifts. In fact the [common-fiber argument](transport.md)
shows all $k_i$ coincide and identifies the integral charges. In a fixed
fibration the sheaf assertion uses the full integral class.

A precise conditional implication is as follows. Suppose these
nonvanishing groups imply one-particle states of mass
$c\,nKqt(s)$ with fixed normalization $c>0$ and the tower in
these numerical charges continues through the indicated changes
of model. Then the corrected alignment bound in five dimensions
holds for these tails. In particular
$$
  -\frac{d}{ds}\log M_n=\beta+O(e^{-c's})
$$
with an exponentially small error in distance, uniformly in
the levels for this exact mass law. The same input gives the
particle estimate of D08 on this branch, and all its cutoffs
if $\beta\ge1$. The smaller rates can require a fundamental string
for the higher cutoffs. The critical branch $\beta=1/\sqrt3$
uses a surface fibration. See the [separate cohomology argument](surfaces.md).

In (1) there is no assertion of a nonzero Euler characteristic.
Opposite parities can cancel. The orientation outside the smooth
open is not asserted to be a CY orientation over the support
cycle map. We have not identified the selected cohomology with a
physical Hilbert space or proved a transport law for individual
particles. These are substantive conditions on the physical
conclusion, independent of the geometric and sheaf arguments.
