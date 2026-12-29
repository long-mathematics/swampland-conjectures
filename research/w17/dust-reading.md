# An exact timelike reading in a finite gravitating solenoid

**29 December 2026.** In [the finite initial data](dust-closure.md), including the version with compact magnetic support, the stationary middle has a domain of dependence in which an electric interference experiment gives the **exact** phase $\exp(iq\Phi)$ in the test coupling. No linearization of gravity or electromagnetism is used for the sources. On the initial slice a punctured sphere outside each tip gives the corresponding exterior flux. This is a control for criteria one might use in W17. It does not rely on a magnetically charged particle at either tip.

## 1. Evolution of two charged dust species

Here is the local causality input. Work with smooth data, with smooth timelike velocity extensions into empty regions, up to breakdown of smoothness of the corresponding dust evolution. For one stream see [Choquet-Bruhat and Friedrich, §3, Theorem 3.1 and Corollary 3.2](https://arxiv.org/pdf/gr-qc/0605096v1). We include the adaptation for two streams because differentiating a wave equation with the **sum** of the two sources along one velocity would leave the derivative loss of the other density.

In a coordinate chart use the reduced Einstein equations in wave gauge and a potential $A$ for the electromagnetic field. For the latter take the reduced equation
$$
            \nabla_\mu F^\mu{}_\nu+4\pi j_\nu+\partial_\nu Q=0,\qquad
                             Q=g^{ab}\partial_a A_b .
$$
Thus the mixed second derivatives of $A$ cancel and there are no second derivatives of $g$ in the potential equation. This coordinate gauge agrees with Lorenz gauge in wave coordinates. The divergence and current conservation give $\Box_g Q=0$. Use initial gauge data with $Q=0$, the normal derivative then zero by Gauss. The full Maxwell equation follows. The summed stress is now conserved by the two Lorentz force and continuity equations. The usual contracted Bianchi propagation of the reduced Einstein gauge thus applies from the Einstein constraints and initial coordinate gauge.

Write $Z=(g,A)$ and $P_g=g^{ab}\partial_a\partial_b$. The reduced wave equations have the form
$$
        P_g Z=L(Z,\partial Z)+\sum_{i=1}^2 L_i(Z,u_i,r_i),
$$
where $r_i$ are the rest densities, $u_i$ the four-velocities and $L$ includes the electromagnetic stress. Split $Z=Z_1+Z_2$ as coordinate unknowns, always using their sum in coefficients and sources. Impose
$$
   u_i^a\partial_a\big(P_g Z_i-L/2-L_i\big)=0 ,
$$
eliminating $u_i^a\partial_a r_i$ on the right by the corresponding continuity equation. Split the value and first time derivative data arbitrarily subject to the sums and fix the two second time derivatives by $P_g Z_i=L/2+L_i$ initially.

With Leray indices as in the cited (3.17)–(3.18), the unknowns $Z_i,u_i,r_i$ have indices $3,2,1$ and the differentiated wave, Lorentz and continuity equations have indices $0,1,0$. The diagonal principal operators are $(u_i\cdot\partial)P_g$ and two transports $u_i\cdot\partial$ per species, with the relevant component repetitions. The other terms in the differentiated wave equations have at most two derivatives of the summed wave variables, one derivative of the corresponding velocity and no density derivative. The first derivatives of $Z$ in the force equations and of $u_i$ in the continuity equations are likewise lower in these indices. Each diagonal operator is strictly hyperbolic with respect to the spacelike slices, since the transport characteristic lies strictly between the two wave speeds. This is the same diagonal Leray hyperbolic argument as for a single stream, giving local smooth existence, uniqueness and causal propagation. The split wave residuals are transported from zero. Conversely a solution of the unsplit equations gives the split by solving the two linear wave equations with its known coefficients and right sides and the chosen split Cauchy data. Their sum agrees by uniqueness, so the split introduces no physical choice. The argument is local and works also with zero density since the velocity equation is imposed without dividing by density.

For the finite data take both velocity extensions in the interior to agree with the stationary cylinder. In the vacuum part immediately outside its core the circular speed given by the first equation of [the cylinder](dust-cylinder.md#1-equations) is $\sqrt{p_t/p_\phi}<1$ for the weak branch, constant throughout that vacuum. It continues the smooth field at the core edge. At a collar one can continue the speeds and cut off as in the initial construction. This avoids assuming an equilibrium of the dust at the distant ends.

## 2. Time available to the probe

There is a development containing the interior static domain of dependence, with the stationary fields of the infinite solution there. This follows by local geometric uniqueness and causal propagation, or by adjoining this domain to the short-time development of the full initial slice along the common local solution. In the latter construction one may first shrink the short-time development to a thin slab in coordinates agreeing with the static time on the overlap. Glue along its entire intersection with the interior domain. The solution at positive time in the adjoined domain has all its past causal curves reaching the original slice inside the domain, by the domain condition and completeness of the static optical metric. The other part already has the original slice as Cauchy surface. This provides a measurement region without asserting uniform lifetime in the exterior collar or beyond a possible dust caustic.

In cylinder coordinates $(t,r,z,\phi)$ use the optical metric
$$
                 e^{-2U}(dr^2+e^{2V}dz^2+C^2d\phi^2).
$$
Write $M$ for the domain parameter of [the finite construction](dust-closure.md#1-a-long-domain-with-positive-boundary-curvature). There are constants $c_1,c_2>0$ independent of $M$ for which the interior contains
$$
               0\le r\le 2c_1 M,\qquad |z|\le c_2 M^{1-p_z}.
$$
Indeed on each side of the equator a fixed angular interval in the plateau of (1) there has $r\asymp M$ and axial extent comparable to $M^{1-p_z}$. From $r=c_1 M$, $z=0$ the optical distance to the complement is bounded below by $c_3 M^{1-p_t}$. A curve reaching the radial wall costs at least $\int_{c_1 M}^{2c_1 M}e^{-U}dr$. One remaining inside but reaching the axial wall costs at least $c_2 M^{1-p_z}\min_{r\le2c_1 M} e^{V-U}$. Both have the indicated lower bound by the exterior powers. Thus all points on the test circle remain in the static domain for times below $c_3 M^{1-p_t}$.
Take the two opposite semicircles between antipodes at this radius, with identical smooth time profiles reflected in the angle. A duration $c_4 C e^{-U}\asymp M^{p_\phi-p_t}$ evaluated at the circle suffices for a fixed subluminal speed bound and smooth start and stop. Since $p_\phi<1$ this is a vanishing fraction of the available static time. The common proper length terms agree. In the smooth axis gauge $A_\phi=\Phi/(2\pi)$ there, with zero temporal component, so the relative gauge coupling is exactly $\exp(iq\Phi)$. The closed comparison curve lies in the stationary domain with its radial interior available as well for sufficiently short trials near the initial slice. Alternatively use the potential on the entire simply connected static region swept by the trials and the initial disk. These are prescribed paths. No apparatus for acceleration and no forces or radiation of the test particle have been incorporated.

## 3. Exterior flux at a finite end

Here are surfaces isolating one end on the initial slice. Use an exponent $0<\alpha<p_\phi$, take meridian arclength $\ell_*=M^\alpha$ from the first pole in (1) of the closure and write $z_*,r_*$ for the corresponding coordinates. Then $r_*\asymp M^\alpha$. Indeed for large $M$ the angle at $\ell_*$ is between $\pi/6$ and $\pi/3$ since the arclength up to $\pi/3$ is of order $M$. In particular both sine and cosine there are bounded below.

Start with the transverse disk $z=z_*$ of radius $r_*$. Continue its boundary outward along the foliation normals at $\ell_*$ to collar coordinate $t=M^\alpha$ (here $t$ is the **spatial** exterior coordinate). Close with the portion of that leaf from the pole to $\ell_*$. This gives a piecewise smooth sphere. The collar can be taken so short that all field data at the seam away from the cap supports vanish. The normal cylinder at this angle has zero flux, and the leaf portion has the full flux of one pole since $M^\alpha<M$ and the tangential form is unchanged. Equivalently the disk has flux $\Phi$ and the remaining surface has the opposite flux by $dF=0$.

Puncture the disk by removing $r<r_h$ where $r_h\to\infty$ and $r_h=o(r_*)$. The remaining surface has flux $\pm\Phi$ **exactly**. Corners can be rounded in regions of zero field. All measured parts recede from the current support. In fact extend $r$ from the interior constantly along the outer normal coordinate. As for the Lipschitz estimate in the closure, this function is uniformly Lipschitz and is bounded on the matter. This controls the punctured disk and the side of the cylinder. The outer leaf is at distance at least $M^\alpha-\varepsilon$ from the collar, by $N\ge1$.

The sphere is local on the scale of the tip separation. To check this, the initial $H_e/H_i$ is bounded by $O(M^{1-p_\phi})$. In fact $H_i\ge c\sin\theta/r$ from the interior powers, and $H_e\le C_*/C$ off the two fixed caps since $|C''|\le C_*/C$ and $\dot\theta C\le1$ there. The caps have uniformly bounded ratio. The exterior upper barrier thus bounds $N$ by $O(M^{1-p_\phi})$ up to $t=M^\alpha$. The collar may be shortened for each $M$ so all its normal lengths are at most one, by (4) there. Going to the boundary along normals, along the initial meridian and within the initial disk then costs $O(M^{\alpha+1-p_\phi}+M^\alpha)=o(M)$. The intrinsic tip distance is comparable to $M$.

## 4. Interpretation

The two end fluxes, a tunable phase, mass comparable to separation, a static measurement region with a growing lifetime and the absence of an initial minimal surface all occur with **only electric matter**. Choosing nonintegral $q\Phi/(2\pi)$ evades no bundle quantization condition. The complete sphere has zero flux and the omitted disk carries the compensating field. Even the field at spatial infinity can be made zero by [the compact continuation](dust-closure.md#6-compact-magnetic-support-if-desired).

These statements do not imply there is a new microscopic magnetic species, or that a smooth charged fluid is available in all vacua satisfying a sublattice bound. The pressureless streams ignore collisions, discreteness and particle production. This example sharpens the need to specify what makes a tube and an end physical in W17. It tests a stronger set of measurement criteria than the earlier [dispersing pulse](pulse.md), in a different matter theory.

The [checks](checks/dust_reading.py) test the causal hierarchy, compact continuation and flux signs.
