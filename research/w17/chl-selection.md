# Which CHL periods survive a bound on field energy?

**A test and its failure mode.** On the [separate pair](chl-pair.md) even fixing the ADM mass, both end caps and the asymptotic vacuum allows continuous changes to the middle readings. There is a stronger selection test at fixed core topology and width. Requiring sublinear integrated energy of the three field strengths specified below selects the original periods. The estimate allows arbitrary smooth interior forms, including large closed components. The energy hypothesis is additional and is not a consequence of a mass bound in gravity.

## 1. The data to be measured

On each intermediate link fix a transverse core $N=W\times S^1_v$ up to a fixed large seam radius and its exterior $D=B_y\times D^2_{\rm south}$. Use the notation, orientations and dimensionless periods of [the period calculation](chl-periods.md). Write $e=\widehat{dy}=\widehat{du}$, $t=\widehat{d\phi}=\widehat{du}+\widehat{dv}$ at their overlap. Fix an integral vacuum shift $b\in I^\vee$. Allow a real $m$, a real invariant two-form $z$ in the harmonic representative space, and an exterior dual period $\omega$. Assume on the seam the normalized KK connection and global three-form have the traces
$$
       \alpha=e-mt,\qquad c=t\wedge z-e\wedge b .
$$
Here $\alpha$ is an ordinary smooth one-form on the total core. In the pair it is the metric dual of the local translation generator divided by its squared length and by $2\pi$. The generator is $K-\partial_v$ in the core coordinates of [the cap](chl-end.md), so it never vanishes on $N$. Use $F_4=dc$ on the link. On the exterior use $c=A_C t\wedge z-e\wedge b$ with the angular profile equal to one near the seam and zero near the south pole. In the zero-vacuum gauge $c'=A_C t\wedge z$ and $c'\wedge F_4=0$, so define $\omega=-\int_D G_7$ with the orientation of that calculation. The sign is for a positive meridian. Suppose the enclosing link bounds an end with smooth global $c$, and $dG_7=-F_4^2/2$ there. Then
$$
         \omega=\int_N G_7+\tfrac12\int_N c\wedge F_4
                                 -\tfrac12(b,z).
 \tag{1}
$$
Indeed the exterior mixed integral is $\int_D c\wedge F_4=-(b,z)$, and the total Page integral vanishes by Stokes.

Use a fixed smooth reference metric on $N$. The estimate is uniform for metrics bounded above and below by positive constant multiples of this metric. For $b$ fixed, take the nonnegative quantity
$$
 {\mathcal B}=\|d\alpha\|_{L^2(N)}^2+
              \|F_4\|_{L^2(N)}^2+\|G_7\|_{L^2(N)}^2 .
$$
These are the norms of the restrictions to the section. On the central band in the pair the length of the translation generator is uniformly bounded above and below. Thus a kinetic energy with fixed positive weights for these three curvatures gives equivalent control. For $d\alpha$ this measures the twist of the KK connection, not a separately conserved local gravitational energy.

## 2. Bounds for arbitrary fillings of these traces

There are constants depending only on the fixed data such that
$$
 |m-1|+|z-b|\le C\sqrt{\mathcal B},\qquad
 |\omega+(b,b)/2|\le C_b(\sqrt{\mathcal B}+\mathcal B) .
 \tag{2}
$$
First take a fixed closed four-form on $W$ representing $p_1(TW)$ and pull it to $N$. Pair $d\alpha$ with this form and $\widehat{dv}$. Stokes gives the absolute value $48|1-m|$ from the boundary by [the Pontryagin test](chl-filling.md#1-what-fails-if-the-deck-class-is-preserved). Cauchy–Schwarz gives the first bound for $m$. For every invariant harmonic $b'$ use its closed extension $\widetilde b'$ on $W$ and pair $F_4$ with $\widehat{dv}\wedge\widetilde b'$. The absolute value of the boundary integral is $|(z-b,b')|$. A fixed basis suffices since this pairing is nondegenerate. This proves the first inequality without assuming bounds on the potentials.

For the secondary integral use the reference extension
$$
           c_0=\widehat{dv}\wedge\widetilde z+\alpha_{z-b}
$$
of the seam value, with $\alpha_{z-b}$ the three-form cutoff from [the end construction](chl-end.md#3-the-link-bounds-and-gauss-law-fixes-a-relative-period). Choose the extensions linearly. Then $\|c_0\|_2\le C(|b|+\sqrt{\mathcal B})$ and $\|dc_0\|_2\le C\sqrt{\mathcal B}$. The tangential trace of $h=c-c_0$ is zero. Integration by parts yields
$$
       \int_N c\wedge dc=\int_N c_0\wedge dc_0+
                 2\int_N c_0\wedge dh+\int_N h\wedge dh .
$$
For the last integral extend $h$ by zero to a fixed closed double of $N$. Its weak exterior derivative is the zero extension of $dh$ by the trace condition. On the closed double the component of $h$ orthogonal to closed forms has $L^2$ norm bounded by $C\|dh\|_2$ by Hodge decomposition and the first positive eigenvalue on coexact three-forms. Closed components pair trivially with $dh$ by weak Stokes, or by smoothing with the Hodge heat semigroup. Thus the last integral is bounded by $C\|dh\|_2^2$. This proves (2) using (1). The doubling metric here is only a reference norm and need not be the physical one.

On a band of length $l$ with uniformly comparable section measures and lapse, a constant reading different from $(1,b,-(b,b)/2)$ forces $\int \mathcal B\,d\tau\ge c l$ for some $c>0$. More generally if the average of $\mathcal B$ tends to zero, the readings converge in measure on the normalized band to these values. On the original pair the middle $F_4,G_7$ vanish inside $N$. In (2) of [the metric construction](chl-pair.md#2-a-uniform-seam-along-the-full-tube) with $\chi=0$ the connection is $-\widehat{dv}$. In (4) and on the interpolating overlap it differs from this flat form by $O(\lambda^{-1})$ through one derivative, by convergence to the twisted product. Consequently the integrated $\mathcal B$ on this band is bounded by $C\int_{-S}^S\lambda^{-1}ds=O(1/T)$. The fixed end regions cost only a bounded amount. This verifies the selection hypothesis for the constructed family at fixed scales.

## 3. Continuous readings at identical ADM mass

Here are explicit deformations within the same constraint theory. They change neither end cap. Choose $\psi(s)=1$ for $|s|\le S-5$ and zero for $|s|\ge S-4$ with fixed transition shapes. In the support of $\psi$ the angular metric profile has $\chi=0$. Work with sufficiently small real $\epsilon,\eta$ and a small invariant two-form $z_1$.

* On $D$ change the metric circle from $dy-A_Cd\phi$ to $dy-(1+\epsilon\psi)A_Cd\phi$. On the core collar continue the change with a radial cutoff from one to zero, with all derivatives of the cutoff supported where $j$ is strictly positive and (2) of the pair construction is still in use. Farther in leave the original metric unchanged. Where this change is locally flat and $\psi$ is constant, it affects no local curvature. In the angular transition the KK curvature still costs $O(u^{-8})$ in the scalar equation. The radial transition costs a uniformly small $C^2$ change on a region with a positive scalar margin. The two strips with $\psi'\ne0$ have uniformly bounded geometry at fixed $T$ and a fixed positive lower scalar bound.
* Add $\psi A_C t\wedge z_1$ to $c$ on $D$. Continue into $N$ by $\psi(\widehat{dv}\wedge\widetilde z_1+\alpha_{z_1})$. Choose the radial cutoff of $\alpha_{z_1}$ with derivative in the same positive inner band. The added flux is closed and has the same asymptotic vacuum. Where $\psi$ is constant inside $N$ its curvature is confined to the cutoff band.
* Choose a normalized invariant K3 volume form $\Omega$ with integral one. Use the six-form $\gamma=\eta\psi A_C t\wedge e\wedge\Omega$ on $D$ and continue it as $\eta\psi\widehat{dv}\wedge\alpha_\Omega$ on $N$. Here $\alpha_\Omega$ is a radial cutoff of $\widehat{du}\wedge\Omega$ as for the preceding extension. Take $G_7=d\gamma-c\wedge dc/2$. This preserves Gauss' law and adds no magnetic sources.

All forms are globally smooth because the changes vanish on both caps and agree on collar neighborhoods. The electric three-form still has both spectator legs, so momentum stays zero. The scalar margin persists uniformly for sufficiently small changes, by the support properties above, increasing the fixed overall scale for the whole family at the outset if necessary. Recompute the trace-free extrinsic curvature as in [the pair](chl-pair.md#3-topology-charges-and-constraints). The geometries coincide near the puncture and the interior axial line, so both ADM mass and measured length of that line are unchanged.

The three middle readings are now
$$
          m=1+\epsilon,\qquad z=b+z_1,\qquad
          \omega=\eta-(b,b+z_1)/2 .
$$
Indeed $G_7$ on the exterior for $\psi=1$ is $dA_C\wedge t\wedge e\wedge(\eta\Omega+b\wedge(b+z_1)/2)$. Thus a whole open set of apparent characters is possible, while the readings measured sufficiently close to the fixed ends have not changed. Any rule using only middle holonomies would allow the false inference of extra end charges. The differences are supported by additional field energy, compensated in the constraint by gravitational initial velocity. The [finite checks](checks/chl_selection.py) include the seam coefficients, Stokes signs and rank of the deformation. For the physical problem one still needs the response and selection law of the actual microscopic sector.
