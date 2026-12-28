# Threshold tests for the transverse quadrupole

**Result for a class of two-body overlaps.** Near a massive two-body threshold in six spacetime dimensions, the mean square transverse radius can grow as the inverse square root of the mass-squared separation from the threshold. The traceless moment entering the [electric lifting test](lightfront.md) stays bounded for regular numerators. The distinction persists right at threshold. With a massless constituent the longitudinal momentum weights can make even the radius finite. A separate divisibility estimate treats a normalizable state embedded in an open channel. We also give a Lipschitz example at the borderline of the massive estimate.

These are statements about integral kernels. In particular we do not assume that a resonance above threshold is a normalizable eigenstate or that an interacting string form factor consists only of such kernels.

## 1. The observable

Let $0<x<1$, $p\in\mathbb R^4$ and $w=x(1-x)$. Take a matrix wavefunction $\psi(x,p)$, with columns indexed by external spin states. Use Lebesgue measure $dx\,d^4p$, absorbing constant normalization factors. For one two-body channel take the overlap
$$
 A(q)=\int\left[
    x\psi(x,p+(1-x)q)^\dagger+
    (1-x)\psi(x,p-xq)^\dagger\right]\psi(x,p)\,dx\,d^4p .             \tag{1}
$$
For the four-dimensional field-theory setting motivating the weights and shifts see [Brodsky and de Téramond, (3.9) and Appendix C](https://arxiv.org/pdf/0804.0452v3#page=6). We analyze (1) directly with **four transverse** momenta. Constituent moments or extra vertices have to be included separately.

For a real transverse unit vector $e$, write $\partial_e=e\cdot\nabla_p$. The degree-two coefficient of the even part of $A(te)$ is
$$
           -\frac12\int w\,(\partial_e\psi)^\dagger\partial_e\psi .    \tag{2}
$$
Indeed each symmetrized translated overlap differs from its zero-transfer value by minus half the squared translation difference. The weight is $x(1-x)^2+(1-x)x^2=w$. Formula (2) follows by difference quotients whenever the weighted derivative is square integrable. For the traceless test take the difference of the two expressions for $e=e_1$ and $e=e_2$. On the 11 entry in the vector basis of the preceding calculation this extracts $h$. The unknown isotropic coefficient cancels. We can take the difference **before** dividing by $t^2$, including when neither individual coefficient exists.

Use the invariant two-body denominator with external mass $M$ and nonnegative constituent masses $a,b$, $T=a+b>0$. Write $\delta=T^2-M^2$, $x_0=a/T$ and
$$
 \begin{aligned}
 L&=w\left(\frac{p^2+a^2}{x}+\frac{p^2+b^2}{1-x}-M^2\right)\\
  &=p^2+T^2(x-x_0)^2+w\delta,\qquad
 \psi=\sqrt{w}\,N(x,p)/L .                                            \tag{3}
 \end{aligned}
$$
The $\sqrt w$ is part of our numerator convention. A different convention changes the regularity tests. Use common units, for example string units at weak coupling. Keep $M,T$ in a compact subinterval of $(0,\infty)$. Bounds below are uniform with the indicated constants fixed. Localize to a bounded momentum region by a smooth transverse radial cutoff. Assume uniformly finite wavefunction and weighted derivative norms on the omitted regular region, with a buffer for small translations. The localization can be implemented with a partition on the integration variable and cutoffs identically one near its support.

## 2. A closed massive channel, including equality

Suppose $\delta\ge0$ and both masses stay bounded away from zero. Set $r^2=p^2+T^2(x-x_0)^2$ near the minimum. Then $L\gtrsim r^2+\delta$ there. Assume a decomposition, for some $0<\alpha\le1$, into a transverse radial part $S$, an odd part $P$ under $p\mapsto-p$, and an even remainder $E$,
$$
 \begin{array}{c|cc}
 N=S+P+E & \text{size} & \text{transverse gradient size}\\ \hline
 S & O(1) & O(1/r)\\
 P & O(r) & O(1)\\
 E & O(r^{1+\alpha}) & O(r^\alpha).
 \end{array}                                                         \tag{4}
$$
For example uniform transverse $C^{1,\alpha}$ regularity at fixed $x$ suffices. Take $S=N(x,0)$, $P$ the odd part and subtract $S$ from the even part. We also allow a less regular radial scalar or matrix term. Require the indicated gradients as weak derivatives, with no interior jump contributions.

All three wavefunctions are locally square integrable, since the worst is $O(r^{-2})$ in five variables. Their transverse derivatives are bounded respectively by
$$
                     O(r^{-3}),\quad O(r^{-2}),\quad O(r^{-2+\alpha}).
$$
The first estimate alone permits a divergent radius. In the difference of the two direction tests, the $S,S$ term vanishes by rotation of $p$, exactly at each $t$. The even-odd cross terms vanish by parity after symmetrization. The odd square and even remainder square have ordinary square-integrable derivatives. For the cross term $S,E$ take conjugate exponents $u,v$ with
$$
                  \frac5{3+\alpha}<u<\frac53,\qquad v=\frac u{u-1}.
$$
Then the two derivative bounds belong respectively to $L^u$ and $L^v$, since $(2-\alpha)v<5$. Difference quotients converge in those spaces by integration of the translated gradients. Translation by a multiple of $q$ depending only on $x$ is isometric and strongly continuous there. Hölder's inequality now gives a **uniformly bounded traceless moment** through $\delta=0$. The proof only uses convergence of the remaining difference, so it does not require a second Taylor expansion of the radial contribution.

For comparison, if $S$ has uniformly bounded gradient then at $\delta>0$ its derivative is $O((r^2+\delta)^{-3/2})$ near the minimum. The squared norm is at most of order $\delta^{-1/2}$. This order is attained for a nonzero constant numerator near the minimum by integrating on $r\asymp\sqrt\delta$ over angles with $|p|\gtrsim r$. There is no need for a comparison between $\delta$ and the distance from the **supersymmetry** bound in the traceless estimate.

## 3. A massless constituent

Take $a=0$ and $\delta\ge0$, so $x_0=0$ and $w\le x\le r/T$. Now even a nonradial numerator satisfying $|N|\le C$, $|\nabla_p N|\le C/r$ suffices for the full second moment. In fact
$$
        \sqrt w\,|\nabla_p\psi|\lesssim w r^{-3}\lesssim r^{-2}.
$$
This is square integrable in the five-dimensional half ball. The case $b=0$ follows by exchanging constituents. At $\delta=0$ and constant numerator, omitting the outer weight $w$ instead gives a logarithmically divergent integral. A singular numerator at a light-front endpoint, for instance from a polarization choice, must be tested with its actual weights. This estimate does not remove such singularities by assumption about gauge invariance.

## 4. A real eigenstate in an open channel

For $M>T$, complete the square in (3):
$$
 L=|u|^2-\rho^2,\qquad
 u=(p,M(x-x_*)),\quad
 x_*=\frac{M^2+a^2-b^2}{2M^2},\quad
 \rho^2=\frac{(M^2-T^2)(M^2-(a-b)^2)}{4M^2}.
$$
The whole sphere $|u|=\rho$ lies in $0\le x\le1$. Indeed $0<x_*<1$ and $M^2x_*^2-\rho^2=a^2$, $M^2(1-x_*)^2-\rho^2=b^2$.

Suppose $\psi$ is square integrable and $N$ uniformly $C^2$ up to that sphere and in a common surrounding ball intersected with the strip. Consider $\rho$ small enough that the sphere is inside the ball. Then $N$ must vanish on the sphere. At each point with $w>0$, failure would give a nonintegrable squared simple pole on an open patch. Continuity covers the possible points on the strip boundary. With $s=|u|>0$ and $\omega=u/s$ we have
$$
 \frac N L=\frac1{s+\rho}\int_0^1
       \omega\cdot\nabla N((\rho+t(s-\rho))\omega)\,dt .              \tag{5}
$$
The intervening segment stays in the strip and the ball. Differentiating radially costs at most a constant times $(s+\rho)^{-2}+(s+\rho)^{-1}$, and a unit angular derivative costs $O((s+\rho)^{-1})$ before division by $s$. Thus the transverse gradient is $O(s^{-2})$ uniformly and the weighted radius is bounded as the open threshold closes. This result uses normalizability. It gives no bound on a resonance wavefunction obtained by imposing outgoing boundary conditions.

## 5. Borderline angular dependence

Here is an obstruction to weakening (4) to only a Lipschitz condition. Work at the closed massive threshold and take near the origin
$$
 N=1+\eta(p_1^2-p_2^2)/r,\qquad \eta\ne0\text{ real}.
$$
This is Lipschitz. Use a smooth radial cutoff away from zero. In (2), after the directional subtraction, the two cross terms between $r^{-2}$ and $(p_1^2-p_2^2)r^{-3}$ have spherical average before the factor $-1/2$
$$
  2\eta\,r^{-5}
  \left\langle -4(\omega_1^2+\omega_2^2)
                       +6(\omega_1^2-\omega_2^2)^2\right\rangle_{S^4}
      =-\frac{64\eta}{35} r^{-5}
$$
apart from the factor $w^2$, which tends to $w(x_0)^2>0$. The square of the anisotropic term is integrable. Thus the subtracted integral has a nonzero logarithm. This is also a logarithm of the actual symmetrized difference quotient. On $r>2|t|$ replacing the two difference quotients by gradients in their cross term costs $O(|t|r^{-6})$, giving a bounded integrated error. On $r\le2|t|$ rescale all five variables by $|t|$. Each translated singularity of degree $-2$ or $-1$ is locally square integrable, uniformly under these bounded shifts depending on $x$. Cauchy–Schwarz gives a bounded rescaled contribution, since the two degrees together with the two quotients sum to $-5$. No cancellation of the logarithm comes from this ball.

If one requires a smooth family for $\delta>0$, replace $r$ in the numerator by $\sqrt{r^2+\delta}$. The Lipschitz bounds remain uniform, and the logarithm now comes from $\sqrt\delta\ll r\ll1$, with an $O(\delta r^{-7})$ error in the product of gradients for $r>\sqrt\delta$. The smaller ball contributes $O(1)$ by scaling. A direction-dependent numerator of this kind is an example for the overlap estimate, without a claim of a complete supersymmetric vertex.

## 6. Implication and remaining gap

The [exact checks](checks/continuum.py) reproduce the kinematics, the sharp radial divergence for a model integral, the borderline logarithm with an independent angular integration, and the directional finite difference for an explicit two-body example.

For a finite collection of these regular channels plus uniformly bounded residual traceless terms, the string-unit coefficient $h_{\rm str}$ stays bounded. The same holds under a summable uniform bound for infinitely many channels with justified interchange of the limits. In these circumstances [equation (6)](lightfront.md#5-consequences-in-string-units) excludes a real long branch with $\Delta\to0$ at weak coupling. Even a fixed inverse power bound on the coefficient excludes a gap flat to all perturbative orders. These deductions require the on-shell matching of the **difference** to the graviton coefficient, including in the presence of a nonanalytic radial term.

The overlap model leaves several dynamical possibilities open. An isolated free pole could dissolve into a continuum. Vertices or higher sectors could violate the uniform estimates or produce a subtraction with a large traceless coefficient. The existence and spectrum of the necessary one-particle states in the order-five island remain to be decided.
