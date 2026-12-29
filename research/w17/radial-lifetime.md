# How long can a source-free radial tube hold flux?

Use the [polarized Einstein–Maxwell–dilaton system](melvin-recovery.md#1-equations-and-data) on a smooth time interval $I$ of coordinate duration $T$. No assumptions before or after $I$ are needed. The two physical lengths are the duration on the axis and the radial distance on a slice,
$$
 \tau=\int_I e^{-V(t,0)}\,dt,\qquad
 \ell(t,x)=\int_0^x e^{\gamma(t,r)-V(t,r)}\,dr .
$$
Set $c=1+a^2$, $X=\sqrt c A$, $u=V-a\varphi$ as there. The signed disk flux is $2\pi X/\sqrt c$. Let
$$
 E\ \ge\ \sup_{t\in I}c\gamma(t,T).
$$
This bound on the cylinder $x\le T$ suffices. In the conical case one can take $E=c\gamma_\infty$, independent of $I$. The deficit angle is then $2\pi(1-e^{-E/c})$ for the normalization $V_\infty=0$. No subtraction of the Melvin background is made here.

**Two duration bounds.** Fix $D>0$ and $f>0$.

1. If on every slice some disk of proper radius at most $D$ carries $|X|\ge f$ and $a\varphi\le A_*$ throughout that disk, then
   $$
   \log(1+\tau/D)\le C\left(1+E(1+E)+E e^{2A_*}D^2/f^2\right)
   $$
   with a universal $C$. In particular ordinary Maxwell needs no scalar control.
2. For each finite $E$ and $\beta\ge1$ there is a finite $K(E,\beta)>1$ with the following property. Suppose $|X|\le\beta f$ throughout $\ell\le K D$ and, with a single choice of sign, $X\ge f$ throughout $D\le\ell\le K D$ on every slice. Then $\tau\le K D$. This result is independent of the scalar values, the absolute flux scale and the radial profile. No monotonicity is needed.

Thus in the conical model, with fixed coupling, arbitrarily long persistence at fixed dimensions under either test forces the deficit to approach $2\pi$. Equivalently the [mass coefficient](vacuum-cylinder.md#5-a-finite-end-correction) $(1-e^{-\gamma_\infty})/4$ for the corresponding fixed time-symmetric profiles tends to $1/4$. Neither bound assumes convergence to a static solution. The [last section](#6-why-a-single-disk-can-mislead) shows why the two tests differ.

## 1. A local decay inequality for the mean energy

Use the dual potential directly, with **no** Harrison transformation. As in [the reduction](melvin-recovery.md#2-removing-the-exterior-field), the radial wave map is $U=(u,\omega,w)$ into $\mathbb H^2\times\mathbb R$ with
$$
 \omega_t=e^{2u}X_x/x,\qquad\omega_x=e^{2u}X_t/x,\qquad
 e=|U_t|^2+|U_x|^2,\qquad m=2\langle U_t,U_x\rangle .
$$
All norms and distances on the map use $h=du^2+e^{-2u}d\omega^2+dw^2$. Here $c\gamma_x=x e$. Denote the average over $I$ by angle brackets with subscript $I$. For $s\ge0$ put $R=T e^{-s}$ and
$$
 F(s)=\left\langle\int_0^R x e\,dx\right\rangle_I,\quad
 H(s)=\left\langle\int_0^R x |U_t|^2\,dx\right\rangle_I,\quad
 G(s)=-F'(s)=R^2\langle e(t,R)\rangle_I .
$$
We claim
$$
 F(s)\le 2 E e^{-\alpha s},\qquad \alpha=\frac1{6+E}.
$$

First the radial equation $\nabla_t U_t=\nabla_x U_x+U_x/x$ gives
$$
 \partial_t(x^2 m)=\partial_x(x^2 e)-2x |U_t|^2.
$$
Since $|\int_0^R x^2 m\,dx|\le R E$, integration gives
$$
 H(s)\le d(s):=G(s)/2+E e^{-s},\qquad
 \int_s^\infty H(y)\,dy\le F(s)/2+E e^{-s}.
$$
The second inequality also bounds the mean kinetic integral with the additional factor $\log(R/x)$ by changing order of integration. Kinetic energy alone does not yet control radial variations.

For the spatial part use the moving center $P(t)=U(t,R)$ and $Q(p,P)=\tfrac12 {\rm dist}(p,P)^2$. On this product target
$$
 h\le {\rm Hess}_{pp}Q\le (1+{\rm dist}(p,P))h,\qquad
 \|{\rm Hess}_{pP}Q\|\le1 .
$$
Indeed the real line factor gives the Euclidean bounds. On the hyperbolic plane the radial and orthogonal eigenvalues of the first Hessian at distance $l$ are $1,l\coth l$, by the metric $dl^2+\sinh^2 l\,d\theta^2$. For the second use $\nabla_p Q=-\exp_p^{-1}P$, whose derivative in $P$ has singular values $1,l/\sinh l$. All formulas extend to coincidence.

Differentiate
$$
 J(t)=\int_0^R x\,d_pQ(U(t,x),P(t))[U_t(t,x)]\,dx.
$$
Integrate the $\nabla_t U_t$ term radially. There is no boundary term since $d_pQ=0$ at $R$ and the axis is regular. This gives
$$
 J'(t)=\int_0^R x\left[
  {\rm Hess}_{pp}Q(U_t,U_t)-{\rm Hess}_{pp}Q(U_x,U_x)
   +{\rm Hess}_{pP}Q(U_t,P_t)\right]dx .
$$
Cauchy–Schwarz gives $\operatorname{dist}(U(t,x),P(t))\le\sqrt{E\log(R/x)}$. Since $\int_0^R x\log(R/x)\,dx=R^2/4$, we have $|J|\le ER/2$. Averaging and using Cauchy–Schwarz on the mixed term and the distance term gives
$$
 F\le 2H+\sqrt{E H(F/2+E e^{-s})}+\sqrt{GH/2}+E e^{-s}.
$$
For the mixed term use $|P_t|^2\le e(t,R)$. In the distance term use the logarithmically weighted kinetic estimate above. Now $H\le d$, $G\le2d$, and $2\sqrt{ab}\le a+b$ with $a=Ed$ and $b=F/2+E e^{-s}$. Moving $F/4$ to the left gives $F\le(6+E)(G+E e^{-s})$. Integrate $F'+\alpha F\le E e^{-s}$ from zero, using $F(0)\le E$ and $\alpha\le1/6$, to prove the claim.

## 2. A clock on the axis

Let $t_0$ be the left endpoint of $I$. Use $V_*=V(t_0,T)$, $u_*=u(t_0,T)$ and $L=T e^{-V_*}$. The two real functions $V,u$ on the target are 1-Lipschitz. For either $v=V,u$,
$$
 |v(t,x)-v_*|\le C\sqrt E+\sqrt{E\log(T/x)},\qquad 0<x\le T.
$$
For $x=T$ compare $v(t,T)$ to its radial average on $[T/2,T]$ using $\int x |U_x|^2\le E$. The derivative of the average in time is at most $C\sqrt E/T$ by the same argument for $U_t$. Compare at $t_0$ as well. The additional term comes from integration inward.

At $x=0$ the pointwise estimate is useless. Instead put $Z(t)={\rm dist}(U(t,0),U(t,T))$. Split the path at radius $T e^{-s}$. The outer length is at most $\sqrt{Es}$. Split the inner part into log-radius intervals of length one starting at $s$. The mean length on the $j$th such interval is at most $\sqrt{F(s+j)}$ by Cauchy–Schwarz. For $E>0$ this gives the tail bound
$$
 \frac{|\{t:Z(t)>1+\sqrt{Es}\}|}{T}
 \le \frac{\sqrt{2E}}{1-e^{-\alpha/2}}\,e^{-\alpha s/2}.
$$
Use $s=(y-1)^2/E$ for $y\ge1$ and integrate the tail against $e^y dy$. Completing the square gives
$$
 \left\langle e^Z\right\rangle_I\le\exp(C[1+E(1+E)]),\qquad
 \tau\le L\exp(C[1+E(1+E)]) .
$$
The zero-energy case is immediate. This derivation prevents a large instantaneous displacement at the axis from being counted as a long proper-time interval.

On the same cylinder, writing $x=T e^{-s}$, we have
$$
 C_0(E)^{-1} L e^{-3s/2}\le \ell(t,x)
 \le C_0(E) L e^{-s/2},\qquad C_0(E)=\exp(C(1+E)).
$$
These follow by integrating the first bound with $\sqrt{E y}\le(E+y)/2$, $y=\log(T/r)$, and $0\le\gamma\le E/c$. We will also use the sharper local estimate
$$
 e^{-C(1+E)}x e^{-V(t,x)}\le \ell(t,x)
 \le e^{C(1+E)}x e^{-V(t,x)}.
$$
For this version integrate from $0$ to $x$ comparing $V(t,r)$ directly to $V(t,x)$.

## 3. A single disk with scalar control

At each time and $r\le x$ the constraint gives
$$
 |V(t,r)-V(t,x)|\le\sqrt{\gamma(t,x)\log(x/r)}
 \le\gamma(t,x)+\tfrac14\log(x/r).
$$
Thus $\ell(t,x)\ge(4/5)x e^{-V(t,x)-\gamma(t,x)}$. Differentiate $\ell^2$ and integrate to obtain
$$
 \int_0^R x e^{-2V(t,x)}dx\le\tfrac58\ell(t,R)^2 .
$$
On a disk meeting the hypotheses of test 1, use $X_x=x e^{-2u}\omega_t$ and the axis gauge. Then
$$
 f^2\le\left(\int_0^R x |U_t|^2 dx\right)
              \left(\int_0^R x e^{-2u}dx\right)
 \le\tfrac58 e^{2A_*}D^2 \int_0^R x |U_t|^2 dx .
$$
Here $R$ is that disk's coordinate radius.

If $L\le2 C_0 D$, the clock estimate proves the claim. Otherwise take
$S=(2/3)\log(L/(2 C_0 D))>0$. For $0\le s\le S$, the disk of coordinate radius $T e^{-s}$ extends at least to proper radius $2D$ at all times. Thus $H(s)\ge k=(8/5)e^{-2A_*} f^2/D^2$ over this whole range. Integrating the first virial inequality of §1 gives $k S\le 3E/2$. The clock estimate now gives test 1.

## 4. A signed flux test insensitive to constant scalar shifts

Rescale $I$ and $[0,T]$ to $0\le t,x\le1$. In this section $X$ is the original potential evaluated at the rescaled point, with its amplitude unchanged. The Maxwell equation is homogeneous under this operation. The wave map is also just evaluated at the rescaled point. In particular $e$ in rescaled coordinates includes the factor $T^2$ relative to its original value. The bound of §1 holds in these coordinates with $R=e^{-s}$. Set
$$
 Y=e^{u-u_*}X,\qquad
 \mathcal D=\partial_t^2-\partial_x^2+x^{-1}\partial_x .
$$
By the Maxwell equation and the equation of the wave map,
$$
 \mathcal D Y=P Y,\qquad
 P=\square_0 u+2u_x/x+u_t^2-u_x^2,\qquad
 |P|\le e+2|u_x|/x.
$$
The sign of $2u_x/x$ here follows from $\mathcal D=\square_0+2x^{-1}\partial_x$. The factor $e^{-u_*}$ is what makes the calculation insensitive to the absolute coupling.

Fix nonnegative smooth test functions $\chi$ in $(0,1)$ and $h$ in $(1,2)$, each compactly supported with integral one. For $0<r<1/8$, write $h_r(x)=h(x/r)/r$. If $|X|\le M$ throughout the unit cylinder, then
$$
 \left|\int_0^1\!\!\int_0^1\chi(t)h_r(x)Y(t,x)\,dx\,dt\right|
 \le C(E) M r^{\alpha/4}.
$$
Here and below $C(E)$ is finite and can change from line to line. To prove this use a radial test $p_r$ with $p_r(0)=0$ and
$$
 p_r'(x)=x\int_x^\infty h_r(y)\,dy .
$$
Thus $p_r=x^2/2$ below $r$, $0\le p_r\le C\min(x^2,r^2)$, and $p_r$ is constant above $2r$. Multiply it by a fixed smooth cutoff one through $1/2$ and zero from $3/4$ to get $p$. Then $-(p'/x)'=h_r$ up to a uniformly $O(r^2)$ term supported at the outer cutoff. Test the equation against $\chi p\,dt\,dx/x$. The radial part is symmetric in this measure and all boundary terms vanish by regularity and the two quadratic axis zeros. The desired integral is bounded by
$$
 C\int_0^1\!\!\int_0^1
 |Y|\left(\frac{p}{x}(1+e+2|u_x|/x)+r^2{\bf1}_{x\ge1/2}\right)dx\,dt.
$$

For any $\epsilon>0$, §2 gives
$$
 C(E,\epsilon)^{-1} x^\epsilon\le e^{u-u_*}
 \le C(E,\epsilon)x^{-\epsilon}.
$$
On a shell $d/2\le x\le d\le1$, §1 bounds the integral of $xe$ in space and time by $2E d^\alpha$. The integral of $|u_x|$ there is at most $(2 E d^\alpha\log 2)^{1/2}$. With $\epsilon=\alpha/4$, the shell contribution other than the outer cutoff is bounded by
$$
 C(E) M \min(1,r^2/d^2)\, d^{\alpha/2-\epsilon}.
$$
Indeed $p/x$ is at most $C x\min(1,r^2/d^2)$ on the shell. Summation over $d=1,1/2,1/4,\ldots$ gives the claimed estimate.

If $X\ge f$ throughout $r\le x\le2r$ and $M=\beta f$, the left side is at least $C(E)^{-1} r^{\alpha/8} f$ by the lower bound with $\epsilon=\alpha/8$. This contradicts the estimate for $r=r(E,\beta)>0$ sufficiently small. The sign condition could equivalently be imposed just on the support of the two test functions.

## 5. Returning the test to fixed physical dimensions

Choose $r=r(E,\beta)$ as above and $B=2 C_0(E) r^{-3/2}$. Suppose first that $L\ge B D$. By continuity there is an initial subinterval of duration $T'\le T$ for which
$$
 T'e^{-V(t_0,T')}= B D .
$$
The same $E$ bound holds on this smaller cylinder, by monotonicity of $\gamma$ in the radial variable. Apply §2 there. Throughout the subinterval the radii $rT'\le x\le2rT'$ have $\ell\ge2D$, and $x\le T'$ implies $\ell\le C_0 B D$. Test 2 with $K\ge C_0 B$ therefore gives exactly the impossible bounds in §4.

Consequently $L<B D$, and the axis clock estimate gives $\tau\le K D$ upon enlarging $K$ to at least $B\exp(C[1+E(1+E)])$. All choices depend only on $E,\beta$. The argument needs control of the flux only out to the indicated finite multiple of the physical core radius.

For example, a phase that stays a fixed positive distance from the identity throughout the connected exterior annulus and time interval confines the real flux there to one component of the allowed set. With a fixed test charge each such component is a bounded interval of one sign away from zero. To infer a uniform ratio $\beta$ one must also control any overshoot *inside* the core. A monotone flux profile is one sufficient condition.

## 6. Why a single disk can mislead

With $a\ne0$ remove the scalar bound from test 1. It fails even for a family with $\gamma_\infty\to0$, fixed nonzero total flux and zero initial velocities.

Fix $k,D>0$, let $h\to+\infty$, $b=k e^{-h}$, $R=e^{h/2}$, and $\Lambda=1+b^2x^2$. Up to $x=R$ use the exact shifted Melvin data
$$
 V=\log\Lambda/c,\qquad \varphi=h/a-aV,\qquad
 X=e^h b x^2/\Lambda,\qquad\gamma=2V .
$$
Adding $h/a$ to the scalar and multiplying the Maxwell potential by $e^h$ is an exact symmetry of the classical equations. Here $u=\log\Lambda-h$ and $w=h/a$. The contribution to $c\gamma_\infty$ inside $R$ is $2\log\Lambda(R)=O(e^{-h})$.

On $[R,2R]$ multiply $V$ and $X-kD^2$ by a smooth cutoff from one to zero in $x/R$, retaining $\varphi=h/a-aV$. Compute $\gamma$ by the constraint throughout. The derivatives on this annulus satisfy $|xV_x|=O(e^{-h})$ and $|X_x|=O(R)$, while $e^{2u}=O(e^{-2h})$. Thus the annulus costs $O(e^{-h})$ too. Continue with $V=0$, $X=kD^2$, and taper $\varphi=(h/a)\chi_0(\log(x/(2R))/h^3)$ to zero, with $\chi_0$ a smooth cutoff from one to zero on $[0,1]$ constant near both ends. This last cost is $O_a(1/h)$ by integration in log radius. The conical exterior has fixed total flux $2\pi k D^2/\sqrt c$.

By radial finite speed the solution agrees with the static shifted fields for $0\le t\le R/2$, $x<R/2$. The constraint for $\gamma$ is integrated from the axis and agrees there as well. Axis time is exactly $t$. The disk of fixed proper radius $D$ has $X\to k D^2$ uniformly throughout this interval, with its proper radius differing from its coordinate radius by $o(1)$. Nevertheless $X$ at $x=R/3$ is of order $R^2$ and the exterior must carry compensating flux. At each fixed proper radius the limiting reading grows quadratically with that radius. This locally almost uniform field fails the localization test.

The duration tests apply to the source-free radial equations. They do not control axial instabilities, nonsymmetric finite configurations, extra charged matter or an end with its own quantum degrees of freedom. In particular they do not decide which objects enter the magnetic group of W17.

[Algebraic checks of the balances, adjoint test, exponents and shifted core](checks/radial_lifetime.py)
