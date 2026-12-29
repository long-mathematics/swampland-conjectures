# F02 · Counting primitive self-dual pairs with two Legendre parameters

**Research theorem, pending independent review.** Use the
entire integral primitive fourth cohomology for the product
principal polarization of $E_x^3\times E_y$, with $x,y$
varying independently on the Legendre base. As in
[the one-parameter count](README.md), count self-dual pairs
of a point and an integral class with positive square at
most $L$, keeping both signs. Primitive refers to cohomology.
We do not impose indivisibility on the class.

For both the number of isolated pairs and the number of
connected components the answer is

$$
 K_{31} L^{11}+O(L^{21/2}).
 \tag{1}
$$

The main term comes from isolated pairs at which both elliptic
curves have complex multiplication by orders in the same
imaginary quadratic field. This concerns the full marked
self-dual locus, including classes outside the middle Hodge
type. It does not count distinct projections to the base.
In particular the [transcendental projected arc at square
two](../../papers/projected-flux.tex) in this family causes
no contradiction.

Sum over **ordered** pairs of positive definite symmetric
integral matrices $M,N$ of size two, each primitive (entries
of gcd one) modulo $\mathrm{SL}_2(\mathbb Z)$ congruence.
Write $D=\det M$, $E=\det N$, and include only $DE$ square.
Let $h_M,h_N$ be their projective stabilizer orders. Set

$$
 U=\operatorname{lcm}(D,E),\qquad V=\operatorname{lcm}(D^3,E).
$$

Call a matrix even if both its diagonal entries are even.
Set $j=7$ if both matrices are even, $j=14$ if just $M$
is even and $j=17$ otherwise. Then

$$
 K_{31}=\frac{\pi^{11}}{11!\sqrt3}
 \sum_{M,N}
 \frac{36}{h_M h_N\, 2^j D^{3/2} U^3 \sqrt V}.
 \tag{2}
$$

The sum after the prefactor is between $121827023522$ and
$121836038018$ in units of $10^{-15}$ by [the exact checks](pairs.py).
We give an effective tail bound in §6. The formula reduces
to the [diagonal covolume](geometric.md) on setting $M=N$,
though the level multiplicities for independent bases differ.

## 1. Coordinates and two independent intertwiners

Use the upper half-planes with centers $z,w$ for the two
elliptic curves. Denote their integral first cohomologies
by $P,H$ with alternating form $B$ and Weil operators $J_z,J_w$.
Choose the sign convention $B=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$
and $J_i=B$ at the imaginary unit. Simultaneous sign reversal
of the Weil operators has no effect here. Use the integral
Künneth splitting of [the diagonal calculation](geometric.md#integral-decomposition).
There are two trivial dimensions of determinant 12, three
copies each of $P^{\otimes2}$ and $P\otimes H$ with form
$2B^{\otimes2}$, and one $P^{\otimes3}\otimes H$ with form
$B^{\otimes4}$. The integral splitting is orthogonal.

A fixed rational equivariant splitting under
$\mathrm{SL}_2\times\mathrm{SL}_2$ gives

$$
 \mathbf1^5\ \oplus\ (\operatorname{Sym}^2 P)^3\
 \oplus\ (P\otimes H)^5\
 \oplus\ (\operatorname{Sym}^3P\otimes H).
 \tag{3}
$$

Indeed $P^{\otimes3}$ is the symmetric cube and two standard
copies, by the two alternating contractions and symmetrization.
The four blocks are mutually orthogonal by invariance.
Their positive fixed dimensions are $5,3,10,4$. The tensor
pairing is positive definite on the fixed subspace and in
each block is a fixed positive multiplicity form times the
standard pairing there. The actual lattice is between fixed
integral and fixed fractional multiples of the split model,
where we use symmetric integral tensors, integral tensor
products and the standard trivial lattice. All these comparisons
are uniform at the centers. Use $R=\sqrt L\ge1$ below.

A nonzero symmetric-square coordinate determines $z$ by a
unique primitive positive definite $M$, exactly as in the
[one-center proof](geometric.md). Its matrix ray is
$gg^t$ for $z=gi$ and $J_z=MB/\sqrt D$. At such a center the
fixed integral line is $\mathbb Z M$, of squared step $2D$
in the unscaled pairing.

A mixed coordinate in $P\otimes H$ is an integral matrix
$A:P\to H$ after alternating duality, allowing a fixed common
denominator in (3). Its fixed equation and unscaled square
are

$$
 AJ_z=J_w A,\qquad Q(A)=2\det A .
$$

Every nonzero fixed $A$ is orientation-preserving and determines
$w$ from $z$. Two independent rational intertwiners $A_1,A_2$
determine both. Indeed $A_1^{-1}A_2$ is a nonscalar rational
element of the centralizer $\mathbb R+\mathbb R J_z$.
Its traceless part recovers the ray of $J_z$ up to the sign
fixed by orientation. Thus $z$ has matrix $M$ and $w$ has
matrix $N$ as above, with $DE$ square by conjugation. Conversely
when $DE$ is square, the fixed equation is rational and has
real dimension two. Its integral solutions form a rank-two
lattice $\mathcal H$ of covolume $\asymp\sqrt U$ by §2.
These are exactly the centers with a common imaginary quadratic
field, since the field of the point for $M$ is
$\mathbb Q(\sqrt{-D})$.

Independent mixed coordinates therefore yield isolated pairs.
Each ordered orbit of centers gives $36/(h_Mh_N)$ points
on the product of level-two curves. The projective level
group is torsion-free of index six in each factor. At each
actual base point we count the full fixed lattice in its fibre,
so there is no division for opposite signs of a tensor.

## 2. The exact covolume

Here is the determinant computation for the integral splitting.
The following determinants use unscaled pairings on the fixed
sublattices.

| Sector | Determinant | When to omit the displayed power of 2 |
|---|---:|---|
| $P^{\otimes2}$ | $2^2D$ | $M$ even |
| $P\otimes H$ | $2^2U$ | both even |
| $P^{\otimes3}\otimes H$ | $2^8 U^3 V$ | both even |

To prove it work locally at a prime $p$. Whenever the primitive
form represents a unit it can be diagonalized by an integral
determinant-one change of basis, with entries a unit and
the determinant divided by that unit. This applies at odd
primes by polarization, and at two unless the form is even.
Write $d=\operatorname{ord}_p D$, $e=\operatorname{ord}_p E$,
which have the same parity. For two diagonalized forms, each
word goes to its complementary word under the tensor Weil
operator. If a word has excess $k$ of first over second letters
in $P$ and excess $l$ in $H$, its multiplier has valuation
$(kd+le)/2$ from the diagonal formulas. A pair of words gives
a single primitive fixed line by starting with the word of
nonnegative multiplier valuation. Its square has valuation
$\operatorname{ord}_p 2+|kd+le|/2$, since complementary
words pair by units. Distinct pairs are orthogonal.

For the mixed square the additional valuations sum to
$\max(d,e)$. For the fourfold tensor use $l=1$ and
$k=3,1,-1,-3$ with multiplicities $1,3,3,1$. This gives
$\max(3d,e)+3\max(d,e)$. The pure square similarly gives $d$.
All the even tensor operators used are rational at these
centers, so these local kernels compute the valuations of
the saturated integral fixed lattices.

At two an even form has odd determinant and its product with
$B$ is the identity modulo two. When all participating
forms are even, the tensor involution is integral and
congruent to the identity modulo two. Both projectors are
integral and their orthogonal direct sum unimodular, proving
the omissions in the table.

When just one participating form is even, pair complementary
words in the diagonalized slots, taking the whole lattice of
the even slots along with each word. The operator between
the two blocks is a scalar of valuation $(kd+le)/2$ times
an integral invertible matrix, since only the diagonalized
slots can contribute a nonzero valuation. The blocks are
isotropic and pair perfectly. The fixed lattice is the graph
from the block with nonnegative multiplier valuation. Its
Gram matrix is twice the cross pairing with that map, since
the involution is self-adjoint. Hence the preceding valuation
per word pair still applies with multiplicity the size of
each block. This proves all cases of the table.

Scaling each of the six square-sector forms by two multiplies
its rank-two determinant by four. Multiplying also by 12
from the trivial integral block gives total determinant
$3\cdot2^{2j}D^3 U^6 V$. The fixed rank is 22. Thus its ball
volume contribution at each center is precisely the summand
of (2) times $R^{22}$ before the level multiplicity.

## 3. Uniform summation of the main contribution

Call the case with nonzero symmetric-square projection and
mixed span two the main case. These conditions refer to the
three and five coordinates in (3), respectively. At a fixed
CM pair write $\lambda_1\le\lambda_2$ for the successive
minima of $\mathcal H$ in its positive metric, and put
$A_0=\max(\sqrt D,\lambda_2)$. A shortest-vector basis with
the second vector reduced modulo the first has angle bounded
away from 0 and $\pi$, with lengths comparable to the minima.
Thus $\lambda_1\lambda_2\asymp\sqrt U$ and $A_0\ll\sqrt U$
since $\lambda_1\gg1$. A main label requires $A_0\le cR$ for
a fixed $c\ge1$, by the fixed denominators and metric comparison.

Project the rank-22 fixed lattice onto the symmetric squares
and mixed coordinates in (3). Its image $\Pi$ of rank 13 is
between fixed multiples of
$(\mathbb Z M)^3\oplus\mathcal H^5$, with
$\operatorname{covol}(\Pi)\asymp D^{3/2} U^{5/2}$.
Its covering radius is $O(A_0)$ by the product basis.
The orthogonal kernel lattice has rank nine and minimum
length bounded below, by positivity and integrality.
Image and kernel covolumes multiply to the full covolume.
For $A_0\le cR$ the count in any image ball of radius
$r\le R$ is

$$
 \frac{\operatorname{vol}_{13}(r)}
      {\operatorname{covol}(\Pi)}
 + O\left(\frac{A_0 R^{12}}{D^{3/2}U^{5/2}}\right),
$$

by comparing the cells around its points to the ball with
radius changed by the covering radius. Here
$\operatorname{vol}_n(r)$ is Euclidean ball volume.

First count all labels in the fixed lattice. In each
kernel fibre use [the uniform translated ball estimate](geometric.md#summing-with-uniform-error)
in dimension nine. The total error is
$O(R^8 R^{13}/(D^{3/2}U^{5/2}))$ by the image estimate.
For the kernel volume terms integrate the image count
over the kernel ball, using the residual radius. Division
by the kernel covolume costs a bounded factor by packing,
so the error is $O(A_0 R^{21}/(D^{3/2}U^{5/2}))$. This
gives the asserted full volume contribution with this error.

To restrict to the main case, bound the three coefficients
of $M$ by $O(R/\sqrt D)$, and the two rows of the five
mixed coordinates in a reduced basis by $O(R/\lambda_i)$,
all on fixed fractional grids. Every one of these scales is
bounded below since $A_0\le cR$. Vanishing of a specified
symmetric-square coefficient or of the first two columns'
minor costs a factor $O(A_0/R)$ against the product of
box sizes. This follows by the polynomial grid bound for a
nonzero polynomial, applied on the full enclosing grid with
shortest side $\gg R/A_0$. Multiplying by $O(R^9)$ possible
kernel labels per image point absorbs both exclusions into
the same error. Excluding a specific zero coefficient or
minor is only used to bound the bad set from above.

It follows that the error at this pair, even expressed using
just $D,E$, is
$$
 O\left(\frac{R^{21}}{D^{3/2}U^2}\right).
 \tag{4}
$$
For $A_0>cR$ use zero main labels and charge the whole ball
volume to the error. The kernel covolume bound and
$\sqrt U\gg R$ give (4) again.

There are $O(X^{3/2})$ matrices modulo congruence up to
determinant $X$, as in [the reduction argument](geometric.md#summing-with-uniform-error).
In dyadic ranges $D\asymp X,E\asymp Y$ the sum of the weights
in (4) is $O(Y^{3/2}/\max(X,Y)^2)$. This is summable over
both dyadic variables, even without the square-class constraint.
Thus (4) gives the required total $O(R^{21})$ error for the
main case.

## 4. When the symmetric squares vanish but the mixed span is two

These pairs are still isolated at CM centers. Since
$\lambda_2\ll R$ one has $U\ll R^4$. Each of the five mixed
coordinates allows $O(R^2/\sqrt U)$ choices using a reduced
basis, with denominators as in (3). The remaining kernel
contributes $O(R^9)$ by packing. This gives
$O(R^{19}U^{-5/2})$ at the center. In a dyadic interval
$\max(D,E)\asymp X$ there are $O(X^3)$ pairs of centers and
$U\gg X$. Summing $O(R^{19}X^{1/2})$ up to $X\ll R^4$
costs $O(R^{21})$ in all.

## 5. Lower mixed span, including all possible nonisolated cases

We count in products of full modular domains, allowing a bounded
number of level and sign choices. For clarity, for a given flat
label the set of centers upstairs is connected if nonempty.
For each variable two half turns at distinct centers have
quotient conjugate to a positive diagonal matrix, with the two
centers on the axis. In the product the quotient of two fixing
Weil operators fixes the tensor. It is diagonalizable with
positive eigenvalues, so all its real powers fix it. In each
coordinate its power of exponent $s/2$ carries the first
center along the joining geodesic, reaching the second at
$s=1$. This is immediate for two imaginary centers by the
diagonal formula. Conjugating the first Weil operator by this
path gives fixing operators throughout. Thus counting labels
meeting these domains suffices for an upper bound on components.
Equivalently one may use that flat labels are locally discrete
and the group of markings has bounded index in the product
of the full modular groups. All estimates below are upper
bounds, so duplications at domain sides are harmless.

### A tensor bound at two cusps

We use only the tensor words $P\otimes H$ and
$\operatorname{Sym}^3 P\otimes H$. Write $r=1,3$ respectively
and $b=2(r+1)$ for the dimension. The number of labels in a
fixed fractional tensor lattice of length at most $S\ge1$
which are fixed at some pair of reduced centers is
$$
 O\left(S^b\log^{b/2}(2S)\right).                          \tag{5}
$$

Here length at a fixing center means the square root of the
positive tensor pairing. To see this choose
$z=x_1+i y_1,w=x_2+i y_2$ with $|x_j|\le1/2$ and
$y_j\ge\sqrt3/2$. A label is $v=n a v_0$ where $v_0$ is
fixed at $(i,i)$ with all entries $O(S)$, $a$ acts by
$\operatorname{diag}(\sqrt{y_j},1/\sqrt{y_j})$ on each
variable and $n$ is the upper unipotent translation by the
$x_j$. In the symmetric word basis the weights of $a$ are
$$
 u=y_1^{(r-2i)/2}y_2^{(1-2j)/2},
 \qquad 0\le i\le r,\quad 0\le j\le1 .
$$
Here $i,j$ count second letters. Each coordinate of weight
$u$ in $n$ or $n^{-1}$ receives terms only from weights
$\le C u$ with bounded coefficients for fixed $C$, since
second letters can only be replaced by first letters.
Thus $|v_u|\ll Su$ (indexing by words also for coincident
weights). For $u<c_0/S$ and sufficiently small fixed $c_0$,
**all** entries feeding $(n^{-1}v)_u$ must vanish by
discreteness of the grid. Hence $(v_0)_u=0$. At the imaginary
centers complementary words agree up to sign, so $(v_0)_u$
also vanishes for $u>S/c_0$. It follows that every entry of
$v$ is $O(S^2)$.

For a complementary pair of weights $u,1/u$, sort the larger
weight into dyadic intervals from 1 to $S$, with one last
interval beyond $S$. The bounds $O(Su), O(S/u)$ and the
cap $O(S^2)$ give $O(S^2)$ lattice choices for the pair in
each interval, also when the smaller entry has only boundedly
many choices. Taking the product proves (5).

### Applying the bound

If the five mixed labels span just one rational line, take
a primitive integral generator and write the labels as
fixed-denominator multiples of it. For generator length in
a dyadic range $S\asymp 2^k$ up to $O(R)$, the five
multipliers allow $O((R/S)^5)$ choices. By (5) the number
of generators there is $O(S^4\log^2(2S))$. Summing gives
$O(R^5)$ mixed tuples in total, also including the zero tuple.

The symmetric-square tuple has $O(R^3\log(2R))$ choices.
Indeed if nonzero then $D\ll R^2$ and its coefficients have
$O((R/\sqrt D)^3)$ choices at a given reduced form. Sum by
the dyadic matrix bound. If the mixed and symmetric-square
tuples are both nonzero they determine both centers. The
last block of (3) then costs just $O(R^4)$ by packing on
its fixed four-space. Including the $O(R^5)$ trivial choices
gives $O(R^{17}\log(2R))$ in this case.

When at least one tuple vanishes, (5) bounds the last block
by $O(R^8\log^4(2R))$. The remaining nontrivial tuple costs
$O(R^5)$ or less, so all these cases cost at most
$O(R^{18}\log^4(2R))$. This also bounds the total number of
nonisolated components. In particular all the cases omitted
from the main term fit within the error of (1), proving
the two asymptotics.

## 6. Reproducing the constant

Let $m(D)$ count primitive reduced forms of determinant $D$
weighted by $6/h_M$. The bounds
$$
 m(D)\le18D,\qquad \sum_{D\le X}m(D)\le48 X^{3/2}
$$
follow from reduction. Indeed $a$ in the first diagonal slot
is at most $2\sqrt{D/3}$, with at most $a+1$ choices of
off-diagonal entry and the last diagonal then determined.
For the cumulative bound use [the earlier box](geometric.md#summing-with-uniform-error).
Write $D=du^2$ with $d$ square-free.

Truncate the sum in (2) after its prefactor to $D,E\le X$.
Its positive tail is at most

$$
 \frac{54}{X^3}
 +\frac{45}{256X^2}
 \sum_{D=du^2\le X}\frac{m(D)}{d^2u^3}.
 \tag{6}
$$

Indeed for $D>X$ the denominator is at least
$128D^3\max(D,E)^3$. Summation over $E$ with multiplicities
gives $\sum_E m(E)/\max(D,E)^3\le96D^{-3/2}$ by integrating
the cumulative bound against $3s^{-4}$ from $D$ to infinity.
Similarly $\sum_{D>X}m(D)D^{-9/2}\le72X^{-3}$, giving the
first term. For $D\le X<E$ use the denominator lower bound
$128D^{3/2}E^{7/2}$. One needs $E=dv^2$, so
$$
 \sum_{\substack{E>X\\ E=dv^2}}\frac{m(E)}{E^{7/2}}
 \le 18 d^{-5/2}\sum_{v>\sqrt{X/d}}v^{-5}
 \le \frac{45}{2\sqrt d\, X^2},
$$
by the first summand and an integral. This gives (6).

Run **python research/f02/pairs.py** with the SageMath
Python environment and SymPy used by [verify.py](verify.py).
The script takes saturated integer kernels directly on all
297 ordered pairs through determinant 24 with square product
and checks the three determinants and their combination.
The counts by parity (neither, just $N$, just $M$, both even)
are 234, 23, 23 and 17. For the constant it aggregates by
determinant and parity, sums 99,012 ordered pairs of determinants
through $X=16384$ and applies (6). The product $D^3 V$ is a
square by the common square class. All rounding uses integer
division with directed errors at scale $10^{24}$. This checks
the arithmetic and the truncation, leaving independent review
of the proof of (1) open.
