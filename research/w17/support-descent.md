# Charge support from short deformations and marginal splits

**29 December 2026.** The [null-plane calculation](null-alignment.md) and [quintic comparison](quintic-periods.md) exclude exact marginal splits for primitive targets at specified moduli. Yet formal charge pairs at those same moduli approach equality with unbounded charges, even with zero mutual Dirac pairing. Here we give sufficient conditions to exclude this mechanism for an actual spectrum saturating the supersymmetric mass bound.

We derive a **local linear bound** on charges from three qualitative hypotheses. In the Calabi–Yau case only two are needed. No estimate on the number of possible decay walls, no finiteness of the charges below any mass and no control of the final number of constituents as a function of charge are inputs. This is a conditional result about spectral continuation. In particular we do not infer the required continuation of a particle through a neutral continuum from the mass formula alone.

## 1. Hypotheses and result

Fix a marked charge lattice with a positive definite norm $H(\gamma)$ and a smooth moduli patch with a Riemannian metric. Work locally on a relatively compact coordinate ball. Let $f_x(\gamma)$ be the supersymmetry bound and $\mathcal A_x$ a set of nonzero charges realized at that bound. We use the following inputs on the ball.

1. **Mass floor.** Every $\gamma\in\mathcal A_x$ satisfies $f_x(\gamma)\ge m_*>0$, uniformly on the ball.
2. **Continuation up to splitting.** From an active charge at the start of any sufficiently short smooth path in the ball, either that charge is active at the endpoint, or at some point $y$ of the path, possibly an endpoint, it has a finite charged decomposition
$$
                \gamma=\sum_{i=1}^k\gamma_i,\qquad
       k\ge2,\qquad \gamma_i\in\mathcal A_y,\qquad
                   \sum_i f_y(\gamma_i)=f_y(\gamma).                 \tag{1}
$$
It suffices to have this alternative along the paths constructed below up to a fixed small length. The path can be followed only until its first split. The split alternative need not keep the parent active at that point.
3. **Upper test at a rank loss.** For the sixteen-supercharge case, at a rank-one active projection there is a differentiable real function on a neighborhood which lies above the bound of this charge and agrees there at the base point. For example a differentiable trial expectation for the energy in that sector, attaining the bound at the point, suffices. No uniform control of its derivative is required. One can instead assume the rank condition (5) below directly.

In the two situations in §§3–4 there is a constant $c>0$ on every smaller closed ball in the interior such that
$$
                    f_x(\gamma)\ge c H(\gamma)
                               \qquad(\gamma\in\mathcal A_x).         \tag{2}
$$
For comparison, the support property in [Gaiotto–Moore–Neitzke, (2.10)](https://arxiv.org/pdf/0807.4723v3#page=11) is an assumption on charges with nonzero index. Here the active set can also include charges with cancelling indices, provided it has the stated spectral properties.

## 2. A decreasing ratio

We use the following criterion. For a fixed charge let $b_x=f_x(\gamma)/H(\gamma)$. Suppose that whenever it is sufficiently small and the charge is active, there is a path from $x$ of length at most $C b_x$ to a point at which this charge cannot be active. Suppose the path satisfies, at **every** point $y$ on it including the end,
$$
                      b_y\le b_x-\delta\,s,                          \tag{3}
$$
where $s$ is the length from the start and $\delta>0$ is fixed. It suffices to bound the decrease from the start. No derivative inequality all along the path is necessary.

By (1) there is a split along this path. At least one child has $f_y(\gamma_i)/H(\gamma_i)\le b_y$, since $\sum H(\gamma_i)\ge H(\gamma)$. That child's mass is at most $f_x(\gamma)-m_*$ by (1), (3) and the lower bound for the other children. Continue with this child. The sum of all traversed lengths is at most the starting ratio divided by $\delta$, by telescoping. The next proposed full path also fits inside the original ball if the starting ratio is sufficiently small on the smaller ball. In particular none of the constants need change from step to step. The number of successive splits is bounded by the original mass divided by $m_*$. A last active charge would still have the small ratio and would force another split. This proves (2).

The argument allows any number of different local branches of the same charge. It also allows several splits at the very same moduli. It would not justify replacing (1) by loss of a pole into neutral radiation with the same one charged constituent.

## 3. Three-form charges with eight supercharges

Take the full local complex structure moduli of a smooth compact Calabi–Yau threefold with $h^{3,0}=1$, and use the real middle homology modulo torsion. For an electric-magnetic D3 charge $\gamma$ put $f=|Z_\gamma|$, with
$$
                 Z_\gamma(x)=a(x)\int_\gamma\Omega_x
$$
in a local holomorphic trivialization of the volume form line, with smooth nonzero complex normalization $a$. See [Denef, (2.1)–(2.12)](https://arxiv.org/pdf/hep-th/0005049v2#page=3). When $H(\gamma)=1$ on the **real** unit sphere and $Z_\gamma(x)=0$, the differential of $Z_\gamma$ in the moduli maps onto $\mathbb C$ as a real space. Indeed the derivative of $a$ drops out, and the holomorphic derivatives of the periods cannot all vanish. The volume form and its derivatives span $F^2$ by contraction with Kodaira–Spencer classes, and conjugation gives the complementary subspace. Pairing trivially with both would kill the real charge. A nonzero complex linear functional is surjective.

Compactness now gives a uniformly bounded right inverse of the real differential of $Z_\gamma/H(\gamma)$ when $|Z_\gamma|/H(\gamma)$ is small. Use the metric right inverse to obtain a smooth choice along the path. If the zero set on the real unit sphere is empty the result already follows by compactness. Otherwise integrate the vector field obtained by applying the negative right inverse to the **initial** unit phase, held fixed. The normalized central charge moves on a straight ray at unit speed toward zero. The path has speed at most a fixed constant, terminates at zero after parameter time $b_x$, and satisfies (3). The endpoint is excluded by the mass floor. No differentiability of a spectral trial is used in this case. The argument requires all the complex structure directions used for the spanning statement, which can fail in a restricted family.

## 4. Dyons with sixteen supercharges

Use the full positive six-plane moduli inside signature $(6,n)$ as in [the null-plane model](null-alignment.md#1-a-normalization-and-a-charge-plane). Fix the axiodilaton along each path. With the invertible two-column change $C$ of (1) there put
$$
       A=(\pi_+ Q,\pi_+ P)C,\qquad B=(\pi_- Q,\pi_-P)C,\qquad
                            f=\|A\|_* .                              \tag{4}
$$
The negative coordinates use the positive Euclidean metric obtained by changing sign. The mass is the sum of the two singular values of the positive matrix, as in [Sen, (2)–(6)](https://arxiv.org/pdf/0707.1563v2#page=2), up to a fixed common factor. On a compact patch $H(\gamma)$ is uniformly comparable to $(\|A\|_F^2+\|B\|_F^2)^{1/2}$, using Frobenius norms. If there are no negative directions there is nothing to prove.

**Rank test.** Active projections of rank one must satisfy
$$
                           B\ker A=0.                                \tag{5}
$$
Otherwise choose singular frames with the second column of $A$ zero, and boost a positive unit vector orthogonal to the first column against the nonzero negative second column. With rapidity $t$, the resulting positive block in the two rows is
$$
                  \begin{pmatrix}
                        a&0\\ c\sinh t&d\sinh t
                  \end{pmatrix},\qquad a,d>0 .
$$
Its squared nuclear norm is $a^2+(c^2+d^2)\sinh^2 t+2ad|\sinh t|$. Thus the bound is $a+d|t|+O(t^2)$. No differentiable upper test touching it at zero exists. This proves (5). It is only the upper test at the rank defect that matters. For example the Rayleigh expectation of a normalized saturating eigenvector would suffice if it is a valid trial in a common form domain with differentiable expectation under this deformation.

**Choice of column.** At a small-ratio active charge take singular frames for $A$, write $s_1,s_2\ge0$ for its diagonal entries and $n_i$ for the lengths of the corresponding negative columns of $B$. Let $R=\max n_i$. Then $R$ is bounded below by a fixed multiple of $H(\gamma)$ and we can assume $f/R\le1/20$. We can choose a column $i$ with $a=s_i>0,\ n=n_i\ge R/2$ such that, with $b$ the other singular value and $c$ the signed projection of the other negative column on the chosen negative unit direction,
$$
                 \left(1+\frac{c^2}{n^2}\right)\frac{a}{a+b}
                                                 \le\frac{16}{9}.    \tag{6}
$$
Start with the longest negative column, whose singular value is positive by (5) and the mass floor. If $a\le8b$ use $|c|\le n$. If $a>8b$ and the other negative length is less than $R/2$, the left side is at most $5/4$. Otherwise interchange the columns. Now $a/(a+b)<1/9$ and $|c|\le2n$, so the left side is at most $5/9$. In this last case (5) again ensures positivity of the new $a$.

**Boost.** Boost the chosen positive row toward the negative of the chosen unit vector with rapidity $t$ from zero to $\operatorname{arctanh}(a/n)$. The only relevant rows of the positive projection are
$$
             \begin{pmatrix}a\cosh t-n\sinh t&-c\sinh t\\0&b\end{pmatrix}.
$$
The first diagonal entry stays nonnegative. Write $f_0=a+b$, $x=n\tanh t$. Then
$$
 \begin{split}
 (1-\tanh^2 t)f_t^2
   &=\big(a-x+b\sqrt{1-\tanh^2 t}\big)^2+(c/n)^2 x^2\\
   &\le (f_0-x)^2+(c/n)^2 x^2,\\
 (1-\tanh^2 t)(f_0^2-f_t^2)
   &\ge f_0 x\left[2-\frac{16}{9}-(f_0/n)^2\right].
 \end{split}                                                         \tag{7}
$$
The last line uses $0\le x\le a\le f_0$ and (6). Since $f_0/n\le 1/10$ and $t\le\operatorname{arctanh}(1/10)$, this gives $f_0-f_t\ge n t/12$. The path has length bounded by a fixed multiple of the rapidity and total rapidity at most $2 f_0/n$. Hence (3) holds, with the required length budget.

At the endpoint the chosen column has positive projection zero but negative component of size $\sqrt{n^2-a^2}$ in the boost direction. If the projection now has rank zero the mass floor excludes the charge. If it has rank one, (5) excludes it. This proves the descent criterion. The independent frame choices are changes of real bases used for a path calculation, with no change in the integral lattice or use of a continuous duality on that lattice.

## 5. What this excludes and what it leaves open

The upper test in §4 has content. Take a lattice containing a unit positive $Q$ and a unit negative $P$ orthogonal to $Q$. At a plane containing $Q$ and perpendicular to $P$ declare all pairs $(Q,jP)$, $j=1,2,\ldots$, active, and continue the declaration over a neighborhood with $C=I$. This is a model of mass functions only. Each mass is at least one because the positive projection of $Q$ has length at least one. Continuation never requires a split. At the chosen plane all masses equal one and the charges are unbounded. Each has the forbidden rank-one cusp. This defeats the inference from the first two hypotheses alone in the dyon problem. It does not construct such a spectrum in string theory.

Under (2), every constituent of a split into active charges of total mass at most $2 f_x(\gamma)$ has norm bounded by a constant times $H(\gamma)$. There are only finitely many such charges at a fixed target, and the mass floor bounds the number in the split. Thus exclusion of exact equality for a primitive target gives a strict gap to **all such charged BPS splits**. At the [explicit algebraic null plane](null-alignment.md#4-a-quantitative-gap-and-a-sufficient-support-condition), substitution into (11) there gives a gap at least
$$
                       c(1+H(\gamma))^{-103}.
$$
The near-equality pairs with unbounded negative Gram matrices cannot both belong to this spectrum. The corresponding consequence at the [quintic parameters](quintic-periods.md) is a positive gap at each primitive target where the period nonalignment holds. These implications refer to actual active constituents and allow all the lattice directions in the respective comparisons.

There is a stronger but different sufficient hypothesis covering nonsaturating particles. Suppose at a base point a state of charge $\gamma$ and mass $m$ has a variational energy at most $K(1+m)$ in the same charge sector at each of finitely many nearby moduli $y_j$, with common $K$. If the linear projections defining the bounds there have zero joint kernel, then $H(\gamma)\le C(1+m)$. This follows by norm equivalence on the product of the projections and the variational inequality at each $y_j$. Such a finite set exists in every neighborhood for both geometries. In §3 the period line and first derivatives and their conjugates separate real charges, and in §4 arbitrarily small boosts expose each nonzero vector of the negative space. Take a finite separating subcollection by dimension. Uniform transport of the trial energies is the additional physical requirement. A finite bound on *each* individual trial without uniformity does not give this conclusion.

Neither argument proves the original particle survives, or even that a nonzero index is realized by a one-particle pole in a theory with massless quanta. Neutral states, nonsaturating thresholds under the weaker assumptions, and proportional charge decompositions of nonprimitive targets still need separate treatment. The [checks](checks/support_descent.py) verify the column selection bounds, boost inequalities, cusp obstruction and exponents.
