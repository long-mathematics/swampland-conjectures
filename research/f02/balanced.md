# F02 · Two copies of each Legendre curve

**Research theorem, pending independent review.** Use
[the two-parameter notation and conventions](pairs.md), now
on $E_x^2\times E_y^2$. The number of isolated integral
self-dual pairs in primitive fourth cohomology with square
in $(0,L]$, and the total number of components, are both

$$
 K_{22}L^{11}+O(L^{21/2}).
$$

Over the same ordered CM pairs as in [the 3+1 case](pairs.md),
with $U=\operatorname{lcm}(D,E)$, the constant is

$$
 K_{22}=\frac{\pi^{11}}{11!\sqrt3}
 \sum_{M,N}\frac{36}{h_M h_N\,2^j (DE)^{3/2} U^3},
$$

where $j$ is 7, 16 or 17 according as both, one or neither
of $M,N$ are even. Here even means both diagonal entries are
even. The sum after the prefactor is between $120188373271$
and $120194426868$ in units of $10^{-15}$. In particular the
two leading constants differ.

## Lattices

The integral square sectors now consist of one $P^{\otimes2}$,
one $H^{\otimes2}$ and four $P\otimes H$, each scaled by two.
The fourfold sector is $P^{\otimes2}\otimes H^{\otimes2}$.
The two trivial integral dimensions of determinant 12 are
unchanged. Splitting off alternating tensors in each repeated
pair gives the rational decomposition

$$
 \mathbf 1^5\oplus(\operatorname{Sym}^2P)^2
 \oplus(\operatorname{Sym}^2H)^2\oplus(P\otimes H)^4
 \oplus(\operatorname{Sym}^2P\otimes\operatorname{Sym}^2H).
$$

The fixed dimensions are $5,2,2,8,5$. In the last block one
uses that each symmetric square has one positive and two
negative involution eigenvalues. As before, fixed commensurability
with the split lattice suffices for bounds.

The unscaled fixed fourfold determinant is
$2^8 D^2 E^2 U^2$, omitting $2^8$ when both matrices are
even. Indeed in [the complementary word argument](pairs.md#2-the-exact-covolume)
put $k,l\in\{2,0,-2\}$ with multiplicities $1,2,1$. The extra
valuation at $p$ is one half the sum over all words of
$|kd+le|/2$, hence $2\max(d,e)+2d+2e$. The same paired
blocks handle exactly one even matrix at two. Combining
the square determinants and scalings gives the full
$3\cdot 2^{2j}(DE)^3U^6$, as required.

## Counting

Again use $R=\sqrt L$. First take the case where both
symmetric-square tuples are nonzero and the mixed span has
dimension two. At a given center project onto all three of
these blocks. The image rank is 12 with covolume
$\asymp DE U^2$, and the kernel rank is ten. Now
$A_0=\max(\sqrt D,\sqrt E,\lambda_2)\ll\sqrt U$.
Apply [the ball and polynomial grid argument](pairs.md#3-uniform-summation-of-the-main-contribution),
with the additional zero projection excluded by a coordinate
in the second tuple. In detail the kernel counting error is
$O(R^9 R^{12}/(DE U^2))$ and the image error integrated over
the kernel ball is $O(R^{10}A_0 R^{11}/(DE U^2))$. The
excluded sets again cost $O(A_0/R)$ against the box bound.
For $A_0>cR$ even the full volume term fits in the latter
error. The resulting error per center is
$$
 O(R^{21}/(DE U^{3/2})).
$$
The weight in dyadic intervals $D\asymp X,E\asymp Y$ sums
to $O(\sqrt{XY}/\max(X,Y)^{3/2})$, summable over both indices.
All these pairs are isolated.

Keep the mixed span two but drop one or both symmetric-square
tuples to zero. We still have $\lambda_2\ll R$ and $U\ll R^4$.
If just the first tuple is nonzero the count at a center is
$$
 O\left(R^{10}\frac{R^8}{U^2}\frac{R^2}{D}\right)
$$
by packing and the reduced bases. The weight sums in dyadic
intervals to $O(X^{1/2}Y^{3/2}/\max(X,Y)^2)$, bounded and
giving at worst $O(R^{20}\log^2(2R))$ overall. The other
case with one tuple nonzero is symmetric.

With both zero we need to sum $O(R^{18}/U^2)$.
Let $m(D)$ be the weighted class count from
[the truncation bound](pairs.md#6-reproducing-the-constant).
For $Z\ge1$ the total weight satisfies
$$
 \sum_{U\le Z}\frac{1}{U^2}
   \left(\sum_{D\mid U}m(D)\right)^2
 \ll \sum_{U\le Z} U^{-3/4}\sum_{D\mid U}m(D)
 \ll Z^{3/4}.
$$
Indeed $m(D)\le18D$ and the number of divisors of $U$ is
$O(U^{1/4})$, by comparing $a+1$ with $p^{a/4}$ at each
prime power and allowing constants at primes below 16.
For the last estimate substitute $U=Dk$, use
$\sum_{k\le Z/D}k^{-3/4}\ll(Z/D)^{1/4}$ and
$\sum_{D\le Z}m(D)/D\ll\sqrt Z$ from the cumulative bound.
Taking $Z\asymp R^4$ proves $O(R^{21})$ in this case too.

Finally let the mixed span have dimension at most one.
By [the cusp bound](pairs.md#5-lower-mixed-span-including-all-possible-nonisolated-cases)
the four mixed labels cost $O(R^4\log^3(2R))$ by summing
the generator lengths dyadically. Each symmetric-square tuple
costs $O(R^3)$ by summing $O(R^2/D)$ over $D\ll R^2$ or the
corresponding bound for $E$. Whenever these labels determine
both centers, the last block costs $O(R^5)$ by packing.
Including the trivial choices gives $O(R^{20}\log^3(2R))$.

If the labels do not determine both centers, either just
the mixed tuple can be nonzero or at most one of the two
symmetric-square tuples can be nonzero, with the mixed tuple
zero. The last block now costs $O(R^9\log^4(2R))$ by the
same complementary weight proof as in the 3+1 case, using
weights $y_1^{1-i}y_2^{1-j}$ for $0\le i,j\le2$. The middle
word has weight one and costs $O(R)$ on its own. Thus the
total in this case is $O(R^{18}\log^7(2R))$, also bounding
all nonisolated components. This proves the claims.

## Numerical enclosure

Since $m(D)$ has cumulative bound $48X^{3/2}$,
$\sum_{E\le X}m(E)/E\le144\sqrt X$ by partial summation.
Consequently
$$
 \sum_E \frac{m(E)}{E^{3/2}\max(D,E)^3}
 \le \int_D^\infty 3s^{-4}\,144\sqrt{s}\,ds
 \le 173 D^{-5/2}.
$$
The positive omitted sum when either determinant exceeds $X$
is at most
$$
 (2\cdot173/128)\sum_{D>X}m(D) D^{-4}
 \le 208 X^{-5/2}.
$$
The last bound uses $4\cdot48/(4-3/2)=76.8$.
The [joint script](pairs.py) applies this bound at $X=16384$
and verifies the added determinant identities by independent
saturated kernels through determinant 24. The arithmetic
checks do not certify the asymptotic proof.
