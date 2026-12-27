# W17 · The energy of a magnetic exterior with an unknown interior

27 December 2026 · [How to measure the charge](W17-WILSON-MEASUREMENT.md) · [Integral anomaly](W17-WORLDSHEET.md) · [Audit](W17-LENS-AUDIT.md)

**Main result.** We obtain a sharp separation law for a relative magnetic measurement. Only the gauge reduction outside a visible disk is prescribed. Inside it both gauge blocks may vary, the reduction may cease to exist, and singular support may interrupt the test. The result does not start by postulating an integer flux in a tube, a wrapped compensator or a nonzero global magnetic bundle.

For a visible width $w(r)\asymp r^\gamma$, $0\le\gamma<1$, the sharp order for the central signal threshold specified below in the measured gauge and support problem, for large separation $L$, is

$$
 \begin{cases}
 L^{1-2\gamma}, &0\le\gamma<1/2,\\
 \log L, &\gamma=1/2,\\
 1, &1/2<\gamma<1 .
 \end{cases}                                                            \tag{1}
$$

The upper examples are smooth gauge return fields with zero absolute charge on closed spheres. They obey the differential Bianchi matching of the gauge sector with no additional source. They are off shell. The [absolute magnetic charge test](W17-WILSON-MEASUREMENT.md) and (1) impose different observables.

## 1. The measurement

Work on the [free internal annulus](W17-SECOND-WALL.md) near an occupied RR site. Use the two smooth gauge blocks off a relatively closed subset $Z$ of the exterior product, the fixed product geometry, $a_1+a_2=0$ integrally on its complement, and the unshifted second-wall vacuum on almost every eventually unobstructed outward ray as in [the measurement note](W17-WILSON-MEASUREMENT.md). Write $E$ for the integral of the two gauge curvature squares off $Z$ and $B(Z)$ for the infimum of $\sum_j\min(\rho_j^3,\rho_j)$ over ambient ball covers. Lengths use fixed units. No condition at infinity is needed for the first block in this version.

For each sphere $S=S_r^2$, $r_*<r<L/2$, about the left end take the internal random probe $(\gamma_0,D)$ consisting of a Hopf loop and a projected hemisphere with boundary $3\gamma_0$, at a radius in the middle third of the fixed annulus, as in [§3 here](W17-SECOND-WALL.md). Its distribution uses the uniform internal radius and Haar $U(2)$. Use a selected pole on $S$ and a width
$$
 1\le w=w(r)\le r/8,\qquad r_*\ge\max(8,2r_c).
$$
Widths below one can be tested at unit resolution when the hypothesis holds there. Write $s$ for geodesic distance to the pole, and $t\in\mathbb R/\mathbb Z$ for the internal loop parameter. Let $\mathcal O$ be the charged first conjugacy class with centralizer $K=SU(9)/\mu_3$. Choose a small tubular neighbourhood of $\mathcal O$ with smooth nearest projection.

Here is a sufficient **exterior signal** on $S\times\gamma_0$.

* On $s\ge w$ there is a smooth first-block connection with internal holonomy in the tube. At any starting time $t$ its nearest projection defines the $K$ reduction there. Project the spatial connection at that time orthogonally to this reduction.
* For at least a fixed fraction $\alpha>0$ of $(s,t)\in[w,2w]\times[0,1]$ in the uniform parameter measure, transport that projected connection around the circle of radius $s$. Use the lift to $SU(9)$ determined by the **exterior** disk $s'\ge s$. Require distance from the identity at least a fixed $\delta_0>0$ in a bi-invariant metric.

This transport is intrinsic up to conjugacy. Every frame change on the exterior disk lifts there. The motivating signal is transport close to one of the two nonidentity cube roots of unity in $SU(9)$, both invisible in $E_8$. Take $\delta_0$ strictly below the distance of those elements in that application. Allow measurable pole choices. Write $p(r)$ for the probability of the signal, optionally also counting probes interrupted by $Z$ anywhere in $S\times D$. The measurement is made before any auxiliary smoothing.

**Theorem.** With constants independent of the widths, separation and fields,

$$
 \boxed{\qquad \int_{r_*}^{L/2}\frac{p(r)}{w(r)^2}\,dr
          \ \le\ C\big(E+B(Z)\big) .\qquad}                             \tag{2}
$$

In particular a uniform positive fraction with fixed physical width forces linear combined cost. For the lower orders in (1) assume the fraction is bounded below by a positive constant throughout the indicated range of radii. A nondegenerate metric and energy comparison are needed to pass from (2) to a physical statement.

## 2. A replacement disk

First work on one probe avoiding $Z$. Put
$$
 e_i=\int_{S\times\gamma_0}|F_i|^2+\int_{S\times D}|F_i|^2,\qquad
 e=e_1+e_2 ,
$$
using ambient norms. Assume also that the second holonomy is near the identity on at least one quarter of $S$, in the sense of the [vacuum test](W17-WILSON-MEASUREMENT.md). We claim
$$
 \text{exterior signal}\quad\Longrightarrow\quad w^2 e\ge c>0 .          \tag{3}
$$

Suppose to the contrary that $w^2 e\to0$ along probes with the signal. By the second-block estimate its Chern–Simons invariant on $S\times\gamma_0$ is $O(e)$ modulo one. On this avoiding probe integral anomaly cancellation gives
$$
 h_1+h_2=\tfrac13\int_{S\times D}(Q_1+Q_2)\pmod1
$$
as in [§2 of the measurement note](W17-WILSON-MEASUREMENT.md), with $Q_i$ the normalized gauge four-forms and $h_i$ the circle-product Chern–Simons values. It follows that $h_1=o(1)$ modulo one. We show it must approach a nonzero third.

Write $A$ for the first connection on $S\times\gamma_0$. On the exterior, the distance of its holonomy $U$ to $\mathcal O$ is bounded by $C d(1,U^3)$ using the normal exponential. For each point of $S$ the latter distance is controlled by the curvature integral on its copy of $D$. Cauchy–Schwarz gives
$$
 \int_{s\ge w}\operatorname{dist}(U,\mathcal O)^2\,dS\le Ce .
$$

### Selection of the rim

There is a pair $(s_0,t_0)$ with the signal such that
$$
 \begin{aligned}
 \int_{s\le 2w}|F_{S}(t_0)|^2\,dS &\le C_\alpha e ,\\
 \int_0^{2\pi}\!\int_0^1 |F_{\theta t}(s_0,\theta,t)|^2\,dt\,d\theta
       &\le C_\alpha e ,\\
 \int_0^{2\pi}\operatorname{dist}(U(s_0,\theta),\mathcal O)^2\,d\theta
       &\le C_\alpha e/w^2 .
 \end{aligned}                                                         \tag{4}
$$
Here $\theta$ is the polar angle, $F_S$ the spatial restriction, and $F_{\theta t}$ a coordinate component. Indeed the angular metric length is $r\sin(s/r)\asymp w$ in the band. Averaging the second left side in $s$ costs at most $C e$ since the area element supplies one power of $w$ and the averaging length another. The other two estimates follow directly by averaging. Make the union of bad fractions smaller than $\alpha$.

Use the radial gauge on the entire disk at starting time $t_0$, now called time zero. The boundary form $A_\theta(0)$ satisfies
$$
 \|A_\theta(0)\|_{L^2(d\theta)}\le C w\sqrt e
$$
by integrating $F_{s\theta}$ from the centre and applying Cauchy–Schwarz with the polar weight. Variation of holonomy and (4) give $\|\partial_\theta U\|_2\le C w\sqrt e$ in this frame, after adding the commutator with $A_\theta(0)$. By the one-dimensional oscillation estimate the whole boundary holonomy is near one fixed $u_*\in\mathcal O$. Make a further change of frame on the rim by a smooth local section of $E_8\to\mathcal O$ at $u_*$ applied to the nearest projection. The logarithmic derivative of this change has $L^2$ norm at most $C w\sqrt e$, so the same estimate for $A_\theta(0)$ holds. This makes the nearest projection exactly $u_*$ and gives
$$
 U(\theta)=u_*\exp X(\theta),\qquad
 \|X\|_\infty+\|\partial_\theta X\|_2\le C w\sqrt e=o(1).
$$
Crucially $X$ is now in the centralizer algebra and $\|X\|_2\le C\sqrt e/w$ by the **normal** distance estimate (4). All estimates of this paragraph are on the chosen rim.

### Filling with a reduction

Use parallel frames along $t$ on the rim followed by multiplication by $\exp(-tX(\theta))$. The end twist is the constant $u_*$, since $X$ commutes with it. The boundary connection is
$$
 B_\theta(\theta,t)d\theta-X(\theta)dt,\qquad
 \|B_\theta\|_2+\|\partial_t B_\theta\|_2\le Cw\sqrt e .
$$
The bound follows by integration of the mixed curvature equation from zero, using (4), the initial bound, $\|\partial_\theta X\|_2$ and Grönwall. The time coordinate has period one, with bounded length factors.

Replace the cap $s\le s_0$ by a disk with normalized radius $q=s/s_0$ and this same constant twist. Multiply both boundary components by a fixed smooth function $\zeta(q)$, zero for $q<1/3$ and one for $q>2/3$, and set the radial component to zero. It glues tangentially, is smooth at the centre and has holonomy $u_*\exp(\zeta X)$ throughout the disk. The reduction thus has constant projection in the disk frame at time zero. The integral of squared curvature of the replacement in **unit disk** coordinates times the original circle is $O(w^2e)$. Indeed the radial components contain $\zeta' B_\theta,\zeta'X$. The other component contains $\partial_\theta X,\partial_t B_\theta$ and $[B_\theta,X]$ with bounded coefficients, all supported away from zero. In the original metric the spatial square has the extra factor $O(w^{-2})$, while the mixed square has bounded scale factors. The original and replacement metrics used here are uniformly comparable to the corresponding flat disk metrics since $s_0\le r/4$.

The new connection $A'$ on $S\times\gamma_0$ therefore has $\|F_{A'}\|_2=o(1)$. Its holonomy is everywhere in the tubular neighbourhood and
$$
 \|\operatorname{dist}(U',\mathcal O)\|_{L^2(S)}
 \le C\big(\sqrt e+w\|X\|_{L^2(d\theta)}\big)\le C'\sqrt e .
$$
The use of the normal component of the logarithm was essential here. A small uniform distance alone could incur a factor growing with the cap radius.

At the rim the $K$ connection in the disk frame has angular $L^1$ norm $O(w\sqrt e)$ by projection of $A_\theta(0)$. Its lifted transport in the disk lift thus tends to the identity. Its exterior lift has distance at least $\delta_0$ from the identity by selection. The two lifts differ up to conjugation by the central element of the clutching class. This forces a **nonzero** $K$ class for the replacement. The original-holonomy version of [the Chern–Simons lemma](W17-WILSON-MEASUREMENT.md) now gives
$$
 d_{\mathbb R/\mathbb Z}(\mathrm{CS}(A'),0)\ \longrightarrow\ 1/3.        \tag{5}
$$

### Comparing the two fillings

Glue the original cap to the reversed replacement along the torus rim. Tangential connections agree by construction. The resulting bundle is on a doubled disk times a circle, topologically $S^2\times S^1$. The Chern–Simons invariant modulo one is $\mathrm{CS}(A)-\mathrm{CS}(A')$ by cancellation of the common exterior. One can see this in compatible frames. A boundary frame of an $E_8$ bundle on the torus extends over either solid torus since $\pi_1 E_8=\pi_2 E_8=0$. Frame ambiguities change the closed integrals by integers. Use normal gauge at the seam so the connections agree as one-forms there. They are continuous and piecewise smooth, hence in $W^{1,2}$ on each fixed doubled manifold. The same applies to $A'$ across its rim. Smooth approximation in a collar with convergence in $W^{1,2}$ and uniformly gives the preceding estimates and the reduction class by continuity, taking arbitrarily small errors for each individual probe. One may take the initial tubular radius smaller than half the radius allowed in the lemma.

Use unit disk coordinates on **both** caps of the double. The original spatial curvature square now costs at most $Cw^2 e$ and the mixed square at most $Ce$. Thus in a fixed smooth product metric on the double, uniformly comparable to these piecewise metrics, the curvature tends to zero in $L^2$. The Chern–Simons invariant tends to zero modulo one. For completeness, weak Uhlenbeck compactness in dimension three with $2>3/2$ gives a subsequence in gauges converging weakly in $W^{1,2}$ and strongly in $L^3$ and $L^2$ to a flat connection. See [Uhlenbeck, Theorem 1.5](https://doi.org/10.1007/BF01947069). The cubic integral and pairing with the weak derivative converge by these bounds. Every flat connection here has invariant zero modulo one, since its representation factors through the circle and can be realized by a constant circle component. This works on every subsequence. Hence $\mathrm{CS}(A')=o(1)$ modulo one, contradicting (5) and proving (3).

## 3. Integrating over radii

We give the radial argument because a bound just on the middle third would miss the critical logarithm.

First the integral in $dr$ of the full-probe hit probability is at most $C B(Z)$. For each ball of radius $\rho$ the range of radii has length at most $2\rho$. For $\rho\le1$ the internal radius and the rotated disk give a further factor at most $C\rho^2$, as in [the covering argument](W17-WILSON-MEASUREMENT.md). For larger radii use just the length. The integral of the expected $e$ with zero integrands on the holes is at most $C E$ by coarea and internal averaging.

For the second block let $f$ be distance of its holonomy to the identity along the opposite outward ray times an internal loop. Interrupt a radius if that half-ray starting at the radius meets $Z$. The integrated probability of interruption over $r$, directions and loops is at most $C B(Z)$. Indeed, for a ball at external distance $u$ its possible initial radii have length at most $u+\rho$ and the angular fraction is at most $C\min(1,\rho^2/u^2)$. The product is at most $C'\rho$. Internal radius and rotated circle give an extra factor $C\rho^3$ for small balls. Sum over a cover.

The uninterrupted radii on each ray, if any, form a tail. On it $f(\infty)=0$ and
$$
 \int_a^\infty f^2\,dr\le 4\int_a^\infty r^2 |f'|^2\,dr
$$
for any lower limit there. Indeed $r f(r)^2\le\int_r^\infty t^2 |f'(t)|^2dt$ tends to zero when the right side of the displayed inequality is finite. Integrate the derivative of $r f^2$, discard the lower boundary term and apply Cauchy–Schwarz. Take a limit to the start of the tail. By the curvature variation estimate and averaging, the integral over $dr$ of the expected squared distance on uninterrupted opposite rays is at most $CE$. Hence the integrated probability of failing the second-block quarter-sphere condition is at most $C(E+B(Z))$. On the remaining probes use (3) and integrate $1/w^2\le e/c$ when there is a signal. On failed probes use $1/w^2\le1$. This proves (2).

## 4. Matching orders by a smooth return field

In external coordinates $(z,x)\in\mathbb C\times\mathbb R$ let $\rho=|z|$, $\theta=\arg z$, and put
$$
 U_D(x,\rho)=\tfrac12\left(
 \frac{x}{\sqrt{x^2+\rho^2}}-\frac{x-L}{\sqrt{(x-L)^2+\rho^2}}\right).
$$
Use a smooth cutoff $\zeta_0$ equal to zero up to one and one from two onwards. In parallel vacuum frames add to the first connection, in Hermitian conventions,
$$
 m a,\qquad a=U_D(x,\rho)\zeta_0(\rho/l(x))\,d\theta,\qquad m=e_3+e_6 .
$$
Keep the second block unchanged. Take $l$ bounded below by a fixed positive constant, constant outside the segment and in fixed end collars, comparable on the segment to $(1+\min(x,L-x))^\gamma$ with $|l'|/l\le C/(1+\min(x,L-x))$. For example use $1+x(L-x)/L$ raised to $\gamma$ with a smooth adjustment in the collars. All constants are uniform for large $L$.

This is a global smooth equivariant change of connection on the original vacuum bundle, including at both centres since it vanishes in a cylinder there. The curvature is purely external. Along the homotopy adding $\tau m a$, even the four-form on the product with the homotopy interval vanishes, since $da$ and $d\tau\wedge a$ share $d\theta$. The absolute differential class is therefore unchanged. No new $H$ or compensating character is needed in this test. There is no localized monopole singularity. The field has gauge return flux.

The internal holonomy is exactly the vacuum one, and $m$ is in the centralizer algebra. On a sphere about zero take the pole pointing at $Le_3$. Choose $w(r)=K(1+r)^\gamma$ with $K$ large and $r_*$ sufficiently large independently of $L$. For a given comparable width one can instead decrease the prefactor of $l$ to ensure the same separation. The entire band $w\le s\le2w$ has $\rho=r\sin(s/r)\ge 2l(x)$, and $U_D=1-O((w/r)^2)$ there, uniformly for $r\le L/2$. The projected transport in the exterior lift is the lift of $\exp(2\pi i m U_D)$ along this Cartan path from zero. It approaches the required central element of $SU(9)$ as $w/r\to0$. Here the lift is defined by the global vacuum frame, so there is no change of frame across a Dirac string. For sufficiently large fixed $r_*$ every probe has the signal. There is an analogous band at the other end, with reversed linking orientation.

The term in $da$ from differentiating $U_D$ has bounded squared integral uniformly in separation. The ordinary Dirac fields have finite tail integral, and the cutoff removes fixed neighbourhoods of the centres. In the interpolation annulus $l\le\rho\le2l$ the terms from differentiating the cutoff have squared integral on a transverse plane at most
$$
 C\sup_{\rho\in[l,2l]}|U_D|^2\big(l^{-2}+(l'/l)^2\big) .
$$
This follows by $\left|d\theta\right|=1/\rho$ and integration in polar coordinates. Outside the segment $l$ is fixed and $|U_D|$ on this annulus decays at least as inverse squared distance beyond a fixed end collar by subtraction of the two equal limiting signs. Thus even including the cores and summing over the compact internal space, the cost is at most
$$
 C\left(1+\int_1^{L/2}(1+x)^{-2\gamma}dx\right).
$$
This and (2) prove (1). The same computation works for regular width profiles with the corresponding integrability of $(l'/l)^2$.

## 5. Scope

A string whose apparent width grows more slowly than $\sqrt r$ may have sublinear, divergent cost. A fixed width gives a linear lower bound. For a widening faster than $\sqrt r$ an angularly narrow exterior can coexist with bounded cost. The critical square-root profile costs a logarithm. These statements refer to the specified power profiles and detector, with the lower bound conditioned on the signal fraction.

The upper construction illustrates how the projected flux can return through a disk. Its **absolute** magnetic class is zero. It does not realize the two physical endpoint states. Nor does it solve the gauge, gravitational and defect equations. Treating these classical trial fields as physical counterexamples, or inferring the existence or stability of a finite-width string from the lower bound, would both exceed the result.

AI-generated research note. Internal checks only.
