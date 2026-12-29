# Which charge budget applies to the quartic flux calculation?

Use the [period lattice](README.md) and [closed equations](critical.md) at
the Fermat point with $\tau=i$. In covering-space units let $B$ denote
the absolute value of the O-plane charge, so $Q+N_{\rm D3}=B$.
The following statements are **conditional** on retaining this lattice,
the charge form, all 90 deformations, the axiodilaton and the indicated
superpotential. The statements concern the cutoff $0<Q\le B$ before
additional consistency constraints.

| $B$ | Maximum Hessian rank | Maximum rank per charge | Isolated closed germ at saturation |
|---:|---:|---:|---|
|20|74|$37/10$|No, dimension at least ten throughout|
|28|91|$45/11$|Yes, full rank|
|40|91|$45/11$|Yes, full rank|

At $B=20$ the [census](README.md) has 1,640 orbits with 591,629,052
labelled vectors. A **single orbit** (index 11043, 46,080 vectors)
attains both maxima. Its [representative](best.txt) is the row beginning
with 74. The [dimension bounds](dimensions.md) certify dimension at least
11 for this orbit and at least ten for every orbit below or at the
cutoff. These lower bounds need not be sharp. In particular **even
higher-order stabilization cannot give isolation** at this cutoff.
Any additional restriction selecting a subset of these fluxes preserves
that exclusion, although it could lower the maxima.

At the two larger cutoffs use the [full-rank witnesses](full.txt) and
[minimum-isolation theorem](isolation.md). If only image pairs of total
charge two are used, the residual charges at $Q=23$ would be five and
seventeen respectively, both odd. At $Q=24$ they would require two
and eight such pairs. A full-rank flux with $Q=B$ avoids this deficit.

## Matching the conventions

* [Becker et al., v2, §3.1 and Appendix A](https://arxiv.org/pdf/2407.16758v2#page=21)
  describe the mirror of $T^6/(\mathbb Z_4\times\mathbb Z_4)$.
  Their (3.8) gives 20 on the quotient. Their (A.2) uses 40 on the cover.
  [Rajaguru, Sengupta and Wrase, v2, (2.1)–(2.3)](https://arxiv.org/pdf/2407.16756v2#page=6)
  keep one quadratic field in the LG presentation and use 40 as well.
* [Morros, Walcher and You, v1, §4, (4.12)–(4.19), Tables 7–8](https://arxiv.org/pdf/2606.28511v1#page=26)
  distinguish two geometric interpretations. The mirror of
  $T^6/(\mathbb Z_4\times\mathbb Z_4)$ uses three quadratic fields,
  $2^6\times 0^3$, and the quantum-symmetry dressed parity
  $\widetilde\sigma_0$ gives **20 on the cover**. The mirror of
  $(T^2\times K3)/\mathbb Z_4$ uses $2^6\times 0$ and the undressed
  $\sigma_0$ gives **28 on the cover**. Both have 90 complex-structure
  modes. Their [§5.2, (5.2)](https://arxiv.org/pdf/2606.28511v1#page=28)
  counts branes and images separately. Thus the revision from 40 to 20
  changes the proposed available charge even after matching conventions.
  A count of quadratic fields alone does not identify the D3 point class,
  the parity dressing or the integral flux lattice.
* [De Luca and Rajaguru, v1, pp. 3–4](https://arxiv.org/pdf/2612.19035v1#page=3)
  also use 20 in discussing the older examples. Their charge-36
  construction uses a different model with three cubic and three sextic
  factors. The quartic exclusion here has no bearing on that model.

We have not derived the crosscap or point-brane charges from worldsheet
theory. Applying the second row to a physical compactification in
particular requires checking the integral lattice and flux normalization
for that interpretation. No assertion about absence of additional open
fields, global consistency, other values of $\tau$ or the full massless
Minkowski conjecture follows from this comparison.

## Reproducing the table

After the [rank census](README.md#reproduction) and the
[positive-dimensional certificates](isolation.md), run the following
from the repository root.

~~~sh
python3 research/f06/budget.py ranks.txt
~~~

This combines the rank data and [dimension checks](dimensions.py).
Independent review of the calculation and the physical inputs is pending.
