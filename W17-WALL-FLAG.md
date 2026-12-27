# W17 · A global obstruction to a holomorphic wall minimum

26 December 2026 · [Six-site spreading](W17-WALL-SPREADING.md) · [Planar sign lemma](W17-CHARGED-CORE.md) · [Audit](W17-SPREADING-AUDIT.md)

The nine-block equation at one site alone leaves a loophole. On the ten-dimensional wall the real equation contains $\Lambda_YF$, whose sign at a site is unknown, and the neighbouring fibres need not a priori have the same splitting. Here is a way to test the integrated equation with **all internal modes allowed**.

## 1. Statement and hypotheses

Let $\Sigma=\mathbb P^1$ with a marked point $\infty$, $\widetilde Y=B\times B_2$ a product of elliptic curves, and $Y=\widetilde Y/G$ as in [the wall note](W17-WALL-SPREADING.md). Use the product Kähler metric. The external plane is also allowed with a holomorphic compactification and convergence of the integrated formulas below without a boundary defect. Write $V=\operatorname{vol}(Y)$, using the covering integral divided by three.

Assume the following for a putative vanishing of the gauge and defect squares.

* The first-wall bundle is a smooth equivariant compact $E_8$ bundle on the cover with $F^{0,2}=0$. At $\infty$ it is the fixed flat unitary vacuum, including the metric. For its complex adjoint bundle $E$ assume

$$
 \int_{\Sigma\times C}\operatorname{ch}_2(E)=0
$$

for every coordinate elliptic curve $C$ in $\widetilde Y$. The mixed class of the Wilson sector has this property since it is torsion. No condition of vanishing internal curvature in the interior is imposed.
* At the six occupied sites the equivariant centralizers are $SU(9)/\mu_3$, with the nontrivial centre residues of [the site calculation](W17-DEFECT.md). Take holomorphic wall matter, the single minuscule three-block splitting at each site, the common centre identification, vacuum values and homogeneous Hamiltonian cone hypotheses of [the planar sign lemma, §4](W17-CHARGED-CORE.md). Allow **any** matching holomorphic nine-block splitting. Assume no other real currents. In a model with complex moment sources this argument applies to the branch with vanishing complex nine-block source and integrable connection.
* Use Hermitian curvature and the basic pairing, $\operatorname{Tr}_{248}/60$ on adjoint generators, equal to $\operatorname{tr}_9$ on the regular $A_8$. Define

$$
 D=\Lambda_\Sigma F+\Lambda_Y F +g_{10}^2 S .
$$

For ideal localization take $S=\sum c_f R_{9,f}\delta_f$, $c_f>0$, with delta masses in the internal volume convention. This equation is tested as a distribution. For ordinary square energies we give separate statements about smooth $S$ below.

**Theorem.** There exists a canonical metric degree generator $\mathcal Q$ of constant squared norm $L^2\ge2$ such that

$$
 \int_{\Sigma\times Y}\langle\mathcal Q,D\rangle
       \ \ge\ 2\pi V L^2. \tag{1}
$$

Thus the ideal equation $D=0$ has no such solution. The same conclusion holds for any regularization with nonnegative integrated pairing against the degree generator. On a sphere of area $\mathcal A$, whenever $D\in L^2$ and this sign holds,

$$
 \frac{1}{2g_{10}^2}\int |D|^2
 \ \ge\ \frac{(2\pi)^2 V L^2}{2g_{10}^2\mathcal A}. \tag{2}
$$

For the gauge part with $S=0$ this coefficient is sharp. A Cartan product with constant external curvature $(2\pi/\mathcal A)m$ realizes equality for $L^2=2$. This statement concerns the gauge term alone. The plane has no positive bound of this size.

## 2. No jumping fibres

We include the bundle argument to isolate the role of the framing. This is the equality case of a relative Harder–Narasimhan computation of the type in [X. Sun, Lemma 2.1 and (2.2)](https://arxiv.org/pdf/math/0310066). The base here can have genus one. Only semistability of degree zero on the single section at infinity is needed.

Restrict to $\Sigma\times C$ and project by $p$ to $C$. On the generic $\mathbb P^1$ fibre write the distinct splitting degrees as $\ell_1>\cdots>\ell_h$. Use the saturated filtration $0=E_0\subset\cdots\subset E_h=E$ extending the descending degree flag there. It can be constructed by taking the top evaluation image after twisting by $-\ell_1$, saturating, and iterating on the torsion-free quotient. Write $G_i=E_i/E_{i-1}$, $H_i=G_i(-\ell_i)$, twisting on $\Sigma$. Put $d_i=\deg(E_i|_{\infty\times C})$. Each restriction injects into $E_\infty$ since the quotient is torsion-free and multiplication by the equation of the section is injective on it. Thus $d_i\le0$ by flatness, with $d_h=0$.

The generic fibre of $H_i$ is trivial. Hence $p_*H_i(-1)=0$ by torsion-freeness and $R^1p_*H_i(-1)$ has finite length $n_i$. Riemann–Roch gives

$$
 -n_i=\chi(H_i(-1))=\int_{\Sigma\times C}\operatorname{ch}_2(H_i).
$$

Indeed $c_1(H_i)$ is pulled back from $C$ in cohomology and the $\mathcal O(-1)$ twist cancels the Todd factor of $\Sigma$. Untwisting the graded pieces gives

$$
 0=\int\operatorname{ch}_2(E)
   =\sum_{i<h}(\ell_i-\ell_{i+1})d_i-\sum_i n_i . \tag{3}
$$

All terms are nonpositive. It follows that $d_i=n_i=0$ for every $i$.

To check the equality case even for intermediate torsion-free sheaves, apply the relative diagonal sequence on $\Sigma\times\Sigma\times C$ with ideal $\mathcal O(-1,-1)$, tensoring by $H_i$ on the first factor over $C$ and pushing to the second. The diagonal equation stays injective, locally monic in the second coordinate. Since $Rp_*H_i(-1)=0$, this gives $H_i=p^*p_*H_i$. The direct image is torsion-free on the smooth curve, hence a vector bundle. All graded pieces are now bundles, and every fibre has the original splitting since extensions of lower by higher degrees on $\mathbb P^1$ split.

Any two internal points can be connected by two coordinate curves. Thus the splitting type is constant throughout $\widetilde Y$. The same evaluation construction now gives global holomorphic subbundles by cohomology and base change, with no saturation needed. They are canonical and equivariant. Their degrees on every coordinate curve at every $z$ vanish by (3) and homology. At infinity the flags are parallel for the flat vacuum, by equality in the subbundle degree inequality.

## 3. The same generator governs all sites

Give the orthogonal pieces $E_i\ominus E_{i-1}$ the eigenvalues $\ell_i$, and denote the resulting Hermitian endomorphism by $K$. It is $\operatorname{ad}_{\mathcal Q}$ in Hermitian conventions. One way to see this is to split the holomorphic principal bundle on each $\mathbb P^1$ by a cocharacter ([Grothendieck–Harder theorem](https://arxiv.org/abs/1210.8161)). At a point the descending degree flag is the parabolic flag of this cocharacter in the adjoint. In a compact frame the flag is a compact translate of the standard one, since the compact group is transitive on the complex flag variety. The standard weight spaces are orthogonal. Consequently $K$ is the corresponding compact conjugate of the weight operator. Faithfulness of the adjoint Lie algebra map gives a smooth globally defined $\mathcal Q$, independent of choices. In particular $L^2=\operatorname{Tr}(K^2)/60$ is constant. The generator at infinity is parallel on the internal space because its flag and the metric there are parallel.

At a fixed site, the finite-order isotropy action gives a holomorphic reduction to its complex centralizer, with the compact metric reducing to its compact centralizer. This follows locally by conjugating the isotropy element to its fixed representative and taking the centralizer frames. Splitting the reduced bundle by $Q_f$ induces the splitting of the adjoint bundle in its representation, and its descending flag is the canonical flag just used. Thus $\mathcal Q|_f$ is **exactly** the metric generator of the nine-block degree flag embedded in $E_8$. In particular $L^2=\operatorname{tr}_9(Q_f^2)\ge2$ by the common residue and the balancing argument in the wall note.

For clarity, the needed conclusion of the [local sign lemma](W17-CHARGED-CORE.md) is

$$
 \operatorname{tr}_9(\mathcal Q|_f\,R_{9,f})\ge0 \quad\text{pointwise}.
$$

In that calculation local weight functions immersing the cone at the vacuum have three-block weight at most one. A negative nine-block weight then has integral total degree strictly below one and vanishes at infinity, hence vanishes identically. The parabolic change to a metric flag frame only raises weights. The resulting inverse flow has a fixed limit, so Hamiltonian monotonicity from the homogeneous zero pairing yields the sign. The minuscule and vacuum hypotheses enter here.

## 4. Curvature and localization

For a holomorphic subbundle of a Hermitian bundle the integrated trace of the projected ambient curvature on a complex curve is $2\pi$ times its degree plus the squared norm of the second fundamental form. Write $K$ as the scalar $\ell_h$ plus the sum of projections onto $E_i$ with coefficients $\ell_i-\ell_{i+1}$. On each external sphere the scalar term has zero trace pairing with the adjoint curvature. The remaining degrees telescope to $\operatorname{Tr}(K^2)$ since the total degree is zero. On each internal coordinate curve the degrees vanish individually by §2. Dividing by 60 gives

$$
 \int_\Sigma\langle\mathcal Q,\Lambda_\Sigma F\rangle\ge2\pi L^2
 \quad\text{for each internal point},\qquad
 \int_Y\langle\mathcal Q,\Lambda_Y F\rangle\ge0
 \quad\text{for each external point}.
$$

The second inequality follows by integrating the two coordinate inequalities in the product metric. Adding the site signs proves (1). Cauchy–Schwarz and $\|\mathcal Q\|_2^2=\mathcal A V L^2$ prove (2).

**Finite-width test without a sign assumption.** A transported moment need not be aligned with the flag off the site. Let any smooth current be supported inside $\Sigma\times U$ with $\operatorname{vol}(U)=u<V$. Set $B=\Lambda F$ and use the sphere of finite area. Pair $B$ with the generator outside this region, where $B=D$. Even with arbitrary sign inside,

$$
 2\pi V L^2\le L\sqrt{\mathcal A(V-u)}\,\|D\|_{2,\rm out}
            +L\sqrt{\mathcal A u}\,\|B\|_{2,\rm in}. \tag{4}
$$

In particular a zero would require $\int_{\rm in}|B|^2\ge(2\pi V L)^2/(\mathcal A u)$. A family of zeros with uniformly bounded Yang–Mills energy cannot survive shrinking support at fixed area. For six balls of radius $h$ this required concentration is of order at least $h^{-4}$. The argument does not bound the uncompleted Yang–Mills energy by the completed squares. That would incorrectly remove the concentration alternative.

On the plane a different sufficient condition is available for nonnegative normalized kernels with radial parallel transport. The error in the ideal pairing is at most

$$
 g_{10}^2 h \sum_f c_f\int_\Sigma |R_{9,f}(z)|
       \sup_{y\in U_f}|\nabla_Y\mathcal Q(z,y)|\,dA(z)
$$

for radius at most $h$, by transporting $\mathcal Q$ back along each radius. If this is strictly below $2\pi V L^2$, a zero remains impossible. Uncontrolled concentration or large tails can invalidate this test.

## 5. Scope

The full internal curvature cannot rescue a smooth zero in the stated holomorphic branch of the ideal equation. A finite-width descent and an ideal obstruction are logically distinct. At fixed width with unrestricted transport, (4) and the error estimate specify what would be needed to evade the obstruction. A sourced nonintegrable complex equation, different three-block modifications, singular flags, additional currents and positive-energy nonholomorphic local minima are outside the theorem.

AI-generated research note. Internal audit only.
