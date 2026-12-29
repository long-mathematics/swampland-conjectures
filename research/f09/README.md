# Certified period truncation on a smooth Calabi–Yau threefold family

**F09 research theorem, pending independent review.** We give
a uniform count and multiplicity certificate for the imaginary
self-dual three-form equation on the [resolved even-sign quotient
of three elliptic curves](threefold.md), with or without requiring
the three-form combination to have type $(2,1)$. All complex
structure variables and the independent axiodilaton are allowed
to move. The budget is $0<Q=2\int F\wedge H\le L$, $L\ge2$.

We count isolated pairs of a point and free integral fluxes on
the ordered Legendre base, or their distinct images. Keep the
axiodilaton exact and truncate any nonempty selection of
geometric variables near their cusps. The order refers to
ordinary Frobenius series in a specified local algebraic
parameter. We use the two truncated periods for each curve
and form their ratio **before** constructing the Hodge
structures and the flux equations. A product expanded and
then cut at total degree is a different approximation.

* For a specified order, counts are bounded above and below
  by exact finite counts with displaced cusp boundaries.
  All marked isolates remain simple. The procedure works even
  arbitrarily far up a cusp.
* With fixed algebraic height thresholds above three, order
  $O(\log(2+L))$ certifies exact counts. A specified displacement
  handles roots lying on the threshold. At the fixed threshold
  $\sqrt{16+\sqrt2}$ no displacement is needed.
* Logarithmic order is **necessary** for a general guarantee
  preserving individual labels at the same fixed boundary.
  It is also sharp for total counts on a specified sequence of
  angular windows. A [square-96 example and the lower bounds](crossing.md)
  show how a count can fail even though all the roots are simple.

For the motivation see [Chauhan, Cicoli, Maharana and Piantadosi](https://arxiv.org/abs/2607.20777v1)
on corrections to vacuum counts at large complex structure.
Our family and truncation are specified below. This leaves
open general Calabi–Yau periods, different truncations,
and additional physical constraints.

[Integral flux lattice](threefold.md) · [First isolated fluxes](minimum.md) · [Exact count algorithm and separation](effective.md) · [Boundary losses](crossing.md) · [Rational checks](truncation.py) · [Cubic height](cubic.py)

For a separate extremal problem with the same tensor equations,
the [minimum coupling theorem](coupling.md) determines the largest
axiodilaton height at every positive charge admitting an isolated
solution, including the [small charges](small.md).

With $W=0$ the [sharp bound](zero.md) is linear in charge.
The [symmetric model](symmetric.md) and the [simultaneous
height threshold](threshold.md) distinguish the effect of
imposing identical torus fluxes.

The [one-modulus cubic approximation](cubic-extrema.md)
uses a different integral lattice. Its [critical zeros](cubic-zero.md)
have a separate charge restriction and coupling law.

## 1. The two periods and the approximation

Near the cusp $\lambda=0$ write $z=x+iy$,
$q=e^{\pi i z}$ and use the Legendre modular function
$\lambda=\lambda(z)$. The cusp translation is $z\mapsto z+2$.
Other cusps can use their own period frames after relabeling
the branch points. In those frames retain the actual monodromy
action on labels as in [the gluing rule](effective.md#1-finite-charts-with-exact-gluing).

Write $H_j=\sum_{a=1}^j 1/a$, $H_0=0$, and put
$$
 c_j=\binom{2j}{j}^2/16^j,\qquad b_j=4(H_{2j}-H_j),
 \quad A=\sum_{j\ge0} c_j\lambda^j,\quad
 B=\sum_{j\ge0} c_j b_j\lambda^j .
$$
In the cusp lift the inverse period map is
$$
 z(\lambda)=\frac{1}{\pi i}\left(\log(\lambda/16)+
                               \frac{B(\lambda)}{A(\lambda)}\right).
                                                               \tag{1}
$$
Indeed for $0<\lambda<1$ the cycle integrals on the arcs
$[0,\lambda]$ and $[\lambda,1]$ give ratio
$iK(\sqrt{1-\lambda})/K(\sqrt\lambda)$, by the substitutions
$u=\lambda\sin^2\theta$ and $u=1-(1-\lambda)\sin^2\theta$.
Use [DLMF 19.5.1](https://dlmf.nist.gov/19.5#E1) and the
convergent [complementary series 19.12.1, 19.12.3](https://dlmf.nist.gov/19.12#E1),
where the digamma difference is $2\log2-2(H_{2j}-H_j)$.
This gives (1) and then its analytic continuation.

Truncate $A,B$ through degree $N\ge1$ to obtain $A_N,B_N$,
keeping the logarithm multiplied by the same $A_N$ in the
second period. Write $z_N$ for (1) with the truncated ratio.
This choice induces a common reparametrization for **all**
labels in the truncated problem,
$$
 f_N(z)=z_N(\lambda(z))=z+\delta_N(z),\qquad
 \delta_N=\frac{i}{\pi}\left(\frac BA-\frac{B_N}{A_N}\right).
                                                               \tag{2}
$$
Here $\delta_N$ is periodic of period two. The period frame
uses a continuous branch on the lift. We pull the labels
along the short paths joining $z$ and $f_N(z)$ in that
frame. This is compatible with the cusp identifications.

## 2. Effective inverse and no spurious roots

For $|q|\le1/128$ the [modular product, DLMF 23.17.7](https://dlmf.nist.gov/23.17#E7)
gives
$$
 \lambda=16q\prod_{j\ge1}\left(\frac{1+q^{2j}}
                                         {1+q^{2j-1}}\right)^8,\qquad
 |\lambda|\le16|q|\exp\!\left(\frac{8|q|}{(1-|q|)^2}\right)<1/7.
$$
This follows by summing $|\log(1+q^j)|\le |q|^j/(1-|q|)$.
Write $n=N+1$. Since $0<c_j\le1$ and $0\le b_j\le4$,
$$
 |A|,|A_N|\ge5/6,\quad |B_N|\le2/3,\quad
 |A-A_N|\le\tfrac76|\lambda|^n,\quad
 |B-B_N|\le\tfrac{14}3|\lambda|^n.
$$
In particular
$$
 |\delta_N|\le3|\lambda|^n\le\varepsilon_N=3\cdot7^{-n}.
$$
At every $y\ge2$ the disk of radius $1/3$ is in the region
of these estimates, since $e^{-5\pi/3}<1/128$. Cauchy's
estimate gives $|\delta_N'|\le3\varepsilon_N<1$ there.

Consequently $f_N$ is injective on $y\ge2$ by integration
on line segments, with nonzero derivative. For every target
$w$ of imaginary part at least three the map $z\mapsto
w-\delta_N(z)$ contracts the closed disk of radius
$\varepsilon_N$ about $w$ into itself. There is exactly one
preimage in $y\ge2$, whose distance from $w$ is at most
$\varepsilon_N$. These assertions descend through translation
by two. A deeper target never needs a larger error estimate.

## 3. Certified counts

For each selected coordinate choose a specific cusp and a
fixed region $y_j>Y_j$ in its exact period lift, $Y_j>3$.
Leave the other variables unrestricted and exact. These
are fixed regions in the original base via the modular
product. Evaluate the truncated equations **on that base**.
The product of the maps (2), with the identity in every
other coordinate, identifies their solution germs with the
exact germs in the image. In particular it preserves local
multiplicities, does not split a flux degeneracy and cannot
create an extra root with no exact counterpart. The marked
isolates are simple by [the tangent test](regions.md#2-exact-tangent-test).
The same identification works simultaneously on projected
sets, including coincidences between labels.

Let $I(Y)$ denote any one of the counts of isolated pairs,
distinct images of isolated pairs, or isolated points of
the whole projection, computed by the [finite procedure](effective.md).
Let $I_N$ use the same convention and the truncated equations.
Then, componentwise in the selected thresholds,
$$
 I(Y+\varepsilon_N)\ \le\ I_N(Y)\
         \le\ I(Y-\varepsilon_N).                          \tag{3}
$$
For the lower inequality an exact height above $Y_j+\varepsilon_N$
has a unique inverse above $Y_j$. The upper inequality uses
only the forward displacement. Restriction to an open region
does not turn a nonisolated germ into an isolated one.
The right minus the left in (3) bounds the absolute count
error. This gives a test at an actual input order using only
exact algebraic heights for algebraic $Y$.

At $Y_j\ge4$ the [rational bounds](truncation.py) give
$|\lambda|<1/16000$ for $y\ge4$. One can thus use
$\varepsilon_N=3\cdot16000^{-n}$ in (3) for these thresholds.
For the lower inequality the smaller closed inverse disk is
wholly above the threshold, so the same contraction argument
applies. The upper inequality only needs the bound on the
original region.

For the threefold model let $g$ be a valid lower bound for
the distance of any **unequal** selected isolated height from
its threshold. The [algebraic separation proof](effective.md#4-explicit-gaps-for-boundary-counts)
gives such $g$ inverse polynomial in $L$ for any fixed algebraic
thresholds. If no equal heights are present, it suffices to take
$\varepsilon_N<g$. For example at $Y_j=\sqrt{16+\sqrt2}$
the guaranteed count is exact as soon as
$$
 16000^{N+1}>48\cdot25^5 L^{24}.
$$
For a strict boundary that could contain exact heights,
evaluate the truncated count at $Y+\varepsilon_N$ and take
$2\varepsilon_N<g$. Then (3) squeezes it between $I(Y+2\varepsilon_N)$
and $I(Y)$, which agree. In particular at $Y_j=4$ it suffices
to use
$$
 16000^{N+1}>96\cdot23^2 L^{12}.
$$
These deliberately conservative uniform choices do not
require first computing the separation over the finite list.
The [lower bound](crossing.md) explains why increasing the
order is sometimes necessary.

The argument through (3) applies also to the full
[elliptic product problems](regions.md) with any grouping
and primitive even degree. The degree-three assertion and
the two numerical uniform cutoffs just given use the pure
four-slot lattice.
A [general elimination estimate](effective.md#6-a-uniform-separation-for-all-independent-legendre-products)
gives the logarithmic order with larger constants for all
the independent Legendre products.
