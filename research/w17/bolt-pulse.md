# Reducing the transverse data by a short vacuum pulse

**Classical characteristic estimate.** In [the outgoing construction](bolt-null.md), take any compact ratio interval $1\le v/v_*\le L$, finite differentiability order $k$ and positive tolerance. By changing only the prescribed data after the initial round region, we can make the **full** metric jet through order $k$ there as close as desired to the outgoing Schwarzschild data of mass $v_*/2$ times a flat three-torus. The new cut radius $v_*$ can be arbitrarily large. At its inner edge the reference outgoing ray starts at the past horizon. Far along that same ray the mass in units of radius is as small as desired.

The comparison uses the common gauge below, a rescaling of lengths by $v_*$ and unit torus coordinates on the translation cover of the rescaled metric. The true torus periods can be kept fixed before rescaling. The estimate includes *any specified finite number* of derivatives. It does not assert exact gluing, or uniform curvature control in the transition. It applies before restoring the K3 factor and the CHL action, for zero four-form.

## 1. A free characteristic control

On the round part of the outgoing sheet pick $v_0$ and a short interval ending at $v_*=v_0+\Delta$. In orthonormal coordinates for the parallel directions on the cover prescribe
$$
 q=v^2\gamma+dy^2+e^{2f}d\xi_1^2+e^{-2f}d\xi_2^2,\qquad
 f(v)=aF((v-v_0)/\Delta)
$$
with a nonzero smooth $F$ compactly supported in $(0,1)$. All other intrinsic data stay as before. The optical eigenvalues are $1/v,1/v,0,f',-f'$. Thus
$$
 \theta=2/v,\qquad \kappa=v(f')^2,\qquad
 a^2=\frac{K\Delta}{\int_0^1(v_0+\Delta t)F'(t)^2\,dt}
 \quad\Longrightarrow\quad \int\kappa\,dv=K .
 \tag{1}
$$
We can set $K>0$ independently of the pulse width. Since the optical tensor is parallel along each section and $\kappa$ has no section gradient, the normal connection $\beta=b/v^2$ continues unchanged in this formula across the pulse. This follows from [Chruściel and Cong (4.5)](https://arxiv.org/pdf/2302.06928v2#page=11).

Use the Isenberg–Moncrief form $g=2(-du+u\alpha\,dv+u\beta_A dx^A)dv+q$, with $\alpha|_{u=0}=\kappa$. Write
$$
 p(v)=\exp\!\int_{v_0}^v\kappa(w)\,dw,\qquad ds=p\,dv,\qquad u=pU .
$$
In the new coordinates the metric has the same form. The new coefficients are $\tilde\alpha=(\alpha-\kappa)/p$ and $\tilde\beta=\beta$, evaluated at $u=pU$. In particular $s$ is affine. For fixed $v_0,K$ and every fixed number $\ell$ of section derivatives,
$$
 s_*-s_0\le e^K\Delta,\qquad
 \int_{s_0}^{s_*}\|\partial_s q\|_{C^\ell}\,ds
  =\int_{v_0}^{v_*}\|\partial_v q\|_{C^\ell}\,dv
  = O_{v_0,K,\ell}(\Delta+\sqrt\Delta) .
 \tag{2}
$$
Here and below the section norms use a fixed smooth product background on a compact section. The inverse of $q$ is uniformly bounded for these limits. The large integral in (1) and the small total variation in (2) concern different derivatives and different parametrizations.

## 2. Finite-order transport through the pulse

Let $Q_j=\partial_U^j q|_{U=0}$ and use $A_j,D_j$ for the analogous jets of $\tilde\alpha,\tilde\beta$. In particular $A_0=0$. For all fixed $j\ge1,\ell\ge0$,
$$
                      Q_j(s_*)-Q_j(s_0)=o_{C^\ell}(1)
                     \qquad(\Delta\to0).
 \tag{3}
$$

Here is the derivative count. In the following argument a section derivative does not include either null direction. Use the structure of [the vacuum hierarchy (4.6)–(4.8)](https://arxiv.org/pdf/2302.06928v2#page=12).

* $R_{UA}$ contains no $s$ derivatives or $\tilde\alpha$. At order $j-1$ in $U$ it gives $D_j$ algebraically from $Q_0,\ldots,Q_j$, $D_0,\ldots,D_{j-1}$ and section derivatives. In particular the coefficient of $D_j$ is $-(j+1)/2$ upon applying $\partial_U^{j-1}$.
* In $R_{Us}$ the terms with $s$ derivatives are linear in $\partial_s q$ and $\partial_s\partial_U q$. Their coefficients involve only $q$ and its $U$ derivatives. The remaining terms contain at most one factor from $\tilde\alpha$ or its derivatives in each product. At order $j-1$ the coefficient of $A_j$ is $-(j+1)$. Thus $A_j$ can contain a large first derivative along the pulse, but only linearly.
* In $R_{AB}$ the terms with $s$ derivatives are $\partial_s\partial_U q$ and terms linear in $\partial_s q$ with coefficients depending on $q,\partial_U q$. The other terms contain at most one factor from $\tilde\alpha$ or its derivatives per product. A derivative $\partial_U\tilde\alpha$ is accompanied by $U$. At order $j-1$ the only differentiated jets of $Q_j$ needed are $\partial_s Q_j$ on the left. The coefficients of undifferentiated $Q_j$ depend on $Q_0,\partial_s Q_0,A_0$ and the order. All other terms use $Q_i,A_i,D_i$ with $i<j$, including section derivatives and $\partial_s Q_i$.

One can verify this derivative count without using the lower order coefficients in the printed Ricci formulas. Under constant rescaling of the null coordinates give a lower $s$ weight $+1$ and a lower $U$ weight $-1$. Write $W=2U\tilde\alpha$, $P_A=U\tilde\beta_A$. The inverse uses just $q^{-1}$, constants and polynomials in $W,P$, since $g^{ss}=g^{sA}=0$, $g^{sU}=-1$, $g^{UU}=-W+P^2$ and $g^{UA}=P^A$. Thus, apart from the two coordinate derivatives per Ricci monomial, the only weights are $0,1,2$ from $q^{\pm1},P,W$. For $R_{Us}$ and $R_{AB}$ of weight zero, an $s$ derivative requires a $U$ derivative and excludes all $P,W$. A $W$ requires two $U$ derivatives and excludes any other $W,P$. In $R_{UA}$ of weight $-1$ neither $W$ nor an $s$ derivative is allowed. The principal second derivatives are read directly from the coordinate Ricci formula. In particular $-\tfrac12\partial_U^2 P_A$ and $-\tfrac12\partial_U^2 W$ give the two algebraic coefficients above, and the term with $\partial_U^2 q$ in $R_{AB}$ has the vanishing factor $g^{UU}$. Terms with a single $\partial_U P$ or $\partial_U W$ need only the previous coefficient of $\tilde\beta$ or $\tilde\alpha$.

For clarity, after each $Q_j$ is transported, the first two equations determine $D_j,A_j$. Start with $D_0=b/v^2$. Set $w_\ell=1+\|\partial_s Q_0\|_{C^\ell}$. Inductively, at every fixed section order, $Q_i,D_i$ stay bounded and $\partial_s Q_i,A_i$ are bounded by a constant times $w_m$ for some finite $m$. Indeed the linear equation for $Q_j$ gives
$$
     \|\partial_s Q_j\|_{C^\ell}
                 \le C w_m(1+\|Q_j\|_{C^\ell}).
$$
All section derivatives of lower jets needed here are available by induction on $j$. The displayed structure excludes products of two large first derivatives, including products with $A_i$. Integrating, using (2) and Grönwall, proves boundedness and (3). The algebraic equations then give the asserted bounds on $D_j,A_j$. This estimate makes no claim that $A_j$ is uniformly bounded *inside* the shrinking pulse.

At the exit, in the original coordinates, this gives
$$
    \partial_u^j q(0,v_*)=e^{-jK}
                         \big(\partial_u^j q(0,v_0)+o_{C^\ell}(1)\big),
                       \qquad j\ge1 .
 \tag{4}
$$
The estimates are successive limits. They need not be uniform in $K$.

## 3. Choice of reference geometry and order of limits

Consider the product of the flat torus with
$$
    -(1-2m/r)\,dw^2-2\,dw\,dr+r^2\gamma,\qquad m=v_*/2 .
$$
On $w=0$ take $v=r$. It is affine, with $\beta=0$ by product symmetry. Form the transverse coordinate by shooting the other null normal, normalized to pair to $-1$ with $\partial_v$, and using its affine parameter $u$. At $r=2m$ this transverse geodesic runs along the horizon. Its section metric is constant, so all $\partial_u^j q$ there vanish for $j\ge1$. This explains why simply comparing the suppressed derivatives with those of Minkowski at $v_*$ would give the wrong mass.

Pass to $v/v_*,u/v_*$ and divide the metric by $v_*^2$. On the translation cover the torus coordinates are divided by $v_*$ as well. The components of $\beta$ in the new section coordinates at the exit are $b_a/v_*^2$ on the sphere and $b_I/v_*$ in the torus directions. Section derivatives obey the same bounds by invariance. First take $v_0$ large to make these small. The input jets at this fixed $v_0$ are smooth, possibly very large, and independent of $K,\Delta$. Next choose $K$ large to make their contributions in (4) small even after the finite powers of $v_*$ in the rescaling, using $v_0\le v_*\le 2v_0$. Finally choose $\Delta$ small at these fixed values. This makes all the required exit data close to the indicated reference.

From the exit onward the intrinsic $q,\kappa$ are exactly those of the reference. The transport and algebraic equations used in §2, now with smooth uniformly controlled intrinsic data on a fixed normalized interval, give continuous dependence of every prescribed finite jet on finitely many section derivatives of the exit data. This follows by the same induction, differentiating the equations for further $v$ derivatives. Hence we get the stated estimate on the whole interval. For any *fixed* further rescaling about a distant annulus within this interval, one can start with a correspondingly tighter tolerance.

The [symbolic tests](checks/bolt_pulse.py) check the optical control, the coordinate change and a finite-order realization of the horizon comparison. The pulse can require enormous curvature and redshift. There is no fixed-cutoff estimate, small-mass statement for the original apparatus, or conclusion here about a quantum state or a globally visible signal.
