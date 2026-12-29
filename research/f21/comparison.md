# What remains for independently varying marked products?

Let $P(z)$ be the Legendre matrix of [the arc calculation](arcs.md).
Consider the real analytic single-valued matrix

$$
 \mathcal C(z)=\overline{P(z)}^{-1}P(z),\qquad z\in X.
$$

A change of Betti frame multiplies both matrices on the left by
the same real matrix, so the expression is global. It is the
matrix, in algebraic de Rham frames, of the complex-linear map
on cohomology induced by topological conjugation from the fibre
at $z$ to that at $\bar z$. To see this, use conjugate cycles at
$\bar z$. Their periods are the conjugates of the original periods.
This is the comparison by real Frobenius used in the theory of
[single-valued periods](https://arxiv.org/abs/1810.07682).
Conjugate cycles may have the opposite orientation convention.

## 1. A necessary condition already at square four

Work on $X^4$ with the product of four Legendre curves and its
full integral primitive fourth cohomology, polarized by the sum
of the degree-one polarizations. Fix a real $a\in X$. Restrict
to the real algebraic submanifold $(z,\bar z,a,a)$.

Use the unimodular alternating form on $H^1$ to turn the conjugation
isomorphism $T_z:V_z\to V_{\bar z}$ into an integral tensor
$u_z\in V_z\otimes V_{\bar z}$. Its matrix on the Hom space
satisfies $J_{\bar z}T_z=-T_zJ_z$, since conjugation interchanges
the two types. Thus $u_z$ has Weil eigenvalue $-1$. Its square
for the tensor of the two alternating pairings is $-2$, because
the quadratic form on the two by two coefficient matrices is
twice the determinant, and conjugation reverses orientation.

The tensor $v_z=u_z\otimes u_a$ belongs integrally to the
fourfold Künneth block. It is primitive because wedging the
degree-one class on any factor with the top class of that
factor gives zero. The sign for reordering four cup products
is $(-1)^6=1$, so it has square four and is self-dual.
It gives a continuous global section over the indicated real
submanifold. Its graph is relatively open in the marked locus
there, by discreteness of the integral labels in local flat
coordinates. It is relatively closed by continuity and
connected since $X$ is connected. Thus it is a connected
component, equally for the exact shell and the cumulative
bound four.

Consequently, if the marked locus at that bound is definable
in an o-minimal expansion of the reals, so is $\mathcal C$.
Take the component, contract with a fixed linear functional
taking $u_a$ to one, and undo the alternating identification
algebraically. This uses no period functions as extra predicates.
The chosen functional only needs real constants. The argument
does not infer the matrix from the projected locus.

## 2. Sufficiency under a common sharp filtration

Fix a sharply o-minimal expansion in which the
[real arc bounds](arcs.md) hold with their indicated complexity.
Suppose it also defines $\mathcal C$. The latter graph then has a
fixed cost. We claim that all the marked tensor-product problems
of the [main note](README.md) have bounded format for each fixed
variation and degree polynomial in $1+L$ in this same structure.
One may use the sharp cell decomposition filtration after BNZ
reduction. We do not take a union of two unrelated structures.

Only the full blocks in §1 of that note need treatment. On an
individual relation (1) let $\xi=z_b$ in the positive-determinant
case and $\xi=\bar z_b$ in the negative-determinant case. Put
$P_*=P(z_b)$ or $P_*=\overline{P(z_b)}$ respectively, the
latter viewed as a holomorphic function of $\xi$. Locally
$w=z_i$ is a holomorphic function of $\xi$ with $w'\ne0$.
The first columns are projectively related by $B_i$. Writing
their scalar ratio as $\rho$ and differentiating in $\xi$ gives

$$
 P(w)=B_i P_* R_i,\qquad
 R_i=\begin{pmatrix}
 \rho & \rho'/w'\\
 0 & \rho/w'
 \end{pmatrix},\qquad
 \rho^2=\frac{w'\det P(w)}{\det(B_i)\det P_*}. \tag{4}
$$

By (2) of the arc calculation, both determinants are rational
functions up to constants. The relation between $w$ and $\xi$
is an algebraic branch of polynomial degree. Hence $w',w''$
are rational functions on the smooth, noncritical part of its
plane model by implicit differentiation. The finitely many
removed pairs of points cost only polynomially many constants.
Formula (4) and differentiation of its last equality give
$\rho'/\rho$ algebraically. The two signs of $\rho$ can be
separated on polynomially many simply connected semialgebraic
cells, or by taking the correct components of the double cover
over the cells. The actual ratio is a continuous nowhere-zero
section. Thus each $R_i$ has a semialgebraic description of
polynomial complexity, including for the antiholomorphic
relations.

Put $P_b=P(z_b)$. On tensors with a slot in factor $i$ the
matrix taking flat to de Rham coordinates can now be written

$$
 P(z_i)^{-1}=
 R_i^{-1}\,\mathcal C(z_b)^{\epsilon_i}\, P_b^{-1} B_i^{-1},
 \qquad
 \epsilon_i=\mathbf 1_{\det B_i<0}.
$$

For the root use $B_b=R_b=I$ and $\epsilon_b=0$.
Apply the constant $B_i^{-1}$ in all the indicated slots first.
The resulting tensor is invariant under the ordinary diagonal
$\mathrm{SL}_2$ of the block. Applying $P_b^{-1}$ simultaneously
therefore contributes just $(\det P_b)^{-d/2}$ on a word with
$d$ slots in the block. A nonzero invariant component has even
$d$ by the central sign. This step holds also with other tensor
factors as multiplicities. The remaining factors are exactly
the algebraic matrices and the indicated copies of $\mathcal C$.
The other coordinates are handled by the arc lemma and constants.

Thus the comparison requirement is sufficient. When all full
blocks have only orientation-preserving relations, the factors
$\mathcal C$ never occur and the marked conclusion holds from
the arc result alone. More generally a block in which all
orientations agree relative to a common frame can be rooted
with positive determinants throughout.

In particular, among sharp structures with the stated real arc
bounds, the marked problem for the four independent Legendre
factors is equivalent to definability of this one comparison
matrix. We have not established or ruled out its sharp
definability. The real geodesic argument supplies no Pfaffian
calculation on an open complex domain.
