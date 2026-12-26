# Referee report on the critical slope and torus species bounds

I checked the mathematics of `towers.md` independently, with $k=d-2>0$. The two main arguments work in their stated models. This AI review neither certifies a quantum-gravity conjecture nor establishes priority by an exhaustive search.

| Item | Conclusion |
|---|---|
| C05, C06, C10, C22 | The critical pointwise implication holds under the finite polyhedral mass bound. The proof gives a stronger estimate off the equality directions. |
| C07, C08 | The integrated flat FLRW inequality follows directly from Einstein's equations. Its hypotheses on radial progress matter. |
| D03, D04, D07, D16 | The shortest momentum calculation and radial exponents hold throughout the ordered expanding chart, with a fixed marking. |
| E03–E06 | The Gaussian bounds hold, including for nonprimitive momentum and changes of minimizing branch. The main second-moment inequality follows directly from Regev and Stephens-Davidowitz. |
| D14 | The full size-and-shape space calculation works branchwise. A known two-torus case overlaps exactly. |

## 1. The endpoint argument

**Minor clarification.** Specify $M>0$, $m>0$ and a positive definite field metric. The slope set is definable if the neighborhood extensions are definable. Even for an arbitrary extension one can avoid any issue on thin regions. Stratify the region into finitely many definable $C^1$ submanifolds and bound the norm of the differential restricted to each tangent space. This gives a definable superset of the points passing the ambient slope test. The curve argument works on each stratum with that restricted differential, so it also controls every original point. The mass plays no part in the definable choice.

Let $r=|x|$ and $g=h-ar\ge0$. The argument actually shows that, on the same slope sublevel set, **for each $\varepsilon>0$** there is $c_\varepsilon>0$ with

$$
V\ge c_\varepsilon e^{-2ar-\varepsilon g},\qquad
\frac{V}{m^2}\ge \frac{c_\varepsilon}{M^2}e^{(2-\varepsilon)g}.
$$

This recovers the draft at $\varepsilon=2$ and gives divergence of the ratio if $g\to\infty$. To prove it, apply definable choice to a hypothetical sequence with $V\exp(2ar+\varepsilon g)\to0$. One gets a definable $C^1$ tail with the same property, by choosing points below each positive threshold. Bounded coordinates have finite variation on a tail by monotonicity. If $x$ is bounded, finite length and the bounded slope already contradict the supposed limit.

Otherwise $r\to\infty$ and $x/r\to u$. The increasing parameter $t=x\cdot u$ has a $C^1$ inverse eventually. Write $x=tu+y$ with $y\perp u$ and $y=o(t)$. Each $y_i'$ has an extended limit and sublinearity forces zero. Also $\int|y'|\le C_0+C_1|y(t)|$ by eventual coordinate monotonicity. For any $\eta>0$, bound the integral of $|y'|^2$ on a tail by the tail supremum of $|y'|$ times this variation bound. Adding the finite $z$ contribution gives $L(t)\le t+\eta |y(t)|+O_\eta(1)$. The integrable slope correction contributes a bounded amount since $r\ge t$ and $|x'|$ is bounded. Hence

$$
-\log V\le 2at+2a\eta |y|+O_\eta(1).
$$

If $h(u)>a$, then $g$ grows linearly in $t$ and absorbs the sublinear error. At contact $h(u)=a$, the unit transverse tangent directions form a compact set. Polyhedrality ensures that for each feasible $w$, $u+s w$ remains feasible for small $s>0$. The maximum over the active linear forms at $u$ applied to $w$ must be strictly positive by $h(u+s w)\ge a\sqrt{1+s^2}$. Its positive minimum gives $h(x)\ge at+\gamma|y|$ using convexity and $x/t\in K$. If there are no such directions, $y=0$. Otherwise $r-t=|y|^2/(r+t)=o(|y|)$ where $y\ne0$, giving $g\ge\gamma |y|/2$ on a tail. Take $2a\eta<\varepsilon\gamma/2$. This contradicts the chosen curve and proves the quantitative form.

The two sharpness tests in the draft check out. The one-dimensional logarithmic loss has derivative excess $1/x$. For the radial example evaluated at $y=\sqrt{x}$, the two partial derivatives of $f$ are $1-3/(16x)$ and $1/(2\sqrt x)$. Their squared norm is $1-1/(8x)+9/(256x^2)$ and $f-r=(\log x)/16-1/2+o(1)$. The ratio tends to zero. This also explains why the stronger estimate above cannot generally use $\varepsilon=0$, even with a finite envelope. On the cone $x\ge y\ge0$ set $h=a(x+y)$ and retain the same potential on $x>1$. Along the same curve $V e^{2ar}\to0$.

In flat expanding scalar-only FLRW, $L=\sqrt{k}\int\sqrt{\epsilon}\,dN$ and $\log H=\log H_0-\int\epsilon\,dN$. Substitution gives exactly the proposed inequality. A one-sided upper bound on $L-r$ suffices for the first conclusion. A fixed acceleration margin gives a term growing at least linearly in $L$, so $L-r=o(L)$ suffices for the second. These statements require no gradient-flow assumption and do not establish stabilization or a higher-dimensional vacuum.

## 2. Gaussian count and the prior second-moment theorem

For $D=e^{-S/k}A^{-T}\mathbb Z^n/\Lambda$, write $B=2\pi\mathbb E_D[vv^T]$ and $T=\operatorname{tr}B$, with Gaussian weight $e^{-\pi |v|^2}$. At fixed $\Lambda$ a strain $H$ changes the normalized momenta by $-(H+\operatorname{tr}(H)I/k)v$. Allowing $\Lambda$ to vary adds $-d\log\Lambda[H]v$. The implicit equation has logarithmic derivative $k+T>0$ in $\Lambda$. Therefore

$$
(k+T)d\log\Lambda[H]=-\operatorname{tr}(BH)-T\operatorname{tr}(H)/k.
$$

For the strain metric this gives $Z=B/(k+T)$ and $\zeta_q=uu^T$. Differentiating the Poisson identity with the full covolume factor gives $B+B_{D^*}=I$. In fact $0<B<I$ for a full lattice at finite scale since both second moments are positive definite. The squared gradient bound follows by $\operatorname{tr}(B^2)\le T\le n$. The sign and denominator of the deficit are

$$
\frac1k-\langle\zeta_q,Z\rangle=\frac{1-u^TBu}{k+T}.
$$

**Required priority credit.** [Regev and Stephens-Davidowitz, Corollary 3.2](https://arxiv.org/pdf/1502.04796#page=5) proves that the shifted discrete Gaussian covariance dominates the centered covariance in positive-semidefinite order. On each coset of $\mathbb Z\rho u$ in $D$ the transverse factor is constant and the longitudinal distribution is a translate of a one-dimensional discrete Gaussian. Its raw second moment is at least its covariance, which is at least $b(\rho)/(2\pi)$. This proves $u^TBu\ge b(\rho)$ after averaging, including the nonprimitive case. Their [Proposition 4.3](https://arxiv.org/pdf/1502.04796#page=8) and the Hessian identity (7) also imply the full sublattice version by differentiating at zero. The draft's alternative proof by [Jacobi's triple product](https://dlmf.nist.gov/20.5.E9) works because each normalized factor is positive and nonincreasing in $\rho$ and the limit is differentiable by the theta series. There is no separate novelty claim for the moment inequality.

**Sublattice form.** For any sublattice $P\subset D$, let $B_P$ be its normalized second-moment matrix in the same ambient Euclidean space. Conditional covariance on each coset dominates $B_P/(2\pi)$ by the same result on the span of $P$. Total covariance then gives $B_D\succeq B_P$. Thus for any momentum direction $u$,

$$
0\le \frac1k-\langle\zeta_q,Z\rangle
\le \frac{1-u^T B_P u}{k+\operatorname{tr} B_P}.
$$

Taking $P=\mathbb Z\rho u$ recovers E06. Extra known light modes can reduce the bound. One-dimensional Poisson duality gives $1-b(\rho)=b(1/\rho)\sim4\pi\rho^{-2}e^{-\pi/\rho^2}$. The coefficient concerns the numerator. Divide by $k+1$ for the leading coefficient of the full upper bound. The normalized shortest vector tends to zero whenever the shortest mass does at fixed dimension by the stated packing argument.

**Optimality in every fixed dimension.** Given $\rho>0$, take $D=\rho\mathbb Ze_1\oplus R\mathbb Z^{n-1}$ and let $R\to\infty$. Then $u^TBu=b(\rho)$ and $T=b(\rho)+(n-1)b(R)\to b(\rho)$ for $u=e_1$. Every such scaled lattice is compatible with the cutoff. For a positive-determinant basis matrix $P$ of $D$ choose $\Lambda=\Theta(D)^{-1/k}$, $S=-k\log(\Lambda^n\det P)/(k+n)$, and $A=(e^{S/k}\Lambda P)^{-T}$. These satisfy both defining equations. Thus the proposed error is the supremum at each $\rho$ for every $n$. At $n=1$ it is attained. At $n>1$ the strictly positive transverse trace makes it strict at finite scale. This construction uses unrestricted tori and need not stay inside the expanding chamber.

For a nonzero positive finite mixing measure with compact support bounded away from zero and infinity, differentiating gives the claimed matrix average with normalized weights proportional to the corresponding theta masses. This argument uses a fixed measure independent of moduli and cutoff. It does not cover a running prescription.

As a numerical cross-check, on 40 sheared two-tori at $k=3$ the central differences of $\log\Lambda$ agreed with the analytic strain derivative to within $6.3\cdot10^{-10}$ and the largest entrywise duality residual was below $9\cdot10^{-16}$. No upper-bound violation occurred for $(1,0),(0,1),(1,1),(2,0)$. The check used NumPy default seed 2026, diagonal log radii uniform in $[-0.8,0.8]$, upper shear uniform in $[-1,1]$, a symmetrized normal strain, step $10^{-5}$ and coordinate truncation at 18. This is a diagnostic only.

## 3. Two tests of the counting convention

The hard threshold is comparable in value by the ball-covering argument. More explicitly, if $cN(1)\le\Theta\le C N(1)$ at each trial scale, then $c^{1/k}\Lambda\le\lambda\le C^{1/k}\Lambda$ for $0<c\le1\le C$. This uses growth at least as fast as the $k$th power and right continuity of the hard count at jumps.

The derivatives can be completely different. On a circle let $m>0$ be the primitive mass and $\lambda_j=(2j+1)^{-1/k}$. For

$$
\lambda_j/(j+1)<m<\lambda_j/j
$$

there are exactly $2j+1$ states including zero at $\lambda_j$. At every smaller scale the count is no larger and the threshold product is strictly less than one. Thus the hard scale is locally constant in the modulus throughout this interval. Its gradient vanishes even along interior choices with $m/\lambda_j\to0$. This specifies a derivative failure away from ties and jumps for that convention.

Even a smooth change of convention can change the sign. Removing the zero mode replaces the Gaussian moment on a primitive circle by $\tilde b=b\Theta/(\Theta-1)$ for $\Theta=\Theta(\rho\mathbb Z)$. Since $\Theta\sim1/\rho$ and $1-b$ is exponentially small, $\tilde b=1+\rho+o(\rho)$, so the finite deficit is negative. The asymptotic limit still holds on the circle. Neither observation decides which prescription is physically justified.

## 4. Chamber and Laplacian

For $A=\operatorname{diag}(e^{x_i})U$, $A^{-T}=\operatorname{diag}(e^{-x_i})U^{-T}$. The first nonzero coordinate is unchanged by the lower unitriangular factor. With $x_1\le\cdots\le x_n$, the last unit vector attains the minimum. The symmetric part of $A'A^{-1}$ has the stated bounded shear contribution. At fixed $U$, affine straight radial motion is a symmetric-strain geodesic on the marked space. Claims comparing $r$ with path length concern this chart and its marking. No identification of $r$ with the global quotient distance is automatic.

The inequalities $r^2\le S h$ and $S\le h/(1/n+1/k)$ give the indicated lower exponent. Poisson duality gives $1=Y^{k+n}\Theta(YA\mathbb Z^n)$ for $Y=e^{S/k}\Lambda$. The lower singular-value bound then forces $Y$ bounded below and $Y\le1$. The stated species exponent is a quotient $(-\log\Lambda)/r$, not necessarily a limiting derivative along an arbitrary bent path.

At $u=e_1$ the second strain derivative of $\log m_q$ equals $2\sum_{j>1}H_{1j}^2$. In an orthonormal strain frame the trace is $n-1$ from the $n-1$ mixed off-diagonal elements. Since $|\nabla\log m_q|^2=1+1/k$, the branchwise eigenvalue is $n+1/k$. For $n=2$, $d=9$ this gives $15/7$, precisely the sum of $1$ and $8/7$ in [Aoufia et al., equations (3.16)–(3.17)](https://arxiv.org/abs/2607.20603). Minima at crossings need no classical Laplace equation. [Ying](https://arxiv.org/abs/2612.20445) deals with running warped towers on a different full moduli space.

## 5. Priority assessment

* [Álvarez-García et al., equation (1.1)](https://arxiv.org/abs/2611.10116) poses the simultaneous positive-energy, shallow-gradient and hierarchy question and studies particular constructions. [No Asymptotic Acceleration without Higher-Dimensional de Sitter Vacua, §2.2](https://arxiv.org/pdf/2306.17213#page=7) already compares Hubble and KK exponents for a decompactifying radion with an exponential potential. [Lanza et al.](https://arxiv.org/abs/2206.00697) use tameness for general paths and explicitly distinguish it from the existence of a light tower. [Taxonomy of Potentials, around (155)–(156)](https://arxiv.org/abs/2609.03001) studies a dominant potential term in relation to principal towers. I found no identical proof of the critical uniform implication on disconnected slope sets for an arbitrary fixed definable positive potential under the stated polyhedral envelope. Those additional hypotheses are substantive.
* [Castellano, Ruiz and Valenzuela](https://arxiv.org/abs/2311.01501), [Calderón-Infante et al.](https://arxiv.org/abs/2306.16450) and [Etheredge et al.](https://arxiv.org/abs/2405.20332) already contain the asymptotic tower–species pattern, species rates and torus taxonomy. [Baines et al.](https://arxiv.org/pdf/2508.18401#page=35) analyze boundary geodesics and the role of off-diagonal moduli. The potential contribution in E06 is an explicit finite-scale error for one smooth count on all tori, with arbitrary varying labels and the sharp one-dimensional function. The core covariance comparison is prior mathematics. [Michinobu](https://arxiv.org/abs/2607.04602) addresses threshold and scheme dependence in gravitational matching, separate from these count definitions.
* Searches included the named papers, arXiv full text and public literature on critical scale separation, tame positive potentials, turning, Gaussian species cutoffs, heat kernels, threshold corrections, torus geometry and discrete Gaussian moments. These checks support precise comparisons and cannot establish absence of an earlier result. No unconditional claim for all string compactifications follows.
