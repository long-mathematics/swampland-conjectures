# A free-fall phase measurement and a long-lived source-free core

Use the [finite magnetic data](vacuum-cylinder.md) with fixed profiles and $L\to\infty$. The cone factor $n=e^{\Gamma(X)}$ is strictly greater than one for nonzero flux. There is an ideal experiment with timelike **geodesics** from one source to one receiver in the actual local development. The two paths lie in a region of vanishing field strength, and the relative gauge phase for a test charge $q$ is exactly $\exp(i q\Phi)$ up to orientation. The two proper times are equal. The source and receiver can both be in the future of the initial slice if $n>3$.

A second result allows a central region to approach an exact Melvin solution over unbounded spacetime intervals. This addresses the rapid spreading of the [flat-space control](pulse.md). There is still no inference of a new species of end or a stability theorem for the entire finite object.

## 1. An exterior vacuum domain

Normalize time to proper time of the normals on the initial slice. Take any $r=r(L)$ with $r\to\infty$ and $r/L\to0$. In the rescaled coordinates $X'=x/r$, $Z'=z/r$ the initial metric divided by $r^2$ converges smoothly on compact subsets of $X'>0$ to

$$
 n^2 dX'^2+X'^2d\theta^2+dZ'^2.
$$

Here and below the prime on the scaled coordinates is a label. The scalar and both Maxwell fields vanish exactly on these compact sets for $L$ large. The connection has angular coefficient $\Phi/(2\pi)$.

To see the metric convergence, start just beyond the fixed profile radius $X$. In the central region $|z|\le L/2$, $X<x<L/4$, the lapse obeys $N_t=N^2N_{zz}$ in the radial variable $t=x^2/2$. At $x=X$ its deviation from $n$ is exponentially small there by [the interior estimate](vacuum-cylinder.md#5-a-finite-end-correction). The boundary barriers of §4 of that note applied on both sides, with a constant added for this initial error, give

$$
 |N-n|\le C\exp(-c L^2/x^2)
$$

on $|z|\le L/4$ in the indicated radial range. Parabolic interior estimates in the scaled variables give convergence of every derivative on the required compact sets.

Use physical time divided by $r$, denoted by $T$. On compact subsets of

$$
 |T|<n X',\qquad X'>0
$$

one can identify the local developments with metrics converging smoothly to

$$
 -dT^2+n^2dX'^2+X'^2d\theta^2+dZ'^2 .
$$

The comparison is local, away from a possible cone vertex. The backwards or forwards domains to time zero of a given compact set in this open region reach a compact subset of $X'>0$. Enlarge the latter slightly to give a strict margin. The initial data satisfy the vacuum constraints there, and uniqueness keeps $F$ and the scalar zero in the common domain. The metric convergence follows by local Cauchy stability in wave gauge. More explicitly one can use the flat cone metric as the wave-map gauge reference on these annuli. With fixed initial lapse and shift, the initial normal derivatives of the gauge components are fixed smoothly by the wave conditions. On each finite chart the reduced equations are quasilinear wave equations. Energy estimates at arbitrarily high Sobolev order give continuous dependence on slightly smaller domains, and the finite time interval in the regular reference solution is covered by finitely many such steps. The strict margin absorbs the small perturbation of the null cones. Gauge constraints propagate by the homogeneous subsidiary equations. This uses the local reduction of [Choquet-Bruhat, Chruściel and Loizelet, §§3 and 7](https://arxiv.org/pdf/gr-qc/0608108v2). No global small-data estimate for the full slice is invoked.

The annular gauge and the identifications can be made reflection invariant under $\theta\mapsto-\theta$ since the initial metric, reference metric and initial lapse and shift have that symmetry. For the global equations the reflection combines with $F\mapsto-F$.

## 2. Two straight chords survive in the finite developments

On the unwrapped cone let $\rho=n X'$ and $\psi=\theta/n$. Set the source and receiver at $X'=1$, $Z'=0$, with $\theta=0$ and $\theta=\pi$ respectively. Lift the receiver to the two angles $\psi=\pm\pi/n$. Put $\sigma=\pi/(2n)$, and choose $\sin\sigma<v<1$.

In the reference spacetime use $T=\pm T_0$, $T_0=n\sin\sigma/v$. In the developed Euclidean polar plane the two straight chords have speed $v$ and

$$
 \rho(T)^2=n^2\cos^2\sigma+v^2 T^2 .
$$

They stay inside the comparison domain since $\rho(T)^2-T^2$ is minimized at the endpoints and $T_0<n$. There is a strict positive margin. For $n>3$ one may instead choose $2\sin\sigma<v<1$ and translate the interval into positive times. Indeed with initial time zero and final time $2T_0<n$ the difference is again concave with positive endpoint values. A small further translation preserves the margin. The initial annulus needed for either experiment is compact in the scaled coordinates.

Fix the same two spacetime endpoints using the comparison chart. The limiting timelike geodesics have no conjugate endpoints by local flatness. The differential of the exponential map along each is invertible, so a nearby connecting timelike geodesic exists in each winding class for every sufficiently large finite $L$. The two are exchanged by reflection, hence the proper lengths are identical. The field strength is zero there, so a minimally coupled test charge follows these geodesics without an applied force.

Follow one path forwards, the other backwards. The loop winds once and deforms to a meridian at $T=0$ by contracting its time coordinate and then deforming in the initial annulus. This homotopy lies in a compact part of the strict comparison domain, where $F$ is exactly zero in the actual solution. The gauge holonomy is unchanged throughout. At time zero $A=\Phi/(2\pi)$ on the meridian in the regular axis gauge, giving the asserted phase. Only the existence and location of the paths used convergence to the cone.

This is a comparison of test actions. It does not include preparation, interference visibility, the fields of the apparatus or quantum metric fluctuations. The experiment has duration of order $r$ and can be far outside a core which has not been shown to stay narrow for that time.

## 3. Keeping flux concentrated without currents

A different limit controls the core itself. For $B\ne0$ put

$$
 \Lambda=1+\tfrac14(1+a^2)B^2 x^2,\qquad V_M=\frac{\log\Lambda}{1+a^2},
 \qquad\varphi_M=-a V_M,\qquad A_M=\frac{B x^2}{2\Lambda}.
$$

The exact dilaton Melvin metric and total flux are

$$
 ds^2=e^{2V_M}(-ds_0^2+dx^2+dz^2)+x^2e^{-2V_M}d\theta^2,
 \qquad \Phi=\frac{4\pi}{(1+a^2)B},
$$

with $s_0$ physical time normalized on the axis. See [Kastor and Traschen, (2)–(5)](https://arxiv.org/pdf/1312.4923v2). One can check the initial lapse directly. For the exact profiles, $x S_0=2 V_M'$, so $N_0=e^{V_M}$. The flux through radius $x$ is $\Phi(1-1/\Lambda)$.

Take the profiles in the [finite construction](vacuum-cylinder.md#2-the-fields-and-the-end-shape) to equal these up to $X/2$ and to satisfy the required exterior conditions from $X$ onwards, smoothly cutting off $V_M,\varphi_M$ and $A_M-\Phi/(2\pi)$. The scalar and warp profiles then return to the prescribed asymptotic vacuum. For each $X$ first choose $H$ sufficiently large and then let $L$ tend to infinity. On any fixed compact initial subdomain with $x<X/2$ the fields converge smoothly to Melvin data, including at the axis by the parabolic regularity at $t=0$.

For example, throughout $x\le X/8$, $|z|\le X/8$, $|s_0|\le X/8$ the reference domain to time zero stays away from the radial change of profiles, since the radial and axial coordinate speeds are bounded by one. Cauchy stability gives arbitrary prescribed finite-order accuracy on that region by taking $L$ large enough at fixed $X$. The massless scalar adds its wave equation with a smooth source, and the term from differentiating the Maxwell kinetic function uses first derivatives of the scalar and potential only. Thus in wave and Lorenz gauges the principal wave system is unchanged apart from the added scalar equation. Regular Cartesian charts are used at the axis.

Now send $X\to\infty$ with fixed $B$ by diagonal choice of $L$. The central domain approaches the Melvin solution for unbounded axis time. For any fixed desired fractional flux tolerance choose a fixed disk radius once, by the formula above. Its flux remains within that tolerance throughout the chosen time interval, by taking sufficiently accurate developments. In particular the fixed-width flux is not just a remnant on the exterior light front. The fixed profiles for each mass expansion differ along this sequence. Since $\Gamma(X)\ge 2V_M(X/2)$, choose $L$ large enough at each step to also have $M_{\rm ADM}/(2L)\to1/4$. This claim does not require a uniform finite end correction as $X$ increases.

The transverse Maxwell tension of the exact Melvin core, in the same conventions as [the stress calculation](vacuum-cylinder.md#6-a-tension-check-without-a-scalar-or-an-axial-warp), is

$$
 -\int_{z=0}T^{\rm Maxwell}_{\nu\nu}\,dA_h
 =\frac{B^2}4\int_0^\infty x\,\Lambda^{-4+2a^2/(1+a^2)}\,dx
 =\frac1{2(3+a^2)} .
$$

Here $|F|=|B|/\Lambda^2$ and the two-dimensional area density is $x$. This is the limit of the integrals on successively larger core disks, with their geometry and fields approximated to sufficient accuracy. No identification of this partial stress with the entire ADM coefficient is required.

## 4. A weak-field family with order-one phase

The core experiment in this section uses prescribed circular paths. It can be made at macroscopic proper radius even when the large-$x$ circumference at fixed $B$ would shrink. Fix $q\ne0$ and let $q\Phi=(2j+1)\pi$ with $j\to\infty$, so $|B|\to0$. Measures of the flux are taken in fixed units. At radius $r=|B|^{-b}$ with $3/2<b<2$,

$$
 \frac{|q\Phi|}{\Lambda(r)}=O(|B|^{2b-3})\to0,\qquad
 r e^{-V_M(r)}\ge r/\Lambda(r)\ \longrightarrow\infty.
$$

Follow opposite semicircles at that radius at fixed local speed $0<v<1$. Their duration in $s_0$ is $\pi r e^{-2V_M(r)}/v$, their proper times agree, and the loop phase tends to $-1$. The field is static and purely magnetic, so the enclosed phase uses the disk formula above. The paths have proper accelerations bounded by $C_v e^{-V_M(r)}/r$ from the radial logarithmic derivatives of lapse and azimuthal radius. The orthonormal curvature of the reference geometry is uniformly $O(B^2)$, by scaling and boundedness at unit $B$. For the latter, regularity controls the axis, and at large radius the logarithmic derivatives are $O(1/x)$ with second derivatives $O(1/x^2)$ before the bounded inverse radial lapse factors.

Choose $X$ and then $L$ to include the paths and disk within the preceding approximation with errors tending to zero in the integrated flux and path actions. This is possible by compact comparison separately at every $j$. The dilaton can have a large excursion, and weak curvature in the displayed frame is not a bound on all corrections in a compactification. The real flux varies along the weak-field sequence. In contrast §3 allows one prescribed nonzero real flux held fixed.

## 5. An initial-data extension to higher dimensions

For the simpler $V_0=\varphi_0=0$ family take a product of the **initial** metric with flat spectator directions, extending the same spatial two-form. This solves the time-symmetric constraints of $D$-dimensional Einstein–Maxwell theory with $D-4$ translation directions. The scalar curvature and magnetic norm are unchanged, as is the mass per unit spectator volume computed by the transverse ADM integral in $G_D=1$ units. The mean curvature of $x=\mathrm{constant}$ is still positive. The vacuum annulus experiment works in the product limiting cone, with equal spectator coordinates. The interior time evolution need not be the product of the four-dimensional evolution.

The same initial test applies to a positive constant kinetic matrix for several Maxwell fields by choosing any direction normalized in that matrix. The flux vector can therefore be arbitrary. Scalar-dependent kinetic functions allow constant initial moduli at a flat vacuum with zero potential and vanishing first derivative there, provided the other constraints are satisfied. The scalar may accelerate in the magnetic region. Extra couplings, global form of the gauge group and the microscopic meaning of the probes have to be checked in a proposed application.

**Implication for W17.** If measured exterior flux, a linear ADM cost, the end spheres and the annular experiment alone qualified these configurations in a theory admitting the classical tests for all flux directions, the common annihilator of the readings would be zero. Even a single appropriately irrational flux vector can avoid the countably many integral pairing hyperplanes for nonzero electric charges. Whether the proposed conjecture counts such continuously adjustable smooth field configurations as *confined monopoles* is an extra physical question. Neither component of the construction supplies quantized local end data that enforces the intervening flux.

[Geometric and scaling checks](checks/vacuum_signal.py)
