# The angular norm needed to hide an extra particle

**Conditional on-shell result.** In the setting of the [dilaton scattering test](compton.md), we can remove the finite angular expansion assumption. The price is analytic continuation along more kinematic curves, still using only the same compact pair-production band. Write $P_g(r,1-2v)$ for the imaginary part of the physical elastic amplitude in the normalization of that test, with center-of-mass energy squared $M^2(1+r)$ and $v=\sin^2(\theta/2)$. Put
$$
 K_g(R,v)=\int_0^R P_g(r,1-2v)\,\frac{dr}{r},\qquad
 \mathcal B_g(R_0)=\sup_{0<R\le R_0}
     \left(\int_0^{3/4} v(1-v)|K_g(R,v)|^2\,dv\right)^{1/2}.
 \tag{1}
$$
The integral in energy is signed. The measure in angle is the six-dimensional two-body angular measure up to normalization.

Assume the soft coupling, production saturation, contour bounds and uniform neutral-cut integrability in §1. For every fixed $R_0>0$ in the soft domain a sequence of hidden particles requires
$$
                         \liminf_{g\downarrow0}\mathcal B_g(R_0)=\infty .
 \tag{2}
$$
In particular an integrable soft envelope proportional to $1+|\log v|$ in angle is insufficient. The divergence here is in the **absorptive part**. The real forward pole from one-graviton exchange does not by itself imply (2).

The assumption of control of the neutral discontinuity is important. Nor do we derive an upper bound on (1) for the full theory. The result tests one path to an electric exclusion at the shortest extra charge of the order-five island. Such an exclusion alone would not decide W17.

## 1. Moving the physical angles without moving the production experiment

Use $s_*=4M^2$, $\tau=s/s_*$, $T,U$ and the normalized trace as in [the crossing calculation](compton.md#1-a-family-of-physical-crossings). Take a fixed $0<\delta<1/4$ and $b\in J_\delta=[\delta,1/2]$. Replace the constant product condition by
$$
 T+U=-s,\qquad TU=M^2s\,C_b(s),\qquad
 C_b(s)=\frac1b-\frac{\tau}{2}D(b),\qquad
 D(b)=\frac1b-\left(\frac32-\frac b2\right)>0.
 \tag{3}
$$
In the same Born calculation the angular limit is unaffected since $C_b(0)=1/b$. At $\tau=2$ the angle in the pair channel instead uses $C_b(2s_*)=3/2-b/2$. Thus one can sample arbitrarily close to forward **elastic** scattering using an interior set of **production** angles. More precisely,

* For $|\tau-2|<\delta^2/10$, $1<C_b(s)<\tau$ and $\partial_b C_b$ is bounded away from zero. Indeed $C_b$ changes from its value at 2 by at most $\delta/20$ and $\partial_b C_b=(\tau-2)/(2b^2)-\tau/4$. Hence $z_P=\sqrt{(\tau-C_b)/(\tau-1)}$ is physical, with nonsingular change of measure. This band is contained in the band of [the previous on-shell test](compton.md).
* On the negative $s$ axis set $\sigma=-s/M^2$ and $T=M^2r>0$. The kinematics are
  $$
       (r+1/b)\sigma+D(b)\sigma^2/8=r^2,\qquad
       v=\frac{(1+r)\sigma}{r^2}
        =\frac{1+r}{r+1/b+D(b)\sigma/8}\in(0,1).
   \tag{4}
  $$
  The positive root increases strictly with $r$. Indeed $(r+1/b+D\sigma/4)\partial_r\sigma=2r-\sigma>0$. Every $s<0$ gives physical Compton scattering. At fixed $T>0$ the two solutions for $s$ in (3) are real with opposite signs. The positive one has $C_b(s)<0$, so it is outside our production band. At $T=0$ the additional solution has $C_b=0$, likewise outside. The same observations hold for $U$. This checks preimages of the **ordinary** massive-channel cuts. It is not a general analyticity theorem.
For clarity specify a finite contour for each $\delta$. In $s=4s_*z/(1+z)^2$, put $\alpha=\delta^2/160$. Use two production arcs of angular half-width $\alpha$ centered at $\pm\pi/2$. The arcs of twice this width still have $|\tau-2|<\delta^2/10$ by $\tau=2/(1+\cos\theta)$. Use radius one on the doubled arcs, radius $1/2$ within $\pi/36$ of either real semiaxis, and radius $1-\eta$ elsewhere, joining radially. Take $\eta>0$ sufficiently small at fixed $\delta$ as described in §2. Thus no boundary value is required on the real high-energy part of the pair cut beyond the chosen band. The two slits are $[-1/2,0]$ and $[0,1/2]$ in $z$.

The hypotheses, for each fixed $\delta$, are the following.

1. Equations (3) of [the soft test](compton.md#2-spin-and-the-soft-coefficient) and its contour regularity conditions apply on the new curves. In particular $A_g(0,b)=1/b+\alpha_g+\beta_g b$. Integrals over the cuts are locally absolutely convergent with the indicated measures, including the tip at each fixed coupling, on compact angular intervals away from forward and backward. The energy primitives in (1) are understood in this sense. If the norms are infinite at fixed coupling we already have that branch of the alternative.
2. The $L^2$ production norm on the smaller arcs with $db\,d\theta$ measure is smaller than every power of $g$. The complementary contour norm and cut norms away from zero are polynomially bounded as in [§3 of that test](compton.md#3-assumptions-for-the-contour-argument). The positive slit discontinuity has uniformly vanishing absolute mass near zero with measure $db\,dx/x$.
3. These assumptions concern the same proposed particles and amplitude on all intervals. No uniform estimates as $\delta\to0$ are required.

## 2. Keeping the energy weight independent of angle at leading order

Let $h$ be the average of $(e^{i\theta}+z)/(e^{i\theta}-z)$ with uniform probability on the two smaller arcs. As in [the symmetric slit estimate](compton.md#3-assumptions-for-the-contour-argument), $h$ is even,
$$
                 1-h(x)\ge x^2,\qquad
                 1-h(x)=d x^2+O(x^4),\qquad d>0
$$
on the real slits with the expansion at zero. Moreover $\operatorname{Re} h\le1-\epsilon_\delta$ on the complementary contour for some $\epsilon_\delta>0$ almost everywhere. To see this, on the unit circle outside the smaller arcs its real part vanishes almost everywhere. At angular distance at least $\alpha$ from their support the Poisson kernel tends uniformly to zero as the radius tends to one, giving the choice of $\eta$. On the short real-axis sectors and their radial joins the real part is at most $4/5$ by the elementary kernel estimate of [the first contour](window.md#3-a-finite-contour-and-a-necessary-soft-contribution).

Take $W=\exp[N(h(z)-1)/b^2]$, with $N=N_g$ tending to infinity sufficiently slowly that the production norm times $\exp[N\pi/(2\alpha\delta^2)]$ tends to zero, but $N/\log(1/g)\to\infty$. This is possible for each fixed $\delta$. The outer contour, the positive slit and the negative slit outside an arbitrarily small fixed interval at the tip then contribute $o(1)$ when tested against any fixed smooth $w(b)$ of compact support inside $J_\delta$.
Put $z=-x$ on the negative slit, so $x/(1-x)^2=\sigma/16$. With $b$ held fixed,
$$
 J_0=\frac{d\log x}{d\log r}=\frac{1-x}{1+x}\frac{r\,\partial_r\sigma}{\sigma}.
$$
All of the expansions
$$
 x=br^2/16+O_\delta(r^3),\qquad J_0=2+O_\delta(r),\qquad
 v=b+O_\delta(r),\qquad \partial_b v=1+O_\delta(r)
$$
are smooth expansions at zero by (4). Choose $0<r_0<R_0$ small enough for $v<3/4$ and the change of variables $b\mapsto v$ to be regular. The sign of the negative discontinuity is as in [the previous calculation](compton.md#4-the-finite-angular-obstruction). The slit identity gives
$$
 \int w(b) A_g(0,b)\,db
   =\frac1\pi\int_0^{r_0}\int_0^{3/4}
        L(r,v)e^{-Nr^4 a(r,v)}P_g(r,1-2v)\,dv\,\frac{dr}{r}+o(1),
 \tag{5}
$$
where, at the inverse $b=b(r,v)$,
$$
 L=w(b)J_0\,\partial_v b=2w(v)+O(r),\qquad
 a=\frac{1-h(x)}{r^4 b^2}=c+O(r),\qquad c=d/256 .
$$
The smooth coefficients are on a fixed compact angular subinterval. Extend $L$ by zero, using the support of $w$. We can take $a\ge c/2$ on that support and a small neighborhood. The cancellation of $b^2$ in $a$ is essential for using just one energy primitive for all angles.

## 3. Passing to signed primitives

Suppose along a subsequence $\mathcal B_g(R_0)$ stays bounded. We can replace $Le^{-Nr^4a}$ in (5) by $2w(v)e^{-cNr^4}$ with error tending to zero. For the difference $H_N(r,v)$ of the two weights,
$$
 H_N(0,v)=0,\quad
 |\partial_r H_N|\le C_w(1+Nr^4+(Nr^4)^2)e^{-cNr^4/2}.
$$
Indeed differentiating an exponent gives $O(Nr^3)$, multiplied in the difference by $O(r)$ or by an exponent difference $O(Nr^5)$. The remaining derivatives have bounded smooth coefficients. The integral in $dr$ of the bound is $O_w(N^{-1/4})$ and the value of $H_N$ at $r_0$ is exponentially small. Integration by parts against $K_g$ and Cauchy–Schwarz on the fixed angular support now give the replacement. This step would be lost by first taking absolute values of the absorptive part separately at every energy.

The decreasing weight $e^{-cNr^4}$ starts at one. One more integration by parts expresses its integral against $dK_g$ as a positive average of $K_g(R,\cdot)$, including an endpoint mass at $r_0$ and with total weight one. It follows that
$$
 \left|\int w(b)A_g(0,b)\,db\right|
       \le \frac{2}{\pi}\mathcal B_g(R_0)
                    \left(\int_{J_\delta}\frac{|w(b)|^2}{b(1-b)}\,db\right)^{1/2}+o(1).
 \tag{6}
$$
Choose $w$ with $\int w=\int b w=0$. By (3) of the previous test the left side is $|\int w(b)/b\,db|$. Take the lower limit along the subsequence, then take the supremum over the normalized tests. By Hilbert space duality,
$$
 \liminf \mathcal B_g(R_0)\ \ge\
 \frac\pi2\,\operatorname{dist}_{L^2(J_\delta,b(1-b)\,db)}
                      (1/b,\operatorname{span}\{1,b\}).
 \tag{7}
$$
The smooth compactly supported tests are dense with those constraints, since one can correct the two moments with two fixed bumps at distinct positions. The squared norm of $1/b$ equals $\log(1/(2\delta))-1/2+\delta$. Its two inner products with $1,b$ stay bounded and the two-by-two Gram matrix has a positive definite limit. Thus the squared distance is $\log(1/\delta)-O(1)$. Taking $\delta\to0$ contradicts every bounded subsequence, proving (2). Notice that (7) is obtained for each fixed $\delta$ before changing the contour. It is not a rate in $g$.

## 4. Comparison with weak scattering

For example, suppose the elastic imaginary part is bounded by
$$
               |P_g(r,1-2v)|\le f_g(r)(1+|\log v|)^p,\qquad
               \sup_g\int_0^{R_0}f_g(r)\,\frac{dr}{r}<\infty
$$
for fixed finite $p\ge0$. The square integral in (1) is uniformly bounded. This includes the angular degree of singularity obtained by composing two forward poles on the four-dimensional angular sphere. In fact for unit vectors $n,n'$ in five Euclidean dimensions,
$$
 \int_{S^4}\frac{d\Omega(m)}
     {|m-n|^2 |m-n'|^2}\ \le C(1+|\log |n-n'||),\qquad n\ne n'.
$$
On the balls of radius $|n-n'|/2$ about either point use the lower bound for the other distance and integrate the inverse square. Farther than twice the separation the two distances are comparable and the radial bound integrates as $d\rho/\rho$. The remaining region has volume of order at most the fourth power of the separation. Thus the logarithmic forward divergence of this elastic cut does **not** automatically give (2). For the bounded-energy Born angular kernel in §2 of [the on-shell test](compton.md), two-body phase space at small $r$ also supplies $O(r^3)$ because the elastic momentum is $Mr/(2\sqrt{1+r})$.

This argument controls the indicated two-particle cut only. It supplies no uniform bound on absorption into other channels, a tower of nearly coincident poles, the real part of the exact amplitudes entering the unitarity relation, or the positive-slit contribution. The [checks](checks/forward.py) verify the kinematic change, the slit weight cancellation, the Gram subtraction and the distinct angular integrability thresholds.
