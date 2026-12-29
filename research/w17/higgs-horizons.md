# Two separate charged horizons at logarithmic confinement cost

**29 December 2026.** We construct smooth classical initial data satisfying the Einstein and matter constraints in the [mass comparison](higgs-mass.md), with two charged inner ends and no material source balls. For every fixed $p$ with broken magnetic component $b(p)\ne0$, every fixed equal pole strength $a>0$ and all sufficiently large $L$ we obtain the following.

* The only connected closed embedded minimal surfaces are two strictly stable spheres. They enclose the separate inner ends, have bounded area and carry opposite fluxes $p,-p$. Their physical distance is $L(1+o(1))$.
* With $V_*=\sinh(\kappa v)/\kappa$ and $\kappa^2=2\pi G_N$, the outer ADM mass is
$$
             M=\frac{2\pi V_*^2 L}{\log L-\log\log L+O(1)} .          \tag{1}
$$
* The real flux on a sphere with one small round cap deleted converges to the projected charge $Pp$ of [the mixed-photon calculation](higgs-flux.md#1-coupling-and-projection). The cap gives its opposite phase modulo integral periods.

The extrinsic curvature vanishes, so minimal surfaces are marginally outer trapped on this slice. We use the term horizon in this initial-data sense. The construction does not assume static equilibrium or produce a spacetime event horizon theorem. The upper comparison uses no smallness restriction on $\kappa v$.

## 1. Gauge data

Put $o_1,o_2$ on the $z$-axis at $0,L$ and take $r_i=|x-o_i|$, $\rho$ the cylindrical radius, $d$ distance to their closed segment, $R=\ell=\log L$. The spatial manifold is the complement of the two points. Use Euclidean contractions unless otherwise indicated. Let $B_0$ be the Coulomb two-form of flux one from $o_1$ and minus one from $o_2$. With $T$ the unit two-form current of the oriented segment and $\zeta_R$ a smooth radial probability mollifier supported in radius $R/4$, take
$$
 T_R=T*\zeta_R+B_0-B_0*\zeta_R,\qquad
 Z=(Pp) B_0+(p-Pp)T_R .                                             \tag{2}
$$
Identify vector fields with two-forms using Euclidean volume, orienting the segment so $\operatorname{div} T=\operatorname{div} B_0$. The Coulomb corrections vanish off the two $R/4$ balls by radial symmetry. Thus $T_R$ is supported in $d\le R/4$ and $Z$ is closed on the spatial manifold. Its periods are integral, so the magnetic components have connections in the prescribed normalization. Near either puncture the singular part is the full signed Coulomb field $\pm p/(4\pi r_i^2)$ radially. The smooth difference tends to zero with all derivatives on fixed neighborhoods as $L\to\infty$. For $K=\tfrac12 G(Z,Z)$ one has
$$
            K\le C_p\left(\sum_i r_i^{-4}
                           +R^{-4}\mathbf 1_{d\le R}\right) .         \tag{3}
$$

The span of $p,Pp$ is isotropic since $P$ gives a symplectically orthogonal splitting. Thus the electromagnetic momentum density vanishes. Indeed in an orthonormal frame it is proportional to the contraction of $\sigma(Z_i,Z_j)$ with the alternating spatial tensor, writing the fluxes as vectors. In [kinetic and theta coordinates](conifold-limit.md#1-which-entries-of-the-coupling-matter) the electric contribution to the cross product with $B$ uses $D-XB$ and the symmetric $X$ drops out. The conformal spatial metric only rescales components. Set the scalar velocities to zero. This verifies momentum and Gauss constraints with zero extrinsic curvature. The broken curvature vanishes off the capsule $d\le R/4$, whose exterior is simply connected. Use a parallel frame there for all charged scalars.

## 2. A scalar profile built from capacity

Let $s$ be harmonic outside $d\le R$, zero on that capsule and one at infinity, extended by zero inside. Write $\mathcal C=\int|\nabla s|^2$ for its Newtonian capacity with the Dirichlet normalization. The exterior Dirichlet problem here is elementary. One may minimize the Dirichlet integral of $1-s$ in the homogeneous Sobolev space with value one on the capsule. Truncation gives $0\le s\le1$, and comparison with tangent ball potentials gives continuity at its boundary. The exterior expansion is $1-s=\mathcal C/(4\pi |x|)+O_L(|x|^{-2})$ by harmonicity and integration by parts. Comparing to the radial-in-$d$ cutoff of [the flat trial](higgs-energy.md#2-trial-fields) gives
$$
 \mathcal C\le \frac{2\pi L}{\ell-\log\ell}
                            +O(L/\ell^2).                            \tag{4}
$$
We will need an estimate uniform along the entire segment, including the tips,
$$
 |\nabla s|\le C/(R+d),\qquad
       \sup_{d>R}d|\nabla s|=o(1)\quad(L\to\infty).                   \tag{5}
$$
We give the proof in §5.

With $\tau=\tanh(\kappa v)$ consider on $0\le s\le1$
$$
 U_0(s)=\kappa^{-1}\operatorname{arctanh}(\tau s),\qquad
 Q_0(s)=\cosh(\kappa v)\sqrt{1-\tau^2s^2}.
$$
Then $U_0(0)=0$, $U_0(1)=v$, and
$$
 -Q_0''=\kappa^2 (U_0')^2 Q_0,\quad Q_0'(0)=0,\quad
 Q_0(1)=1,\quad -Q_0'(1)=\kappa^2 V_*^2 .                            \tag{6}
$$
These profiles have $Q_0=A(U_0)$ for the test in [the lower bound](higgs-mass.md#2-a-test-of-the-constraint-adapted-to-the-higgs-field), and $z(U_0(s))=V_*s$.

For smoothness modify $U_0$ at $s\le 2/\ell$, multiplying it by a smooth cutoff zero on $s\le 1/\ell$ and one on $s\ge 2/\ell$, of derivative $O(\ell)$. Call the result $U$. Solve the first three conditions in (6) with $U,Q$ in place of $U_0,Q_0$. Since $U'$ is uniformly bounded and $(U')^2-(U_0')^2$ is $O(1/\ell)$ in $L^1$, one has $\|Q-Q_0\|_{C^1}=O(1/\ell)$. This follows by integrating the first-order system from zero with fixed initial value and dividing by the value at one, which stays away from zero. In particular $1\le Q\le C$ by positivity and concavity. Put
$$
 h=(U(s)/v)h^\infty,\quad H=|\nabla U(s)|^2,\quad q_0=Q(s),\qquad
                    -\Delta q_0=\kappa^2 H q_0 .                     \tag{7}
$$
The scalar field extends by zero in the interior, with $V=0$ everywhere since the moment maps scale together. Both $h$ and $q_0$ are smooth across the boundary since $U$ vanishes and $Q$ is constant in a neighborhood of $s=0$. This also bypasses the change of boundary curvature where the cylindrical part meets the hemispheres.

## 3. Solving the Hamiltonian constraint

Let $\mathcal N$ denote convolution with $1/(4\pi|x|)$ and $\mathcal T f=\mathcal N(\kappa^2 H f)$. We solve
$$
        -\Delta\psi=\kappa^2(H\psi+K\psi^{-3}),\qquad
         \psi=q_0+b+w,\qquad b=a/r_1+a/r_2.                           \tag{8}
$$
This gives exactly the remaining constraint. From (7), $\mathcal T q_0=q_0-1$. In the sup norm weighted by $q_0$, meaning $\|f/q_0\|_\infty$, the positive operator $\mathcal T$ therefore has norm at most $1-1/\sup q_0<1$ uniformly in $L$. We use
$$
       w=(1-\mathcal T)^{-1}
                \big[\mathcal T b+\mathcal N(\kappa^2 K(q_0+b+w)^{-3})\big].
                                                                         \tag{9}
$$
All constants below may depend on $a,p,\kappa,v$ and the fixed couplings.

We record estimates for the potential $J=\mathcal N(\kappa^2 K(q_0+b+w)^{-3})$ for any nonnegative $w$. Its source is bounded above by a constant times
$$
              \sum_i\frac{1}{r_i(r_i+a)^3}
                        +R^{-4}\mathbf 1_{d\le R}.                   \tag{10}
$$
For the point terms the potential is bounded by $C/(1+r_i)$. The integral against the absolute gradient kernel is at most $C(1+|\log r_i|)$ for $r_i<1$ and $C/r_i^2$ for $r_i\ge1$. These follow by splitting into radii below $r_i/2$, between $r_i/2$ and $2r_i$, and above $2r_i$, using the integral of $|x-y|^{-2}$ on a ball on the middle part. For the capsule term the potential is bounded by
$$
   C R^{-2}(1+\log(L/R))=O(1/R).
$$
Cover the capsule by balls of radius $2R$ centered at spacing $R$ on the segment, and sum the potential bounds $C R^2/(1+j)$ before the $R^{-4}$ factor, in order of increasing axial distance. For the gradient the corresponding bounds are $C R/(1+j)^2$. Multiplying the absolute gradient kernel by $d(x)$ also gives a bound $O(1/R)$ after summation, by $d(x)\le R+|x-y|$ on this support. We conclude
$$
 \|J\|_\infty\le C,\qquad
 J(x)\le C/R+C\sum_i(1+r_i)^{-1},\qquad
 d|\nabla J|\le C/R+C\sum_i r_i^{-1}\quad (\min r_i\ge1).           \tag{11}
$$

For fixed $L$, the right side of (9) maps a sufficiently large closed order interval $0\le w\le C$ in the continuous functions vanishing at infinity into itself. In fact $\mathcal T b=O(1/R)$ since $b\le2a/R$ on the support of $H$. The potential term is compact on this interval. Its majorant (10) gives uniform decay at infinity for fixed $L$, and uniform continuity follows by the gradient bounds, including the integrable logarithm near either puncture. It is continuous in $w$ by the same potential majorant and $q_0\ge1$. The bounded linear inverse in (9) preserves compactness and positivity by the norm bound. Schauder's fixed point theorem gives a solution. Local elliptic regularity gives smoothness off the points. The Newtonian representations give the required inner expansions, with error $O_L(r_i(1+|\log r_i|))$ after the constant term. At infinity $H=O_L(|x|^{-4})$ and $K=O_L(|x|^{-6})$. The integrable source gives the stated mass expansion and its differentiated version by splitting the integral at half the observation radius. All three ends are complete and asymptotically flat by inversion at the punctures.

There is a stronger uniform estimate on the support of $H$. There $J=O(1/R)$, so applying the same contraction restricted to that support to $w=\mathcal T(b+w)+J$ gives
$$
        \sup_{\operatorname{supp}H} w\le C/R,\qquad
        \|\mathcal T(b+w)\|_\infty\le C/R,\qquad
        (R+d)|\nabla \mathcal T(b+w)|\le C/R .                       \tag{12}
$$
For the derivative split the gradient integral at $(R+d(x))/2$. On the inner region $H(y)\le C/(R+d(x))^2$ by (5), and on the outer region use $\mathcal N(\kappa^2 H)\le q_0-1$. No pointwise smallness of $w$ near the punctures is required.

## 4. Mass

Use the divergence of $q_0\nabla\psi-\psi\nabla q_0$. The $H$ terms cancel. From (7), the mass parameter for $q_0$ alone is $-Q'(1)\mathcal C/\kappa^2$. The exact result is
$$
 M=-\frac{Q'(1)}{\kappa^2}\mathcal C+
           \frac{4\pi a}{\kappa^2}\sum_i q_0(o_i)+
           \int q_0 K\psi^{-3}.                                      \tag{13}
$$
The sign of the pole term follows by using normals toward the deleted points in the integration domain. By (10) the integral is $O(1+L/R^2)$ and the pole contribution is bounded. Equations (4) and (6) with the $O(1/\ell)$ smoothing error give the upper bound in (1). The [mass lower bound](higgs-mass.md#4-capacity-and-the-logarithmic-correction) applies to these same data and proves (1).

## 5. Gradient estimate at the tips and along the tube

First $s$ is bounded by one. Near $R<d\le2R$, comparison with the potential of a radius $R$ ball contained in the capsule at a nearest point of the segment gives $s\le1-R/d$. Apply the interior gradient estimate in a ball of radius $(d-R)/2$. This gives the first bound of (5), and for $d>2R$ an interior estimate suffices.

We first sharpen it for $R<d\le B R$ with $B$ fixed. For $z_0$ any segment point let $M_b=\sup_{|x-z_0|\le b}s(x)$. For $2R\le b\le L/2$ take a subsegment of length $b$ issuing from $z_0$ in a direction staying on the segment. Write $U_b$ for the integral of $|x-y|^{-1}$ along it. Then $U_b\ge2/3$ on $|x-z_0|\le b/2$, $U_b\le1/3$ on $|x-z_0|=4b$, and $U_b\le C\log(2b/R)$ for $d\ge R$ by direct integration. By comparison outside the capsule inside that ball,
$$
 s\le M_{4b}\left(1-\frac{U_b-1/3}{C\log(2b/R)}\right),\qquad
 M_{b/2}\le M_{4b}(1-c/\log(2b/R)).
$$
Iterate at scales increasing by eight from any fixed multiple of $R$. The harmonic sum diverges, so $\sup_{d\le 4 B R}s=o(1)$ uniformly for fixed $B\ge2$. For $d<2R$ repeat the tangent ball comparison locally, with barrier $2(1-R/d_0)$ times this last supremum on the annulus of radii $R,2R$ about the nearest segment point, $d_0$ distance to that point. At any given $x$ this bounds $s(x)$ by $o(1)(d-R)/R$. The same interior estimates now give $d|\nabla s|=o(1)$ on $R<d\le BR$.

For the remaining range use the positive equilibrium measure $\mu$ of $1-s$, so $1-s=\mathcal N\mu$, $\mu$ has mass $\mathcal C$ and support on the capsule boundary. This follows also by minimizing with obstacle value at least one on the capsule, since truncation at one recovers the same minimizer. For $R\le b\le L$,
$$
              \mu(B(z_0,b))\le C b/\log(1+b/R).
$$
Indeed integrate $1-s=1$ along the part of the segment within $2b$ of $z_0$. For each contributing boundary point within $b$ its nearest segment point is within $b$ of $z_0$. The integration interval includes a length of at least $b/2$ to one side of this nearest point. The line integral of the kernel is bounded below by $c\log(1+b/R)$. For $d>2R$ sum the gradient estimate on dyadic balls about the nearest point starting at $2d$. Points in the first ball have distance at least $d-R$ from $x$, while on subsequent annuli the distance is comparable to the radius. Up to $L$ use the preceding measure bound and beyond $L$ use (4). This gives
$$
    d|\nabla s|\le C/\log(1+d/R)+C/\log(L/R)\qquad (d>2R).
$$
Take $B$ arbitrarily large after the fixed-$B$ estimate to prove (5).

## 6. No common minimal surface

Equations (5), (8), (11) and (12) imply
$$
       d|\nabla\log\psi|\le o(1)+C/r_1+C/r_2
                             \qquad(\min r_i\ge1),                    \tag{14}
$$
using $\psi\ge1$ and $d\le r_i$. Let $B$ hereafter denote a sufficiently large fixed length, independent of $L$. Suppose a closed immersed minimal surface meets a plane $z=z_*$ with $B\le z_*\le L-B$. At a maximum on it of
$$
                     F=\rho^2-\tfrac14(z-z_*)^2
$$
we have $F\ge0$, so $|z-z_*|\le 2\rho$ and $r_i\ge B/3$ for both centers. The Euclidean tangential trace of the ambient Hessian on any two-plane is at least $3/2$, the sum of its two smallest eigenvalues. At this constrained extremum the intrinsic Laplacian on a minimal surface is
$$
  \Delta_{\rm surf} F=\psi^{-4}\left(
       \operatorname{tr}_{T,\delta}\operatorname{Hess}_\delta F
                     +4\nabla\log\psi\cdot\nabla F\right).
$$
The dot product is Euclidean, and the omitted connection terms vanish because the tangential derivative of $F$ is zero. Since $|\nabla F|\le C\rho\le C d$ at the maximum, (14) makes the Laplacian strictly positive for large $B$ and then large $L$, a contradiction.

Each connected surface therefore lies in $z<B$ or $z>L-B$. Consider $z<B$. At a maximum of $r_1^2$ with $r_1\ge2B$ one would have $d\ge c r_1$. This is immediate for $z\le0$ and follows from $\rho^2=r_1^2-z^2$ otherwise. Again the positive Hessian trace, here four, contradicts (14). At a minimum with $r_1$ sufficiently small, the Laplacian would be $\psi^{-4}(4+8 r_1\partial_{r_1}\log\psi)<0$, also impossible. Indeed $r_1\partial_{r_1}\log\psi\to-1$ uniformly as $r_1\to0$ by the fixed positive pole, bounded remainder and the logarithmic derivative estimate following (10). Consequently every such surface lies in a fixed annulus $c_0\le r_1\le2B$. The argument at the other end is identical.

## 7. The two throats

Near $o_1$, on fixed compact subsets away from that point, $\psi$ converges smoothly to
$$
       \Psi(r)=\sqrt{C_v^2+2m/r+a^2/r^2},\qquad
       m=\sqrt{C_v^2a^2+\lambda_p},\qquad
       \lambda_p=\kappa^2 G(p,p)/(32\pi^2),\qquad r=r_1.              \tag{15}
$$
To see this, $H=0$ on each fixed ball for large $L$ and $q_0=Q(0)\to C_v$. The uniform value bounds and local elliptic estimates in (8) give subsequential smooth convergence off the point since the gauge fields converge there with all derivatives. Equations (11) and (12) give a limit of the form $C_v+a/r+O(1/(1+r))$. Its equation is $-\Delta \Psi=\lambda_p r^{-4}\Psi^{-3}$. The function in (15) solves it by differentiation. Uniqueness follows since the difference solves $(-\Delta+c(x))f=0$ with $c\ge0$, is bounded near the puncture and tends to zero at infinity. Compare both signs with $\epsilon(1+1/r)$ and send $\epsilon$ to zero. This proves convergence without passing to a subsequence. At $o_2$ the reversed sign gives the same limit.

For the limiting metric the mean curvature of a sphere, oriented toward increasing $r$, is
$$
      \Psi^{-2}(2/r+4\partial_r\log\Psi)
         =\frac{2(C_v^2-a^2/r^2)}{r\Psi^4}.
$$
It vanishes only at $r_*=a/C_v$ with positive derivative there. We may take $B$ larger and $c_0$ smaller to include this radius strictly inside the fixed annulus. The limiting sphere is strictly stable. In fact the linearization of the mean curvature for a radial graph $r_*+f$ has principal part $-(r_*\Psi(r_*))^{-2}\Delta_{S^2}$ and positive constant term equal to the displayed radial derivative, with no first-order term by rotation invariance. Thus it is invertible from $C^{2,\alpha}$ to $C^{0,\alpha}$ for $0<\alpha<1$. The implicit function theorem and smooth convergence give a strictly stable minimal graph for each sufficiently large $L$, converging to the limiting sphere.

There are no other connected closed embedded minimal surfaces in this annulus. First, at maxima and minima of $r^2$ on any such surface the Laplacian has the sign of $2/r+4\partial_r\log\psi$. Uniform convergence away from $r_*$ therefore puts the whole surface in an arbitrarily small fixed neighborhood of $r_*$. Second, translating the minimal graph radially by a small constant gives a foliation there with mean curvature strictly of the sign of the translation. This follows uniformly from the positive derivative at the limit and smooth dependence. At an extremum of the foliation parameter on a minimal surface, its Laplacian equals the norm of its gradient in the ambient metric times the mean curvature of the leaf, by the tangential Hessian formula. Hence the maximum cannot be positive and the minimum cannot be negative. The surface coincides with the minimal graph.

These two spheres are outermost, of bounded area, and their enclosed ends have bounded inner masses by (8)–(12) and inversion. The distance between them is at least $L-O(1)$ since $\psi\ge1$. For an upper bound, go out transversely at each end to $\rho=L/\sqrt\ell$ and join parallel to the axis at that radius. The transverse parts cost $O(L/\sqrt\ell)$ by the bounded conformal factor outside the two throats. On the joining segment $1-s\le C\mathcal C/(L/\sqrt\ell)=O(1/\sqrt\ell)$ by the equilibrium measure. Equations (11)–(12) give $\psi=1+O(1/\sqrt\ell)$ there. This proves the stated physical distance estimate.

## 8. Real charge and physical scope

By (2), the full flux through each horizon, oriented away from its puncture, is $\pm p$. On the coordinate sphere at $r_1=L/4$ remove the cap toward $o_2$ of chord radius $D$ with $2R\le D=o(L)$. On the remainder $T_R=0$, and the size of $B_0$ on the sphere is at most $C/L^2$. Flux integrates two-forms, independently of the spatial metric. Thus
$$
        \int_{S\setminus\mathrm{cap}}Z=Pp+O_p(D^2/L^2).
$$
Taking $D=L/\sqrt\ell$ also gives $s\to1$ and $\psi\to1$ uniformly on the remainder by the same equilibrium bound as in §7. The omitted physical area fraction tends to zero. For any integral surviving probe $q\in W^\perp$ the integral of $\sigma(q,Z)$ on the cap is the negative of the exterior reading modulo one, since $\sigma(q,p)$ is integral. This defines the meridian period of the corresponding closed integral two-form. It requires no choice of Dirac string. In particular, if the [conifold coupling test](conifold-matching.md) holds, the limiting projected charge has the harmonic chain interpretation there.

The result removes prescribed source boundaries from one classical comparison. The topology is still part of the initial data. The inner asymptotic regions have scalar value zero, the outer region has nonzero vacuum norm, and no assertion is made that the data are prepared from a one-ended vacuum. Even the sharp mass bound keeps magnetic topology fixed. Physical W17 would need the allowed endpoint sectors of a quantum theory and a reading robust under the relevant evolution. Neither the existence of a classical minimal surface nor a constraint-satisfying initial flux settles those issues.

The [checks](checks/higgs_horizons.py) cover the smooth-limit profile, mass identity, momentum cancellation, barrier and throat algebra. They do not certify the PDE estimates.
