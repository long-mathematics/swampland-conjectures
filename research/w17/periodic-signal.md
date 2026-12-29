# Exterior flux and a fixed-position experiment for the periodic M5

**29 December 2026.** We compute the full massless vector signal of the [periodic probes](periodic-m5.md). The essential cancellation is between axial magnetic currents carried by the two straight legs. It operates on the zero Fourier coefficient along the string. A separate cancellation removes the electric vector sources, including those on the turns. The two cancellations survive a measurement by paths at a fixed string coordinate.

## 1. Harmonic current of a turn

Use $S^1_Z\times X$ as the compact factor for the stationary calculation and $\mathbb R^3$ with coordinate $u$ and two transverse coordinates as the remaining spatial manifold. Denote by $\alpha,\beta$ the harmonic forms of $e,f$ on the K3 cover $K$ of the internal factor, and by $\upsilon$ its volume form normalized to integral one. On the cover the harmonic four-forms dual to the divisor basis of the [type K calculation](type-k.md#1-a-common-vacuum-and-integral-basis) are
$$
     \eta_1=8\,\frac{db\wedge dy}{B_0Y}\wedge\beta,\qquad
     \eta_2=8\,\frac{db\wedge dy}{B_0Y}\wedge\alpha,\qquad
     \eta_3=2\upsilon .                                              \tag{1}
$$
In the last expression use the harmonic top form, even if $\alpha\wedge\beta$ is not itself harmonic. These products are invariant. The integral pairing with $e,f,8[db\wedge dy/(B_0Y)]$ is the identity after division by the degree 16 of the cover.

In integral magnetic units the projected source in the three-dimensional spatial factor acts on a scalar test $\varphi$ by
$$
               \int_{S^1_s\times D}
                     \varphi(u(s),0,0)\,\frac{dz}{Z}\wedge\eta_i,    \tag{2}
$$
summing over copies. We fix the common orientation by this formula. This is the harmonic projection of the magnetic Bianchi current, using the full pullbacks on the brane. In particular the one-form $dz$ on the regulator has pullback $d\zeta+\sigma'ds$. For $\eta_3$ the $d\zeta$ term vanishes by dimension on $D$, and
$$
           \int_D 2\upsilon=\tfrac14\,2\,(4j)=2j .
$$
Here the factor $1/4$ uses the actual torus and K3 cover of the **surface ambient space** $M$ in the band. Its degree is different from 16. For $\eta_1$ the $ds$ comes from $dy=y' ds$ and
$$
          \frac{8}{ZB_0}\int_D d\zeta\wedge db\wedge\beta
                         =\tfrac84\,(m e+n f)\cdot f=4m.
$$
The second entry is $4n$ by the same computation with $e$. There is no sign flip between the two contributions, since $ds$ moves past two one-forms in the latter case.

For one copy the source (2) is therefore the pushforward from the loop of
$$
                  (4m\,y'/Y,\ 4n\,y'/Y,\ 2j\,\sigma'/Z)\,ds.
$$
It is supported on the two turns, with opposite total charges. On both straight legs it vanishes. Before averaging in $z$ there can be quite nontrivial magnetic sources along the legs. For example the component tested by $du\wedge\eta_3$ has nonzero integral along a single straight segment per period. These directed contributions from the two legs have opposite signs and equal magnitude, even if the surfaces are relatively translated. In particular using just one leg as the zero-mode source would describe a different object.

The second copy is shifted by a constant in $y$ and has the same spatial orientation. The sum on one turn is
$$
        p=\left(8m\Delta y/Y,\,8n\Delta y/Y,\,4j\Delta\sigma/Z\right).     \tag{3}
$$
Only the sign $\epsilon$ of the worldvolume tensor is reversed on that copy. All harmonic forms on the compact factor pull back to forms independent of $y$ on the covering product. This follows by separation for the Hodge Laplacian, since harmonic forms on a flat torus are parallel. Their pullbacks to the two copies, tested with the same external forms in $(t,\mathbb R^3)$, are identical. Hence **all harmonic electric source components cancel**, by linearity of the electric current in $B+dt\wedge E$. This uses fixed probe currents as in [the linear source calculation](moving-signal.md#2-linear-bulk-data). The brane has no boundary and its tensor is closed, so the stationary currents are conserved.

## 2. A stationary field and two distance scales

Write $\mathcal B+dt\wedge\mathcal E$ for the four-form field in the linear system of [the previous measurement](moving-signal.md#2-linear-bulk-data), now with **all** the $z$ components retained. On $Y_{\rm sp}=\mathbb R^3\times S^1_Z\times X$ take
$$
       \mathcal B=d^*\Delta^{-1}J_m+d\Delta^{-1}j,\qquad
       \mathcal E=d\Delta^{-1}\rho,
$$
where $J_m$ is the magnetic five-current, $j,\rho$ are the electric spatial current and charge in metric conventions, and $\Delta$ is the positive spatial Hodge Laplacian. Take the decaying Green operator, with no added homogeneous field. The spatial support is compact at every finite $L$ on the regulator. Closedness of $J_m$ and co-closedness of $j,\rho$ give the stationary distributional equations, including $d^*\mathcal B=j$, by commutation. In particular no initial transient is required.

For the vector selected by any integral electric degree $Q$, integrate against $(dz/Z)\wedge\eta_Q$ with $\eta_Q=\sum Q_i\eta_i$. This selects the component with internal harmonic two-form and without a $dz$ leg. The external magnetic two-form in three spatial dimensions is the Coulomb solution for (2), and the projected electric part vanishes. The absolute charge measures of the turns are bounded uniformly in $L$. At distance $R$ from the center of the chosen turn, larger than twice its extent and with $R<L/4$, the three-dimensional magnetic vector in the unit magnetic normalization is
$$
          \frac{Q\cdot p}{4\pi R^2}\,\widehat{\mathbf R}
                             +O_Q(R^{-3}+L^{-2}).                    \tag{4}
$$
This follows from the derivative of the Newtonian kernel by a first moment bound. The other turn contributes the $L^{-2}$ term. On the transverse disk at $u=0$ with radius $r<L/4$ the projected field is smooth and $O_Q(L^{-2})$, even on the axis, by the support in §1.

All positive modes on $S^1_Z\times X$ have exponential decay off the external source. More precisely, at external distance $d\ge1$ from the support, any fixed finite number of field derivatives is $O(L e^{-\kappa d})$ with fixed $\kappa>0$ for large $L$. The total variation of the currents per period is $O(L)$ by the compact surface and fixed turns. For each positive eigenvalue $\Lambda$ the scalar kernel in external distance is $\exp(-\sqrt{\Lambda}\,d)/(4\pi d)$. Derivatives and eigenform sup norms with fixed derivatives cost only polynomial factors in $1+\Lambda$, summable by the compact spectral gap and polynomial eigenvalue counting after reducing $\kappa$. This argument applies to a measure on the full surface including critical points of $\zeta$, without requiring bounded densities at a fixed $\zeta$. In a closed exterior test on the compact factor at fixed $z$, harmonic forms containing $dz$ restrict to zero, and those without $dz$ of the required internal degree pair with $Q$ as above. This explains the use of the average even for measurements made at a point of the $z$ circle. The same field lifts to the string line.

Take for example $R=L^{1/2}$ and excise from the measuring sphere the disk within transverse distance $L^{1/3}$ of the outgoing axis on the side pierced by the tube. The area fraction removed is $O(L^{-1/3})$. On the remainder the positive-mode bound applies with distance at least a constant times $L^{1/3}$. Integrating the field on this part of the sphere times a fixed smooth representative surface for $Q$, at any fixed $z$, gives $Q\cdot p+O_Q(L^{-1/3})$. Thus the real exterior charge and its sign can be measured away from the tube.

## 3. Meridian, time strips and quantization of the exterior test

Let $r=L^{1/3}$ and take the transverse circle at the middle at fixed $z$. Close it toward the chosen turn in the complement using the cylinder of radius $r$ and an end disk at $|u|=L$ beyond the turn. For the projected two-form, Stokes with the additional middle disk gives $Q\cdot p$ up to a common orientation convention. The contribution of the middle disk is $O_Q(r^2/L^2)$ by §2. One may mollify the projected source to justify this use of Stokes. On the exterior surface alone, times a fixed smooth representative of $Q$, the positive-mode error is $O_Q(L(Lr+r^2)e^{-\kappa r})$ by the area and distance bounds. These estimates allow a smooth mapped surface or a sum of surfaces.

In magnetic units the exterior spatial four-form has integral periods on the complement. Here is one direct check. A compact four-cycle in the complement can be compared to its translate in the external $\mathbb R^3$ far from both ends. The swept five-chain, perturbed relative to its boundary to be transverse to the branes, has integral intersection number with the oriented sources. The difference of the field integrals equals this integer by the Bianchi identity with unit linking flux, or by excising little linking spheres from the transverse chain. At arbitrarily large translation the integral goes to zero, by decay for each fixed $L$. Time introduces no new cycles. The three-form phase on the bounding experiment can therefore be computed by the four-form integral in turns modulo one. A flat change on the complement evaluates trivially on the boundary. This is the linear, unshifted period convention.

Compare two paths at this $z,u$ along upper and lower semicircles at equal fixed speed less than one between the same events. Multiply them by the same internal surface. The two time strips relating the paths to their spatial projections test only the electric part, with zero harmonic contribution. Their areas are $O(r^2)$ and the positive modes again decay exponentially. Consequently their relative coupling in turns at **any** fixed $z$ is
$$
                Q\cdot p+O_Q(L^{-4/3})\pmod{1} .                     \tag{5}
$$
This concerns prescribed paths. The model does not include backreaction on a propagating test particle.

## 4. Kernel and physical scope

Set $m=n$ large, $\Delta y=Y/(8m)$, and $\Delta\sigma=Z/(8j)$. Both copies can fit disjointly in the band, and (3) gives $(1,1,1/2)$. This recovers the character of the [torsion construction](type-k.md#2-the-half-period-and-the-two-spectator-periods) by a mechanism with different topology. In particular the real values of the first two entries need not vanish. The variation at fixed periods of [the surface construction](periodic-m5.md#3-periods-and-energy) changes the last entry through $1/2$.

The common kernel on $\mathbb Z^3$ of all these stationary classical measurements is zero. If $Q_3\ne0$, vary $\Delta\sigma$ through a small interval. Otherwise choose positive $m,n$ in (2) with $m Q_1+n Q_2\ne0$ and vary $\Delta y$ through small positive values. Ample powers preserve that inequality. The periods can be imposed separately for each of these choices in one fixed compactification.

The existence of smoothly variable readings at fixed fluxes is also a warning about the conclusion. A polarized distribution of ordinary magnetic current can give exterior flux, including a fractional part. We have proved a stationary realization with static energy comparison in the independent probe model, with linear bulk measurements. This does not decide whether the polarized distribution constitutes a physical confined monopole in quantum gravity, whether a superlattice of such charges is discrete, or whether it is a long-lived state after coupling the two signs of tensor charge and all bulk fields. In particular the common-kernel statement applies only to the measurements defined here.

The [checks](checks/periodic_m5.py) include the two cover degrees, relative translations, Coulomb integral and error exponents.
