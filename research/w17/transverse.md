# Negative transverse variations at a smooth magnetic core

The exterior [current test](current.md) is inconclusive at some cone angles. Here is a separate classical test in a restricted model. There is a negative Yang–Mills variation at **any nonintegral flux on the plane**, even with a sign-changing field. On a smoothed cone the sufficient threshold for a first negative direction is the deficit fraction. The variations preserve the exterior holonomy beyond a finite radius and satisfy the linear background divergence constraint exactly. The calculation also shows how a positive energy from other fields in the core could eliminate the obstruction.

## 1. Precisely which quadratic form?

Use transverse coordinates $z=x+iy$ and a product metric with transverse factor $e^{2\sigma}(dx^2+dy^2)$. Take $\sigma$ smooth and $\sigma=(b-1)\log |z|+O(1)$ at infinity with $0<b\leq1$. Let the smooth Cartan field in a root direction have $dA=B\,dx\wedge dy$, with $B$ compactly supported. Orient the root so that

$$
 t=\frac1{2\pi}\int_{\mathbb R^2}B\,dx\,dy>0,\qquad t\notin\mathbb Z .
$$

The integrated flux is a real lift, so it retains information lost in its phase. Use $D_i=\partial_i+iA_i$. Write $W_i$ for the two real orthogonal color variations combined into one complex one-form, and $\psi=W_x+iW_y$, $\chi=W_x-iW_y$. Up to an overall positive normalization the pure Yang–Mills form per unit parallel volume is

$$
 Q(W)=\int e^{-2\sigma}\left(
 |D_xW_y-D_yW_x|^2
 -\frac{B}{2}(|\psi|^2-|\chi|^2)
 \right)dx\,dy . \tag{1}
$$

Indeed in an $SU(2)$ frame the cross term in the Cartan curvature squared is $2B\operatorname{Im}(\bar W_x W_y)$. The charged curvature gives the first square. There is no linear term in this charged variation about a Cartan background. In two dimensions the conformal factor cancels from the divergence equation, leaving

$$
 D_xW_x+D_yW_y=0
 \quad\Longleftrightarrow\quad D_-\psi+D_+\chi=0,\qquad
 D_\pm=D_x\pm iD_y .
$$

On this subspace $|D_xW_y-D_yW_x|^2=|D_-\psi|^2$. Such a compactly supported variation is orthogonal to infinitesimal gauge transformations in the one-form norm.

**Claim.** Suppose either $B\geq0$, or $\Delta\sigma\leq0$ with $\sigma=(b-1)\log|z|+\mathrm{const}$ outside a disk. Then (1) on smooth compactly supported transverse variations has a negative subspace of complex dimension at least

$$
 M=\lfloor t+b\rfloor .
$$

In particular this includes $t=1-b$ for $0<b<1$. For $t<1-b$ it gives no conclusion. The condition on $\Delta\sigma$ is nonnegative Gaussian curvature. The plane takes $b=1$, $\sigma=0$.

This is a statement about (1). An arbitrarily prescribed compact Cartan field need not solve its field equation. A stationary coupled system may have additional terms, constraints and modes. A negative direction for the full constrained energy would obstruct local minimality. Even that would leave unstable or short-lived magnetic readings to consider.

## 2. Negative energy in the interior

Choose $A=*d\phi$, where $\phi$ is the logarithmic potential of $B$ with $\Delta\phi=B$. The remaining exact one-form is removable on the plane. For $M\geq1$ and a polynomial $p$ of degree at most $M-1$, take

$$
 \psi_0=e^{-\phi} p(\bar z),\qquad \chi_0=0.
$$

Since $D_-=2e^{-\phi}\partial_z e^\phi$, both the curl and divergence vanish. These modes follow the Pauli construction in [Exner, Hirokawa and Ogurisu, §2](https://arxiv.org/abs/math-ph/9909011v2). The transverse cutoff in §3 makes both one-form components compactly supported. The interior gain is

$$
 I(p)=\frac12\int B e^{-2(\phi+\sigma)} |p(\bar z)|^2\,dx\,dy .
$$

This is positive for every nonzero polynomial when $B\geq0$. For the other hypothesis put $\Phi=\phi+\sigma$, $V=e^{-\Phi}p(\bar z)$ and $\mathcal D=d+i*d\Phi$, with the last term acting by multiplication. Since $\mathcal D_-V=0$, the identity $\mathcal D_-^\dagger\mathcal D_-=-\mathcal D^2-\Delta\Phi$ gives

$$
 2I(p)=\int |\mathcal D V|^2\,dx\,dy
       +\int (-\Delta\sigma)|V|^2\,dx\,dy .
$$

There is no boundary contribution. With $m=\deg p$, $V=O(r^{m-t-b+1})$, $r=|z|$, and $m\leq t+b-1$. At equality the leading term is constant times $e^{-im\theta}$ in coordinates of period $2\pi$ and the leading connection is $m\,d\theta$, so $\mathcal D V=O(r^{-2})$. In the decaying case derivatives lower the radial power by one. If both integrals vanished, a nonzero parallel $V$ would have constant positive norm, forcing $\Delta\sigma=0$ and $\Delta\Phi=0$ everywhere. This contradicts the flux.

## 3. An exactly transverse cutoff

Outside a sufficiently large disk,

$$
 \phi=t\log r+\operatorname{Re}H(z)
$$

with $H$ holomorphic there and $H(\infty)=0$, by expanding the logarithmic kernel. On this annulus remove $d\operatorname{Im}H$ from the connection, multiplying the charged field by $e^{i\operatorname{Im}H}$. Then $A=t\,d\theta$ and

$$
 \psi_0=r^{-t} e^{-\overline{H(z)}} p(\bar z)
        =\sum_{j\leq m} c_j r^{-d_j} e^{-ij\theta},
 \qquad d_j=t-j\geq1-b .
$$

First consider a single term with coefficient one. Replace its radial profile by $r^{-d}\eta(r)$, $d=d_j$, and add the component $\chi=e^{-i(j+2)\theta}v(r)$. The angular factors in the divergence now agree. Direct differentiation gives

$$
 D_-\psi=e^{-i(j+1)\theta}r^{-d}\eta'(r),\qquad
 (r^{2-d}v)'=-r^{2-2d}\eta'(r).
$$

Thus $v$ can vanish on **both** sides of the transition exactly when the weighted derivative moment $\int r^{2-2d}\eta'(r)\,dr$ is zero. Take a smooth $h$ equal to one below 1 and zero above 2. For a radius $R$ beyond the core put

$$
 q_d=2^{2-2d},\qquad
 \eta_{d,R}(r)=\frac{q_d h(r/R)-h(r/(2R))}{q_d-1}.
$$

The two moments differ by the factor $q_d$ and cancel. Nonintegrality ensures $q_d\ne1$. The cutoff may change sign. Both coefficients stay bounded over the whole sequence $j\leq m$. Integrate the displayed first-order equation with zero inner value. The correction $v$ vanishes off $R\leq r\leq4R$, and the modified pair agrees with the original inside. Return to the initial gauge before gluing.

Write $\lambda_d=d+b-1\geq0$. Since $B=0$ on the transition, the only cost comes from the curl. Up to a fixed constant this is bounded for one mode by

$$
 \int_R^{4R} r^{1-2\lambda_d}|\eta'_{d,R}(r)|^2\,dr
 \leq C R^{-2\lambda_d}.
$$

For clarity on convergence, the Laurent coefficients grow at most exponentially in $-j$ by the Cauchy bound on a fixed larger circle, uniformly for $p$ in the coefficient unit ball. In the formula for $v$ one can integrate from the outer edge, using the zero moment. For large $d$ the integrand has decreasing factor $r^{2-2d}$, giving $|v|\leq C r^{-d}$ on this annulus. Derivatives introduce polynomial factors in $d$ and inverse radius. Taking $R$ larger than the coefficient bound's base gives smooth convergence. Using the uniform upper bound for $e^{-2\sigma}$ on the annulus, angular orthogonality bounds the sum of the costs by $C\sum_j |c_j|^2 R^{-2\lambda_{d_j}}$. This tends uniformly to zero if all exponents are positive.

If one exponent is zero, average $N$ such constructions using nonoverlapping annuli with radii $R,5R,\ldots,5^{N-1}R$. Their curls have disjoint support, so the cost of the average is at most $C'/N$ on the coefficient unit ball. The core values are unchanged. The same averaging also works away from equality. Since $I$ is positive definite on a finite-dimensional space, one common finite cutoff makes the form negative definite on all $M$ dimensions. This proves the claim.

## 4. Magnitude and limits of the test

For an explicit scale check use the piecewise $C^1$ unit core with $\phi=t(r^2-1)/2$, $\sigma=(b-1)(r^2-1)/2$ inside, and $t\log r,(b-1)\log r$ outside. The distributional Laplacians have no circle measure since the first derivatives agree. Use $p=1$, $t=1/7$, and $b=1$ or $6/7$. In units of $2\pi$ the gain is

$$
 t\int_0^1 r e^{(t+b-1)(1-r^2)}\,dr\ \geq\ 1/14.
$$

Use the piecewise linear $h$ with slope $-1$ on $[1,2]$ as a limit of smooth cutoffs. With $q=2^{12/7}>3$ and $\lambda=t+b-1$ the cost in these units is

$$
 R^{-2\lambda}\frac{q^2+2^{-2\lambda}}{(q-1)^2}
 \int_1^2 s^{1-2\lambda}\,ds
 \ \leq\ \frac{15}{4}R^{-2\lambda}.
$$

For $b=1$, $R=2^{21}$ suffices. At $b=6/7$ use the average of 64 shells. Both leave a strict margin of at least $23/1792$ before smoothing. The linear cutoff can be approximated in the derivative norm and its moment is enforced anew by the same dilation formula. The core profiles can be smoothed near the join with bounded second derivatives and the same exterior. The strict sign persists by convergence of the displayed integrals. These deliberately large radii illustrate why a finite tube could elude the infinite one-form test.

For a sharp control, add a term
$\int m^2(x)(|W_x|^2+|W_y|^2)\,dx\,dy$ to (1), and assume $B\geq0$, $M\geq1$. In the model $m^2=\kappa e^{-2\sigma}B$, any $0\leq\kappa<1$ leaves negative directions, since the gain is multiplied by $1-\kappa$ and the annuli cost the same. For $\kappa\geq1$ the **whole** form is nonnegative by inspection. This is a comparison of quadratic forms. A mass profile need not occur in the microscopic theory.

In particular, a gauge boson massless far from a tube need not be massless in its core. Even the unbroken gauge connection need not carry the entire holonomy in a single smooth Cartan frame. [Bolognesi, Chatterjee and Konishi, §§2–3](https://arxiv.org/abs/1503.00517v2) exhibit a bifundamental Higgs system with an unbroken diagonal gauge group and a nontrivial transformation around the vortex. Their massless linear combination carries no magnetic flux in the gauge of §2, while (3.9)–(3.12) give the transport in the full group. These are concrete reasons (1) cannot by itself exclude all W17 readings. The one-loop test and this classical test also have different assumptions about the core.

## Checks

Run `python3 research/w17/checks/transverse.py` with SymPy. It verifies the real-to-complex polarizations, the differential identity for the second component, the angular cost exponent, the moment cancellation and the two rational margin bounds. The existence and convergence arguments above are analytic.
