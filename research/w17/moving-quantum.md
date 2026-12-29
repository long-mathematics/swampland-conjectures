# A quantum relative phase for free three-form radiation

**29 December 2026.** Keep the [moving-curve sources and the linear classical response](moving-signal.md) prescribed. Quantize the **homogeneous bulk three-form fluctuations** on the full product with four external spatial coordinates, allowing variation in the $z$ direction. The two probe paths have the [smooth timing](moving-radiation.md#4-removing-the-internal-derivative-loss-by-changing-the-timing) and carry the same fixed smooth internal surface of class $Q$. Write $U$ for the relative coupling operator on the free radiation space. Use the conventional normalization in which a classical reading $p$ in turns gives the scalar $e^{2\pi i p}$.

Take $r=L^{1/8}$, duration $T=L^{1/4}$, and sample uniformly over
$$
                |u|,|z|\le L/16,\qquad 0\le t_0\le L/16 .
$$
Let $\sigma_L$ be any normal Fock state with expected free energy $O(L^2)$ above the vacuum, chosen before the trial parameters. Then
$$
     \mathbb E_{u,z,t_0}\operatorname{Tr}\sigma_L
         |U-e^{2\pi i p(Q)}\mathbf 1|^2=O_Q(L^{-1/2}).               \tag{1}
$$
This includes arbitrary squeezed and correlated states subject to the energy bound. In particular the interference amplitude approaches the stated phase, with modulus approaching one, for all but a vanishing fraction of trials at any fixed tolerance. There is no requirement of a finite expected number of infrared photons.

This addresses quantization of **one field**. The M5 sources still have classical profiles. Neither the existence of quantum states of these sources with the prescribed periods nor a superselection rule for their end charges has been proved. We assume a fixed product metric and do not quantize gravity, the interacting bulk or the particle path.

## 1. Precise free model

Use the transverse oscillator space on $Y=\mathbb R^4\times X$. It is the co-closed subspace of complex square-integrable spatial three-forms, with frequency $\omega=\sqrt{\Delta_Y}$. The orthogonal projection $P$ onto this subspace commutes with $\Delta_Y$. This follows by the Hodge commutation identities, or separately in each internal eigenspace and external Fourier variable. There are no square-integrable zero modes because a zero frequency would require vanishing external momentum. The radiation space is symmetric Fock space over this subspace with energy $d\Gamma(\omega)$.

These conventions quantize the free radiation in temporal and transverse gauge. Classically the co-closed potential and velocity evolve by the wave equation with energy proportional to the sum of their squared norms weighted respectively by $\omega^2$ and one. The oscillator coordinate thus has positive-frequency normalization $(2\omega)^{-1/2}$. For background on ultrastatic free gauge fields see [Finster and Strohmaier, §§4–5](https://arxiv.org/pdf/1307.1632v6). We specify the oscillator model directly and use only its commutation relations.

Let $a^\dagger(f),a(f)$ be creation and annihilation, with $[a(f),a^\dagger(f)]=\|f\|^2$. Write $\Phi(f)=a^\dagger(f)+a(f)$. In the linear coupling the relative operator is
$$
                     U=e^{2\pi i p_{\rm cl}}e^{i g\Phi(f)}           \tag{2}
$$
with a fixed real coupling $g$, where $p_{\rm cl}$ is the actual finite-length prescribed spacetime phase in turns. Choose a real orthonormal basis $\alpha_j$ of internal two-form eigenmodes of eigenvalues $m_j^2$ and put $c_j=\int_\Sigma\alpha_j$ on the fixed representative. Before applying $P$, the one-particle smearing $f$ has support only in external degree one and internal degree two. Its coefficients there, up to conventional Fourier constants and simultaneous conjugation, are
$$
  e^{i(k u+h z-\omega t_0)}
     \frac{c_j K(\omega,\zeta)}{\sqrt{2\omega}},
 \qquad
       \omega^2=k^2+h^2+|\zeta|^2+m_j^2 .                           \tag{3}
$$
Here $k,h$ are longitudinal frequencies and $\zeta$ has the two transverse components. The transverse vector $K$ is the integral of the two signed velocities against the half-wave, as in [the multiplier estimate](moving-radiation.md#2-a-spacetime-estimate-at-a-single-radius). It has zero components in the other directions. The projection cannot increase the relevant norms. For an internal surface the functional obeys $\sum |c_j|^2(1+m_j^2)^{-s}<\infty$ for sufficiently large fixed $s$, directly by Sobolev embedding and finite area.

## 2. Vacuum variance and time ordering

For a smooth start and finish, $|K|\le C_n r\min(\omega T,(1+\omega T)^{-n})$ for every $n$. The individual path smearings satisfy the same high-frequency estimate and the weaker low-frequency bound $C r$. Thus
$$
       \|f\|^2
       \le C_n r^2\sum_j |c_j|^2
            \int_{\mathbb R^4}
            \frac{(1+T\sqrt{|p|^2+m_j^2})^{-2n}}
                 {\sqrt{|p|^2+m_j^2}}\,d^4p
       \le C_\Sigma r^2 T^{-3}.                                    \tag{4}
$$
For the last inequality allocate $2s$ powers of decay to bound by $(1+m_j^2)^{-s}$ at $T\ge1$. Use $|p|^{-1}$ for the remaining denominator, rescale $p$ by $T$ and take $2n-2s>3$. This includes the massless modes. Both individual paths define oscillator smearings, and the stronger low-frequency bound for the difference also gives $f/\sqrt\omega$ square-integrable.

For clarity (2) can also be obtained from the relative product of the time-ordered evolutions in this linear model. Use smooth reflection-invariant spatial spectral cutoffs first. A time-dependent linear oscillator coupling has evolution a Weyl operator times a scalar phase from commutators. This follows by multiplying the time slices with the Weyl relations, since every commutator of the linear generators is a scalar. Reflection of $y$ is a unitary involution on the one-particle space, commutes with the projection and frequency, and interchanges the two time-dependent couplings. Their scalar ordering phases agree. The cross phase in the relative product vanishes because the inner product of a vector with its reflection is real. Consequently the product gives the Weyl operator for the **difference**. The prescribed classical phases multiply separately. If instantaneous Coulomb self-energies of the two regulated test sources are included, they agree under the same reflection, with the same static continuations of the paths outside the trial. The argument imposes no reflection symmetry on the radiation state. Removing the common cutoffs in the relative product is justified by (4) and strong continuity of Weyl operators. It does not require finite unregularized self-energies on the separate paths.

## 3. An energy estimate uniform in the state

For a one-particle vector $b$, use Plancherel in the three variables $u,z,t_0$. At fixed $k,h,j$, use $d^2\zeta=\omega\,d\omega\,d\theta$ as in the classical estimate. The projection in (3) can be moved to $b$. For each $(k,h,\omega)$ the squared absolute transformed pairing is bounded by a constant times
$$
   \omega\left(\sum_{m_j^2\le\omega^2-k^2-h^2}|c_j|^2
                 \int |K|^2d\theta\right)
               \left(\sum_j\int |b_j|^2d\theta\right),               \tag{5}
$$
where only available frequencies are used and the $b_j$ denote transverse components of the projected vector. This is Cauchy–Schwarz on the common shell, including the sum over all internal modes. The energy weight in these variables is $\omega^2$. Since $\sum_{m_j\le\omega}|c_j|^2\le C_\Sigma(1+\omega^2)^s$, the ratio of weights in (5) is bounded by
$$
      C_{n,\Sigma} r^2
        \sup_{\omega>0}\frac{(1+\omega^2)^s
             \min((\omega T)^2,(1+\omega T)^{-2n})}{\omega}
                                \le C_\Sigma r^2 T .
$$
Use $T\ge1$ and $n>s+1$. Thus
$$
      \int |\langle f,b\rangle|^2\,du\,dz\,dt_0
                           \le C_\Sigma r^2 T\|\sqrt\omega b\|^2.     \tag{6}
$$
The same argument applies with a Hilbert space of spectator variables. Apply (6) to one variable of each number sector, integrate the others and multiply by that sector's particle number. Summing gives for vectors of finite expected energy
$$
      \int\|a(f)\Psi\|^2\,du\,dz\,dt_0
            \le C_\Sigma r^2 T\langle\Psi,d\Gamma(\omega)\Psi\rangle .
$$
One may first use finite number and frequency truncations, then pass to the energy form domain. The commutation relation gives
$$
       \|\Phi(f)\Psi\|^2\le4\|a(f)\Psi\|^2+2\|f\|^2\|\Psi\|^2 .
$$
By spectral calculus the squared norm of $(e^{ig\Phi(f)}-1)\Psi$ is at most $g^2\|\Phi(f)\Psi\|^2$. Use a convex sum for normal mixed states. After dividing by the sampling volume, of order $L^3$, the quantum error in mean square is bounded by
$$
              C\left(\frac{r^2 T}{L}+\frac{r^2}{T^3}\right) .         \tag{7}
$$
Both terms are $O(L^{-1/2})$. The deterministic error in turns is $O_Q(r^2/L+rT/L+L^2e^{-\epsilon r})$ by the [late-start estimate](moving-radiation.md#1-starting-the-unperturbed-experiment-later) and the smooth timing. Its square is smaller. This proves (1).

In particular the phase in this model cannot be explained by a finely chosen free initial pulse of the same energy order. This says nothing about the probability of the assumed brane profiles in an actual quantum state. A statement about an external current coupled to oscillators must be distinguished from a spectrum of dynamical ends. The [checks](checks/moving_quantum.py) test the shell bound, reflection phases, bosonic energy estimate and scaling.
