# A magnetostatic cylinder of two massive fields with integer winding

**29 December 2026.** We replace the circulating dust in [the gravitational control](dust-cylinder.md) by regular charged waves. Use the four-dimensional Einstein–Maxwell equations with two independent complex Klein–Gordon fields of the same fixed mass $\mu>0$ and opposite nonzero charges $\pm q$. There is no scalar self-interaction. Put $e=q/\mu>0$.

**Result.** For every integer $k\ge1$, each sufficiently small positive $\eta$ occurs as
$$
                          \eta=\frac{q\Phi}{2\pi}
$$
on a regular static cylindrical metric with purely magnetic field of flux $\Phi$, smooth fields of azimuthal numbers $\pm k$, and exponentially decaying matter and field strength. The matter has time-dependent phases with time-independent stress and current. The two angular momentum densities of the waves cancel and the azimuthal electric currents add. There is no magnetic source. Changing both winding signs reverses the flux.

We use the counter-rotating ansatz of [Jaramillo and Núñez, (2)–(4), (9)–(10)](https://arxiv.org/pdf/2209.07549v2) in cylindrical symmetry, with the electromagnetic conventions below. Compare [Brihaye and Delsate](https://arxiv.org/pdf/1306.4011v2) for gravitating cylinders with a self-interacting scalar. The input for our existence argument is the planar bound state of [Stubbe and Vuffray, Theorem 1.1](https://arxiv.org/pdf/0812.2152v1). We include the matching at infinity since the lapse logarithm is unbounded for each small positive value of the parameter. Ordinary small perturbation on a fixed compact radial interval would not suffice.

This is a result for classical fields at integer winding. There is no assumption that every theory satisfying a sublattice bound contains these two scalars or an exact quantum state following their classical solution.

## 1. Radial equations

Use $G=c=\hbar=1$, the [Maxwell convention](dust-cylinder.md#1-equations) with energy $B^2/(8\pi)$, $D_\pm=\nabla\mp iq A$ and matter Lagrangian $-\tfrac12\sum_\pm(|D_\pm\Psi_\pm|^2+\mu^2|\Psi_\pm|^2)$. In physical radius $r$ take
$$
\begin{aligned}
 ds^2&=-e^{2U}dt^2+dr^2+e^{2V}dz^2+C^2d\phi^2,\\
 \Psi_\pm&=F(r)\exp(-i\omega t\pm ik\phi),\qquad
 A=A_\phi(r)d\phi,\qquad B=\partial_r A_\phi/C .
\end{aligned}
$$
The total azimuthal current in the orthonormal frame is $2q(k-q A_\phi)F^2/C$. The mixed trace-reversed matter stresses in time, axial and angular directions are
$$
          (\mu^2-2\omega^2e^{-2U})F^2,\quad
          \mu^2 F^2,\quad \big(\mu^2+2(k-qA_\phi)^2/C^2\big)F^2 .
$$
Indeed the two copies contribute the sum of their real derivative products and half the summed mass term times the metric in trace reversal. The radial Einstein constraint follows from the other equations and regularity as in the dust calculation.

Choose the axis normalization $U(0)=V(0)=0$. With $\delta>0$ small write
$$
 \begin{gathered}
   \omega^2=\mu^2(1+\delta),\qquad x=\mu\sqrt\delta\,r,\qquad
   U=\delta u/2,\quad V=\delta v/2,\quad \zeta=U+V,\\
   F=\delta f/\sqrt{16\pi},\qquad c=\mu\sqrt\delta\, C,\qquad W=ce^\zeta,
   \qquad q A_\phi=\delta p,\qquad B=\mu^2\delta^2 b/q,\\
   E=(1+\delta)e^{-\delta u},\quad h=(k-\delta p)/c,\qquad
   L_\delta(u)=(1-E)/\delta,\quad L_0(u)=u-1 .
 \end{gathered}
$$
Here $c$ from now on is a metric coefficient. Primes denote $x$ derivatives. The equations become
$$
\begin{aligned}
 (W u')' &= W\left[(2E-1)f^2+2\delta^2 b^2/e^2\right],\\
 (W v')' &= W\left[-f^2+2\delta^2 b^2/e^2\right],\\
 W'' &= W\left[\tfrac\delta2(2E-3-2\delta h^2)f^2+\delta^3 b^2/e^2\right],\\
 p'&=cb,\qquad (e^\zeta b)'=-\tfrac{e^2}2 e^\zeta h f^2,\\
 f''+(W'/W)f'&=(h^2+L_\delta(u)) f.                                 \tag{1}
\end{aligned}
$$
The first two equations follow from the time and axial Ricci components. The third follows by adding the logarithmic slope equations, including the azimuthal component. In particular the magnetic terms have opposite sign in the azimuthal equation and the time equation. The fourth line enforces Maxwell and the fifth is the radial wave equation. Regular data have
$$
  W(0)=0,\quad W'(0)=1,\quad u(0)=v(0)=u'(0)=v'(0)=p(0)=0,\qquad
                x^{-k}f(0^+)=a,\quad b(0)=d ,
$$
where $x^{-k}f(0^+)$ denotes the limit of $x^{-k}f(x)$. The free numbers $a>0,d$ are shooting parameters.

## 2. The axis and the limiting solution

There is a regular solution depending continuously on the shooting parameters and $\delta$ on every fixed interval reached by the limiting regular solution, for parameters sufficiently close. Here is an axis argument. Set
$$
  D=W',\quad P=W/x,\quad A=W u',\quad D_v=Wv',\quad
                  y=f/x^k,\quad z_1=x y'.
$$
Together with $u,v,p,b$ these variables solve $xY'=\mathcal F(x,Y)$ analytic near the prescribed values $P=D=1$, $y=a$, $b=d$ and all other entries zero. For example $xP'=D-P$, $x u'=A/P$, $x v'=D_v/P$, and
$$
 x z_1'=-(2k-1+D/P)z_1+
 \left(\frac{(k-\delta p)^2e^{2\zeta}}{P^2}-k(k-1)-kD/P
                                      +x^2L_\delta(u)\right)y .
$$
The factor $x^{2k}$ in $f^2$ makes the Maxwell equation regular for $k\ge1$. The linearization at $x=0$ has eigenvalues $-1,-2k,0$ with repetitions. Indeed the rows for $D,A,D_v,p$ vanish there, $P$ contributes $-1$, and the $y,z_1$ block is triangular with the displayed diagonal $0,-2k$. The $u,v,b$ rows involve only the integrals $A,D_v$ at linear order there.

For completeness, after subtracting the initial constants let $J$ denote that linearization. The operator $x\partial_x-J$ on analytic functions vanishing at zero has inverse $g\mapsto\int_0^1 t^{-J}g(tx)\,dt/t$. It is bounded in the supremum norm divided by $|x|$ on a small complex disk, since the zero eigenvalue gives at most powers of $\log t$ and the other eigenvalues are negative. The nonlinear remainder has derivative in the unknown of size $O(|x|+|Y-Y(0)|)$. Thus contraction on a sufficiently small disk gives the local analytic solution, also with parameter dependence. The equations are even in $x$ in these variables, so the regular fields have the parity required for smooth Cartesian data. In particular $p=O(x^2)$ and the winding factor is regular at $x=0$. Ordinary continuous dependence gives the fixed-interval assertion.

At $\delta=0$ we have $W=x$, $v=-u$. The equations for the limiting $y,u$ are precisely [Stubbe and Vuffray, (1.12)–(1.13)](https://arxiv.org/pdf/0812.2152v1) for $d_{\rm space}=2,m=k$,
$$
       y''+\frac{2k+1}{x}y'=(u-1)y,\qquad
                    u''+\frac1x u'=x^{2k}y^2 .
$$
Take their positive decaying solution at $a=a_*$. Then $u$ increases to infinity since $x u'$ is increasing and strictly positive. The decreasing-to-zero boundary condition on $y$ yields decay faster than any fixed exponential, by comparison with $C e^{-\lambda x}$ after $u-1>\lambda^2$. Thus $f_*=x^k y$ and its derivative have the same decay by the equation, $x u'\to A_*>0$ finite and $u=O(1+\log(1+x))$. Maxwell at zero parameter gives
$$
 b_*(x)=\frac{e^2 k}{2}\int_x^\infty f_*^2(t)\frac{dt}{t},
 \quad d_*=b_*(0),\qquad
 p_*(\infty)=\int_0^\infty x b_*(x)\,dx
                        =\frac{e^2 k}{4}\int_0^\infty x f_*^2\,dx>0.  \tag{2}
$$
We next construct a decaying exterior for the perturbed system, using only continuity down to the zero parameter.

## 3. Decaying exterior with prescribed boundary values

Choose a large fixed $R$ with $u_*(R)>16$ and $R\ge2$. Give the exterior the boundary values
$$
             u,v,A=Wu',D_v=Wv',W,W',p,f\quad\text{at }R,             \tag{3}
$$
near those of §2. Leave $f'(R)$ and $b(R)$ to be determined by decay. Shrink the boundary neighborhoods so $u_R>15$, $A_R$ stays in a compact subinterval of $(0,\infty)$, $D_{v,R}$ in one of $(-\infty,0)$, $W_R/R,W'_R$ close to one, $|u_R|+|v_R|\le C\log R$, $|p_R|\le C$, and $0<f_R\le R^{-30}$. This last condition is possible after increasing $R$ by the limiting decay. The constants below can depend on $k,e$ and the bounded limiting data. Take $\delta\ge0$ sufficiently small **after** fixing $R$.

We show that the exterior gives continuous outputs $f'(R),b(R),p(\infty)$ in these inputs. Use the variable $t=x-R$ in estimates and write $J(x)=1+\log(x/R)$. Use a ball of continuous trial functions $f$ with
$$
                  \sup_{x\ge R}e^t |f(x)|\le\epsilon=R^{-30}.
$$
We first solve the other equations for each trial and then solve the scalar equation as an output. Details of bounds are included to control the large logarithmic region.

### 3.1. Metric and Maxwell for prescribed scalar

For trial values of $A,D_v,W',p$ use the sum of their supremum norms for differences. Center a small fixed ball at their four boundary constants. Recover
$$
 \begin{aligned}
 W&=W_R+\int_R^x W',\quad
 u=u_R+\int_R^x A/W,\quad v=v_R+\int_R^x D_v/W,\\
 b(x)&=\tfrac{e^2}2 e^{-\zeta(x)}
                   \int_x^\infty e^{\zeta(y)} h(y) f(y)^2\,dy .
 \end{aligned}                                                       \tag{4}
$$
All indefinite integrals here and below use the corresponding dummy radial argument. Output new $A,D_v,W',p$ by integrating their respective derivatives from (1) forward from (3) with these coefficients. In the ball one has
$$
 \tfrac12 x\le W\le 2x,\quad
 u\ge u_R,\quad |u|+|v|\le C(\log R+J),\quad
 e^{\pm\zeta}\le 2(x/R)^{1/8},\quad 0<E\le2,\quad |h|\le Cx^{-7/8}.
$$
For the exponential bound take $\delta$ small enough in the estimate on $u,v$. If $D_*$ is the sum norm of the difference of two input quadruples at fixed (3), then
$$
   |\Delta W|/x\le D_*,\qquad
   |\Delta u|+|\Delta v|\le C J D_*,\qquad
   |\Delta h|\le Cx^{-7/8}J D_* .
$$
Here $\Delta$ denotes a difference, not a Laplacian. If $F_*$ denotes the weighted norm of a difference of trial scalars, (4) gives
$$
 \begin{aligned}
 |b|&\le C\epsilon^2(1+x)^2e^{-2t},\\
 |\Delta b|&\le C(1+x)^2e^{-2t}
                              (\epsilon^2 D_*+\epsilon F_*).
 \end{aligned}
$$
For example each differentiated factor $e^{\pm\zeta}$ costs at most $C J D_*$ relative to its displayed bound, and the integral of a fixed polynomial times $e^{-2(y-R)}$ over $y\ge x$ has the same bound times a constant. These bounds are deliberately loose.

The four output integrands are then bounded in sum by $C(1+x)^8 e^{-2t}\epsilon^2$ with differences bounded by
$$
                  C(1+x)^8e^{-2t}(\epsilon^2D_*+\epsilon F_*).
$$
This follows directly from $W=O(x)$, $c=We^{-\zeta}$, the two powers of $b$ at most, and $J\le1+x$. Thus the output changes the four constants by at most $C R^8\epsilon^2$, and is a contraction in $D_*$. At the fixed point
$$
            D_*\le C R^8\epsilon F_* .                              \tag{5}
$$
In particular $p$ has a finite limit. No power series truncation of the exponentials in $\zeta$ or $u$ is made.
### 3.2. Scalar output and continuity

With those coefficients solve
$$
  g''+\Theta g'=\mathcal V g,\quad \Theta=W'/W,\quad
  \mathcal V=h^2+L_\delta(u),\qquad g(R)=f_R,\quad g(\infty)=0 .
$$
In the neighborhood above, $0<\Theta\le C/x$ and
$10\le\mathcal V\le C(\log R+J)$. Indeed $L_\delta$ is increasing with derivative $E$, $L_\delta(15)\to14$, and $E\le2$ for positive $u$. Solve on finite intervals with zero right endpoint and exhaust the half-line. The maximum principle and comparison with $f_R e^{-2t}$ give a unique limit with
$$
  0<g(x)\le f_R e^{-2t},\qquad
            W(x)g'(x)=-\int_x^\infty W(y)\mathcal V(y) g(y)\,dy .
$$
For the exhaustion, local derivative bounds follow from a mean value point on a unit interval and integration of $(Wg')'$. The integral identity in the limit uses $\int^\infty dx/W=\infty$, ruling out a nonzero limiting $Wg'$. In particular $|g'|\le C(1+x)^2 f_R e^{-2t}$.

For two sets of coefficients from §3.1 at fixed data and $\delta$, the equation for the output difference, using the first operator, has a source bounded by
$$
   |\Delta\Theta|\,|g_2'|+|\Delta\mathcal V|\,|g_2|
                   \le C(1+x)^4 e^{-2t} f_R D_* .
$$
This uses the derivative bound on $L_\delta$ and $|\Delta\Theta|\le C D_*/x$. The difference vanishes at both endpoints. Comparison with $C R^4 f_R D_* e^{-t}$, with a sufficiently large constant, bounds its absolute value. Consequently the map on the scalar ball has Lipschitz constant at most $C R^{12}\epsilon^2$ by (5). This proves existence, positivity and uniqueness there by taking $R$ large. The limiting solution of §2 on this tail belongs to these balls, by its decay and the same comparison.

For continuity, take converging data and parameters including sequences tending to $\delta=0$. The uniform estimates and equations give subsequential convergence on compact intervals, including the derivatives needed at $R$. Formula (4) and the integral for $p(\infty)$ pass to the limit by the uniform integrable bounds. The limit belongs to the balls, solves the same problem at the limiting data, and is unique there. Thus all three outputs are continuous. In particular this argument does not require uniform convergence of $L_\delta(u)$ to $u-1$ over the entire exterior.

## 4. Matching and prescribed flux

Use the interior solution shot from $(a,d,\delta)$ to give (3) and take the three residuals
$$
  \frac{f'_{\rm in}(R)}{f_R}-\frac{g'_{\rm out}(R)}{f_R},\qquad
      b_{\rm in}(R)-b_{\rm out}(R),\qquad
                             \delta p(\infty)-\eta .                \tag{6}
$$
At zero parameter the first is independent of $d$ and strictly increasing through zero at $a_*$. To see this, keep $a$ close enough that the interior scalars are positive up to $R$ off the axis. For $a_2>a_1$ the identity
$$
   \big[x(f_2'f_1-f_1'f_2)\big]'=x(u_2-u_1)f_1 f_2
$$
and $(x u_j')'=x f_j^2$ imply $f_2>f_1$, $u_2>u_1$, $u_2'>u_1'$ throughout the interior away from zero. Indeed the scalar ratio starts above one, the Wronskian starts at zero, and the ratio is strictly increasing for as long as the inequalities hold. In particular the inner logarithmic derivative is strictly increasing. For the two exteriors, if the second logarithmic derivative at $R$ were at least the first, the same argument starting at $R$ would give an increasing, strictly positive Wronskian beyond $R$. Decay forces that Wronskian to tend to zero. Thus the outer logarithmic derivative is strictly decreasing. No differentiability in the shooting data is needed.
At zero parameter the second residual is affine in $d$ with slope one at fixed $a$, since $p$ drops out of $h$. Take small endpoints on either side of $d_*$ and then small endpoints on either side of $a_*$, retaining opposite signs for the second residual along the two $d$ faces. The first has opposite signs on the $a$ faces. By continuity these strict signs persist throughout a sufficiently short interval of nonnegative $\delta$. We can also arrange
$$
       P_*/2<p(\infty)<2P_*,\qquad P_*=p_*(\infty)>0
$$
in the whole box. Now use $\eta/(2P_*)\le\delta\le2\eta/P_*$ for the last coordinate. For sufficiently small $\eta>0$ the third residual has strict opposite signs on the corresponding faces. The three continuous residuals have a common zero, by applying Brouwer's theorem to subtraction of the residual vector followed by coordinate projection to the box. Strict signs rule out a boundary fixed point.

All equations now match and the solution is smooth. We have $k-\delta p>0$ by the uniform bounds. Integrating Maxwell from infinity through the interior gives $b>0$, hence $p'>0$ off the axis and $q\Phi=2\pi\delta p(\infty)$. This proves the result.

## 5. Geometry and uniform estimates

The estimates yield, up to errors bounded by a polynomial times $e^{-x}$,
$$
 W=\ell x+w,\qquad Wu'=A_\infty>0,\quad Wv'=D_{v,\infty}<0,\qquad
       \ell>0 .
$$
Here $\ell$ is close to one and $A_\infty,-D_{v,\infty}$ stay bounded above and away from zero. This follows on the exterior from the balls and integrability above. On compact intervals the regular solutions stay close to the limiting ones. In particular $W'$ is uniformly close to one for small parameters, by (1) and the uniform integrals. Up to constant factors the metric functions $e^U,e^V,c$ approach powers of $x+w/\ell$ with exponents
$$
 p_t=\frac{\delta A_\infty}{2\ell},\quad
 p_z=\frac{\delta D_{v,\infty}}{2\ell},\quad
 p_\phi=1-p_t-p_z,\qquad
                       p_t p_z+(p_t+p_z)p_\phi=0 .                 \tag{7}
$$
The last identity follows by multiplying the radial Einstein constraint by $x^2$ and taking the limit. The constraint itself holds because its residual obeys $(W^2 G_{\rm res})'=0$ by stress conservation with the other trace-reversed equations imposed, in the notation where $G_{\rm res}$ is the residual of the radial Einstein tensor equation and the other three trace-reversed residuals vanish.
In detail the mixed residuals are $G_{\rm res}$ radially and $-G_{\rm res}$ otherwise, giving $G_{\rm res}'+2(W'/W)G_{\rm res}=0$ by the contracted Bianchi identity. Boundedness at zero gives the claim. Equations (7) imply $p_t+p_z\asymp\delta^2>0$, $0<p_\phi<1$, $p_t>0>p_z$ and $p_t<p_\phi$.

Here are further bounds useful for finite initial data. Uniformly in small parameters,
$$
 |xU'|+|xV'|\le C\delta,\qquad
 \frac{x c'}c=1+O(\delta),\quad
                 \frac{c'}c+V'>0\qquad (x>0).
$$
For the middle estimate use $W'=1+O(\delta)$ and $W/x=1+O(\delta)$ by (1). We also claim
$$
  \zeta'>0,\qquad 0<c'<1,\qquad
 -\frac{c''}c=\zeta'\frac{c'}c+
                 \frac{\delta}2(1+2\delta h^2)f^2+\delta^3 b^2/e^2>0
                                                          \quad(x>0). \tag{8}
$$
First $u'>0$ because $2E-1>0$ on the fixed interior for small enough $\delta$, and $A$ stays positive on the exterior. So $E$ decreases from above one to zero. We have
$$
        (W\zeta')'=\delta(E-1)W f^2+2\delta^3 W b^2/e^2 .
$$
Before the crossing of one this is positive. From the crossing onwards $W\zeta'$ is bounded below by $\ell(p_t+p_z)-2\delta^3\int_0^\infty W b^2\,dx/e^2$, which is positive by the uniform bounds. This gives (8) by the azimuthal Einstein equation. In fact $W\zeta'\gtrsim\delta^2$ for $x\ge R$, since $u_R>15$ implies the crossing precedes $R$. Thus $-c''/c\gtrsim\delta^2/x^2$ there. Also $V'<0$ there, even though it can have the opposite sign near zero.

Finally, $|f|+|f'|+|hf|+|b|\le C e^{-x/2}$ with a constant independent of small positive $\delta$. This follows from regularity on $[0,R]$ (using $k\ge1$), (4) and the scalar bounds on the exterior. The optical metric is complete by (7). These estimates allow long domains of dependence, subject to solving the finite exterior constraints.
The [checks](checks/wave_cylinder.py) cover the current normalization and radial constraint propagation, the planar limit, a family of flux integrals and the comparison identities. They do not replace the existence argument.
