# A local obstruction in every residue characteristic

Let $K$ be a finite extension of $\mathbb Q_p$, $C=\widehat{\bar K}$,
and $d\ge3$. Write $n=d-2$. Consider the smooth hypersurface

$$
 X:\quad x_0^d+\cdots+x_{d-1}^d = m x_0\cdots x_{d-1}
 \quad\text{in }\mathbb P^{d-1}_K.
$$

Let $J$ be the group of diagonal $d$th roots of unity of product
one, modulo common scalars. Enlarge $K$ to include these roots.
For $\ell\ne p$ let $V$ denote the $J$-invariants in primitive
$H^n_{\mathrm{et}}(X_{\bar K},\mathbb Q_\ell)$.

**Claim.** If $|m|>1$, the logarithm $N$ of local unipotent
monodromy on $V$ has a **single Jordan block of length $d-1$**.
This includes $p\mid d$. Passing to any finite extension or making
a Tate twist does not change the block size.

The proof uses a sphere in the analytic space, Berkovich's weight-zero
comparison and Scholze's weight–monodromy theorem. It does not
require a semistable model of the pencil over $\mathbb Z_p$.
This is a research proof pending independent review.

## 1. A section over the simplex boundary

Put $t=1/m$ and normalize the additive valuation by $v(t)=1$.
For a point of $X_C^{\rm an}$ take the absolute values of its
homogeneous coordinates normalized to have maximum one.
Equivalently, subtract the minimum of the valuations from each
valuation, giving $b_i\in[0,\infty]$ with $\min b_i=0$. Put

$$
 \Delta=\{a_i\ge0:\sum a_i=1\},\qquad
 r_i=\frac{\min(b_i,1)}{\sum_h\min(b_h,1)}.
$$

The equation $\prod x_i=t\sum x_i^d$ implies $\sum b_i\ge1$,
even if a coordinate is zero. Thus the denominator is at least
one. The resulting map $r:X_C^{\rm an}\to\partial\Delta$ is
continuous, including on coordinate hyperplanes by truncation,
and is invariant under $J$.

Here is a continuous section. For $a\in\partial\Delta$ choose
$k,j$ with $a_k=0$, $a_j\ge1/d$. Set $x_k=1$. Give the $d-2$
variables $x_i$, $i\ne k,j$, the multiplicative Laurent Gauss norm
with $|x_i|=|t|^{a_i}$. In the completion of that rational function
field put

$$
 P=\prod_{i\ne k,j}x_i,\qquad B=1+\sum_{i\ne k,j}x_i^d .
$$

By the Gauss rule $|B|=1$, and $|t/P|=|t|^{a_j}=R<1$. Solve

$$
 y=\frac{t}{P}(B+y^d).
$$

On the closed ball $|y|\le R$ the right hand side has norm $R$
and Lipschitz constant at most $R^d\le|t|$, by factoring the
difference of two $d$th powers. There is a unique fixed point
there. Substitution $x_j=y$ gives a point $s_{k,j}(a)$ in the
analytification with all the requested valuations. Nothing in
this calculation divides by $d$ or requires separability of
the polynomial $B$ in the residue field.

**Compatibility of the charts.** In the graded residue field
for this valuation, use capital letters for initial forms and
$\tau$ for that of $t$. Then

$$
 X_k=1,\qquad \prod_i X_i=\tau\sum_{a_i=0}X_i^d.
$$

The free $X_i$ are algebraically independent over the graded
coefficient field by the Gauss norm. One can work in ordinary
fraction fields of the associated graded domains here. If we
change $j$ to another positive-weight index $j'$, the same
relation recovers $X_{j'}$ rationally from all the new free
coordinates. Its right hand side involves neither deleted
positive-weight coordinate and is nonzero. Hence the new $d-2$
initial forms generate the same rational function field and are
again independent. If we change the zero-weight chart to $k'$,
divide the coordinates by $X_{k'}$. This is an invertible change
on the free coordinates with inverse given by the old coordinate
$k$, and the displayed relation is homogeneous. Both changes
therefore preserve the Gauss rule on the remaining free variables.
Indeed independence prevents cancellation of the lowest terms
of any nonzero Laurent polynomial. In the completed residue
field of the point the deleted coordinate is forced by the same
contraction. The corresponding iterates are Laurent polynomials in
the free variables, so the norm of every polynomial after
substitution is forced as well. This proves equality of the
analytic points on overlaps.

**Continuity.** On the closed patch $a_k=0$, $a_j\ge1/d$,
start the iteration at zero. Each iterate is a fixed Laurent
polynomial in the free variables. Its substituted norm on any
polynomial test is the maximum of a finite set of continuous
monomial norms after collecting like terms. The convergence is
uniform by the bound $|t|$ for the contraction and the bound
one on all coordinates. For a polynomial test its change in
value is bounded by the maximum coefficient norm times the
error in $y$. This proves continuity in the Berkovich topology.
The finitely many closed patches cover $\partial\Delta$, and
compatibility gives one continuous map $s$. Since $b_i=a_i$
at its image, $r\circ s$ is the identity.

## 2. From the sphere to monodromy

The simplex has dimension $d-1$, so its boundary is $S^n$. Thus

$$
 0\ne r^* H^n_{\rm sing}(S^n,\mathbb Q_\ell)
 \subseteq H^n_{\rm sing}(|X_C^{\rm an}|,\mathbb Q_\ell)^J .
$$

Injectivity follows by pulling back along $s$. Invariance follows
from $r$, without any equivariance requirement on the section.

By [Berkovich's weight-zero comparison](https://doi.org/10.1155/S1073792800000362),
also recorded in [Vezzani, formula (1) and §5](https://arxiv.org/abs/1708.04284v1),
singular cohomology here gives the weight-zero part of étale
cohomology, functorially for the automorphisms of $X$. This gives
a weight-zero Frobenius eigenvalue in the $J$-invariants. The
ambient middle summand, when present, has weight $n>0$, so the
eigenvalue occurs in $V$.

The smooth projective hypersurface is geometrically connected
and a complete intersection in the smooth projective toric variety
$\mathbb P^{d-1}$. Thus [Scholze, Theorem 9.6 and Conjecture 9.3](https://arxiv.org/abs/1111.4914v1)
apply. Use untwisted middle cohomology and center the monodromy
filtration at zero. On $\operatorname{gr}^N_i$ the Frobenius weight
is $n+i$. This holds on $V$ too, since the invariant primitive
projector splits the representation and the filtration respects
direct sums. The weight-zero eigenvalue forces
$\operatorname{gr}^N_{-n}V\ne0$. Consequently $N^n\ne0$ by the
isomorphism from grade $n$ to grade $-n$.

Finally $\dim V=d-1=n+1$. One can compute it on the complex
Fermat fibre by smooth base change, comparison and the residue
description of primitive cohomology. The exponents range from
$0$ to $d-2$ and invariance under $J$ requires them all equal.
There is one such monomial in each Hodge grade. This calculation
also applies to the geometric fibre under consideration by
characteristic-zero base change along the smooth pencil. Thus
$N$ is one block. Finite extension only rescales the logarithm
by a nonzero scalar, and the $\ell$-adic cyclotomic character
is unramified here.

## 3. Consequences for rational projectors

Every endomorphism commuting with some open subgroup of local
Galois commutes with $N$. For a single block its centralizer
is $\mathbb Q_\ell[N]$, as is seen by applying an endomorphism
to a cyclic vector. This local algebra has no idempotents other
than zero and one. In fact every semisimple $\mathbb Q_\ell$-subalgebra
containing the identity consists of scalars. The kernel of taking
the constant term on that subalgebra is a nilpotent two-sided
ideal, hence zero.

This also excludes a potentially fixed nonisotropic vector in any
Tate twist with invariant pairing, by the projector onto its
span. A fixed **isotropic** line by itself would not contradict
the centralizer calculation. The argument rules out splittings.
It does not say the local representation is irreducible.
