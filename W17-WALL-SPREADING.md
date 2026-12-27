# W17 · A decreasing path on the ten-dimensional Wilson wall

26 December 2026 · [Paper II](papers/heterotic-fivebranes.tex) · [Three-form energy and sources](W17-WALL-SOURCES.md) · [Holomorphic obstruction](W17-WALL-FLAG.md) · [Audit](W17-SPREADING-AUDIT.md) · [Checks](check_w17_wall_spreading.py)

## Result

There is a **single smooth equivariant $E_8$ gauge field** on the Reece–Rudelius (RR) wall, varying continuously with size $0<\rho<\infty$, with the following properties.

1. Its small-size limit consists of a unit instanton and a unit anti-instanton on the two required fibres upstairs. At every finite size it has the prescribed external winding. The six occupied sites see the correct projective connections simultaneously.
2. The ten-dimensional Yang–Mills energy per longitudinal volume is **strictly decreasing** from two wrapped units to zero. This includes internal and mixed curvature. The earlier [gauge family](papers/heterotic-fivebranes.tex) gave bounded energy and an interpolation. The [simulation](W17-STABILITY.md) tested selected initial data.
3. The decrease persists with the minimized gauge-sourced real three-form kinetic energy on the flat background. A separate weak-coupling estimate allows subtraction of two specified isolated self-energies. A surviving compensator can change this conclusion, as quantified in the [source analysis](W17-WALL-SOURCES.md).
4. [Exact exterior matching](W17-WALL-CAP.md) gives a finite-radius pure gauge boundary. In the open gauge and real three-form problem a widening return region permits opposite Dirac exteriors at bounded energy independent of separation, with fixed core scales.
5. With six copies of the proposed defect theory and prescribed interior magnetic sources, the gauge and defect **excess** can decrease strictly to zero with regular charged wall fields, for the regulated square functional in §4. A [global degree inequality](W17-WALL-FLAG.md) obstructs a holomorphic zero for the corresponding ideal moment equation, even with unrestricted internal dependence.

This gives an exit from the concentrated gauge configuration. Whether a physical fivebrane can enter that path, what energy it pays at the transition, and whether some other trapped state exists remain separate questions. In particular, a decreasing path is neither a Yang–Mills flow nor a classification of stationary points.

**Follow-up.** The [gravitating path](W17-CONVERSION.md) incorporates interval modes, wall stress and the scalar of the ten-dimensional reduction. It uses a finite external box and, for the outgoing branch, the gauge sources after complete transfer. The coupled proof does not include the six prescribed interior defects of §4. See [the audit](W17-CONVERSION-AUDIT.md).

## 1. Geometry and charge

Use the flat product wall $\mathbb R^{3,1}\times\mathbb C_z\times Y$ with $Y=(B\times B_2)/G$, $B=\mathbb C/\mathbb Z[\omega]$, $\omega=e^{2\pi i/3}$, and $G=\mathbb Z/3$ acting with weights $(1,-1)$. Measure normal lengths in units of the first torus side. Suppress the longitudinal volume and, in the Yang–Mills calculation, divide by

$$
 E_*=\frac{4\pi^2}{g_{10}^2}\,\frac{\operatorname{area}(B_2)}3 .
$$

Use $D=d-iA$, $F=dA-iA\wedge A$, and the basic trace, equal to the fundamental trace on a root $SU(2)$, so coroot norm squared is two. Work in parallel frames of the vacuum. For the first $E_8$ take

$$
 S_0=(1,-1,0^6),\qquad S_1=(0,0,1,1,2,0,0,0),\qquad m=e_3+e_6 .
$$

The shift and Wilson line are $S_0/3,S_1/3$. The root line for $m$ has trivial rotation at the origin and multiplier $\omega$ on translations by either $1$ or $\omega$. It has local weights $0,1,-1$ on the three columns. For $q=(0,0,2,-1,1,0,0,0)/3$ in the [electric example](W17-STABILITY.md), $m\cdot q=2/3$.

Write $\tau=1+\omega$, $T=\operatorname{conv}(0,1,\tau)$, $p=(1+\tau)/3$, $p_+=p$, $p_-=\bar p$. Then $\omega p=p-1$ and $\omega\bar p=\bar p+\omega$. The two triangles $T,\bar T$ form a fundamental rhombus. We need a section of the flat root line with a prescribed *metric* property. Start with

$$
 s_0(w)=
 \begin{cases}
 w-p & w\in T,\\
 \bar w-p & w\in\bar T .
 \end{cases}
 \qquad
 s_0(w+j+k\omega)=\omega^{j+k}s_0(w).
$$

At the vertices $1,\tau,\bar\tau$ its values are $\omega,\omega^2,\omega^2$ times its value at zero. Thus the affine rules agree along every edge. They give $s_0(\omega w)=s_0(w)$ by the same vertex test. Each triangle maps isometrically onto $T-p$. The two maps on adjacent triangles are mirror images across the common side. In particular $s_0$ is even under each side reflection and is globally 1-Lipschitz on the plane.

Convolve upstairs with a smooth nonnegative radial probability kernel supported in the disk of radius $\epsilon$. Denote the result by $s=s_\epsilon$. It has the same symmetries and Lipschitz bound, and agrees with $s_0$ outside the $\epsilon$-collars of the edges. There $s_0$ is affine. In the collars $|s|\ge a-2\epsilon$ with $a=1/(2\sqrt3)$ the inradius. Thus for $0<\epsilon<a/4$ the only zeros are the two centres, with exactly the linear models $w-p$ and $\overline{w-\bar p}$. Put $b=1/\sqrt3$, the circumradius. Everywhere $|s|\le b$.

## 2. The wall field

In the root group $SU(2)_m$ set $r=|z|$, $U=r^2+|s|^2$, and

$$
 g=U^{-1/2}\begin{pmatrix}z&s\\-\bar s&\bar z\end{pmatrix},
 \qquad
 A_\rho=-i\,\frac{U}{U+\rho^2}\,dg\,g^{-1}. \tag{1}
$$

This is the right Maurer–Cartan convention for our sign of $D$. The upper off-diagonal transforms as the root line. The numerator $U\,dg\,g^{-1}$ is smooth at the two zeros. At infinity remove $h=\operatorname{diag}(e^{i\theta},e^{-i\theta})$. The matrix $h^{-1}g$ is smooth in $1/z$ with value one, and the remaining term proportional to $\rho^2 d\theta/(U+\rho^2)$ is smooth there too. Thus the compactifying transition has coroot $m$. Homotoping $s$ to zero preserves that transition. In the torus reduction at zero section the mixed class is consequently

$$
 \int_{\mathbb P^1} a(E_8)=\beta(\chi_m)
       =\operatorname{PD}_G\big((p_+-p_-)\times B_2\big).
$$

Here $a$ restricts to the half-square on a torus and $\beta$ is the integral Bockstein. The last equality also follows from the two transverse zeros of the equivariant section. This is a nonzero torsion class on the compactification and vanishes on the ordinary cover. A real Bianchi solution does not cancel it. For an open tube the exterior can supply the compensating transition. An isolated compactified object needs the opposite integral class elsewhere. See [the cap calculation](W17-FLUX-TUBES.md) and [the open exterior](W17-ENDPOINTS.md).

At $p_\pm$ the pullback to the $z$-plane is exactly

$$
 A_f=Q_f\,\frac{r^2}{r^2+\rho^2}\,d\theta,\qquad
 F_{f,12}=\frac{2\rho^2 Q_f}{(r^2+\rho^2)^2}. \tag{2}
$$

Indeed only the Cartan entry of (1) remains. The local group is $SU(9)/\mu_3$ by [the site calculation](W17-DEFECT.md). A norm-two cocharacter in either nontrivial coset has, up to permutation, the form $\pm(2,2,2,-1^6)/3$. To see this, all entries have the same fractional part and sum to zero. Balancing to differences at most one gives squared norm two, and any unbalancing strictly increases it. Choose the sign in the local fundamental convention so the exponent agrees with the paired three-block centre. For example, if the fundamental has phase $\omega$ at $p_+$, use the negative sign there, paired with $(1,1,-2)/3$ in the three-block. This works at all three $B_2$ fixed points in each column. Local choices of basis are made in the fibres of a single field. The other three sites have trivial centre character. We assume no induced matter currents there in the coupled trial.

## 3. Exact Yang–Mills descent

In the oriented normal four-space $M=\mathbb C_z\times B$ the coefficient of $\operatorname{tr}(F\wedge F)/(8\pi^2)$ and the corresponding positive Yang–Mills density in units of $E_*$ are

$$
 q_{\epsilon,\rho}=\frac{6\rho^4}{\pi^2(U+\rho^2)^4}\det Ds,\qquad
 y_{\epsilon,\rho}=\frac{6\rho^4}{\pi^2(U+\rho^2)^4} W,\qquad
 W=\frac{1+2\|Ds\|_{\mathrm{HS}}^2+(\det Ds)^2}{6}. \tag{3}
$$

For the identity map the six curvature components of the [BPST field](https://doi.org/10.1016/0370-2693(75)90163-X) have equal squared norm in every orthonormal frame. This follows by differentiation of (1) or the isometry from self-dual two-forms to the root algebra up to a scalar. Pullback multiplies their summed norm by the mean of the six squared pair products of the singular values $1,1,d_1,d_2$. The four-form acquires the signed Jacobian. In particular $1/6\le W\le1$, and the two centres have opposite unit currents in the weak limit as $\rho\downarrow0$. All these statements hold with the spectator fibre restored.

Integrating over $z$ gives

$$
 Y_\epsilon(\rho)=\frac2\pi\int_{T\cup\bar T}
       \frac{\rho^4 W}{(|s|^2+\rho^2)^3}\,d^2w .
$$

Use a dot for $\partial_{\log\rho}$, and let $R(\theta)$ be the distance to the boundary of $T$ from its centre. For the unsmoothed map, used only to compute a comparison integral,

$$
 Y_0=2-\frac1\pi\int_0^{2\pi}\frac{\rho^4\,d\theta}{(\rho^2+R^2)^2},
 \qquad
 -\dot Y_0=\frac4\pi\int_0^{2\pi}
       \frac{R^2\rho^4}{(\rho^2+R^2)^3}\,d\theta
 \ge \frac{8a^2\rho^4}{(\rho^2+b^2)^3}. \tag{4}
$$

In particular $Y_0=2-k_0\rho^4+O(\rho^6)$ with $k_0=108+189\sqrt3/(2\pi)$, obtained by taking $R=a/\cos\theta$ in three sectors of angle $2\pi/3$. At large size $Y_0\sim\sqrt3/(\pi\rho^2)$.

**Uniform check at both ends.** The internal area of the two collars is at most $6\epsilon$. The log derivative of the rational factor in the integrand divided by that factor is between $-2$ and $4$. Hence

$$
 |\dot Y_\epsilon-\dot Y_0|
 \le\frac{96\epsilon}{\pi}\frac{\rho^4}{(\rho^2+a^2/4)^3}.
$$

The ratio to the lower bound in (4) is at most $(12\epsilon/(\pi a^2))\,16^3$, less than $0.19$ at $\epsilon=10^{-6}$. Thus **one fixed smooth section suffices for all sizes**. In what follows take $\epsilon$ sufficiently small, possibly smaller for the three-form estimate. With $w_*(\rho)=\rho^4/(1+\rho^2)^3$ we have

$$
 -\dot Y_\epsilon\ge c_0 w_*(\rho),\qquad
 Y_\epsilon=2-k_\epsilon\rho^4+O(\rho^6)\ \ (\rho\downarrow0),\qquad
 k_\epsilon=k_0+O(\epsilon)>0 . \tag{5}
$$

The expansions, including any fixed number of log derivatives, follow by expanding the collar difference away from the centres. At large $\rho$ the energy is $O(\rho^{-2})$ and the field tends to the vacuum on compact sets. Equation (2) retains flux $2\pi Q_f$. The flux escapes to large radii.

The Yang–Mills path also reaches a purely Cartan tail if desired. At $\rho\ge2$ replace $s$ by $t(\rho)s$ with $t$ falling smoothly from one to zero, $|\dot t|\le1$. Now $\dot W\le0$ and the remaining log derivative is at most $4-6(\rho^2-b^2)/(\rho^2+b^2)<0$. The later estimates use the original path $t=1$.

**Other characters.** For either nonzero Wilson residue first project by $w\mapsto \pm w$ as in Paper II. Translating by a fixed point changes the rotation lift by the corresponding translation multiplier, giving all three twist residues. More generally the [flat submersion argument](W17-STABILITY.md#2-a-four-dimensional-sector-for-root-representatives) gives the same pure gauge calculation in effective side units for the 24 Wilson-charged W24 characters with a root representative. The earlier restriction to 22 if a $Y$-neutral root is required still applies. The six-site matter argument below is specific to the RR Wilson generator and its inverse.

## 4. Six simultaneous defect fillings

Use the square energy of [the slab model, (8)](W17-CORE.md) at the six sites, with fixed interior heights, gauging the nine-block with the actual trace (2). Keep the pole, defect subtraction and moment boundary conditions there. Denote the resulting sum of slab and wall derivative squares by $E_{\rm sites}$. For the gauge part take

$$
 E_{\rm g}=\frac1{2g_{10}^2}\int_{\mathbb C\times Y}
   \left( |\Lambda F+g_{10}^2 S|^2+4|F^{0,2}|^2\right),\qquad
 S=\sum_f c_f\,\mathcal T_f R_{9,f},\qquad c_f>0 . \tag{6}
$$

Here $\Lambda F=F_{12}+\Lambda_YF$. Use the norm on complex forms induced by the real metric. At $S=0$ this is the full Yang–Mills energy on (1). The integrated Kähler correction proportional to $\int\operatorname{tr}(F\wedge F)\wedge J$ vanishes by reflection, where $J$ is the product Kähler form. The kinetic energy is counted once. The plus sign agrees with [the charged-core convention](W17-CHARGED-CORE.md). The paths have zero complex nine-block moment, so a term coupling it to the internal complex curvature has no effect on them.

For definiteness $\mathcal T_f$ spreads an adjoint value at a site by a fixed smooth compactly supported radial kernel and compact parallel transport along short internal radii at the same $z$, equivariantly on the cover. This is a specified finite-width energy, with the covariant derivative of the sigma field evaluated at the site. There is no product of delta functions and no claim of a microscopic derivation. The construction only uses operator bounds from $L^2_z$ to $L^2_{z,Y}$ of $C$ and $C(1+\rho^{-1})$ for $\mathcal T_f$ and $\dot{\mathcal T}_f$. These follow from unitarity and $|\dot A_\rho|\le C/\rho$ by (1). The constants can depend on the width.

**Proposition.** For each such regularization there is a path with $E_{\rm sites}+E_{\rm g}$ strictly decreasing from $2E_*$ to zero, with all six wall fields in the smooth orbit at every finite size. At zero charged amplitude the undeformed three-block filling has zero nine-block current and hits the singular stratum, so it needs no width prescription as a finite-energy comparison. The same derivative estimate works with any extra term depending only on (1) for which the unperturbed total obeys the derivative bound in (5) with some $c_0>0$, after normalization. The source rest energies are excluded.

**Proof.** Use the two charged fillings of [§§2–3 of the local calculation](W17-CHARGED-CORE.md). In those formulas the planar radius is now $r$ and the size $L$ is now $\rho$. In a local ordering choose either $xE_{12}+yE_{23}+\sigma E_{42}$ or $xE_{12}+yE_{23}+\sigma E_{24}$ with the paired sign, where

$$
 \sigma=\eta(\rho)e^{\mp h_2(H)}r^{-1/3}(r^2+\rho^2)^{-1/3},
 \qquad
 \eta(\rho)=\delta\,\rho^{12}(1+\rho)^{-24},\qquad 0<\delta\le1. \tag{7}
$$

The same $E_8$ connection supplies all angular coefficients in the holomorphicity test. The complex three-block moment stays fixed, the covariant wall derivative square is zero, and $\sigma$ is nonzero at the old vertex in the regular frame. Restore the three-block real moment by the upper collar correction $\delta\Phi=c\chi(s_{\rm slab})\Delta R_3$ of the local calculation, vanishing near the interior source.

Put $d=\eta\rho^{-2/3}$ and let $N$ be the sum of the $H^1_z$ norm of $\Delta R_3$, the $L^2_z$ norm of $R_9$, and the same norms of their log derivatives. Then

$$
 N\le C\big[(1+\rho^{-1})d^{2/3}+\eta^2\big]. \tag{8}
$$

For example near the first winding centre $|x|\asymp r$, $|y|\asymp1$ and both magnitudes have bounded derivative. The factor $e^{-h_2(H)}r^{-1/3}$ is positive with bounded logarithmic derivative in the regular frame. Thus $|\sigma|+|\dot\sigma|\le Cd$ and their radial derivatives are bounded by $C(1+\rho^{-1})|\sigma|$. In the moment expressions the singular terms come from

$$
 (|x|^2+|\sigma|^2)^{1/3},\qquad
 |\sigma|^2(|x|^2+|\sigma|^2)^{-2/3}.
$$

The changes and their log derivatives are $O(d^{2/3})$. Their spatial derivatives are bounded by

$$
 C\left[r^{-1/3}\min(1,d^2/r^2)+(1+\rho^{-1})d^{2/3}\right].
$$

Indeed when $|x|\ge|\sigma|$ expand to first order in $|\sigma|^2/|x|^2$, and on the complementary region bound the derivatives directly. Log differentiation preserves these orders since $\dot\sigma/\sigma$ is bounded and its spatial derivative is $O(\rho^{-1})$. The first term has disk $L^2$ norm $O(d^{2/3})$ by splitting at $r=d$. Outside the disk the changes and their first derivatives, including the indicated log derivatives, are $O(\eta^2 r^{-2})$ for $r\ge1$, with the corresponding bounded-annulus estimate. Exchanging the links gives (8) for the other charge.

The slab errors and their log derivatives cost $O(N^2)$ by the collar formula and bounded $X$ there. The $L^2$ norms of $F,\dot F$ are uniformly bounded by (1)–(3), also seen by differentiating the scalar BPST amplitude in a size-independent frame. Expanding (6) gives

$$
 |\mathcal E-Y_\epsilon|+|\dot{\mathcal E}-\dot Y_\epsilon|
 \le C(1+\rho^{-1})(N+N^2)
 \le C'\delta^{2/3}w_*(\rho),
 \qquad \mathcal E=(E_{\rm sites}+E_{\rm g})/E_* .
$$

For small enough fixed $\delta$ this proves the proposition. Nonnegativity and the limit give zero infimum. The estimate allows a diagonal choice as the kernel width shrinks. It gives no uniform positive distance of the filling from the singular stratum.

This proof uses the finite-energy slab regularity of the [core theorem](W17-CORE.md). The gauge connection is smooth and the Higgs image avoids the singular stratum. For classically smooth upper-patch trials on any compact interval of sizes, the regular part of the slab field can be approximated as in [the trace argument](W17-CHARGED-CORE.md). The same spatial smoothing works uniformly with one size derivative on such an interval because the original regular part is size independent, the deformed links are uniformly nondegenerate on compact patches and the trace extension is linear. The strict derivative margin on the interval survives. The prescribed interior Dirac singularities are never smoothed by this argument.

## 5. Interpretation

The result tests a ten-dimensional classical wall energy with one connection. The fields are special trial fields, constant along the longitudinal directions and pulled back from the normal four-space. Existence of this descent in the unrestricted space suffices to defeat a mandatory positive outgoing barrier at this gauge degeneration. It gives no downhill path from an arbitrary nearby solution or from the separated M5 itself. In particular, the [cost of complete transfer](W17-TRANSFER.md) is incurred in a different part of configuration space. The companion calculations [test the three-form and surviving sources](W17-WALL-SOURCES.md) and [allow all internal modes in a holomorphic obstruction](W17-WALL-FLAG.md).

AI-generated research note. Internal checks and literature comparison only.
