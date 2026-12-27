# W17 · Magnetic monodromy and translated Wilson loops

27 December 2026 · [Electric indices](W17-INDICES.md) · [Geometric slicing](W17-AREA.md) · [Differential exterior](W17-DIFFERENTIAL-EXIT.md) · [Capped pairs](W17-CAPPED-EXIT.md)

**Result.** In the toroidal parent the obstruction to returning a magnetic lift around a base cone is exactly the nine-element discriminant group. The two null generators give a pure momentum jump and a pure winding jump in Narain coordinates. Separately, a translated-loop test gives a lower bound on the total absolute curvature of a compensating source if its differential character is trivial on a positive fraction of probes. This bound requires neither thickness control nor the disk-period assumption of the cap calculation.

The first test concerns **locally quantized toroidal charges**. The second concerns **differential characters** on a closed magnetic link and detects the Wilson character of the original geometric frame. Both use probes on the regular locus. No microscopic action or identification of every defect with a toroidal soliton is assumed.

## 1. The two jumps

Write $T_i=\mathbb C/L_i\mathbb Z[\omega]$, $\omega=\exp(2\pi i/3)$, and $Y=T_1\times T_2$. Let $G=\mathbb Z/3$ act with weights $(1,-1)$. Take $T_1$ as the Wilson fibre and $T_2/G$ as the base, away from the three marked base points. A loop about any one of them rotates the fibre by one generator or its inverse. Fix the orientation giving the matrix

$$
 R=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}
$$

in the basis $1,\omega$. Changing the orientation inverts the transport. Use the data of [Reece and Rudelius, §4](https://arxiv.org/abs/2603.04494) with both shifts in the first block of $\Lambda=E_8\oplus E_8$,

$$
 3V=(1,-1,0^6),\qquad 3W=(0,0,1,1,2,0,0,0),\qquad W^2=2/3 .
$$

The gauge shift acts on states by phases and has trivial linear action on gauge charges. In the smooth toroidal parent take the charge lattice $N$ of signature $(18,2)$, following [Narain, Sarmadi and Witten](https://doi.org/10.1016/0550-3213(87)90001-0). It is self-dual for the bilinear form below, which we also use to identify its dual magnetic lattice. For $p\in\Lambda$ and $k,w\in\mathbb Z^2$ put $s=w_1+w_2$, $\mathbf e=(1,1)^t$ and

$$
 n=(P,q,w),\qquad
 P=p+sW,\qquad
 q=k-\left(p\cdot W+\tfrac{s}{3}\right)\mathbf e,\qquad
 n^2=P^2+2q^t w=p^2+2k^tw .
 \tag{1}
$$

Here $q$ is the momentum label with the Wilson correction and $w$ the winding label. Metric and two-form moduli enter the positive kinetic norm separately. A vector in the magnetic copy with only integral $q$ pairs with **electric winding**, and one with only $w$ pairs with **electric momentum**. Thus these jumps concern respectively the magnetic sectors of the reduced two-form and the Kaluza–Klein vectors. A dual-lattice element alone does not guarantee a dynamical brane.

Write $g(P,q,w)=(P,R^{-t}q,Rw)$. This preserves $N$. Indeed the new $s$ is $s-3w_2$ and the new $p$ is $p+3w_2W$. In reconstructing $k$ the changed scalar $p\cdot W+s/3$ differs by $w_2$, and $R^{-t}\mathbf e-\mathbf e=(-3,0)^t$. These shifts are integral in (1). Directly from (1),

$$
 \begin{aligned}
 L=N^g &= \{\lambda\in\Lambda:\lambda\cdot W\in\mathbb Z\},\\
 M=\operatorname{pr}_P N &=\Lambda+\mathbb Z W=L^\vee,\\
 K=\ker(\operatorname{pr}_P|_N)
   &=\{(0,q,w):q\in\mathbb Z^2,\ w\in\mathbb Z^2,\ w_1+w_2=0\bmod 3\}.
 \end{aligned}                                                        \tag{2}
$$

For the last identity, $P=0$ forces $s$ divisible by three and $q=k+(s/3)\mathbf e$. We have $[\Lambda:L]=[M:\Lambda]=3$. The quotient $M/L$ has exponent three since $3W\in L$. It is the same nine-element quotient as in the [electric calculation](W17-INDICES.md), for the single Wilson torus.

**Mismatch theorem.** There is an isomorphism

$$
 \boxed{\quad M/L\ \longrightarrow\ K/(g-1)K,\qquad
       P\bmod L\ \longmapsto\ (g-1)n\bmod (g-1)K .\quad}                 \tag{3}
$$

Here $n$ is any lift of $P$. In particular a lift of a nonzero class cannot return unchanged by allowing both types of torus charge.

**Proof.** The ambiguity of the lift is exactly $K$, and shifts by $L$ use invariant lifts. A zero class on the right gives $(g-1)n=(g-1)k'$ for some $k'\in K$. Then $n-k'$ is invariant, proving injectivity. Both blocks of $g-1$ on the internal real space have determinant three, so the target has order nine. Equivalently, internal projections of $N$ fill $K^\vee$ by primitivity and unimodularity. Thus $(g-1)K^\vee=K$, and (3) identifies the jump with the discriminant class in the complementary lattice.

More explicitly, the two quotient coordinates for $j=(0,q,w)\in K$ are

$$
 (q_1-q_2,\ w_2)\pmod 3 .
$$

Indeed the first functional kills $(R^{-t}-1)\mathbb Z^2$ and has index-three kernel. The winding lattice in (2) is $(R-1)\mathbb Z^2$ and $(R-1)^2=-3R$, so its coinvariants are read off from $w_2$. Put $m=e_3+e_6$ in the first block. The following two lifts have $k=0$.

| $P$ | $p$ | $q$ | $w$ | Jump in $q$ | Jump in $w$ |
| --- | --- | --- | --- | --- | --- |
| $m$ | $m$ | $(-1/3,-1/3)$ | $(0,0)$ | $(1,0)$ | $(0,0)$ |
| $W-m$ | $-m$ | $(0,0)$ | $(1,0)$ | $(0,0)$ | $(-1,1)$ |

Both gauge representatives have square two, pair trivially with $V$, and have mutual pairing $1/3$ modulo one. They give the two isotropic generators for the quadratic form $P^2/2\bmod1$. They therefore realize the two **algebraic** directions needed for a fixed magnetic group in the RR index problem. A single marked modulus can require less.

For a piecewise locally constant lift on a cut base loop the sum of its jumps in a common frame is the mismatch, up to orientation. Indeed choose the frame on an interval and impose the endpoint identification by $g$. Telescoping gives the claim. Changing the cut or translating a jump by $g$ leaves the class unchanged. With a fixed invariant positive norm on the internal space, the total norm of jumps is at least the shortest norm in the nonzero coset of (3), strictly positive by discreteness. This is a lattice bound. Turning it into an energy bound requires a uniform lower cost for jumps and a demonstration that the lift is measured on the regular slices. A through-going defect can pierce the test spheres, and a varying non-Abelian background need not provide a marked locally constant lift.

## 2. A differential test using translated Wilson loops

In the original geometric frame take $B_r=S_r^2\times Y$, a linking sphere times the covering tori. Use a smooth degree-four differential $G$-equivariant character $\check J$ whose integral characteristic class satisfies

$$
 \int_{S_r^2} c(\check J)=\beta\chi_m .
 \tag{4}
$$

The character is a proposed compensator, in the sign convention $dH=Q-J$ with $J$ its normalized curvature. Use integer periods and additive holonomy in $\mathbb R/\mathbb Z$. Integrate the character over the sphere, or evaluate it directly on $S_r^2$ times one-cycles. See [Bär and Becker](https://arxiv.org/abs/1303.6457) for differential characters, [Redden](https://arxiv.org/abs/1602.06921) for differential Borel cohomology and [Witten, §2](https://arxiv.org/abs/hep-th/9907041) for the heterotic phase problem. For the test use the equivariant line with connection $\check{\mathcal L}$ obtained by this integration, of class (4) and curvature $j=\int_{S_r^2}J$. One can equivalently take these slant data as hypotheses.

In coordinates $(x,y,u,v)$ of period one in the bases $1,\omega$ of the tori, let $\gamma_{yuv}$ be the $x$-circle. Almost every such circle is entirely in the free locus. Use normalized Lebesgue measure in the three transverse coordinates. Define

$$
 \mu_r=\Pr_{y,u,v}\big\{\check J(S_r^2\times\gamma_{yuv})=0\bmod1\big\}.
$$

Put $A_i=\sqrt3 L_i^2/2$, $\mathcal V=A_1A_2$, and

$$
 D=\min\left\{\frac{A_1+2L_1L_2}{4},
       \ \max\left(\frac{A_1}{\sqrt{12}},\sqrt{\frac{5}{72}}\,L_1L_2\right)\right\}.
$$

Then in the flat product metric in quotient units,

$$
 \boxed{\qquad
 \frac13\int_{B_r}|J|\,dV\ \ge\ \frac{4\mathcal V}{27D}\,\mu_r .
 \qquad}                                                               \tag{5}
$$

Only the tangential restriction of $J$ to the link is needed. The factor $1/3$ converts the covering integral to the quotient. The translated families in the proof are on the cover.

**Proof.** Let $\check{\mathcal L}_0$ be the flat equivariant Wilson line with the same first Chern class. Its $x$-holonomy is $\epsilon/3$ modulo one with $\epsilon=\pm1$. This notation covers both Bockstein signs and the opposite magnetic charge. On isomorphic equivariant lines the two connections differ by a globally defined invariant real one-form $b$ in integral units, with
$\check{\mathcal L}-\check{\mathcal L}_0=\iota(b)$ and $db=j$. Here one uses the classification of equivariant lines by integral Borel degree two, or directly the topologically trivial part of differential cohomology. Set

$$
 \phi(y,u,v)=\int_0^1 b_x\,dx .
$$

Its mean is zero. The average of the components of $b$ in the parallel coframe on $Y$ is an invariant constant covector, and the rotation fixes none. Where the measured character is zero, $\phi\in\mathbb Z-\epsilon/3$, which implies $|\phi|-\epsilon\phi/3\ge4/9$. The expression is nonnegative elsewhere. Hence

$$
 \frac49\mu_r\le\int_{[0,1]^3}|\phi| .
 \tag{6}
$$

The same proof gives $(4/9-4\delta/3)\mu_r(\delta)$ on the left when the test is distance at most $0\le\delta<1/3$ from trivial holonomy.

For the upper bound, let $a=(y,u,v)$ be uniform and let $\Delta$ be an independent uniform displacement on this three-torus, with any choice of lifts. Since $\phi$ has mean zero, Jensen's inequality gives

$$
 \int|\phi|\le {\mathbb E}_{a,\Delta}|\phi(a+\Delta)-\phi(a)|
 \le \frac1{\mathcal V}\int_Y
     {\mathbb E}_{\Delta}|j(\Delta,\partial_x)|\,dV .
 \tag{7}
$$

Indeed integrate along the straight lifted displacement, using
$\partial_\Delta\phi=\int_0^1 j(\Delta,\partial_x)\,dx$
by periodicity, and translate $a$ at each intermediate time. Choosing all three lifts in $[-1/2,1/2]$ gives the first coefficient in $D$ by the triangle inequality, since $\|\partial_y\wedge\partial_x\|=A_1$ and the other two areas are $L_1L_2$.

For the second coefficient choose the $y$ lift as before, and the displacement on $T_2$ uniformly in the centred Voronoi hexagon. This is again a uniform displacement modulo the lattice. Its covariance in an orthonormal frame is $(5L_2^2/72)I$. In fact the centre-to-vertex distance is $L_2/\sqrt3$. In each of six triangles from the centre to adjacent vertices the mean squared radius is $5/12$ times the squared vertex distance, by barycentric integration. Rotation splits this second moment equally between two axes. The $y$ coordinate is independent with variance $1/12$. The three bivectors obtained by wedging $\partial_x$ with $\partial_y$ and with the two orthonormal axes of $T_2$ are mutually orthogonal, of lengths $A_1,L_1,L_1$. Cauchy–Schwarz in the displacement probability space therefore bounds the expectation in (7) by the second coefficient times $|j|$. Finally $\int_Y|j|\le\int_{B_r}|J|$ by fibre integration in the product metric. Combining this with (6)–(7) proves (5).

## 3. What the probes distinguish

* If the differential character is trivial off a specified source region, $\mu_r$ is at least the fraction of products $S_r^2\times\gamma_{yuv}$ missing that region. This is a statement about the **differential restriction**, stronger than vanishing curvature there. A free flat character with the prescribed Wilson class gives $J=0$ and $\mu_r=0$, in agreement with (5).
* With an energy lower bound by $c>0$ times the absolute source curvature integral, radial coarea on the disjoint shells about two ends at distance $L$ gives

$$
 E\ge \frac{4c\mathcal V}{27D}
  \int_{r_c}^{L/2}(\mu_r^++\mu_r^-)\,dr .
$$

In particular a fixed positive mean fraction suffices for a linear lower bound. Jensen's inequality on each link also supplies the low-density necessity of [the cap calculation](W17-CAPPED-EXIT.md) if a fixed positive fraction is available on every regular radius. The absolute curvature estimate alone cannot exclude a spreading source with a cost quadratic at low density.

* Conversely, if the total integral of $|J|$ on the two shells is sublinear, (7) implies that the slanted holonomy approaches the **nontrivial Wilson value** in mean circle distance over radii and translations. This follows because that distance is bounded by $|\phi|$. Thus assigning a flat differential compensator at no cost changes a measurement accessible on the regular locus.
* The proof uses smooth data on the covering link. A singular source requires control of its traces or a regularization preserving the probe measurements. No torsion information is recovered from the real Bianchi equation alone. The estimates do not decide whether the microscopic sector has the required differential trivializations, quantized lifts, positive energy comparison or a dynamical endpoint.

AI-generated research note. Internal checks only.
