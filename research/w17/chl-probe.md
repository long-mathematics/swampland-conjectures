# A causal test of the CHL meridian

**Local result.** On the central part of the [two-cap data](chl-pair.md), the relative holonomy can be read in a model with coherent massive scalar test particles. A single source and a single receiver suffice. The two paths can be timelike geodesics of the six-dimensional base. The size and duration of the experiment can tend to infinity at fixed compactification scales, entirely before a signal from the initial core reaches the receiver. The argument uses a local vacuum development. It supplies no access from null infinity or protection against prior history of the source.

See [Sen §§5–8](https://arxiv.org/pdf/2512.19068v4) for the distinction between studying a long segment and showing that a macroscopic configuration is exposed to a distant observer. The [free Maxwell control](pulse.md) also explains why a local signal alone need not select a confined magnetic sector.

## 1. The initial data have a common local vacuum development

In a fixed region $|s|<s_0$, $0<\theta<\theta_0$ around the middle of the tube, take $\theta_0$ small enough that $A_C=1$. Exclude the seam and core by $R=\lambda(s)\sin\theta>R_*$ for a fixed $R_*$ sufficiently large. For large $L$ the fields on this entire exterior region satisfy
$$
           F_4=0,\qquad G_7=0,\qquad
           A_K=1,\quad \mu=Y,\quad u=\sqrt L\, G.
$$
The internal metric is locally the fixed Ricci-flat product in $y'=y-\phi$. The extrinsic curvature is supported on the two flat spectator directions. In particular, there is no initial velocity of the internal metric here.

Use the developed angle $\psi=a\phi$, and rescale the two spectator coordinates by $\xi_i=L\bar\xi_i$. After division of external squared lengths by $(HL)^2$, the five-dimensional external spatial data are
$$
   \bar g=\sum_{i=1}^2d\bar\xi_i^2+
       G^4\left(ds^2+d\theta^2+(F/a)^2d\psi^2\right),\qquad
   \overline{\cal K}=\frac{\sqrt{-F''/F-1}}{G^2}
                    (d\bar\xi_1^2-d\bar\xi_2^2).
$$
The covariant second fundamental form scales by $(HL)^{-1}$ under this rescaling. The data are independent of $L$ and of the shift $b$. Giving the developed angle ordinary period $2\pi$ and using *all* small $\theta$ including zero extends these formulas to smooth vacuum constraint data on an auxiliary ball. Indeed $F/a$ is odd with unit derivative, $G$ is smooth and even near this axis and $-F''/F-1$ is strictly positive and even. The constraints continue by smoothness.

Use local existence, uniqueness up to isometry and finite propagation for the vacuum Einstein equations, as in the wave-coordinate Cauchy theory reviewed by [Choquet-Bruhat §§4, 7](https://arxiv.org/pdf/1410.3490v1). Locally these properties follow from the quasilinear wave system with metric principal symbol and the homogeneous propagation of the gauge constraint. The resulting smooth six-dimensional vacuum slab has the rotation and reflection symmetries of the initial data, in Gaussian time coordinates on a smaller slab. Scale back by $HL$ and take the direct product with the fixed internal vacuum. This solves the local eleven-dimensional equations with zero four-form strength. The extra flat gauge data will be specified by parallel continuation.

To return to the original exterior, unwrap the developed angle away from its axis and identify by
$$
      (\psi,y')\longmapsto(\psi+2\pi a,y'-2\pi)
$$
in addition to the mapping-torus identification. Unwrapping first matters even for a rational opening. This acts properly on the unwrapped exterior. The identification does not assert that the artificial smooth axis is part of the physical spacetime. In the past domains used below no causal path reaches the artificial axis, the initial seam, or the boundary of the chosen patch. The local development in this domain depends only on the given data there. For the bosonic system the zero-field solution is consistent with the Bianchi and form equations, and local uniqueness can also be seen in wave coordinates with Lorenz gauge for the three-form. The Chern–Simons term is lower order in that system.

## 2. Two free paths

Use $(X_1,X_2)=G(0,0)^2\theta(\cos\psi,\sin\psi)$ and $Z=G(0,0)^2s$ on the developed ball. At the central event these are orthonormal together with the rescaled spectators. In Gaussian time $\bar t$, the metric on a ball of radius $O(\epsilon)$ and times $O(\epsilon)$ is Minkowski up to $O(\epsilon)$ in components. After rescaling coordinates by $\epsilon$ and lengths by the same factor, the convergence is smooth on fixed compact boxes. Choose
$$
        2\sin(\pi a/2)<\eta<1 .
$$
This is possible for every allowed $a<1/p$, since $p=5,7$.

At time zero take the source at $Z=0$, $|X|=\epsilon$, $\psi=0$. At time $\eta\epsilon$ take the receiver at $Z=0$, $|X|=\epsilon$, $\phi=\pi$ with the same spectator coordinates. In the developed plane the two target images have angles $\pm\pi a$. The flat comparison chords each have speed $2\sin(\pi a/2)/\eta<1$ and minimum radius $\epsilon\cos(\pi a/2)$. For all sufficiently small $\epsilon$ the corresponding timelike geodesics between these events exist near the chords. In the rescaled box the endpoint map at fixed affine parameter is a smooth perturbation of translation by the initial tangent, with invertible derivative. The implicit function theorem applies, with time orientation and timelikeness preserved. Reflection interchanges the two paths, so their proper times are identical. Their projected loop winds once around the axis, as follows by continuity from the chords.

The entire backward cone of the receiver down to time zero stays at transverse radius at least
$$
           \epsilon\left[1-(1+O(\epsilon))\eta\right] .
$$
Indeed in a sufficiently large fixed rescaled box the coordinate speed of every causal projection is at most $1+O(\epsilon)$, also for curves with internal motion by the local product. The speed bound keeps the backward cone inside that box by a first-exit argument. It applies on every angular lift. The excluded initial core radius in these coordinates is $O(1/L)$ uniformly for nearby $s$. Thus choosing a sufficiently small fixed $\epsilon$ and then $L$ large, or $\epsilon\to0$ with $\epsilon L\to\infty$, proves causal separation. The physical radius and duration are comparable to $H L\epsilon$, both unbounded. This is independent of any assertion that the full core evolves slowly.

## 3. What the comparison measures

On this spacetime region the KK connection and exterior gauge potentials continue as flat fields with the same periods. In particular one may use the angular potentials of [the period calculation](chl-periods.md#3-the-secondary-period) with the angular profile one. They are time independent on the patch and agree with the initial data. A closed phase difference between the two paths can equally well be evaluated on the initial meridian by a deformation at fixed nonzero radius within the regular exterior. For example, in the flat chord limit the radial coordinate along each chord obeys $|X|-\bar t\ge(1-\eta)\epsilon$ since its speed is less than one. This strict margin persists on the actual paths. Decreasing the time coordinate at fixed position stays in the same safe domain for sufficiently small $\epsilon$ and large $L$. Any farther radial deformation can be made at time zero.

Assume ideal coherent external scalar probes with the stated charge coupling, equal internal states, common endpoint operations and negligible backreaction. The ordinary geodesic action difference vanishes by reflection. The ratio of the two parallel transports is the exponential of $2\pi i$ times
$$
                n/p-(x,b)-k(b,b)/2
$$
up to overall orientation in the [classical dictionary](chl-periods.md). For spin probes or nontrivial internal degeneracies one must also specify the action on those spaces. Existence of a scalar at every lattice point is not required for the geometric construction and is not asserted here.

The same experiment is possible in the middle of [the continuously deformed family](chl-selection.md#3-continuous-readings-at-identical-adm-mass). Only the local flat identifications and holonomies change there. Thus the local experiment reads the middle, and the argument of [the selection test](chl-selection.md#2-bounds-for-arbitrary-fillings-of-these-traces) or another input is needed to relate it to the ends.

The [checks](checks/chl_probe.py) test the timing inequalities, both geodesic lifts, the radius margin and the rescaled constraints. Neither causal separation from the initial core nor the existence of two paths implies that their source and receiver communicate with asymptotic infinity. The full spacetime could already have an event horizon intersecting this region.
