# The first diagonal class has eight genus-one contributions

**29 December 2026.** In each of [the seven order-sixteen quotients](scroll.md), take the union over torsion refinements of the pure stable sheaf moduli of Euler characteristic one and free degree $(1,1)$. For general parameter this union consists of **eight disjoint smooth elliptic curves**, each over a single Chow point. With the Calabi–Yau orientation of [Maulik and Toda, Definitions 3.7, 3.9 and Remark 7.4](https://arxiv.org/pdf/1610.07303v4), the summed sheaf invariants are
$$
                         n_1=8,\qquad n_g=0\quad(g\ne1).
$$
This is a statement about their mathematical definition. The genus-zero test alone would miss all eight. The identification with a particle observable in M-theory is extra physical input.

## 1. The possible supports

Use $p:X\to Y$, the projection to the base and $D,F$ as in [§1 of the calculation](scroll.md#1-degrees-and-the-test-charge). A stable sheaf has connected support since disconnected support would split it. A cycle of this degree with connected support must consist of one of four exceptional sections $R$ and an irreducible degree-one vertical curve meeting $R$, each once. This used only the étale lift of a section and nefness in the chosen chamber.

On a smooth fiber any curve of $D$-degree one is a smooth elliptic curve. Its self-intersection is at most $1/4$ by the index theorem and is even and nonnegative. Use adjunction and the absence of rational curves. There is at most one elliptic direction of degree one on a given fiber, since for two distinct directions the square of their sum would be at least two whereas the index theorem bounds it by one. Thus [the two special fibers](scroll.md#4-what-the-rank-defect-produces) give exactly two connected choices per section.

Here are details for the singular fibers. In the original projective model the singular fiber is a scroll of secants joining $x,x+\rho$ on an elliptic normal curve $B$ of degree eight. Put $L=\mathcal O_B(1)$. For general parameters we have
$$
                      t_\rho^* L\not\simeq L .                     \tag{1}
$$
Indeed on [the irreducible incidence](scroll.md#3-the-zeros-avoid-the-singular-fibers), keep $B$ general and vary the node $y$ along the smooth conic of secant points. The involution $x_i\mapsto x_{-i}$ preserves $B$ and acts on it as a translate of inversion. To see this, translations by $B[8]$ preserve $B$ and the inversion on the embedded elliptic curve can be taken projective by choosing the origin so $L$ is symmetric. The latter inverts all the translations and hence differs from the displayed involution by a projective centralizer of the Heisenberg action. That centralizer is the projective translation group. Indeed a linear lift of a centralizer conjugates the shift and clock to scalar multiples of themselves by eighth roots of unity. A shift and clock product removes those two scalars, leaving a scalar matrix.

The unique secant through a general $y$ on the conic is invariant, since $y$ is fixed projectively. Its ends must be exchanged or individually fixed. The latter gives only finitely many chords. In the former case any fixed difference of the ends leaves only finitely many possibilities by finiteness of multiplication by two on $B$. No line lies in the smooth conic. Thus requiring $\rho$ to lie in $B[8]$ gives only finitely many points on the general conic, proving (1) for all eight scrolls over general $y$. The same argument discards tangent secants. Also $y$ does not lie on $B$ for a general pair. The other nodes are its translates. In particular the small resolution does not change the scroll at its singular elliptic locus.

A putative degree-one vertical curve through a section lifts to a curve of hyperplane degree at most eight in the scroll. In fact if its stabilizer in $K$ has size $d$ the degree is $d/2$. It cannot be a ruling since a nonidentity element of the stabilizer would act freely on a projective line. Any other lifted curve is dominated, after normalization, by the corresponding curve in the ruled normalization of the scroll. Explicitly the latter is the space of lines in
$$
                   L^{-1}\oplus(t_\rho^*L)^{-1}.
$$
The map sends a line to its point on the corresponding chord. It is finite and birational by separation of length-four schemes and the description of the endpoints. The proper-transform fiber in $X$ also maps isomorphically to the scroll, using finiteness and the fact that the nodes avoid the singular elliptic locus.

For a curve off the double locus, take its normalization and let $k$ be the degree of its map to $B$. The tautological line maps nontrivially into at least one of the two pullbacks of degree $-8k$, so the hyperplane degree is at least $8k$. Equality with the bound forces $k=1$ and this line to be a summand, since the two summands are nonisomorphic by (1). Those two sections map to the double locus itself. A section of the threefold fibration misses the double locus. This eliminates all the singular fibers from the connected list.

## 2. Why the union cannot move to first order

Let $C=R\cup E$ be any of the eight choices with $z=R\cap E$ in the smooth fiber $T$. We prove $H^0(C,N_{C/Y})=0$.

First,
$$
                     H^0(E,N_{E/Y})=H^0(E,N_{E/T})=\mathbb C .       \tag{2}
$$
The last direction translates the elliptic curve. To check the first equality, suppose a first-order embedded deformation of $E$ has nonzero normal projection to the base. Its base coordinate is then a nonzero constant times the dual-number parameter, since the special curve is proper connected and the base coordinate vanishes on it. Rescale the parameter. We would have an elliptic curve in the first-order family of abelian surfaces over the base at $T$. Locally this family is an abelian scheme by the section and the free translation quotient.

We detail why such a deformation preserves a product polarization to first order. Lift a point on the smooth curve and translate it to the zero section. The resulting pointed elliptic curve is an elliptic subgroup. One way to check the group identity over dual numbers is to take the difference of the two maps out of the square of the elliptic curve. It is zero on the special fiber by the homomorphism property over $\mathbb C$. Its infinitesimal part is a map to a vector space, hence constant on the proper connected square, and zero at the identity. If $i$ denotes this inclusion and $\lambda$ the homomorphism of the ambient polarization, then
$$
                    (i^\vee\lambda i)^{-1}i^\vee\lambda
$$
is a retraction since the restricted degree is one. Its kernel supplies the complementary factor. The polarization is a product since the off-diagonal homomorphisms vanish. For the line bundle itself one may also split off the two restrictions to the factors. The residual line has trivial associated homomorphism and is in the dual abelian scheme, the product of the two duals, so is trivial up to a base line. A translation of the original line changes only these separate factors.

The resulting two degrees are one and two. On the dual-number family the sections of the product bundle are thus a fixed section of the degree-one factor times the two sections on the degree-two factor, by positive degree and base change. The latter give a free pencil. The two equations of [the section test](scroll.md#2-two-equations-at-a-section) are a basis by reduction to the special fiber and vanish along the chosen exceptional section. Hence the common degree-one factor vanishes there even over the dual numbers. Their two vertical differentials along that section are dependent to first order. This contradicts the **simple** determinant zero proved in the test. For any of the other exceptional sections use the translate of the test by $G/K$, which acts transitively on the four sections and preserves the numerical polarization. This proves (2).

For the union take coordinates $(x,y,w)$ at $z$ with $E$ the $x$-axis, $R$ the $y$-axis and $y$ a coordinate pulled back from the base. The ideal of $C$ is $(xy,w)$. An infinitesimal displacement of the two equations by $(u,v)$ restricts away from $z$ on $E$ to a base displacement $u/x$. It extends as a section of $\mathcal O_E(z)$, after identifying the target tangent line with $\mathbb C$. But $H^0(\mathcal O_E(z))$ consists of constants. There is no pole, so $u(z)=0$. In particular a smoothing parameter is impossible.

The displacements therefore give ordinary normal sections on the two branches. Their images at $z$ in $T_zY/(T_zE+T_zR)$ agree, both given by $v(z)$. On $R$ the section vanishes because $N_{R/Y}=\mathcal O(-1)^{\oplus2}$, and on $E$ the translation in (2) maps isomorphically to the displayed quotient. Both vanish. Since the ideal is a local complete intersection, its normal sheaf is locally free on the reduced curve, and vanishing on both branches implies vanishing on the union.

## 3. Moduli and orientation

A pure one-dimensional sheaf of the indicated cycle is killed by the ideal of $C$. Its product by that ideal vanishes generically on both branches by multiplicity one, and any residual image would violate purity. It is a torsion-free sheaf of rank one on each branch. At the separating node a stable such sheaf must be a line bundle. Indeed after embedding into the pushforward of the two line bundles on the normalization obtained by discarding torsion, its image contains the two subsheaves vanishing at the preimages of the node. This follows by multiplying one branch at a time by the conductor. The remaining gluing subspace in the two fibers projects onto both, hence is a graph of an isomorphism or the full space. The full space splits the sheaf and violates stability.

Write $d_R,d_E$ for the two degrees, with $d_R+d_E=1$ by the normalization sequence. The maximal single-branch subsheaves have Euler characteristics $d_R$ and $d_E-1$. These must both be at most zero by stability and integrality, so $(d_R,d_E)=(0,1)$. Conversely these multidegrees give stability by [the gluing proof](scroll.md#5-stable-sheaves-throughout-the-two-chamber-cone). There is no gluing modulus at a separating node since rescaling either line identifies all nonzero identifications. This gives a family parametrized by $\mathrm{Pic}^1 E$.

For a line bundle on $C$ pushed forward to $Y$, the sheaf of first self-extensions is $N_{C/Y}$ by the local Koszul resolution. The local-to-global sequence and §2 therefore identify the tangent space to the stable sheaf moduli with $H^1(C,\mathcal O_C)$, dimension one. The family above already gives a proper curve of distinct points with this tangent space. Hence the moduli is smooth along it and the parametrization is an isomorphism onto a component. The support list exhausts the points. This proves the asserted disjoint union, without identifying which components have equal integral torsion labels.

Each component maps to a point under Hilbert–Chow. Its canonical line is trivial, so choosing the ordinary canonical line as the square root of the virtual one gives a Calabi–Yau orientation. As in [Maulik and Toda, §7, Remark 7.4](https://arxiv.org/pdf/1610.07303v4), the perverse sheaf on the smooth component is the constant sheaf shifted by one. Its three cohomology dimensions in degrees $-1,0,1$ give
$$
                         y^{-1}+2+y=(y^{1/2}+y^{-1/2})^2.
$$
Summing the eight components proves the result. An arbitrary nontrivial sign local system on an elliptic component could annihilate that contribution. The orientation requirement is material.

The [checks](checks/scroll_index.py) cover the covering degrees, branch arithmetic, node and polynomial identities. This calculation does not invoke an equivalence of the sheaf definition with a spacetime Hilbert space, or settle the spectrum at other charges.
