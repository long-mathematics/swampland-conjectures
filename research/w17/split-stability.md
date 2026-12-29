# A uniform energy minimum and a stable quarter measurement

**Full rigid equations on the one-photon branch, 29 December 2026.** We modify the selection of the stationary exterior in [the smooth pair](split-evolution.md). In this family there is an exact local energy minimum against variations in **all** the rigid fields, uniform in separation. The argument gives a finite-time stability estimate for the nonlinear equations. It uses a magnetic energy inequality that retains its sharp coefficient even for fields with arbitrarily large curvature.

## 1. Result

Keep the two-circle vacuum $X_0$, its stabilizer $T$ in $G=Sp(8)/\{\pm1\}$ and the unit relative-charge plane $U$ of [the K3 enhancement](split-monopole.md). Fix the split parameters. Take the vacuum on $X_0+U$ at sufficiently small fixed nonzero radius $v$. There are smooth pairs of either magnetic type $m_3,m_5$ of [the dynamical construction](split-evolution.md#1-result-and-conventions), with the same energy asymptotics, two smooth parent cores and the same quarter test, with the following additional properties.

1. The selected exterior on the complement of two balls is an energy minimum against every compactly supported smooth change there for which the scalar stays within distance $\delta$ of $GX_0$. The positive constant $\delta$ is independent of $L$, the separation. There is **no smallness assumption on the derivatives or the connection** in this comparison. Equality requires a reduction to the Abelian scalar and the two torus connections, with the same free photon curvature. The minimum applies to the stationary exterior before the inner collars are modified, hence to any changes supported in its unchanged part in the smooth pair.
2. Consider perturbations of the initial data supported at distance at least $L/8$ from both ends, satisfying Gauss. In temporal gauge measure the displacement in $H^m$ and velocities in $H^{m-1}$ with the stationary background derivatives, for fixed integer $m\ge4$. For total norm $\varepsilon\le c_m L^{-3}$, the perturbation stays of size at most $C_m(1+|t|)\varepsilon$ for $|t|\le L/32$. This holds in the full rigid dynamics with the two spectator directions suppressed. Relative parallel transport on the selected timelike paths has error at most $C L^2\varepsilon$ in each fixed finite-dimensional unitary representation. In particular the charge-two test still has limiting factor $-1$.

The dynamical tolerance decreases with length. The energy statement allows large support inside a fixed scalar neighborhood. Neither statement assumes stability of an arbitrarily perturbed end, or includes gravity.

## 2. A magnetic truncation inequality

We first work on $\mathbb R^3$ with a scalar defined on the exterior $\Omega$ of two fixed-radius balls whose centers are far apart. Allow an auxiliary real magnetic vector field $B$ on the whole space with
$$
              \operatorname{div}B=\rho,\qquad B\in L^2(\mathbb R^3).
$$
Here $\rho$ is a pair of smooth radial bumps in the balls with integrals $\pm2\pi$. On $\Omega$, $B=*dA$ is the magnetic field of a circle connection in the indicated bundle. Let $Z$ be a scalar of charge one with $D=d+\mathrm i A$. Give $Z$ zero trace at the spheres, $|Z|-v\in L^6(\Omega)$, and extend it by zero for scalar integrals in the balls. The line bundle itself need not extend across the balls. Use the energy
$$
          E(B,Z)=\tfrac12\int |B|^2+\tfrac{\alpha}{2}\int |DZ|^2 ,
                           \qquad \alpha>0 .
$$
The first integral includes the auxiliary interior fields. Let $E_0$ be the infimum. Put
$$
  K(x)=\alpha v^2+\int\frac{|\nabla\rho(y)|}{4\pi |x-y|}\,dy,\qquad
  H_K(b)=\tfrac12|b|^2-\tfrac12(|b|-K)_+^2 .
$$
Thus $H_K$ is quadratic up to magnitude $K$ and linear beyond, with Lipschitz constant $K$. We prove
$$
      \boxed{\displaystyle
             \int H_{K(x)}(B)+\tfrac{\alpha}{2}\int|DZ|^2\ge E_0.}    \tag{1}
$$
Moreover a minimizer of $E$ exists and one may take it with
$$
                 |Z|\le v,\qquad |B|+\tfrac{\alpha}{2}|Z|^2\le K.    \tag{2}
$$
For bumps of radius $R$ obtained by dilation of a fixed profile, $\sup K\le\alpha v^2+C/R^2$. The estimate is independent of separation. In (1) the magnetic field is still in the original $L^2$ class.

### 2.1. Minimizing a modified energy

The scalar projection to the closed disk of radius $v$ contracts the kinetic term. Restrict temporarily to this disk. Set
$$
   m=|B|,\quad q=|Z|^2,\quad w=(m+\alpha q/2-K)_+,\qquad
   n=B/m\quad(m>0),\qquad T_B=w n
$$
with $T_B=0$ off the active set $\{w>0\}$. We have $0\le w\le m$, and $m\ge\alpha v^2/2$ on that set. For $0\le\eta<1$ minimize
$$
                          E_\eta= E-\tfrac\eta2\int w^2 .
$$
This controls the original energy at each fixed $\eta<1$. The magnetic integrand is convex in $B$, since its radial derivative is $m-\eta w\ge0$ and is increasing with slope at least $1-\eta$.

Here and below the weak class uses connections locally $H^1$ in reference frames and scalars locally $H^1$ up to the spheres. For attainment subtract the gradient magnetic field $B_0=-\nabla(-\Delta)^{-1}\rho$. On the exterior it admits smooth local circle potentials with the given periods. The difference $B-B_0$ is divergence-free on the whole space, hence has a transverse potential controlled in $\dot H^1\cap L^6$ by Fourier transformation. On the simply connected exterior this represents the original connection up to gauge. The compactness argument of [the exterior direct method](higgs-flux.md#3-attainment-with-fixed-cores) now gives local strong convergence of the potentials and scalars in $L^4$ on a subsequence and weak convergence of the covariant gradients. The $L^6$ bound on the deficit follows by Sobolev after extending by its boundary value in the balls. On bounded sets the dependence of the magnetic integrand on $q$ passes by strong $L^2$ convergence of $q$ and the $L^2$ bound on $B$, since its derivative in $q$ is bounded by $C|B|$. Use convex lower semicontinuity in $B$ and nonnegativity on exhaustion. The scalar bound and traces persist. This proves attainment. A trial field exists by the [capsule construction](higgs-energy.md#2-trial-fields), taking the radial fields in collars and filling with the bump fields.

### 2.2. Weak derivatives

The vector equation for the minimizer is global:
$$
            \operatorname{curl}(B-\eta T_B)+\alpha j=0,\qquad
               j=\operatorname{Im}(\bar Z DZ),                      \tag{3}
$$
where $j=0$ inside the balls. Indeed one may vary the potential by an arbitrary compactly supported smooth one-form on $\mathbb R^3$ and vary the auxiliary field by the same curl inside. In particular there is no surface term in (3).

For clarity $B\in H^1$ for each $\eta<1$. Write $H=B-\eta T_B$ and let $\Pi$ be the whole-space solenoidal projection. Then $\nabla\Pi H\in L^2$ by (3) and $\nabla(1-\Pi)B\in L^2$ by the prescribed divergence. Write $\Delta_h$ for a translation difference. Strong monotonicity of $B\mapsto H$ at fixed $q,K$, and Lipschitz dependence on these parameters, give
$$
 (1-\eta)\|\Delta_h B\|_2^2
 \le\langle\Delta_h B,\Delta_h H\rangle+
            C\|\Delta_h B\|_2(\|\Delta_h q\|_2+\|\Delta_h K\|_2).
$$
Both $q,K$ have gradient in $L^2$, using the scalar bound and zero trace for $q$. Split the first pairing by $\Pi$ to bound it by $C|h|(\|\Delta_h B\|_2+\|\Delta_h H\|_2)$. Also $\|\Delta_h H\|_2\le C(\|\Delta_h B\|_2+|h|)$. The difference quotient bound follows. Thus $w,T_B$ are in $H^1$ by the same Lipschitz estimates.

The admissible inward variation $Z\mapsto(1-t\phi)Z$ for bounded nonnegative $\phi$ gives
$$
   -\tfrac\alpha2\int\nabla w\cdot\nabla q
             \ge\alpha\int w|DZ|^2-\eta\alpha\int w^2 q .             \tag{4}
$$
Use first $\phi=\min(w,N)$, then increase $N$. The left side converges by $H^1$, and the final term by the scalar bound and $w\in L^2$. This also proves finiteness of the first term on the right. The identity
$$
        \operatorname{curl}j=q B+I,\qquad |I|\le |DZ|^2               \tag{5}
$$
holds distributionally across the spheres because $Z$ has zero trace. Locally $I$ is twice the cross product of the real and imaginary parts of $DZ$. To verify the extension, approximate the zero-trace scalar by sections vanishing on collars using $H^1$ density, in local gauges. The derivative identity passes in distributions by strong local convergence of the products. The pairing with $T_B$ is valid by first testing with $\min(w,N)n$ and large spatial cutoffs. These bounded $H^1$ tests are obtainable by smooth bounded approximation. Then use $T_B\in H^1$, (4) and $w q |B|\in L^1$ to remove the truncations.

### 2.3. The sharp coefficient

Test (3) by $\operatorname{curl} T_B$. Using the Euclidean curl-div identity for $B,T_B$ gives
$$
 \begin{split}
   \eta\|\operatorname{curl} T_B\|_2^2
     &=\int \nabla B:\nabla T_B+\int\nabla\rho\cdot T_B
                               +\alpha\int \operatorname{curl}j\cdot T_B,\\
   \int\nabla B:\nabla T_B
     &=\int \big(|\nabla w|^2-\tfrac\alpha2\nabla q\cdot\nabla w+
                   \nabla K\cdot\nabla w+m w|\nabla n|^2\big).
 \end{split}
$$
Terms involving $n$ are taken on the active set. The last gradient term in $K$ integrates to $\int|\nabla\rho|w$, canceling the worst sign of the divergence term. By (4)–(5) the residual $w|DZ|^2$ also cancels in the lower bound. We obtain
$$
 \eta\|\operatorname{curl} T_B\|_2^2
      \ge\int\big(|\nabla w|^2+m w|\nabla n|^2+
                                   \alpha q w(m-\eta w)\big)
      \ge \|\nabla T_B\|_2^2 .
$$
Since $\|\operatorname{curl} T_B\|_2\le\|\nabla T_B\|_2$ and $\eta<1$, we have $T_B=0$. This proves (2) and shows the modified minimum equals $E_0$ for **every** $\eta<1$. Letting $\eta$ increase to one on each fixed competitor gives (1), since $w\ge(m-K)_+$. Remove the scalar cap by projection. The factor one here will allow arbitrary curvature in the nonabelian comparison.

## 3. Selecting a stationary exterior

Apply §2 to the broken magnetic field $B$ in the [kinetic split (6)](split-monopole.md#3-the-two-circles-and-a-unit-higgs-field), dividing the scalar and broken terms together by $15/8$, so $\alpha=8/15$. For the free field $B_*=*(F_Q-F_B/4)$ use the auxiliary divergence that gives periods $p,-p$, where $p=3/4$ or $5/4$. Take its gradient solution $B_{*,0}$. It minimizes the squared norm and also the truncated energy with any constant threshold $K_*\ge\|B_{*,0}\|_\infty$. Indeed $B_{*,0}$ is a subgradient of $H_{K_*}$ there and is $L^2$ orthogonal to every divergence-free difference. One can take $K_*=C/R^2$. Outside the balls this is exactly the Coulomb pair by radial symmetry. The circle curvatures reconstructed from the two combinations have integral periods. Denote the selected total energy, including the auxiliary magnetic terms, by $E_{\rm ref}$.

For any projected pair of torus connections $A$ and charged scalar $Z$ with this auxiliary extension and traces, define
$$
    \mathcal J(A,Z)=\int\left(2H_{K_*}(B_*)+\tfrac{15}8 H_K(B)\right)
                                +\tfrac12\int_\Omega |D_A Z|^2 .
$$
The notation $D_A$ acts by the relative circle on $U$. We have
$$
                          D=\mathcal J(A,Z)-E_{\rm ref}\ge0 .        \tag{6}
$$
No cap on $Z$ is required here. On the reference solution $\mathcal J$ equals its true energy.

The minimizing broken fields solve the ordinary equations in the interior, since they minimize the unmodified energy without the scalar cap as well. They are smooth in local gauges by [the interior argument](split-evolution.md#2-a-stationary-exterior). Moreover all covariant derivatives of the scalar and curvature are bounded uniformly in $L$ on unit balls staying two units from the inner spheres. Indeed (2) bounds curvature and scalar magnitude. In an interior ball choose the divergence-free normal-zero potential with $H^1$ bound controlled by curvature, using the scalar Neumann problem and the [curl estimate](higgs-flux.md#3-attainment-with-fixed-cores) on a ball. The scalar equation tested by a squared inner cutoff times the scalar bounds the local covariant gradient in $L^2$ by a constant times $v$. The resulting current gives a uniform interior $H^2$ bound for the potential in Coulomb gauge. Apply the covariant harmonic equation and then bootstrap on smaller balls. The remaining free curvature and parallel fields have the same uniformity.

Using fixed radius $R$ instead of one changes the capacity bounds only by constant errors at the inner collars. The upper trial can be extended through them at bounded cost. Hence the exterior energy and residual estimates of [the smooth pair](split-evolution.md#2-a-stationary-exterior) hold with this prescription. In particular the data can be [opened to source-free evolution](split-evolution.md#3-opening-the-ends-to-free-evolution) at radius $L/(\log L)^3$, preserving the measured region and energy asymptotics. The auxiliary fields inside radius $R$ are discarded. They are a way to select exterior data and introduce no sources in the evolved equations.

## 4. Large derivatives in the discarded components

Take the nearest projection of the full scalar onto $GX_0$ in a fixed tubular neighborhood. As in [the normal frames](split-evolution.md#51-the-distance-detector), split
$$
       \mathcal A=A+P,\quad P\perp\mathfrak t,\qquad
       X=X_0+Z+Y,\quad Z\in U,\qquad
       Y\perp(\mathfrak g\cdot X_0+U),\qquad |Z|^2+|Y|^2\le\delta^2 .
$$
All decompositions are equivariant under the stabilizer torus. A compact change in the exterior leaves the periods of this reduction fixed, because the fields agree on the inner collars. The projected scalar is zero at the inner boundaries. Thus (6) applies using the unchanged auxiliary fields. Choose the small fixed $\delta$ within the smooth nearest-projection radius. The linear map $P\mapsto P\cdot X_0$ has a uniform positive lower singular value on the indicated complement.

**Magnetic energy.** The torus component of $F_{\mathcal A}$ is $F_A$ plus the projection of $P\wedge P$. Since each truncated magnetic integrand is Lipschitz and lies below the original square, the true magnetic energy including the unchanged auxiliary cost is at least
$$
       \int\left(2H_{K_*}(B_*)+\tfrac{15}8 H_K(B)\right)
                          -C(v^2+R^{-2})\int_\Omega |P|^2 .          \tag{7}
$$
This uses only the fixed linear change of torus variables. In particular neither a pointwise bound on $F_A$ nor integrability of a fourth power of $P$ with a small norm is needed.

**Scalar energy.** The covariant gradient is
$$
        D_A Z+D_A Y+P\cdot X_0+P\cdot Z+P\cdot Y .
$$
The first term is orthogonal to the next three, by normality and the current identity [at (5)](split-monopole.md#2-matrices-for-a-consistent-reduction) for the charged plane. In that identity the plane current lies in $\mathfrak t$ since the quaternion is restricted to the chosen complex line. Also $D_A Y$ is orthogonal to $P\cdot X_0$. Squaring gives, for small $\delta$,
$$
  \tfrac12\int |D_{\mathcal A}X|^2
     \ge\tfrac12\int |D_A Z|^2+c\left(\|D_A Y\|_2^2+\|P\|_2^2\right)
                            -C\int |D_A Z|\,|P|\,|Y| .              \tag{8}
$$
The cost of $P\cdot Z+P\cdot Y$ in the last four terms squared is at most $C\delta^2\|P\|_2^2$ after retaining half of the positive squares.

To bound the last term in (8), vary the projected scalar in (6), keeping the magnetic fields there fixed. Let $a=1-|Y|^2/(2\delta^2)$. The competitor $a Z$ is allowed and has $\mathcal J(A,a Z)\ge E_{\rm ref}$. Since $1-a^2\ge3|Y|^2/(4\delta^2)$, $|Z|\le\delta$ and $|da|\le |Y||D_A Y|/\delta^2$, completing a square gives
$$
           \int |Y|^2|D_A Z|^2
                         \le C\delta^2\left(D+\|D_A Y\|_2^2\right).   \tag{9}
$$
In detail $|D_A Z|^2-|D_A(aZ)|^2$ is at least $|Y|^2|D_A Z|^2/(4\delta^2)-3|D_A Y|^2$. Integrate and use the definition of $D$. The truncated magnetic terms in (6) are independent of the scalar, which is essential to this comparison.

The mixed term in (8) is now bounded by $C\delta\|P\|_2(\sqrt D+\|D_A Y\|_2)$. The full scalar potential is nonnegative and vanishes on the reference. Take $\delta$ small, $v<\delta$ small and $R$ large with the split vacuum fixed. Combining (6)–(9) and canceling the common auxiliary energies gives
$$
 E_{\rm full}(\mathcal A,X)-E_{\rm full}({\rm reference})
       \ \ge\ c'\left(D+\|P\|_2^2+\|D_A Y\|_2^2\right) .             \tag{10}
$$
This is the asserted uniform comparison. Equality implies $P=0$ and $Y=0$, since $Y$ is parallel and zero off the compact perturbation. The true energy then reduces to the original Abelian sum. Its free part is strictly minimized at the gradient field, so equality fixes that curvature as well. The proof does not require uniqueness of the broken minimizer.

## 5. Nonlinear stability in the causal region

Use the time-independent reference solution on the open region $\Omega'$ at distance more than $L/16$ from both ends. For large $L$ this is far outside the modified collars. Through $|t|\le L/32$ the unperturbed smooth pair is stationary there. By finite propagation, a perturbation initially supported at distance at least $L/8$ from the ends stays compactly inside $\Omega'$ through this interval if its initial support is compact. We prove the estimate first for this case. The same inequalities apply for finite Sobolev norm without compact support at infinity by density in the operator estimates and spatial exhaustion, as explained below.

Use temporal gauge and the kinetic metrics. Denote the static Hessian by $\mathcal L$ and the infinitesimal gauge action at the reference by $G$. As in [the elliptic modification of the Hessian](k3-escape.md#3-a-negative-physical-eigenmode), use the Friedrichs operator
$$
                      H=\mathcal L+GG^*
$$
on $\Omega'$ with test fields compactly supported in the interior. By (10) the Hessian is nonnegative on these tests. Thus $H\ge GG^*\ge0$ as quadratic forms. In particular
$$
                       \|H^{-1/2}G z\|_2\le \|z\|_2                 \tag{11}
$$
with zero component in the kernel, by duality against the form domain. Use the gauge inner product matching the leading coefficient of the connection divergence. The principal part of $H$ is the scalar covariant Laplacian on all components. On fields supported a unit distance inside $\Omega'$ the graph norm of $(1+H)^{j/2}$ is equivalent to $H^j$ with uniform constants for each fixed nonnegative integer $j$. To see this, the first order estimate is the form estimate with the bounded zeroth-order terms and the $L^2$ norm. For higher orders use the local second order elliptic estimates in bounded background gauges from §3, summed over unit balls of bounded overlap, and iterate using the spectral norm for the lower powers. The support condition avoids boundary estimates. Sobolev product estimates have uniform constants by the same gauges.

Let $u$ be the displacement and $z=G^*u$. The nonlinear equations and constraint take the form
$$
   \ddot u+H u=N(u)+Gz,\qquad \dot z=-B(u)^*\dot u,                  \tag{12}
$$
as in [the constrained expansion](k3-escape.md#4-an-exact-solution-approaching-the-stationary-one-in-the-past). Here $B(u)$ is the zeroth-order change of the infinitesimal action and $N$ is at least quadratic with at most one spatial derivative. Write
$$
  M(t)=\sup_{0\le s\le t}
       \left(\|u(s)\|_{H^m}+\|\dot u(s)\|_{H^{m-1}}\right).
$$
While $M(t)\le1$, the $H^{m-1}$ norms of $N,\dot z$ are at most $C M(t)^2$ and $\|z(0)\|_{H^{m-1}}\le C\varepsilon$.

We give the propagator estimate to avoid an exponential loss from gauge or scalar zero modes. The homogeneous terms and the source $N$ in the wave formula cost at most $C(1+t)(\varepsilon+t M(t)^2)$ in the displayed norms by the spectral theorem. For $G z$ integrate once in time, using $z(s)=z(0)+\int_0^s\dot z(a)\,da$. The resulting displacement and velocity multipliers applied to $Gz(0)$ or $G\dot z(a)$ are respectively
$$
          \frac{1-\cos(\tau\sqrt H)}{H},
                          \qquad \frac{\sin(\tau\sqrt H)}{\sqrt H}
$$
at elapsed time $\tau$. At eigenvalues at least one these gain two and one derivatives respectively, so the $H^{m-2}$ source bound suffices. At eigenvalues below one use (11). After multiplication by $\sqrt H$ the multipliers there are bounded by $C\tau$ and one. This proves
$$
                  M(t)\le C_m(1+t)(\varepsilon+t M(t)^2).           \tag{13}
$$
For fields not compact at infinity, graph-norm statements for the supported data extend by cutting off at large radius in the Sobolev spaces. On a finite interval the energy-class wave formula with the actual sources (12) follows by uniqueness for the linear equation. One can obtain local Sobolev solutions by the first-order temporal-gauge evolution for curvature, covariant gradients and velocities, with uniform coefficients on the reference region. Commuting $m-1$ derivatives controls these first-order variables there. The spatial curl of the connection displacement is determined by the curvature and quadratic terms, and the divergence by $G^*u$ and the scalar displacement. The constraint in (12) gives the missing divergence regularity by time integration. Equivalently, (12) has a local integral construction in $H^m\times H^{m-1}$ with the above bounds and their Lipschitz versions, integrating $\dot z$ from its initial value. For constraint data its agreement with the true evolution follows from the gauge identity in §6 below. No approximation by unconstrained physical data is necessary.

A continuity argument in (13) gives $M(t)\le 2C_m(1+t)\varepsilon$ whenever $\varepsilon(1+t)^3$ is sufficiently small. This yields the result in §1 by decreasing $c_m$. Time reversal covers negative times. The argument treats the full displacement, with no restriction to a mode or a normal slice in the time evolution.

## 6. Constraint check and the charge reading

For precision in the integral construction one may evolve $z$ independently in (12). Initialize $z=G^*u$ and set $W=G^*u-z$. Let $\mathcal G=G+B(u)$ denote the instantaneous infinitesimal action. With $\nabla E$ the full energy gradient at the displaced configuration, (12) implies
$$
        \ddot u+\nabla E=-G W,\qquad
        \dot W=\mathcal G^*\dot u,\qquad
        \ddot W+\mathcal G^*G W=0 .
$$
The last identity uses $\mathcal G^*\nabla E=0$ and $B(\dot u)^*\dot u=0$. Both initial data for $W$ vanish by construction and Gauss. The last wave operator has scalar principal part, so uniqueness gives $W=0$. For the interval in question no boundary data enter. Indeed the linear wave propagators for $H$ have speed one by the local energy identity for its connection Laplace principal part. In the integral iteration the sources at each time are supported in the forward causal expansion of the initial support. This continues to hold in the limit and keeps $W$ zero near the inner boundaries. This also explains the support property used in §5 if one constructs the displacement directly from (12).

Use the [single-loop test](split-evolution.md#4-one-loop-and-the-open-sphere) for the reference solution, with its two arcs inside $|t|\le L/32$. They fit because the reference loop length is $o(L)$, and all their points stay in the stationary region. Along both paths the change of the gauge potential is $O(L\varepsilon)$ in uniform norm by the just-proved estimate and Sobolev embedding. The same is true of the scalar change. In a common initial framing the change of transport along a path is bounded by the integral of the norm of the connection difference in the given representation, since the transports are unitary. The time component vanishes in temporal gauge. This gives $O(L^2\varepsilon)$ for the two-path transport, without requiring the new fields to commute. A different common endpoint framing conjugates the relative transport. Consequently the limiting quarter rotation up to sign on the vacuum torus persists for this tolerance. This is a statement about parallel transport of ideal test charges, with no independent hypothesis that the physical particle in question exists.

The result removes a particular classical stability gap for the single-photon construction. It cannot be transferred to [the two-wall half turn](k3-half.md), whose charged plane has a different potential and an additional light variation. We do not yet control excursions out of the scalar neighborhood, general interactions with the ends after causal contact, quantum core production, or the full compactification.

The [checks](checks/split_stability.py) test the curl coefficient, radial derivative and scalar inequalities, magnetic truncation duality, spectral bounds and bootstrap constants. They do not verify the analytic arguments.
