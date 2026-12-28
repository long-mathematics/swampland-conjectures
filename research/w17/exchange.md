# Repeated long-range exchange at a two-particle threshold

**Result for an integral equation in five relative momenta.** A normalized threshold state interacting through a smooth numerator times the massless kernel $|p-u|^{-2}$ has a bounded traceless transverse moment, uniformly as the threshold is approached. This holds at arbitrary strength with uniform kernel bounds, without truncating the number of exchanges. A normalizable open channel has a bounded full derivative norm. The hypotheses distinguish the **angular dependence of the leading pole** from less singular spin dependence. Dropping that distinction permits a logarithmic quadrupole in an explicit nonnegative self-adjoint model.

This supplies a regularity criterion for the [two-body overlap test](continuum.md). It is not a derivation of a string Hamiltonian.

## 1. Class of equations

Use $p\in\mathbb R^5$ with four transverse components and one longitudinal component. For a finite number of channels assume
$$
 (|p|^2+\sigma_i)\psi_i(p)=N_i(p)=F_i(p)+\sum_j V_{ij}\psi_j(p),
             \qquad \sum_j\|\psi_j\|_2^2\le C .                         \tag{1}
$$
Here $\sigma_i=\gamma_i^2\ge0$ in a closed channel, including threshold, and $\sigma_i=-\rho_i^2<0$ in an open channel. Take $|\sigma_i|\le1$. Finite matrix indices are harmless. Assume $F_i$ bounded in $H^4(\mathbb R^5)$ and smooth compact momentum cutoffs on the kernels. A contribution from a regular region may be put into $F_i$ if it satisfies this bound. In the [massive channel coordinates](continuum.md#4-a-real-eigenstate-in-an-open-channel), the last component is $M(x-x_*)$. For masses bounded away from zero near threshold, $x_*$ stays away from both endpoints. Smooth longitudinal factors such as $\sqrt{x(1-x)}$ and the Jacobian can be absorbed on this patch. The $\psi$ in (1) includes any such factors in the wavefunction itself.

Take kernels that are finite sums of
$$
 \frac{A(p,u,\widehat{p-u})}{|p-u|^2},\qquad
 \frac{B(p,u,\widehat{p-u})}{|p-u|},                                  \tag{2}
$$
with uniformly smooth matrix coefficients of fixed compact support in $p,u$. The diagonal is interpreted by local integration. Require the following only for terms from a **closed** input $j$ to a **closed** output $i$. The combined coefficient of the first kernel at $(p,u)=(0,0)$ must be invariant under transverse rotations of its direction with matrix entries held fixed, up to $\gamma_j$ times a uniformly smooth coefficient. A constant matrix works. The smooth numerator of an ordinary scalar propagator meets this test. The stronger kernel with a leading direction-dependent spin projector in §5 does not.

Use the moment of [the translated overlap](continuum.md#1-the-observable), with bounded longitudinal shifts and weights as there, localized near the massive threshold. We prove a uniform bound on the difference of the directional second coefficients, taking the directional subtraction before the limit. A sum over fixed spin components or a normalized partial trace preserves this bound.

## 2. Two estimates in five dimensions

**Smoothing.** The first and second kernels in (2) map $H^s$ to $H^{s+3}$ and $H^{s+4}$ respectively for $s=0,1$. Here is a direct proof. First fix a smooth angular multiplier and cut off the difference variable smoothly outside a ball. On dyadic annuli $|p-u|\asymp h\le1$, the Fourier multiplier of the first convolution is bounded by
$$
                  C_L h^3 (1+h|\xi|)^{-L}
$$
by rescaling and integration by parts, with $h^4$ for the second. Summing for $L>4$ gives the respective gains. For variable coefficients expand smoothly in Fourier series in $p,u$ in a larger box and localize on both sides by fixed cutoffs within it. Each mode adds modulations before and after convolution, with norm loss at most polynomial in the frequencies. The needed angular derivatives of the coefficients decay faster than that polynomial with summable remainder, by integration by parts in the box. This proves the bounds, including for parameter families with uniform seminorms.

**Division.** For $f\in H^3(\mathbb R^5)$ with $f(0)=0$ one has
$$
       \left\|\frac{f}{r^2+\gamma^2}\right\|_{H^1}
              \le C\|f\|_{H^3},\qquad r=|p| .                        \tag{3}
$$
With $f=0$ on $r=\rho>0$ the same bound holds for $f/(r^2-\rho^2)$, with $C$ independent of $\rho\le1$. Values and traces here are well defined by Sobolev embedding.

For the proof, the estimates
$$
 \|f/r^2\|_2\lesssim\|\nabla^2 f\|_2,\qquad
 \|\nabla f/r^2\|_2+\|\nabla^2 f/r\|_2\lesssim\|\nabla^3 f\|_2
$$
follow by iterating weighted Hardy inequalities. In five dimensions integrate the divergence of $p/r^{2a}$ against the squared function, for $a=2,1$, and apply Cauchy–Schwarz. For the remaining $\|f/r^3\|_2$ use the one-dimensional radial inequality
$$
               \int_b^\infty |f|^2\,\frac{dr}{r^2}
                   \le4\int_b^\infty|\partial_r f|^2\,dr
$$
along rays starting at a zero $b=0$ or $\rho$. Integration by parts proves this for smooth functions and the radial weak derivative version follows by the usual one-dimensional Hardy estimate. In detail the derivative on the right is square integrable on almost every ray by the previous weighted estimate. Continuity and the zero value give $|f(r)|^2/r\to0$ at $b=0$ by Cauchy–Schwarz. This proves (3) and handles $r>2\rho$ in the open case.

On $r<\rho/2$ use $|r^2-\rho^2|\gtrsim\rho^2$ and $\|f\|_{L^2(B_\rho)}\lesssim\rho\|\nabla f\|_{L^2(B_\rho)}$ from the zero trace. On $\rho/2<r<2\rho$ rescale by $\rho$. Division by the unit-sphere defining function maps zero-trace $H^2$ into $H^1$ there. Indeed in polar coordinates divide by $s-1$ using
$$
 \frac{g(s,\omega)}{s-1}=\int_0^1\partial_s g(1+t(s-1),\omega)\,dt .
$$
The cost of rescaling the radial $L^2$ variable is $t^{-1/2}$, integrable even for the angular derivative, and the factor $1/(s+1)$ is smooth. Scaling back gives a derivative bound by the shell norms of $\rho^{-3} f,\rho^{-2}\nabla f,\rho^{-1}\nabla^2 f$. The first is bounded by the second using the zero trace on the middle sphere. The previous weighted inequalities control both remaining terms, as well as the lower order norm. This proves uniform open-channel division.

## 3. Recovering the moment bound

By smoothing in (1), $N_i$ is uniformly $H^3$. In an open channel square integrability forces it to vanish on the entire sphere by continuity. Thus $\psi_i$ is bounded in $H^1$ by §2. For a closed channel choose a radial smooth cutoff $\chi$ equal to one near zero and write
$$
 \psi_j=\phi_{\gamma_j} N_j(0)+R_j,\qquad
 \phi_\gamma(u)=\frac{\chi(u)}{|u|^2+\gamma^2},\qquad
                         \|R_j\|_{H^1}\le C .
$$
This follows from (3) applied to $N_j-\chi N_j(0)$. Direct differentiation gives uniform bounds on $\phi_\gamma$ in $L^2$ and on $u_k\phi_\gamma,\gamma\phi_\gamma$ in $H^1$. For the latter derivatives one can use $C/|u|^2$, square integrable locally in dimension five.

Substitute these facts into (1) for a closed output. The open inputs, $R_j$ and all kernels of the second type now contribute uniformly $H^4$ terms. In the remaining terms freeze $A$ at $(0,0)$ near the origin with a radial output cutoff. The difference is uniformly $H^4$ too. To see this, Taylor expand at fixed direction. A factor $u_k$ acts on $\phi_\gamma$, and a factor $p_k=(p_k-u_k)+u_k$ gives either the second kernel or the same argument. Contributions away from the origin use a smooth input or a separated kernel. The allowed $\gamma_j$ error is treated by $\gamma_j\phi_{\gamma_j}\in H^1$.

Only a sum of transversely radial functions times constant spin matrices is left outside $H^4$. They are bounded by the $L^2$ kernel estimate and have transverse derivatives bounded for small $|p|>0$ by
$$
 C\left(1+\int_{|u|<R}|p-u|^{-3}|u|^{-2}\,d^5u\right)
                  \lesssim 1+|\log |p|| .
$$
Split at $2|p|$ and rescale the inner region. The $H^4$ remainder is uniformly $C^{1,\alpha}$ for every $0<\alpha<1/2$ by Sobolev embedding. Consequently the hypotheses of the [closed channel subtraction](continuum.md#2-a-closed-massive-channel-including-equality) hold with $r=|p|$ in these centered coordinates. That proof uses only the lower bound on the denominator by $r^2$ and transverse radial symmetry. This proves the stated uniform estimate. No smallness or convergence of a Born series was used.

## 4. Two different cusps

The scalar example admits a direct calculation. Use the full five-dimensional convolution with symmetric large-ball regularization and subtract its value at zero. Then
$$
 \int\left(\frac1{|p-u|^2}-\frac1{u^2}\right)\frac{d^5u}{u^2}
                              =-\frac{\pi^4}{4}|p| .                  \tag{4}
$$
For a transverse traceless matrix put $H_{ij}(p)=p_i p_j-\delta_{ij}|p_\perp|^2/4$, $i,j=1,\ldots,4$. With the same convention,
$$
 \int\left(\frac{H_{ij}(p-u)}{|p-u|^4}
                   -\frac{H_{ij}(-u)}{|u|^4}\right)\frac{d^5u}{u^2}
                         =\frac{\pi^4}{16}\frac{H_{ij}(p)}{|p|}.        \tag{5}
$$
The second cusp has precisely the angular order excluded in §1. Smooth radial cutoff changes affect these local formulas only by smooth terms.

For details combine $A=|p-u|^2$, $B=u^2$ using $1/(AB)=\int_0^1[vA+(1-v)B]^{-2}dv$ and $1/(A^2B)=2\int_0^1v[vA+(1-v)B]^{-3}dv$. Shift by $vp$ and let $d=v(1-v)|p|^2$. The large-radius translation error vanishes. For the leading even homogeneous integrands of degree $-4$ the first boundary variation integrates to zero by parity, and the next term is $O(|p|^2/R)$ at outer radius $R$. Odd terms of order $|p|R^{-5}$ have translation error of this latter size as well. For (4) the subtracted radial integral is $-2\pi^3\sqrt d$, by differentiating in $d$ and using $\int (u^2+d)^{-3}d^5u=\pi^3/(2\sqrt d)$. For (5) only $(1-v)^2 H_{ij}(p)$ in the shifted numerator survives angular integration. The parameter integrals are respectively $-2\pi^3\int_0^1\sqrt{v(1-v)}\,dv$ and $\pi^3\int_0^1 v^{1/2}(1-v)^{3/2}dv$ times the stated momentum dependences. They give (4) and (5).

## 5. A positive Hamiltonian with an angular cusp

This test shows why the angular condition cannot be inferred from rotation covariance, self-adjointness and positivity of energy alone. Use one continuum with a four-vector index and the same cutoff $\chi$, supported well inside the longitudinal strip. Take a real nonzero small $\eta$ and define
$$
 \begin{aligned}
 V(p,u)&=\frac{16\eta}{\pi^4}\chi(p)
                  \frac{H(p-u)}{|p-u|^4}\chi(u),\\
 D_c&=r^2-V,\qquad
 \psi(p)=\frac{\chi(p)}{r^2}\left(I+\eta\frac{H(p)}r\right),
                     \qquad F=D_c\psi .
 \end{aligned}
$$
The kernel is Hermitian. The operator $r^{-1} V r^{-1}$ is Hilbert–Schmidt with norm $O(|\eta|)$. Its squared kernel is bounded by a constant times $|p|^{-2}|u|^{-2}|p-u|^{-4}$ on a bounded set. On a unit annulus in the pair of momenta the three singular sets are disjoint and each exponent is below five. Dyadic scaling gives a summable factor of scale squared. Thus $D_c$ is nonnegative for sufficiently small $|\eta|$. The operator $V$ itself is bounded, so $D_c$ is self-adjoint on the multiplication domain.

The source $F$ is $H^4$. Indeed (5) cancels the cusp in $r^2\psi$ exactly, up to smooth terms, when $V$ acts on $\chi I/r^2$. The other part of $\psi$ is $H^1$ since it has size $O(r^{-1})$ and derivative $O(r^{-2})$. Smoothing gives $H^4$ for its image. Regard $\psi,F$ as maps from a bare $\mathbb C^4$ into the continuum. Then
$$
 \mathcal L=
 \begin{pmatrix} \psi^\dagger D_c\psi&-F^\dagger\\ -F&D_c\end{pmatrix}
$$
is self-adjoint and nonnegative. Its quadratic form on $(a,v)$ is the form of $D_c$ on $v-\psi a$. The four columns $(I,\psi)$ are normalizable zero eigenstates. Their common normalization is scalar by rotation covariance. Zero is also a continuum threshold since the interaction and the extra blocks are compact perturbations of free multiplication with a finite bare sector.

In the 11 entry the antisymmetric part of $H_{11}$ under swapping directions 1 and 2 is $(p_1^2-p_2^2)/2$. The cross term in [the borderline calculation](continuum.md#5-borderline-angular-dependence) therefore has half its nonzero angular coefficient, multiplied by a strictly positive longitudinal weight at the minimum. Terms quadratic in the cusp have square-integrable derivatives. An identity contribution from the bare block has no directional difference. The normalized eigenstate has a logarithmically divergent traceless coefficient in the overlap model.

The [symbolic checks](checks/exchange.py) test the convolution constants by two methods, the derivative power counts and the vector obstruction. Neither the angular example nor the scalar estimate imposes supersymmetry on a complete interacting theory. In particular the example is **not** a counterexample to W17. Applying the bound requires the actual light-front kernel, possible singular contact terms and a proof of the pole and matching hypotheses.
