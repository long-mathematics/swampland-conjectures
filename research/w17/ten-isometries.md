# Isometry caps miss every vertical gap in degree 25

**30 December 2026.** We compare two magnetic tests on the [type $(1,10)$ cover](ten-geometry.md). Use a very general parameter and a Ricci-flat Kähler metric. Also avoid the real analytic equalities between the two quintic moduli and their conjugates specified in §1. Write degrees $(m,n)$ against $H,F$. In the test by [caps built from isometries](isometry-kernel.md), the common integral kernel is exactly
$$
                    \boxed{\mathbb Z\ \oplus\ 10\mathbb Z}.          \tag{1}
$$
This holds for the translations alone and even for the full metric group, including isometries that could change a flat background. **No number of arms in this construction can detect a pure vertical missing degree.** In contrast, the spin filling and quantized link constructions in §5 detect every one of the [vertical gaps](ten-vertical.md) with a single order-five character.

To recall the first test, let $s_i$ be isometries, $P_i$ integral three-cycles, and $\partial W=\sum_i(s_i P_i-P_i)$ for an integral four-chain. We test $\int_W\eta_{m,n}$ modulo one, where $\eta_{m,n}$ is the harmonic representative of the dual free degree. This includes any number of pairs, free or torsion classes and cancellation between arms. It concerns relative periods in the linear product problem.

## 1. Two distinguished singular fibers

Every isometry is holomorphic or antiholomorphic, by the [parallel splitting argument](isometry-kernel.md#1-the-metric-group). Namely a second independent parallel real two-form would be of type $(1,1)$ since $h^{2,0}=0$ by simple connectivity, Serre duality and the trivial canonical bundle. It gives a parallel splitting with a complex one-dimensional factor, impossible for a compact simply connected Ricci-flat manifold. This argument does not require a generic Kähler class.

Each holomorphic automorphism fixes $H,F$. Indeed both are nef and on the boundary, by their zero pairings with the exceptional sections and vertical curves respectively. They are primitive and span the rank-two group. Their cubes distinguish their rays. For an antiholomorphic automorphism apply this argument to the isomorphism with the conjugate variety, taking the corresponding ample signs. Hence the fibration is preserved up to an automorphism of its base, and the contracted sections are preserved as a set. The section translations are normalized, since conjugation sends a translation on smooth abelian fibers to a translation, and the image of the origin section gives a section. We have [identified all sections with $\Gamma$](ten-fibers.md#1-translation-at-the-boundary-of-the-pencil). In particular the unique involution $\iota\in\Gamma$ is central in the metric group. Conversely $\Gamma$ preserves both divisor classes, hence the metric by uniqueness.

It follows that an isometry permutes the two elliptic quintics. Their $j$-invariants vary independently and nontrivially with $[u],[v]$ in [the separated coordinates](ten-geometry.md#1-geometry-and-notation). Here is a verification of nonconstancy. Each curve is an elliptic normal quintic with marked faithful translations by $\Gamma_5$. At a fixed elliptic modulus, up to translation there is just one degree-five line, and there are only finitely many markings. For each marking the realizations in this fixed coordinate representation differ by the projective centralizer of the shift and clock. That centralizer is finite, since a centralizing projective map commutes with lifts up to a finite character and the representation is irreducible. But the curves vary. The five Pfaffians have distinct clock weights spanning the quadratic ideal, and in one weight their three coefficients are, up to fixed signs and order, $u_1^2,u_1u_2,u_2^2$. This follows at once by deleting index zero in $A_u$. The analogous argument uses $v$ on the other plane.

Consequently we may take the two moduli to be distinct and neither to equal its own conjugate or the conjugate of the other. There is no antiholomorphic isometry, and every isometry fixes each quintic and its unique singular fiber. It preserves the family of conics there. Indeed it lifts to the normalization and must preserve the ruling since rational curves project constantly to the elliptic base.

## 2. A unit vertical character

For a two-cycle $Q$ use its Hodge differential character $c_Q$ of degree four, with curvature the harmonic representative of its dual and characteristic class $\operatorname{PD} Q$. We use naturality for orientation-preserving isometries and [Harvey, Lawson and Zweck, (12.3) and Corollary 12.11](https://arxiv.org/pdf/math/0512251v1) for the character of a boundary. By [the character criterion](isometry-kernel.md#2-a-criterion-for-the-kernel), a degree lies in the common kernel exactly when some differential character of that curvature is invariant under all isometries being tested.

Fix either quintic $E$ and one of its conic rulings $R_x$. The character $c_E$ is invariant by §1. The character $c_{R_x}$ is independent of $x$ and hence also invariant. In detail, for a loop of conics the swept three-cycle has zero pairing with every real three-class. Scale that real class by any real number and reduce modulo one. Its restriction to the smooth abelian fibers vanishes since the real local system has no invariants. Thus the [ruling specialization](ten-vertical.md#2-which-shift-acts-on-the-cover) gives zero modulo one for every scaling, proving the assertion. Fiber integration on the normalized ruled surface takes the pullback of a harmonic three-form of pure type to a closed holomorphic or antiholomorphic one-form, or zero. Its periods all vanish by the loop calculation, so it is identically zero. Thus even an **open** path of rulings sweeps a chain with zero harmonic projection. This gives the character equality by the cited corollary.

The degrees are $5$ and $2$. Therefore
$$
                              c_E-2c_{R_x}
$$
is invariant with curvature $\eta_{1,0}$. This proves vertical invisibility without requiring a projective classification of the whole isometry group.

## 3. Translations of flat characters

Let $Y^\circ$ lie over the punctured smooth base $B^\circ$ and put $U_1=\mathbb R/\mathbb Z$. Restriction to smooth fibers defines
$$
                 r:H^3(Y,U_1)\longrightarrow\Gamma
$$
by [the section calculation](ten-vertical.md#2-which-shift-acts-on-the-cover). Every translation fixes every element of $\ker r$. Here is a verification that also handles the conic fibers.

First $H^3(Y,U_1)\to H^3(Y^\circ,U_1)$ is injective. By divisibility this follows from surjectivity on integral third homology in the other direction. The cokernel maps injectively to $H_3(Y,Y^\circ;\mathbb Z)$, identified by duality with the integral third cohomology of the disjoint union of singular fibers. The map into it from $H_3(Y;\mathbb Z)$ is restriction of the Poincaré duals. Such cohomology classes restrict to zero on a smooth fiber, since its integral third cohomology is the first homology lattice by duality and has no nonzero invariants. Restriction to a singular fiber is zero too by the following injection into nearby cohomology.

In the [annular description](scroll-characteristic.md#2-integral-monodromy-at-one-double-curve) of a nearby fiber $T$, collapse the middle $E'\times S^1$ of the annulus onto the double curve $E'$ to get the singular fiber $T_0$. This is the specialization map, using the smooth product trivializations on the cut complement and radial collapse in the annulus. Its two maps to the local total space before and after collapse are homotopic. In the local model $xy=t$ one may contract $t$ to zero keeping the end coordinates fixed on the cut boundary, squeezing the middle circle to the origin and interpolating the two radial intervals linearly in log radius away from the pinch or directly by the coordinate $|x|-|y|$. For the latter choice normalize that coordinate by its positive endpoint at each $|t|$, keep the angles constant along the radial base path, and take the limit at zero. The two intervals then give the two disks continuously, as needed.

The collapse is a pushout along a cofibration. The restriction $H^1(T;\mathbb Z)\to H^1(E'\times S^1;\mathbb Z)$ is onto by the mapping-torus calculation there. Its degree-two counterpart is therefore onto by exterior products on the three-torus. The pushout cohomology sequence gives an injection $H^3(T_0;\mathbb Z)\to H^3(T;\mathbb Z)$, since $H^3(E';\mathbb Z)=0$. This proves the required surjectivity on homology and the injectivity above.

Finally a class in $\ker r$ restricts over the graph spine of $B^\circ$ to an edge class in $H^1(B^\circ,H^2(T,U_1))$. Every translation fixes that group by the fiberwise action on cohomology. This proves the assertion on $Y$. In particular, writing $\Delta_g=T_g^*-1$ for a translation, on flat characters we have
$$
                  r\Delta_g=0,\qquad \Delta_h\Delta_g=0
                                   \qquad(g,h\in\Gamma).              \tag{2}
$$

## 4. The horizontal order

Let $R$ denote the origin section and write
$$
                         b_g=\Delta_g c_R .
$$
It is flat and $r(b_g)=\pm g$, by naturality of the characteristic class and the [path argument for section differences](ten-vertical.md#2-which-shift-acts-on-the-cover). If a character of curvature $\eta_{0,n}$ is invariant, write it as $nc_R+\chi$ for a flat $\chi$. Applying $r$ to the translation differences forces $ng=0$ for all $g$, hence $10\mid n$. The invariant vertical unit permits subtraction of the first degree in any mixed charge.

For sufficiency we can avoid computing the whole torsion group. For a translation of order $l$ equation (2) implies
$$
     l\Delta_g b_g=0,\qquad
          0=\sum_{i=0}^{l-1}(T_g^*)^i b_g
                      =l b_g+\binom l2\Delta_g b_g.                 \tag{3}
$$
Thus $5b_g=0$ for order five, and $2b_\iota=-\Delta_\iota b_\iota$ with $4b_\iota=0$. For an order-five translation $\Delta_g b_\iota$ is killed by five using (2), and by four since $4b_\iota=0$, hence vanishes. Consequently
$$
                             c=10c_R+b_\iota
$$
is invariant under $\Gamma_5$ and also under $\iota$, the latter since $10b_\iota+\Delta_\iota b_\iota=8b_\iota=0$. These generate $\Gamma$. It is invariant under the full metric group as well. Indeed any isometry pulls $c_R$ back to a translate of $c_R$ and commutes with $\iota$, so its pullback of $c$ is just a translate of $c$. This completes the proof of (1).

## 5. A different magnetic test at exactly the same electric gaps

The relation $p_1/4\leftrightarrow(-35,0)$ gives the [liftable spin-filling characters](flat-meridian.md)
$$
             \alpha(m,n)=am/35+tn\pmod1,\qquad
                     a\in\mathbb Z,\quad t\in\mathbb R/\mathbb Z .
$$
Here the filling carries an integral half of the spin class with no circle component on the rim, and any chosen flat difference is retained. A half turn on the first degree is impossible within this test, since 35 is odd. A **fifth turn** is allowed and detects every missing degree in [the entire vertical table](ten-vertical.md), including one and three for the effective involution.

There is also a concrete full-link construction of precisely order five. Use the [two-boundary construction](magnetic-link.md#5-general-free-lattices) with auxiliary smooth complete intersection $Z_{2,4}\subset\mathbb P^5$ and its hyperplane $h$. The input numbers are
$$
 \begin{array}{c|c|r|r}
       &\text{line}&\int(p_1/4)\cdot\text{line}&\int\text{line}^3\\ \hline
 Y &4H&-140&1600\\
 Z_{2,4}&5h&-140&1000 .
 \end{array}
$$
Indeed $c_2(Z_{2,4})=7h^2$ and $h^3=8$. The cubic correction is one sphere product labeled by $x+y+100z$. Mark five copies of a vertical unit on $Y$ and four copies of a degree-one homology class on $Z_{2,4}$ by the extra four-label. Their mixed numbers both equal 20. These are topological classes represented by framed spheres as in the cited construction, without a requirement of holomorphic representatives. Mark the horizontal unit against zero. With coefficient $p/5$ the inner flux is $p h$ times the integral two-sphere form and the exterior class is $4pH/5$. If $5\nmid p$, the meridian times the chosen vertical unit has exact order five in the core by the four-label and its flat holonomy. Thus $4p/5$ is fixed by the absolute field class on the full measuring link with its specified product decomposition. The [scale construction](common-scale.md) applies with fixed denominator five, using $p\equiv1\bmod 5$ for a negative fifth turn. Reversing the orientation of the measurement gives the positive one.

This comparison excludes an inference from the entire isometry kernel to all admissible magnetic periods. If the order-five link can be realized as a physical magnetic reading on the cover with the same flat difference, and all the supported vertical degrees give qualifying particles, then the W17 inclusion follows **on the vertical ray** in this example. The classical link and sheaf arguments do not establish those two hypotheses.

The [checks](checks/ten_isometries.py) cover the two coprime degrees, marked curve weights, translation correction, order-five bordism labels and gap detection.
