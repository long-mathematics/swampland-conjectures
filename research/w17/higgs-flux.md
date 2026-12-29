# The surviving charge after arbitrary Higgs relaxation

**29 December 2026.** We compute the exterior charge in the same variational problem as the [confinement energy](higgs-energy.md), now allowing additional photons, electric displacement, scalar momenta and general constant Maxwell couplings. We fix opposite sources in two balls and minimize on their exterior. A minimizer exists in the finite-energy class below. For each large separation $L$ there is a sphere about one core with a region of relative area $1-O((\log L)^{-3})$ on which the integrated electromagnetic flux reads out the **symplectic projection** of that source, up to an error $O((\log L)^{-3/2})$.

The omitted region is selected intrinsically by small Higgs magnitude. We do not impose a straight tube, connectedness of the omitted set, or a given profile of the condensate. In particular the charge calculation is compatible with relaxation that reduces the energy per unit length to zero. We work in a rigid classical theory. External source sectors are specified as input.

## 1. Coupling and projection

Write $\Lambda=\mathbb Z^{2g}$ in magnetic and electric coordinates $(B,D)$, and use the symplectic form $\sigma$ with $\sigma((0,q),(B,D))=q^tB$. Write $Z=(B,D)$ also for the spatial flux vector of two-forms in these coordinates, using the Euclidean Hodge star to identify two-forms with vector fields when convenient. Both fluxes are in units with integral periods for ordinary sources. A unit electric charge has covariant derivative $d-iA$, with $dA=2\pi B$. Let $J$ be any compatible positive complex structure, so $G(x,y)=\sigma(x,Jy)$ is symmetric positive definite. Use constant field energy $\tfrac12 G(Z,Z)$ with spatial contractions understood. This includes theta mixing. The doubled field description is related to the IIB convention in [Denef, (2.1)–(2.3), (3.5)](https://arxiv.org/pdf/hep-th/0005049v2#page=3).

Take $k=N-1$ electric directions for the doublets of [the flat model](higgs-energy.md#1-model-and-magnetic-data), with $k<g$. Write $W$ for their real span, $W^\perp$ for its symplectic orthogonal and $b(x)$ for the first $k$ magnetic components. Thus $W^\perp=\ker b$. Define
$$
       U=(W+JW)^\perp,\qquad P:\Lambda_\mathbb R\longrightarrow U
                   \quad\text{along }W+JW.                           \tag{1}
$$
The latter sum is direct and symplectic, since $\sigma(w,Jw')$ is positive definite on $W$. Both summands of the resulting decomposition are $J$-stable, so $P$ is also the $G$-orthogonal projection. The quotient $W^\perp/W$ identifies naturally with $U$, carrying the ordinary lattice induced from $W^\perp\cap\Lambda$. In particular $P$ preserves ordinary charges in this quotient.

For any surviving integral test charge $q\in W^\perp\cap\Lambda$,
$$
                    \sigma(q,Z)=\sigma(q,PZ)+\beta_q b(Z) .          \tag{2}
$$
Indeed the difference vanishes on $W^\perp$, since $x-Px$ then lies in $W$. Thus $\beta_q$ is a fixed real row, and (2) involves only **broken magnetic** curvature in addition to the projected field. No assumption about the broken electric displacement is required. Replacing $q$ by a lift differing by a condensed charge leaves $\sigma(q,PZ)$ unchanged.

## 2. Exterior variational problem

Take $\Omega_L$ and $u,v,V$ as in [the energy calculation](higgs-energy.md). The full energy density is
$$
             \tfrac12 G(Z,Z)+|\pi|^2+\sum |D_Ah_i|^2+V(h) .          \tag{3}
$$
Here $\pi$ denotes the doublet momenta in a unitary frame. Use the constraints in divergence notation
$$
              {\rm div}\,B=0,\qquad {\rm div}\,D=\rho(h,\pi)\in W ,
$$
where the second notation uses the electric coordinates of $W$. The charge density is a fixed multiple of the sum of the charge vectors times $\operatorname{Im}(h_i^\dagger \pi_i)$. Its actual normalization will not enter. Fix the total fluxes of $Z$ on the two inner spheres, oriented away from the centers, to $p,-p\in\Lambda$ with $b(p)\ne0$. Use $h=0$ at the two inner boundaries, and at infinity require distance of $h$ to the compact gauge orbit of a specified vacuum to be in $L^6(\Omega_L)$. This is a weak vacuum condition.

More precisely $Z,\pi$ are square integrable, the connections differ from smooth reference connections by locally $H^1$ one-forms and $h$ is locally $H^1$, including up to the boundaries. The covariant gradients and $V^{1/2}$ are square integrable. Divergences are distributional, including inner fluxes in the integrated sense. For a cutoff equal to one at one ball and zero near the other and infinity, the signed outward flux of a vector field $D$ from the ball is $-\int(\nabla\chi\cdot D+\chi\,{\rm div}\,D)$. This definition is independent of the cutoff. Spatial bundle topology is fixed by $B$ alone.

The upper comparison in [§2 of the energy calculation](higgs-energy.md#2-trial-fields) works with the full vector $p$ in place of the broken flux (using $B$ units), taking $\pi=0$ and the analogous divergence-free electric displacements. The Higgs field uses just the broken magnetic connections. The lower bound there works with $K=\frac12G(Z,Z)+|\pi|^2$ since this dominates a constant times the squared broken magnetic curvature. The deficit used in that bound lies in $L^6$ here. Cutting it off at large radius costs vanishing gradient error by Hölder on the annulus. Consequently (1) and (11) of that calculation hold in the present problem. For weak fields the sphere argument applies for almost every radius. To spell out the regularity, the sliced sections are $H^1$ and the connection in a smooth reference gauge is $H^1$ on a two-sphere. Approximate both strongly there by smooth sections and potentials on the same bundles. The curvature converges in $L^2$, covariant gradients in $L^2$ by $H^1\subset L^4$, and the cutoff current identity passes by the smooth bounded normalized cutoffs away from zero. Equivalently perform the estimate with a slightly enlarged low set and pass to the limit. The magnetic periods agree by the bundle class.

## 3. Attainment with fixed cores

We include a compactness argument to distinguish an actual minimum of (3) under the constraints from a deduction for a chosen trial tube. Fix $L$ and a minimizing sequence.

* Write each magnetic connection as a smooth reference of finite curvature energy plus a global potential. Its curvature difference is closed with zero periods. We can choose these potentials uniformly bounded in $\dot H^1\cap L^6$ by extension across the holes. In detail, on a fixed annulus about each hole put the difference potential in divergence-free, zero-normal-component gauge by the scalar Neumann problem. Its $H^1$ norm is controlled by the curl since the annulus has zero first cohomology. This estimate follows by integrating the curl-div identity with the bounded boundary curvature term, absorbing the trace with an $L^2$ error, then using compactness to remove the $L^2$ term (the kernel consists of harmonic Neumann one-forms). Extend the local potentials across the balls by bounded $H^1$ extension. Use their curls inside and the given curvature difference outside. This is a closed $L^2$ two-form on $\mathbb R^3$ because on each collar it is the derivative of a single $H^1$ potential. Taking $d^*\Delta^{-1}$ on the whole space gives the asserted bound by Fourier transformation and Sobolev. The new potentials have the required curvature. The exterior is simply connected, so the changes are gauge transformations, with the corresponding rotations of $h,\pi$.
* The distance to the vacuum orbit has weak gradient bounded by $|D_A h|$. This follows in a local gauge by comparison under parallel transport, or by the Lipschitz chain rule and phase invariance. Extend the distance by $v$ inside the two balls. Its gradient is square integrable and it belongs to $L^6$ for each competitor. The homogeneous Sobolev inequality gives a uniform $L^6$ bound. Thus $h$ is locally bounded in $L^6$, and in $H^1$ by the covariant gradient bound and the local $L^6$ bound on the potentials.
* After extraction the potentials and sections converge strongly in local $L^p$ for $p<6$ and weakly in local $H^1$. Use weak $L^2$ convergence for the fluxes and momenta. Products of potentials and sections converge strongly in local $L^2$. The charge densities converge distributionally by strong local $L^2$ convergence of $h$ against weak $L^2$ convergence of $\pi$, also in the cutoff integrals testing the total inner fluxes. Thus the gauge, curvature, boundary and Gauss conditions persist. Fatou gives the vacuum condition. Lower semicontinuity on each compact exhaustion and nonnegativity give attainment.

This only asserts a weak finite-energy minimizer of the constrained Hamiltonian. We will not need a global regularity or time evolution assertion for that minimizer.

## 4. The free part of the minimizer

The constraints give $\operatorname{div} PZ=0$. One may vary $PZ$ by any square-integrable $U$-valued divergence-free field with zero flux on each ball. In fact the variation of $B$ in the first $k$ entries vanishes. The other magnetic entries are curvatures of global variations of the spectator potentials. For smooth fields this follows from the zero periods. For the $L^2$ version fill each ball by a divergence-free field matching normal trace, by the weak Neumann problem for a harmonic potential with the given mean-zero trace data in $H^{-1/2}$. The whole-space construction of §3 then gives locally $H^1$ primitives. Electric variations preserve Gauss and the core fluxes, and no charged scalar sees the change.

Hence $PZ$ alone is the least $G$-norm field with its specified divergence and fluxes. Let $B_0$ be the unit Coulomb field of the first center minus the unit Coulomb field of the second, in vector notation. Set
$$
                       PZ=(Pp) B_0+R_0.
$$
Then
$$
                          \|R_0\|_2=O(L^{-2}).                         \tag{4}
$$
Indeed $R_0$ is an allowed zero-flux variation and the minimizer is orthogonal to it. The potential of $B_0$ is constant on each unit sphere up to the other center's variation of order $L^{-2}$ there. Correct just that variation by a cutoff on a fixed collar, with gradient norm $O(L^{-2})$. The corrected potential has constant trace on each sphere. Its gradient integrates to zero against $R_0$ by divergence and the flux conditions, componentwise. At infinity a radial cutoff has vanishing error by Coulomb decay. Taking the inner product with $R_0$ gives (4). The argument applies to any configuration minimized just in its free part. An arbitrary additional field of small energy could contaminate a flux measurement and is not included here.

## 5. Measuring outside the low-Higgs region

Take $\ell=\log L$ and radii $r\in[L/4,L/3]$ centered on the first ball. There are spheres on which, simultaneously,
$$
 \begin{split}
  \int_{S_r}\mathcal E_{\rm full}&=O(\ell^{-1}),\qquad
  \int_{S_r}e_{\rm full}=O(\ell^{-2}),\\
  \int_{S_r} {\rm dist}(h,{\rm orbit}(h^\infty))^6
                    &=O(L^2/\ell^3),\qquad
  \int_{S_r}|R_0|^2=O(L^{-5}).
 \end{split}                                                         \tag{5}
$$
Here $e_{\rm full}$ is (3) less $|\nabla w(u)|^2$ as in [the residual calculation](higgs-energy.md#3-detecting-low-values-on-a-sphere). Integrate in $r$, use the total energy and residual bounds, Sobolev on the extended orbit distance and (4), then choose by averaging. One can retain any fixed proportion less than one of the radii by enlarging the constants. Choose good slices also for the total flux and weak trace statements. The projected flux through a full such sphere is $Pp$.

Consider the exterior part $S_{r,t}=\{u>t\}\subset S_r$, for $t\in[v/3,v/2]$. Its omitted fraction is $O(\ell^{-3})$ by (5). On the whole sphere the Coulomb term has size $O(L^{-2})$, so
$$
              \int_{S_{r,t}}PZ=Pp+O(\ell^{-3}+L^{-3/2}).                \tag{6}
$$
We show that $t$ can be chosen to make every component of the **signed** broken magnetic flux over $S_{r,t}$ small.
For $a\le k$ use $n=h/u$, the cutoff $\psi_a$ in $|n_a|$ and the one-form $j_a$ from [the sphere estimate](higgs-energy.md#3-detecting-low-values-on-a-sphere). On $u>v/3$ the form $\psi_a j_a$ satisfies
$$
 d(\psi_a j_a)=-2\pi B_a+H_a,\qquad
 \int_{u>v/3}|H_a|\le C\ell^{-2},\qquad
 \|\psi_a j_a\|_{L^2(u>v/3)}\le C/\ell .                             \tag{7}
$$
Indeed $|Dn|^2$ there is controlled by the residual, including in the derivative of the cutoff. Where $\psi_a<1$, the potential is bounded below by a positive constant, giving area $O(\ell^{-2})$. Cauchy–Schwarz applied to $B_a$ there gives the same order for its unsigned flux.

For precision in taking a sharp cut, define a finite signed measure on $(v/3,v/2)$ by pushing forward $du\wedge\psi_a j_a$ under $u$. Its total variation is bounded by
$$
               \|\nabla u\|_2\|\psi_a j_a\|_{L^2(u>v/3)}
                       = O(\ell^{-3/2}).
$$
For almost every $t$ its density at $t$ equals the boundary term in Stokes on $u>t$, up to sign. Indeed multiply (7) by a smooth approximation to the increasing step at $t$ and integrate by parts on the whole sphere, extending the cutoffs to vanish at low $u$. The derivative term is the convolution of the indicated measure with an approximate identity. Use differentiation of finite measures and avoid level sets of positive area. These operations hold for the weak fields by the Sobolev chain rule and smooth approximation on the slice. In particular the derivatives of the normalized doublet in a fixed gauge are in $L^2$ after cutoff, and their quadratic products converge in $L^1$ under strong $H^1$ approximation. Choose a common $t$ for all $a$ by integrating the absolute densities in $t$. Then
$$
                         \int_{S_{r,t}} b(Z)=O(\ell^{-3/2}).            \tag{8}
$$

Combining (2), (6) and (8) proves
$$
       \boxed{\displaystyle
       \int_{S_{r,t}}\sigma(q,Z)=\sigma(q,Pp)+O_q((\log L)^{-3/2}).}     \tag{9}
$$
The cut can be taken of finite perimeter by coarea. The result holds for fixed surviving test charges, with a common cut, including all their different integral lifts. It requires no separation of a unique vortex core by a prescribed circular meridian. It also allows nonzero electric displacement of the Higgs fields.

## 6. Scope

Ordinary charge addition on the quotient is exact. The map $p\mapsto Pp$ followed by identification with $W^\perp/W$ depends only on $p\bmod W$, and on the ordinary subquotient it is the identity. Thus it supplies precisely the real lift whose existence was a hypothesis in [the continuity test](conifold-ends.md#4-a-test-independent-of-the-harmonic-formula), **if** its source assignments and couplings are transported in that family.

Formula (9) concerns a finite perimeter region selected by the condensate. It does not show that a single smooth circular loop resolves all omitted components. The analysis assumes a constant positive electromagnetic energy, a fixed Higgs kinetic metric, no further charged fields and fixed flux at the two cores. In particular a minimizing sequence cannot discharge a core by producing more magnetic sources. These limitations matter for interpreting the result as a test of physical W17.

The [checks](checks/higgs_flux.py) cover the projected pairing with general mixing, independence from the lift, electromagnetic energy splitting and exterior error powers.
