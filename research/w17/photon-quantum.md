# Averaged charge, soft photons and flux through a handle

**29 December 2026.** We give a charge measurement in a specified free photon sector on the fixed [one-ended spatial geometry](higgs-bridge.md). The [classical cancellation](photon-dressing.md) can have vanishing energy, but to change the average by order one at radius $D=o(L)$ requires order $L/D$ photons. This bound on the expected number is sharp. We also give a separate estimate for states with no finite photon number bound.

Use the surviving photon space $U$, charge $Pp$ and test $q\in W^\perp$ of [the mixed-photon problem](higgs-flux.md). The parameter $L$ is the coordinate separation in the exterior. Choose a nonnegative smooth probability density in $r/L$ supported inside $(1/5,1/3)$ and independently a smooth probability density in the ratio of the measuring cap radius to $D$, supported inside $(1,2)$. The averaged real exterior flux observable in turns, paired with $q$, will be denoted by $\mathcal F_D$. Keep the fixed fields in the broken sector of the bridge data, with their magnetic curvature inside $d\le R$, $R=\log L$. Assume $2R\le D=o(L)$.

In the quantization of §2, with the harmonic flux fixed, any normal radiation state $\rho$ with expected photon number $N_\rho$ and vacuum-subtracted free energy $E_\rho$ satisfies
$$
 \boxed{\displaystyle
 \operatorname{Tr}\rho\,|\mathcal F_D-\sigma(q,Pp)|^2
  \le C_q\left[\frac DL+
               \min\!\left(\frac DL N_\rho,\frac{D^2}{L}E_\rho\right)\right].}
                                                                         \tag{1}
$$
Either moment can be infinite. The constant is uniform in $L,D$. For the exponential with factor $2\pi i$ the squared error bound is multiplied by at most $4\pi^2$. Consequently bounded expected photon number gives the phase for every such scale. Bounded expected radiation energy suffices for $D=o(\sqrt L)$, even allowing arbitrary infrared occupation. These statements apply to mixed and squeezed states as well.

This is an equal-time free radiation theorem. It uses a fixed spatial metric and a specified choice of complex structure on the oscillator space. It neither quantizes gravity nor places the broken photons and charged matter in a particular interacting quantum state. We will specify exactly where the classical broken data enter.

## 1. The harmonic representative

On the complete oriented one-ended three-manifold $Y$ of [the bridge](higgs-bridge.md), let $\gamma$ denote the spatial metric. The exterior away from fixed round collars is a Euclidean two-hole exterior up to a conformal factor uniformly bounded above and below. Take a real unit-period closed two-form through the handle, with orientations such that the spheres around $o_1$ have period one. There exists a smooth square-integrable harmonic representative $\beta$ of least norm and
$$
                 \|\beta\|_2\le C,\qquad
          \int_{L/5\le r_1\le L/3}|\beta|_\gamma^2\,dV_\gamma\le C/L.
                                                                         \tag{2}
$$

First take the Coulomb pair $B_0$ on the exterior, made radial on fixed collars by [the local correction](higgs-bridge.md#1-a-positive-allowance-in-the-two-collars). Extend by the normalized sphere area form through the bridge. The resulting closed two-form has norm bounded independently of $L$ by direct integration. Minimize squared norm over closed $L^2$ forms with that unit period. The period can be imposed by integrating against a compactly supported closed one-form $\eta$ supported across a product collar of one sphere, the normalized derivative of a step in the transverse variable. Thus the condition is continuous in $L^2$. Orthogonal projection on the nonempty closed affine space gives a minimizer. Variation by compactly supported exact forms makes it co-closed, hence smooth by local elliptic regularity. This proves the first bound.

On the exterior, $*_\gamma\beta=df$ for a real function $f$ by simple connectivity. In Euclidean coordinates
$$
                \operatorname{div}(a\nabla f)=0,\qquad a=\psi^2
$$
with $a$ uniformly positive and bounded. Extend $f$ into the fixed holes with Dirichlet energy bounded by $C$ times its exterior energy. Indeed subtract its mean on each fixed collar, extend on that ball by the $H^1$ extension and Poincaré inequalities, then restore the constant. Subtract one global constant so $f\in L^6(\mathbb R^3)$, using the homogeneous Sobolev inequality. This normalization gives a uniform $L^6$ bound.

For $s>0$ write $T_s f=\max(-s,\min(f,s))$. Use the equation with test $T_s f$ times a cutoff zero near the two holes and one outside fixed enlarged collars. This gives
$$
        \int_{\text{outside enlarged collars}}|\nabla T_s f|^2
                 \le C s .
$$
The cutoff derivative costs at most $C s$ by the total gradient bound. The test at infinity follows by large cutoffs since $|T_s f|\le |f|\in L^6$. Applying Sobolev to the product, including the additional $O(s^2)$ cutoff cost, gives $|\{|f|>s\}|\le C s^{-3}$ outside these collars for $s\le1$. For $s\ge1$ use the $L^6$ bound. On a shell of volume $O(L^3)$ outside them, integration of $2s\min(C L^3,C s^{-3})$ shows $\int|f|^2\le C L$. Testing with $\chi^2 f$ on a slightly enlarged shell with $|\nabla\chi|\le C/L$ proves the second bound of (2).

There is no independent $L^2$ harmonic two-form with zero period in this geometry. In fact $Y$ has $H^1(Y;\mathbb R)=\mathbb R[\eta]$ where the collar form pairs with a curve traversing the handle once. For a harmonic two-form $\xi$ of zero period write $*_\gamma\xi=c\eta+dg$. The gradient is square integrable and $g$ has an $L^6$ representative at infinity by the same extension argument. Therefore
$$
       \|\xi\|_2^2=c\int\eta\wedge\xi+\int dg\wedge\xi=0.
$$
The last integral vanishes by closure and cutoff at infinity. In particular every closed square-integrable two-form of zero period belongs to the closure of exact two-forms generated by compactly supported potentials, by the orthogonal Hodge decomposition. Alternatively its projection orthogonal to that closure is closed and co-closed with the same zero period.

## 2. Choice of the quantum sector

Freeze the metric on $Y$. In the surviving classical Maxwell fields fix the harmonic part to $(Pp)\beta$, the lowest energy field with those periods. It is orthogonal to the radiation by §1. This choice does not require integral coefficients for $Pp$ in the surviving quotient. It preserves the periods of the **full** field including the broken part since it changes $PZ$ only by zero-period forms. In a fixed full electric and magnetic flux sector it is the affine origin for the surviving nonzero-frequency fields. We do not assume the full integral lattice factors as an orthogonal product. At fixed time, the symplectic projection onto $U$ leaves these fields free of charged scalar sources. In particular Gauss is homogeneous there, the energy is a direct sum by $G$-orthogonality, and local potentials in the surviving space have zero broken magnetic entries. The surviving electric strengths of this subsystem induce zero broken electric strengths since $J U=U$. These facts motivate quantizing this subsystem. We posit the harmonic sector and use the following precise free Fock model.

Choose a real orthonormal symplectic frame on $U$. Quantize the radiation for each Maxwell pair in the same way. On one-forms let $\Pi$ be orthogonal projection on the closure of coexact forms, and put
$$
              C=*_\gamma d,\qquad \omega=|C|=\sqrt{\Delta_1}
                     \quad\text{on }\operatorname{im}\Pi .
$$
Here $\Delta_1$ is the nonnegative Hodge Laplacian and $C$ is curl. On this subspace curl is self-adjoint with zero kernel. For example the maximal and minimal distributional $d$ domains coincide by completeness, using exhaustion cutoffs with gradient tending to zero and local smoothing. This proves self-adjointness of the symmetric curl on one-forms since its adjoint is the same distributional operator. Its kernel consists of the closed forms, and on the orthogonal complement $C^2=\delta d=\Delta_1$. We write $J_c=\operatorname{sgn}(C)$ on that complement.

Use symmetric Fock space over the complexified transverse space, with one copy per photon and free Hamiltonian $d\Gamma(\omega)$. Smearing the electric and magnetic two-forms by $\int\alpha\wedge(\cdot)$ for a real smooth compactly supported one-form $\alpha$ gives the respective oscillator vectors, up to signs and a fixed unit normalization,
$$
             i\sqrt{\omega/2}\,\Pi\alpha,\qquad
             \sqrt{\omega/2}\,J_c\Pi\alpha.                           \tag{3}
$$
The field for vector $h$ is $\Phi(h)=a^\dagger(h)+a(h)$. Formula (3) follows by taking oscillator coordinate $(2\omega)^{-1/2}$ and differentiating in time or applying curl. It is well-defined on these field-strength tests without using a global inverse frequency on all potentials. For background see [Finster–Strohmaier, §5](https://arxiv.org/pdf/1307.1632v6#page=14) and [Murro–Schmid, §§3.2, 5.3](https://arxiv.org/pdf/2401.08403v2#page=25). We use the stated equal-time commutation relations directly. The associated ultrastatic metric is a way of fixing oscillator conventions. It is not the Einstein evolution of the bridge.

## 3. An averaged operator and its variance

Write $\chi$ for the density in $r/L$ and $b(s)$ for the probability that the independent random radius ratio is at least $s$. Thus $b=1$ below one and zero above two. Let $y$ denote chord distance on the sphere of current radius $r$ to its front pole. The averaged cap is tested by
$$
                   \alpha=\frac1L\chi(r/L)b(y/D)\,dr .
$$
This is smooth even at the front pole. The full sphere test without $b$ is closed, so it kills the oscillators in (3). It gives the exact harmonic period. The exterior operator therefore uses **minus** the cap test for the radiation, even though the cap itself need not be in the vacuum. The prescribed broken contribution vanishes in the exterior measurement by [the pairing identity](higgs-flux.md#1-coupling-and-projection), since the broken magnetic flux is confined to the smaller tube. Equivalently one can test the projected field alone with no broken-sector assumption. Equality to the full paired exterior operator is where the broken data enter.

The support has volume $O(LD^2)$ and $d\alpha$ costs a transverse derivative $O(1/D)$ relative to the amplitude $O(1/L)$. The conformal factors are uniformly bounded above and below there. Consequently
$$
 \|\alpha\|_2^2\le C D^2/L,\qquad \|d\alpha\|_2^2\le C/L,\qquad
                    \left|\int\alpha\wedge\beta\right|\le C D/L      \tag{4}
$$
by the shell bound (2). For the fixed linear combination $h_q$ in (3),
$$
 \begin{split}
      \|h_q\|^2
        &\le C_q\langle\Pi\alpha,\omega\Pi\alpha\rangle
         \le C_q\|\alpha\|_2\|C\alpha\|_2\le C_q D/L,\\
      \|\omega^{-1/2}h_q\|^2&\le C_q\|\alpha\|_2^2\le C_q D^2/L .
 \end{split}                                                         \tag{5}
$$
The curl estimate uses $C\Pi\alpha=C\alpha$ and the spectral theorem. It requires no uniform gap or estimate of a low-frequency spectral density.

For a unit vector $\Psi$ the elementary bounds
$$
 \begin{split}
 \|\Phi(h_q)\Psi\|^2 &\le 4\|a(h_q)\Psi\|^2+2\|h_q\|^2,\\
 \|a(h_q)\Psi\|^2 &\le
 \min(\|h_q\|^2\langle N\rangle_\Psi,\,
       \|\omega^{-1/2}h_q\|^2\langle d\Gamma(\omega)\rangle_\Psi)
 \end{split}
$$
follow by the commutation relations and Cauchy–Schwarz in one particle variable. Truncation gives the form domain assertion and a convex sum gives it for mixed states. Apply these estimates to the exterior observable, whose scalar part differs from $\sigma(q,Pp)$ by at most $C_q D/L$ by (4). This proves (1). The bound on exponentials follows by spectral calculus. In particular the result is a statement about the exponential of a smoothly averaged **real** reading. It does not replace that observable by a product of sharp unsmeared quantum Wilson lines.

More generally, if photon numbers are tight in probability uniformly in $L$, the bounded phase still converges in mean square for every $D=o(L)$. Project to at most $m$ photons. On that space (1) controls the error by $C_q(1+m)D/L$. The norm of the phase difference on the discarded component is at most twice its norm. Apply the triangle inequality in the vector or Hilbert–Schmidt norm, first taking $L\to\infty$ and then $m\to\infty$. No independence of the photons is used.

## 4. Matching coherent states

Take $R\ll B\ll L$. We now construct radiation on the **same** fixed spatial metric as in §1. Use the classical field $u S_B$ of [the cancellation calculation](photon-dressing.md), for a fixed surviving vector with $\sigma(q,u)\ne0$, making a local correction to zero on the bridge. For this fixed-metric statement $u$ need not satisfy the momentum constraint for changing the gravitational data. The radiation has no harmonic part, by its vanishing period. Its displacement of the mean in (1) with $D=2B$ is $\sigma(q,u)+o(1)$, by the exterior integral of $S_B$. We show that this displacement is realized by a coherent state with
$$
        N_\rho\asymp L/B,\qquad E_\rho\asymp L/B^2,\qquad
        |\langle 0\mid\mathrm{coherent}\rangle|^2
                              =\exp(-\Theta(L/B)).                    \tag{6}
$$
For a given real classical radiation datum the squared norm of the coherent parameter is, up to fixed normalization, the sum of the squared $\omega^{-1/2}$ norms of the electric and magnetic one-forms obtained by spatial star. Indeed in oscillator coordinates the real and imaginary parts are these vectors divided by $\sqrt2$, with $J_c$ also acting on the magnetic member. The energy uses the ordinary squared norms instead. This follows directly by taking coherent expectations in (3). Once the parameter exists, (1) supplies both lower bounds in (6). The ordinary energy upper bound follows from (5) of [the classical calculation](photon-dressing.md#2-cost-including-gravity). The issue is a possible infrared divergence or logarithmic loss in photon number.

Here is the needed inverse-frequency estimate. For $b\ge B$ write $S_b=B_0*\zeta_b-T*\zeta_b$ on Euclidean space as before. Let $A_b$ be the Euclidean potential
$$
              A_b=-\operatorname{curl}(-\Delta)^{-1}(T*\zeta_b)
$$
in vector notation. Its curl is $S_b$ because $B_0*\zeta_b$ is the longitudinal part of $T*\zeta_b$. For the increments one has
$$
 \|S_b-S_{2b}\|_2\le C\sqrt L/b,\qquad
 \|A_b-A_{2b}\|_2\le C\sqrt L.                                       \tag{7}
$$
Indeed $\|T*\zeta_b\|_2^2\le C L/b^2$ by its $L^1$ and supremum bounds. The multiplier for $A_b-A_{2b}$ before the segment input has norm at most
$$
        C_n b(1+b|k|)^{-n}.
$$
This follows from cancellation at frequency zero in $\widehat\zeta(bk)-\widehat\zeta(2bk)$ and rapid decay. Integrating its square in two transverse Fourier variables gives a uniform bound. In axial frequency the squared Fourier norm of the interval indicator is proportional to $L$. Plancherel proves (7).
Transport these increments to $Y$ by the same collar correction for every $b$. To be explicit, in each fixed endpoint ball replace $A_b$ locally by the radial primitive of $S_b$ up to a cutoff gauge change. The difference is exact there, with primitive chosen to vanish at the center. Then subtract a cutoff times the radial primitive of $S_b$ so the result vanishes on the inner collar, and extend by zero. The resulting curl is just the corrected $S_b$. In the balls $\|S_b\|_\infty\le C/b^2$ and $\|A_b\|_\infty\le C/b$. The latter follows by integrating the mollified inverse-square kernel along the segment, bounded by $C\int_\mathbb R(b+|z|)^{-2}dz$. Thus the changes in the potentials and curvatures are $O(1/b)$ and $O(1/b^2)$ respectively in fixed-ball norms. Equation (7) still holds in the spatial metric. Hereafter $dA_b=S_b$ denotes these corrected forms.

For $h=*_\gamma(S_b-S_{2b})=C(A_b-A_{2b})$, spectral Cauchy–Schwarz gives
$$
         \|\omega^{-1/2}h\|^2
           \le \|h\|\ \|\Pi(A_b-A_{2b})\|\le C L/b .
$$
Take the triangle inequality over $b=2^j B$, $j\ge0$. The sum of $\sqrt{L/b}$ is $O(\sqrt{L/B})$. As $b\to\infty$ the ordinary $L^2$ norm of $S_b$ tends to zero by the same projection estimate, including after the correction. Closedness of $\omega^{-1/2}$ proves the desired bound on $*_\gamma S_B$. This constructs the coherent parameter. The vacuum overlap formula for a normalized exponential vector now gives (6).

Thus the classical zero-energy limit $B\gg\sqrt L$, $B=o(L)$ permits a coherent displacement almost orthogonal to the no-radiation vector. The number estimate distinguishes that sequence from uniformly tight radiation sectors. At smaller scales the separate energy estimate in (1) remains meaningful even for many very soft photons. An unrestricted bound based solely on vanishing radiation energy at all sublinear cut sizes would be false.

The [checks](checks/photon_quantum.py) test the two capacity powers for the shell, the curl interpolation, dyadic summation and coherent-state scaling. They leave open the preparation of this radiation sector and the dynamics of the charged and gravitational fields.
