# Nonlinear departure from a half-turn tube

**A second family in the rigid K3 model, 29 December 2026.** We construct a smooth pair with a straight stationary middle, then an exact nonlinear perturbation that puts a fixed fraction of the magnetic energy scale into electric fields. This tests whether [the linear instability](k3-half.md) can lead to a physical departure on a relevant timescale. We use a different stationary exterior so that the growth can be followed nonlinearly.

## 1. Statement

Use the gauge model and units of [the two K3 walls](k3-half.md#3-the-charged-plane-and-its-partner), with two membrane directions suppressed, fixed $\kappa,\lambda,v>0$ and $L$ the separation in the remaining three-space. Write $\ell=\log L$. There exist smooth initial data with zero momenta, no imposed sources, vacuum modulus $v$ at infinity and
$$
 E=\frac{8\pi v^2L}{\ell-\log\ell}+O(L/\ell^2),\qquad
                       E_{\rm mag}\asymp L/\ell^2 .                 \tag{1}
$$
In their evolution a timelike test in the middle at radius $L/\ell$ measures the simultaneous half turn of [the centerless model](k3-half.md#4-smooth-data-and-the-measured-rotation), at scalar magnitudes tending to $v$.

For each fixed $P>0$ and fixed integer Sobolev order $m\ge4$ there are smooth initial perturbations of size at most $L^{-P}$ in $H^m$ for displacements and $H^{m-1}$ for velocities in a common frame on the support. They satisfy the full nonlinear Gauss equations. At a time $t_P=O_P(\ell^2)$ the perturbed evolution satisfies
$$
        \int_{\{|z|\le cL,\ |x|\le C\ell\}}
                   |F_{0i}|^2\,d^2x\,dz \ \ge\ c' L/\ell^2,         \tag{2}
$$
where $x$ is the transverse two-vector, $z$ the direction along the segment and the sum uses the positive gauge metric. The reference field is stationary throughout this region up to that time. The constants in (2) can be fixed independently of $P$. The growth is detectable in curvature and occurs while the distant meridian is still unchanged by causality. This is a nonlinear instability relative to the magnetic energy scale. The dominant scalar-gradient energy in (1) is larger. No conclusion about subsequent destruction of the half turn is needed for (2).

## 2. A stationary logarithmic solution on the plane

Use the exact Abelian sector of [the energy (4)](k3-half.md#3-the-charged-plane-and-its-partner). In polar coordinates take
$$
        \zeta=f(r)e^{\mathrm i\theta},\qquad s=s(r),\qquad
            a_-=-(1-b(r))\,d\theta,\qquad a_+=0 .
$$
We need a regular core with logarithmic scalar growth, to be stopped at finite distance when making the pair. With the angular factor $2\pi$ removed, the energy integrand against $dr$ is
$$
  \mathcal H=\frac{\kappa b'^2}{2r}+r(f'^2+3s'^2)
                         +\frac{b^2 f^2}r+\lambda r(f^2-s^2)^2 .
$$
Take $b(0)=1$. In place of the divergent energy minimize
$$
 \mathcal J=\int_0^1\mathcal H\,dr+\int_1^\infty\mathcal H_v\,dr
                                     -2v(f(1)+3s(1)),               \tag{3}
$$
where $\mathcal H_v$ replaces $f',s'$ in the radial scalar terms by $f'-v/r,s'-v/r$. The boundary term makes the compactly supported first variation exactly that of the original energy. Use locally absolutely continuous profiles on $(0,\infty)$ with the indicated trace of $b$ and finite nonnegative integrals. This class is nonempty by joining constant core data with $b=0,\ f=s=v\log r+C$ at large $r$.

Let $M$ denote the sum of the nonnegative integrals. Then $|1-b(r)|\le C r\sqrt M$ by Cauchy–Schwarz. Take $a=c/\sqrt{1+M}<1/2$ with $c$ small. On $[a/2,a]$ we have $b\ge1/2$ and thus $|f|\le C\sqrt M$ somewhere by the angular energy. Integrating $f'$ to radius one gives $|f(1)|\le C\sqrt{M\log(2+M)}$. On $[1,2]$ the radial terms bound the variation of both scalars by $C(1+\sqrt M)$, and somewhere $|s^2-f^2|\le C\sqrt M$ by the potential. Thus $|s(1)|\le C(1+\sqrt{M\log(2+M)})$ as well. This proves coercivity in $M$.

A minimizing sequence has locally bounded $H^1$ norms on every compact subinterval away from zero. Local uniform convergence along a subsequence and weak lower semicontinuity on subintervals give a minimizer, with the trace at zero retained by the bound on $b$. Clamp $b$ to $[0,1]$. Finite $M$ implies both scalars equal $v\log r+O(1+\sqrt{\log r})$ near infinity, by Cauchy–Schwarz. Hence taking their absolute values changes them only on a bounded interval and leaves (3) unchanged by its boundary subtraction. Take both nonnegative. These choices are still minimizers among unrestricted profiles, so the equations hold without obstacle terms:
$$
 \begin{split}
       b''-b'/r &=2f^2 b/\kappa,\\
       f''+f'/r &=b^2 f/r^2+2\lambda(f^2-s^2)f,\\
       s''+s'/r &=(2\lambda/3)(s^2-f^2)s .                          \tag{4}
 \end{split}
$$
The angular ansatz solves all Abelian equations off zero, since the phase and radial current equations hold identically. At zero the connection is locally $H^1$ in the displayed Coulomb gauge. Indeed $\int_0^1(1-b)^2/r^3\,dr\le C\int_0^1 b'^2/r\,dr$ by integration by parts, using $1-b=o(r)$ there. The scalar $f e^{\mathrm i\theta}$ is locally $H^1$ by $b\ge1/2$ near zero and the radial energy. For $s$ the radial gradient bound gives at most square-root logarithmic growth, sufficient for $L^2$. A logarithmic cutoff at the point has gradient norm tending to zero. Testing first off the point then taking this limit gives the weak equations on the disk. All products with undifferentiated fields are locally integrable by two-dimensional Sobolev embedding. In Coulomb gauge the equations are Poisson equations with right sides locally in $L^p$ for $1<p<2$ by the same embedding. Elliptic bootstrapping gives smoothness. In particular $f(0)=0$, $b=1+O(r^2)$ and $s(0)>0$ by Harnack. The three functions are strictly positive for $r>0$ by uniqueness or the strong maximum principle.

**The tail.** For every fixed $a>0$, $b=O(e^{-ar})$ by comparison in the first equation on an exterior interval, where $2f^2/\kappa\to\infty$. One can add $\delta e^{ar}$ to the supersolution at large radius and then send $\delta$ to zero. The difference $w=f-s$ satisfies
$$
       (\Delta-2\lambda(f+s)(f+s/3))w=b^2 f/r^2 .
$$
The same barriers for both signs give $w=O(e^{-ar})$ for every fixed $a$, since the right side decays faster than any fixed exponential. The maximum principle now gives $w<0$ throughout. Integrating $(r s')'$ gives a limiting logarithmic slope, necessarily $v$ by the preliminary growth bound. Consequently
$$
           f(r),s(r)=v\log r+C_*+O(e^{-ar}),\qquad b=O(e^{-ar}),     \tag{5}
$$
with the **same** $C_*$, for each fixed $a$. The remainders have the same estimates after any fixed number of differentiations, by the equations or local one-dimensional derivative bounds and then differentiation.

There is a normalization check independent of the variational argument. In $t=\log r$ let $M_b=\kappa e^{-2t}\dot b^2/2$ and $V_b=\lambda e^{2t}(f^2-s^2)^2$. Equations (4) give
$$
   \frac d{dt}(M_b+\dot f^2+3\dot s^2-b^2 f^2-V_b)=2(M_b-V_b),
                        \qquad \int_\mathbb R(M_b-V_b)\,dt=2v^2 .   \tag{6}
$$
The right identity follows from regularity at the origin and (5). In particular the magnetic energy per unit length is positive and finite before rescaling.

## 3. A negative physical eigenmode

We use a larger exact reduction. Keep the quaternionic plane
$$
                       B=R(\zeta)+R(\eta)Y_0
$$
of [the earlier variation](k3-half.md#3-the-charged-plane-and-its-partner), now with **all** left plane $SU(2)$ gauge fields and the right real plane $SO(2)$ gauge field. Keep $S=T=\operatorname{diag}(B,s I_6)$ with $s$ real. This enlarged system closes. Left multiplication by the three skew quaternion units and right multiplication by $J$ preserve the quaternion span. The left kinetic current is an imaginary quaternion, since it takes the skew-Hermitian part of a quaternion product. The two contributions on the right project to its real skew part because the two right actions differ by conjugation. This leaves just $J$. The spectator blocks have zero current. The second moment map is zero and the first gives the radial potential gradient already computed. This proves closure of every equation, including Gauss. The gauge and kinetic metrics below are inherited from this system.

Let $U_*=(A_*,X_*)$ be the stationary solution of §2. A compactly supported variation of $\eta$ alone has quadratic energy
$$
                \int_{\mathbb R^2}|\nabla\eta|^2
                             +2\lambda(f^2-s^2)|\eta|^2 .
$$
The free combination of the two potentials is zero. Since $f<s$, a test equal to one on a fixed disk and tapering to zero logarithmically on a sufficiently large annulus is strictly negative. Smooth approximation preserves the sign.

Write $\mathcal L$ for the Hessian of the energy in kinetic units, $G$ for the infinitesimal gauge action $G\xi=(-D_{A_*}\xi,\xi X_*)$ and $H=\mathcal L+GG^*$. Use the gauge inner product giving the same leading coefficient for $G^*$ as for the connection divergence in kinetic units. Gauge invariance and stationarity imply $\mathcal L G=0$ and $G^*\mathcal L=0$ as differential identities. We record details of the spectral argument because $X_*$ is unbounded and the temporal-gauge Hessian itself is degenerate.

* The quadratic form of $\mathcal L$ is the sum of the squared linearized curvature and scalar gradient, a nonnegative moment-map derivative square, and zeroth-order terms bounded in norm by $C(|F_*|+|D_{A_*}X_*|+|f^2-s^2|)$. This follows by differentiating the squares in the energy twice. This bound is bounded globally and tends to zero at infinity. For $H$ the additional gauge square completes the connection derivatives to the full covariant gradient up to curvature terms. The mixed terms between $\nabla X_{\rm var}$ and $A_{\rm var}X_*$ cancel after integration by parts against the mixed terms of $\|-D_{A_*}^* A_{\rm var}+\rho_*^* X_{\rm var}\|^2$, where $\rho_*\xi=\xi X_*$. The leftover uses $D_{A_*}X_*$. Thus $H$ has scalar principal part $-\Delta$, bounded first-order coefficients and zeroth-order coefficients growing at most as $C(1+\log(2+r))^2$. All fixed derivatives satisfy these upper bounds. As a form $H$ bounds the squared covariant gradient below up to the same decaying zeroth-order error.
* For $0<\delta\le1$ use the Friedrichs operator $H_\delta=\mathcal L+\delta GG^*$ on the plane. Its form dominates $\delta$ times the squared covariant gradient up to a bounded decaying error by the two estimates just given. Hence the negative spectrum below each fixed negative threshold is discrete. Indeed an orthonormal sequence in such a spectral subspace would be bounded in $H^1$, converge locally in $L^2$ to zero along a subsequence, and have vanishing pairing with the decaying error. For small $\delta$ the compact test above is still negative. A negative eigenvector $u$ with eigenvalue $-\omega^2$ has $G^*u\in L^2$ by the form bound on $\mathcal L$ and is smooth locally by ellipticity. Applying $G^*$ gives $(\delta G^*G+\omega^2)G^*u=0$. Testing with expanding cutoffs shows $G^*u=0$, since the cutoff error is at most $C R^{-2}\|G^*u\|_2^2$ on radius $R$. Therefore $u$ is also a negative eigenvector of $H$. To justify membership in its form domain, the two form norms after adding a fixed large mass are equivalent at fixed $\delta>0$ by the lower bound on $\mathcal L$.
* Choose a real eigenvector $u_1$ at the bottom $-\sigma^2<0$ of $H$. The same argument gives $G^*u_1=0$. It decays exponentially in every fixed Sobolev order. Indeed outside a large disk the lower bound on the form is at least $-\sigma^2/4$ times the squared norm there. Testing the eigenvalue equation with a squared truncated exponential weight times an exterior cutoff costs just the squared gradient of the weight times $|u_1|^2$, since $H$ is of connection Laplace type. Take the exponent small compared with $\sigma$ and pass to the limit. Local elliptic estimates on unit balls lose at most fixed powers of $1+\log(2+r)$, absorbed by decreasing the exponent.

The connection component of $u_1$ is nonzero. Otherwise $G^*u_1=0$ would make the plane scalar variation pointwise radial where $f>0$, since the left $SU(2)$ acts transitively on its unit sphere. Write this variation and the spectator variation as real $u,w$ in the radial scalar directions. Their quadratic form off the origin equals
$$
        \int f^2|\nabla(u/f)|^2+3s^2|\nabla(w/s)|^2
                                   +4\lambda(fu-sw)^2 .
$$
This follows by integration by parts using (4), including the $b^2/r^2$ term. It is nonnegative. Apply this first after cutting off the eigenvector at zero and infinity and then pass to the limit of the original quadratic forms using smoothness, the logarithmic point cutoff and decay. This contradicts the negative eigenvalue. In particular time evolution of the mode produces an electric field.

## 4. An exact solution approaching the stationary one in the past

In temporal gauge write the displacement as $u$ and put
$$
      \ddot u+\mathcal L u=N(u),\qquad
                         (G+B(u))^*\dot u=0 .                       \tag{7}
$$
Here $N$ is minus the nonlinear remainder of the energy gradient, a sum of quadratic and cubic terms in $u$ with at most one spatial derivative. The coefficients and fixed derivatives grow at most polynomially in $\log(2+r)$. The linear map $B(u)$ is the change in the infinitesimal gauge action, so $B(u)^*w=-B(w)^*u$ by skew symmetry. Gauge invariance gives the exact identity
$$
                  (G+B(u))^*(\mathcal L u-N(u))=0 .                 \tag{8}
$$
All gradients use the kinetic inner product.

We construct a convergent series
$$
             u=\sum_{n\ge1} q^n u_n,\qquad q=q_0 e^{\sigma t},
$$
for small $|q|$, starting with the eigenvector of §3. For $n\ge2$ write $N_n$ for the coefficient of $q^n$ in $N(u)$ and put
$$
      c_n=-\frac1n\sum_{a+b=n,\ a,b\ge1} b\,B(u_a)^*u_b .
$$
These depend only on preceding coefficients. Define
$$
            u_n=(H+n^2\sigma^2)^{-1}(N_n+G c_n).                    \tag{9}
$$
The inverse exists by the choice of the bottom eigenvalue. We verify the constraint rather than assuming it is permissible to replace $\mathcal L$ by its elliptic modification. By (8) and the evolution equations already established at lower orders,
$$
    G^*N_n=-\sigma^2\sum_{a+b=n} b^2 B(u_a)^*u_b=n^2\sigma^2 c_n .
$$
The missing $ab$ term sums to zero by skew symmetry. Applying $G^*$ in (9) therefore gives
$$
             (G^*G+n^2\sigma^2)(G^*u_n-c_n)=0 .
$$
The cutoff argument of §3 gives $G^*u_n=c_n$. Consequently (9) solves both equations of (7) at order $n$.

**Convergence.** Fix an integer $m\ge4$ and use $H^m_\gamma$ with weight $\exp(\gamma\langle x\rangle)$, where $\langle x\rangle=(1+|x|^2)^{1/2}$. Choose $\gamma>0$ small enough for the first eigenvector. Uniformly in $n\ge2$,
$$
     \|(H+n^2\sigma^2)^{-1}F\|_{H^m_\gamma}
                       \le C_m\|F\|_{H^{m-2}_{3\gamma/2}} .          \tag{10}
$$
Here is a proof allowing the spatial growth of the coefficients.

1. With $u$ the resolvent output, test against $W^2u$ with $W$ a bounded truncation of the stronger exponential weight. The real form identity gives the form on $Wu$ minus $\||dW|u\|_2^2$. The spectral lower bound on $H+n^2\sigma^2$ is $(n^2-1)\sigma^2$. Taking $3\gamma/2$ sufficiently small absorbs the weight cost. The form gradient bound also gives the weighted $H^1$ estimate, since $A_*$ is bounded. Remove the truncation.
2. To increase derivative order from $j$ to $j+1$, $1\le j<m$, use unit-ball cutoffs translated on a fixed grid, with slightly larger balls of bounded overlap. Write the localized equation with $-\Delta+n^2\sigma^2$ on the left. Its Fourier multiplier inverse maps $H^{j-1}$ to $H^{j+1}$ with a uniform bound. Commutators with the cutoff are first order and do not involve $n$. The other terms on the right use only $j$ derivatives of $u$, with at most polynomial logarithmic losses on each ball. Sum the squared estimates with a slightly smaller weight exponent at each step, using the margin from $3\gamma/2$ to $\gamma$. This proves (10).

Every product in $N_n+Gc_n$ uses at least two factors, and $b/n\le1$. The two input weights leave room to absorb all coefficient growth. Sobolev multiplication and (10) give, for $a_n=\|u_n\|_{H^m_\gamma}$,
$$
         a_n\le C_m\left(\sum_{i+j=n}a_i a_j+
                                   \sum_{i+j+l=n}a_i a_j a_l\right).
$$
The scalar majorant $A=a_1 z+C_m(A^2+A^3)$ is analytic near zero by the implicit function theorem. This proves convergence with time derivatives on smaller intervals of $q$. Spatial smoothness follows also at fixed small $q$ by local elliptic bootstrapping in (9) summed over $n$. Specifically $Hu=-\partial_t^2 u+N(u)+G(G^*u)$ and $G^*u$ is the time integral from the past of $-B(u)^*\dot u$. The series for this integral has no spatial derivative. With all temporal derivatives locally in $H^m$ and $O(q)$ at zero, the right side is locally in $H^{m-1}$ with the same decay. Iteration gains arbitrary local regularity. This gives an actual solution of the enlarged exact reduction, hence of the full rigid system. Its connection velocity at a fixed sufficiently small $q=q_*>0$ has positive $L^2$ norm on a fixed disk since it equals $\sigma q_* (u_1)_A+O(q_*^2)$ there.

## 5. A finite pair containing the profile

Choose the unique positive $h$ solving
$$
                 v\log(L/h)+C_*=v h .
$$
Then $h=\ell-\log\ell+O(1)$. Scale the solution by $h^{-1}$ in field units and by $h$ in spatial lengths. Thus the common scalar tail is
$$
               p_L(r)=v+(v/h)\log(r/L),
$$
up to an exponentially small error in $r/h$. This scaling also solves the time-dependent equations with time multiplied by $h$, by homogeneity of the quartic model. We describe smooth data agreeing exactly with the scaled stationary solution on $|z|\le L/4$, $r\le L/5$, with no longitudinal connection there.

Place the ends at $z=\pm L/2$. Set $R=h^4$ and first work outside balls of radius $R$ about them. In the part between the ends use the scaled profiles. Interpolate to $b=0,\ f=s=p_L(r)$ between $R/16$ and $R/8$ in physical radius. Here and in the remainder of this section $f,s$ in the data include the scaling factor. Smoothly stop the common tail at $v$ between $L/2$ and $L$ in radius, with derivative bounded by $C/(h r)$ in this band. Restore the exact scaled profiles on the central cylinder above by adding back the exponentially small differences from the first interpolation, using cutoffs supported at $|z|<L/3$, $r<L/3$. All correction terms from truncating and restoring the exponential tails are smaller than any inverse power of $L$ in the integrated energy estimates, by (5).

The broken circle has curvature only in the indicated tube. In the initial cylindrical frame $\zeta=f e^{\mathrm i\theta}$ and $a_-=-(1-b)d\theta$. Where $b=0$ at the outer part of the tube, change the broken frame to make the scalar real and the broken connection zero. Extend in that frame past the two ends, replacing $r$ in the common stopped tail by
$$
                     \rho=\sqrt{r^2+j(z)^2} .
$$
Here $j$ is zero between the ends, smooth with bounded derivative, and equals the distance past an end once this exceeds $R/4$. In the transition past an end outside the balls one has $r\ge c R$, and farther out $\rho\ge c R$. This gluing uses the winding-one change of broken frame, so the broken periods are opposite units.

Choose the free curvature $F_+$ as in [the Coulomb pair](k3-half.md#4-smooth-data-and-the-measured-rotation) with the same periods as $F_-$. Make $F_+$ zero on the ball of radius $L/3$ about the midpoint by subtracting the differential of a cutoff primitive supported in the ball of radius $2L/5$. A radial primitive is $O(1/L)$ there and the curvature is $O(L^{-2})$, so the magnetic cost is $O(1/L)$. As before $(F_+\pm F_-)/2$ have integral periods in the stated units. Choose the two connections accordingly. On the simply connected central cylinder one can use $a_+=0$ and the displayed broken frame since the cylinder lies inside the zero-curvature ball. This does not require taking a square root of a transition function on a punctured disk.

In annuli between radii $R$ and $2R$ at the ends cut the scalars to zero together, restore radial connections in smaller collars, and fill through the plane $SU(2)$ as in [the smooth filling](k3-half.md#4-smooth-data-and-the-measured-rotation). The scalar cutoff costs $O(R)$ and the radial-field cost is $O(1/R)$ in addition to a constant times the incoming annular magnetic energy, which is $O(R/h^2+1/R)$. Take zero momenta. These are smooth data in the full model.

For the energy, the radial integral per unit length up to radius $L/2$ between the ends is
$$
           \frac{2\pi}{h^2}\big(4v^2\log(L/h)+O(1)\big)
$$
by (5), apart from the end modifications just bounded. The stopping band contributes $O(L/h^2)$ in total, as do the two exterior tails by integrating $C/(h\rho)^2$ in three dimensions. The $O(R)$ collars are negligible on this scale. The magnetic integral is bounded above by $C L/h^2$ and below by $c L/h^2$ from the central portion alone, by (6). This proves (1). By finite propagation the central portion is stationary in its domain of dependence. At $z=0$, $r=L/\ell$ the scalar magnitudes tend to $v$ and $b$ tends to zero. The two plane angles each tend to a half turn up to sign. Two opposite semicircles traversed at fixed subluminal speed starting at time zero lie in that domain for large $L$.

## 6. Compact perturbations satisfying Gauss

Use the exact solution of §4 at $q_0=L^{-P-3}$ as a perturbation of the central cylinder, first in unscaled transverse coordinates. The time to reach $q_*$ in physical units is
$$
                t_P=\frac h\sigma\log(q_*/q_0)=O_P(\ell^2).
$$
We give the cutoffs in physical coordinates, with the fields of §4 already scaled. Write the displacement from the stationary solution as $(a,y)$ and its momenta as $(E_i,\pi)$ for the two transverse gauge components and scalars. All these perturbation data are $O(q_0)$ in the weighted norms of §4 before scaling. The reference has zero momenta.

Take a transverse cutoff $\chi(x)$ equal to one up to $r=R/16$ and zero from $R/8$ on. Choose a compactly supported smooth function $G_0$ in $(-1/6,1/6)$ equal to the identity near zero. Put $G_L(z)=L G_0(z/L)$ and $g_L=G_L'$. Multiply the **displacements** by a larger cutoff that is one on a neighborhood of $\{r\le R/8,\ |z|\le L/6\}$ and supported inside $r<R/4,\ |z|<L/5$. Leave the longitudinal spatial potential zero there. Use momenta
$$
 \widetilde E_i=\chi g_L E_i,\qquad
 \widetilde\pi=\chi g_L\pi,\qquad
                  \widetilde E_z=-G_L\sum_{i=1}^2(\partial_i\chi)E_i .
                                                                         \tag{11}
$$
On their support the spatial fields are exactly the uncut perturbed ones. All transverse Gauss terms cancel by (7) except $g_L\sum(\partial_i\chi)E_i$, which is canceled by $\partial_z\widetilde E_z$. This verifies the nonlinear constraint, including the commutators. The full Gauss equation follows by the current closure in §3. Although $G_L=O(L)$, the correction lies at $r/h\ge h^3/16$ and its Sobolev norm is smaller than any power of $L^{-1}$ by exponential decay. For the other terms integration in $z$ costs $O(\sqrt L)$ in norm, and transverse scaling by $h$ with field multiplier $1/h$ does not increase the displacement $L^2$ norm. Higher derivatives and velocities have extra inverse powers of $h$. The claimed smallness follows. The perturbations are supported in a single smooth frame of the pair.

Where $\chi=g_L=1$ in the central region the initial data agree exactly with the scaled unstable solution, with zero longitudinal potential and momentum. For a fixed positive fraction of the segment and $r\le C h$ this agreement persists to $t_P$ by causal uniqueness, since $t_P\ll R\ll L$. The unscaled connection velocity at $q_*$ has positive squared integral on some fixed disk by §4. The electric field scales by $h^{-2}$ and transverse area by $h^2$. Integrating over the longitudinal interval of length comparable to $L$ proves (2). The full evolution can use [the same global argument](k3-half.md#4-smooth-data-and-the-measured-rotation) since all initial momenta now have compact support, and any cutoff for the localized existence proof can be placed beyond that support.

The perturbation cannot yet have reached $r=L/\ell$ at $t_P$. In particular the **spatial** meridian there is unchanged. A timelike test of duration $4L/\ell$ ending at $t_P$ extends into the past far enough to sample the causal influence of the transverse cutoff. For this test we use a larger cutoff.

## 7. A measurement ending at departure

One may enlarge **only the perturbation cutoff radii** in (11) and its displacement cutoff, from $R/16,R/8,R/4$ to $L/32,L/16,L/8$ respectively. This stays within the exactly restored central profile of §5. The correction now has even smaller norm. All bounds proving (2) are unchanged. On the two timelike semicircles of duration $4L/\ell$ ending at $t_P$, the perturbed solution agrees throughout with the scaled solution of §4, by uniqueness both forwards and backwards from the initial slice. The unscaled parameter never exceeds $q_*$, and the exponentially weighted norm bounds the difference of connection potentials on the paths by $C h^{-1}\exp(-c L/(\ell h))$ by Sobolev embedding. The same bound holds for the scalar difference. The integrated perturbation tends to zero even after multiplication by the path length. Parallel transport in unitary frames then gives the same limiting half turn for this experiment. The reference exterior is common to the two preparations.

Thus a nonlinear transfer of energy in the core is compatible with a contemporaneous distant reading. We have not shown universal decay of such a tube, established the time evolution of a generic perturbation, or proved whether a confined magnetic **sector** of the interacting compactification exists.

## 8. Checks

The [script](checks/k3_escape.py) verifies the Euler and virial identities, current closure, scalar second variation, signs in the coefficient recursion and scale factors. An optional numerical diagnostic with NumPy and SciPy runs with the flag `--profile`. For $\kappa=\lambda=v=1$ on two truncated logarithmic intervals ending at $3$ and $4$, both runs gave $s(0)\simeq3.486$, $C_*\simeq5.043$, the integral in (6) within $5\cdot10^{-8}$ of $2$, and the scalar trial quotient about $-0.448$ for $\eta=e^{-r^2/2}$. These diagnostics are independent of the analytic existence and perturbation proofs. They do not prove uniqueness of the profile.
