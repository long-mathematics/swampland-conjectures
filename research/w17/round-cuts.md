# Minimum action over all spherical dilaton cuts

Use [the one-dilaton conventions](dilaton-neck.md) with $0<\alpha<1$, $D=p+3$, $d=p+1$ and $Q>0$. Consider a single regular static, spherical, asymptotically flat electric exterior ending at an **arbitrary round cut** of positive lapse and radius. Keep the temperature, flux, scalar value at infinity and Einstein-frame volume $\zeta$ of that cut fixed. Include the inner Gibbons–Hawking–York term and use the fixed-electric-flux action. Allow any normal derivatives there.

**Minimum.** The unique minimum on this space of bulk solutions is one half of the empty reflection-symmetric constrained solution. The minimum increases strictly with $\zeta$. Stationary positive-mass shells with the specified exponential scalar coupling raise the action at matched boundary data, regardless of their charge-to-mass ratios. This extends the [heavy-shell comparison](thermal-probe.md#5-a-strict-comparison-at-fixed-boundary-charge).

**Resolution.** Even without fixing $\zeta$, approaching the extremal exponent at a relative error tending to zero forces a quantitative curvature bound somewhere in the exterior. A change of round constraint alone cannot remove the fixed-charge resolution problem.

The minimum is over real metric and scalar solutions of the bulk equations with imaginary electric field. The result makes no assertion about arbitrary off-shell Euclidean metrics or a full integration contour.

## 1. An identity for every cut

Use inward harmonic distance $u\in[0,L]$, $L=u_n$. Keep the constants $J,k,C$ from the first integrals. Put

$$
\xi=k L^2,\quad \nu=JL,\quad Y=p^2 C L^2=\alpha\xi+\nu^2/(1-\alpha),
\quad s(t)=\frac{\sinh\sqrt t}{\sqrt t},\quad
c_0(t)=\cosh\sqrt t,\quad w(t)=c_0(t)/s(t).
$$

We have $\xi>-\pi^2$ and $Y>-\alpha\pi^2$. With $B=H(L)>0$ and $r=\lambda L s(\xi)$,

$$
B=c_0(\xi)+L H'(0)s(\xi),\qquad r^2=1+B^2-2B c_0(\xi).
$$

Define the length-to-power-$p$ excess $\Delta$ by

$$
\Delta=\frac{8\pi Gp}{d\Omega}\left(\frac{I_{\rm half}}{\beta}-E_e(Q)\right).
$$

Use the end terms of [the Hamiltonian calculation](dilaton-neck.md#6-a-sharp-scale-for-the-action-error) before imposing any junction condition. The linear $J$ terms cancel, giving

$$
\Delta=pF_0(L)+\alpha\left(H'(0)-\frac{H'(L)}B-\lambda\right).
$$

Here $p L F_0(L)=w(Y)$ and $L H'(L)/B=w(\xi)-1/(B s(\xi))$. Thus

$$
\boxed{\quad
L\Delta=w(Y)-\alpha w(\xi)
+\frac{\alpha}{s(\xi)}
\left(B+B^{-1}-c_0(\xi)-r\right).\quad}
$$

The last bracket is positive. Its first three terms sum to a positive number since $2c_0(\xi)\le B+B^{-1}$, and the difference of the squares is

$$
(B+B^{-1}-c_0(\xi))^2-r^2=1+(B^{-1}-c_0(\xi))^2.
$$

On $t>-\pi^2$, the function $w$ is increasing and strictly concave, by

$$
w(t)=1+2\sum_{m\ge1}\frac{t}{t+\pi^2m^2}.
$$

It follows that $L\Delta>1-\alpha$. More quantitatively there is $c_\alpha>0$ with

$$
\boxed{\quad\Delta\ge c_\alpha\left(L^{-1}+\sqrt{|k|}+|J|\right).\quad}
$$

Indeed let $R_*^2=\alpha\max(\xi,0)+\nu^2/(1-\alpha)$. For $R_*$ large, $w(Y)\ge\sqrt{R_*^2-\alpha\pi^2}$, while $\alpha w(\xi)\le\alpha+\sqrt\alpha R_*$. For bounded $R_*$ use the constant lower bound and $\xi>-\pi^2$. These bounds use neither a scalar reflection condition nor the sign of $H'$.

## 2. Attainment and uniqueness of the minimum

A sequence of bounded action has $L$ bounded below and $J,k$ bounded. There is also a uniform upper bound on $L$ at fixed $\lambda,\beta,\zeta>0$. Indeed $f_n^p=1/(p L s(Y))$ and $U_n=-\alpha\log B-\nu$ give

$$
\left(\frac{\zeta}{\Omega\beta}\right)^p
=\frac{B^\alpha e^\nu}{(p L s(Y))^d}.
$$

Use $B\le (1+\lambda L+\sqrt{\max(\xi,0)}) e^{\sqrt{\max(\xi,0)}}$ from the explicit solution, and $s(Y)\ge c\,e^{R_*}/(1+R_*)$ for a positive constant depending only on $\alpha$. The latter follows from $R_*^2-\alpha\pi^2\le Y\le R_*^2$. Cauchy–Schwarz gives $\alpha\sqrt{\max(\xi,0)}+\nu\le R_*$. Therefore

$$
\left(\frac{\zeta}{\Omega\beta}\right)^p
\le C_{d,\alpha}\frac{(1+\lambda L)^\alpha}{L^d}.
$$

The exponential $e^{-(d-1)R_*}$ absorbs the polynomial factors. The right side vanishes at infinity.

Now $f_n^p$ stays bounded above and away from zero, so the volume identity does the same for $B$. A subsequential limit of $L,J,H'(0)$ gives a regular solution. In particular $H$ cannot acquire an interior zero, since at a zero $H'^2=\lambda^2>0$ and the limit is nonnegative. Nor can $\xi$ reach $-\pi^2$, since that would give $B=-1$. Thus a minimum exists.

The three boundary values $U_n,\log R_n,\phi_n$ are smooth local coordinates on this solution space. To see surjectivity of the local change of coordinates, use $f_n,B,\nu$ instead. In

$$
\frac{\lambda}{p f_n^p}
=\frac{s(Y)}{s(\xi)}\sqrt{1+B^2-2B c_0(\xi)}
$$

the right side has strictly negative $\xi$ derivative at fixed $B,\nu$, by the [product argument](dilaton-neck.md#3-no-asymmetric-branch-at-equal-temperatures). Thus recover $\xi$, then $L,J,H'(0)$ smoothly, including at $H'(0)=0$.

At fixed $\zeta$ the scalar value and one trace-free change of the boundary metric are independent variations. By the scalar and gravitational boundary terms, stationarity sets $\partial_\nu\phi=0$ and $K^\tau{}_\tau=K^\theta{}_\theta$, where $\nu$ here denotes the outward normal. More explicitly the metric variation pairs with $K^i{}_j-K\delta^i_j$. Its trace term vanishes for $\delta U_n+d\,\delta\log R_n=0$. Fixed flux removes the electric boundary variation. These are precisely the two matching conditions of the [unique empty solution](dilaton-neck.md#5-uniqueness-at-fixed-constraint-volume). By attainment it is the unique global minimum. Its derivative with respect to $\log\zeta$ in units $\beta E_e(Q)$ is $p h z/\alpha>0$ by [the tension formula](thermal-probe.md#4-a-branch-that-lowers-the-grand-action).

## 3. Removing stationary dust

Consider finitely many stationary round dust shells in the exterior, with rest masses $m_i(\phi)=m_{i,0}e^{-a\phi/2}>0$, continuously matched fields and whatever charges the matching equations allow. Allow charges of either sign and neutral masses. Keep $\lambda>0$ normalized by the **outer** flux. No assumption that the shells are heavy relative to the electric extremal mass will be used.

By [the shell jumps](thermal-probe.md#3-exactly-stationary-matter), $C,J,k$ are constant through the layers. Across a shell moving inward, $H'$ drops by the positive amount $(p\kappa/\alpha)m_{i,0}$, $\kappa=8\pi G/(d\Omega)$. Write $H_a$ for the actual solution. Continue the outermost vacuum data to the cut, with the same $f,J$, calling the continuation $H_v$. It stays positive. Indeed

$$
W=H_v'H_a-H_v H_a'
$$

is zero initially, constant between shells and jumps upwards at each shell as long as $H_v>0$. The ratio $H_v/H_a$ is then nondecreasing, ruling out a first zero. At the cut, for any nonempty stack,

$$
 H_v>H_a,\qquad H_v'/H_v>H_a'/H_a .
$$

This gives $\zeta_v>\zeta_a$ by the volume identity. The ADM term is unchanged. At the inner sphere the action contains $pF_0(L)-P$ in the scaled units of §1, with $P=\alpha H'/H+J$. The full fixed-flux action, including the static dust in the constraints, therefore obeys

$$
I_a>I_v\ \ge I_{\rm min}(\zeta_v)>I_{\rm min}(\zeta_a).
$$

For two ends the comparison applies separately. No reflection condition on the dust is needed. This reasoning only requires the specified pressureless jumps, positive $H_a$ and a regular base. It also works for a continuous positive mass distribution obeying the same equations in measure form in the open exterior, by $dW=H_v\,dM$ for the nonnegative measure of drops of $H_a'$. This last extension is conditional on those equations and finite boundary data.

The empty minimizer and the dusty solution need not have the same local thermal circumference. A cutoff imposed on a quantity other than $\zeta$ requires a new comparison.

## 4. Curvature inside an arbitrarily cut exterior

Return to an empty exterior. Take a sequence with $\Delta/\lambda\to0$. By §1, $|k|=O(\Delta^2)$, $|J|=O(\Delta)$ and $L\ge c_\alpha/\Delta$. For a fixed sufficiently small $\epsilon>0$ choose $u_*=\epsilon/\Delta$ strictly inside. Then $H'(0)=+\sqrt{\lambda^2+k}$ eventually. Otherwise the explicit solution at $u_*$ would be negative since $\lambda u_*\to\infty$ and $|k|u_*^2=O(\epsilon^2)$.

For $\widehat g=e^{-2\phi/(da)}g$, let $\widehat N$ be the lapse, $\widehat R$ the local radius and $\widehat\nu$ the outward unit normal. Direct substitution gives

$$
\widehat R^p=f^p e^{Ju/(1-\alpha)},\quad
\widehat N=H^{-d\alpha/p}\exp\left[\left(-1+\frac{2}{d a^2}\right)Ju\right],
\quad
\widehat R\partial_{\widehat\nu}=-f^{-p}\partial_u .
$$

At $u_*$ one has

$$
 f^p=\frac{1+O(\epsilon^2)}{p u_*},\quad
 p u_* F_0=1+O(\epsilon^2),\quad
 u_* H'/H=1+O(\epsilon^2)+o(1),\quad |Ju_*|=O(\epsilon).
$$

In particular $\widehat R^p\asymp\Delta$ there, with constants allowed to depend on $\epsilon$. The normal derivatives satisfy

$$
 \partial_{\widehat\nu}\widehat R=1+O(\epsilon),\qquad
 \widehat R\partial_{\widehat\nu}\log\widehat N
 =d\alpha+O(\epsilon)+o(1).
$$

The sectional curvature of a plane spanned by the thermal direction and a sphere tangent is the negative product of the two logarithmic derivatives. Thus for some constant $c>0$ depending only on $d,a$,

$$
\sup_{\rm exterior}|\widehat K_{\tau\theta}|\ge c\,\Delta^{-2/p}
$$

for all sufficiently small relative excesses. The point is away from the cut. At $a^2=2/d$ this is a string-frame curvature. In particular, with fixed $G$ and a fixed string scale, a sequence trying to distinguish an $O(1/Q)$ energy difference by the classical exponent alone would encounter divergent curvature regardless of the round junction prescription. This does not address contributions from nonclassical regions or cancellations between different sectors.

[Algebra and numerical comparisons](checks/round_cuts.py)
