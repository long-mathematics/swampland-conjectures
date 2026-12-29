# Cusp heights of isolated Legendre fluxes

**F02 and F09 research theorem, pending independent review.**
For a given square bound, how deep toward the boundary must a
search look? We give the joint range of cusp heights up to a
bounded factor in each variable. Its logarithmic shape is a
computable finite union of rational polytopes. This works for
both integral Hodge pairs and integral self-dual pairs.
The [Hodge exponents](hodge.md) have a closed formula.

## 1. Setting and results

Take $N\ge2$ elliptic factors in $k$ groups of sizes
$m_1,\ldots,m_k$, all positive. Use the family
$$
 \prod_{j=1}^k E_{\lambda_j}^{m_j}\ \longrightarrow\
 (\mathbb P^1-\{0,1,\infty\})^k
$$
with independent Legendre parameters and the principal
product polarization $\Theta$. Work in **all** integral primitive
cohomology of degree $2p$, $1\le p\le N/2$, with square
$$
 Q(v)=(-1)^p\int v^2\,\frac{\Theta^{N-2p}}{(N-2p)!}.
$$
Use $0<Q(v)\le L$ for $L\ge2$. A pair is a point together
with a class $v$ there. Isolation is tested for that locally
constant label. We consider either type $(p,p)$ or the full
fixed space of the Weil operator. Every Hodge pair is
self-dual and the isolation tests agree on Hodge pairs.

Use a reduced period $z_j=x_j+i y_j$, with $|x_j|\le1/2$
and $|z_j|\ge1$, after the full modular group. Keep track
of the level marking separately. Set $t_j=\max(1,y_j)$,
the capped-below cusp height, independent of side ties.
Let $\mathcal H(L)$ be the set of vectors
$(\log t_1,\ldots,\log t_k)$ realized by isolated pairs.

**Joint shape theorem.** In either counting problem one can
compute a finite union $P$ of bounded rational polytopes in the
nonnegative orthant such that for an effective $C$ and all
sufficiently large $L$,
$$
 \mathcal H(L)\subseteq (\log L)P+[-C,C]^k,\qquad
 (\log L)P\subseteq \mathcal H(L)+[-C,C]^k.                \tag{1}
$$
If $P$ is empty there are no isolated pairs at any budget.
All lower examples can have purely imaginary periods and
even belong to the isogeny class of the square elliptic curve.
In particular for nonempty $P$ the sharp exponent of the
largest possible $t_j$ is $\max_{b\in P} b_j$, a rational
number. The ratio of the largest height to that power of $L$
is bounded above and below by positive constants.

For primitive fourth cohomology of four factors we get the
following **sharp individual exponents**, in order of the
groups. A separate example may maximize each coordinate.

| Group sizes | Self-dual | Hodge |
|---|---|---|
| 4 | $1/2$ | $1/2$ |
| 3, 1 | $1,\ 5/2$ | $1,\ 3/2$ |
| 2, 2 | $3/2,\ 3/2$ | $3/2,\ 3/2$ |
| 2, 1, 1 | $2,\ 4,\ 4$ | $2,\ 5/2,\ 5/2$ |
| 1, 1, 1, 1 | $5,\ 5,\ 5,\ 5$ | $5/2,\ 5/2,\ 5/2,\ 5/2$ |

For either column an upper bound valid for every $L\ge2$
is $t_j\le ((5/4)^4 L)^{b_j}$ with $b_j$ as in the table.
Thus the four-variable self-dual search can require a nome as
small in absolute value as $\exp(-cL^5)$ for some $c>0$.

## 2. Exact tangent test

The integral sectors and their primitive equations are described
in [the primitive lattice calculation](../f22/elliptic.md#5-the-primitive-integral-lattice).
A sector consists of an even number $r$ of first cohomology
slots, and coefficients indexed by $(p-r/2)$ point classes
on the other slots. With all degrees one the contribution
to $Q$ is the sum of the tensor pairings of the coefficients
with themselves. The computation applies to arbitrary primitive
classes before imposing any Hodge condition. At the central
point $(i,\ldots,i)$ the resulting form on self-dual classes
is the sum of **all squared word coordinates**, using the point
class indices too. Indeed the Weil operator on the words is
the tensor product of the standard alternating matrices
$B=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$.
This is also the matrix of the tensor pairing. On the fixed
subspace it acts as the identity.

Use the standard representation in each first cohomology slot,
using alternating duality if necessary. For each variable take
$$
 g_j=\begin{pmatrix}\sqrt{y_j}&x_j/\sqrt{y_j}\\
                     0&1/\sqrt{y_j}\end{pmatrix}.
$$
This takes $i$ to $z_j$. Write $g$ also for the action of the
tuple on cohomology and put $h=g^{-1}v$. Then $h$ is self-dual
at the center and $\|h\|^2=Q(v)$ in these coordinates.

In the frame at the center vary the point by $\exp X$,
where each $X_j$ is a real traceless symmetric two-by-two
matrix. These give local real analytic coordinates. Write
$T_X$ for the sum of the actions in the individual slots.
It is symmetric in the Euclidean metric, and the central
Weil operator conjugates it to $-T_X$. Self-duality of $h$
at the new point is equivalent to
$$
 \exp(2T_X)h=h,\qquad\text{equivalently}\qquad T_X h=0.    \tag{2}
$$
The equivalence follows from the real spectral theorem.
The same linear map, times a nonzero scalar or an invertible
operator, is the derivative of the self-duality equation.

If $h$ is Hodge at the center then $T_X h=0$ implies it stays
Hodge, because $\exp(-T_X)h=h$. The Hodge equations imply
self-duality, also to first order. Indeed on a real class
their conjugates vanish as well, so all components outside
the middle vanish to first order. Thus the real derivative
kernels agree. At the center the Hodge condition on a sector
is the kernel of the sum of the single-slot actions of $B$.
These are rational linear tests.

This proves that the germ at a solution in either problem is
smooth as a real set, with tangent kernel described by (2).
In particular isolation is exactly rank $2k$ of $X\mapsto T_Xh$.
Every isolated root is simple. The real analytic equations
generate the maximal ideal there by the inverse function
theorem, and for the Hodge problem the holomorphic equations
also have full complex rank $k$. These assertions concern the
independent period variables. Ramified pullbacks need not
preserve them.

## 3. Logarithmic inequalities from integrality

In a word use signs $+$ and $-$ for the first and second
basis vector respectively. Let $w$ be the vector of sums of
these signs in the groups, using only first cohomology slots.
Set
$$
 u_w(t)=\prod_j t_j^{w_j/2},\qquad R=\log((5/4)^{2p} L).
$$
For every **nonzero word of $h$** we claim
$$
 |w\cdot\log t|\le R.                                      \tag{3}
$$
Indeed the row norms of $g_j$ are at most $\sqrt{5/4}$ times
$\sqrt{t_j},1/\sqrt{t_j}$ respectively. When $y_j<1$ use
$y_j\ge\sqrt3/2$ and $y_j+1/(4y_j)\le5/4$. Thus every word
coefficient of $v$ is bounded by
$(5/4)^{r/2}\sqrt L\,u_w(t)$ for its own weight.
If a coefficient of $h$ is nonzero, some **integral** nonzero
coefficient of $v$ feeds it under $g^{-1}$. Upper triangularity
means that its weight is coordinatewise at most $w$. Its
absolute value is at least one. This gives the lower bound
on $w\cdot\log t$. Complementary words in $h$ have the same
absolute value by self-duality, proving the upper one too.

In fact the integral label itself has the global bound
$$
 \max_\omega |v_\omega|\le
 \left((5/4)\sqrt{2/\sqrt3}\right)^{2p} L.                 \tag{4}
$$
To see this, write the action as diagonal scaling followed by
upper unipotent translation. On the support of $h$, (3)
with $r$ in place of $2p$ gives
$u_w(y)\le (2/\sqrt3)^{r/2}(5/4)^{r/2}\sqrt L$.
The unipotent tensor has row norms at most $(5/4)^{r/2}$.
Apply Cauchy–Schwarz to the scaled vector. This also covers
the constant sector, and needs no isolation assumption. In
degree four the bound is less than $4L$.

## 4. Computing and realizing the shape

Enumerate subsets $S$ of the finite list of possible weights.
Compute the rational linear space of primitive $h$ at the
center satisfying the chosen self-dual or Hodge equations,
supported on words of weights in $S$. Retain $S$ if some
$2k$-rowed minor of the map (2) is a nonzero polynomial in
the coordinates of this space. This is a finite test.
A nonzero minor is witnessed by an integral $h_S$ in the
space. For instance take an integral basis over the rationals
and evaluate at the grid $\{0,\ldots,2k\}$ for each coefficient.
The grid suffices by interpolation. The diagonal $X_j$ directions
show that every retained $S$ spans $\mathbb R^k$.

For each retained $S$ include the polytope
$$
 P_S=\{b\ge0:\ |w\cdot b|\le1\ \text{for every }w\in S\}
$$
in $P$. Spanning implies boundedness. Equations (2) and (3)
give $\mathcal H(L)\subset R P$, proving the first inclusion
of (1), with error bounded using the largest coordinate of $P$.

Conversely, choose $b\in P_S$. For an integer $n\ge2p$ let
$$
 a_j=\lfloor(n-2p)b_j\rfloor,\qquad z_j=i4^{a_j}.
$$
For every $w\in S$, $|w\cdot a|\le n$ by $\|w\|_1\le2p$.
Transport $2^n h_S$ by the diagonal $g$ to this point.
Every nonzero coefficient is the corresponding integer
times $2^{n+w\cdot a}$ and hence integral. The resulting
class is primitive, has the chosen type and isolates the
point by (2). Its square is $4^n Q(h_S)$. Choose
$n=\lfloor\log_4(L/Q(h_S))\rfloor$. For large $L$ this
works for all the finitely many $S$. The difference between
$a_j\log 4$ and $b_j\log L$ is bounded by
$$
 \log 4+b_j\big(\log Q(h_S)+(2p+1)\log 4\big).
$$
This proves (1). In particular the examples are geometric
and use no period approximation.

## 5. The four-factor self-dual column

The [exact certificate](escape.py) first ignores all
constraints on $S$ except spanning. The possible nonzero
weights come from two or four distinct slots with independent
signs. Up to sign take every nonsingular matrix $A$ of $k$
such rows, ignoring row order. If all these rows occur then
$b_j\le\sum_i|(A^{-1})_{ji}|$ by $|Ab|\le1$ coordinatewise.
The script computes the maxima by integer cofactors. The
numbers of bases are 2, 10, 13, 139 and 3361 respectively.
This gives the claimed upper bounds even before testing
the other constraints.

For each distinct coordinate up to group permutation,
the script gives one list of rows and a vector $2b$.
For each row take a realizing word, preferring fewer slots
in the initial list and then a previously unused slot set
when possible. Use a coefficient equal to the row number
starting at one, and the complementary coefficient given
by the Weil operator. In a two-slot sector multiply by the
difference of the two remaining point classes. This makes
the label primitive. All row values on $b$ are $\pm1$.
Directly at $z_j=i T^{b_j}$ for integer $T\ge1$, transport
$\sqrt T\, h$ to get an integral label of square $T Q(h)$.
The two coefficients in each word pair have acquired
factors $1,T$ in some order.

For this last test the code computes the Gram determinant of
the $2k$ columns in (2), using diagonal and off-diagonal
symmetric generators. It counts the point-class difference
only once in the tangent coordinates, which preserves rank.
All determinants are positive. In the four-variable example
the powers are $(5,2,1,3)$ and the cost is $70T$.
The spanning condition alone would give no such guarantee.
For instance the weights $(1,1),(1,-1)$ can lie in a single
two-slot tensor. Its Hodge isogeny equation can leave a curve
even though both weights occur.
