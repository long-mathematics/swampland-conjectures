# One exterior and a compact bridge carrying the projected flux

**29 December 2026.** The [two charged horizons](higgs-horizons.md) can be obtained on a complete slice with **only one asymptotically flat end**, using the same matter content. The two separate mouth spheres are strictly stable and form the outermost minimal boundary toward that end. In the exterior they are at distance $L(1+o(1))$. The outer mass and the exterior flux have the same asymptotics as before,
$$
    M=\frac{2\pi V_*^2 L}{\log L-\log\log L+O(1)},\qquad
    \lim_{L\to\infty}\int_{S\setminus\mathrm{cap}} Z=Pp .
$$
The enclosed region joins the two mouths and has bounded diameter at fixed charges and pole parameter. Thus distance *through* the interior is a different quantity. The spatial topology is $\mathbb R^3\mathbin{\#}(S^1\times S^2)$. This isolates a remaining physical input, namely the admission of such a sector with its flux through a nonseparating two-sphere. It does not give a classical transition from trivial topology.

We work with arbitrary fixed $p$ having nonzero broken magnetic charge as in [the constraint problem](higgs-mass.md), and with zero extrinsic curvature. The construction first adds strictly positive scalar kinetic energy in two shells inside the intended horizons. This allows exact radial matching in the shells. We then replace the puncture ends by one compact region, making up the additional scalar curvature there with the normal derivative of an existing doublet.

## 1. A positive allowance in the two collars

Use the quantities $a,\kappa,C_v,\lambda_p$ and $r_*=a/C_v$ of [the throat limit](higgs-horizons.md#7-the-two-throats). Modify the two-forms $Z$ to be exactly $\pm p\,\omega$ on $r_i\le r_*$, where $\omega$ is area on the oriented unit sphere divided by $4\pi$, pulled back radially. Indeed the smooth closed correction to this field on $r_i\le2r_*$ tends to zero in all derivatives. Take its primitive by radial contraction, and subtract the differential of this primitive times a cutoff (the cutoff is inside the differential), one on $r_i\le r_*$ and zero near $2r_*$. This preserves the isotropic range of the forms and their periods. The modified curvature is inside the zero-scalar region there, and (3) of the horizon construction continues to hold.

Take a nonnegative smooth function $\chi$ supported in $(r_*/4,r_*/2)$, strictly positive on a closed subinterval of positive length. Add to the right hand side of the conformal equation
$$
                      J_\epsilon=\epsilon\sum_i\chi(r_i)^2
$$
for a sufficiently small **fixed** $\epsilon>0$. This is realized by a scalar normal velocity of norm $\sqrt{J_\epsilon}/(\kappa\psi^{5/2})$ in the spatial metric, since its energy density is the squared norm. We specify a unit direction in §3. The scalars themselves vanish here, hence no Gauss charge or momentum density is generated.

The solution construction of [§3](higgs-horizons.md#3-solving-the-hamiltonian-constraint) applies with $\mathcal N J_\epsilon$ added next to the nonlinear potential in (9). This compact source has bounded potential, bounded gradient, and decay $O(1/r_i)$ and $O(1/r_i^2)$ respectively away from its shell. The extra term in the outer mass is $\kappa^{-2}\int q_0 J_\epsilon=O(1)$ in the Wronskian identity. In particular both the upper and lower estimates apply to these provisional data. The modification in §3 below will leave a neighborhood of the outer infinity isometric to the provisional data, so no lower bound for arbitrary handle topologies is needed or claimed.

## 2. Exact round matching

On fixed punctured neighborhoods of either center we have smooth convergence to the same radial function $\Psi_\epsilon$ satisfying
$$
 -\Delta\Psi_\epsilon=\lambda_p r^{-4}\Psi_\epsilon^{-3}
                             +\epsilon\chi(r)^2,\qquad
 \Psi_\epsilon=C_v+a/r+O(1/(1+r)).                                    \tag{1}
$$
The compactness and uniqueness proof of [the throat limit](higgs-horizons.md#7-the-two-throats) works unchanged, since the extra source cancels in taking differences. Rotating a limit gives another solution and therefore the same one. As $\epsilon$ tends to zero these limits converge smoothly on compact annuli to (15) there, by the uniform bounds, elliptic compactness and uniqueness. On the shell use a fixed radial cutoff $\theta$, zero on the outside and one on the inside, changing only in the interval where $\chi$ is bounded below. Replace
$$
             \psi\longmapsto
             \widetilde\psi=(1-\theta)\psi+\theta\Psi_\epsilon .
$$
In the transition interval the difference
$$
       -\Delta\widetilde\psi-\lambda_p r^{-4}\widetilde\psi^{-3}
$$
converges uniformly to $\epsilon\chi^2>0$. It equals $\epsilon\chi^2$ off that interval within the matching collar. The positive square root is smooth, extending by $\sqrt\epsilon\chi$ on the unmodified and purely radial parts. Dividing by $\kappa\widetilde\psi^{5/2}$ gives the corrected velocity norm. This realizes exact constraint data with the two collars isometric on the inside. No elliptic matching condition has been imposed on a general nonspherical trace.

At $r_c=r_*/8$ cut away the remaining two inner ends. On the round collar introduce proper length $y$ increasing into the deleted region, with $dy=-\Psi_\epsilon^2\,dr$, and area radius $S=r\Psi_\epsilon^2$. Write $w=S'$ for $dS/dy$. At the cut we have
$$
          0<w<1,\qquad 1-w^2-4\lambda_p/S^2>0 .                      \tag{2}
$$
For $\epsilon=0$ put $m=\sqrt{C_v^2 a^2+\lambda_p}$. Then
$$
            S=C_v^2 r+2m+a^2/r,\qquad
            w=(a^2/r-C_v^2 r)/S,\qquad
            1-w^2-4\lambda_p/S^2=4(m S-2\lambda_p)/S^2 .
$$
All inequalities are strict since $r_c<r_*$ and $S>2m$. They persist for small fixed $\epsilon$.

## 3. A compact filling with no independent matter source

Continue the metric as $dy^2+S(y)^2d\Omega^2$ and keep the two-form $p\,\omega$ on its sphere factor. Its electromagnetic energy is $\lambda_p/(\kappa^2 S^4)$. The scalar curvature is
$$
              \mathscr R=2(1-w^2-2S S'')/S^2.
$$
For zero scalar velocity the radial equation is $S''=D(S,w)$ where
$$
                  D(S,w)=\frac{1-w^2-4\lambda_p/S^2}{2S}.
$$
This holds on an open collar at the cut. Starting just beyond it, choose a smooth cutoff $\eta$ from zero to one, constant on either side of a short interval, and a fixed $b>0$. Solve
$$
    S''=(1-\eta^2)D(S,w)-\eta^2 b,\qquad
    |\pi_h|=\eta\sqrt{\frac{D(S,w)+b}{2\kappa^2 S}} .                 \tag{3}
$$
The scalar field remains zero. Equations (3) give precisely $\mathscr R=8\kappa^2(\lambda_p/(\kappa^2 S^4)+|\pi_h|^2)$. The transition interval may be made short enough that (2) still holds at its end, by boundedness of the acceleration there. With $\eta=1$ thereafter, $w$ decreases linearly to zero while $S$ increases, so $D>0$ throughout. Near $w=0$ the function $S$ is an even quadratic in the distance from that sphere. The velocity norm is smooth and even there as well. Reflect to make the second half of the filling. This produces a smooth compact bridge with dimensions independent of $L$.

Identify the sphere coordinates at the second end by an orientation reversing round isometry. This matches $p\,\omega$ to $-p\,\omega$ in the original outward sphere orientations. The result is orientable, with one ordinary handle. The magnetic line bundles glue by the equality of Chern numbers in these coordinates. Connections of the same curvature on a collar differ up to gauge by a closed one-form, exact since $H^1(S^2)=0$. The electric displacement two-forms glue directly. Thus all end fluxes are carried by a closed field, with no net charge at the outer infinity.

To realize $\pi_h$ globally choose one of the hypermultiplet doublets. On the product of a sphere and an interval its bundle is a direct sum of two copies of a complex line bundle pulled back from the sphere. It admits a smooth unit section. For example choose two sections of the line with disjoint zero sets by transversality and normalize the pair. Multiply this section by the prescribed nonnegative velocity norm, extending by zero away from the bridge and the two shells. Everything can be done on a product including the two matching collars. No covariantly constant section is needed. The normal derivative of an initially zero charged doublet is admissible initial data. The doublet and its spatial derivative vanish wherever the velocity is nonzero, which makes both scalar constraint currents zero. The electromagnetic momentum vanishes as before.

## 4. Which horizons are outermost

Choose the two stable graphs near $r_*$ by the same implicit function argument as in [the puncture construction](higgs-horizons.md#7-the-two-throats). In a fixed annulus around $r_*$ the metric is as close to the original charged limit as desired by first taking $\epsilon$ small and then $L$ large. The local foliation with strictly signed mean curvature persists. At larger fixed radii the positive outward mean curvatures persist as well.

A surface crossing the filling needs care since the cylindrical coordinates are not global. Intersect any closed minimal surface with the original exterior out to the two cuts at $r_c$. The middle-plane maximum test of [§6](higgs-horizons.md#6-no-common-minimal-surface) still excludes all points of this surface in $B\le z\le L-B$. Indeed if such a point were present the test function would have nonnegative maximum on the part in these original coordinates, while on the two cut spheres the test function is strictly negative. The maximum is interior and the same contradiction applies. A surface may travel from one side to the other through the bridge. On each side separately the upper bound on the maximum of $r_i^2$ still holds whenever it exceeds $(2B)^2$, since its cut value is $r_c^2$. Next the positive signs of the mean curvature away from the throat exclude a maximum outside its fixed small neighborhood on the large-radius side. In that neighborhood a positive maximum of the radial graph foliation parameter is impossible. Restrict the test to the portion above the zero leaf if necessary. Hence nothing minimal protrudes beyond the two graphs. The two stable graphs bound the compact filling side jointly and give the outermost boundary. Individual graphs need not separate the complete space.

There is another minimal sphere **inside** the bridge at $w=0$. This causes no conflict with outermostness. The exterior distance and flux follow from the previous estimates, which are unchanged away from fixed neighborhoods and still have uniform bounds on the exterior collars. The mass after gluing equals the provisional outer mass exactly.

This construction tests the role of topology and classical constraints. It gives no mechanism for dynamical creation of a handle and no assumption of stability of the middle sphere. The exterior always has two holes when cut at the horizons. A law forbidding such handles or restricting their quantum flux sectors would require separate input. The [checks](checks/higgs_bridge.py) test the matching radius, the extra positive energy, the reflected region and the flux orientations.
