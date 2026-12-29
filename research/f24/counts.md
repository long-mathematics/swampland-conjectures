# Global counts on the whole open pencil

Keep the [notation and counting convention](README.md). This is a
deduction from the unconditional base-point estimate (2) there and
elementary geometry of numbers, with the
[rank paper, §§5–6](../../papers/hodge-rank.tex) supplying the uniform
shell estimates. We spell out the changes needed for a translated
lattice. We do not assume finiteness of all exceptional parameters.

## 1. The rank-one counts

Let $\mathcal H$ be the parameters with nonzero invariant integral
Hodge lattice. Write $v_s$ for a generator of that lattice and
$m_s=\sqrt{Q(v_s,v_s)}$. Then

$$
 \#\{s\in\mathcal H:m_s\le R\}\ll_\varepsilon R^\varepsilon,\qquad
 \sum_{m_s>R}m_s^{-\alpha}\ll_{\alpha,\varepsilon} R^{-\alpha+\varepsilon}
 \quad(\alpha>0,\ R\ge1). \tag{3}
$$

The second estimate follows by dyadic summation, reducing
$\varepsilon$ if necessary. Let $\mathcal H_+$ consist of those
$s\in\mathcal H$ for which $v_s/2\in F+M_s$. An invariant shifted
Hodge flux is an odd multiple of $v_s/2$ there, and exists nowhere
else. Indeed doubling it gives an integral multiple of $v_s$,
which must be odd since $F$ is nonintegral. This is a stronger
condition than the projected-line filter for mixed fluxes.

With $B(G)\le T$ the counts of nonzero invariant Hodge fluxes are

$$
\begin{aligned}
 N_{\rm int}(T)
 &=\sum_{s\in\mathcal H}2\left\lfloor\frac{\sqrt{2T}}{m_s}\right\rfloor
 =\sqrt{8T}\sum_{s\in\mathcal H}\frac1{m_s}
   +O_\varepsilon(T^\varepsilon),\\
 N_{\rm shift}(T)
 &=\sum_{s\in\mathcal H_+}2\left\lfloor
      \frac{1+\sqrt{8T}/m_s}{2}\right\rfloor
 =\sqrt{8T}\sum_{s\in\mathcal H_+}\frac1{m_s}
   +O_\varepsilon(T^\varepsilon).
\end{aligned}
$$

The first uses the unshifted lattice. In each case truncate at the
largest contributing length, round at cost $O(1)$ per parameter
and apply (3) to the tail. Both constants are positive. At Fermat
$m_0^2=486$ and $v_0/2=F$ up to sign by the [integral calculation](lattice.md).
At $T=435/4$ this one parameter contributes zero unshifted and
two shifted invariant fluxes. Under the additional finiteness input
the sums are finite and the rounding errors are $O(1)$.

## 2. All shifted fluxes, including mixtures

Write $\mathcal P$ for the parameters with at least one shifted
primitive Hodge flux. For each $s\in\mathcal P$, choose one such
flux $G_s$, put $\Lambda_s=L_s\cap H^{2,2}$ and write $r_s$ and
$\Delta_s$ for its rank and covolume in its real span for $Q$.
The shifted fluxes at $s$ are exactly $G_s+\Lambda_s$. This is
a translate **in that span**, as $2G_s\in\Lambda_s$.
By the half-integral pairing, $\mathcal P\subset\mathcal H$.

The maximum rank is $r=1751$. The primitive Hodge number gives
the upper bound. At Fermat the whole middle-type subspace is
rational. The eigenlines are indexed by sextuples in
$\{1,\ldots,5\}^6$ summing to 18, and the only nonidentity
Galois action on the characters takes each entry $a$ to $6-a$.
This preserves the sum. The sum of the corresponding character
projectors is therefore rational. Counting gives 1751, in
agreement with [Braun et al., §2 and Theorem 1](https://arxiv.org/abs/2401.00470v2).
Fermat lies in $\mathcal P$.

Let $N_{\rm all}(T)$ count the shifted pairs of charge at most $T$.
Then, with $\omega_r$ the Euclidean unit-ball volume,

$$
 N_{\rm all}(T)=
 \omega_r(2T)^{r/2}\sum_{s\in\mathcal P,\ r_s=r}\Delta_s^{-1}
 +O_\varepsilon(T^{(r-1)/2+\varepsilon}). \tag{4}
$$

To prove this, write $\lambda_j$ for the successive minima of
an integral positive lattice of rank $j$ when only its last
minimum is needed. Minkowski's second theorem and minimum at least
one give $\Delta\gg_j\lambda_j$. The number of points of any
translate in a ball of radius $R\ge1$ in the span is

$$
 \omega_j R^j/\Delta+O_j(R^{j-1}).
$$

If $\lambda_j>2R$ the points lie in a proper affine subspace,
so packing suffices, and the main term is also $O_j(R^{j-1})$.
Otherwise $j$ independent vectors of length at most $\lambda_j$
bound the covering radius by $j\lambda_j/2$. The volume of a
boundary layer of this thickness divided by $\Delta$ gives the
claim using the translated Voronoi cells.

For $\Lambda_s$ any full set of independent vectors must include
one with nonzero invariant projection, since $v_s\in\Lambda_s$.
Multiplying its projection by 1296 gives a nonzero integral Hodge
vector of length at least $m_s$. Thus
$\Delta_s\gg\lambda_{r_s}\ge m_s/1296$, with the first constant
depending only on the rank. By (1), we need only sum over
$m_s\le1296\sqrt{2T}$. The number of such parameters, the tail
of the main term and all lower ranks are controlled by (3).
This proves (4), including absolute convergence and positivity.

## 3. Exact charge and the affine shift

The primitive lattice $L$ is even. For instance at Fermat the
Pham generators all have square two by the intersection polynomial,
so all integral combinations have even square. Evenness transports.
For any $G=F+x$ with $x\in L$,

$$
 B(G)=243/4+Q(F,x)+Q(x,x)/2\ \in\ \mathbb Z+3/4.
$$

For $s\in\mathcal P$ form the integral lattice

$$
 D_s=2\Lambda_s+\mathbb Z(2G_s)\subset\Lambda_s.
$$

It consists of two cosets of $2\Lambda_s$. The first has squares
zero modulo eight. The other has squares six modulo eight and
consists exactly of doubles of shifted Hodge fluxes. Hence for
$n=8T\equiv6\bmod8$ the exact charge count is

$$
 A(T)=\sum_{s\in\mathcal P}r_{D_s}(n),\qquad
 r_D(n)=\#\{x\in D:Q(x,x)=n\}.
$$

This identity would fail for an unrestricted sum over both residue
classes. In particular many parameters may carry small unshifted
vectors in the complementary summand.

Let $\Delta(D)$ denote the covolume and $\beta_{D,p}(n)$ the local
density, the limit of $p^{-a(r-1)}$ times the number of solutions
modulo $p^a$ in a rank-$r$ lattice. Put $\eta=(r-4)^2/(8r^2)$.
On the indicated progression,

$$
 A(T)=
 \frac{\pi^{r/2}n^{r/2-1}}{\Gamma(r/2)}
 \sum_{s\in\mathcal P,\ r_s=r}
 \frac{\prod_p\beta_{D_s,p}(n)}{\Delta(D_s)}
 +O_\varepsilon(n^{r/2-1-\eta+\varepsilon}). \tag{5}
$$

Here are the details of summing the uniform lattice estimates.
For rank $j$ put $\lambda=\lambda_j(D_s)$. The same projection
argument gives $\lambda\ge m_s/1296$ because $2v_s\in D_s$, so
(3) holds with these last minima as well. At $n\equiv6\bmod8$,
every contributing parameter has $m_s\le1296\sqrt n$ by projecting
a representing vector. There are $O_\varepsilon(n^\varepsilon)$
such parameters.

The shell and Poisson lemmas in [§§5–6](../../papers/hodge-rank.tex)
give uniformly for $j\ge3$ the bound

$$
 r_{D_s}(n)\ll_{j,\varepsilon} n^{j/2-1+\varepsilon}
              (\lambda^{-1}+n^{-1/2}),
$$

and $O_\varepsilon(n^\varepsilon)$ in lower ranks. For $j=r$
the Poisson lemma gives the single-lattice main term of (5) with
error $O_r(\lambda^r n^{r/4})$ and bounds the coefficient
$\Delta(D_s)^{-1}\prod_p\beta_{D_s,p}(n)$ by
$O_r(\Delta(D_s)^{-1+4/r})$. In particular the series converges
absolutely and uniformly by (3). Split at
$\lambda=n^\delta$, $\delta=(r-4)/(8r)$. Below the cutoff sum the
Poisson errors, giving $O_\varepsilon(n^{r/4+r\delta+\varepsilon})$.
Above it the shell bound costs
$O_\varepsilon(n^{r/2-1-\delta+\varepsilon})$ on active points,
and the tail of the main terms costs
$O_\varepsilon(n^{r/2-1-\delta(1-4/r)+\varepsilon})$ on all points.
Lower ranks fit the error. This proves (5).

## 4. No missing large charges on the permitted progression

The Fermat summand alone has local density product uniformly
bounded below on $n\equiv6\bmod8$. We give short witnesses.

**Odd primes.** At odd $p$ one has
$D_0\otimes\mathbb Z_p=\Lambda_0\otimes\mathbb Z_p$.
Use the planes of [§1](README.md). The three differences of
$P_{000}$ with $P_{100},P_{010},P_{001}$ have Gram matrix

$$
 \begin{pmatrix}50&30&30\\30&50&30\\30&30&50\end{pmatrix}.
$$

The three differences $P_{000}-P_{111}$, $P_{222}-P_{333}$,
$P_{444}-P_{555}$ have Gram matrix $42I_3$. The two determinants
have gcd eight, so at every odd prime some ternary subspace is
nondegenerate modulo $p$. It contains a hyperbolic plane over the
finite field, hence represents every residue nonsingularly,
including zero. Lifting gives a uniform positive lower bound at
each fixed odd prime. Outside primes dividing twice the determinant
of $D_0$, the standard quadratic Gauss sum bound gives
$\beta_{D_0,p}(n)=1+O_r(p^{1-r/2})$ uniformly in $n$,
as in the Poisson lemma. The product over odd primes is therefore
bounded below independently of $n$.

**The prime two.** Write $n=486+8k$. On the second coset
$2F+2u$, $u\in\Lambda_0\otimes\mathbb Z_2$, the equation becomes

$$
 g(u)=Q(F,u)+Q(u,u)/2=k.
$$

This is an integral polynomial by evenness. Put
$z=P_{000}-P_{200}$ and $y=P_{000}-P_{010}$. We have
$Q(F,z)=0$, $Q(F,y)=9$, $Q(z,z)=Q(y,y)=50$ and $Q(z,y)=30$.
At $u=0,z$, the values are $0,25$, and the derivatives in the
$y$ direction are $9,39$, both odd. Each parity of $k$ has a
nonsingular solution modulo two. In particular the $2$-adic
density is positive uniformly in $k$. Explicitly the second
coset has normalized measure $1/2$ in $D_0\otimes\mathbb Z_2$.
For $a\ge4$ a single nonsingular residue class of $u$ modulo two
gives probability at least $2^{-r}2^{-(a-4)}$ of satisfying the
equation modulo $2^{a-3}$, conditional on that coset. Multiplying
by $2^a/2$ gives $\beta_{D_0,2}(n)\ge2^{3-r}$.

All other summands are nonnegative. Equations (4)–(5) therefore
give, for all sufficiently large $T$ in the permitted progression,

$$
 A(T)\asymp T^{1749/2},\qquad N_{\rm all}(T)\asymp T^{1751/2}.
$$

The lower bound for exact charge already occurs at Fermat. None
of these asymptotics asserts that a given small admissible charge
is represented or that a flux stabilizes all moduli. The [arithmetic
check](check.py) verifies the plane pairings, both determinants,
and the two lifting calculations through modulus $2^{11}$. The
proof for all powers uses the odd derivatives.
