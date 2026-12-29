# Two different timelike readings from a weak charged scalar

**A screening test in the rigid single-photon model, 29 December 2026.** The [local energy barrier](split-local-barrier.md) gives a quarter measurement at the vacuum scalar value with excess energy of order $1/L$. We give a limitation very close to this scale. A second scalar present in the same theory can screen **typical outer measurements** for a time long enough to go around the tube. The original vacuum holds at spatial infinity. The two measurements below can both have scalar tending to that vacuum.

The field used for screening carries charge one under the surviving photon. The [cancellation of free waves](split-circuits.md) does not apply to the current of this field. In the construction the full gauge equations evolve, including the components perpendicular to the two circles. We impose axial equivariance in preparing the data and in the variational comparison. We do not assert an unrestricted global minimum for the axially selected reference.

## 1. Statements and scales

In the [rigid K3 enhancement](split-monopole.md) keep the parameters of the split vacuum fixed, the final scalar radius $v>0$ sufficiently small and the auxiliary ball radius sufficiently large. Choose either period $(1,b)$, $b=\pm1$, and write $p=1-b/4$. In place of the general exterior minimizer choose one minimizing in the axial class described in §2. Open both ends as in [the smooth pair construction](split-evolution.md#3-opening-the-ends-to-free-evolution). This gives the reference solution.

Let $L$ be the separation, $\ell=\log L$, and choose
$$
        N\longrightarrow\infty,\quad N\le\sqrt L,\quad m=\log N,
        \qquad w=N/L,\quad W=L/\sqrt N .
$$
There are smooth changes of the initial fields supported at distances $L/5\le r\le 3L/8$ from the first end. Initial velocities are zero. The Hamiltonian excess per unit spectator area is nonnegative and at most $C N^2/L$. The reference and perturbed fields both evolve by the source-free rigid equations. The following tests take place on the **same perturbed solution**.

Use a uniformly sampled sphere radius in $[L/4,L/3]$ about the first end, and a uniformly sampled chord radius $s\in[D,2D]$ about the point of that sphere facing the other end. From a uniform initial angle, starting at zero time, follow two opposite semicircles in time $10D$ between their common spacetime endpoints. The speeds are less than one. All limits below are in probability, uniformly along the paths for the scalar orbit, and in operator norm up to common framing for relative transport in each fixed unitary representation.

* **Inner measurement.** Take $D=L/N$. If $m/\ell\to\gamma$, the scalar approaches the orbit at radius $(1-\gamma)v$ on the broken line through the split vacuum. The relative transport tends to the element acting on weights $(Q,B)$ by $\exp(2\pi\mathrm i Qb/4)$, with the indicated positive cap orientation.
* **Outer measurement.** Take any $D=o(L)$ with $\log(L/D)=o(m)$. The scalar approaches the original vacuum orbit and the relative transport tends to the identity.

For example, take $N=\ell$, $D_{\rm in}=L/\ell$ and $D_{\rm out}=L/(\log\ell)^2$. The excess is $O(\ell^2/L)\to0$ and both probes see the vacuum in the limit. The charge-two phases tend to $-1$ and $+1$ respectively. The factor $N^2$ above $1/L$ can diverge arbitrarily slowly in this example by replacing $\ell$ in the choice of $N$ and using $D_{\rm out}=L/m^2$.

Alternatively take $N=L^\gamma$ with $0<\gamma<1/2$. The excess still tends to zero, and the outer result holds at every sequence of sublinear radii with $\log D/\log L\to1$. These conclusions concern the sampling law in §1. They do not rule out exceptional loops or other observables.

## 2. An axial stationary reference

Put the endpoints at $z=0,L$ on the axis in cylindrical coordinates $(\rho,\theta,z)$. Use the exterior torus frame with its cut on the intervening segment. The Coulomb pair of unit period has potential $c_0\,d\theta$, where
$$
       c_0=\tfrac12\left(\frac{z-L}{\sqrt{(z-L)^2+\rho^2}}
                              -\frac{z}{\sqrt{z^2+\rho^2}}\right).
$$
Its axis values are $-1$ between the ends and zero elsewhere. On each circle bundle use the rotational lift with trivial fiber action over the outside axis, represented by invariance of coefficients in the cut frame. On the segment change to the regular gauge by adding the period times $d\theta$. The two integral periods define a smooth action on the full bundle there as well. Work on the complement of the two auxiliary balls.

In [the magnetic truncation proof](split-stability.md#2-a-magnetic-truncation-inequality) minimize in this axial class for the broken field and scalar, also requiring axial symmetry of the auxiliary magnetic field. Every estimate there still holds in this class.

1. The transverse potential of the whole-space divergence-free correction to the gradient field is equivariant by its Fourier formula. The scalar in the resulting cut gauge is invariant. Weak and local strong limits keep these symmetries. The capsule trial and the scalar projections respect them.
2. The Euler equation (3) there is the full vector equation because testing an invariant residual against a general variation gives the same pairing as against its rotational average. The scalar test in (4) is invariant. The translation differences used in the regularity proof are estimates on the vector equation and require no minimization over translations.
3. Thus the selected ordinary minimizer has the same pointwise bounds. All unrestricted compact interior Euler equations follow by averaging. It is smooth in regular gauges and solves the full rigid stationary equations by the exact reduction.

We can take its broken connection to be $A_B=a(\rho,z)d\theta$ and the charged scalar real $u\ge0$ in the cut frame. Indeed the azimuthal magnetic component has zero divergence separately and can be deleted in the whole-space field. Equivalently one removes the meridional components of the invariant correction potential, retaining the azimuthal one. The scalar norm contracts its meridional derivative, and preserves the azimuthal energy since the scalar was invariant. These operations are valid in the weak class. Near the segment the regular-frame phase of the new scalar is the prescribed unit winding, with the angular derivative already bounded in $L^2$. The weak extension across the axis follows by logarithmic radial cutoffs, using the bounded scalar. For the potential one can separate the two components of an invariant transverse correction by averaging with reflection in a meridional plane, with the appropriate sign. The cut-frame gradient potential is azimuthal. The resulting minimizer is again smooth in interior gauges, and the transverse gauge for the correction has the local elliptic regularity of the Maxwell equation. In particular $a=-b$ on the segment and zero on the outside axis.

Take $A_Q=A_B/4+p c_0\,d\theta$. The cut cancels integrally, since $b/4+p=1$. The total energy is
$$
               \frac{\pi v^2 L}{\ell-\log\ell}+O(L/\ell^2)
$$
and the reference has the same local energy estimates as in [the local barrier](split-local-barrier.md#2-smoothing-a-scalar-at-fixed-connection). The capacity lower bound holds without axial symmetry, and the upper trial is axial. In particular on the reference exterior
$$
          \int |D_B u|^2\le C L/\ell,\qquad
                     \int u^2 |A_B|^2\le C L/\ell^2 .               \tag{1}
$$
The first bound includes the meridional derivative.

We will use the truncated comparison for torus connections obtained from a possibly nonabelian equivariant scalar in a small tube about $GX_0$. Its nearest projection is equivariant, with the same torus periods and same axial lift as the reference when the fields agree near the two balls. Indeed on each connected axis component the fiber homomorphism from rotations to the torus is constant by discreteness and is fixed near a ball. Equivalently, identify each projected circle connection with the invariant transverse gauge for its curvature. The difference of lifts preserving that connection is a constant character by connectedness and is trivial over the outside axis. The connection identification exists since the periods agree and the exterior is simply connected. Thus the projected scalar is in the required class. This suffices for the axial version of the [truncated Abelian inequality (6)](split-stability.md#3-selecting-a-stationary-exterior) and all its scalar comparisons.

## 3. Initial data with a second charge

In the quaternion of [the exact reduction](split-monopole.md#3-the-two-circles-and-a-unit-higgs-field) the two complex coordinates $\zeta,\chi$ have charges $(0,1),(1,0)$. Their kinetic norms add at a torus connection, and the potential is identically zero for these values with the other fields held at the split values. Write $U_\chi$ for the real plane of the second field, with the given isometric normalization. It is orthogonal to the first charged plane and to the orbit tangent at $X_0$. The latter follows from the vanishing cross contraction with the diagonal adjoints in the current identity [at (5)](split-monopole.md#2-matrices-for-a-consistent-reduction). With both scalars turned on, a torus connection need not solve the normal equations. We prescribe only initial data in this form.

### 3.1. A comparison on a larger region

For the proof choose a scale $H$ with
$$
                    L/m\le H=o(L),\qquad \sigma=H/L .
$$
We first specify auxiliary data with $\chi=w$ at infinity. They agree with the reference near the ends out to distance $H$. They will be used only in a region where the actual compact change has the same initial fields. The choice of $H$ for the outer measurement is made in §5.

Outside those end balls let $d$ be distance to the segment. Use a smooth function $c_W$ equal to $-1$ for $d\le W$, zero for $d\ge2W$, with derivative bounded by $C/W$. This only requires a function of $\rho$ in the transition, since $W=o(H)$. Let $\omega$ be zero inside the end balls of radius $H$ and one beyond $2H$, with derivative at most $C/H$. Put
$$
              c=(1-\omega)c_0+\omega c_W,\qquad
                        A_Q=A_B/4+p c\,d\theta .                     \tag{2}
$$
The regular gauges are unchanged. This modifies the free field with squared norm of the change bounded by
$$
              C\left(\frac{L}{W^2}+
                       \frac{1+\log(H/W)}H\right).                  \tag{3}
$$
The first term integrates the tube derivative over cross-sectional area of order $W^2$, using $|d\theta|=1/\rho$. The Coulomb tail costs $O(1/H)$. Where the end cutoff changes, for $\rho<W$ the difference $|c_0-c_W|$ is $O(\rho^2/H^2)$ and for $\rho\ge W$ it is bounded. Integration of $|d\omega|^2|c_0-c_W|^2/\rho^2$ gives the other term. Whole-space orthogonality of the free reference to the divergence-free change makes this square the energy increase in the free component.

Choose a smooth multiplier $g$ that is zero inside end radii $2H$ and one beyond $3H$, with $|dg|\le C/H$. Multiply by a logarithmic cutoff $\tau$ in distance to the segment, zero for $d\le2W$, one for $d\ge L/(10m)$, and with
$$
                       |d\tau|\le C/(m d)
$$
in the transition. Indeed the ratio of the two radii has logarithm $m/2-O(\log m)$. Only the region where $g$ can be nonzero matters. There the transition uses cylindrical radius. Prescribe
$$
              \zeta=u,\qquad \chi=w g\tau\,u/v                      \tag{4}
$$
in the cut frame. On the support of $\chi$, $c=0$ and $A_Q=A_B/4$. The scalar extends smoothly through the cut because it vanishes there. Equations (1) and (4) give
$$
       \int |D_Q\chi|^2\le C w^2(H+L/m+L/\ell)\le C w^2 L\sigma .    \tag{5}
$$
Here the logarithmic cutoff uses $\int_{2W}^{L/(10m)}d\rho/\rho=O(m)$, and constants may depend on fixed $v$. The magnetic cost (3) is also $O(w^2 L\sigma)$, since at the smallest $H$ the ratios to $w^2L/m$ are bounded by $C(m/N+m^3/N^2)$.

For convenience change the data to the exact constant vacuum with $\zeta=v,\chi=w$ outside a very large sphere depending on $L$. The cost can be made arbitrarily small at each fixed $L$. Indeed $u\to v$ uniformly there by the uniform local derivative bound and $v-u\in L^6$. Hence $A_B$ is square integrable on the far exterior by (1). Cut it to zero and $u$ to $v$ over a doubling annulus, keeping $A_Q=A_B/4$ and $\chi=wu/v$ there. The scalar cutoff error tends to zero by Hölder using the $L^6$ tail. The other errors tend to zero by the curvature and potential one-form bounds. The local energy and orbit distance remain uniformly small. This completes the auxiliary data.

### 3.2. The actual compact perturbation

On $L/5\le r\le3L/8$, use (2) with the cutoff $\omega$ now supported in this annulus and one on $6/25\le r/L\le7/20$. Use (4) with $g$ supported inside that plateau and one on $49/200\le r/L\le17/50$. Both cutoff derivatives are $O(1/L)$. Elsewhere keep the original smooth pair unchanged. The original scalar $u$ and broken connection are unchanged throughout this operation. These data are independent of $H$.

The estimates (3) and (5) with cutoff scales of order $L$ give the bound $Cw^2 L$ on the excess. The free square and extra scalar gradient give nonnegativity directly. The unit-ball energy and squared orbit distance are small for small fixed $v$, large auxiliary ball radius and large separation. For example the additional scalar derivative is bounded by $Cw(1+|D_B u|)$ on its support and the additional curvature is uniformly small by the same axis cancellation as in (3). All Coulomb comparisons here use the original auxiliary magnetic extension through the two fixed balls. The actual fields at the physical ends are never changed.

Use the full [smooth rigid evolution](split-local-barrier.md#4-the-time-interval) on both data sets, opening the ends identically. Zero velocities solve Gauss. By finite propagation the two evolutions agree along the paths of §1 for every $D=o(L)$, for large enough $L$. Indeed all causal pasts down to zero time stay in the common plateau, which has a fixed fractional margin in $r/L$. The rotational symmetry on the exterior also persists in domains of dependence there, by uniqueness in temporal gauge. No global symmetry of the opened cores is needed.

## 4. A small bound on the evolution of the second field

For the auxiliary data let the initial far cutoff and both fixed end balls be as in §3. Take times $0\le t\le H/4$. At each time retain the evolving exterior outside the balls of radius $H/2$ and join it to the stationary reference inside those balls down to the original auxiliary magnetic extension. The fields already agree on open collars by finite propagation since the actual ends were opened at radius $L/\ell^3=o(H)$. At a sufficiently large outer sphere they agree with the constant two-scalar vacuum. Write $\Delta$ for the spatial energy of this comparison exterior minus the original reference energy. Include the common auxiliary magnetic terms in both. Denote by $K_t$ the kinetic energy on the retained exterior. Then
$$
                       \Delta+K_t\le Cw^2 L\sigma                   \tag{6}
$$
by (3)–(5) and the conserved energy on that exterior. The inner boundary is stationary, and the outer constant fields carry no flux.

We need control at scale $w$, so just bounding the total energy by $O(L/\ell)$ would be insufficient. Here is the modification of [the local energy proof](split-local-barrier.md#3-exact-lower-bound-and-the-cost-of-leaving) for a different scalar at infinity.

### 4.1. The comparison with a displaced vacuum

Use the screened Dirichlet replacement $S$ with the instantaneous connection on the region between the two inner spheres of radius $H/2$ and the outer sphere in the constant region. Give $S$ the actual scalar traces. Extend by the unchanged fields on both sides. As long as the unit-ball bound of the local energy proof holds on the retained exterior, $S$ lies inside the same fixed tube. The proof of (6)–(8) there is entirely local and the boundary estimates apply at the outer sphere as well, since there $X_0$ is parallel and the new vacuum is within $v+w$ of it. The replacement is equivariant by uniqueness. Use $S=X_0+Z+Y$ in split frames, where $Z$ is the projection onto the $\zeta$ plane and $Y$ contains the $\chi$ coordinate. The projected $Z$ still has modulus $v$ at infinity. Thus the truncated axial excess $\mathcal D$ of §2 is nonnegative. The scalar comparison can be used with piecewise smooth fields by the same weak first-derivative argument, or by smoothing in equivariant collars.

In the proof of [(9) of the exterior minimum](split-stability.md#4-large-derivatives-in-the-discarded-components), take the multiplier
$$
           1-\frac{(|Y|-w)_+^2}{2\delta^2}
$$
in place of the one involving $|Y|^2$, where $\delta$ is the fixed tube radius. It equals one at infinity. The same square completion, together with $|Y|^2\le2(|Y|-w)_+^2+2w^2$, gives
$$
  \int |Y|^2 |D_A Z|^2\le
          C\delta^2(\mathcal D+\|D_A Y\|_2^2)+C w^2 L/\ell .
$$
Indeed the projected gradient square is bounded by $2(\mathcal D+E_{\rm ref})$, with $E_{\rm ref}=O(L/\ell)$ and $w<\delta$. After the mixed term is absorbed, the analog of [(9) of the local barrier](split-local-barrier.md#3-exact-lower-bound-and-the-cost-of-leaving) bounds its entire nonnegative right hand side, up to a constant, by $\Delta+Cw^2 L/\ell$. In particular (6) gives
$$
 K_t+\mathcal D+\int\big(
      |P|^2+|D_A Y|^2+|D_\mathcal A(X-S)|^2+|X-S|^2\big)
                                      \le C w^2 L\sigma .            \tag{7}
$$

For the unit-ball bootstrap use the same local argument as in (1) of that proof. In bounding $Y$ on a ball apply Sobolev to $(|Y|-w)_+$, which is zero at infinity. This adds at most $C w^2$ to the local bound. The scalar cutoff test for $Z$ on a general ball need not be invariant. To justify that test in the axial problem, minimize in $Z$ at fixed projected connection using the inequality for the rotational **average** of the changed scalar. This average has no more gradient energy by convexity, remains admissible at infinity and has the same traces. Thus the same lower bound on the competitor holds. The radial projection test is already invariant. We obtain a bound on each unit ball by
$$
                     C(v^2+R^{-4}+w^2+w^2 L\sigma),
$$
where $R$ is the original fixed auxiliary radius. All balls near the joining surfaces can use the stationary or constant collars. Since $w^2L\le1$ and $\sigma\to0$, a first exit from the small unit-ball condition is impossible. This proves (7) throughout the indicated time interval.

### 4.2. An observable of the actual scalar

There is a globally smooth equivariant function $\Psi$ of the full scalar, with values in its original representation, which is the $U_\chi$ component of the normal displacement in split frames near $GX_0$. Indeed rotate that component back by the split frame and use a smooth invariant cutoff inside the tube. The component is well defined since the plane is $T$-invariant. The function and its first two derivatives are bounded. Arrange that the cutoff is one on the smaller tube containing $S$. Then
$$
    \int\left(|D_\mathcal A\Psi(X)|^2+|D_t\Psi(X)|^2\right)
                                      \le C w^2 L\sigma              \tag{8}
$$
on the retained exterior. For $S$ the spatial derivative is bounded in norm by $C(|D_A Y|+|P|)$ in its split frames. For the actual scalar the additional terms are bounded by
$$
           C|D_\mathcal A(X-S)|+C h|D_\mathcal A S|,\qquad
                               h=\min(1,|X-S|).
$$
The only square requiring a further estimate is $\int h^2 |D_A Z|^2$. Compare the projected scalar with $(1-h^2/2)Z$ in the truncated problem. This is invariant and unchanged at infinity. Expanding the gradient and completing the square gives $\int h^2|D_A Z|^2\le C(\mathcal D+\delta^2\int |dh|^2)$, as in the earlier multiplier test. Now apply (7) and Kato's inequality. The time derivative follows from the kinetic term and the bounded first derivative of $\Psi$. This proves (8) without assuming pointwise bounds on the evolved scalar.

## 5. What the two paths see

For either measurement take $H=L/m+100D$. This is $o(L)$ and suffices for (6)–(8) throughout the experiment. At every fixed normalized path parameter the sampling density in space is at most $C/(LD^2)$, since the area element on each sphere is exactly $s\,ds\,d\theta$. Consequently for an evolving scalar vector $V$ and either arc $\Gamma$, with physical time as parameter,
$$
  \mathbb E\left[D\int_\Gamma |D_{\dot\Gamma}V|^2dt\right]
    \le \frac C L\sup_{0\le t\le10D}
                      \int_{\rm retained}(|D_tV|^2+|D_\mathcal A V|^2).
                                                                    \tag{9}
$$
The unweighted total spatial and kinetic energy on that region is $O(L/\ell)$ by (6) and nonnegativity. Take $V=X$ in (9). Both paths carry the initial scalar to the final one up to $o(1)$ in probability by Cauchy–Schwarz and parallel transport. The same holds to every intermediate point. Take $V=\Psi(X)/w$. Now the right side is at most $C\sigma=o(1)$ by (8). These bounds apply to the actual compact perturbation by the causal comparison in §3.

### 5.1. Scalar on the initial circles

For the reference scalar $u$, on the sampled circles at both scales we have, in probability,
$$
              u-v\frac{\log(D/\ell)}{\ell-\log\ell}\ \longrightarrow\ 0,
                       \qquad a\longrightarrow0 .                  \tag{10}
$$
Here $a$ is the coefficient of $A_B$ in §2. We explain the location of the center in using the [angular estimates](split-circuits.md#2-the-angular-profile-forced-by-the-energy).

Outside an arbitrarily small fixed exceptional fraction of sphere radii the probability on the low set in §2 of those estimates is rotationally invariant. Its mean of $\log_+(|x-y_r|/\ell)$ about the selected center is bounded. At least three quarters of the mass therefore lie within $C\ell$ of $y_r$ for a fixed sufficiently large $C$. The half rotation gives a second such disk, so $y_r$ is within $O(\ell)$ of a pole. Moving the center to that pole keeps the logarithmic moment bounded. The proof of the profile and circle estimates works at this new center. It must be the forward pole. Otherwise the good circles from [the winding test](split-circuits.md#4-several-radii-with-the-same-winding) enclose disks entirely in the outside cut frame, in which the nonzero boundary scalar is real and has zero winding. The required winding in a disk frame has absolute value one. This is impossible.

Thus on the chosen spheres the profile estimate applies about the forward pole. Its annular mean and circular-mean variation bounds give the first assertion of (10), since the scalar is constant on each such circle and the detector equals $u$. All these magnitudes are bounded away from zero for large $L$ on the chosen spheres since $\log D/\ell\ge1/2$ at the inner scale and tends to one at the outer scale. In the outside frame the azimuthal derivative is $\mathrm i a u$. The second assertion follows by averaging (1) in $r,s$ with the angular metric factor comparable to $D$. The exceptional fraction can be taken arbitrarily small. This proves (10).

### 5.2. Inner measurement

Here $D/W=1/\sqrt N$. On the initial circles $c_W=-1$ and $\chi=0$. In the cut frame the torus integrals in turns are $a$ for the broken connection and $a/4-p$ for $Q$. Thus (10) gives the claimed quarter up to the stated orientation. In temporal gauge the mean square error from the time variation of the connection along either arc is bounded by
$$
                     C D^2 w^2 L\sigma/L=C\sigma ,
$$
using $D=1/w$, (7) and the path density as in [the two-arc estimate](split-local-barrier.md#52-two-timelike-arcs). More explicitly, the integral in space of the squared supremum of the potential difference over the time interval is at most $C D^2 w^2 L\sigma$. Apply Cauchy–Schwarz along the paths and the density bound. Unitarity gives the same convergence for the relative transport. The scalar statement follows from (9)–(10).

### 5.3. Outer measurement

Here $D/W\to\infty$ and $\log(L/D)=o(m)$. On these initial circles $\tau\to1$ uniformly, by integrating the derivative bound from the top of its interval, and $g=1$. Consequently in the cut frame the initial scalar tends to the vacuum at radius $v$ and $\Psi(X)/w$ tends to a unit vector of $U_\chi$ by (4) and (10). By (9) the relative transport approximately fixes both vectors in probability. Their common stabilizer in $G$ is trivial. Indeed the nearest projection of the first is $X_0$, whose stabilizer is the torus, the first charged component fixes the broken angle and the second fixes the remaining angle by primitivity. Compactness of $G$ gives convergence to the identity, hence the asserted convergence in each fixed representation.

The result is a failure of uniqueness of a typical large-distance reading under very small charged disturbances. It makes no claim that the original quarter sector disappears. The inner tests still detect it. Neither the existence of these classical data nor the larger-radius screening decides which physical monopoles occur in a fixed string vacuum or which charges have superextremal single particles.

The [checks](checks/split_screening.py) test the axial potentials, phases, logarithmic cutoff, kinetic estimates and scales. The variational and propagation arguments require separate review.
