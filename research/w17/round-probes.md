# A sharp wrapped-probe threshold independent of the round constraint

Use a regular static spherical electric [one-dilaton exterior with an arbitrary round cut](round-cuts.md), at $0<\alpha<1$. Compare its bulk-plus-boundary action to a chemical potential, with no extra nonvanishing weight at the cut. A mirror copy with opposite charge allows balanced probe insertions. The statement concerns the sign of the local particle test on a fixed background. It does not require that every such background be a stationary point for one particular constraint.

Let $\mathcal A=I_{\rm half}/(\beta Q\Phi_e)$, and take a worldline of positive charge $q$ with $m_q(\phi)=\mu q\Phi_e e^{-a\phi/2}$. Its cost per $\beta q\Phi_e$ including chemical work is $V(u)-\Phi/\Phi_e$, where

$$
 V(u)=\frac{H'(0)}{\lambda}+\frac{\mu}{H(u)}
 -\frac{H'(u)}{\lambda H(u)},\qquad
 \mathcal A=\frac{H'(0)}{\lambda}
 +\frac{pF_0(L)}{\alpha\lambda}
 -\frac{H'(L)}{\lambda H(L)} .
$$

These follow from [the flux variation](thermal-probe.md#1-a-balanced-pair-of-probes) and [the two boundary terms](round-cuts.md#1-an-identity-for-every-cut). The derivatives can have either sign here.

**Theorem.** Write $s=\sqrt\alpha$ and $\rho=s/(1+s)$. Then

$$
 \boxed{\quad \min_{0\le u\le L}V(u)<\mathcal A
 \quad\text{for all cuts if}\quad
 \mu\le\mu_*=\sqrt{1+\rho^{-2}\cot^2(\pi\rho)}.\quad}
$$

The threshold is sharp over this class of cuts. In particular, at any $\Phi/\Phi_e>\mathcal A$, a probe with $1<\mu\le\mu_*$ has a negative wrapped action somewhere. At $D=6$ and $a^2=2/d$ one finds $\mu_*\simeq1.02935$. The tighter class with a prescribed Einstein-frame volume and pure tension gives [a slightly higher threshold](thermal-probe.md#2-sharp-threshold-for-the-sign-test).

## 1. A trigonometric inequality

Put $b_*=\rho^{-1}\cot(\pi\rho)>0$ and $t_*=\arctan b_*$, so $\mu_*=\sec t_*$. For $0\le\omega<\theta<\pi$ define

$$
B(\omega,\theta)=s^{-1}\cot(s(\theta-\omega))-\cot\theta .
$$

For fixed $\omega$ its minimum is

$$
B_{\min}(\omega)=\rho^{-1}\cot(\rho(\pi-\omega)),\qquad
\theta_{\min}=\frac{\pi+s\omega}{1+s}.
$$

Indeed the $\theta$ derivative is $\csc^2\theta-\csc^2(s(\theta-\omega))$. The angles are ordered, and equality of the sines occurs only when they sum to $\pi$. Both endpoint limits of $B$ are infinite, with the $\omega=0,\theta\to0$ case using $s<1$. In particular $B_{\min}(\omega)>b_*$ when $\omega>0$.

Two auxiliary functions give the endpoint estimates.

* On $0<t<\pi/2$, $F(t)=\sin t\,\cot(st)/s$ decreases strictly. Its logarithmic derivative is $\cot t-s/(\sin(st)\cos(st))<0$. Moreover $F(t_*)=\cos t_*+B(0,t_*)\sin t_*\ge\mu_*$. Thus $\mu_*<1/\alpha$.
* On $0<t<\pi$, $G(t)=\cos t+B_{\min}(t)\sin t$ increases strictly. Its derivative is $\cot v\,(\cos t/\rho+\sin t\cot v)$ for $v=\rho(\pi-t)$. For $t>\pi/2$ use the strict decrease of $x\cot x$ on $(0,\pi/2)$ to get $\rho\cot v>\cot(\pi-t)$. Also $G(t_*)>\mu_*$.

## 2. Oscillating branch

It suffices to prove the strict inequality at $\mu=\mu_*$. If $k<0$, write

$$
H(u)=\frac{\sin t}{\sin\omega},\quad t=\omega+\sqrt{-k}\,u,\quad
\sin\omega=\frac{\sqrt{-k}}{\lambda},\qquad
0<\omega\le t\le\theta=\omega+\sqrt{-k}\,L<\pi .
$$

Take the initial angle with $\lambda\cos\omega=H'(0)$. Using $Y\ge\alpha \xi$ and the increase of $w$ in [the cut identity](round-cuts.md#1-an-identity-for-every-cut), we have

$$
 V=\cos\omega+\sin\omega\,\frac{\mu_*-\cos t}{\sin t},\qquad
 \mathcal A\ge \cos\omega+\sin\omega\,B(\omega,\theta).
$$

The lower bound is exact at $J=0$.

* If $t_*$ lies in the interval, evaluate the probe there. The quotient is $b_*<B(\omega,\theta)$.
* If $\theta<t_*$, use the cut. One has $\cos\theta+B(\omega,\theta)\sin\theta>F(\theta)\ge\mu_*$.
* If $\omega>t_*$, use infinity, where $V=\mu_*<G(\omega)\le\mathcal A$.

Strictness allows the probe to be placed at finite distance strictly outside the cut.

## 3. Nonoscillating branches and sharpness

For $k\ge0$ with $H'(0)>0$, $H(L)\ge1+\lambda L$ while $p L F_0(L)=w(Y)\ge1$. Then $V(L)<\mathcal A$ by $\mu_*<1/\alpha$. If $H'(0)<0$, the negative derivative has magnitude at least $\lambda$ throughout, so $\lambda L<1$. By $L\Delta>1-\alpha$ from the cut identity,

$$
\mathcal A=1+\frac{\Delta}{\alpha\lambda}>1/\alpha>\mu_*=V(0).
$$

Finally take $J=0$, $\omega\downarrow0$ and $\theta=\theta_{\min}(\omega)$ in §2. These data give regular exteriors since $\theta<\pi$ and $s(\theta-\omega)<\pi$. For $\mu>\mu_*$ the quotient $(\mu-\cos t)/\sin t$ is at least $\sqrt{\mu^2-1}>b_*$ for all $0<t<\pi$. This strictly exceeds $B_{\min}(\omega)$ for small enough $\omega$. Thus $\min V>\mathcal A$ and one can choose a chemical potential strictly between them in units of $\Phi_e$.

This argument bounds what can be inferred from the probe sign alone. It neither tests the spectrum of a fluctuation operator nor shows that the sum over charges has the required positivity properties.

[Checks of the angular bounds and sharpness family](checks/round_cuts.py)
