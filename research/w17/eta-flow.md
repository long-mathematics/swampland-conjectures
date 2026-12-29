# A persistent phase along a supersymmetric boundary flow

**29 December 2026.** In a strip model with an odd Ramond measurement, the [phase of the wrapped images](torus-phase.md) can obstruct disappearance of a boundary. The theorem uses three estimates. One of them controls the insertion that changes the **width** of the strip. A small signed heat trace alone would give a false result. The argument needs neither a spectral gap in the open channel nor a conformal boundary condition in the infrared.

This is a statement about boundary renormalization in two dimensions. A worldsheet bound on the disk normalization does not supply a real-time lifetime, a spacetime monopole junction or the magnetic group of W17.

## 1. The invariant

Put the boundary of interest at one end of a strip of width $L$ and a fixed probe at the other. Let the open Ramond supercharge $D_L$ be self-adjoint with compact resolvent and $H_L=D_L^2$. Use an **oriented** module, allowing an unpaired odd number of real fermion zero modes. Take an ordinary trace on that module. Its sign convention is part of the measurement. See §4 for a free realization. For $\beta>0$ define
$$
 \begin{aligned}
 Z(L,\beta)&=\operatorname{Tr} e^{-\beta D_L^2},\\
 Y(L,\beta)&=\operatorname{Tr} D_L e^{-\beta D_L^2},\\
 R(L,\beta)&=\operatorname{Tr} (\partial_L D_L)e^{-\beta D_L^2}.
 \end{aligned}
$$
Assume the heat traces converge and that we may differentiate the smoothed spectral sums below locally at positive $L,\beta$. A sufficient formulation uses piecewise differentiable local eigenvalue branches, locally summable Gaussian-weighted derivatives and the diagonal trace formula for $R$. These hypotheses include the passage through a zero of finite multiplicity. Assume there are $u_0,\delta>0$, finite $C$, and a positive function $z(\beta)$ bounded near $\beta=0$, such that
$$
 \begin{array}{rl}
 Z(u_0\beta,\beta)&\le C z(\beta),\\
 |R(L,\beta)|&\le C z(\beta)\beta^{-3/2} e^{-\delta L/\beta}
                                      \quad (L/\beta\ge u_0),\\
 Y(L,\beta)&\longrightarrow0 \text{ as } L\to\infty
                    \text{ locally uniformly for }0<\beta<\infty.
 \end{array}                                                       \tag{1}
$$
The constant can absorb the fixed probe normalization. Only the first two estimates need to be uniform under rescaling the strip.

Use the heat-regularized reduced eta in turns
$$
 \begin{aligned}
 \Xi_\beta(L)&=\tfrac12\dim\ker D_L+
       \tfrac12\sum_{\lambda\ne0}\operatorname{sgn}(\lambda)
                  \operatorname{erfc}(\sqrt{\beta}|\lambda|)\pmod1,\\
 d_{\mathbb T}(s,0)&=\min_{n\in\mathbb Z}|s-n| .
 \end{aligned}                                                       \tag{2}
$$
An eigenvalue contributes the smooth function $(1-\operatorname{erf}(\sqrt\beta\lambda))/2$ modulo one, with the value $1/2$ at zero. Use the absolutely summable representative in (2) before taking the phase. For $v\ge0$, $\operatorname{erfc}(v)\le e^{-v^2}$, so $d_{\mathbb T}(\Xi_\beta(L),0)\le Z(L,\beta)/2$. The convention counts an exact zero even when it persists over an interval.

**Theorem.** The limit $\Theta=\lim_{L\to\infty}\Xi_\beta(L)$ in $\mathbb R/\mathbb Z$ exists, is independent of $\beta$ and satisfies
$$
 \begin{aligned}
 d_{\mathbb T}(\Theta,\Xi_\beta(u\beta))
      &\le \frac{C}{\delta\sqrt\pi}z(\beta)e^{-\delta u}
                                              &&(u\ge u_0),\\
 d_{\mathbb T}(\Theta,0)
      &\le \left(\frac C2+\frac{C e^{-\delta u_0}}{\delta\sqrt\pi}\right)
                   z(\beta)                   &&(\beta>0).         \tag{3}
 \end{aligned}
$$
In particular $\Theta\ne0$ forces a positive lower bound on $z$ **at every scale**. Neither a normalization of $Z$ by the number of states nor an exchange of infrared and ultraviolet limits is used.

**Proof.** Differentiating local lifts of (2) gives
$$
       \partial_L\Xi_\beta(L)=-\sqrt{\beta/\pi}\, R(L,\beta),\qquad
       \partial_\beta\Xi_\beta(L)=-\frac{Y(L,\beta)}{2\sqrt{\pi\beta}}.
$$
Integrate the first identity at fixed $\beta$ from $u\beta$ to infinity. Since $\sqrt\beta\,\beta^{-3/2}dL=d(L/\beta)$ the limit and first bound follow. Integrate the second at fixed $L$ between any two positive $\beta$ values. The third part of (1) makes their difference vanish in the limit. Apply the bound by $Z/2$ at $u_0$ and the triangle inequality for the second line of (3).

## 2. Reading the value in the ultraviolet

Suppose that for fixed $u\ge u_0$ the signed eigenvalues of $\sqrt\beta D_{u\beta}$ approach those of an ultraviolet model as $\beta\downarrow0$, with convergence on finite windows having regular edges and uniformly bounded traces at half the exponent. Then (2) converges in turns. Indeed cut off the Gaussian tail using the half-exponent trace and pass through zero with the continuous circle-valued prescription. Equivalently one can use both heat transforms of [the signed spectral test](five-probe.md#3-a-continuity-test-requiring-no-uniform-gap-at-zero). Since $z$ is bounded near zero, (3) gives
$$
                     \Theta=\lim_{u\to\infty}\Xi_{\rm UV}(u).
$$
The order of evaluation matters. First take an ultraviolet limit at fixed aspect ratio, then increase that ratio. If an infrared scaling limit also exists and $z$ is bounded at large $\beta$, its corresponding phase is the same. Equation (3) still applies if there is no such limit.

For the boundary partition function $z$ in the supersymmetric normalization, the conditions of [Friedan and Konechny, (1.11)–(1.20)](https://arxiv.org/pdf/0810.0611v1) imply $-\partial_\beta\log z\ge0$ and this boundary energy decreases with $\beta$. In that setting (3) with nontrivial phase implies a strictly positive limit for $z$ and zero limiting boundary energy. A positive limiting energy would give exponential decay. The supersymmetry in this inference is the one on the worldsheet strip.

## 3. Which channel has to be gapped

For a conformal boundary the width derivative of the scaled operator $D_L=L^{-1/2}D_1$ gives $R=-Y/(2L)$. Away from a fixed point this substitution is unjustified. For example take $D_L$ with eigenvalues $(j+d(L))/\sqrt L$, $j\in\mathbb Z$ and $d(L)=1/4+\sin(\log L)/8$. Poisson summation as in §4 gives exponential decay of $Y$ at fixed $\beta$, and the first estimate of (1) holds with constant $z$. But
$$
             R=-Y/(2L)+d'(L) Z/\sqrt L .
$$
As $Z\sim\sqrt{\pi L/\beta}$, the last term violates the second estimate on sequences with large $|\cos(\log L)|$. The phase approaches $1/2-d(L)$ modulo one with vanishing error and has no large-width limit. Such a prescribed variation of a Wilson value with $L$ differs from changing only the bulk width at fixed physical boundary dynamics.

In an open and closed string application the first trace should use the ordinary thermal channel. For the **signed** traces the relevant gap would instead be in closed Ramond–Ramond propagation. In the free island a common chiral Ramond weight $h$ above the ground $1/4$ differs from it by at least $1/5$ by right momentum quantization and integral right excitations. At the ground one needs vanishing right momentum, forcing the untwisted sector. The left Ramond ground then has no invariant spinor. Thus the compact bulk has a strict RR gap. One must prove that the signed insertion propagates in that sector with sufficient control of its normalization. A bound for an ordinary NS amplitude is insufficient. The width condition in (1) has exactly the dimension of a local supercurrent inserted in the bulk.

## 4. Free oriented towers

For a linear mixed Ramond sector with one real internal zero mode use one irreducible, ungraded Clifford choice. The zero-mode generator with square one acts as the sign times oscillator fermion parity. For each allowed momentum let
$$
    \sqrt L D_L=\mu\,(-1)^{F_{\rm osc}}+D_{\rm osc},
       \qquad \mu=\nu(j+d),\quad \nu>0 .
$$
Take $D_{\rm osc}$ odd and self-adjoint with square the nonnegative supersymmetric oscillator level and unique even vacuum. The trace with a $D_{\rm osc}$ insertion vanishes by parity. Each positive level pairs by $D_{\rm osc}$, so the parity trace of the oscillator heat operator is one. Thus only the oriented tower $\nu(j+d)/\sqrt L$ contributes to (2). The opposite Clifford choice reverses its sign. With three real internal zero modes the two-dimensional irreducible Clifford action gives a traceless matrix on each momentum, with a kernel of even dimension at zero momentum. It gives zero in turns. This is an explicit free model of the insertion. There is no odd trace on a trivially doubled sum of opposite choices obtained by taking the ordinary trace of the supercharge.

For one tower put $v=L/(\beta\nu^2)$. Differentiate (2) in $d$ using a continuous real lift. Poisson summation gives
$$
 -\frac1{\sqrt{\pi v}}\sum_{j\in\mathbb Z}e^{-(j+d)^2/v}
       =-1-2\sum_{k\ge1}e^{-\pi^2 k^2 v}\cos(2\pi k d).
$$
The value at $d=0$ is $1/2$ modulo one. Integration yields
$$
   \Xi_\beta(L)=\tfrac12-d-
       \sum_{k\ge1}\frac{e^{-\pi^2 k^2 v}\sin(2\pi k d)}{\pi k}
           \pmod1 .
$$
The convergence to the large-loop solid angle of [the parent calculation](torus-phase.md#2-a-disk-flux-with-no-normal-zero-mode) is uniform in $d$, including integers. The other oscillator states can contribute to the unsigned trace. Differentiating the absolutely convergent Gaussian series at positive parameters also gives the two signed bounds in (1) for fixed $\nu$ and intercept.

Now choose the orientations and intercepts of the point against the sheet images as in [equations (2)–(5) there](torus-phase.md#3-position-wilson-data-and-signs). There are four rank-one sectors and one rank-three sector. The free ultraviolet answer is $4/5$ of a turn, of distance $1/5$ from zero. This supplies a nontrivial initial value for the theorem under the oriented-module identification. For discussions of an unpaired Majorana mode and of odd traces in distinct settings see [Ebisu and Watanabe](https://arxiv.org/abs/2103.01101v2) and [van Ekeren](https://arxiv.org/abs/1111.0682v3). Modular results for twisted chiral modules do not automatically give the required strip with dynamical boundaries.

The [checks](checks/eta_flow.py) verify the derivative identities, explicit towers and the variable-intercept control.
