# W17 · Nonlinear gravitational constraints, magnetic flux and the dilaton

26 December 2026 · [Conversion energy](W17-CONVERSION.md) · [Compensators](W17-COMPENSATOR.md) · [Audit](W17-CONVERSION-AUDIT.md)

## 1. Theory and conventions

This is an initial-data calculation. Use the two-derivative eleven-dimensional action with bulk prefactor $1/(2\kappa_{11}^2)$ multiplying $R-\frac12|G_4|^2$ in form norm, the gravitational boundary term, leading Yang–Mills wall action and the unit magnetic boundary condition. On the magnetic slice below $G_4\wedge G_4=0$. The convention is **downstairs** on an interval, so the outgoing extrinsic curvature of a timelike face satisfies

$$
 K_{ij}-K h_{ij}=\kappa_{11}^2 T_{ij}^{\rm wall}.
$$

With a two-copy bulk integral the coefficient has an additional half for the same upstairs gravitational constant. We put all such factors into the downstairs coupling. See [Hořava–Witten (2.20)](https://arxiv.org/pdf/hep-th/9603142) for the magnetic condition and [Moss (1)–(4)](https://arxiv.org/pdf/hep-th/0403106) for the reflection convention.

Use the unit matching of a smooth gauge instanton to an isolated fivebrane, compare [Dudas–Mourad, §§2–3](https://arxiv.org/pdf/hep-th/9712022). With the basic trace and the action of [the gauge note](W17-WALL-SPREADING.md), $T_5=4\pi^2/g_{10}^2$. Set $b=2\kappa_{11}^2T_5$, a length cubed before rescaling. Normalize the flat wall densities on the four normal coordinates by

$$
 y=\frac{\operatorname{tr}F_{ab}F_{ab}}{16\pi^2},\qquad
 q\,d^4x=\frac{\operatorname{tr}(F\wedge F)}{8\pi^2},\qquad
 f_\pm=\frac{y\pm q}{2},\qquad
 \pi_{ab}=\frac{1}{4\pi^2}\operatorname{tr}\!\left(F_{ac}F_{bc}-\tfrac14\delta_{ab}F_{cd}F_{cd}\right).
$$

Thus $f_\pm\ge0$, $\pi$ is trace-free and vanishes on a field of either pure duality. Work on the invariant cover with the vacuum held fixed, dividing by three on restoring the spectator fibre. The source and metric of the actual singular compactification need not obey this smooth truncation. The intrinsic curvature terms of the wall action, the Lorentz contribution to the Bianchi identity, background warping, additional seven-plane fields and microscopic defect energies are omitted. The retained nonlinear terms are exact within the specified equations. No assertion of completeness at the corresponding order in the derivative expansion is intended.

## 2. Product initial data

Use $N=D_R\times B\times[0,H]$ of [the main note](W17-CONVERSION.md). Denote the five spatial directions along the wrapped brane by $x_\parallel$ and a metric on $N$ by $\hat g$. Take the spatial metric, magnetic field and warp factor

$$
 h_{10}=U^{-1/3}dx_\parallel^2+U^{2/3}\hat g,\qquad
 G_4=-*_{\hat g}j,\qquad
 U=CD,\qquad j=D\,dC-C\,dD. \tag{1}
$$

Take vanishing second fundamental form of the spatial slice in time and vanishing electric data. Momentum and electric Gauss constraints then vanish, including the magnetic Chern–Simons source, since all magnetic legs are in five dimensions. This use of time symmetry makes no assumption of a static solution. There is a [strictly lowering variation](W17-FLUX-RELAXATION.md) at fixed separated sources in this model. For the corresponding distinction in charged black-hole initial data, compare [Cvetič, Gibbons and Pope](https://arxiv.org/abs/1411.1084).

With $\ell=\log U$ the scalar curvature is

$$
 R(h_{10})=U^{-2/3}\left(\hat R-\hat\Delta\ell-\tfrac12|d\ell|_{\hat g}^2\right).
$$

Indeed factor out $U^{2/3}$ and first warp the flat five-dimensional fibre by $e^{-\ell/2}$. Its scalar correction is $5\hat\Delta\ell-15|d\ell|^2/2$. Conformal rescaling in ten spatial dimensions adds $-6(\hat\Delta\ell-5|d\ell|^2/2)-8|d\ell|^2$ inside the parentheses. The magnetic term in the Hamiltonian constraint is $|G_4|_{h_{10}}^2/2=U^{-8/3}|j|_{\hat g}^2/2$.

Write $r_\pm$ for smooth positive bulk densities of parallel fivebrane sources of either sign, in the unwarped transverse volume convention. Their local energy per proper spatial volume is $T_5 U^{-5/3}(r_++r_-)$ because the transverse volume has factor $U^{5/3}$. The Hamiltonian constraint and magnetic Bianchi equation therefore read

$$
 \begin{aligned}
 -\hat\Delta U+\frac{|dU|^2-|j|^2}{2U}+\hat R U&=b(r_++r_-),\\
 -\widehat{\operatorname{div}} j&=b(r_+-r_-).
 \end{aligned} \tag{2}
$$

Here and below $j$ is identified with its metric dual in a divergence. In the product (1) the gradient difference is $4CD\langle dC,dD\rangle$. It cancels the cross term in $\hat\Delta(CD)$. This gives the two scalar equations and face conditions

$$
 \begin{aligned}
 (-\hat\Delta+\hat R/2) C&=b r_+/D,&
 \partial_{\hat n} C&=b f_+/D,\\
 (-\hat\Delta+\hat R/2) D&=b r_-/C,&
 \partial_{\hat n} D&=b f_-/C.
 \end{aligned} \tag{3}
$$

Use $C=D=1$ at the outer cylindrical side. At the unoccupied end take $f_\pm=0$. The face conditions imply $\partial_{\hat n} U=by$ and $j(\hat n)=bq$, with outward normal and the flux convention of (1). Reversing the magnetic sign interchanges $C,D$. The full stress condition on the timelike boundary is addressed in §4.

The normalized quasilocal energy is the [Brown–York mean-curvature difference](https://arxiv.org/abs/gr-qc/9209012) at the side, with unit boundary lapse and flat reference. Take $\hat g$ flat near that side. There are five parallel directions contributing $-5/6$ and four tangential normal directions contributing $4/3$ to the coefficient of $\partial_n\log U$ in the side curvature. At $U=1$ the sum is $1/2$. Thus in units of one wrapped tension

$$
 E=-\frac1b\int_{\rm side}\partial_n U
   =\int_N \left(\frac{r_+}D+\frac{r_-}C\right)dV_{\hat g}
     +\int_{\rm faces}\left(\frac{f_+}D+\frac{f_-}C\right)dA_{\hat g}
     -\frac1{2b}\int_N\hat R(C+D)dV_{\hat g}. \tag{4}
$$

The identity follows by integrating (3) and using $\partial_n U=\partial_n C+\partial_n D$ on the side. The normal intersection angles are fixed. There is no electric work term in these time-symmetric data. This is a finite-radius energy with fixed side geometry. In the W17 geometry a positive net tension sources a logarithmic gravitational mode at large external radius. Sending the side to infinity in absolute energies would require a further prescription.

## 3. Exact source interaction for a flat reference metric

In this section $\hat g$ is flat. The spacetime geometry in (1) is still warped. Let $\mu_\pm$ include both the bulk and boundary measures, let $G$ invert the flat mixed problem and put $a_+=\mu_+/D$, $a_-=\mu_-/C$. Then

$$
 C=1+bG a_+,\qquad D=1+bG a_-,\qquad E=\int da_++\int da_- .
$$

For smooth data there is a unique positive solution within this ansatz. In the variables $\log C,\log D$ iterate the displayed map on the closed positive box bounded above by $\log(1+bG\mu_\pm)$. The sup norm of its derivative is at most $\max_\pm b\|G\mu_\pm\|_\infty/(1+b\|G\mu_\pm\|_\infty)<1$ by positivity. The boundary singularity of the kernel is integrable for bounded face densities. For disjoint compact opposite sources the same proof needs only the potentials evaluated on the opposite supports. It therefore applies directly to distinct atoms. Smooth approximations staying separated give the same limiting cross equations by uniform convergence of the kernels on shrinking products of supports.

By reciprocity, for $M_\pm=\int d\mu_\pm$,

$$
 \int da_+-\int da_-=M_+-M_-,\qquad
 E=M_++M_--2b\iint G(X,Y)\,da_+(X)da_-(Y). \tag{5}
$$

In particular $|M_+-M_-|\le E\le M_++M_-$. All interactions between like signs cancel in the isolated-sign sector. For opposite unit point charges the two effective masses are equal and satisfy $m+bgm^2=1$, which proves [the pair formula](W17-CONVERSION.md). A point source here means a limit in this energy and in the exterior fields. It is not an assertion of boundary regularity at its centre.

An independent weak-field check uses the static propagators of parallel conserved six-dimensional sources. The eleven-dimensional graviton contraction is $6-36/9=2$. The field exchange contributes $-2\kappa_{11}^2 T_5^2 G$. Magnetic exchange contributes $+2\kappa_{11}^2 T_5^2 G$ for the same orientation, reversing for the opposite. These coefficients agree with the isolated BPS normalization and the first variation of (5). For the opposite signs the sum divided by $T_5$ is $-2bG$. An independent check at a non-self-dual gauge field requires its actual tangential stress, handled next.

## 4. Restoring the anisotropic wall stress

For the actual gauge path take $r_\pm=0$ and $f_\pm$ from the [finite-radius Wilson profile](W17-WALL-CAP.md). In an orthonormal frame the mixed stress tensor on the ten-dimensional timelike wall is $T_5 U^{-4/3}\operatorname{diag}(-y I_6,\pi)$, including time among the six directions. Its trace is $-6T_5 U^{-4/3} y$. In the lapse choice $U^{-1/6}$, and with zero shift on the slice, the parallel components of the trace-reversed junction equation give precisely $\partial_{\hat n} U=by$. The other four components require

$$
 \hat K^a{}_b=\frac{b}{2U}\pi^a{}_b .
$$

Indeed the physical curvature in those directions is $\tfrac13 U^{-4/3}\partial_{\hat n}U\,I_4+U^{-1/3}\hat K$. Simply using flat $\hat g$ where the field has mixed duality would violate this condition.

With $v=H-s$ the inward distance, take $\hat g=dv^2+g_v$ near the occupied wall. In the flat tangential frame put

$$
 g_v=\exp[-b v\chi(v)\pi/U_{\partial}],\qquad U_{\partial}=(CD)|_{v=0}. \tag{6}
$$

Here $\chi$ is a fixed smooth cutoff equal to one near zero, zero before the other face. The exponential is the matrix exponential. The induced reference metric is flat, $\det g_v=1$, and $-\tfrac12\partial_v g_v|_0$ has exactly the required value. The other face and the side are unchanged. The construction is equivariant and preserves the symmetry exchanging the two columns.

**Uniform local existence and cost.** Fix the disk and size range in [the main theorem](W17-CONVERSION.md). For small enough $b$ there are positive solutions of (3), (6) for every $0<\rho\le S$. Relative to §3 the change in (4) and in its log-size derivative is $O(b\rho^4)$ as $\rho\downarrow0$ and $O(b)$ on compact size intervals. The constants may depend on the box, the smoothing and the fixed collar.

Here are details to control the nonuniform peak densities.

1. Choose two disjoint, small fixed half-balls around the centres. Inside the corresponding face disks the field has pure duality, so $\pi=0$ and the density of the opposite sign is identically zero. Take the half-balls slightly smaller than these disks, leaving a gap to the support of the coefficient perturbation. In every fixed spatial Hölder norm away from the centres, $\pi,f_\pm$ and their log derivatives are $O(\rho^4)$ for small $\rho$. The peak densities and their log derivatives have uniformly bounded $L^1$ norms.
2. Solve for $C$ on the complement of a smaller half-ball at $P_+$ and $D$ on the complement of a smaller half-ball at $P_-$. Use $C^{k,\alpha}$ there with a fixed $k\ge6$, $0<\alpha<1$. All unknowns on the right of the flat integral map are available on these sets. In fact $D$ is known wherever $f_+$ is nonzero, and conversely. The coefficients of (6) use both unknowns only on the stress support. To define the map take the flat Green solution with boundary data $bf_+/D$ and volume forcing

$$
 (\hat\Delta-\Delta)C-\tfrac12\hat R C
$$

and likewise for $D$, adding one in each case. These volume terms vanish near both excluded half-balls. Compute the full outputs and restrict again. Normal boundary derivatives are the ordinary ones because (6) has unit normal coefficient and no cross terms.
3. For the peak part supported inside half of the excluded radius the flat Green operators into the indicated complements have bounds by source $L^1$ norm, including $k+1$ target derivatives, by separation. A smooth cutoff separates the remaining boundary data, bounded in $C^{k-1,\alpha}$ on the full face. The volume term uses at most $k-2$ derivatives in its output norm $C^{k-2,\alpha}$ since the input metric and functions are $C^{k,\alpha}$. The metric depends only on traces, with no derivative in the exponent. Thus the usual Poisson estimates with Neumann faces and Dirichlet side give a map into $C^{k,\alpha}$ bounded by $O(b)$ about one, Lipschitz with constant $O(b)$ in a fixed ball about one. At the mixed corners all sources vanish nearby and even reflection across the faces reduces the estimate to a smooth Dirichlet boundary. The same estimates apply to the partial log-size derivative of the map, since the localized peak has bounded differentiated mass in absolute value. Contraction gives the claimed exterior solutions and log derivatives $O(b)$ about the constant data. Their full Green expressions fill the excluded regions. The positive boundary sources and an $O(b)$ volume potential ensure positivity also there.
4. In the small-size regime the perturbing volume map costs $O(b\rho^4)$ in those norms and so does the change of the solutions off their respective peaks, also after one log derivative. In (4) the face terms change by $O(b\rho^4)$ by the opposite-support bounds. For the scalar integral note that the linearization of $\hat R$ at the flat metric is a double divergence minus the Laplacian of the trace. The perturbation at first order in (6) is purely tangential and trace-free, supported away from the side. Its linear scalar integral vanishes on each tangential slice. The quadratic remainder is $O(b^2\rho^8)$ in the small-size range. On this support $C+D=2+O(b)$. Consequently $\int\hat R(C+D)=O(b^2\rho^4)$ with the same bound after log differentiation. Dividing by $2b$ proves the asserted cost. On compact intervals away from zero the same argument replaces $\rho^4$ by one.

This also gives convergence away from the two poles as the gauge sizes shrink. The product point data are the common exterior limit of bulk and wall sources, even after the junction correction. The construction imposes the gravitational constraints and the instantaneous junction data. It does not solve all evolution equations, determine radiation or impose a Yang–Mills static equation on a trial.

## 5. Dilaton and the ten-dimensional limit

For the interval-independent part the reduction convention is $ds_{11}^2=e^{-2\phi/3}ds_{10,s}^2+e^{4\phi/3}ds^2$. In the flat reference product this gives $e^{2\phi}=U$ relative to the boundary coupling and transverse string metric $U\,dX^2$, with unwarped longitudinal string metric. The interval warp already includes this scalar. Adding a further ten-dimensional dilaton propagator on top of the eleven-dimensional exchange would double count it.

One may instead solve the ten-dimensional constraints directly. Put $b_{10}=2\kappa_{10}^2 T_5=b/H$ for the zero-mode convention and use the leading string-frame Lagrangian density inside the common $e^{-2\phi}$ factor

$$
 R+4|d\phi|^2-\tfrac12|H_3|^2-b_{10}\,y_g .
$$

Here $y_g=U^{-2}y$ for the four normal gauge directions. Take $H_3=-*_{\rm flat}j$ in four dimensions. The magnetic equation is $dH_3=b_{10}q\,dV_{\rm flat}$. The time-symmetric scalar constraint has left side

$$
 R_{\rm spatial}+4\Delta_g\phi-4|d\phi|_g^2-\tfrac12|H_3|_g^2-b_{10}y_g .
$$

Multiplying by $U^2$ gives precisely the first left side of (2) with flat four-dimensional background, minus $b_{10}y$. Thus (3) becomes the four-dimensional bulk system with $r_\pm=f_\pm$. The Einstein spatial metric is $U^{-1/4}dx_\parallel^2+U^{3/4}dX^2$. The side coefficient $-5/8+9/8=1/2$ reproduces the same energy formula. In a linear exchange check the ten-dimensional graviton coefficient is $6-36/8=3/2$. A fivebrane couples in Einstein frame as $e^{-\phi/2}$, adding $1/2$ from the canonical dilaton. The total is again 2.

In particular the two identical free self terms subtracted in [the previous three-form comparison](W17-WALL-SOURCES.md) are unnecessary in the present coupled action. The energy includes the physical attractive channel of the **model** and cancels the isolated self interaction. The massless truncation alone still misses the term (2) in [the conversion note](W17-CONVERSION.md). Higher-curvature terms and extra compactification fields remain separate from either calculation.

AI-generated research note. Internal verification only.
