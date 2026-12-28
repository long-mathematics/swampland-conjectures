# A growing measurement region in the vacuum development

The [long rotating data](bolt-data.md) and their [two-throat CHL quotient](bolt-throats.md) admit a local vacuum development through the open bolt on a central interval of length proportional to $R$, for times proportional to $R$ in either direction. A pair of classical paths at fixed KK momentum has action difference approaching $2\pi n/J$ up to orientation, including the forces from the nonconstant KK fields. Here $Y,J$ and the other parameters of the compactification are fixed while $R\to\infty$. The statement concerns the abelian contribution for ideal coherent probes. It does not assume that the initial data evolve nonsingularly for all time.

## 1. A uniform development in the middle

Use the scaled coordinates of [the barrier argument](bolt-throats.md#2-localization-of-any-weakly-outer-trapped-surface)
$$
 w^2=2(r-R)/d,\qquad
 \psi=y+\beta/J=\phi/J,\qquad \zeta=Y\beta/(JR).
$$
First unwrap $\beta$ in the open middle and use ordinary period $2\pi$ for the developed polar angle $\psi$. At $w=0$ the radial and angular polar coefficients of the divided metric agree. All regular coefficients converge smoothly, also in Cartesian coordinates $X=w(\cos\psi,\sin\psi)$. On fixed compact subintervals $|x|<1$ this holds in a fixed small disk. In particular $g_{\zeta\zeta}$ stays bounded away from zero. The throat factor tends to one in these coordinates.

Evolve the rescaled four-dimensional spatial metric with zero extrinsic curvature by the five-dimensional vacuum equations. Local existence, continuous dependence and uniqueness in a domain of dependence give a common smaller slab on compact subsets, including the developed axis. See the wave-coordinate theory in [Choquet-Bruhat §§4, 7](https://arxiv.org/pdf/1410.3490v1) and the related [causal test](chl-probe.md). Explicitly, the initial data in regular charts have uniform high Sobolev bounds, uniformly positive spatial metric, and satisfy the constraints. Local wave-gauge existence on balls, shrinking the balls to avoid their artificial boundaries, gives a uniform time. The bounds also give Gaussian time $\bar t$ on a smaller slab by the normal exponential map. Uniqueness propagates translations in $\zeta$, rotations in $\psi$, simultaneous reversal of both angular coordinates and reflection in $x$.

To recover the physical geometry, restore the scale $R$, multiply by the fixed spectators and K3 as needed, and quotient by
$$
   (\psi,\zeta)\longmapsto
                (\psi+2\pi/J,\zeta+2\pi Y/(JR)).
$$
In the CHL case include the further action of $g$ and $\zeta\mapsto\zeta-2\pi Y/(pR)$. The latter preserves $\psi$. On the unwrapped space these two operations generate a properly discontinuous group, free also at the polar axis for $p\nmid J$. In fact any product with zero $\zeta$ translation has first exponent divisible by $J$ and second exponent divisible by $p$. The invariant vacuum region descends, with no escape through the unwrapped compact direction to the edge of the initial patch. Base speeds are bounded in these coordinates, so a central subinterval and disk survive for physical times $|t|<cR$ for some $c>0$. This is a lower bound from local propagation. It does not follow from the initial mean curvature alone.

## 2. The time-dependent connection

Write $g$ for the dimensionless evolved metric in the developed chart. In physical units $K=-(Y/R)\partial_\zeta$ in coordinate components and $|K|=Y\sqrt{g_{\zeta\zeta}}$. On a section at fixed original $y$ the angle generator is
$$
           \partial_\phi=J^{-1}\partial_\psi+
                                  \frac{Y}{JR}\partial_\zeta .
$$
The simultaneous reflection removes the $d\bar t,dx,dw$ mixed components with the angle directions. Thus the KK connection is $dy-\mathcal B_\phi d\phi$ with
$$
     \mathcal B_\phi=\frac1J+\frac{R}{JY}
                                \frac{g_{\zeta\psi}}{g_{\zeta\zeta}} .
$$
Smooth rotational invariance gives $g_{\zeta\psi}=w^2 H(\bar t,w^2,x)$ with uniform fixed-order derivative bounds. This reproduces the initial estimate directly from regularity and keeps the limiting period at all these times. In particular the stabilizer reading survives in the development even in the presence of smooth gravitational radiation.

Choose a physical probe scale $L_*$ such that
$$
             L_*/Y\longrightarrow\infty,\qquad
             L_*^2/(RY)\longrightarrow0
$$
and put $\epsilon=L_*/R$. For example $L_*=(RY^2)^{1/3}$ works. In a box of size $O(\epsilon)$ in the rescaled central chart, divide distances again by $\epsilon$. On fixed annuli in the resulting unit box
$$
           \mathcal B_\phi-1/J=O_{C^k}\big(L_*^2/(RY)\big)
 \tag{1}
$$
for any fixed $k$ allowed by the smooth estimates. The metric horizontal to $K$ tends smoothly to Minkowski space in the developed Cartesian coordinates and $|K|\to Y$. This last statement uses $x=0$ at the central event and the limiting initial metric there. The two possible path lifts below are related by reflection for the horizontal metric and radius, even though the full KK connection need not be flat.

## 3. Charged trajectories

For definiteness take a classical free scalar particle on the cover with KK momentum $n$, rest mass $\mu\ge0$ and $\mu^2+n^2/Y^2>0$. The action at fixed momentum is, up to the sign used for $n$,
$$
           -\int \sqrt{\mu^2+n^2/|K|^2}\,ds_{\rm hor}
                       - n\int \mathcal B_\phi\,d\phi .
 \tag{2}
$$
This is Routh reduction of the particle with circle line element $|K|^2(dy-\mathcal B_\phi d\phi)^2$, or follows from its mass shell followed by fixing the conserved fiber momentum. For a quotient mode a compatible internal eigenstate and invariant propagation are required.

In the unit box start at time zero with $x=0$, $|X|/\epsilon=1$ and $\psi=0$. End at unit-box time $\eta$, same radius and axial coordinate, with the two target lifts $\psi=\pm\pi/J$. These project to the same point. Choose $\eta>2\sin(\pi/(2J))$. One may take $\eta<1$ when $J>3$. At $J=3$ the smooth developed axis is included, and there is no requirement to exclude its light cone. In the flat limit both straight chords are strictly timelike with a positive inner radius $\cos(\pi/(2J))$.

Here is a fixed-endpoint estimate that accounts for the Lorentz force. Divide (2) by $L_*$ and first omit its second term. The two timelike extremals persist near the flat chords by the implicit function theorem for the initial-velocity endpoint map in time gauge. Its limiting derivative is $\eta$ times the identity. Their first-term actions are identical by reflection. The constant connection term is a boundary term for each chosen angular lift. On a fixed annulus the remaining perturbation of the divided action and its smooth coefficients is $O_n(L_* /(RY))$ by (1). The shooting solutions for the full action thus change by at most this order in unit-box $C^1$ norm. The divided first term changes only to second order since the unperturbed paths were critical at the given endpoints. Multiplying back, the action difference is therefore
$$
        \pm\frac{2\pi n}{J}
               +O_n\left(\frac{L_*^2}{RY}\right)
               +O_n\left(\frac{L_*^3}{R^2Y^2}\right).
$$
The unwrapped angular differences are $\Delta\phi=\pm\pi$ and persist by continuity. The whole calculation fits in the uniform central slab. The fixed physical circle does not have to grow with the probe paths.

This is a classical propagation result. Coherent single-particle preparation, any spin response, the quantum realization of the geometry, and exchange of signals with infinity are separate questions. The [checks](checks/bolt_data.py) test the coordinate formulas and scale comparisons. In contrast with a [freely spreading magnetic field](pulse.md), the period at the axis here is fixed throughout the local solution by the isotropy of an actual circle action.
