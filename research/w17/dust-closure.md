# A finite smooth solenoid in asymptotically flat constraint data

**29 December 2026.** In four spacetime dimensions, fix a weak-branch [smooth dust cylinder](dust-cylinder.md) of nonzero magnetic flux. There are smooth complete Einstein–Maxwell initial data with two charged dust species on $\mathbb R^3$, one asymptotically flat end and **no closed minimal surface**. They agree exactly with the cylinder data on growing domains, with a fixed material radius and fixed flux. The ADM mass grows above and below linearly in the intrinsic tip distance. The magnetic field exits through two caps. It is a smooth globally exact two-form. No magnetic point or line source is introduced even where the current stops.

In particular the full constraint equations, the absence of an initial horizon of this type and an arbitrarily long segment of exact stationary initial data cannot by themselves distinguish an intrinsic fractional magnetic sector. We give the details of the extension rather than positing a material end wall. The lapse used below is **spatial**, in the direction of a foliation of the initial slice.

## 1. A long domain with positive boundary curvature

Use core radius one. All lengths can be scaled at the end as in [the cylinder construction](dust-cylinder.md#3-exterior-scaling-and-particle-kinematics). The interior spatial metric, initial second fundamental form and fields are
$$
    h_i=dr^2+e^{2V(r)}dz^2+C(r)^2d\phi^2,\qquad
    K_{\rm space}=0,\quad E=0,\quad F_i=B C\,dr\wedge d\phi.
$$
The interior momentum and electric density are zero, and the energy density $\rho$ is the combined dust energy in the static frame. For $r>0$ we have $C''<0$, $0<C'<1$, $V'<0$ and $C'/C+V'>0$.

Make a smooth sphere of revolution with meridian parameter $\theta\in[0,\pi]$, arclength $\ell$ and
$$
 \frac{d\ell}{d\theta}=4+M f(\theta),\quad
 \frac{dr}{d\ell}=\cos\theta,\qquad
 \frac{dz}{d\ell}=e^{-V(r)}\sin\theta .                               \tag{1}
$$
Here $M\to\infty$ and $f$ is a fixed smooth symmetric function about $\pi/2$, zero for $\theta\le\pi/6$, increasing to one on $(\pi/6,\pi/3)$ and then constant to the equator. Start at $r=0$, center $z$ at zero. Symmetry gives $r=0$ at the other pole. Near a pole $r=4\sin\theta$ and $z$ is a smooth even function of $r$ by axis regularity. The domain bounded by this surface is denoted $\Omega_M$.

Use primes on $C,V$ for radial derivatives and dots on $\theta$ for arclength derivatives in this section. The induced metric $\gamma_0=d\ell^2+C(r)^2d\phi^2$ has Gauss curvature
$$
                 K_0=\frac{-C''\cos^2\theta+C'\sin\theta\,\dot\theta}{C}>0 .
$$
The outward mean curvature in $h_i$ is $H_i=\dot\theta+(C'/C+V')\sin\theta>0$. These formulas extend with strict positivity at the poles. The induced metric embeds as a strictly convex Euclidean surface of revolution, with radius $C(r)$ and tangent angle $\psi$ given by
$$
 \cos\psi=C'\cos\theta,\qquad
 \dot\psi=\frac{-C''\cos^2\theta+C'\sin\theta\,\dot\theta}{\sin\psi}.
$$
Indeed the resulting profile has unit speed and is smooth at the poles since $C=r+O(r^3)$ is smooth odd there with nonpositive cubic coefficient, and $r=4\sin\theta$ near the pole. The embedded Euclidean mean curvature is $H_e=\dot\psi+\sin\psi/C$.

In fact $H_e>H_i$. On the first half, monotonicity of $d\ell/d\theta$ gives $C\dot\theta\le r\dot\theta\le\sin\theta\le\sin\psi$ by integrating (1). The second half is symmetric. Hence
$$
 H_e-H_i=\frac{-C''\cos^2\theta}{\sin\psi}
     +(\sin\psi-C'\sin\theta)
                   \left(\frac1C-\frac{\dot\theta}{\sin\psi}\right)
                        -V'\sin\theta>0
$$
away from the poles. At the poles $C'''(0)<0$ by the cylinder equation at positive central density, so the limiting difference is strictly positive there too.

Write $F_i|_{\partial\Omega_M}=b_0\,dA_0$. Then $b_0=B\cos\theta$ up to orientation. Its support lies in the two fixed caps $r\le1$ and the fluxes there are $\pm\Phi$. On these caps $K_0$ has a uniform positive lower bound for all small enough cylinder parameter $\delta$ by (1)–(2) of [the interior construction](dust-cylinder.md) and convergence to the radius-four round cap as $\delta\to0$. Since $B=O(\delta^3)$ we may fix the cylinder once with
$$
                               b_0^2\le K_0/2 .                      \tag{2}
$$
Uniform convergence of the needed radial ratios follows directly from (2) there, $C/r\to1$, $C'\to1$, and the uniform estimates for $a/r,b/r$ from the integral equations. Condition (2) is scale invariant.

## 2. The spatial evolution equation

Let $\gamma(t)$ be metrics on the sphere, $k=\tfrac12\partial_t\gamma$ and $H=\operatorname{tr}_{\gamma} k>0$. Put
$$
     h=N^2dt^2+\gamma(t),\qquad F=\omega(t)+dt\wedge\zeta(t)
$$
for a tangential two-form and one-form. The electric and momentum constraints continue to hold with electric field and initial extrinsic curvature zero and with equal opposite streams. Require $dF=0$. The remaining constraint is
$$
        R(h)=16\pi\rho+2|F|_h^2 .
$$
The scalar curvature formula, compare [Shi and Tam, (1.10)](https://arxiv.org/pdf/math/0301047v1), gives
$$
 H\,\partial_t N=N^2\Delta_\gamma N+
 \left(\partial_t H+\frac{H^2+|k|^2}{2}+|\zeta|^2\right)N
       +\left(8\pi\rho+|\omega|^2-K_\gamma\right)N^3 .               \tag{3}
$$
Here $K_\gamma$ is the Gauss curvature, $\Delta$ is divergence of gradient, and the tangential norms use $\gamma$. Indeed the mean curvature in $h$ is $H/N$ and
$$
 R(h)=2K_\gamma-\frac{H^2+|k|^2}{N^2}
                  -2N^{-1}\partial_t(H/N)-2N^{-1}\Delta_\gamma N .
$$
We use (3) forward in the outward direction. All functions are real and the differential equation is scalar parabolic while $N>0$.

## 3. A smooth collar

For each finite domain use a sufficiently short collar $0\le t\le\varepsilon$. Denote by $\gamma_i(t)$ the induced metrics of the parallel surfaces just outside the chosen boundary in the infinite interior solution, in unit Gaussian normal coordinates. Denote by $\gamma_e(t)$ the Euclidean outward parallel metrics from the convex embedding. Both have the same initial metric. Interpolate by
$$
                 \gamma=(1-\chi)\gamma_i+\chi\gamma_e
$$
where $\chi=0$ near zero, $\chi=1$ near $\varepsilon$ and $|t\chi'(t)|$ is sufficiently small. Such a cutoff is a fixed smooth transition in $\log(t/\varepsilon)$ over a sufficiently large fixed range for this domain. Since $\gamma_e-\gamma_i=O(t)$ in every fixed angular norm, this gives a uniform positive lower bound for $H$ on the collar as $\varepsilon\downarrow0$ for **fixed** $M$. The leading traces at zero are the positive numbers $H_i,H_e$ pointwise. The extra derivative term can be made smaller than half their common lower bound. All fixed angular derivatives of $\gamma,k,H$ stay bounded in the same limit.

In the interior Gaussian coordinates write $F_i=\omega_i+dt\wedge\zeta_i$. If $\Theta(t)=\int_0^t\zeta_i(u)\,du$, set
$$
                  F=\omega_i(0)+d\big((1-\chi)\Theta\big).
$$
This is closed and agrees with the interior data at the inner edge by $dF_i=0$. It is purely tangential and equal to the fixed initial two-form near the outer edge. Both components and all fixed angular derivatives stay bounded as the collar is shortened. Interpolate $\rho$ from the interior by a smooth nonnegative cutoff, zero near the outer edge. Use velocities along the azimuthal unit vectors of the new metric with opposite equal speeds, continuing the old speeds and cutting off smoothly before the outer edge. This is smooth also at the poles since the speeds vanish linearly there with smooth even quotient in polar radius, and the metric is smooth and rotationally invariant. For the two rest densities use $\rho(1-v^2)/2$. No charged matter remains outside the collar.

Start (3) at $N(0)=1$. To control the potentially large $\partial_t H$ put $w=N/H$. Its equation is
$$
  \partial_t w=w^2\Delta_\gamma(Hw)
     +\left((H^2+|k|^2)/2+|\zeta|^2\right)w/H
                         +(8\pi\rho+|\omega|^2-K_\gamma) H w^3 .    \tag{4}
$$
On any fixed positive interval of $w$ about its initial range the coefficients including angular derivatives are bounded independently of $\varepsilon$ at fixed $M$, and the equation is uniformly parabolic. In particular
$$
                         w(t)=H_i^{-1}+O_M(t)
$$
in uniform norm by the barriers $H_i^{-1}\pm C_M t$, substituting the smooth initial function in (4). Take $\varepsilon$ sufficiently small. For fixed $\varepsilon$ the coefficients are smooth on the closed collar. The scalar parabolic existence and continuation argument applies through its end. In detail bounded positive solutions of (4) have interior Hölder control by uniform parabolicity with bounded lower terms and drift, followed by linear Schauder estimates and bootstrapping, so continuation at a positive first bad time is possible. The same argument applies on finite intervals in §4. Where the data still agree with the interior solution, uniqueness gives $N=1$. Thus the joining is smooth, including at the initial boundary. Near the outer edge $N$ is uniformly close to $H_e/H_i$ as the collar shrinks. We can in particular arrange $N(\varepsilon)>1$ everywhere.

The collar thickness is allowed to depend on $M$. This construction does not require that the Euclidean and physical second fundamental forms of the original boundary agree. Directly changing between them at one surface could leave a corner.

## 4. Exterior and asymptotic flatness

Continue with $\gamma_e(t)$ all the way out. With $\kappa_1,\kappa_2>0$ the principal curvatures of the Euclidean embedding at zero, set
$$
       J_t=(1+t\kappa_1)(1+t\kappa_2),\qquad
       H=J_t'/J_t,\qquad K=K_0/J_t .
$$
The prime here denotes $\partial_t$. The two-form remains $b_0\,dA_0$, with norm $|b_t|=|b_0|/J_t$. Thus (2) gives $b_t^2\le K/2$. Now (3) reduces to
$$
           H N_t=N^2\Delta_\gamma N+K(N-N^3)+b_t^2 N^3.             \tag{5}
$$
The constants one and $\max(\sqrt{2},\max N(\varepsilon))$ are lower and upper barriers. This gives a global smooth solution by the finite-interval continuation argument of §3.

For each fixed interior domain, in Gauss map coordinates $t^{-2}\gamma_e(t)$ tends smoothly to the unit round metric with error $O(t^{-1})$. Also $t H=2+O(t^{-1})$, $t^2 K=1+O(t^{-1})$, $b_t=O(t^{-2})$, with angular and logarithmic time derivatives of the errors of the same orders. At a spatial maximum of $N$ the quantity $y=1-N^{-2}\ge0$ satisfies
$$
                \partial_{\log t} y\le
                     -\frac{2tK}{H} y+\frac{2t b_t^2}{H}.
$$
The coefficient is $1+O(t^{-1})$ and the forcing is $O(t^{-2})$, so integration at the maximum yields $N-1=O(t^{-1})$. In $\log t$ the equation is uniformly parabolic for large $t$. On translated intervals of length two the bounded solution has uniform interior derivative estimates as in §3, since all the rescaled coefficients have uniform bounds. Applying the linear interior estimates on smaller intervals to $N-1$ with the pure forcing $t b_t^2/H$ gives $O(t^{-1})$ for each fixed number of angular and logarithmic time derivatives.

In the Euclidean exterior coordinates the metric difference is $(N^2-1)dt^2$, thus it and its first two Cartesian derivatives are $O(t^{-1-j})$ at derivative order $j=0,1,2$. The scalar curvature $2 b_t^2$ there is integrable. This is a complete asymptotically flat end. The full manifold is diffeomorphic to $\mathbb R^3$, so the closed smooth magnetic form is exact everywhere. In particular a meridian signal can coexist with trivial magnetic topology.

## 5. Mass and distances

Set
$$
             m(t)=\frac{1}{8\pi}\int H(1-N^{-1})\,dA_t .
$$
This tends to the ADM mass. To check the normalization directly, on the Euclidean parallel surfaces the ADM flux integrand for the perturbation $(N^2-1)dt^2$ dotted with the Euclidean normal is $H(N^2-1)$, by the unit-speed distance coordinate. Division by $16\pi$ and the decay above give the same limit as $m(t)$. These surfaces can replace the coordinate spheres because their radii differ from $t$ by bounded amounts for fixed $M$ and the divergence of the linear ADM integrand is integrable by the scalar curvature and the derivative bounds. Compare the scalar-flat calculation in [Shi and Tam, §2](https://arxiv.org/pdf/math/0301047v1).

Differentiate using $H'+H^2=2K$ and (5). The integrated Laplacian vanishes, giving
$$
       8\pi m'(t)=\int\left(2K-K/N-(K-b_t^2)N\right)dA_t
                      \le 2\int b_t^2\,dA_t .                        \tag{6}
$$
Indeed the last two positive costs sum to at least $2\sqrt{K(K-b_t^2)}$. The upper bound is integrable uniformly in $M$, since the field support lies over two fixed caps on which both Euclidean principal curvatures have a fixed positive lower bound. Thus $\int b_t^2\,dA_t=\int b_0^2/J_t\,dA_0=O((1+t)^{-2})$ there, uniformly in $M$. The initial $m(\varepsilon)$ is at most $\int H\,dA_\varepsilon/(8\pi)=O(M)$. Indeed the Euclidean mean curvature integral at zero is
$$
                 2\pi\int(C\dot\psi+\sin\psi)\,d\ell
                         \le 2\pi(\pi C_{\max}+\ell_{\rm total})
$$
and at $\varepsilon$ the increase is $8\pi\varepsilon$ by the parallel formula. This proves an $O(M)$ upper bound on ADM mass. The estimate on the field term is an upper bound on its contribution to (6), without identifying the ADM mass with the integral of a local energy density.

For a lower bound use a second integral with the **same** limit,
$$
      m_2(t)=\frac{1}{16\pi}\int H(1-N^{-2})\,dA_t .
$$
The difference is the integral of $H(1-N^{-1})^2/(16\pi)$, tending to zero by the decay. Now (5) gives the exact identity
$$
          8\pi m_2'(t)
             =\int\left(|\nabla_\gamma\log N|^2+b_t^2\right)dA_t.    \tag{7}
$$
Indeed before angular integration by parts the gradient term is $N^{-1}\Delta_\gamma N$, and the curvature terms cancel.

At $t=\varepsilon$ this second integrand for the mass is nonnegative everywhere since $N>1$. On a fixed angular subinterval inside $(\pi/3,\pi/2)$ we have $r\asymp M$, $C\asymp M^{p_\phi}$, $H_i=O(M^{-1})$ and $H_e\ge \sin\theta/C$. Thus $H_e/H_i\to\infty$ there. For each $M$ shorten the collar enough that $N(\varepsilon)\ge 2$ on that interval for all large $M$. Moreover $H(\varepsilon)dA_\varepsilon\ge H_e\,dA_0$ by the parallel formula, and $H_e\,dA_0\ge\sin\theta\,d\ell\,d\phi$. The interval has arclength comparable to $M$. This proves $m_{\rm ADM}\ge m_2(\varepsilon)\ge cM$. Both bounds use constants for a cylinder fixed once and for all.

The axial distance between tips along the axis is $L\asymp M^{1-p_z}$, while the **intrinsic distance allowing shortcuts** is comparable to $M$. In fact $r_{\max}\asymp M$ by (1) and on a fixed angular interval strictly inside the plateau of $f$, $r\asymp M$ and $e^{-V}\asymp M^{-p_z}$ by [the outer powers](dust-cylinder.md#3-exterior-scaling-and-particle-kinematics). These give the bounds on $L$ using $e^{-V}\le C_* M^{-p_z}$ on the full interior. Travel along the boundary meridian gives the upper bound for the intrinsic distance. For the lower bound use the function $M^{p_z}z$ inside and extend it constantly in the collar and exterior normal coordinate $t$. Its gradient norm inside is bounded independently of $M$. On each outer surface the norm is at most a fixed multiple of the initial tangential bound, since the Euclidean parallel metrics increase and the interpolation can be kept within a factor two of $\gamma_0$ on the collar. This continuous piecewise smooth function is uniformly Lipschitz and its values at the tips differ by order $M$.

Finally every exterior or collar leaf has positive outward mean curvature $H/N$. A closed minimal surface reaching such a leaf would have a largest $t$, impossible by the tangency principle. If instead contained in the interior, at its largest $r>0$ it would touch a cylinder of positive outward mean curvature $C'/C+V'$, again impossible. The same argument applies at the common boundary using the smooth collar there. Since the initial extrinsic curvature vanishes, there is no closed marginally outer trapped surface initially. We make no assertion of global future visibility.

The [checks](checks/dust_closure.py) test boundary curvatures, the scalar evolution, the two source signs, mass and growth laws.

## 6. Compact magnetic support if desired

The preceding radial continuation has equal and opposite fluxes in separate angular sectors at infinity. Even that asymptotic field can be removed. Take $T=M$ large in the fixed radius-one units. In Gauss map coordinates let $\alpha$ be a smooth primitive of $b_0\,dA_0$ on the unit sphere. It exists because the integral is zero. Its round norm can be bounded uniformly. Indeed the form is supported on the two fixed caps where the Gauss maps are independent of $M$. Use the axisymmetric primitive with $d\phi$ coefficient given by the cumulative flux divided by $2\pi$, constant in the belt. Near the poles it vanishes quadratically in polar angle.

At $t\ge T$ replace the magnetic form by
$$
                            F=d(\lambda(t/T)\alpha),
$$
where $\lambda$ is one through a neighborhood of $[0,1]$ and zero near $[2,\infty)$, between zero and one. This agrees with the previous choice up to $T$ and gives a smooth field with compact support. On $[T,2T]$ the new tangential magnitude is $|\lambda b_t|$ and the new mixed coefficient has norm $|\zeta|=O(T^{-2})$ since $\gamma_e(t)\ge t^2 g_{\rm round}$ in Gauss coordinates. Equation (5) now has $\lambda^2 b_t^2$ in place of $b_t^2$ and the additional term $|\zeta|^2 N$ on the right. One remains a lower barrier and there is still a finite upper bound, for example on this compact interval using a constant at least $\max N(T)$ and $\max\sqrt{2+2|\zeta|^2/K}$. Beyond $2T$ the equation is scalar flat with the same asymptotic estimates.

The integrand for $8\pi m'$ acquires the extra term $|\zeta|^2/N$ and that for $8\pi m_2'$ acquires $|\zeta|^2/N^2$. Both use the new tangential field. The integral of the extra term for $m$ over the whole transition is $O(T^{-1})$, since $N\ge1$ and the parallel area is $O(T^2)$ there. For this last bound use the initial area $O(M^2)$, the mean curvature integral $O(M)$, and $\int K_0\,dA_0=4\pi$ in the parallel formula. Thus both linear mass bounds, all interior data and the absence of closed minimal surfaces persist. No asymptotic angular flux is needed.
