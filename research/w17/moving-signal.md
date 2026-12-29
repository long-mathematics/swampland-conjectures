# A timelike measurement with both five-brane sources included

**29 December 2026.** The [joined moving curves](moving-caps.md) give a projected charge $p(Q)$ for a free two-cycle $Q$ in a compact Calabi–Yau threefold $X$. The dissolved M2 charges raise an objection to identifying this number with a meridian measurement. **There is an azimuthal electric current on each arm.** Even at the linear level it sources a magnetic field inside its cylinder. This is in addition to the cap field from the magnetic Bianchi identity.

We give a choice of profiles and of initial bulk data that controls this effect in the fixed product. For all sufficiently large $L$ there are two timelike paths connecting the same events at the middle of the [probe development](moving-evolution.md). With a fixed internal two-cycle the relative three-form phase in the linear theory is
$$
                    p(Q)+O_Q(L^{-1/3})\quad\bmod 1                  \tag{1}
$$
in turns, up to a common orientation sign. The path radii scale as $L^{1/3}$ in fixed units. The constants can depend on the metric, fixed arms and cap geometry. Both source terms, all internal modes and the electric part of the spacetime holonomy are included. This is a test of a background coupling by prescribed paths, without the forces, quantum dynamics or gravitational fields of the probe or the source included in the solution for the other.

## 1. Matching radii and reflecting electric densities

Return to [equation (3) for an arm](moving-curves.md#2-a-profile-with-variable-normal-speed). Keep $a=1$ on both, choose opposite signs $b_i$ and take the same fixed external circle radius $R>0$. Put the two centers on the $x$-axis of the transverse plane with coordinates $x,y$. Use their respective angular coordinates $s$ so the transverse positions relative to the centers are
$$
                  (R\cos s,\epsilon_i R\sin s),\qquad
                    \epsilon_1=1,\quad\epsilon_2=-1 .
$$
The tangent along $u$ reverses on the second arm. Thus the new normal frames extend consistently on both turns. Smooth periodic frames with these endpoint values exist by connecting the frame choices within oriented normal planes.

Let
$$
 W_i(s)=\int_{C_{w_i(s)}}(R^2+|V_i|^2)J>0,\qquad
 c_i(s)=c_0(1+\lambda_i\cos s).
$$
Choose $c_0$ so large that $\int W_i\,ds/c_0<N\mu$ for both arms. As $\lambda_i$ increases from zero to one the integral $\int W_i\,ds/c_i$ is continuous and diverges at one since $W_i\ge R^2 A_C$. Hence we can reach the same period $N\mu$ for some $0<\lambda_i<1$ on each arm. Still $\int c_i\,ds=2\pi c_0$, so the two energy densities and the cancellations of dissolved charges persist. In the global flux extension use a smooth interpolation of $b_i c_i(s)$ as the coefficient of $dz\wedge d\ell\wedge ds$. It stays exact as before. The homotopy in $X$ and its period are unchanged.

## 2. Linear bulk data

Use the terms linear in bulk fields with brane sources evaluated on the probe solution. The magnetic source is the five-brane current and the electric source is proportional to its product with the worldvolume three-form, as in [Bandos, Berkovits and Sorokin, (5.26)](https://arxiv.org/pdf/hep-th/9711055v2). The latter acts on a test potential by integrating its pullback wedged with the worldvolume field. The following cancellation works for any common coefficient of this electric source. The zero-background worldvolume field is closed. We omit the quadratic bulk term and feedback on the brane. This is a calculation with conserved currents in the linear equations.

Work modulo the invariant $z$, taking the components of the bulk field with no $dz$ leg. The others decouple in the linear theory and pull back to zero in our experiment. Use the spatial Riemannian manifold $Y=\mathbb R^3\times X$, and write the bulk field as $\mathcal B+dt\wedge\mathcal E$ of spatial degrees four and three. On the initial slice let $J_m$ be the spatial magnetic five-current in form notation, and $\rho,j$ the electric source of degrees two and three, using the spatial metric for the electric source. Fix the signs in the equations by
$$
 d\mathcal B=J_m,\qquad d^*\mathcal E=\rho,\qquad
       \partial_t\mathcal E=-d^*\mathcal B+j .
$$
In the stationary middle $\partial_t\mathcal B=d\mathcal E$ since there is no magnetic motion. The constraints require $dJ_m=d^*\rho=0$, which follow by the closed brane and spatial flux. In particular the electric Gauss constraint involves the spatial flux on the brane, with $z$ present to saturate the worldvolume integral when testing by a potential without $dz$.

Take the following initial fields for the positive spatial Hodge Laplacian with the decaying product Green operator.
$$
        \mathcal B=d^*\Delta^{-1}J_m+d\Delta^{-1}j,\qquad
        \mathcal E=d\Delta^{-1}\rho .                                \tag{2}
$$
These solve both constraints by commutation with the Hodge operators. They include an instantaneous magnetic contribution from the electric current even if $d^*j$ on the turns is nonzero. This is a choice of initial radiation data. It is not a retarded solution through some unspecified past. All the initial currents are measures of bounded total variation per unit straight length and of bounded total variation on the turns. The equations with the stationary currents give a distributional evolution in the middle domain, as detailed below.

## 3. The infinite straight comparison

Extend the two middle arms to infinite parallel lines. Formula (2), with the derivatives of the Green kernels integrated along the lines, gives static fields. Indeed the charges are time independent, $d^*j=0$ there by current conservation, and there is no magnetic motion. For the internal zero modes only derivatives of the logarithmic potential in the two transverse dimensions are needed. These formulas can be used distributionally through the cores. They can also be obtained by taking the ordinary three-dimensional potentials of longer and longer segments and differentiating before taking the limit.

Let $\nu$ be the harmonic two-form $*_{X}\eta_Q$. Projection of the bulk field onto the vector for $Q$ is integration against $\eta_Q$, and testing the electric current for this projection uses $\nu$. This holds by the Hodge inner product. Write $q_C=\int_C\nu$ for the common period over the moving curves.

* The projected magnetic source vanishes on the straight arms by internal rank.
* The projected electric density on the plane is a sum of circle measures with weights proportional to $q_C b_i c_i(s)\,ds$. In fact the term of the brane flux with $dz$ is $b_i c_i\,dz\wedge d\ell\wedge ds$, leaving just the curve integral. Each density is reflection invariant under $y\mapsto-y$, even when $W_i$ has no reflection symmetry.
* The projected electric **spatial current**, paired with a spatial test one-form $\alpha$ per unit length, is proportional to
$$
                      q_C\sum_i\oint_{i}\alpha .                    \tag{3}
$$
Indeed the term of the worldvolume electric two-form containing $dz$ is $dz\wedge d\ell$. Neither mixed components of $\nu$ nor an axial component of $\alpha$ can contribute, since the only further external direction on the arm comes from $ds$. The two circles in (3) have opposite orientations.

Thus the infinite projected electric potential is reflection even. The infinite projected magnetic two-form is the difference of two constant disk fields, proportional to $q_C(\mathbf 1_{D_1}-\mathbf 1_{D_2})dx\wedge dy$, up to sign. This form has precisely the distributional curl (3) and is closed. It is the decaying transverse solution, since a difference with the same data would be harmonic on the entire plane and decay. Its integral over every transverse disk containing both circles is zero by equality of their areas. Dropping the spatial electric current without matching areas would in general give an incorrect measurement.

## 4. Size of the errors

Take the origin of the longitudinal coordinate now at the midpoint. For $|u|<L/4$, at time zero the finite fields minus the infinite fields are smooth through both cores. Their sources in (2) differ only on the distant turns and the omitted tails. For the internal harmonic projection these differences are $O(1/L)$, with each spatial derivative gaining a factor $1/L$. Indeed the differentiated Green kernel in three dimensions is bounded by $C/d^2$ at external distance $d$, and integration along the tails gives the stated bound. The turns alone give $O(1/L^2)$. Time derivatives of first order at zero are spatial first derivatives of the differences because the sources agree locally.

For any fixed number of derivatives, the positive internal modes of the differences are $O(e^{-\epsilon L})$ for some $\epsilon>0$. To see the estimate, expand on orthonormal internal eigenforms of eigenvalues $\lambda>0$. The spatial kernel in external distance $d$ has scalar factor
$$
                         \frac{e^{-\sqrt\lambda d}}{4\pi d}.
$$
Any fixed derivatives at $d\geq1$ and the sup norms of the internal eigenforms with fixed derivatives cost only powers of $1+\lambda$, by elliptic estimates and Sobolev embedding. These costs sum against the exponential by the spectral gap and polynomial eigenvalue counting. Integration along the tails preserves exponential decay with a smaller exponent. The same argument shows exponential decay of the **infinite** positive modes at transverse distance $r$ from the axis, for $r$ large compared with the fixed width. In the longitudinal integral use that the distance is bounded below by a fixed positive multiple of $r+|u-u'|$.

At the middle up to times $0\le t\le K r$ with $K$ fixed and $r=L^{1/3}$, the differences solve the homogeneous product wave equation in the requisite past domains. The sources coincide there by [probe causality](moving-evolution.md#4-what-can-propagate-into-the-middle). This also gives a local construction of the fields through the stationary branes, by adding the homogeneous smooth difference to the infinite distributional fields. For harmonic modes the three-dimensional spherical means formula bounds the propagated error by $O(L^{-1}+tL^{-2})$. For positive modes, cut off the smooth initial difference inside an external ball of radius $L/5$ about the midpoint, equal to one on the ball of radius $L/6$. Every fixed Sobolev norm is exponentially small, since the volume cost is polynomial. Conservation of the energies for powers of the spatial Laplacian, its gap on these modes, Sobolev embedding and finite propagation give exponentially small errors throughout the measurement. The cutoff is only used for this wave estimate.

## 5. A closed spacetime comparison of paths

First use a spatial circle at $u=0$ of radius $r$ about the central axis at time zero. It bounds an **exterior** surface consisting of the cylinder at radius $r$ extending to $u=-L$ and the end disk there. For sufficiently large $L$ that surface misses both brane and turns. Orient it to close with the middle disk around the left turn. Its integral of the projected magnetic field equals $p(Q)$ up to orientation and the contribution of the middle disk by the first constraint in §2. The disk contribution is $O_Q(r^2/L)$ by §§3–4, using exact cancellation of the infinite disk contributions. The distributional identity may be obtained with a transverse mollifier taken to zero, since the projected singular fields near the disk are the bounded disk fields plus a smooth remainder.

For the actual product of this exterior surface with any fixed smooth compact oriented surface representing $Q$ in $X$, the harmonic contribution to the four-form integral is exactly the projected one. This follows by duality and applies also to smooth maps of surfaces, with additive integration over components. All other contributions are $O_Q(L^2 e^{-\epsilon r})$ by the positive-mode bound, the $O(L)$ mass of the sources and $O(Lr+r^2)$ surface area, reducing $\epsilon$ to absorb polynomial factors if necessary. This supplies a filling in the complement for the spatial three-form phase, with the conventional integral magnetic normalization. A flat difference contributes nothing on a boundary.

Now use two paths from angle zero to angle $\pi$ at radius $r$, one above the $x$-axis and one below. Both start at time zero and run at the same fixed speed $v\in(0,1)$, so end at time $\pi r/v$. Take $z,u$ fixed at the middle. The paths are timelike in the product. Multiplication by the same internal surface gives the relative membrane coupling. The difference from the spatial calculation is the integral over the two time strips joining each path to its initial spatial semicircle, with opposite path signs. The strips still miss the branes. Only electric components contribute. The infinite projected electric contributions cancel exactly by reflection, since the strips correspond by $y\mapsto-y$ and have the same time profile. The positive modes of the infinite fields are exponentially small at this radius, and the finite corrections cost $O_Q(r^2/L)$ by §4 and the strip areas. This proves (1).

The measurement in (1) persists as a classical holonomy despite electric circulation. It is confined to an exterior region in the middle of a long apparatus and uses initial data with a specific choice of fields. It proves neither a detectable quantum end sector nor dynamical preparation from the vacuum. The [checks](checks/moving_signal.py) test the reflection and area cancellations, the flux tuning and the estimates in an explicit profile.
