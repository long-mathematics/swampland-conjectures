# A variational bound on absorption with no gap

**A sufficient condition for the electric exclusion test.** The [forward-angle argument](forward.md) asks whether a whole tower of low-energy intermediate states can hide a particle at the shortest extra charge in the order-five island. In a light-front model the relevant absorption integral is bounded by a second derivative of the mass-squared **operator** on the proposed state, even at a continuum threshold. The operator derivative must include the contact term. Knowing the mass as a function of the dilaton is insufficient.

This gives a test for arbitrarily many inelastic channels. It requires a coupling to a time-dependent null source of the form in §2 and a separate estimate on the remaining channels. In particular it would be incorrect to assume a finite total forward cross section for gravity in six dimensions. The argument below does not establish the matching or the neutral-channel bound for the actual compactification.

## 1. Variational inequality

Let $K(u)$ be a family of mass-squared operators at fixed charge, for real dilaton displacement $u$ in an interval about zero. Suppose
$$
              K(u)\ge E(u) I,\qquad E(0)=M^2,\qquad K(0)X=M^2 X
$$
with $\|X\|=1$. In the application $E$ is the squared supersymmetry lower bound. **There is no assumption of saturation for $u\ne0$.** Use a common form domain with twice differentiable matrix elements on a form core containing $X$. Write $H=K(0)-M^2$, $J=K'(0)$ and assume $JX$ is represented by a vector. Then
$$
 \begin{aligned}
   \Pi_{\ker H}JX&=E'(0)X,\\
   \int_{(0,\infty)}\frac{d\langle JX,\Pi_\lambda JX\rangle}{\lambda}
       &\le \frac12\left(\langle X,K''(0)X\rangle-E''(0)\right).
 \end{aligned}
 \tag{1}
$$
Here $\Pi$ denotes the spectral resolution of $H$. In particular the weighted integral is finite even if positive energies accumulate at zero.

**Proof.** Apply positivity of $K(u)-E(u)$ to $X+uY$. The linear term vanishes by the two-sided minimum. At quadratic order this gives
$$
  0\le \langle Y,HY\rangle
               +2\operatorname{Re}\langle Y,(J-E'(0))X\rangle
               +\tfrac12\big(\langle X,K''(0)X\rangle-E''(0)\big)
$$
for arbitrary $Y$ on the core and then on the form domain by density. Varying kernel vectors gives the first line. Insert $Y=-{\bf1}_{[\epsilon,L]}(H)H^{-1}JX$ with the spectral inverse restricted to that interval. Take $\epsilon\downarrow0$, $L\uparrow\infty$ by monotone convergence. This proves (1) without differentiating the eigenvector. One can equivalently use only test vectors of bounded positive spectrum to bound a specified part of the integral.

For comparison with second-order Feynman–Hellmann calculations for Compton amplitudes see [Can et al., §III](https://arxiv.org/pdf/2007.01523v2). Their external-field and kinematic assumptions differ from the null source used here.

## 2. Precisely which absorptive contributions are bounded

Take $p^\pm=(p^0\pm p^5)/\sqrt2$, $p^2=2p^+p^--|p_\perp|^2$, and a massless incoming scalar with $k^+=0$, $k_\perp=0$ and $k^->0$. It has a spatially constant profile on a slice of constant $x^+$. The intermediate mass-squared increment at fixed $p^+,p_\perp$ is
$$
                    T=2p^+ k^-=M^2 r .
$$
Suppose the linear perturbation of the light-front Hamiltonian by this source is $u(x^+)J/(2p^+)$ with $u=\kappa_g\phi/2$. This is an assumption about the physical vertex, including its zero-mode prescription. A coupling to $\partial_+u$, nonlocal dependence on $x^+$ or additional terms from gravitational constraints must be checked separately. In the normalized amplitude of [the scattering calculation](compton.md#2-spin-and-the-soft-coefficient), the corresponding direct pole term is
$$
       -\frac1{M^2}\int\frac{d\langle JX,\Pi_\lambda JX\rangle}
                                      {T-\lambda+i0}.
 \tag{2}
$$
Indeed the light-front energy denominator is $(T-\lambda+i0)/(2p^+)$, the two vertices supply $(\kappa_g/2)^2/(2p^+)^2$, and conversion of the target matrix element to covariant normalization gives $2p^+$. The sign is that of a positive imaginary part. A scalar transition with mass-squared vertex $j$ gives the residue $-|j|^2/M^2$, fixing conventions. The endpoint at zero is excluded in all positive-energy integrals.

It suffices to have a rotation-invariant collection of intermediate channels whose forward absorptive measure is bounded by that of (2), averaged over the target polarizations. Denote their contribution by $P_g^{\rm mat}$. Assume positivity of the intermediate-state sum on the elastic scattering sphere. Then for every $R>0$ and every angle,
$$
 \left|\int_0^R P_g^{\rm mat}(r,1-2v)\frac{dr}{r}\right|
  \le \int_0^R P_g^{\rm mat}(r,1)\frac{dr}{r}
  \le \frac{\pi}{2M^2}\left(\overline{\langle K''(0)\rangle}-E''(0)\right).
 \tag{3}
$$
The bar is the normalized spin average. For the first step express each cut as an inner product of amplitudes into that common set of intermediate states at fixed total energy. The initial and final directions have the same diagonal norm after the spin sum by rotations. The spin transport in §2 of the scattering calculation is an isometry for physical elastic kinematics. Thus Cauchy–Schwarz gives the first inequality, including for measures using a common dominating measure. The second follows from (1), since $dr/r=dT/T$.

Define $D_g=(\overline{\langle K''(0)\rangle}-E''(0))/M^2$. On the angular interval in [the forward test](forward.md) the contribution of these channels to its norm is at most
$$
        \frac{\pi}{2}\left(\int_0^{3/4}v(1-v)\,dv\right)^{1/2}D_g
                      =\frac{3\pi}{16}D_g .
 \tag{4}
$$
If the remaining channels have uniformly bounded norm there, the crossing hypotheses force $D_g\to\infty$. This conclusion holds with no cutoff on the number or angular momenta of the matched channels.

It is important to use a legitimate channel split or a proved measure inequality. Subtracting a Born term inside an absolute square does not preserve positivity of the difference. In particular the real forward gravitational pole leads to a logarithmically divergent **diagonal** two-body cut in six dimensions. Its off-diagonal estimate in [§4 of the forward test](forward.md#4-comparison-with-weak-scattering) is square integrable. The finite diagonal bound (3) cannot be applied wholesale to that cut.

## 3. What a positive mass decomposition would buy

Assume, on the relevant domain, $K(u)=\sum_i e^{c_i u} K_i$ with $K_i\ge0$, $c_-\le c_i\le c_+$, and $E(u)=M^2 e^{a u}$. Treat finite sums, or absolutely differentiable positive integrals with bounded exponents. The numbers $\langle X,K_i X\rangle/M^2$ are probabilities with mean exponent $a$, by the first variation. Thus
$$
 0\le D_g=\overline{\operatorname{Var}(c_i)}
                \le (a-c_-)(c_+-a) .
$$
The last inequality follows by averaging $(c_i-c_-)(c_+-c_i)\ge0$. At an extreme exponent every term with a different exponent separately annihilates the proposed state in form sense. A mandatory positive cost with such an exponent would already exclude saturation.

Positivity of individual exponent coefficients is much stronger than positivity of the full Hamiltonian. In particular there is no justification here for splitting the energy of an interacting D-brane state plus gravitational field into positive terms with those dilaton powers. More generally, a uniform bound on $\langle X,K''(0)X\rangle/M^2$ suffices if $E''(0)/M^2$ is bounded. Both the second derivative and the matching to the incoming scalar use the same identification of Hilbert spaces as $u$ varies. A change of basis depending on $u$ can introduce a time-derivative coupling.

## 4. Threshold and angular controls

**Threshold.** On $\mathbb C\oplus L^2(0,1)$ let $K(u)$ be $E(u)I$ plus the positive form
$$
      \int_0^1\big|\sqrt\lambda\,Y(\lambda)+u X\big|^2\,d\lambda
                  \quad\text{on }(X,Y).
$$
At zero the ground vector $(1,0)$ has transition function $\sqrt\lambda$. Both sides of the second line of (1) equal one. At nonzero displacement the formal correction $-u/\sqrt\lambda$ is not square integrable. Thus (1) can be sharp at a spectral threshold even when the ground vector does not persist.

**Angular control.** A divergent contact can produce positive transition kernels with precisely the dangerous forward behavior. Write
$$
   p_j(z)=C_j^{3/2}(z)/C_j^{3/2}(1),\qquad
   G_\rho(z)=\sum_{j\ge0}(2j+3)\rho^j p_j(z),\qquad 0<\rho<1 .
$$
Here $C_j^{3/2}$ are Gegenbauer polynomials. Each $p_j(n\cdot n')$ is the Gram kernel of unit-normalized degree-$j$ spherical harmonics on $S^4$, by the addition formula. Thus $G_\rho$ is positive as a kernel and $G_\rho(1)=(3-\rho)/(1-\rho)^2$. On compact subintervals of $-1<z<1$,
$$
               G_\rho(z)\longrightarrow \frac{2}{1-z}
                   \qquad(\rho\uparrow1).
$$
Indeed $C_j^{3/2}=P_{j+1}'$ with $P_i$ the ordinary Legendre polynomial. Integration by parts gives $\int_{-1}^1 2(1+z) C_j^{3/2}(z)\,dz=4$. The squared norm of $C_j^{3/2}$ in $(1-z^2)dz$ is $2(j+1)(j+2)/(2j+3)$. These are exactly the coefficients above, and the Abel sum is the Poisson integral on the ball. The boundary function is integrable and smooth away from the pole, giving local uniform convergence. The squared norm of $G_\rho(1-2v)$ in $v(1-v)dv$ on $[0,1]$ is
$$
        \sum_{j\ge0}\frac{(2j+3)\rho^{2j}}{(j+1)(j+2)},
$$
which diverges logarithmically.
For an explicit positive model choose vectors $f(n)$ with Gram kernel $G_\rho$, a common positive mass-squared increment $\Delta$, and $h(n)=M\sqrt{\Delta/2}\,f(n)$. For each incidence direction use $E(u)I$ plus the quadratic form
$$
             \left\|\sqrt{\Delta}\,Y+
                        \frac{u}{\sqrt{\Delta}}h(n)X\right\|^2 .
$$
The operators at $u=0$ coincide and rotation of $n$ gives unitary conjugacy at every $u$. The transition vectors are $h(n)$. The diagonal susceptibility in (1) is $M^2G_\rho(1)/2$ and the integrated pole cut between directions is $\pi G_\rho(n\cdot n')/2$. This is the normalization of the evading shape in [the angular control](compton.md#5-allowing-growing-strengths-and-testing-the-obstruction). At every displacement the lower eigenvalue still equals $E(u)$ exactly. This family checks the sharpness of the positive-kernel and variational steps. It supplies no local relativistic vertices, crossing prescription or full unitary S-matrix.

The [checks](checks/response.py) test the weighted spectral inequality, the exponent bound, the Gegenbauer coefficients and the distinction between operator and eigenvalue derivatives.
