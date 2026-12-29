# The escaped phase can be identical for a spreading field

**29 December 2026.** There is a limitation on what the [single-receiver experiment](bent-signal.md) establishes. Fix the Ricci-flat Gross–Popescu example of [the mixed trace](mixed-trace.md), with Kähler form $J$ representing
$$
                         \beta=H/32+\sqrt2 A .
$$
Use the common sufficiently large scale and any fixed flat difference $\chi$. The following statements concern classical eleven-dimensional dynamics and the ordinary flux character.

* There are two families with the **same** initial exterior, ideal experiment and escaping signal. In one the interior carries a unit four-form period. In the other the four-form is globally exact on the spatial slice and the topology is the original product.
* In the latter family the flux in a central disk can go to zero, uniformly on expanding disks for intervals of unbounded duration. The same configurations still give the full escaped reading $\exp(2\pi i\,\beta(Q))$. The duration statement is a diagonal limit through finite pairs at the fixed vacuum.
* In a separate variation one can keep even the nontrivial core, cap data and integral period fixed while changing the exterior reading continuously, including completely canceling it. This variation adds a field in the exterior with zero absolute periods.

Thus a quantized internal period and a measurable phase are distinct facts. There is no inference here that the topologically different arm disperses, or that the two systems agree after signals from the interior can reach the apparatus.

## 1. Exact exterior agreement

In the [bent construction](bent-metric.md) omit the replacements, using the smooth unreplaced disks everywhere and the continuation of the metric specified there at $r=0$. Extend the potential $J\wedge A_m\Theta$ across the ordinary axes by its zero values near them. Keep the same $\chi$ on $X$. The curvature is globally exact and its square is zero. Take zero initial electric field and the same scalar-root velocity prescription. The fixed radial transition where $A_0$ changes is inside the positive-curvature disk. Choose one common overall scale $B$ sufficient for both the unaltered disk and the [mixed trace](mixed-trace.md). All estimates at larger radii are unchanged. On the punctured end links and the entire initial region exterior to the replacement the ordinary characters and all geometric and field data agree **exactly** in each pair. The compact interior period in the first solution has no counterpart in the product.

The flights, their time contraction and the outgoing light ray are in the common domain determined by these exterior data, by [the causal margins and patching argument](bent-signal.md#3-identifying-the-outgoing-ray-at-finite-length). The escaped relative action is therefore identical. In particular an observer who knows these measurements to arbitrary precision cannot use them alone to infer the presence of the internal cycle.

## 2. The central limit at fixed physical scales

Here take $L\to\infty$ on compact neighborhoods of the **axis**, not at flight radius. Use the smooth angle $\theta$ of [the axis calculation](bent-metric.md#3-smoothness-at-the-unreplaced-axis-and-the-inner-collar), and keep $z$ and the normal radius $r$ in the original length coordinates. Write $\nu=1-\delta$ and $\Psi_*=1+\lambda U(0)$. Remove the constant $B^2$ from the metric, changing the physical four-form to $B^{-3}G_{\rm phys}$ in the equations. This is the constant scaling of the classical equations. To read integral periods one reverses the fixed conversion. The spatial limit is
$$
       d\xi^2+\Psi_*^{4/7}
                   (dz^2+N(r)^2dr^2+\nu^2r^2 d\theta^2+g_X),
       \qquad N(r)=1-\delta\mu(r).
$$
The initial curvature in integral units is $J\wedge d(A_0(r)d\theta/(2\pi))$. For $r$ beyond the support of $A_0'$ the modification of $\Theta$ makes no change to this field. The scalar root is smooth, radial and zero for $r\ge1$ in the limit. Its internal rates on $X$ and $\xi$ are $k,-8k$ respectively.

These limits are smooth through the axis and also across $r=1$. Here is the only square-root issue. On fixed compact annuli about $r=1$, let $P=-\mu'\ge0$. The field vanishes there. The unrooted scalar margin is bounded below by a positive constant times $P+L^{-1}J_{\rm ang}+L^{-2}$, where $J_{\rm ang}$ denotes the angular bump of the bent geometry, distinct from the Kähler form. Each fixed derivative is bounded by
$$
               C_\eta(P^{1-\eta}+L^{-1}J_{\rm ang}^{1-\eta}+L^{-2})
$$
for every $\eta>0$, by the flat exponential cutoffs and [the curvature formulas](bent-metric.md#2-the-exterior-before-the-conformal-factor). Terms with $\mu$ obey the same bound since $\mu\le C P$ there. As in [the annular derivative estimate](bent-signal.md#1-the-cone-limit-on-annuli), choose $\eta$ small for each derivative order. Derivatives of the root then tend uniformly to zero where the whole lower-bound expression tends to zero. On compact subsets with $P>0$ ordinary smooth convergence suffices. At smaller radii the margin on the disk is strictly positive. The same estimates on fixed larger annuli use $P=0$.

## 3. Why the Kähler direction gives an exact dynamical reduction

Use the spacetime metric
$$
     e^{-(6b+c)}g_4+e^{2b}g_X+e^{2c}d\xi^2
$$
and the physical four-form $F\wedge J$ in the scaled field equations. Here $F$ includes the fixed conversion of units. Take $F=d(A(t,x)d\theta)$, so $F\wedge F=0$. The internal two-form is parallel, has squared form norm 3 and satisfies $J_{ik}J_j{}^k=(g_X)_{ij}$. Its internal stress is isotropic, all mixed stresses vanish and no trace-free internal metric equation is omitted. The form equation has only the Maxwell part with coefficient $e^{2b+c}$ since the internal dual of $J$ is closed and the Chern–Simons source vanishes. These facts check consistency directly, without assuming a nonlinear reduction for general harmonic forms.

In the normalization of [Gabella et al. (2.1)–(2.2)](https://arxiv.org/pdf/1207.3082v2#page=6), the four-dimensional Einstein Lagrangian, omitting the constant fiber factor and divergences, is
$$
  R_4-6|db|^2-|dc|^2-\tfrac12|6db+dc|^2
                              -\tfrac32 e^{2b+c}|F|_{\rm form}^2 .
$$
The first terms follow from [the two-warp calculation](spin-escape.md#1-the-spherical-comparison-and-its-equations). In the last one the determinant contributes $e^{-(6b+c)}$, two horizontal inverse metrics give $e^{2(6b+c)}$ and the internal pair gives $e^{-4b}$. Put
$$
       \varphi=-\tfrac{\sqrt3}{2}(2b+c),\qquad
       \sigma=3b,\qquad \mathcal F=\tfrac{\sqrt3}{2} F .
$$
The result is
$$
       R_4-2|d\varphi|^2-2|d\sigma|^2
                  -e^{-2\varphi/\sqrt3}\mathcal F_{\mu\nu}\mathcal F^{\mu\nu} .
$$
This is Einstein–Maxwell–dilaton theory at coupling $a=1/\sqrt3$ with one extra free scalar. No four-dimensional effective expansion in the transverse width is needed for this symmetric solution.

## 4. Loss of the central disk flux

Use the [polarized radial coordinates and equations](melvin-recovery.md#1-equations-and-data)
$$
      g_4=e^{2(\gamma-V)}(-dt^2+dx^2)+e^{2V}dz_4^2
                                      +x^2e^{-2V}d\theta^2 .
$$
The field is $\mathcal F=d(\mathcal A(t,x)d\theta)$. The initial Einstein second fundamental form is zero by $k+(6k-8k)/2=0$. Initially
$$
       z_4=\Psi_*^{8/7}z,\qquad x=\Psi_*^{8/7}\nu r,\qquad
       V=V_t=0,\qquad e^\gamma=N/\nu .
$$
The scalar positions are constant, their velocities have compact support, the angular potential is constant outside the fixed disk, and its velocity vanishes. The exterior logarithmic shift $-\log\nu$ is allowed. The energy constraints hold by the reduction.

Write $C=1+a^2$, $u=V-a\varphi$, $w=aV+\varphi$, $X_m=\sqrt C\,\mathcal A$. Use the radial dual
$$
             \omega_t=e^{2u}(X_m)_x/x,\qquad
             \omega_x=e^{2u}(X_m)_t/x .
$$
The radial equations are the wave map from flat $2+1$ space to
$$
             du^2+e^{-2u}d\omega^2+dw^2+C\,d\sigma^2 .
$$
Indeed the additional scalar obeys the free radial equation and adds $x(\sigma_t^2+\sigma_x^2)$ and $2x\sigma_t\sigma_x$ to the two equations for $\gamma_x,\gamma_t$. The other equations are unchanged. Equivalently substitute into [the conical reduction](melvin-recovery.md#2-removing-the-exterior-field) and add this flat factor. The initial map is constant outside a compact set, with zero velocity there. This includes $\omega$ since the angular velocity and the exterior radial derivative of the potential vanish. Constant values at infinity need not be coordinate zero.

The complete target $\mathbb H^2\times\mathbb R^2$ admits a global orthonormal frame with constant brackets and its sectional curvatures are in $[-1,0]$. Hence [Berger, Chruściel and Moncrief, Theorem 5.1 and (5.3)–(5.5)](https://arxiv.org/pdf/gr-qc/9404005v2#page=22) apply. In particular the solution is smooth globally, the image is bounded by the [radial integration argument](melvin-recovery.md#3-quantitative-return-and-escape), and
$$
                     |\omega_t+\omega_x|\le C_0(1+t+x)^{-3/2}
$$
for $t\ge0$. The radial integral for $\gamma$ is bounded by the conserved map energy. All warp factors are bounded above and bounded away from zero. On the ray from the axis at time $t-x$ to $(t,x)$, for $0\le x\le t$,
$$
       |X_m(t,x)|\le C_1\int_0^x\frac{r\,dr}{(1+t-x+2r)^{3/2}}
                     \le C_2\,\frac{x^2}{(1+t+x)^{3/2}} .
$$
Here $(\partial_t+\partial_x)X_m=x e^{-2u}(\omega_t+\omega_x)$, with zero axis value. The disk flux paired with $Q$ is a fixed multiple of $X_m(t,x)\int_Q J$. Thus it tends to zero uniformly out to $x=o(t^{3/4})$. The total flux at spatial infinity of the translation-invariant model is conserved. Finite speed keeps the initial value beyond the wave front. The loss in inner disks is genuine transport outward.

## 5. Returning to the finite data

Fix $0<\alpha<3/4$. For any sequence $T_i\to\infty$, choose a sufficiently long finite member for each $i$. The ordinary-disk developments can be compared to the radial solution on
$$
      T_i\le t\le2T_i,\qquad |z_4|\le T_i,\qquad 0\le x\le T_i^\alpha
$$
and through the interval back to the initial slice. For each individual comparison first take a compact enlargement containing the past feet, using the bounded warp factors and smooth axis of the limiting solution. Smooth Cauchy convergence from §2 and finite-time stability of the [Einstein and form evolution](bent-signal.md#4-combining-the-domains-of-dependence) give the comparison to arbitrary accuracy on that region in a common chart. The compactification is fixed in this limit. The finite data need not satisfy the symmetric reduction away from the limit.

Choose the accuracy so that the integrated four-form error over every coordinate disk times a given fixed $Q$ is below $1/i$, using Cartesian coordinates at the axis and the finite maximum area at this step. One can use any fixed finite basis of charges at once. The model bound is $O(T_i^{2\alpha-3/2})$, so the finite fluxes tend uniformly to zero there. The proper duration and proper transverse scale tend to infinity by the metric bounds. Choose $L_i$ still larger if necessary so that $T_i=o(c(L_i)L_i)$ and all the flight and escape conclusions hold. The [common-extension argument](bent-signal.md#4-combining-the-domains-of-dependence) places the two comparisons in the same development. This is a sequence of finite experiments. We do not assert uniform stability to infinite time of any one finite pair.

## 6. What can change at fixed compact period

Return now to the **nontrivial** trace data. Let $b'$ represent any fixed real two-class. Choose a smooth step $A_1$ changing from zero to one strictly between $r_c$ and $1/4$, after $A_0$ has reached one. Add to the exterior potential
$$
             b'\wedge A_1(r)D_L(r,z)\chi_0(r/L)\Theta
$$
and extend by zero over the full replacement, including both caps. This is a globally defined three-form. All new curvature terms carry the common factor $\Theta$, so the four-form square remains zero and the absolute class is unchanged. The new support obeys the same bounds as before, using the strict inner disk margin on the added annulus. The velocity is readjusted by the scalar root there and at the outer steps. The same $B$ can be chosen for any bounded family of additions with bounded representatives. The full internal geometry, cap fields and compact period stay fixed.

The inner rim just outside the replacement still reads $\beta$. Every outer plateau beyond the added annulus reads $\beta+[b']$. The escaping experiment is unchanged in geometry on its causal domains, with exactly this new character. In particular $b'=-J$ cancels the large-radius reading. With $b'=(\sqrt3-1)J$ the phase is nonintegral on **every** nonzero free charge, since $1,\sqrt3,\sqrt6$ are rationally independent. Even without the addition on a nontrivial trace one can choose $\sqrt3 J$ directly on the ordinary disk and repeat the dispersion proof.

[Checks](checks/bent_control.py) cover the Kähler contraction, scalar and gauge normalizations, radial dual, flux integral and phases. The results prevent deducing a physical confined monopole solely from this set of operational and initial topological tests. They give no exclusion of a separate mechanism fixing an actual end charge.
