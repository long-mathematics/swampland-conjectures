# W17 · Transport of the tensor class and migration to the first wall

26 December 2026 · [Paper II](papers/heterotic-fivebranes.tex) · [Area theorem](W17-AREA.md) · [Independent calculations and priority](W17-TRANSPORT-AUDIT.md)

**Status.** For the RR data, the wall value used in Paper II does not by itself determine the interior tensor class. In the localized K3 curvature model with no extra fractional corner source, the entire three-primary background obstruction **vanishes in the interior**. For the bulk exchange model there is an exact migration barrier. We extend the barrier to bending graphs under a uniform error estimate and a local thickness condition. We also construct two ways that conclusions based only on rigid bulk exchange could fail. The fixed-plane theory of the physical brane is still needed.

## 1. Flux through a shrinking link

Use the RR quotient $X=(T_1\times T_2)/G$ of the [area theorem](W17-AREA.md), $G=\mathbb Z/3$ acting with weights $(1,-1)$. The trivial-gauge wall (wall two) is at $s=0$, the Wilson wall (wall one) at $s=H$. Fix one site. Use dimensionless flux units and double the shifted C-field. Write $\mathcal F$ for its double curvature and $h$ for its additive doubled holonomy in $\mathbb R/\mathbb Z$. Doubling loses no three-primary information. Use $\lambda=p_1/2$ and the convention of [Diaconescu, Freed and Moore, §12](https://arxiv.org/pdf/hep-th/0312069). At the right wall the doubled class is $\lambda-2a_R$, at the left it is $2a_L-\lambda$, with $R$ the trivial wall. We compute the background before inserting a probe.

At a fixed point $\lambda=y^2$ since the weights are $1,-1$ and $y$ is the degree-two generator of $BG$. The RR shift has half-square of its numerator $1+3i^2$, so $a_L=y^2$, $a_R=0$. Both doubled wall restrictions are $y^2$. The undoubled candidate is $2y^2$, as in Paper II.

Take $L_r=S^3_r/G$ with boundary orientation of the complex ball. The following hypotheses specify the continuation.

1. The doubled differential character obeys Stokes on the punctured slab and extends smoothly in orbifold charts at each **interior** site. At the wall use the limiting spin and gauge Chern–Simons holonomy on the link. No smooth extension across the corner is assumed.
2. The wall-two tangent cap is the ordinary crepant $A_2$ cap, with gauge class zero. Its limiting doubled curvature integral is $q=-8/3$. Thus $h_0(L_r)\to q\bmod1$. This fixes the link sign. The cap has Euler number three (two spheres meeting once), with limiting Gauss–Bonnet boundary term $1/3$ from the flat end. Since $c_1=0$, $\lambda=-c_2$. Equivalently the nine identical caps carry $-24$ on K3.
3. Define $Q$ as the limiting **outgoing** doubled flux through a small four-dimensional hemisphere about the wall point in the half-space quotient, excluding the flat base. Use ambient orientation $ds\wedge\mathrm{vol}_4$. Assume closure away from the corner and no other magnetic sources in this local calculation. In the minimal model $Q=q$; below we derive this for a specified field and also allow mismatches.

**Transport formula.** The interior background restriction has doubled holonomy
$$
 h_{\rm int}=q-Q\pmod1. \tag{1}
$$
In particular the interior three-primary restriction is zero exactly when $Q-q$ is integral. An extra third of a unit in the doubled flux changes the answer.

**Proof.** The boundary of $[0,s]\times B_r$ is the top ball minus the bottom ball **minus** the side with product orientation $du\wedge\mathrm{vol}_{L_r}$. Excise the corner. In the shrinking limit the top integral tends to zero by interior regularity and the punctured bottom integral tends to zero for the locally flat wall data. The inner hemisphere enters with negative sign. Hence the product-oriented side integral tends to $-Q$. Stokes on that side gives $h_s(L_r)-h_0(L_r)\to-Q$. An orbifold-smooth curvature contributes vanishing holonomy in the limit after subtracting the flat stabilizer character by radial contraction. The link classifying map sends its fundamental class to a generator of $H_3(BG)=\mathbb Z/3$ (equivalently use the sphere bundle of the weight pair, whose Euler class generates degree four). The flat stabilizer character therefore detects the degree-four torsion injectively. This proves (1).

**Two realizations of the minimal boundary law.**

- In a smooth cap regularization first send the cap scale to zero at fixed hemisphere radius. With matching doubled boundary curvature and no added magnetic current, Stokes on the filled half-ball equates the outgoing integral with the bottom cap integral. This needs the filled geometry and closure throughout the regulator. It does not assert a deformation of the physical spectrum.
- Locally in the unwarped half-space put $z=(s,x)$, $x\in\mathbb R^4$, and use the invariant angular four-form
$$
 \mathcal F=\frac{6q}{|S^4|}\frac{\iota_z(ds\wedge d^4x)}{|z|^5}.
$$
It is closed, has outgoing quotient flux $q$, and its pullback to $s>0$ tends to $q$ times the point measure on the quotient as $s\downarrow0$. On the product-oriented side its integral up to height $s$ is
$$
 -\frac{3q}{2}\int_0^{s/r}(1+t^2)^{-5/2}dt\ \longrightarrow\ -q.
$$
The coefficient uses $|S^3|/|S^4|=3/4$ and the quotient factor $1/3$. Regular additions leave this limit unchanged. This is a local field model, not a positive-warp solution at the negative source. The undoubled $-4/3$ coincides with the unbroken-wall magnetic charge in [Faux, Lüst and Ovrut, Appendix A.5](https://arxiv.org/pdf/hep-th/0010087) in the corresponding convention.

**Consequence for a wrapped fibre.** For $Q=q$ at all three sites of a fibre, the doubled background is trivial there in degree four. Indeed in $H_G^4(T_2;\mathbb Z)$ the three restrictions are jointly an isomorphism to $(\mathbb Z/3)^3$: cover by invariant disks and the free complement, whose quotient is a surface with boundary, with free annular overlaps. The same decomposition gives $H_G^3(T_2;\mathbb R)=0$. On the internal surface the four-form is zero and there is no continuous flat ambiguity. We take the external directions contractible and turn off external probes. For the unit-link prescription of Paper II the normal Euler correction vanishes by the trivial external two-plane. Thus there is no residual three-primary **background** source in that prescription. A constant nonzero extension of the wall class would instead require $Q=0\bmod1$. It cannot be combined with the minimal corner flux in (1).

**Intrinsic tensor data.** The smooth self-dual theory can have a torsion source [Monnier, (2.12)](https://arxiv.org/pdf/1310.2250). One sufficient test for its odd part to vanish is an inversion-invariant refinement in the smooth mapping-torus description: on the isotropic subgroup of torsion gauge transformations the normalized quadratic refinement is a character. If $q_c(-u)=q_c(u)$ it is killed by two, hence trivial at three. The argument also works for a unique inversion-invariant allowed source. A defect that picks a linear character can evade it. Extending this condition to the actual intersecting orbifold theory requires a derivation. Absence of the background source is not such a derivation.

## 2. Motion of the two wrapped components

Let $B=\operatorname{area}(T_2)/3$ and $d=L_1/\sqrt3$ be the separation of the fixed columns. The warped metric [Witten, (3.16)](https://arxiv.org/pdf/hep-th/9602070) has external factor $U^{-1/3}$ and internal factor $U^{2/3}$. At positive warp the volume density of an M5 on four external and two internal directions has warp power $-4/6+2/3=0$, even for an interval graph. A purely external six-form potential has zero pullback. These observations concern a fluxless probe. They explain why varying K3 volume by itself supplies no migration barrier.

Use the leading image interaction of the [smooth relative](papers/w17-torsion-fivebranes.tex), now as a model on the singular quotient. Reflection has equal magnetic image sign. Assume cancellation of each isolated self-force. For rigid positions $u,v\in[0,H]$ the position-dependent pair energy per spectator volume is
$$
 V=-C[g(u-v)+g(u+v)],\qquad C>0,
$$
$$
 g(y)=\int_0^\infty\frac{K_t^{T_1}(p_+-p_-)}{4\pi t}
 \left(K_t^{\mathbb R/2H\mathbb Z}(y)-\frac1{2H}\right)\,dt.
$$
The subtraction removes the infrared constant. Integrating the invariant bulk propagator along the second torus removes its nonconstant modes. The fixed columns are invariant, so the quotient multiplicity enters the positive prefactor. This omits localized propagators and boundary mixing. We do not set their physical coefficients to zero by fiat.

**Rigid minimax theorem.** The least possible maximum excess over $V(0,0)$ on a continuous path to first contact of either rigid sheet with wall one is
$$
 C\Delta,\qquad \Delta=g(0)-g(H)>0. \tag{2}
$$
Every such path crosses $u+v=H$, where the first kernel is at most $g(0)$. The diagonal attains the bound because the circle heat kernel decreases to the antipode (also immediate from the positive factors in the Jacobi product for theta three). In particular a staggered crossing cannot reduce the saddle. Starting at $(s,s)$ for $0<s<H/2$ costs $C[g(2s)-g(H)]$ instead. Uniform perturbations of absolute size $\eta$ change these minimax excesses by at most $2\eta$.

Independently, Fourier expansion on the doubled interval followed by the four-dimensional massive Green integral gives
$$
 \Delta=\frac2H\sum_{n\ge1\ {\rm odd}}\sum_{\ell\in\Lambda_1}
 \frac{m_nK_1(m_nr_\ell)}{4\pi^2 r_\ell},
 \quad m_n=n\pi/H,\quad r_\ell=|p_+-p_-+\ell|.
$$
All terms are positive. The three nearest images alone at $n=1$ give a rigorous lower bound. For $H=L_1=1$ it is approximately $0.14823429$, while the full difference is about $0.16620682$. This is a Green function difference, without the factor $C$.

## 3. Bending, first contact and a sufficient stability condition

Take invariant Lipschitz interval graphs $u,v$ over $Q_2=T_2/G$ with averages $\bar u,\bar v$. Write $D_f=\int_{Q_2}(\sqrt{1+|\nabla f|^2}-1)$ and $D=D_u+D_v$. Here $D_f$ denotes excess area only. Let $\tau$ be the fivebrane tension. Work with the following explicit energy hypothesis, removing a common constant:
$$
 \mathcal E=\tau D+V(\bar u,\bar v)+R,\qquad
 |R|\le\eta+K\sum_{f=u,v}\int |f-\bar f|. \tag{3}
$$
For a mutual interaction given by integrating a smooth separated pair kernel, $K$ can be taken as the maximum of its absolute first height derivatives integrated over the opposite sheet, with the supremum in heights taken inside the integral. Spatial separation $d>0$ regularizes that kernel. Derivative couplings, self terms and defect forces require separate bounds.

Put $P=2L_2$ and $k=KP/\tau<1$. Averaging translates along the two lattice generators gives $\int|f-\bar f|\le P\int|\nabla f|$. The identity $|\nabla f|^2=(\sqrt{1+|\nabla f|^2}-1)(\sqrt{1+|\nabla f|^2}+1)$ and Cauchy–Schwarz give the joint bound $\sqrt{D(D+4B)}$ on total variation. Minimizing $D-k\sqrt{D(D+4B)}$ yields
$$
 \mathcal E\ge V(\bar u,\bar v)-\eta-2B\tau(1-\sqrt{1-k^2}). \tag{4}
$$
Thus migration through mean sum $H$ retains (2) less $2\eta+2B\tau(1-\sqrt{1-k^2})$. For fixed shape and a smooth interaction of scale $C\Delta$, $KP=O(C\Delta/B)$; the bending loss is second order in $C\Delta/(\tau B)$.

**First contact is different.** A tent of radius $r$ and height $H$ above a fixed point reaches wall one at excess area at most $\pi Hr/3$ and mean displacement $O(Hr^2/B)$. A continuous path growing the tent obeys the same bounds. All three sites can be touched simultaneously. Even smooth rounded tents have this limiting behavior. For $R=0$ in (3), first contact therefore has zero infimum barrier without a thickness assumption. Contact alone does not convert the charge.

**Quantitative throat test.** Suppose a graph $f$ reaches $H$ while $\bar f\le H/2$. Let $A_*$ be its graph area over $f\ge3H/4$. Then
$$
 A_*\le D_f\left(1+\frac{96\sqrt3(D_f+2B)}{H^2}\right). \tag{5}
$$
In unit lattice coordinates lift $h=f-\bar f$ to the full torus. Each of its two normalized absolute derivative integrals is at most $A=(L_2/B)\int_{Q_2}|\nabla f|$. Write the mean-zero function as the average of its differences from translates over the centred unit square. Each mean absolute translation is $1/4$, so the normalized $L^1$ norm is at most $A/2$. At each point bound $|h|$ by its absolute line average plus the line integral of the absolute derivative, once in each direction. Multiply and integrate. The bounds depend on separate coordinates, giving $\int_{Q_2}h^2\le B(3A/2)^2$. The coefficient $(3/2)^2 L_2^2/B=(9/2)\sqrt3<6\sqrt3$. Chebyshev at $H/4$ and the variation estimate give (5).

Assume now that every graph point at height in $[13H/16,15H/16]$ has graph area at least $c r^2$ in its ambient radius-$r$ ball, for a common $r\le H/64$. Along a path on the graph from a below-average or average point to contact, choose heights spaced $3r$ in this band. At least $H/(24r)$ disjoint balls lie above $3H/4$. Hence
$$
 \frac{cHr}{24}\le D_f\left(1+\frac{96\sqrt3(D_f+2B)}{H^2}\right). \tag{6}
$$
This is a lower density assumption on the crossing region only. No bound on a wall core was used.

**Combined test.** Fix an allowed excess $J>0$ above the initial energy at $(0,0)$. If
$$
 J<C[g(0)-g(H/2)]-2\eta-2B\tau(1-\sqrt{1-k^2}),
$$
no path below that budget crosses mean sum $H/2$ by (4). Along it,
$$
 D\le D_*=\frac{(J+2\eta)/\tau+2Bk^2/(1-k)}{(1-k)/2}.
$$
Indeed $\sqrt{D(D+4B)}\le D+2\sqrt{BD}$ and Young's inequality give this bound. If the right side of (6) with $D_*$ in place of $D_f$ is less than $cHr/24$, even a first contact is impossible along the path.

At common scale $L$ with $C\Delta/\tau=O(l_{11}^3/L)$ as in eleven-dimensional bulk exchange ($C/\tau$ of order $\kappa_{11}^2\tau B$), $\eta,J=O(C\Delta)$ and $k=O(l_{11}^3/L^3)$, contact below that budget requires $r=O(l_{11}^3/L^2)$ for fixed $c$. Any lower density bound at a fixed multiple of the Planck length would suffice for large $L$. Neither (3) nor such a bound for **all** off-shell configurations follows from the classical volume action.

**Sharp asymptotic barrier in the regular graph model.** Under the same fixed-shape scaling, take $\eta=o(C\Delta)$, $c$ bounded below and $r$ a fixed positive multiple of $l_{11}$. Require the density estimate throughout interior height bands a fixed fractional distance from both walls, with the same bound for every admissible path, and allow the diagonal rigid path. Then the infimum peak excess to first contact is $(1+o(1))C\Delta$. Indeed fix $0<\theta<1$. Any path with peak at most $2C\Delta$ has $D=O(l_{11}^3/L)$ by the same budget estimate. If contact occurs with mean sum below $\theta H$, repeat (5) above height $(1+\theta)H/2$ with Chebyshev denominator $((1-\theta)H/2)^2$. Pack disjoint balls between heights $[\theta+5(1-\theta)/8]H$ and $[\theta+7(1-\theta)/8]H$. Their total area is at least a positive $\theta$-dependent constant times $cHr$, contradicting (5) at large scale. Thus the path crosses mean sum $\theta H$, forcing a barrier at least $C[g(0)-g(\theta H)]-o(C\Delta)$. First take large scale and then $\theta\uparrow1$; the ratio of Green differences depends only on shape. The diagonal gives the matching upper bound. The uniform density hypothesis is substantive: arbitrarily thin rounded tents are excluded.

## 4. A competing force and the physical decision

The extra potential
$$
 W=\tfrac C2[g(2u)+g(2v)]
$$
exactly flattens the diagonal. In fact if $g=\sum_{n>0}a_n\cos(m_n y)$, then $V+W=C\sum a_n[(\cos(m_nu)-\cos(m_nv))^2-1]$. Positive $a_n$ make the diagonal a valley. This is an explicit countermodel to deducing pinning from the mutual attraction alone. It is **not** a calculation of the seven-plane self-energy. A protected no-force theorem for each isolated sheet would exclude such a position-dependent self term.

The remaining physical inputs are the actual corner flux and intrinsic defect refinement for an inserted M5, the single-sheet self-force and intersite mixing, and the possible conversion at a microscopic contact. Neither a continuation from a smooth freely acting quotient nor an extrapolation of a negative-charge supergravity core proves these inputs. The test concerns one RR carrier, not W24 or every WGC failure. The physical conjecture remains open.

AI-generated research note, internally checked.
