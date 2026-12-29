# Separating a magnetic phase from free radiation

**A test with timelike paths, 29 December 2026.** In the [smooth pair](split-evolution.md), an ordinary photon field could affect a selected phase. This is a serious issue for a single cut, as in [the equal-time cancellation](photon-dressing.md). Here we give measurements that recover the quarter turn despite **arbitrary polynomially bounded free radiation**. We also prove a scalar profile estimate for the underlying separation problem. It supplies a common center for the probes at different radii.

The main idea is to rotate probes in synchrony. Integer powers of their Wilson factors cancel successive spatial moments of a smooth photon wave, keeping the topological turn. Slow motion suppresses high temporal frequencies. The two suppressions can be combined to give a uniform energy estimate. No real lift of a measured phase is used in the product.

## 1. Statements

Use the variables of [the pair construction](split-evolution.md#1-result-and-conventions). The separation is $L$, $\ell=\log L$, the asymptotic scalar length is $v$ and the broken period about the first end is $b=\pm1$. Write $F_*=F_Q-F_B/4$. In the stationary Abelian exterior this is a source-free Maxwell field even through the low-condensate region. It can be changed without changing the solution for the broken field there.

**Classical conclusion.** Keep the stationary broken solution and the exact Abelian reduction in a causal region about the measurement. Allow any smooth free $F_*$ with initial energy there at most $C L^\beta$ for fixed $\beta\ge0$. Then there are timelike two-path circuits in this region, all with scalar modulus tending uniformly to $v$, such that a product of integral powers of their phases on each fixed charge $(Q,B)$ tends to
$$
                         \exp(2\pi\mathrm i Q b/4) .                 \tag{1}
$$
We choose the loop orientation and phase sign as in positive Stokes integration over the missing cap. Each path pair has common spacetime endpoints. All the probes can be selected independently of the free field. The bound is local on an initial ball of radius $L/16$ about the selected point on the sphere. The required region is inside its causal development. For the smooth pair, the ball is far enough from the ends that the stationary equations for the broken field apply there by uniqueness. Changes of the free field must still be compatible with the claimed local reduction. We do not assume that a particular choice extends across both cores.

There are two useful versions.

* At scale $D=L^\alpha$, $0<\alpha<1$, a **fixed finite** set of circuits suffices. The measured scalar tends to $\alpha v$, and the cancellation order $k$ can be any positive integer with $2(k+1)(1-\alpha)>\beta+1$.
* One can let $\alpha$ increase slowly to one while $D/L\to0$, using a growing finite set of circuits. Then the measurements take place at modulus tending to $v$ as in the conclusion. This is a statement about a family of products. It does not force each factor separately to converge to a fixed nontrivial phase.

**Free quantum version.** Keep the broken background classical and allow a free transverse photon in the reduced $1+3$ dimensional Minkowski Fock model. For any normal state with vacuum-subtracted mean energy at most $C L^\beta$, the ordered product approaches (1) in state mean square. A photon number bound can replace the energy bound with the change in §6. This result concerns a specified photon sector. We do not quantize the full six-dimensional theory or the probes.

The geometric estimate in §§2–4 applies more generally to smooth **near minimizers** of the full rigid problem with the regular exterior reduction of [the separation comparison](split-evolution.md#5-separation-cost-against-the-other-gauge-and-scalar-fields). Sections 5–6 use only its application to the stationary Abelian region. The photon result does not control unrelated massive or charged excitations.

## 2. The angular profile forced by the energy

Assume the energy upper bound (1) of [the pair construction](split-evolution.md) including its $O(L/\ell^2)$ tolerance, with the specified regular exterior reduction. Use its scalar
$$
            h=(v-\operatorname{dist}(X,GX_\infty))_+\le |z|
$$
where $z$ is the normal component in the unit broken plane. In the exact Abelian exterior with $|\zeta|\le v$, $h=|\zeta|$ by the inequality and comparison with the vacuum of the same phase. Put $d_L=\log(L/\ell)$. For any fixed small exceptional fraction, on all but at most this fraction of the radii in $[L/4,L/3]$ about the first end, there is a point $y_r$ on the sphere such that
$$
   \left\|h-\frac v{d_L}\log_+\frac{|x-y_r|}{\ell}\right\|_{H^1(S^2)}
                            \le C/\ell .                            \tag{2}
$$
Here $\log_+ s=\max(0,\log s)$ and the sphere is rescaled to unit radius for this norm. The constant can depend on the exceptional fraction. We will also use an estimate for low sets far from the center.

### 2.1. Small mean deficit

Use the good radii in $[2d,L/2]$ about both ends from [the sphere and capacity bounds](split-evolution.md#52-flux-on-a-sphere), with $d=L/\ell^3$. Their total length is $L-O(L/\ell)$. We recall the inputs to make the error budget explicit. With $\epsilon=K/\ell$ for fixed large $K$, let
$$
  w_\epsilon(h)=\sqrt{h^2+\epsilon^2}-\epsilon,\qquad
  e=\mathcal E-\tfrac12|\nabla w_\epsilon(h)|^2 .
$$
Write $e_r=\int_{S_r} e$ and $k_r=\tfrac12\int_{S_r}|F_{\mathcal A}|^2$. The bound at the end of the capacity proof implies $\int e\le C L/\ell^2$. Indeed the positive term there dominates both the magnetic energy and the logarithm of its rescaled square root at large values. On each good sphere there is a probability $\nu_r$ of density at most $C k_r$ relative to area, supported on
$$
                       h\le C(\epsilon+e_r/\epsilon).
$$
Take their integral against $dr$ to be $\nu$. Let $f=w_\epsilon(v)-w_\epsilon(h)$, cut off as in that proof near the inner balls. Then
$$
 \int|\nabla f|^2\le \frac{2\pi v^2 L}{d_L}+O(L/\ell^2),\qquad
 \int f\,d\nu\ge vL-O(L/\ell),\qquad
 I(\nu)\le \frac L{2\pi}d_L+O(L).
$$
Let $U$ be the Newtonian potential of $\nu$ with kernel $1/(4\pi|x-y|)$ and $\lambda=2\pi v/d_L$. Keeping the square in the duality argument gives
$$
                      \int|\nabla(f-\lambda U)|^2\le C L/\ell^2 .    \tag{3}
$$
Consequently, denoting spherical means by bars and summing over both radius families,
$$
                           \int \bar f_r\,dr\le C L/\ell .           \tag{4}
$$
For the error use Sobolev in three dimensions and Hölder against the radial weight $1/(4\pi r^2)$ on a ball of radius $L/2$, with $L^{6/5}$ norm $O(\sqrt L)$. For $U$ the spherical average of $1/|x-y|$ at radius $r$ is $1/\max(r,|y-o|)$ about center $o$, by direct integration. The double integral against $dr\,dr'$ with the same center is $O(L)$, and sources at the other end have distance at least $L/2$ from $o$. Multiplication by $\lambda$ proves (4).

### 2.2. Keeping the angular square

The zero-mean Green function of $-\Delta_{S_r}$ is
$$
                G_r(x,y)=\frac1{2\pi}
                     \left(\log\frac{2r}{|x-y|}-\tfrac12\right).
$$
Indeed in chord distance $s$ the radial area element is $2\pi s\,ds$ and the squared gradient of $s$ is $1-s^2/(4r^2)$. Write $U_r=G_r\nu_r$ and
$$
         a_r=\iint\log_+\frac{|x-y|}{\ell}\,d\nu_r(x)d\nu_r(y).
$$
The average of $\log_+(\ell/|x-y|)$ is at most $C\ell^2 k_r$ by integrating the area bound for chord disks against the density. Thus
$$
     \int_{S_r}|\nabla_S U_r|^2
       \le\frac1{2\pi}\left(d_L+C\ell^2 k_r-a_r\right).
$$
Complete the square on each sphere against $\lambda U_r$. The cross term uses
$$
        \int f\,d\nu_r-\bar f_r
             \ge v-C(\epsilon+e_r/\epsilon)-\bar f_r .
$$
Integrating and using (4) yields
$$
 \int\left[
   \int_{S_r}|\nabla_S(f-\lambda U_r)|^2+
                      \frac{\lambda^2}{2\pi} a_r\right]dr
                        \le C L/\ell^2 .                            \tag{5}
$$
Here the integral of the angular gradients of $f$ squared is bounded by its full Dirichlet integral because the two families are disjoint in volume. The three leading terms cancel by the choice of $\lambda$. The missing radii cost $O(L/\ell^2)$.

After discarding an arbitrarily small fixed fraction in the target interval, (4)–(5) and the energy bounds give simultaneously
$$
 \bar f_r\le C/\ell,\quad e_r\le C/\ell^2,\quad
 \int_{S_r}\mathcal E\le C/\ell,\quad
 a_r\le C,\quad \|\nabla_S(f-\lambda U_r)\|_2\le C/\ell .            \tag{6}
$$
Choose a center $y_r$ with $\int\log_+(|y_r-y|/\ell)\,d\nu_r(y)\le C$ by averaging. No assumptions on how the centers vary with $r$ are needed.

### 2.3. Replacing the probability by one center

Put $g=(2\pi)^{-1}\log(2r/\max(|x-y_r|,\ell))$. By direct integration its mean is bounded and
$$
 \int|\nabla_S g|^2=\frac1{2\pi}
     \left(\log(2r/\ell)-\tfrac12+\ell^2/(8r^2)\right),\qquad
 \int\nabla_S g\cdot\nabla_S U_r
       =\int g\,d\nu_r-\bar g\ge \frac1{2\pi}\log(2r/\ell)-C .
$$
By (6), $\int|\nabla_S U_r|^2\le (2\pi)^{-1}\log(2r/\ell)+C$. Hence $\|\nabla_S(U_r-g)\|_2\le C$. Together with (6) this gives $\|f-\lambda g\|_{H^1(S^2)}\le C/\ell$ by Poincaré and the mean bound. Replacing $f$ by $v-h$ costs $O(1/\ell)$ in the same norm. The value error is bounded by $\epsilon$ and the squared gradient error by $2e$, since $(1-w_\epsilon')^2\le1-(w_\epsilon')^2$. Finally $\log(2r/\ell)=d_L+O(1)$ on the selected interval. This proves (2).

## 3. Low sets away from this center

Fix a sphere satisfying (6) and write $s=|x-y_r|$. Set
$$
                  H=h-\frac v{d_L}\log_+(s/\ell).
$$
For $m\ge0$ let $A$ be a positive-area subset of $\ell e^m\le s\le\ell e^{m+1}$ on this sphere, with area probability $\sigma$. Then
$$
 \left|\int H\,d\sigma\right|
       \le \frac C\ell
            \sqrt{1+m+\log_+(\ell^2/|A|)} .                         \tag{7}
$$
To prove this, first $|\int H\,d\nu_r|\le C/\ell$ by the support condition and center choice in §2. The Green energy of $\sigma-\nu_r$ is at most $C(1+m+\log_+(\ell^2/|A|))$. Indeed in the $\sigma$ self term the inner positive logarithmic excess is bounded by
$$
             \int_0^\infty \min(1,\pi\ell^2 e^{-2t}/|A|)\,dt .
$$
In the $\nu_r$ self term it is bounded by (6). In the mixed term the expected $\log_+(|x-y|/\ell)$ is at most $m+C$ by the triangle inequality and the center choice. The constant part of $G_r$ cancels. Test the zero-mass measure against $H$ by Green duality and use (2). This proves (7).

For $T=\log(D/\ell)$ large, (7) implies
$$
      |\{s\ge D,\ h\le c_0 T/\ell\}|
                          \le C\ell^2\exp(-c T^2)                   \tag{8}
$$
with a sufficiently small fixed $c_0>0$. In each successive annulus $m=T,T+1,\ldots$ the mean of $H$ on that low set has magnitude at least $c'm/\ell$ if the set has positive area. Equation (7) then bounds the area by $C\ell^2\exp(-c''m^2)$. Summation gives (8). The estimate concerns small detector values and leaves room for a long scalar tail.

## 4. Several radii with the same winding

Fix finitely many constants $a_j\ge1$. Suppose $D/\ell\to\infty$ and $D/L\to0$. We can choose one $d_0\in[D,2D]$ such that the circles of chord radii $a_jd_0$ about the same $y_r$ all satisfy
$$
  h=\frac{vT}{d_L}+O\left(\frac{1+\sqrt T}{\ell}\right),\qquad
  \oint \big(|P|+|D_A z|\big)\,ds_{\rm arc}\le C/\ell,              \tag{9}
$$
uniformly along each circle for the first estimate. Here $P$ and $A$ are the components perpendicular and tangent to the split torus from [the normal frames](split-evolution.md#51-the-distance-detector). Constants can depend on the fixed finite list.

Indeed the mean of $H$ on the annulus $a_jD\le s\le 2a_jD$ satisfies (7), with $m=T+\log a_j$. The circular mean varies by $O(1/\ell)$ across this annulus by integrating the radial derivative using (2) and Cauchy–Schwarz with weight $s$. In polar angle $\theta$ around $y_r$ one has
$$
    \int_{a_jD}^{2a_jD}\int_0^{2\pi}
        (|\partial_\theta H|^2+|D_{\mathcal A,\theta}X|^2)
                                  \,d\theta\,\frac{ds}s\le C/\ell^2 .
$$
For the second term the full squared derivative is bounded in each unit direction by twice the residual $e$ plus the squared derivative of $h$ in that direction. The angular part of $h$ equals that of $H$. The polar metric factor is comparable to $s$ on this annulus. Average the sum after changing variables $s=a_j d_0$. On the resulting common circles the one-dimensional oscillation inequality and [the normal frame estimate (8)](split-evolution.md#51-the-distance-detector) prove (9).

In particular $|z|\ge h\ge cT/\ell$ there and $|\oint j_z|\le C/T$ for $j_z=d\arg z+A_B$. Each cap $C_j$ has
$$
           \frac1{2\pi}\int_{C_j} F_{A,B}= b+O(1/T).                \tag{10}
$$
To see this, on the exterior of the cap use a cutoff $\chi(h)$ rising to one from $c_0 T/(2\ell)$ to $c_0 T/\ell$, with $c_0$ decreased so $\chi=1$ on the boundary. As in [the sphere test](split-evolution.md#52-flux-on-a-sphere),
$$
               \int|d\chi\wedge j_z|\le C e_r/((T/\ell)\epsilon)
                                       \le C/T .
$$
Stokes bounds the $\chi$ part of the exterior integral by $C/T$. On the remaining low set use (8) and $|F_{A,B}|\le C(|F_{\mathcal A}|+|D_{\mathcal A}X|^2)$. By (6) its absolute integral is at most $C(\exp(-c'T^2)+1/\ell)$. The full period gives (10). The circle winding in a disk frame is therefore exactly $-b$ for all large $L$, since its difference from this integer is $O(1/T)$.

This proves a common-center, multiple-radius form of [the circular flux result](higgs-circle.md), with the modulus profile as well. For general full fields the projected connection in (10) comes from the split reduction. In a fixed unitary representation the actual spatial parallel transport around these circles differs from the torus transport by $O(1/\ell)$ in operator norm, by integrating $|P|$ in (9) and conjugating by the unperturbed transport. We now specialize to the exactly Abelian spacetime region for the timelike statement.

## 5. A circuit product insensitive to free waves

Take a cancellation order $k\ge1$. Put
$$
     a_j=\sqrt j,\quad c_j=(-1)^{j-1}\binom{k+1}{j}
                    \quad(1\le j\le k+1),\qquad
     N>k,\quad N\equiv1\pmod4 .
$$
Use the circles from §4. In a time interval of length $\tau=L/64$ starting at the initial slice, rotate a regular $N$-gon of probes once about each circle with common angular law $\vartheta(t/\tau)$. Use a smooth nondecreasing function $\vartheta$ from $0$ to $2\pi$ constant near both endpoints. Each probe returns to its own starting spatial point and is compared with the path staying there. All paths are timelike for large $L$ since $D=o(\tau)$ at fixed $k$. They lie within the indicated causal domain. Multiply the two-path Wilson factors with integer power $c_j$ for every probe on circle $j$. We have
$$
             \sum_j c_j=1,\qquad
             \sum_j c_j j^p=0\quad(1\le p\le k)                     \tag{11}
$$
by finite differences.

The fixed broken field contributes $(Q/4+B)b N+O_{k,Q,B}(1/T)$ in turns to this product by (10). Its temporal components can be taken zero. The relation $F_Q=F_*+F_B/4$ holds locally in a ball including all caps. Each potential difference with zero curvature there is a pure gauge. Thus the effect of $F_*$ is the ordinary free Maxwell integral on the closed spacetime contours, multiplied by $Q$. Modulo one the leading broken contribution is exactly $Qb/4$.

### 5.1. Cancellation at each time

Use spatial coordinates centered at $y_r$, with the last axis along the sphere normal. Points on the $j$th circle have
$$
          x_1+\mathrm i x_2=R_j e^{\mathrm i\theta},\qquad x_3=Z_j,
       \quad R_j^2=u_j(1-u_j/(4r^2)),\quad
                       Z_j=-u_j/(2r),\qquad u_j=j d_0^2 .
$$
Here $\theta=\vartheta(t/\tau)+2\pi l/N$ for the $l$th probe. For every spatial polynomial $P$ of degree less than $k$,
$$
                    \sum_{j,l} c_j P(x_{jl})\,d x_{jl}=0           \tag{12}
$$
at each time. To check this use monomials in $x_+=x_1+\mathrm i x_2$, $x_-=\bar x_+$ and $x_3$ of exponents $a,b',c$. Multiplication by $dx_\pm$ gives angular frequency $a-b'\pm1$ of magnitude at most $k$. The polygon sum kills every nonzero frequency, and $dx_3=0$. At zero frequency $a+b'+1=2p$ is even and positive. The remaining radial factor $R_j^{2p} Z_j^c$ is a polynomial in $j$ of degree at most $2p+c\le k$ with no constant term. Equation (11) kills it. In particular the height shift between spherical circles is included in the cancellation.

### 5.2. The Fourier bound

Take radiation gauge for the free wave. The stationary comparison paths have zero spatial integral. For $\rho=|\xi|>0$ define the vector multiplier for either frequency sign
$$
         M_\pm(\xi)=
           \sum_{j,l} c_j\int_0^\tau
                   e^{\mathrm i(\xi\cdot x_{jl}(t)\pm\rho t)}
                                                        d x_{jl}(t).
$$
For every fixed $n$ we have
$$
            |M_\pm(\xi)|\le C_{k,n} D(\rho D)^k(1+\rho\tau)^{-n}.    \tag{13}
$$
When $\rho D\le1$ subtract the spatial Taylor polynomial of degree $k-1$ using (12). In normalized time $t/\tau$ the remainder times the path derivative and each fixed number of its derivatives are bounded by $C_{k,n}D(\rho D)^k$. This follows from the integral Taylor remainder and the smooth common motion, with all spatial derivatives in normalized time bounded by $C_{k,n} D$. The integrand amplitude vanishes near the endpoints, so integration by parts in the temporal exponential proves (13). When $\rho D\ge1$ use the full phase divided by $\rho\tau$. Its normalized-time derivative has magnitude at least $1/2$ for large $L$, and its higher derivatives are bounded. Repeated integration by parts gives $C_{k,n}D(1+\rho\tau)^{-n}$, which suffices.

For a whole-space smooth free wave of energy $E_\gamma$ the spatial potential has Fourier amplitudes $b_\pm(\xi)/\rho$, with $\sum\|b_\pm\|_2^2\le C E_\gamma$ by the divergence constraints and Plancherel. The potential represents the given field up to pure gauge on the measurement domain. By (13) and Cauchy–Schwarz the squared error in turns from the free field is bounded by
$$
       C_Q E_\gamma\sum_\pm\int_{\mathbb R^3}
                            |M_\pm(\xi)|^2\,\frac{d^3\xi}{\rho^2}
             \le C_{k,Q} E_\gamma\,\tau (D/\tau)^{2k+2}.            \tag{14}
$$
The last step integrates in $\rho$, choosing $n>k+1$. The formula applies first to regular Fourier data and then in energy norm. For smooth compactly supported initial field strengths it is also obtained directly by the transverse Fourier potentials.
### 5.3. Locality

It suffices that the smooth free initial field strengths on the ball of radius $L/16$ have energy $E_\gamma$ there and evolve freely in its domain of dependence. Extend each of the magnetic and electric fields as a divergence-free field with energy at most $C E_\gamma$. For a closed spatial two-form $F$ on a ball of radius $R$ about zero use the primitive
$$
                A_i(x)=\int_0^1 s x^j F_{ji}(s x)\,ds .
$$
Its $L^2$ norm is at most $R\|F\|_2\int_0^1 s^{-1/2}ds$ by scaling. Multiply this primitive by a smooth cutoff supported inside the ball, one on the concentric half ball and with derivative $O(1/R)$, then take its exterior derivative. Apply this to the two flux forms. The resulting smooth Maxwell data give the same wave on the paths by finite propagation, since $L/64+O_k(D)<L/32$. This proves (14) with only a constant loss for the local hypothesis. The extension is a device for bounding a field in a ball. It changes no data in the actual solution.

## 6. Free photon fluctuations

Use symmetric Fock space on transverse Fourier vectors with one-particle frequency $\omega=\rho$ and Hamiltonian $d\Gamma(\omega)$, as in the free radiation convention of [the equal-time calculation](photon-quantum.md#2-choice-of-the-quantum-sector) specialized to flat space. Here the probe observable is the Weyl exponential of the linear current pairing. No assumptions about a time-ordered interacting line operator enter. The oscillator vector $g$ of the combined free current is, up to fixed constants, conjugation and choice of frequency sign, the transverse projection of $M_\pm/\sqrt{\rho}$, by the free potential expansion. Include $Q$ and the fixed charge normalization in $g$ so the exponential is $e^{\mathrm i\Phi(g)}$ with $\Phi(g)=a^\dagger(g)+a(g)$. Formula (13) gives
$$
       \|g\|^2\le C_{k,Q}(D/\tau)^{2k+2},\qquad
       \|\omega^{-1/2}g\|^2\le C_{k,Q}\tau(D/\tau)^{2k+2}.            \tag{15}
$$
Both integrals are finite. For each individual path pair the bound with $k=0$ holds by the same integration by parts without any moment cancellation. Smooth timelike motion and agreement with the stationary comparison near the endpoints are important for this ultraviolet estimate.

For a normal state $\varrho$ of mean number $\mathcal N$ and mean energy $\mathcal H$,
$$
  \operatorname{Tr}\varrho\,|e^{\mathrm i\Phi(g)}-1|^2
       \le C_{k,Q}(D/\tau)^{2k+2}
                            (1+\min(\mathcal N,\tau\mathcal H)).     \tag{16}
$$
Indeed the left side is bounded by the field second moment. This is at most $2\|g\|^2+4\langle a^\dagger(g)a(g)\rangle$ by the canonical commutator. On each particle sector Cauchy–Schwarz bounds the latter expectation by either $\|g\|^2\mathcal N$ or $\|\omega^{-1/2}g\|^2\mathcal H$ after summation. These form estimates extend by truncation and mixture. Either one of the two moments can be infinite.

Multiplying the individual Weyl factors in any fixed order with the prescribed integer powers changes the combined exponential only by a scalar phase of size in radians at most $C_{k,Q}(D/\tau)^2$, by the Weyl relations and the individual $k=0$ bounds. This tends to zero. It can also be computed from the free commutator. Including the classical broken factor from §5 proves the asserted ordered-product test.

## 7. Scales and interpretation

For $D=L^\alpha$ and fixed $k$ the deterministic error in the broken phase is $O_{k,Q,B}(1/\ell)$. Equations (14) and (16) prove the claims of §1. A number bound $\mathcal N\le C L^\beta$ only needs $2(k+1)(1-\alpha)>\beta$. For example, even allowing mean energy of order $L$, $k=2$ and $\alpha=1/2$ suffice. One may use a triangle on each of the three radii with weights $3,-3,1$ if the resulting sign reversal is accounted for, or a pentagon for the sign in (1).

For a near-vacuum measurement choose $\alpha_m=1-1/m$ for $m\ge2$, and $k_m=\lceil(\beta+2)m\rceil$. At each fixed $m$ the phase errors tend to zero and the scalar on all circles tends to $\alpha_m v$. Pick increasing thresholds $L_m\to\infty$ so for $L\ge L_m$ all errors for this choice are at most $1/m$ in the respective norms, the scalar differs from $\alpha_m v$ by at most $1/m$ and the largest circle radius divided by $L$ is below $1/m$. This can be done simultaneously for charges bounded by $m$ and energy prefactors bounded by $m$. Use the $m$th choice on $[L_m,L_{m+1})$. This proves the near-vacuum assertion without any uniformity assumption on constants as $k$ increases. In particular a charge-two probe gives limiting factor $-1$. All integer coefficients are applied to phases, with no subtraction of unobservable real winding numbers.

This test rejects cancellation by a regular free field within the energy budget. A non-free current in the measurement region, a change of the broken flux sector, or a deformation of the stationary broken solution need not satisfy the estimate. Convergence for a growing product does not give convergence of every constituent or a universal lifetime theorem. In particular the argument is still short of a claim about interacting quantum gravity.

The [checks](checks/split_circuits.py) verify the Green function and clipped energy, enumerate all monomial cancellations through order 14 and test the phase and scale arithmetic. The continuum bounds and physical applicability require separate review.
