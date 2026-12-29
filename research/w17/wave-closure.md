# Finite gravitating wave tubes with a prescribed limiting reading

**29 December 2026.** Fix the two charged Klein–Gordon fields of [the wave cylinder](wave-cylinder.md) in four dimensions, with positive mass $\mu$, charges $\pm q$ and azimuthal numbers $\pm k$, $k\ge1$. Taking a sufficiently small nonzero target $\eta$ of either sign, there exist smooth complete asymptotically flat Cauchy data on $\mathbb R^3$ with the following properties.

* The two scalars, their momenta and the magnetic field have compact support. The electric field and initial second fundamental form vanish. The net electric and magnetic charges vanish. There is no closed minimal surface.
* The data agree with the stationary-stress cylinder in domains growing in all spatial directions. The ADM mass is comparable to intrinsic tip distance. Both tend to infinity.
* The two positive classical Noether numbers may be taken equal to the **same prescribed sufficiently large integer**. This holds along the family at fixed $\mu,q,k,\eta$.
* On prescribed timelike comparison paths in the stationary region the relative phase for charge $q$ tends to $\exp(2\pi i\eta)$ with exponentially small error in tip distance. A punctured sphere near either end on the initial slice has the corresponding limiting exterior flux, up to sign. The magnetic form is globally exact.

We prove these claims by adapting [the finite dust construction](dust-closure.md). There are several changes. The matter now has tails, the axial warp factor can increase near the axis, and cutting off a wave rapidly can give a large gradient contribution to the Hamiltonian constraint. We keep the normal-gradient term separate. All statements are classical. Prescribing a classical Noether integral does not establish a quantum number eigenstate.

## 1. Scales, boundary and energy bounds

Write $\beta=\mu\sqrt\delta$ for the fixed inverse length of the wave solution. Use length coordinates scaled by $\beta$ and multiply the metric by $\beta^2$, so the radial variable is $x$ and the angular radius is $c$. Multiply the electromagnetic potential by $\beta$ and write it as $\mathcal A$. The mass, charge and frequency in this system are $m=\mu/\beta$, $Q=q/\beta$, $\Omega=\omega/\beta$. Thus $Q\mathcal A_\phi=\delta p$ and the magnetic amplitude is $\mathcal B=\delta^{3/2}b/e$. The scalar amplitude $F=\delta f/\sqrt{16\pi}$ is unchanged. At the initial time the two scalar fields and their future normal gauge derivatives are
$$
       \Psi_\pm=F e^{\pm i k\phi},\qquad
            \Pi_\pm=-i\lambda\Psi_\pm,\qquad \lambda=\Omega e^{-U}.
$$
We take positive target first. By [the estimates (8)](wave-cylinder.md#5-geometry-and-uniform-estimates),
$$
  \mathcal B^2+8\pi\left[(m^2+\lambda^2)F^2+(F')^2+h^2 F^2\right]
                                          \le C\delta e^{-x},       \tag{1}
$$
with $h=(k-\delta p)/c$. Here $C$ and the lower bounds below are uniform for sufficiently small $\delta$ before fixing the target.

Use [the boundary meridian (1)](dust-closure.md#1-a-long-domain-with-positive-boundary-curvature) in these units with $x,c$ in place of $r,C$. Replace the constant $4$ in $d\ell/d\theta$ by $D=12|\log\delta|$ and denote the smooth plateau function by $f_0$. Take $M\gg D$. Then $x=D\sin\theta$ up to $\theta=\pi/6$, and $x\asymp M$ on $[\pi/3,\pi/2]$. Use symmetry on the other half.
Denote the initial Gauss curvature by $K_0$ and use dots for meridian arclength derivatives. By the same formulas as for dust we have
$$
 K_0=-(c''/c)\cos^2\theta+(c'/c)\sin\theta\,\dot\theta,\qquad
     H_i=\dot\theta+(c'/c+V')\sin\theta>0 .
$$
On the polar caps $x\le D/2$ we have $K_0\gtrsim D^{-2}$ by the second term. Elsewhere $K_0\gtrsim\delta^2/x^2$, by the first term up to $\pi/3$ since $D/2$ exceeds the fixed tail threshold, and by the second term from $\pi/3$ to the equator. Consequently the ratio of the entire left side of (1) to $K_0$ tends uniformly to zero with $\delta$. The two bounds on the ratio are $O(\delta D^2)$ and $O(\delta^{-1} x^2 e^{-x})$ for $x\ge D/2$ in the latter case.

Use the convex Euclidean embedding there, with $\cos\psi=c'\cos\theta$ and $H_e=\dot\psi+\sin\psi/c$. In particular $H_e\ge H_i$ off the polar caps, since $V'<0$ there. On the caps $H_e/H_i$ has a uniform positive lower bound since $H_e\ge\sin\theta/c\ge1/D$ and $H_i\le C/D$. The two Euclidean principal curvatures are bounded above by an absolute constant for $\delta$ small with $k,e$ fixed. To check the poles, (8) of the wave construction gives $|c''|\le C\delta c$ (near zero use $\zeta'=O(\delta x)$). Thus $c\asymp x$, $1-c'=O(\delta x^2)$ on $x\le D/2$. Hence $\sin\psi\asymp x/D$ and $\dot\psi=O(D^{-1})$ there by the formula
$$
            \dot\psi=(-c''\cos^2\theta+c'\sin\theta\,\dot\theta)/\sin\psi .
$$
Elsewhere $\sin\psi\ge1/2$, $c\ge c(D/2)$ and $|c''|\le C$ by the tail bounds and $c\le x$. These estimates suffice even if $M$ grows very rapidly.

## 2. Electromagnetic and matter continuation

Use the [short smooth collar](dust-closure.md#3-a-smooth-collar) with spatial coordinate $t\in[0,\varepsilon]$, $\varepsilon<1/2$, interpolating interior and Euclidean parallel metrics by $\chi$. Continue $\mathcal A$, $F$ and $\lambda$ there by interpolating their interior values in Gaussian coordinates with their values at zero extended constantly in $t$, using the same $\chi$. The potential has only a $d\phi$ component. Gaussian normals preserve the angles $\phi$ off the poles. At either pole the potential coefficient vanishes quadratically in polar radius and the scalar amplitude is polar radius to power $k$ times a smooth even factor. Thus the resulting potential and complex fields are smooth, including the momenta. Their angular derivatives and the angular derivatives of their first $t$ derivatives are bounded for each fixed $M$ uniformly in collar shortening, by the $O(t)$ differences in the interpolation and the bound on $t\chi'$.

After the collar the metric on each leaf is the Euclidean parallel metric $\gamma(t)$, with area factor $J_t$ and curvature $K=K_0/J_t$ as in [the exterior equations](dust-closure.md#4-exterior-and-asymptotic-flatness). Freeze $\lambda$ and take
$$
             F(t)=a(t)F(0),\qquad \mathcal A(t)=a(t/M)\mathcal A(0),
$$
where $a$ is a fixed smooth cutoff between zero and one, one up to 1, zero past 2. Always take $\Psi_\pm,\Pi_\pm$ as in §1 with the new amplitudes. The electric densities cancel, the spatial momentum densities cancel, and the magnetic form is $d\mathcal A$. In particular no independent constraint has to be solved for the time derivative of the scalar amplitude. The extension will have no matter or gauge curvature for $t\ge2M$.
Write $d\mathcal A=\omega_t+dt\wedge\xi_t$ with both coefficients tangential. For the metric $N^2dt^2+\gamma(t)$ introduce
$$
 \begin{aligned}
 P &=|\omega_t|_\gamma^2+8\pi\left((m^2+\lambda^2)F^2
         +|d_\gamma F|_\gamma^2+|k\,d\phi-Q\mathcal A|_\gamma^2 F^2\right),\\
 Z &=|\xi_t|_\gamma^2+8\pi|\partial_t F|^2 .
 \end{aligned}                                                       \tag{2}
$$
The combination of the two tangential derivative terms is smooth even at the poles by the complex field formula. With the action normalization of [the cylinder](wave-cylinder.md#1-radial-equations), the scalar curvature constraint is $R=2P+2Z/N^2$. In [the spatial lapse equation (3)](dust-closure.md#2-the-spatial-evolution-equation) use $P$ in place of $8\pi\rho+|\omega|^2$ and $Z$ in place of $|\zeta|^2$. Both are independent of $N$. On the collar the argument with $N/H$ therefore applies, with bounded coefficients at fixed $M$, positive initial data $N(0)=1$, and exact agreement in an initial subcollar. Shorten the collar so every normal length there is at most one and
$$
   (1-M^{-2})H_e/H_i\le N(\varepsilon)
                                 \le (1+M^{-2})H_e/H_i .            \tag{3}
$$

For $t\ge\varepsilon$ we have
$$
          H N_t=N^2\Delta_\gamma N+(K+Z)N+(P-K)N^3.                \tag{4}
$$
For $t\le2$ in this exterior region $J_t$ is uniformly bounded above and $\gamma(t)\ge\gamma(0)$. The restriction of the spatial gradient of the initial wave to the boundary is bounded by its ambient norm. The cutoff gradient contribution to $Z$ here is bounded by $C F(0)^2$. Thus by (1) and the estimate relative to $K_0$, for sufficiently small fixed $\delta$ we have
$$
               P\le K/2,\qquad Z\le K\qquad(\varepsilon\le t\le2).
$$
At later times only the magnetic field contributes, so $P=a(t/M)^2 b_0^2/J_t^2\le K/2$ with $|b_0|=|\mathcal B\cos\theta|$ at zero. The remaining $Z$ is supported on $[M,2M]$ and is $O(M^{-4})$. Indeed the round norm of $\mathcal A(0)$ in Gauss coordinates is bounded uniformly in $M$ by $\sup|\mathcal A_\phi|/\sin\psi$ with the quotient taken pointwise, using quadratic vanishing at the poles and $\sin\psi\ge1/2$ off the caps. The metric satisfies $\gamma(t)\ge t^2 g_{\rm round}$.
A positive constant $c_0\le1$ independent of $M$ is a lower barrier from (3) onward. An upper barrier up to $t=M$ is $\max(2,\sup N(\varepsilon))$. On $[M,2M]$ a larger finite constant using $\sup Z/K$ suffices. This yields smooth continuation and a complete asymptotically flat end as in the dust construction. In the scalar-flat final region the extrema of $1-N^{-2}$ obey the same damping comparison for either sign (at a minimum use the reversed inequality). Thus $N-1=O(1/t)$ also if the solution dips below one. There are no closed minimal surfaces by the positive outward mean curvatures of the leaves, including the collar, and of cylinders in the interior.

## 3. Mass and Noether integrals

Use the two quasilocal masses $m_1,m_2$ from [the mass calculation](dust-closure.md#5-mass-and-distances), using $m_1$ to distinguish the first from the scalar mass parameter. For $t\ge\varepsilon$ both tend to the ADM mass in the present units. Their derivatives from (4) are
$$
 \begin{aligned}
 8\pi m_1'&=\int(2K-K/N-(K-P)N+Z/N)\,dA_t
                                         \le\int(2P+Z/c_0)\,dA_t,\\
 8\pi m_2'&=\int\left(|\nabla_\gamma\log N|^2+P+Z/N^2\right)dA_t\ge0 .
 \end{aligned}                                                       \tag{5}
$$
The integral in $t$ of the upper bound is uniformly bounded. For $t\le2$ this follows from $\int K\,dA_t=4\pi$. For $t\ge2$ use $J_t\ge(1+t\sqrt{K_0})^2$ to obtain
$$
      \int_2^\infty\int P\,dA_t\,dt
                  \le\int b_0^2 K_0^{-1/2}\,dA_0\le C_\delta .
$$
In the last step $K_0^{-1/2}\le C_\delta(1+x)$ and $b_0^2\le C_\delta e^{-x}$, while $dA_0=c\,d\ell\,d\phi$ with $c\le x$. On the first half $x$ is concave in $\ell$ and reaches order $M$ in arclength of order $M$. Thus $x\gtrsim\ell$ there. The mixed magnetic integral on $[M,2M]$ is $O(M^{-1})$ as the areas are $O(M^2)$.

The integral of $H$ over the initial Euclidean leaf is $O(M)$ as in the dust case, giving $m_1(\varepsilon)=O(M)$ by (3). For the lower bound on $m_2(\varepsilon)$ the only possible negative contributions are bounded by $O_\delta(1)$ from the two fixed polar caps and $O(M^{-2})\int H\,dA_\varepsilon$ elsewhere, using (3). On a fixed interval inside $(\pi/3,\pi/2)$,
$$
         H_e/H_i\gtrsim M^{1-p_\phi}\to\infty,\qquad
                     H_e\,dA_0\ge\sin\theta\,d\ell\,d\phi.
$$
The interval contributes at least a positive multiple of $M$. Thus (5) gives ADM mass comparable to $M$. The intrinsic tip distance is comparable to $M$ and the axial distance along the axis to $M^{1-p_z}$ by the same meridian and Lipschitz bounds, since the [gravitational powers](wave-cylinder.md#5-geometry-and-uniform-estimates) have the same signs. Multiplication by the fixed length $\beta^{-1}$ restores physical units.
For a single species the conserved classical number in physical units is
$$
           \mathcal N_\pm=\beta^{-2}\int\lambda F^2\,d{\rm vol}_h .  \tag{6}
$$
This is the integral of $-\operatorname{Im}(\overline\Psi_\pm\Pi_\pm)$ with the units restored. The charge currents are the corresponding number currents times $\pm q$. In particular the two numbers agree and are positive. The invariance of the separate phase rotations is used here. The interior contribution in (6) is comparable to $M^{1-p_z}$, by the length in the $z$ coordinate at any fixed small positive $x$, the upper bound on that length and integrability of $\lambda F^2 c e^V$ in $x$. On the exterior where the scalar is still present the coefficient $\lambda F^2$ is bounded by a constant times $P$. The integral with $dA_t\,dt$ is bounded by §3 and the extra density factor $N$ is $O_\delta(M^{1-p_\phi})$. Indeed $H_e/H_i$ has this bound. On the caps this is immediate for fixed $\delta$, while off the caps $H_i\gtrsim 1/x$ and $H_e\le C_\delta/c$ by the formula for $\dot\psi$, (8) of the wave construction and $\dot\theta c\le1$. The collar contribution can be kept below one for each $M$ by shortening it. Consequently $\mathcal N_\pm\asymp M^{1-p_z}$, and the ADM mass divided by this number tends to zero. The oppositely charged configuration is electrically neutral.

The choices can be made continuously in $M$ on a whole half-line. To see this use fixed sphere coordinates $\theta,\phi$. On each compact parameter interval all interior and boundary data in the collar estimates have uniform bounds and strictly positive minima for the required mean curvatures. First choose the length of the transition in $\log(t/\varepsilon)$ continuously large enough that the trace stays positive. This can be done by majorizing the required compact-interval bounds by a continuous function, using enlarged overlapping intervals. After this choice the short-collar estimates are again uniform on compact parameter intervals. Choose a continuous positive $\varepsilon(M)$ below the required upper bounds in the same way by majorizing their reciprocals. The equations are uniformly parabolic locally in these parameters on every finite interval needed for (6), with smooth coefficients continuous in $M$ including their derivatives in the leaf and $t$ variables. Continuous dependence follows for instance by subtracting the two equations and applying linear parabolic comparison on compact parameter neighborhoods with common positive bounds. The integral in (6) is thus continuous and tends to infinity. It takes every sufficiently large real value, in particular every sufficiently large integer, at $M$ necessarily tending to infinity with that value.

## 4. Reading and scope

Local smooth evolution and causal uniqueness now follow from a quasilinear system of wave equations. Use wave coordinates, the electromagnetic reduction with $\partial_\nu(g^{ab}\partial_a\mathcal A_b)$ in [the evolution argument](dust-reading.md#1-evolution-of-two-charged-dust-species), and the full covariant scalar equations. Their lower terms involve at most first derivatives of the metric, potential and fields. The scalar equations give current conservation, so the electromagnetic gauge propagates from the Gauss law. Then the full stress is conserved and the coordinate gauge propagates from the Einstein constraints. As in [the optical estimate](dust-reading.md#2-time-available-to-the-probe) the static-stress development contains the comparison paths at $x=c_1 M$ for small fixed $c_1>0$, for time of order $M^{p_\phi-p_t}$ inside an available time of order $M^{1-p_t}$. This uses the standing waves on the stationary metric. Motion at equal opposite angular speeds between antipodes gives equal proper times and relative gauge phase
$$
       \exp(2\pi i Q\mathcal A_\phi(c_1 M))
           =\exp(2\pi i\delta p(c_1 M))=\exp(2\pi i\eta)+O(e^{-c_2 M})
$$
for some $c_2>0$, by the magnetic tail. A change of both winding signs and of the potential gives the result at negative target.

For an initial punctured sphere use [the same surfaces](dust-reading.md#3-exterior-flux-at-a-finite-end) at arclength $M^\alpha$ and normal coordinate $M^\alpha$, $0<\alpha<p_\phi$. The lower bound $N\ge c_0$ and upper bound $N=O_\delta(M^{1-p_\phi})$ suffice for the same distance estimates. Remove the transverse disk $x<x_h$ at the base of the surface with $x_h\to\infty$ and $x_h=o(M^\alpha)$. Stokes' theorem gives the exterior flux multiplied by $Q/(2\pi)$ equal to $\pm\delta p(x_h)$ **exactly**, even when the side carries residual field and the corners are rounded. The remaining disk and side lie at growing distance from any fixed transverse core, by the Lipschitz bound on $x$ continued along the normals. The leaf piece lies at growing distance from all matter outside the collar as well as from the interior. There are exponentially small tails of the interior matter in the measurement region.

These results exclude an inference from this collection of classical observations to intrinsic magnetic charge. The two matter fields have prescribed integer angular numbers and can have integer integrated classical occupations. Their electromagnetic connection is nevertheless globally defined and their flux continuously tunable. No claim is made about microscopic charged content in an arbitrary quantum-gravity vacuum, decay of a prepared state, or backreaction of the measuring particle.
The [checks](checks/wave_closure.py) cover matter cancellation, gradient terms, mass derivatives, scaling and exterior estimates.
