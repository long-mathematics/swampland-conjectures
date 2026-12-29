# Flux recovery and flux loss under radial evolution

Consider the infinite, polarized, cylindrically symmetric model below. Compact perturbations of a dilaton Melvin exterior of nonzero parameter recover its entire disk flux profile, uniformly over disk radii. A conical exterior permits nonzero total flux as well. In that case the flux in each fixed disk goes to zero. Both statements hold for arbitrarily large smooth perturbations in this class. Timelike and null geodesics and causal Lorentz-force trajectories of fixed test charge are complete in both time directions.

[Thorne](https://doi.org/10.1103/PhysRev.139.B244) studied large radial perturbations of the ordinary magnetic universe. Our argument uses a transformation of the radial system and the wave-map estimates quoted precisely below. We include arbitrary dilaton coupling, give quantitative flux bounds and specify the boundary condition on the metric. These results concern classical solutions invariant along the entire axis. Neither exterior is an asymptotically flat end in three spatial dimensions. See [the finite construction](vacuum-signal.md) for the distinction.

## 1. Equations and data

Use the action normalization and Melvin conventions of [Kastor and Traschen, (1)–(5)](https://arxiv.org/pdf/1312.4923v2). Let $a\in\mathbb R$, $c=1+a^2$, and use coordinates $t,x,z,\theta$ with $x\ge0$ and angle of period $2\pi$. Set
$$
 ds^2=e^{2(\gamma-V)}(-dt^2+dx^2)+e^{2V}dz^2+x^2 e^{-2V}d\theta^2,
 \qquad \mathcal A=A\,d\theta,\qquad F=d\mathcal A .
$$
All coefficients and the scalar $\varphi$ depend only on $t,x$. Use
$$
 u=V-a\varphi,\quad w=aV+\varphi,\quad X=\sqrt c\, A,\quad
 V=(u+aw)/c,\qquad \varphi=(w-au)/c .
$$
In the regular axis gauge $X$ vanishes smoothly in $x^2$ at zero, $u,w$ are smooth even fields and $\gamma(t,0)=0$. The areal coordinate $x$ is the product of the lengths of the axial and angular Killing vectors in the chosen normalization. Write $\square_0=\partial_t^2-\partial_x^2-x^{-1}\partial_x$. The field equations reduce to
$$
 \square_0 u=\frac{e^{2u}}{x^2}(X_t^2-X_x^2),\qquad
 \square_0 w=0,\qquad
 \partial_t(e^{2u}X_t/x)=\partial_x(e^{2u}X_x/x),
$$
$$
 c\gamma_x=x\left[u_x^2+u_t^2+w_x^2+w_t^2+
                  \frac{e^{2u}}{x^2}(X_x^2+X_t^2)\right],
 \qquad
 c\gamma_t=2x\left[u_xu_t+w_xw_t+\frac{e^{2u}}{x^2}X_xX_t\right].
$$
For instance $R_{tx}=\gamma_t/x-2V_tV_x$ gives the momentum equation. The two formulas for $\gamma$ agree by the evolution equations. Substituting these formulas and their derivatives in the trace-reversed Einstein equations gives all remaining components. See the [direct contraction](checks/melvin_recovery.py).

For a real parameter $b$ put
$$
 \Lambda=1+b^2x^2,\quad u_M=\log\Lambda,\quad w_M=0,\quad
 X_M=b x^2/\Lambda,\quad \gamma_M=2\log\Lambda/c .
$$
For $b\ne0$ this is Melvin with $B=2b/\sqrt c$ and total flux $\Phi=2\pi/(b\sqrt c)$. Prescribe smooth data on $t=0$ for $u,w,X$ and their velocities with the stated axis regularity. Outside some finite radius require zero velocities and one of the following.
* For $b\ne0$ take exactly $u_M,w_M,X_M$.
* For $b=0$ take $u=w=0$ and any constant $X=X_\infty$. This allows an exterior flat connection with a nontrivial phase.

In both cases $\gamma$ is determined by the constraints. Its exterior constant shift from $\gamma_M$ is essential.

## 2. Removing the exterior field

For $x>0$ put $v=u-\log x$, $Y=e^{-v}$ and $Z=X+iY$. Because $\square_0\log x=0$ off the axis, the first and third equations are the radial wave map to the upper half-plane
$$
 dv^2+e^{2v}dX^2=(dX^2+dY^2)/Y^2 .
$$
Apply its real fractional linear isometry
$$
 Z=\frac{\widehat Z}{1+b\widehat Z},\qquad
 D=|1+b\widehat Z|^2,\qquad
 u=\widehat u+\log D,\qquad w=\widehat w,\qquad
 \gamma=\widehat\gamma+\frac2c\log D .
$$
The last formula follows by writing $u_x=v_x+1/x$ in the constraints. The part quadratic in the target derivatives is invariant. The cross terms contribute $(2/c)\,d\log D$ and $D=1$ at the axis. This is a Harrison transformation in a regular axis gauge. Compare [Kastor and Traschen, §3.5](https://arxiv.org/pdf/1312.4923v2) for a seed with zero gauge potential. The inverse has parameter $-b$. Both directions preserve smooth axis data since $Y=x e^{-u}$ and $X=O(x^2)$. The seed $\widehat Z=ix$, $\widehat w=\widehat\gamma=0$ gives the displayed Melvin solution.

With the inverse applied, $\widehat u,\widehat w$ vanish outside the initial compact set. There $\widehat X$ is a constant, zero when $b\ne0$. Introduce a second potential
$$
 \omega_t=e^{2\widehat u}\widehat X_x/x,\qquad
 \omega_x=e^{2\widehat u}\widehat X_t/x .
$$
The Maxwell equation gives compatibility. Take $\omega=0$ outside the initial compact set. The initial $\omega$ is even since $\widehat X_t=O(x^2)$ at the axis, and its velocity is smooth and even. The new radial wave map $U=(\widehat u,\omega,\widehat w)$ has target
$$
 h=d\widehat u^2+e^{-2\widehat u}d\omega^2+d\widehat w^2
       \quad\text{on }\mathbb H^2\times\mathbb R.
$$
Indeed $\square_0\widehat u=e^{-2\widehat u}(\omega_x^2-\omega_t^2)$ and
$\partial_t(xe^{-2\widehat u}\omega_t)=\partial_x(xe^{-2\widehat u}\omega_x)$. Conversely reconstruct
$$
 \widehat X(t,x)=\int_0^x r e^{-2\widehat u(t,r)}\omega_t(t,r)\,dr .
$$
Differentiating in time recovers $\widehat X_t$ with no axis term. The exterior constant therefore persists at $x>|t|+R$ for a sufficiently large initial support radius $R$. In particular the total flux of the conical solution does not change. The two energy constraints now read
$$
 c\widehat\gamma_x=x(|U_t|_h^2+|U_x|_h^2),\qquad
 c\widehat\gamma_t=2x\langle U_t,U_x\rangle_h .
$$
Thus the constant shift at large $x$ equals $E/c$, where $E$ is the conserved integral of the first right side. Fixing this shift to zero forces the trivial seed and hence the unperturbed data.

## 3. Quantitative return and escape

Use the radial wave-map theorem of Christodoulou and Tahvildar-Zadeh in the form [Berger, Chruściel and Moncrief, Theorem 5.1, (5.3)–(5.5)](https://arxiv.org/pdf/gr-qc/9404005v2#page=22). The target is complete and simply connected. The frame $\partial_{\widehat u}, e^{\widehat u}\partial_\omega,\partial_{\widehat w}$ has constant bracket coefficients. The sectional curvatures are between $-1$ and zero, so the geodesic sphere comparison holds. The map and its velocity have constant and zero initial tails. There is a unique global smooth radial solution with, for $t\ge0$,
$$
 |U_x-U_t|_h\le\frac{C}{(1+t+x)^{1/2}(1+|t-x|)},\qquad
 |U_x+U_t|_h\le\frac{C}{(1+t+x)^{3/2}},
$$
and bounded second derivatives in the sense of that theorem. We need no higher derivative decay estimate. The constants here and in the following estimates may depend on the smooth data. Use time reversal to get the corresponding conclusions in the past.

First integrate radially to the constant tail on each slice. This gives
$\sup_x d_h(U(t,x),0)\le C\log(2+t)/\sqrt{1+t}$ by the two estimates above. In particular the image lies in a compact subset of the displayed coordinates and the limit on every outgoing null ray is zero. Integrating the second estimate alone on that ray to infinity improves the bound to
$$
 d_h(U(t,x),0)\le C(1+t+x)^{-1/2}.
$$
On bounded target sets one also has bounded ordinary second partials, since the first partials and the target connection are bounded.

Along an outgoing ray the derivative of $\widehat X$ equals $xe^{-2\widehat u}(\omega_x+\omega_t)$. When $x\le t$, integrate from the axis at time $t-x$. The resulting integral of $C r(1+t-x+2r)^{-3/2}$ up to $x$ is at most $C x^2(1+t+x)^{-3/2}$, by scaling $r$ by $x$. When $x>t$, start instead on the initial slice at $x-t$, where $|\widehat X(0,x-t)|$ is bounded and vanishes quadratically at zero. The integral along this ray is at most $C\int_0^x r(1+r)^{-3/2}dr$. Thus for all $t,x\ge0$,
$$
 |\widehat X|\le C x^2(1+t+x)^{-3/2}.
$$

For the conical solution $b=0$ this proves flux loss even inside disks of radii $o(t^{3/4})$, in coordinate or proper distance since $V,\gamma$ are bounded. At large radii beyond the front the full flux remains $2\pi X_\infty/\sqrt c$.

For $b\ne0$, $\widehat Y=x e^{-\widehat u}\asymp x$ and $D\asymp\Lambda$. For the lower bound on $D$ use the imaginary part at large $x$, the axis estimate at small $x$ and the positive imaginary part in between. The fractional linear formula gives
$$
 |Z-Z_M|=\frac{|\widehat Z-ix|}{\sqrt{D\Lambda}}
 \le\frac{C x}{\Lambda\sqrt{1+t+x}},\qquad
 |\log(D/\Lambda)|\le C(1+t+x)^{-1/2}.
$$
Hence $V-V_M,\varphi-\varphi_M$ converge uniformly to zero. The observable flux through an entire disk is $2\pi X/\sqrt c$ in this gauge. We obtain
$$
 \sup_{x\ge0}\left|\frac{2\pi X(t,x)}{\sqrt c}-\Phi\frac{b^2x^2}{1+b^2x^2}\right|
       \le C(1+t)^{-1/2}.
$$
Also $|\widehat\gamma|\le E/c$ everywhere and $\widehat\gamma\le C_\epsilon/(1+t)$ in each region $x\le(1-\epsilon)t$, by integrating the squared derivative bounds. Uniform decay of $\widehat\gamma$ all the way to spatial infinity would contradict energy conservation for a nonzero perturbation.

To state the flux result using proper distance let
$$
 \ell(t,x)=\int_0^x e^{\gamma-V}\,dr,\qquad
 \ell_M(x)=\int_0^x\Lambda^{1/c}\,dr .
$$
The two lengths are uniformly comparable. For $t\ge2$, $x\le t/2$ the ratio differs from one by $O(t^{-1/2})$. Since $d\log\ell_M/d\log x\ge1$, the inverse radii at the same length differ by a factor $1+O(t^{-1/2})$ there. The derivative of the Melvin fraction in $\log x$ is at most $1/2$. For $x>t/2$ both inverse radii are comparable to $x$, by global comparability and the same logarithmic derivative estimate. Both Melvin fractions then differ from one by $O(t^{-2})$. This proves the uniform return estimate at fixed proper radii as well. At all times $X=O(x^2)$ near zero and $|bX-1|\le D^{-1/2}$ at infinity. Thus this solution can neither accumulate nonzero flux on arbitrarily small disks nor lose an order-one fraction to arbitrarily large distances, with constants allowed to depend on the perturbation.

## 4. Completeness

Write $B_0=\gamma-V$, with
$$
 e^{2B_0}\asymp e^{2V}\asymp(1+x)^d,
 \qquad d=4/c\ \text{if }b\ne0,\quad d=0\ \text{otherwise}.
$$
The metric extends smoothly across the axis. The slices are Cauchy, since $|dx/dt|\le1$ on causal curves, the axial coordinate speed is bounded and on finite intervals in bounded radius the metric smoothly controls the Cartesian spatial speeds. An inextendible causal curve therefore covers the full time axis.

The preceding estimates give bounded $\gamma_t,V_t$. Indeed $\widehat\gamma_t$ is bounded by $Cx/(1+|t|+x)$, and $(\log D)_t$ is bounded using $|\widehat Z_t|\le C x/\sqrt{1+|t|+x}$ and the lower bound on $D$ when $b\ne0$. At $x\le1$, radial regularity and the second derivative bound give $|\partial_x U|\le Cx$. Thus $\widehat X_t=O(x^2)$, $(\log D)_t=O(x^2)$ and $|\gamma_t|+|A_t|\le Cx^2$. At $x\ge1$ for $b\ne0$ use $Z_t=\widehat Z_t/(1+b\widehat Z)^2$ to get $|A_t|\le C/x$ and $|A|\le C$. For $b=0$ at $x\ge1$ we have $|A|+|A_t|\le C\sqrt x$.

Let a dot denote the derivative in affine parameter for a geodesic, or the parameter of a trajectory with Lagrangian $\tfrac12g(\dot y,\dot y)+qA\dot\theta$. Set
$$
 \mathcal E=e^{2B_0}\dot t,\qquad
 p=e^{2V}\dot z,\qquad l=x^2 e^{-2V}\dot\theta+qA,\qquad
 \kappa=-g(\dot y,\dot y).
$$
Here $p,l,\kappa$ are constant and take $\kappa\ge0$, future orientation. The time equation simplifies to
$$
 \dot{\mathcal E}=\kappa(B_0)_t+
   (\gamma_t-2V_t)p^2 e^{-2V}
  +\gamma_t(l-qA)^2 e^{2V}/x^2-q A_t\dot\theta .
$$
The bounds on $\gamma_t,A_t$ remove the singular powers at zero. At infinity the right side is $O(1+(1+x)^{d-2})$ also for $b=0$. With $J=(1+x)^{1+d}$ we have
$$
 |\dot J|\le C\mathcal E,\qquad |\dot{\mathcal E}|\le C(1+J).
$$
The estimates extend across the axis in the integral sense, using that the coordinate radius is locally Lipschitz there. Gronwall bounds $J,\mathcal E$ on finite parameter intervals. The time and all Cartesian velocities are then bounded on each such interval by causality and regularity. The smooth trajectory equation extends the solution. The same bounds in the opposite direction give completeness both ways.

## 5. What small excess energy controls

The estimates above allow constants depending on the data. There is also a uniform statement depending just on $E$ for the ordinary magnetic universe. For $a=0$ and $E$ small, at **every** time and every proper radius the fractional disk flux differs from the Melvin fraction by at most $C\sqrt E$. For $a\ne0$ the same conclusion with only this energy hypothesis fails even initially.

To prove it let $\eta=\sqrt E$ and $y=x e^{-\widehat u(t,x)}$. For $0<s\le1$,
$$
 |\widehat u(t,sx)-\widehat u(t,x)|\le\eta\sqrt{\log(1/s)} .
$$
This also holds for $\widehat V$. Using the $\widehat X_x$ term in the constraint and Cauchy–Schwarz gives
$$
 \frac{|\widehat X(t,x)|}{y}\le
 \eta\left(\int_0^1 s\,\exp(2\eta\sqrt{\log(1/s)})\,ds\right)^{1/2}.
$$
These bounds require no control on the values at the axis. Thus for $\eta$ small,
$D=(1+b^2y^2)(1+O(\eta))$, and $bX$ is within $O(\eta)$ of $b^2 y^2/(1+b^2 y^2)$. For the latter compare $Z$ with the transform of $iy$ using the fractional linear difference formula. Also
$$
 \ell(t,x)=e^{-a\widehat\varphi(t,x)}\ell_M(y)(1+O(\eta)).
$$
Indeed the integrand is $e^{\widehat\gamma-\widehat V}D^{1/c}$. At $sx$ freeze the seed values $\widehat V,\widehat u$ at $x$ and drop $\widehat\gamma$. The ratio to the resulting weight
$e^{-\widehat V(t,x)}(1+s^2 b^2 y^2)^{1/c}$
is between $\exp(\pm C\eta(1+\sqrt{\log(1/s)}))$ with the lower sign for the lower bound. The integral error is relatively $O(\eta)$ since the normalized increasing weight is bounded above by a constant times its mean, and the exponential error is $O(\eta)$ in $L^1(ds)$. Finally $xe^{-\widehat V}=ye^{-a\widehat\varphi}$. When $a=0$ use the logarithmic derivative bounds of §3 to conclude.

For failure when $a\ne0$, take real $H$ of large magnitude, zero velocities, $\widehat w=\widehat X=0$ and $\widehat u=H$ up to $x_0=e^H/|b|$. Set $\widehat u=H\chi(\log(x/x_0)/|H|^3)$ thereafter with a fixed smooth cutoff one through zero and zero from one onwards. The compact seed has $E=|H|^{-1}\int|\chi'|^2\to0$. Yet exactly half the total flux is inside the disk of proper radius
$$
 e^{H a^2/c}\ell_M(1/|b|).
$$
This tends to infinity or to zero depending on the sign. The seed displacement of the scalar is unbounded. A test using just the coordinate radius would give a misleading failure even at $a=0$, since $x_0$ moves in that case too.

These estimates distinguish the selection of the exterior from stability at fixed exterior. An infinite Melvin exterior already fixes the flux. The argument gives no mechanism forcing that boundary condition for the middle of a finite tube between physical monopoles.
