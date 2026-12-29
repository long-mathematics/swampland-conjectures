# Eight elliptic curves fill the electric lattice in a sheaf model

**29 December 2026.** Let $Y$ be the free quotient by $G=\mathbb Z/4\times\mathbb Z/2$ of the smooth complete intersection of four quadrics in §1. The action on the hyperplane bundle is projective with nontrivial commutator. We use one free charge, the degree for the primitive ample divisor on $Y$.

* Every rational curve has even degree.
* For general coefficients exactly **eight** integral curves have degree one. They are smooth elliptic curves. For very general coefficients all eight are super-rigid, meaning their normal bundles have no sections even after pullback by a finite cover.
* In the stable sheaf model of §4 with Calabi–Yau orientation, those eight components alone contribute 32 internal cohomology dimensions in every positive degree. This holds even after any twist obtained by sweeping the support cycle against a flat three-form. In degree one it gives the entire cohomology. The [point-sector test](point-orientation.md) distinguishes orientations by the spin of a separate state.

This tests the counterexample strategy of using missing rational curves on a threefold with Picard number one. The distinction between genus zero and genus one is essential. Compare the ten degree-one elliptic curves in the quintic quotient of [Aspinwall–Morrison, (21)–(24)](https://arxiv.org/pdf/hep-th/9406032v1#page=9), the projective action in [Hua, Table 1, row $\mathbb Z/2\times\mathbb Z/4$](https://arxiv.org/pdf/0707.4339v2#page=9), and the theory of local elliptic contributions in [Hosono–Saito–Takahashi, §4](https://arxiv.org/pdf/math/0105148v2#page=12). The calculation below verifies the action and freeness directly.

## 1. The quotient and its charge

In $\mathbb P^7$ group the coordinates into four vectors $w_1,w_2,w_3,w_4\in\mathbb C^2$. Use the generators
$$
 \begin{split}
   g(w)&=(w_2,w_1,i w_4,i w_3),\\
   h(w)&=(w_1,-w_2,w_3,-w_4).
 \end{split}
$$
The lifts have orders four and two and satisfy $gh=-hg$. Their projective images generate $G$. For arbitrary binary quadratic forms $A_j,B_j,C_j,D_j$, $j=1,2$, define $X$ by
$$
 \begin{split}
 Q^+_j&=A_j(w_1)+A_j(w_2)+B_j(w_3)-B_j(w_4)=0,\\
 Q^-_j&=D_j(w_1)-D_j(w_2)+C_j(w_3)+C_j(w_4)=0 .
 \end{split}                                                       \tag{1}
$$
Both lifts have determinant one. The first acts on the equations by $(1,1,-1,-1)$ and the second trivially. The residue three-form is invariant.

Here are smoothness and freeness checks over $\mathbb C$. The plus system has base
$$
           w_2=\pm i w_1,\qquad w_4=\pm w_3 ,
$$
with independent signs, by equality of two pure symmetric tensors up to sign. The minus base interchanges the factors $i$ and $1$ in these equations. The two bases are disjoint. Off both, the incidence of (1) is smooth of codimension four in the product with the coefficient space by independent evaluation. Generic smoothness applies. On each plus base $\mathbb P^3$ the two minus equations cut a smooth curve for general coefficients by base point freeness and Bertini. They avoid the two lines where $w_1$ or $w_3$ is zero. At every remaining point the varying plus differentials span the whole conormal space. Indeed the two gradients at the nonzero $w_1,w_3$ can be specified arbitrarily and the other two are forced by the signs. Thus dependence of two plus differentials costs three conditions along a curve, so is absent generically. The other base works the same way. This gives smooth complete intersections.

It suffices to avoid the fixed points of the three involutions $g^2,h,g^2h$. Their eigenspaces are $\mathbb P^3$'s supported on pairs of the four coordinate blocks. Away from the bases, four independent evaluations avoid each such space. Within it either base has dimension at most one, where two independent evaluations suffice. This proves generic freeness.

Let $p:X\to Y$ be the quotient and $H$ the hyperplane class. Lefschetz gives $\pi_1(X)=0$, $\operatorname{Pic}(X)=\mathbb Z H$, and $H_2(X,\mathbb Z)=\mathbb Z$ with generator of $H$-degree one. The square of the hyperplane line bundle descends, by the now commuting lifts. Write $p^*P=2H$. The bundle of $H$ itself cannot descend, since any other lifts differ by scalars and have the same nontrivial commutator. Finite pullback therefore shows that $P$ generates the free Picard lattice. We have $K_Y=0$ and
$$
         P^3=16,\qquad c_2(Y)P=16,\qquad \chi_{\rm top}(Y)=-16 ,
$$
by $(1+H)^8/(1+2H)^4$ upstairs. A map from a rational curve after normalization lifts and consequently has even $P$-degree. This includes all components of genus-zero stable maps.

## 2. Two determinants give all the primitive curves

Suppose $C\subset Y$ is integral of degree one. For any component $E$ of the reduced preimage with stabilizer $K\subseteq G$ we have
$$
                      2\deg_H E=|K| .                               \tag{2}
$$
The components form a single orbit by the covering property at a general point. Degrees one and two upstairs are impossible since the normalization would be rational with a free nontrivial finite action. Thus $K=G$ and $\deg_H E=4$.

Such a curve cannot be planar since then the four quadrics would contain a plane, excluded by $\operatorname{Pic}(X)=\mathbb Z H$ and $H^3=16$. Its normalization has genus at least one. The degree-four bundle on the normalization has at least four independent sections, impossible in genus at least two by Clifford and Riemann–Roch. Hence the genus is one and the sections give the complete embedding in its span $\mathbb P^3$. In particular $E$ is smooth and so is its quotient $C$.

A $G$-invariant four-dimensional vector subspace must be a sum of its components in the four blocks, by simultaneous diagonalization of $g^2$ and $h$. The first two subspaces coincide in $\mathbb C^2$ and likewise the last two since $g$ interchanges them. Excluding a fixed $\mathbb P^3$ of $g^2$ leaves precisely
$$
              w=(z_1 u,z_2 u,z_3 v,z_4 v),
                      \qquad ([u],[v])\in\mathbb P^1\times\mathbb P^1 .
$$
The two plus quadrics restrict with coefficient columns $A(u),B(v)$ on $z_1^2+z_2^2,z_3^2-z_4^2$, and similarly the minus pair with columns $D(u),C(v)$ on $z_1^2-z_2^2,z_3^2+z_4^2$. The two quadrics through a smooth elliptic quartic span its full quadratic ideal in degree two. Indeed its degree-four complete system has surjective quadratic multiplication, or one can first find two quadrics by dimension and use Bézout, since independent quadrics containing this nonplanar integral curve cannot have a common factor.

For general parameters none of the four columns ever vanishes, each consisting of two independent general binary quadratics. The plus and minus spans are independent. Thus both must have rank one,
$$
         \det(A(u),B(v))=\det(D(u),C(v))=0 .                        \tag{3}
$$
Each determinant has bidegree $(2,2)$. At a fixed pair of parameters the four columns are freely specified, and the two nonzero rank-one conditions are independent smooth conditions. The incidence has dimension equal to the coefficient space. The intersection is nonempty by the positive intersection number. Thus it dominates, is generically finite and has reduced fibers for general coefficients. The intersection number is eight.

At a root, canceling the two proportionalities leaves two diagonal quadrics with coefficient matrix, after rescaling the equations,
$$
                  P_0=\begin{pmatrix}1&1&b&-b\\ c&-c&1&1\end{pmatrix}.
$$
All pairs of columns are independent for general coefficients since $b,c$ can be varied independently at a fixed incidence point. The excluded condition has strictly smaller incidence dimension. The intersection is smooth by the Jacobian test and connected as a complete intersection. Adjunction gives genus one, and the curve spans the specified $\mathbb P^3$. The eight distinct roots therefore yield eight distinct curves, each descending to degree one. This also proves that all effective degree-one cycles have been counted.

## 3. The normal bundles on every finite cover

Fix one incidence point with smooth upstairs quartic $E$. In each pair of equations keep one that restricts nontrivially to the span and replace the other by a linear combination vanishing on the whole span. The first two equations cut out $E$ there. Thus their differentials identify the normals inside the span with their two target bundles. Eliminating these directions in the full normal exact sequence gives
$$
 0\longrightarrow N_{E/X}\longrightarrow\mathcal O_E(1)^4
    \xrightarrow{\,M\,\mathrm{diag}(z)\,}\mathcal O_E(2)^2
       \longrightarrow0,\qquad
       M=\begin{pmatrix}a&a&b'&-b'\\ c'&-c'&d&d\end{pmatrix}.          \tag{4}
$$
Here the entries are transverse derivatives of the remaining equations in (1). In coordinates based at $u$ or $v$, the values fix just the square terms in the first coordinate. The mixed terms are still free, so all four entries $a,b',c',d$ are independent parameters with the quartic fixed. We can study the kernels whenever (4) is surjective, even for derivative choices for which the rest of the threefold has yet to be specified.

First take $a=d=1$, $b'=c'=0$. Neither coordinate pair $(z_1,z_2),(z_3,z_4)$ vanishes on $E$ by the independent column condition. The kernel is the trivial rank-two bundle, generated by the two within-pair Koszul relations. Consequently twisting by **any given nontrivial** torsion line on $E$ gives no sections here, and likewise on a dense open of the derivative choices by semicontinuity.

For the trivial twist instead take all column pairs of $M$ independent. A section would be given by four linear forms $(L_i(z))$ with
$$
             M\,\mathrm{diag}(z)\,(L_i(z))_i
                  =T P_0\,(z_i^2)_i
$$
for a constant two-by-two matrix $T$. The mixed monomials and independence force $L_i(z)=\lambda_i z_i$. Hence $T$ sends each column of $P_0$ to a multiple of the matching column of $M$. Rank one is impossible, since at most one column can be in the kernel and the remaining images would be collinear. Rank two requires the same ordered cross-ratio. This is avoidable since for $a=d=1$ a cross-ratio of the latter columns is $(1-b'c')^2/(1+b'c')^2$. Rank zero gives only the zero section. Thus a general kernel has no sections. For such column choices the map is onto everywhere on $E$, which has no points supported on a single coordinate.

For each fixed torsion order, nontrivial torsion line bundles are parametrized by a finite étale cover of the smooth curve incidence via the relative Picard scheme. The vanishing test applies separately at every fixed quartic, hence the bad locus has smaller dimension even after the finite choices. For the trivial twist use the cross-ratio test. Projecting to coefficients and excluding the countably many closures of lower dimension proves simultaneous vanishing for all eight curves for very general coefficients.

For clarity, $N=N_{E/X}$ has degree zero and trivial determinant by adjunction. A positive-degree line subbundle would have a section. Since $N$ has none it is semistable. To see it has a degree-zero line subbundle, twist by a point and use Riemann–Roch to find two independent sections. Their determinant is either identically zero or has a zero, so some nonzero linear combination vanishes at a point. Saturating gives a line of degree at least one before untwisting. Thus $N$ is an extension of $L^{-1}$ by a line $L$ of degree zero. This line is nontorsion by the simultaneous vanishing. The extension splits since $H^1(E,L^2)=0$. The pullback of $L$ along any finite cover is still nontorsion by the norm. This proves super-rigidity. Compare [Pandharipande, §1.1](https://arxiv.org/pdf/math/9811140v2#page=8).

The same property follows downstairs, since any finite cover of $C$ can be further covered by pulling back along $E\to C$, and $p$ is étale. In particular the downstairs normal bundle also splits as a nontorsion degree-zero line and its inverse.

## 4. The all-degree electric test

For a positive integer $m$ consider the moduli of pure stable sheaves on $Y$ of dimension one, $P$-degree $m$ and Euler characteristic one. Stability uses any ample polarization. For each of the eight $i:C\hookrightarrow Y$ the pushforwards of stable bundles of rank $m$ and degree one on $C$ give a smooth component isomorphic to $\operatorname{Pic}^1(C)\simeq C$ by determinant. See [Hosono–Saito–Takahashi, Proposition 4.4](https://arxiv.org/pdf/math/0105148v2#page=14). We only need the component assertion. Indeed the pushforwards are stable by the slope test on $C$. For such a bundle $U$ and a nontorsion normal summand $L$, stability gives
$$
       \operatorname{Hom}_C(U,U\otimes L)=0
$$
since an isomorphism would imply $L^m=\mathcal O$. Thus the two normal terms add no tangent directions to $\operatorname{Ext}^1_Y(i_*U,i_*U)$ by the local-to-global sequence. The bundle moduli curve maps injectively and properly, so the sheaf moduli have local dimension at least one and tangent dimension exactly one there. Each image is a whole open and closed smooth component. The eight components are disjoint by support. For $m=1$ these exhaust the moduli. Indeed the cycle is reduced and irreducible by degree, its ideal annihilates the sheaf by purity, and a torsion-free rank-one sheaf on the smooth curve is a line bundle.

Take vanishing-cycle cohomology with orientation trivial on each such Picard fiber, as for [Maulik–Toda, §7.3 and Remark 7.4](https://arxiv.org/pdf/1610.07303v4#page=43). Each smooth component contributes the shifted ordinary cohomology of its elliptic curve, four dimensions before any spin trace. The cycle map is constant there with value $m C$, so every flat twist pulled back by sweeping the cycle restricts trivially. This gives at least 32 dimensions at every $m>0$, with equality at one. An index that includes cancellations between different components need not have this lower bound.

In the two-derivative M-theory normalization of [Alim et al., (2.4), (2.8), (3.1)–(3.6)](https://arxiv.org/pdf/2108.08309v1) the positive scalar coordinate is fixed by $16u^3/6=1$. There are no vector-multiplet scalar directions. The inverse gauge coefficient is $u^2/3$ and $W=|m|u$ gives $Q^2=W^2/3$. The extremal radial solution has $e^{-\psi}=1+Wz/3$ in their coordinate $z\propto 1/r^2$, so the horizon has positive squared radius proportional to $|m|$ and the mass is $g_5W/(\sqrt2\kappa_5)$. This equals the supersymmetry bound. The comparison therefore involves regular large holes in both directions.

If the cohomological contributions above yield BPS particles with the stated continuous charges, charge conjugation gives the other ray and every nonzero free site passes, independently of the confined-monopole group. This conditional implication uses the full single-particle cohomology, including at aligned multiparticle thresholds. It does not derive that interpretation from a curve count or fix a microscopic orientation prescription.

The [checks](checks/projective_quadrics.py) verify the projective signs, a transverse eight-point example, the cubic and both normal-bundle section calculations.
