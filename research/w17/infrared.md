# Infrared gluing from a nonzero strip phase

**29 December 2026.** Under the strip, gradient and local Ward hypotheses below, a boundary with nonzero [oriented phase](eta-flow.md) has subsequential infrared boundary states satisfying the superconformal gluing equations. Their vacuum coupling is strictly positive. Along a chosen subsequence the limit is unchanged by any fixed rescaling. The positive annulus has a discrete limiting spectrum, and with the spin assumptions in §5 the signed probe measurement has the same phase in that limit.

This establishes a property of the closed boundary states and the indicated annuli. It leaves the construction of a full conformal boundary operator algebra and its physical interpretation. In particular an accumulation point need not be an elementary or stable brane.

For the infrared problem and the role of extra hypotheses on correlation functions see [Friedan and Konechny §1](https://arxiv.org/pdf/hep-th/0512023v1). For a recent entropy bound without a fixed-point assumption see [Kusuki](https://arxiv.org/abs/2612.21074v1). We use a nonzero phase to control the boundary partition function in **supersymmetric normalization**, including its term linear in inverse temperature.

## 1. Bounds at every collar length

Use the [local strip hypotheses](strip.md), the differentiability of [the oriented measurement](eta-flow.md#1-the-invariant) and a nonzero ultraviolet value. Use a fixed compact bulk with discrete finite multiplicities. Write $B_\beta$ for the state of one physical boundary on the circle of circumference $\beta$, expressed in the unit-circle bulk Hilbert space. Let $D=L_0+\bar L_0$. Treat each allowed spin sector and each gluing sign separately.

By the phase theorem $z(\beta)\ge c_0>0$. Assume the two gradient formulas of [Friedan and Konechny, (1.7)–(1.13), (2.31), (2.42)–(2.43)](https://arxiv.org/pdf/0810.0611v1), with a finite ultraviolet limit for $z$. Thus the boundary energy $e=-\partial_\beta\log z$ is nonnegative and decreasing. Since $\int_1^\infty e\,d\beta<\infty$,
$$
         \tfrac12\beta e(\beta)\le\int_{\beta/2}^\beta e(v)\,dv\to0,\qquad
         s=\log z+\beta e\to\log z_\infty,\quad z_\infty>0.           \tag{1}
$$

The estimate at one aspect ratio in [the strip calculation](strip.md#1-bounding-an-evolved-boundary-state) gives a constant $K\ge1$ with $Z_{BB}(L,\beta)\le K$ for $L=u_*\beta$. At fixed width $L$, raising the inverse temperature by a factor $\lambda\ge1$ raises each positive Boltzmann weight to that power. Consequently
$$
         Z_{BB}(L,\lambda\beta)\le Z_{BB}(L,\beta)^\lambda.
$$
This needs no positivity of the strip Hamiltonian. For $u=L/\beta\le u_*$ we obtain $Z_{BB}(L,\beta)\le K^{u_*/u}$. Assume the comparison of reflected spin sums with the positive self trace at all shapes as in §2 of the strip calculation. On the closed side, for suitable constants $C,c$ independent of $\beta$,
$$
      \|e^{-\epsilon D} B_\beta\|\le C e^{c/\epsilon}\quad(0<\epsilon\le1),
      \qquad
      \|{\bf1}_{[0,E]}(D) B_\beta\|\le C' e^{c'\sqrt{1+E}} .        \tag{2}
$$
The first inequality uses $u=\epsilon/\pi$ with the vacuum shift removed, and propagation for any remaining length is contractive. The second uses $\epsilon=(1+E)^{-1/2}$. For every sequence $\beta_j\to\infty$ one can therefore extract a subsequence converging strongly after propagation by **any** positive collar. Extract on the finite energy spaces, then use half the collar to control the tail. In NS the vacuum coefficient converges to $z_\infty$.

## 2. The separated Ward tests

We detail the local assumptions needed beyond the diagonal estimates. Take the dimensionless boundary supercharge density $q_\beta=\sqrt{\beta}\,\widehat q$ and boundary stress trace $t_\beta=\beta\,\theta$ on the circle with angular parameter $\varphi=2\pi\tau/\beta$. Numerical normalization factors in the Ward equations below are fixed, finite and nonzero. Center $t_\beta$ by subtracting its expectation in the thermal half-cylinder. In this convention the gradient formulas give
$$
 \begin{aligned}
 \int_0^{2\pi}\sin(\varphi/2)\,\langle q_\beta(\varphi)q_\beta(0)\rangle\,d\varphi
                 &\ \le C\beta e(\beta),\\
 \int_0^{2\pi}(1-\cos\varphi)\,
          \langle t_\beta(\varphi)t_\beta(0)\rangle_c\,d\varphi
                 &\ \le C\,c_B(\beta),\qquad c_B=-\partial_{\log\beta}s .
 \end{aligned}                                                      \tag{3}
$$
Use ordinary thermal reflection and the canonical ultraviolet conditions of the gradient formulas, in particular that contact terms do not cancel a positive separated contribution in (3). The two separated functions are nonnegative, symmetric about $\pi$ and decreasing up to $\pi$. For a self-adjoint insertion this follows by pairing opposite energy differences in the positive thermal spectral sum, giving positive multiples of $\cosh(\omega(\varphi-\pi))$ in angular units. The centered insertion uses the same argument. Limits of such two-point functions suffice.

On compact interior subintervals the first function is therefore $O(\beta e)$ and the second $O(c_B)$, by integrating out to the smaller endpoint distance. Also
$$
              \int_{\log b}^\infty c_B(e^v)\,dv=s(b)-\log z_\infty
                         \longrightarrow0.                          \tag{4}
$$

Place the boundary on the unit circle in the disk description of the half-cylinder and a fixed finite-energy bulk field at $-r$, $0<r<1/2$. Keep the boundary insertion in a fixed small arc about $1$. Assume the usual positive time cut separating those insertions. On reflection across the imaginary diameter the boundary factor in Cauchy–Schwarz is exactly a separated correlator from (3), up to the bounded normalization. The other squared norm is a bulk two-point function at $-r,r$ with a physical boundary. For each fixed $r>0$ this is uniformly bounded by (2) and fixed bulk sewing with a positive collar. For a Ramond puncture require the cut carrying its spin line to be entirely on the bulk-insertion side and the reflected pair to admit the same bound. This is a spin sewing hypothesis. No positive expectation in a supertrace is assumed.

It follows that the mixed insertions of $q_\beta$ and centered $t_\beta$ are bounded on that arc by
$$
                   C_r\sqrt{\beta e(\beta)},\qquad C_r\sqrt{c_B(\beta)}
                                                                          \tag{5}
$$
respectively. For the uncentered trace add $O_r(\beta e)$. There is **no** assumption on $C_r$ as $r\to0$. Passing to the center directly in (5) could fail.

The local conservation equations used are those relating the normal supercurrent to $\partial_\varphi q_\beta$, and the normal flux of tangential momentum to $\partial_\varphi t_\beta$. Use them in mixed matrix elements with the bulk insertion strictly interior. In cylinder modes they identify the boundary values of
$$
       \mathcal G_j=G_j+i\eta\bar G_{-j},\qquad
       \mathcal L_n=L_n-\bar L_{-n},\qquad \eta=\pm1               \tag{6}
$$
on $B_\beta$ with the corresponding derivative modes, up to fixed constants and orientation. These conventions use anticommuting left and right supercurrents. See [the supercurrent conservation law (2.32)](https://arxiv.org/pdf/0810.0611v1). For the zero mode of the trace we assume the scale Ward identity. Its insertion is $\partial_{\log\beta} B_\beta$ in fixed bulk coordinates, with compatible normalization of the identity term. It suffices that any additional scalar term tends to zero. This last identity is needed for the assertion about fixed rescalings.

## 3. Localizing without losing control of high modes

Here is a way to pass to the center using only the growth in (2). Choose a smooth test $f$ supported on the arc of §2 with integral one and
$$
                  |\widehat f_n|\le C e^{-a'|n|^{2/3}} .           \tag{7}
$$
For example convolve probability measures uniform on intervals of half-length $a k^{-3/2}$ for $k=1,2,\ldots$ about zero. Their support lengths are summable and $a$ can be as small as needed. At frequency $n$ the first $\lfloor(a|n|/2)^{2/3}\rfloor$ sinc factors have modulus at most $1/2$, the rest at most one. This proves (7) and smoothness by Fourier inversion. Modulating by a fixed allowed frequency, including a half-integer for NS supercurrents, gives the corresponding spin test with coefficient one at that frequency.

Take a homogeneous bulk state $\phi$ of finite energy and definite spin. The insertion at $-r$ is its translated state in a fixed local frame. Its level $N$ terms have norms at most $C_{r_0}(r/r_0)^N$ for any fixed $0<r<r_0<1$ by radial expansion, orthogonality of levels and finiteness of the translated norm at $r_0$. Equivalently expand $\exp[-r(L_{-1}+\bar L_{-1})]\phi$ in a disk coordinate, with the spin cut transported with the insertion. Use the corresponding adjoint in an outgoing pairing.

For either flux in (6), a mode of index $j$ tested on level $N$ involves only components of $B_\beta$ of energy at most $D_\phi+N+|j|$. The mode costs at most a polynomial in $1+N+|j|$ on those spaces. Indeed for the supercurrent use positivity and
$$
       \{G_j,G_{-j}\}=2L_0+\tfrac c3(j^2-1/4).
$$
For stress modes use the anticommutator of two allowed supercurrent modes adding to the desired integer, keeping one index bounded. Thus a smeared matrix element has a summable majorant
$$
 C (r/r_0)^N (1+N+|j|)^p
          e^{c'\sqrt{1+N+|j|}-a''|j|^{2/3}}
                                                               \tag{8}
$$
for $r\le r_0/2$, uniformly in $\beta$, with adjusted positive constants. The $N\ge1$ portion is $O(r)$. Polynomial factors, including differentiation of the test, are harmless. This argument uses the Ward identities smeared by such tests, or the radial boundary values of the fluxes with this smearing.

At fixed $r>0$ integrate the normal supercurrent against the modulated test. By the Ward identity one can instead test $q_\beta$ against a derivative of the test. The result tends to zero by (1) and (5). Take $r$ to zero **after** this limit, using (8). At the center only one frequency can contribute, since $B_\beta$ has spin zero and both terms in $\mathcal G_j$ shift spin by $-j$. Modulate to retain that frequency. This proves
$$
           \langle\phi|\mathcal G_j|B_\beta\rangle\to0
                       \quad\text{for every fixed }\phi,j .        \tag{9}
$$
For spin mismatch the matrix element is already zero. Applying the same statement with finite-energy mode descendants of $\phi$ and using the anticommutator of two gluing operators gives the analogous statement for $\mathcal L_n$. The antiholomorphic central term has the opposite sign from $(i\eta)^2=-1$ and cancels. Hence every subsequential state from §1 satisfies superconformal gluing in the finite-level dual. This proof does not pass a limit through a coincident two-point function of boundary charges.

## 4. No change under a fixed rescaling

Fix a compact interval of ratios $0<\lambda_-\le1\le\lambda_+<\infty$. At fixed $r>0$ integrate the mixed insertion of $t_\beta$ against the unmodulated test of §3 and then in $v=\log\beta$ from $\log b$ to $\log(\lambda b)$. By (1), (4), (5) and Cauchy–Schwarz on the logarithmic interval, the result tends to zero uniformly for these $\lambda$ as $b\to\infty$.

For each nonzero mode of the trace the Ward identity expresses its insertion by a fixed multiple of $\mathcal L_n/n$. Its integrated contribution tends to zero as well, by (9) for stress modes and the majorant (8). The remaining constant mode has test coefficient one. The scale Ward identity now gives
$$
            \langle\phi(-r)|B_{\lambda b}-B_b\rangle=o(1).
$$
One may equivalently subtract the nonconstant modes before integrating and use the scale identity on the constant part as a distribution in $v$. On compact $v$ intervals the undifferentiated state series is uniformly convergent by (2). This avoids any separate claim on growth of high derivatives in scale. The constant test need only be used for the zero Fourier coefficient, and the separated estimate is used only on the original arc.

Take $r\downarrow0$ using (2) on the two endpoint states. Thus for every fixed $\epsilon>0$,
$$
          \sup_{\lambda_-\le\lambda\le\lambda_+}
             \|e^{-\epsilon D}(B_{\lambda b}-B_b)\|\to0.           \tag{10}
$$
Here one truncates to a fixed finite energy first and bounds the tail uniformly with half the collar. This does not imply uniqueness among different subsequences with unbounded ratios.


## 5. Annulus spectra and the oriented measurement

Let $L_i\to\infty$ be a subsequence giving a common limit $B_*$ in all required closed sectors. Keep the probe conformal. At width $L_i$ take inverse temperature $sL_i$ for any $s>0$. By (10), (2) and closed sewing, positive annuli with two flowing ends or one probe end converge to the corresponding overlaps of the limiting states. For this assertion use ordinary heat traces with fixed multiplicity normalization. A bound on each such trace gives a uniform lower bound on the dimensionless energies $L_i H_{L_i}$ and a uniform finite count below every fixed cutoff. By extraction of the ordered levels, allowing escape to $+\infty$, there is a discrete limiting spectrum with integral multiplicities. The tail above $M$ at parameter $s$ is bounded by $e^{-sM/2}$ times the trace at $s/2$. This proves equality with the limiting overlap for all $s$. It also works for the oriented thermal trace after removal of the fixed doubling in [the spin model](strip.md#2-a-trace-with-one-unpaired-fermion).

For that module extract signed eigenvalues of $\sqrt{L_i}D_{L_i}$ on the same subsequence, ordering by absolute value. Denote the limiting diagonal operator by $D_*$ and its reduced heat eta in turns by $\Xi_*(s)$. The half-exponent bound and continuity in turns through zero give convergence of $\Xi_{sL_i}(L_i)$ to $\Xi_*(s)$. In particular [the phase estimate](eta-flow.md#1-the-invariant) implies
$$
             d_{\mathbb T}(\Xi_*(s),\Theta)\le C e^{-\delta/s}
                                         \qquad(0<s\le 1/u_0).    \tag{11}
$$

There is a useful additional identity under the width insertion formula of [the strip calculation](strip.md#3-the-displacement-of-a-boundary-at-fixed-dynamics). Write
$$
               R(L,\beta)=\beta^{-3/2} F_\beta(L/\beta),
       \qquad F_\beta(u)=\langle B_\beta|A_0 e^{-2\pi uJ}|P^\chi\rangle
$$
with all constant factors including the sign of the width variation absorbed in $A_0$. Here $P^\chi$ is the oriented RR probe cap. Integrating the **width** derivative of the eta first and then taking the limit gives
$$
             \Xi_*(s)=\Theta+\frac1{\sqrt\pi}
                           \int_{1/s}^\infty F_*(u)\,du\pmod1.     \tag{12}
$$
Indeed (10) freezes the caps at every fixed $s$, (2) controls the integrand away from $u=0$ and the RR gap supplies the integrable large-$u$ bound. $F_*$ is computed with $B_*$ in place of $B_\beta$. Differentiating (12) using local real lifts and the limiting heat sum gives
$$
         \operatorname{Tr}D_* e^{-sD_*^2}=-2s^{-3/2}F_*(1/s).
$$
This recovers the signed heat transform without any uniform estimate on a coincident product involving a boundary term in $D_{L_i}$. Together with the positive heat transform it determines all signed multiplicities away from zero. At zero use the ordinary multiplicity. The result retains the ultraviolet phase even if the limiting spectrum has extra exact zeros.

The [checks](checks/infrared.py) test the trace interpolation, Fourier estimates, sign cancellation and sample energy inequalities. They do not test the physical reflection, scale or spin hypotheses. The remaining problem is to realize these closed and annular limits by mutually consistent local boundary operators, and then to connect the resulting object to actual finite magnetic tubes.
