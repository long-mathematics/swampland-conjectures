# Integral tests for arbitrary rigid threefolds

Let $X$ be a smooth complex projective Calabi–Yau threefold with $h^{1,0}=h^{2,0}=h^{2,1}=0$ and trivial canonical bundle. Let $\Omega$ generate $H^{3,0}$ and $\Lambda_X$ be its periods on integral three-cycles. The problem is [Cecotti–Vafa, §3, (6)](https://arxiv.org/pdf/1808.03483), namely reality of $j(E_X)$ for $E_X=\mathbb C/\Lambda_X$. **We do not know that every rigid threefold passes one of the following tests.**

## 1. Index formula

On a smooth projective threefold $V$ with $h^{3,0}=1$ suppose $H^{3,0}\oplus H^{0,3}$ is a rational plane. Equivalently its period group $\Lambda_V$ is a lattice, since the kernel on real homology is the annihilator of this plane. Let $P_V$ be the saturated lattice of the plane in free integral cohomology, $a_V$ the absolute cup pairing of a basis. This is positive by integration of the top form against its conjugate, and $a_X=1$ by unimodularity.

**Lemma.** For a dominant rational map $V\dashrightarrow W$ of degree $d$ between smooth projective threefolds with $h^{3,0}=1$, rationality of the plane on either side implies it on the other. Normalize forms by pullback. Then
$$
d\Lambda_W\subseteq\Lambda_V\subseteq\Lambda_W,\qquad
[\Lambda_W:\Lambda_V]=d\,a_W/a_V.
$$

Resolve the graph by $p:D\to V$ birational and $q:D\to W$. Pullback by $p$ identifies holomorphic top forms by extension across codimension two. The two planes pull back onto the same plane on $D$ with rational inverses $p_!$ and $q_!/d$ by the projection formula. Moreover $p^*$ is split integrally by $p_!$, so $P_D=p^*P_V$. Pullback $q^*:P_W\to P_D$ scales cup pairing by $d$, hence has index $d a_W/a_V$. Integral cycles evaluate onto the full dual of each plane lattice because it is primitive and homology and cohomology are in perfect duality modulo torsion. Evaluation on the form embeds these duals in $\mathbb C$. Transposing the injection gives the claimed period index. Finally $q_*q^!=d$ on integral homology by Poincaré duality, giving the first inclusion.

**Non-Galois domination.** A dominant rational map $E\times S\dashrightarrow X$ with $E$ elliptic and $S$ a K3 forces the periods of $E$ and of the K3 two-form to span, up to separate scalings, the same imaginary quadratic field. Indeed the product group is the additive span of products of periods by Künneth. Normalize both factors to contain $1$. Each spans a real plane by independence of the form and its conjugate. Thus each spans the whole two-dimensional rational span of the product group. Multiplication preserves that span, making it a quadratic field containing a nonreal element. In particular $S$ has Picard number 20 by the Lefschetz $(1,1)$ theorem applied to the orthogonal complement of its rational plane. This gives CM but leaves the integral lattice to check.

## 2. Transfer between known lattices

**Theorem.** Let $V\dashrightarrow X\dashrightarrow W$ have degrees $d,e$ as in §1. Normalize forms by pullback from $W$. Suppose one map $c(z)=u\bar z$ preserves both endpoint lattices bijectively. Let $b$ be the least positive integer with $bc\Lambda_X\subseteq\Lambda_X$. Then
$$
 b\mid\gcd(d,e),\qquad b\mid\gcd(d/a_V,e\,a_W),\qquad
 [\Lambda_X:\Lambda_X\cap c\Lambda_X]=b .
$$
Thus coprime degrees or coprime exact indices imply real $j(E_X)$. For non-CM $E_X$ one only needs real $j$ at both endpoints, with no compatibility test, and $j(E_X)$ is real exactly when $b=1$.

**Proof.** Section 1 gives nested lattices $L\subseteq M\subseteq N$ with $M=\Lambda_X$. Both $d$ and $[M:L]$ kill $M/L$, while $e$ and $[N:M]$ kill $N/M$. Apply $c$ on the left, or use $cM\subseteq N$ on the right. Each integer takes $cM$ into $M$. Covolume gives $|u|=1$, so $c^2=1$. The matrix of $bc$ on $M$ has determinant $-b^2$ and content one. A prime dividing all entries would divide $b$ by the determinant, violating minimality. Its Smith factors are $1,b^2$, so $(M+cM)/M$ is cyclic of order $b$. Applying $c$ gives the index formula. At $b=1$ the lattice is homothetic to its conjugate.

All three rational spans agree. Any two reflections from real $j$ on any of these lattices compose to a complex-linear automorphism of that rational span. Its scalar is rational by the non-CM hypothesis and has modulus one, hence is $\pm1$. Thus either endpoint reflection works on both ends. This also proves necessity on $M$. $\square$

More generally for non-CM $E_X$ take any collection of maps in either direction between $X$ and threefolds as in §1 with real period invariant. Normalize separately with the fixed $\Omega_X$. All endpoint reflections agree up to sign. Consequently $b$ divides every degree and every exact index. Gcd one in the combined list suffices. For CM the same implication holds if a common reflection is given.

**Hall subgroups.** Take $V$ as in §1 with a finite effective group $G$ preserving the top form. Let $H\subseteq G$ with $\gcd(|H|,[G:H])=1$ and $X$ birational to $V/H$. If an antibirational symmetry of $V$ normalizes $G$, then $j(E_X)$ is real. Indeed let $W$ resolve $V/G$. The form descends as a rational form by separability and invariance. On resolving $V\dashrightarrow W$ its pullback is holomorphic. A pole of order $k\ge1$ along a divisor of $W$ would give order $-rk+(r-1)<0$ over its generic point at ramification index $r$ by the codimension-one differential formula. Thus $h^{3,0}(W)=1$ by injectivity of pullback. The symmetry and the induced symmetry on $W$ give the same antilinear map on normalized periods by the degree-one graph argument and compatibility on the common open sets. The theorem applies even if the symmetry moves $H$ to a nonconjugate subgroup.

**Sharpness on lattices.** Set $\tau=1/2+i\sqrt[4]{2}$ and $L=\mathbb Z+\mathbb Z\tau$. It is non-CM since $|\tau|^2$ is irrational. Between $L$ and $N=L/n$ take $M=L+\mathbb Z\tau/n$ for any $n>1$. Both indices are $n$. Conjugation preserves the endpoints and has $b=n$ on $M$ because $\bar\tau=1-\tau$. Thus $j(M)$ is nonreal. For the CM caveat take $t=(1+\sqrt{-23})/4$, $M=\mathbb Z+\mathbb Zt$. Its reduced ratio lies strictly inside the modular domain off the imaginary axis, so $j$ is nonreal. Yet $M$ is contained with indices two and three in $\frac12\mathbb Z+\mathbb Zt$ and $\mathbb Z+\mathbb Zt/3$, respectively. Both have real invariant since $2t$ and $-3/t$ have real parts $1/2$ and $-1/2$. These abstract examples do not produce Calabi–Yau counterexamples.

## 3. Twisted derived equivalence

**Criterion.** If there are algebraic Brauer classes $\alpha$ on $X$ and $\beta$ on its complex conjugate $\bar X$ with a complex-linear equivalence of enhanced categories
$$
 \operatorname{Perf}(X,\alpha)\simeq\operatorname{Perf}(\bar X,\beta),
$$
then $j(E_X)$ is real. The twists need not correspond under conjugation. For the untwisted comparison see [Ottem–Rennemo, Proposition 2.1](https://www.mn.uio.no/math/personer/vit/johnco/papers/mainrevised.pdf).

For any smooth projective complex threefold $Z$ with $H^1(Z,\mathbb Q)=0$ and Brauer twist $\eta$, write $K_1$ for $\pi_1$ of categorical topological $K$-theory of $\operatorname{Perf}(Z,\eta)$. Its functorial Hodge structure has weight $-1$ by [Hotchkiss, §3.1 and Construction 3.7](https://arxiv.org/pdf/2212.10638). We claim
$$
 K_1/\mathrm{tors}\ \simeq\ (H^3(Z,\mathbb Z)/\mathrm{tors})(2)
$$
as integral Hodge structures. By [Moulinos, Corollary 1.2](https://arxiv.org/pdf/1710.05810), the group is topological $KU^{-1}$ with the torsion degree-three twist. The only odd columns in its Atiyah–Hirzebruch sequence are $1,3,5$. The first vanishes integrally and the fifth is finite by duality. For column three the only possible incoming and outgoing differentials are $d_3$ from column zero and to column six. The former has torsion image and the latter is zero since its image is torsion in a free group, by [Atiyah–Segal, Proposition 4.6](https://arxiv.org/pdf/math/0510674). Even-length differentials vanish by parity. Projecting onto the middle graded piece then killing torsion identifies the free group integrally. The higher filtration is finite, so extensions do not change this free quotient.

To check Hodge compatibility, use an Azumaya algebra of degree $r$ representing the twist. Forgetting the module structure maps twisted to ordinary perfect complexes. On the spectral sequences this multiplies the coefficients by $r$ on each contractible trivializing chart, hence acts by $r$ on the free column-three quotient. More explicitly, the functor commutes with restriction, so induces a map of the relative topological $K$-theory sheaves in [Moulinos, §7.4 and proof of Theorem 9.6](https://arxiv.org/pdf/1710.05810). On a splitting chart the simple matrix module has dimension $r$, and under Morita equivalence the forgetful functor is a direct sum of $r$ identities. Changes of trivialization by a line bundle act trivially on the stalk coefficient groups. The descent spectral sequence, equivalently the twisted Atiyah–Hirzebruch sequence, is natural for this map. In the ordinary case the rational identification is the degree-three Chern character by Bott normalization on the graded pieces, and is Hodge by [Hotchkiss, Example 3.8](https://arxiv.org/pdf/2212.10638). Forgetting is Hodge by functoriality, so division by $r$ **over the rationals** identifies the filtrations. Integrality came separately from the spectral sequence. This does not require lifting the twist to rational degree-two cohomology.

The equivalence now identifies the free integral $H^3$ Hodge structures. Dualizing and evaluating on the holomorphic line identifies the period lattices up to scale. For $\bar X$ this lattice is the conjugate of the original one, proving the criterion. Even an enhanced functor with an enhanced left inverse suffices, since a split injection of rank-two free groups is an isomorphism.

These are deductions from existing comparison theorems. Rigidity alone has supplied neither an equivalence with the conjugate nor a system of covers with the needed integral indices.

[Audit and priorities](g21-extension.md)
