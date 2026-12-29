# All magnetic denominators in one asymptotic metric

**29 December 2026.** The [magnetic link construction](magnetic-link.md) allows arbitrarily large denominators. Here we realize the whole collection with the **same** asymptotic internal metric, flat difference, exterior angular deficit and spectator normalization. This is a classical result at two derivatives. The interior topology is allowed to vary. At each chosen denominator the physical sphere radius of the [product throat](magnetic-throat.md) can exceed any prescribed lower bound. The [two paths to one receiver and escaping ray](bent-signal.md) still exist.

In particular, on the Gross–Popescu cover the exterior fractions in this experiment and the full-link periods modulo one have common integral kernel exactly $32\mathbb Z\oplus0$ on the free degree lattice. This removes a dependence of that arithmetic test on a possible change of vacuum. It leaves open whether these configurations count as physical monopoles and whether these asymptotic data define the required quantum theory.

## 1. Choice of scales

Fix all the cutoff shapes and small parameters of [the bent metric](bent-metric.md), writing $\nu=1-\delta$ in its central part. Fix $B\ge1$ large once, so the metric at infinity on $X$ is $B^2g_X$. Keep the same flat difference $\chi$. Choose one test and write $b$ for its denominator, with $b=32$ for the quintic. The line labels, the normalized inner disk below, the positive scalar curvature trace and the representatives for unit multiplicity can all be fixed before taking $M$ large. The coefficient $p$ multiplies the curvature, leaving $\chi$ unchanged. Take
$$
             M^{5/2}\le p<M^{5/2}+b,\qquad p\equiv1\bmod b .          \tag{1}
$$
When $b=1$ the congruence is vacuous. We will let $M$ be arbitrarily large at **fixed** $b$. Write $F$ for a factor bounded above and below by fixed positive constants. At inner scale $B_{\rm in}=BMF$ the three relevant orders are
$$
 \frac{p^2}{B_{\rm in}^{6}}=O(M^{-1}),\qquad
 r_0=\frac{c_Gp}{4\pi B_{\rm in}^{3}}\asymp M^{-1/2},\qquad
 B_{\rm in}r_0\asymp M^{1/2}.                                      \tag{2}
$$
The first controls the magnetic energy relative to scalar curvature on the trace. The second permits the round sphere transition. The third is its minimum physical radius. The two strict inequalities needed of the exponent in (1) are $2<5/2<3$.

We give the matching argument because a constant rescaling of the entire construction would change the vacuum. First use a fixed but very large reference radius $R$ depending on $M$. In [the bent exterior, §§1–4](bent-metric.md#1-coordinates-and-constants) use the replacement $r\mapsto r/R$ in all **unit-radius** cutoffs, including $\mu$, the inner angular interpolation and the inner modification of $U$. Keep the outer arguments $r/L,z/L$, $\kappa=K_0\lambda/L$ and the function of distance divided by $L$ as before. This is exactly the three-metric at parameter $L/R$ enlarged by $R^2$, after changing to $r,z$. The $X$ factor is unchanged. Its scalar curvature is zero and the exterior conformal function is independent of $X$. Hence all the scalar and Laplacian estimates there carry a common factor $R^{-2}$ in the old coordinates. In particular for $R/2\le r\le L$ the lower bound still includes $c\kappa D J/r$ in the new coordinates.

On $r\le R/4$, $|z|\le3L/2$, the reference nine-metric and the conformal function are
$$
  dz^2+N_{\rm old}^2dr^2+\nu^2 r^2d\theta^2+g_X,\qquad
  N_{\rm old}=1-\delta\mu(r/R),\qquad
  \Psi=1+\lambda U(z),                                               \tag{3}
$$
where $U(z)=C_2-2(1-\cos(\kappa z))/(\kappa^2L^2)$ on this region. Its first two derivatives are $O(L^{-1}),O(L^{-2})$. We modify only the interior $r<R/8$ of this plateau for the radial enlargement.

## 2. Enlarging the disk without changing the cone

Put $s=r/M^7$ and $d_0=\log(N_{\rm old}(R/8)/\nu)>0$, independent of $R$. Take $u(s)$ smooth in $s^2$, positive through $3/2$, zero from 2 on. First fix $\epsilon>0$ so small that $\epsilon\int s u^2 ds<d_0/8$. Use the radial warp of [the dilution argument](spin-dilution.md#2-an-internal-size-change-at-small-radial-cost). Choose $\sigma_0=\log M$ through $2M^7$, decreasing to zero by some finite $W$, with
$$
             50\int_0^\infty r(\sigma_0')^2\,dr<d_0/8 .
$$
Stretching a cutoff in $\log r$ suffices. Now take $R>32W$. Choose $\gamma(0)=0$ with
$$
 \frac{\gamma'}r\ \ge\ \epsilon M^{-14}u(s)^2+50(\sigma_0')^2
               \quad (0\le r\le R/8),\qquad \frac{\gamma'}r>0,       \tag{4}
$$
using the continuous value at zero. Take equality through $s=1$ and set $\gamma=\log(N_{\rm old}/\nu)$ in a collar of $R/8$. Indeed the integral of the required lower bound against $r\,dr$ is less than $d_0/4$. Add a smooth positive reserve away from $s\le1$, matching the old derivative in a sufficiently thin end collar, with added integral less than $d_0/4$. Add a nonnegative interior bump with the remaining integral.

Use the following metric while $|z|\le L+h$, outside the replacement specified below. Here $h=H_0\sqrt L$, with $H_0$ fixed before $L$.
$$
 dz^2+e^{-12\sigma}(N^2dr^2+\nu^2 r^2d\theta^2)+e^{2\sigma}g_X,
       \qquad N=\nu e^\gamma,\quad \sigma=\sigma_0.                 \tag{5}
$$
At $s\le1$ the eight-dimensional part is exactly
$$
 M^2\left(\nu^2\exp\left(2\epsilon\int_0^s v u(v)^2\,dv\right)ds^2
                       +\nu^2s^2d\theta^2+g_X\right).              \tag{6}
$$
The disk in parentheses is smooth at zero and has strictly positive Gauss curvature bounded below independently of $M$. This is the promised normalized disk. No derivative of the angular factor $\nu$ enters because $\nu$ is constant throughout the modification.

On each side after $|z|=L+h$ take $\sigma=\sigma_0 a(z)$ with a smooth slow taper from one to zero at fixed $N$. The scalar curvature is
$$
 \frac{e^{12\sigma}}{N^2}\left(2\gamma'/r-42\sigma_r^2\right)
                        +12\sigma_{zz}-114\sigma_z^2.              \tag{7}
$$
By (4) the first term has strictly positive minimum for $0\le r\le R/8$, $0\le a\le1$ at fixed $M,R$. Choose a sufficiently long fixed taper for the remaining terms. Next interpolate $\log N$ slowly to $\log N_{\rm old}$ at $\sigma=0$. Here the exact expression is $2N_r/(rN^3)-2N_{zz}/N$. The radial logarithmic derivative divided by $r$ is a convex combination of two strictly positive functions, including at zero. Again a sufficiently slow taper works. Both tapers finish before $|z|=3L/2$ for large $L$. All changes agree smoothly with (3) at the radial collar. Since the conformal Laplacian correction uses $\Delta U=U''+\partial_z\log\sqrt{\det\bar h}\,U'$ in (5), its size is $O_{M,R}(1/L)$ throughout this part, harmless in the fixed positive margin. In that formula use polar coordinates off the axis and continuity at the axis.

## 3. The trace and the throat

Place the two disk faces $s\le1/8$ at $z=\pm(L-2h)$. Use the [two-boundary traces](magnetic-link.md#3-making-the-nine-manifold) for (6) without its $M^2$ factor, with disk form $d(A_0(s)d\theta/(2\pi))$ where $A_0$ increases from zero to one in $(1/16,1/10)$. Enlarge each nine-dimensional trace by $M^2$ including its side length, and insert the outgoing eight-metric enlarged by the same factor on the axial interval with line element $dz^2$. The traces run inward from the two faces. The remaining magnetic boundaries have the product metric $M^2(g_Y+d\Omega_2^2)$ before the conformal change.

Extend the function $z$ smoothly on each trace with its prescribed values on all matching product collars, **constant** equal to $\pm(L-2h)$ near the corresponding magnetic boundary. One can use the translated, scaled extension of a fixed smooth function, since the prescribed boundary data agree at the corners and the magnetic boundary is disjoint. Use (3) on this function. The Laplacian correction is $O_{b,M}(1/L)$ in the fixed trace and the conformal factor is uniformly bounded above and below. Before restoring $B$, the scalar curvature on the scaled trace has a lower bound $c_b M^{-2}$ for large $L$ and the magnetic term is bounded by $C_b p^2 M^{-8}$. These estimates include the side, the incoming disk and the outgoing product. Thus (2) gives strict domination after choosing $M$ large enough for this particular test.

The spatial metric away from the throat, with scale restored, is $B^2(d\xi^2+\Psi^{4/7}\bar h)$. Put $F=\Psi(L-2h)^{2/7}$, the same at either magnetic collar by evenness. There the metric is exactly $B_{\rm in}^2$ times the normalized product with spectator coordinate $\xi/(MF)$ and distance coordinate measured in the normalized trace. Use [the round transition and bridge](magnetic-throat.md#2-a-transition-with-one-changing-radius) with that $B_{\rm in}$. Rescaling the parallel spectator coordinate on this whole added piece preserves its match at **both** ends. Thus the scalar and momentum solutions and both trapped and marginal sections in that construction apply. The steps in (2) are uniform for the resulting bounded range of $F$.

## 4. Exterior field and domains of dependence

Use the potential and flat difference of [the bent construction, §5](bent-metric.md#5-concentrating-the-return-field), now with
$$
                 A_m=A_0(r/M^7)D_L(r,z)\chi_0(r/L).
$$
Interpolate the closed angular form from $d\theta/(2\pi)$ to a unit-integral form supported in $J\ge c_0>0$ in $R/6<r<R/2$. The axial step width is $h$ through $r=h$ and comparable to $h+r$ everywhere, with bounded derivative. For large $L$ we have $h>R$. On the disk faces and the side of the replacement both extra factors in $A_m$ are one. On $r\le R/8$ they give zero field for $|z|>L+h$, throughout the axial restoration of (3).

* The radial $A_0$ term in the ordinary disk costs at most $C_b p^2M^{-8}$ before multiplying by $B^{-8}$, using (6) and bounded conformal factor. It is covered as on the incoming disk. For $r\le R/2$ all other terms are supported away from the ordinary axis and are bounded in squared norm by $C_{b,M,R,p}/h^2$. On their support $D=\delta$, and the positive curvature lower bound at fixed $M,R$ holds for large $L$. The two terms in the norm may each be estimated with a factor of two.
* At $r\ge R/2$ on the magnetic support, $r\le L/2$, $D=\delta$, $J\ge c_0$. The field term costs at most $C_b B^{-8} p^2/(h^2r^2)$ because the radial and axial step derivatives are $O(1/h)$ and $|\Theta|=O(1/r)$. The scalar is at least $c B^{-2} K_0\lambda\delta/(Lr)$. Their ratio is bounded by $C_b' p^2/(B^6 H_0^2 R)$. Choose $H_0$ large at fixed $b,M,R,p$ and then take $L$ large.

This proves the required strict margin. Use the smooth nonnegative scalar root with the parallel spectator off the throat and the matched rates on it. The initial electric field vanishes and the four-form still has square zero. Neither the character nor the closed measuring cycles change under the enlargement.

The disagreement with the spherical comparison now has $r\le R$ or $\cos\phi\le-1/2$ within the bent box. At each fixed choice of all parameters before $L$, take $c=L^{-1/3}$ as in [the flight experiment](bent-signal.md#1-the-cone-limit-on-annuli). The whole annulus at radii comparable to $cL$ eventually lies beyond $R$ and is field-free in the middle. Its divided data and the two flights are unchanged there. In the [light-front exclusion](bent-light.md#3-a-bent-cylinder-that-stays-out-of-causal-contact) use $e=2R/L=o(c)$, which fits the same strict gap. Intermediate punctured spheres exist since $h/L\to0$. Thus for each test both the escaping signal and the full-link fraction give the prescribed phase initially, at one fixed asymptotic metric. The vertical congruence and all horizontal congruences follow from (1). One can choose a separate large enough $L$ for each $b$ in a diagonal sequence. There is no uniform width assertion and no conclusion about a limiting object as $b$ tends to infinity.

[Checks](checks/common_scale.py) cover the two tapers, scale exponents, magnetic bounds and arithmetic progression. The estimates on compact regions and the choice of order of limits are analytic.
