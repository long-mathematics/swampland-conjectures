# Selection of the meridian under field evolution on a complete tube

**A fixed-metric result, 29 December 2026.** Start with the [smooth replacement](split-surgery.md) at width $\epsilon$ and continue the radial disk out to infinity. Use the concave profile of [the two ends](split-pair.md), so that beyond a fixed radius the metric is exactly
$$
                 dr^2+a^2 r^2d\phi^2+g_N ,\qquad 0\le\phi<2\pi,      \tag{1}
$$
after translating the radial coordinate. Write $X$ for this complete eight-manifold, $X_R$ for the part through $r=R$ in (1), and $P$ for the closed internal four-manifold carrying the unit Thom class. All radii in the measurement below are in (1), outside the support of a fixed compact Thom form $B_P$.

We keep the metric fixed, including the cap used for the replacement. Take the Lorentzian product with a flat time and two flat spatial directions. Consider the source-free four-form sector
$$
                      G=B(t)+dt\wedge E(t)
$$
with $B,E$ on $X$, invariant by rotation and odd by angular reflection. Thus $G\wedge G=0$ identically, by the same common angular covector as in [the field-square test](split-surgery.md#5-smooth-gluing-and-the-field-square-constraint), including the electric part. The full form equations reduce to
$$
       dB=0,\qquad d^*E=0,\qquad
       \partial_t B=dE,\qquad \partial_t E=-d^*B .                    \tag{2}
$$
We do not solve the Einstein evolution in this calculation. In particular the metric supporting this dynamics is not claimed to be static in the coupled theory.

**Result.** There is a unique stationary magnetic field $B_*$ of finite energy in the stated symmetry sector and real absolute class of $B_P$. Its exterior meridian $h_\infty$ satisfies
$$
                          h_\infty=\tfrac14 D_1+O(\sqrt\epsilon)
                                                                        \tag{3}
$$
and has the same simultaneous nonintegrality conclusion as [the finite cross-section](split-surgery.md#4-one-finite-width-for-all-the-indicated-charges), with its own possible countable exceptional set. There is no boundary condition on the meridian at infinity. For smooth finite-energy data in that class, including arbitrary compactly supported exact magnetic changes and allowed electric data, the following measurements select $h_\infty$.

1. For a harmonic four-form $\eta$ on $N$ the real massless reading at each fixed $R$ converges as $t\to+\infty$ to $\int_N h_\infty\wedge\eta$. This is pointwise convergence in time without a time average.
2. For a smooth integral two-cycle $Q$ in $N$ the meridian period $j_Q(t,R)$ defined in §5 obeys
   $$
                \lim_{R\to\infty}\limsup_{t\to+\infty}
                        |j_Q(t,R)-h_\infty(Q)|=0 .                   \tag{4}
   $$
   Here assume finite global Sobolev energies of all orders as specified in §5, as holds for smooth compact data. The same conclusion holds for a comparison of timelike paths in the classical holonomy convention. The order of limits matters.

The proof permits trapped massive modes and uses no decay theorem for the full wave group.

## 1. The static field with no wall

Minimize in $L^2$ over $B_P$ plus the closure of exact differentials of compactly supported smooth three-forms of the specified symmetry. This is an affine Hilbert space, and the minimizing form $B_*$ is weakly closed and co-closed. In using arbitrary tests for co-closure one may first project to the symmetry by averaging with the sign of the determinant. Local elliptic regularity gives smoothness. The absolute class is preserved since every pairing with a compactly supported smooth closed complementary form is continuous in $L^2$ and unchanged on the affine space. These tests detect ordinary real cohomology by duality.

Conversely every smooth $L^2$ representative with the same symmetry and absolute class lies in this space. Take a global primitive of its difference from $B_P$ and project to the symmetry. Write $\vartheta=d\phi/(2\pi)$. On the end remove the radial component of the primitive by an exact change, integrating that component in $r$ and cutting off the change near the inner edge. In this radial gauge the primitive there is $\vartheta\wedge U(r)$ with $U$ a two-form on $N$. The derivative condition gives
$$
                    \int^\infty \|U'(r)\|_{L^2(N)}^2\,dr/r<\infty .
$$
Hence $\|U(r)\|_2=o(r)$ by Cauchy–Schwarz on a tail followed by moving the start of the tail to infinity. Cutting the primitive off between radii $R$ and $2R$ adds a derivative error of squared norm at most
$$
                 C R^{-2}\int_R^{2R}\|U(r)\|_2^2\,dr/r=o(1).
$$
The field tail itself is small. This proves the closure assertion and uniqueness of the stationary magnetic component by orthogonality.

For each $\eta$ take the [closed extension](split-surgery.md#2-the-magnetic-class-and-its-free-meridian) $\widehat\eta$ that vanishes on the inserted piece and is pulled back from $N$ outside the surgery collar. Define
$$
       M_R(B)=\int_{X_R} B\wedge\widehat\eta,\qquad
       m_R(B)=M_R(B)-\int_C\eta .                                   \tag{5}
$$
For smooth fields in the class, $m_R$ pairs the boundary primitive of $B-B_P$ with $\eta$, by Stokes. The first term is a bounded linear functional on $L^2$ for every fixed $R$.

In (1) write
$$
           B=dr\wedge\vartheta\wedge b(r)+\vartheta\wedge A(r)
$$
for internal forms of degrees two and three. Their squared $L^2(N)$ norms are integrated against a constant times $dr/r$. In a stationary field the harmonic projection of $A$ is constant by closedness, and that of $b/r$ is constant by co-closure. Both vanish by square integrability. Thus $m_R(B_*)$ is independent of $R$ in (1). Define $h_\infty$ by these pairings for all $\eta$.

The [compact estimate](split-surgery.md#3-orthogonality-and-the-cost-of-the-small-region) now applies to $M_R(B_*)$. For precision take the primitive of its test (7) and multiply it by a radial cutoff equal to one through $R$ and zero beyond $2R$. Orthogonality to this exact test holds on the complete manifold. The test on the additional annulus pairs only with the harmonic projection of $b$, hence contributes exactly zero. The estimate on $X_R$ is unchanged, and the same compact Thom form gives $\|B_*\|_2=O(\epsilon^{-2})$. Thus $M_R(B_*)=O_\eta(\sqrt\epsilon)$, giving (3) by [the relative harmonic identity](split-nodes.md#6-an-exact-harmonic-reading-at-finite-smoothing). The local metric identifications for varying $\epsilon$ are the identity near infinity. The fixed closed subspace of the Hilbert projection in this section therefore gives the same analytic dependence as for the compact case, with locally equivalent $L^2$ norms. For each integer and each cycle with degree outside $4\mathbb Z$, the difference from that integer is analytic with nonzero limit at zero. This proves the countable-exception assertion.

## 2. Evolution in the closed subspace

Use the complexified $L^2$ spaces for spectral arguments. Let $D$ be exterior differentiation from co-closed three-forms to closed four-forms, in the weak $L^2$ domain and with the stated symmetry. It is closed and densely defined. For density project smooth compact three-forms to the orthogonal complement of the closure of exact compact two-form differentials. This leaves their derivatives unchanged by weak closedness of the discarded part. Its adjoint on closed forms agrees with the weak codifferential. Indeed the same projection allows testing against arbitrary compact three-forms. Conversely integration by parts in the graph domain follows by cutoff and smoothing, using completeness and the radial cutoffs of bounded derivative. Projection back to the symmetry commutes with these operators.

Put $\mathcal H=DD^*$ on closed four-forms. It is nonnegative self-adjoint, locally the Hodge Laplacian on such forms. Let $D=\sqrt{\mathcal H}\,U$ be the polar decomposition. The skew-adjoint block operator of (2) gives unitary evolution with magnetic part
$$
 B(t)=\cos(t\sqrt{\mathcal H})\,B(0)
                  +\sin(t\sqrt{\mathcal H})\,U E(0).               \tag{6}
$$
This follows by solving the two-by-two skew system on the complements of the kernels with the partial isometry identifying the spaces. In particular $U E(0)$ is orthogonal to $\ker\mathcal H$. The projection of $B(0)$ on that kernel is $B_*$ by §1. The only remaining question for (5) is the long-time behavior of the positive-frequency part of (6).

## 3. An exterior estimate on a short spectral interval

Here is the elementary spectral estimate we will use twice. Let $I$ be an interval of length $\ell\le1$ about $\lambda_0$ in a fixed compact subinterval of $(0,\infty)$. Let $B$ be in the range of the spectral projector $\Pi_I$ of $\mathcal H$, so
$$
                 \|(\mathcal H-\lambda_0)B\|_2\le\ell\|B\|_2 .
$$
Such vectors have all powers of $\mathcal H$ in $L^2$ and are locally smooth by ellipticity. Normalize $\|B\|_2=1$.

Consider either of two scalar coefficients on (1).

* Take the coefficient of $b$ along a unit harmonic two-form on $N$ and divide by $\sqrt r$. Call this $x$. The parameters below are $m^2=0$ and $\gamma=-1/4$.
* Take the coefficient of $A$ along a unit three-form eigenmode of the internal Hodge Laplacian with eigenvalue $m^2$ and divide by $\sqrt r$. Now $\gamma=3/4$.

The projected equation is
$$
           -x''+\gamma r^{-2}x-(\lambda_0-m^2)x=e,\qquad
           \|x\|_{L^2(dr)}\le C,\qquad
           \|e\|_{L^2(dr)}\le C\ell .                                \tag{7}
$$
Indeed the Hodge Laplacian splits on the product. The radial top-form coefficient $b$ has scalar Laplacian acting on $b/r$, multiplied back by $r$. The angular one-form coefficient has radial operator $-\partial_r^2+r^{-1}\partial_r$. Substitution gives the displayed inverse-square terms. Constants in the norm comparison only involve the cone angle.

When the interval stays in a compact subset of $(m^2,\infty)$, for each fixed exterior $R$,
$$
                      |x(R)|+|x'(R)|\le C_R\sqrt\ell .               \tag{8}
$$
In fact on $[R,R+1/\ell]$, (7) bounds the $L^2$ norm of $x''$ by a constant. On the middle half, $\|x'\|_2$ is bounded by integration by parts with a cutoff, so at some point $|x|+|x'|\le C\sqrt\ell$. For the homogeneous equation with $\gamma=0$ the propagator on $(x,x')$ is uniformly bounded in both directions since the frequency is bounded above and away from zero. Variation of constants back to $R$, with $\int_R^\infty |\gamma|r^{-2}dr<\infty$, costs a bounded factor by Gronwall. The integral of $|e|$ on the interval is $O(\sqrt\ell)$ by Cauchy–Schwarz. This proves (8), with the same estimate on any fixed compact part of the end. No spectral behavior in the interior entered.

We will use the following consequence. For a bounded scalar functional $L$ with representing vector $v_L$, if
$$
                   |L(B)|\le C\sqrt\ell\,\|B\|_2
                   \quad(B\in{\rm ran}\,\Pi_I)
$$
on all small intervals of a band, then $\|\Pi_I v_L\|_2^2\le C^2\ell$. Its spectral measure is absolutely continuous on that band by covering null sets by intervals. So is the cross measure $\langle v_L,\Pi_{d\lambda}u\rangle$ against any $u$ by Cauchy–Schwarz. This argument applies to a trace functional after restriction to a compact band where elliptic estimates bound the trace.

## 4. Pointwise-in-time convergence of the massless reading

Apply the first case of §3 with the harmonic form proportional to $*_N\eta$, omitting the trivial zero test. For a normalized band vector write
$$
   \lambda_0 M_R(B)
           =\int_{\partial X_R} d^*B\wedge\eta + O_{R,\eta}(\ell).     \tag{9}
$$
This is Stokes on $X_R$ using $\mathcal H B=d d^*B$, closedness of $\widehat\eta$ and the $L^2$ bound on the residual. In the boundary integral the internal codifferential of $A$ pairs to zero by harmonicity. The remaining scalar term involves $r\partial_r(b/r)$ at $R$ paired with $\eta$, up to sign, and hence is $O_{R,\eta}(\sqrt\ell)$ by (8).

It follows that the functional $M_R$ has absolutely continuous spectral measure on the entire open positive half-line. In particular it annihilates every positive eigenvector, even one trapped at a massive threshold. Each cross measure has finite total variation on the half-line. Changing variables to frequency $\sqrt\lambda$ and applying the Riemann–Lebesgue lemma to (6) proves
$$
                        m_R(B(t))\longrightarrow
                              \int_N h_\infty\wedge\eta .             \tag{10}
$$
There is no uniform rate in these hypotheses. The limit is taken for fixed initial data and fixed $R$. A perturbation whose radius grows with the observation time is a different question.

## 5. An actual integral-cycle meridian

For this part assume that $B(0)$ and $U E(0)$ are in the domains of every power of $\mathcal H$. Smooth compact data satisfying the constraints have this property by the local differential expressions and polar decomposition. Let $Q$ be a smooth integral two-cycle, also allowing finite sums of smooth singular chains. Use the harmonic Poincaré dual $\eta_Q$ on $N$ with $\int_N b_2\wedge\eta_Q=\int_Q b_2$ for closed two-forms. For each time write
$$
          B(t)-B_P=d\Lambda_t,\qquad
          j_Q(t,R)=\int_{S^1_R\times Q}\Lambda_t .
$$
One can use $\Lambda_0+\int_0^t E(v)\,dv$ by (2). The period is independent of the primitive. Indeed a closed three-form has zero period on the meridian times $Q$ if that cycle bounds in the complete cross-section over the reals. This holds by the disk products for a spanning set avoiding the replacement as in [the meridian argument](split-surgery.md#2-the-magnetic-class-and-its-free-meridian), and homology in the outer product for arbitrary $Q$. We keep the compact Thom reference. Modulo one the result agrees with a disk flux for bounding integral tests with that reference, and ordinary integral changes of reference only change the corresponding periods by integers on such tests.

To check the difference from (5), take a current $\beta_Q$ on $N$ with $d\beta_Q=J_Q-\eta_Q$, where $J_Q$ is the integral dual current. Integrate $\Lambda_t$ over the circle and call the resulting two-form $u_R$. By (5),
$$
       j_Q(t,R)-m_R(B(t))
                 =\int_N u_R\wedge d\beta_Q
                 =\int_N A(t,R)\wedge\beta_Q ,                      \tag{11}
$$
where $\eta=\eta_Q$ and we use $d_N u_R=-A(t,R)$. Thus angular massive modes are the issue. We show
$$
               \lim_{R\to\infty}\limsup_{t\to+\infty}
                                   \|A(t,R)\|_{C^k(N)}=0             \tag{12}
$$
for every fixed $k$. This suffices because $\beta_Q$ has finite distributional order.

Choose an orthonormal eigenbasis of internal three-forms. Write $A_j(R)$ for the scalar trace functional of the $j$-th coefficient at $R$ and $m_j^2$ for its eigenvalue. Fix an exterior radius $R_0$ strictly inside the product end. For arbitrary positive integer $k'$ and sufficiently large $n$, the functional
$$
                      A_j(R_0)(1+\mathcal H)^{-n}
$$
is bounded on the closed subspace by $C_{k',R_0}(1+m_j^2)^{-k'}$. This follows by interior elliptic estimates on a slightly larger compact annulus, taking the radial trace and moving $(1+\Delta_N)^{k'}$ onto the eigenbasis. The same estimate holds at each fixed $R$, with a constant depending on $R$. In particular the coefficient of each of the two terms in (6) is an oscillatory integral of a finite spectral cross measure, using this bounded functional against the corresponding $(1+\mathcal H)^n$ initial vector. Its total variation is bounded by the product of the norms by orthogonality of spectral projections.

Split the measure for the $j$-th coefficient into three parts.

* For $\lambda>m_j^2$ the second case of (8) gives absolute continuity on all compact subintervals by §3. This part tends to zero as $t\to\infty$ for fixed $R$.
* At $\lambda=m_j^2$ an atom would come from an eigenvector. Its coefficient solves $A''-A'/r=0$, so is constant plus a multiple of $r^2$. Neither term is in $L^2(dr/r)$ at infinity. The trace of the atom is zero.
* For $\lambda<m_j^2$ the coefficient measure at $R$ is the measure at $R_0$ multiplied by
  $$
            \frac{R K_1(\sqrt{m_j^2-\lambda}\,R)}
                 {R_0 K_1(\sqrt{m_j^2-\lambda}\,R_0)} .              \tag{13}
  $$
  Here $R\ge R_0$ and $K_1$ denotes the decaying modified Bessel function. The ratio is positive, bounded by one and tends to zero at every fixed frequency in this part. For example $K_1(z)=\int_0^\infty e^{-z\cosh v}\cosh v\,dv$ and $(zK_1(z))'=-zK_0(z)$, with $K_0$ given by the integral without the factor $\cosh v$. These identities follow by differentiation and integration by parts.
Here is a justification of (13) for spectral measures, including possible continuous spectrum. Restrict first to $0\le\lambda\le m_j^2-\delta$ for fixed $\delta>0$. The Riesz vectors $v(r)$ of the traces on this spectral subspace are twice continuously differentiable in norm by the local higher derivative estimates and Taylor's formula. They obey
$$
              v''-v'/r=(m_j^2-\mathcal H)v .
$$
They grow at most as $C\sqrt r$ by the uniform interior estimates on unit annuli in (1), or by the one-dimensional Sobolev bound on the normalized coefficient $x$ in (7) with bounded spectral parameter. Formula (13) applied by functional calculus to $v(R_0)$ gives a bounded solution of the same equation with that initial value. Their difference has value zero at $R_0$. The scalar solution with value zero, derivative one there and right side $\kappa^2 v$, $\kappa^2\ge\delta$, dominates $\sinh(\sqrt\delta(r-R_0))/\sqrt\delta$ for $r\ge R_0$ by positivity of the derivative and comparison. Applying the spectral theorem to the difference therefore forces its initial derivative to vanish. This proves the identity on the band. Let $\delta$ decrease to zero, using finiteness of the cross measures. This argument does not assume individual generalized eigenvectors are square integrable.

The integral of (13) against the absolute measure at $R_0$ tends to zero by dominated convergence, uniformly in time. These bounds are summable in $j$ even after multiplying by the $C^k$ norms of the eigenforms, by the arbitrary decay in $m_j$ at $R_0$, the compact elliptic eigenfunction estimates and polynomial eigenvalue counting. For the propagating part take the time limit at each fixed $R$ first, using the corresponding summable bound at $R$. This proves (12) and hence (4). In particular positive-frequency trapped contributions on their own cannot change the limiting real meridian.

For a path comparison take two semicircles at radius $R$ traversed in the same time with constant opposite angular speeds below the speed of light. Use their products with $Q$. Choose the primitive rotation invariant by averaging and use its time continuation above, with no temporal leg. The reference field is zero there. The difference of the two integrals is the time average of $j_Q$ over the travel interval, oriented by the positive comparison loop. Indeed each path supplies one half of the circle factor, and only the angular times internal two-form component contributes. There is no error growing with the travel time in this formula. The comparison therefore has the same iterated limit, in turns modulo one.

## 6. Relation to finite data

The complete stationary field can be cut off for gluing while keeping its meridian. The angular form $A$ is exact on $N$ at each exterior radius, by closedness and the vanishing harmonic part. Write $A=d_N u$ with $u=d_N^*\Delta_N^{-1}A$ coexact. Closedness gives $d_N b=-\partial_r A$ in the displayed convention, and co-closure gives $d_N^*b=0$. Hence $b=-\partial_r u$ by vanishing of its harmonic part. With these signs
$$
                       B_*=-d(\vartheta\wedge u)
$$
on the exterior, so one can cut off this decaying primitive beyond $R$. Both the field and the primitive decay exponentially with spatial derivatives. Indeed (13) at $\lambda=0$ applies to each positive mode. The integral formula gives the bound $(r/R_0)\exp(-m_j(r-R_0))$ for the ratio, and differentiating the radial equation or using elliptic estimates gives the derivative bounds. There is a positive internal gap. Thus cutting off over a unit interval costs exponentially little energy. Since $u$ has zero harmonic part, (5) gives the same meridian on the field-free outer collar. This allows the compact gluing of [the pair construction §4](split-pair.md#4-the-extension-of-the-magnetic-field) with $h_\infty$ and a sufficiently large fixed core disk, using the exact product on that disk. For this gluing step the spatial metric on the disk can be changed arbitrarily little over its fixed extent to give a strict positive curvature margin. Replace a small part of the density $j=-f''$ in a fixed annulus below the original linear region by a smooth positive tail extending beyond the field cutoff and ending with the same type of flat edge, conserving its integral. This leaves the slope at infinity fixed. It changes the metric away from the surgery without affecting closure, symmetry or the measured periods. The energy comparison before changing the metric uses the original product end (1). The complete-tube field evolution itself is a fixed-background statement.

The [finite checks](checks/split_waves.py) test the two inverse-square terms, the projected boundary differential, the Bessel system and the short-interval scaling. The late-time argument concerns two-derivative form evolution with the given symmetries. It rules out a lasting change of the selected reading from finite-energy radiation in this model. It does not rule out joint changes in the geometry, charged sources, other symmetry sectors, a different order of limits or a different set of quantum states.
