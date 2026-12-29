# Exterior five-form flux and a timelike D3 phase

**29 December 2026.** Take either the [small resolution](conifold-ends.md) with two different exceptional fibers, or the [smooth quintic](quintic-ends.md) with two disjoint lines. Denote the oriented curves by $C_+,C_-$ and their difference by $Z$. Let $X$ have a fixed Ricci-flat Kähler metric. We use the product spacetime, the unfluxed D3 probe action and the linear self-dual bulk equation, with unit magnetic periods and no incoming field added to the data below.

For arbitrarily large lengths $L$ there are smooth closed spatial D3 configurations with two straight arms. For an integral three-cycle $Q$ on $X$ write $\omega_Q$ for the harmonic representative with
$$
                \int_X\eta\wedge\omega_Q=\int_Q\eta
$$
for closed three-forms $\eta$. Let $\Gamma$ be the projected filling at the first end, with $\partial\Gamma=Z$, and set $a(Q)=\int_\Gamma\omega_Q$. In the model just specified,

* the real exterior five-form flux through a punctured sphere times $Q$ is $a(Q)+O_Q(L^{-2}\log^2 L)$,
* a closed comparison of two timelike paths at the middle times $Q$ gives $-a(Q)+O_Q(L^{-2}\log^2 L)$ turns modulo one, in compatible orientations.

This implements both parts of the charge test in [Etheredge et al., footnote 9](https://arxiv.org/pdf/2502.14951v1#page=23). The measurement does not require the ends to be static solutions. There is also a direct calculation for the infinitely long arm pair, without any cap sources in the field equation.

## 1. Geometry of the sources

Both threefolds are simply connected by weak Lefschetz. The two spheres have the same homology class, hence their oriented parametrizations are homotopic by Hurewicz. Take a smooth homotopy constant in the homotopy parameter on short collars. Give the collars straight external coordinates extending the two cylinders into a fixed-size end box. Complete that external map in the interior of $S^2\times I$ and perturb the whole map there to an embedding in the product of the box with $X$. This is relative general position for dimension three in dimension nine. The collar interiors can be fixed on a shorter collar, keeping the rest of the map on the end side of the cut. This construction is independent of $L$. The cap gives an integral projected chain, including any chosen perturbation.

Use the opposite reflected cap at the other end, matching the boundaries by straight pieces. In external coordinates $(x,y,z)$ these pieces are at $x=y=0$ with $0\le z\le L$ and oriented as $[0,L]\times Z$. The first cap projects internally to $\Gamma$, the second to $-\Gamma$. The total spatial cycle $N_L$ in $Y=\mathbb R^3\times X$ is embedded, oriented and spin. With trivial worldvolume field its initial rest energy at probe order is
$$
                  T_3\big(2\,{\rm area}(C_+)\,L+2\,{\rm vol}(\text{cap})\big).
$$
Kähler calibration gives the equal areas and stationarity of the individual straight pieces. Each straight sheet minimizes area under compact variations at fixed ends by the closed calibration $\pm dz\wedge J$ with its own sign. This comparison treats sheets separately. It does not rule out a reconnection, or a change in the tension once bulk fields react.

## 2. A self-dual field with the required sources

Denote the current of an oriented chain $D$ by $J_D$, with $\int J_D\wedge\eta=\int_D\eta$. Normalize the five-form to the charge of one D3. The starting convention is the self-duality and D3 source in [Giddings–Kachru–Polchinski, (2.9), (2.23)](https://arxiv.org/pdf/hep-th/0105097v2#page=8) with background three-form fields zero. We use the current of the wrapped brane. There is a single five-form, so its electric and magnetic fields cannot be chosen separately.

Use the decaying product Green operator of the positive spatial Hodge Laplacian and take
$$
   B=d_Y^*\Delta_Y^{-1}J_{N_L},\qquad
   F=B-dt\wedge *_Y B.                                               \tag{1}
$$
For the Lorentzian orientation $dt\wedge{\rm vol}_Y$, $F$ is self-dual. Since the current is closed, $d_Y B=J_{N_L}$ and $d_Y^*B=0$. Commutation with the Green operator follows by convolution on the external Euclidean factor and the compact Hodge decomposition. In particular (1) solves the static equations for a prescribed time-independent source. For an evolving probe it gives initial field data satisfying the magnetic constraint.

In the middle, the probe at rest on the two straight sheets is stationary until signals from the ends arrive, by finite propagation in the induced product metrics. For the field this gives the static comparison on the causal interior of the middle for any causal source development agreeing there. Indeed the self-dual Bianchi equation implies the wave equation with derivatives of the current, with the same first-order initial evolution. Equivalently use the prescribed static extension of the middle in this domain of dependence. We make no assertion that an end develops smoothly for times of order $L$.

In the static comparison the field has integral periods in the complement at each fixed length. Translate a compact spatial five-cycle far away in the uncompactified directions and perturb the swept six-chain relative to its boundary to be transverse to $N_L$. The two fluxes differ by an integer intersection number by (1). The translated flux tends to zero by decay. Time adds no cycles to the static complement. This suffices for the unshifted four-form holonomy on bounding tests, in turns. It leaves out any quantum refinement of self-dual field quantization.

## 3. The exterior measurement

The harmonic projection onto the two-form tested by $Q$ is
$$
                  b_Q=\int_X B\wedge\omega_Q .
$$
In this expression fiber integration keeps external differentials on the left. It projects to the harmonic part with three internal indices because the Hodge star of $\omega_Q$ is also harmonic. It commutes with the external Coulomb solution in (1). Thus $b_Q$ is the ordinary decaying magnetic two-form of a signed three-dimensional charge measure obtained by integrating $J_{N_L}\wedge\omega_Q$ over $X$. The straight parts have internal dimension two, so make no contribution. The two fixed end measures have bounded total variation and total charges $a(Q),-a(Q)$. For example
$$
        d b_Q=\rho_Q,\quad d^* b_Q=0,\qquad
        *_3 b_Q(\mathbf x)
        =\frac1{4\pi}\int
          \frac{(\mathbf x-\mathbf y)^\flat}{|\mathbf x-\mathbf y|^3}
                                                        \,d\rho_Q(\mathbf y)
$$
using the oriented density notation on the right. In particular on a sphere of radius $L/4$ about the first cut, $b_Q=O_Q(L^{-2})$ and its total flux is exactly $a(Q)$. The whole near end is inside and the far end outside. The **full** harmonic part with three internal indices has the same size bound, also in the middle transverse disk, since a basis of test cycles separates it.

For the nonharmonic internal modes, at external distance $s\ge1$ from all sources any fixed number of derivatives of the field is $O(L e^{-\kappa s})$ for some $\kappa>0$ fixed by $X$. Indeed the kernel at positive internal eigenvalue $\lambda$ is $e^{-\sqrt\lambda s}/(4\pi s)$. Differentiation and the compact eigenform sup norms cost polynomial factors in $1+\lambda$, absorbed by lowering $\kappa$ and using polynomial eigenvalue counting. The source has total variation $O(L)$. Duality preserves the decomposition.

Choose $r=c\log L$ in fixed units with $\kappa c>7$. Excise the outgoing disk of transverse radius $r$ on the sphere. Its area is $O(r^2)$. The remainder is at least distance $r$ from the straight pieces and much farther from the caps. The integral of $B$ on the remaining sphere times a fixed smooth representative of $Q$ is therefore
$$
             a(Q)+O_Q\big(r^2/L^2+L^3 e^{-\kappa r}\big).             \tag{2}
$$
Here one can use sums of smooth singular chains. The result measures the real charge, including its integral ambiguity under changing the filling.

## 4. The meridian and the time strips

Take the circle of radius $r$ at $z=L/2$, oriented as the boundary of the positive transverse disk. At time zero span it on the **outside** by a cylinder toward the first end and a closing disk at $z=-L/2$. Give this surface $\Sigma$ the orientation with that circle as boundary. The positive transverse disk minus $\Sigma$ is the boundary of the solid cylinder containing the first cap. Applying Stokes to $b_Q$ gives
$$
          \int_\Sigma b_Q=-a(Q)+O_Q(r^2/L^2)
$$
because the middle disk sees only $O_Q(L^{-2})$ harmonic field. Stokes can be justified by smoothing the projected measures. On $\Sigma\times Q$ the remaining positive modes contribute at most $O_Q(L(Lr+r^2)e^{-\kappa r})$. This is an exterior spanning chain in the full complement. In particular the phase on its boundary is insensitive to any additional flat potential.

Now compare paths from the same initial event to the same final event along the two semicircles at equal fixed speed $0<v<1$. Each has duration $\pi r/v$. The strips to the time-zero paths lie in the region of static comparison since $r=O(\log L)$. They have area $O(r^2)$ and multiply the same $Q$. The spatial five-form contributes zero there. The electric term tests $*_Y B$ with one external and three internal legs, hence only $B$ with two external and three internal legs. Its harmonic part on the strips is $O_Q(L^{-2})$ and the other modes are exponentially small. The two vertical pieces at the final point cancel. This proves the timelike phase in the introduction by a bounding chain using only the initial slice and the unaffected middle. There is no separate free electric field assumption.

## 5. A calculation entirely on the infinite arms

A check on the sign and origin of the phase is available without any ends. Use the straight translation-invariant source
$$
                   \delta_0(x,y)\,dx\wedge dy\wedge J_Z .
$$
The current $J_Z$ on $X$ is exact since $d_X J_\Gamma=J_Z$ in our convention. The source has no harmonic internal part. Choose again the decaying coexact magnetic solution, now on $\mathbb R^2\times X$ extended in $z$. Its component with two transverse indices integrates over the whole transverse plane to
$$
                       \alpha=d_X^*\Delta_X^{-1} J_Z .                \tag{3}
$$
To see this, the transverse derivative term in the codifferential loses one transverse index. For the other term the planar Green operator at mass squared $\lambda>0$ integrates to $1/\lambda$, by the equation or its zero Fourier coefficient. Equivalently integrate the product heat kernel before applying $d_X^*$. This gives (3) in currents and smoothly off $Z$ on compact sets, using off-diagonal heat decay for short times and the spectral gap for long times.

Move the three-cycle $Q$ off the curves by general position. By Hodge decomposition on currents with $H$ harmonic projection,
$$
               \alpha=J_\Gamma-HJ_\Gamma-d_X d_X^*\Delta_X^{-1}J_\Gamma .
$$
The periods of $J_\Gamma$ on the complement are integral, by intersection. This can also be read in cohomology there, since $\partial\Gamma$ is removed. The harmonic term gives $\int_Q HJ_\Gamma=a(Q)$ by the defining pairing, and the last term is exact as a current. It follows that
$$
                     \int_Q\alpha=-a(Q)\pmod{\mathbb Z}.              \tag{4}
$$
In this calculation the tube field has **zero** harmonic projection and yet a nonintegral meridian, supplied by the massive modes in the interior. Equations (2) and (4) agree in the Dirac test. Dropping the massive modes before taking the disk integral would erase precisely this effect.

## 6. Physical limits

The finite source is the geometry in [Greene–Morrison–Vafa, Fig. 2](https://arxiv.org/pdf/hep-th/9608039v2#page=14) with smooth ends and a specified choice of linear bulk data. For each fixed nonzero test class, the limiting phase in the [generic conifold example](conifold-ends.md) is nontrivial. The estimates need not be uniform over charge, nor over degenerations of the metric. We have not proved a dynamically selected dressing, a microscopic core with finite self-energy, a propagating particle for each test cycle, or a positive confining tension in the coupled theory. The distinction between a stable discrete string and a holonomy in a continuous gauge group matters here, as in [Banks–Seiberg, pp. 15–16](https://arxiv.org/pdf/1011.5120v2#page=17).

The [checks](checks/conifold_flux.py) cover the form signs, exact cylinder identity, a massive-mode model and the error scales.
