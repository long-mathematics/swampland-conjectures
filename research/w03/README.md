# W03 · What a finite charge spectrum certifies

29 December 2026. Research draft, independent audit pending.
[Exact two-charge cutoff](plane.md) · [Rectangular boxes and mass tails](box.md)

## The formulation matters

[Cheung and Remmen, v2](https://arxiv.org/pdf/1402.2287v2)
formulate the convex hull condition for multiple gauge fields.
[Heidenreich, Reece and Rudelius, v2, §2 and footnote 3](https://arxiv.org/pdf/1906.02206v2#page=6)
explicitly distinguish the infinitely many stable particle case.
Their observation already defeats an unrestricted **literal** reading
requiring every real boundary point in the ordinary convex hull.
The physical test in that formulation uses every quantized charge
direction. It remains open in general. The distinction is important
when applying finite hull algorithms such as
[Lanza, v1](https://arxiv.org/pdf/2505.03868v1).

Here are the conventions. Charges are in a rank-$k$ lattice in a real
vector space. The positive continuous, degree-one extremal mass
$E(Q)$ defines the star body $B=\{Q:E(Q)\le1\}$. Take massive
particles and antiparticles. Use the ordinary convex hull $H$ of
$Q_i/M_i$, allowing finite convex combinations, and threshold
multiparticle masses, so constituent masses add. A rational direction
is a ray through a nonzero lattice charge. It can be irrational in
orthonormal coordinates after diagonalizing gauge couplings.

**Certificate on one ray.** For any nonzero lattice charge $Q$,
$Q/E(Q)\in H$ if and only if some positive integer multiple $mQ$
has a multiparticle representative of total mass at most $mE(Q)$.
At most $k$ different charged species, with signs distinguished,
are needed. This argument needs no rationality of masses.

Indeed a convex decomposition gives a finite nonnegative real
solution of $\sum t_i Q_i=Q$ and $\sum t_i M_i\le E(Q)$ by
rescaling the weights. On its positive support take a linear
dependence of the charges if one exists. Choose its sign so that
the change of cost is nonpositive. Some coordinate decreases since
all costs are positive. Move until a coefficient vanishes and repeat.
The remaining independent integer columns give a rational solution
by a nonsingular minor. Clearing its denominators produces the
required state. Conversely the mass fractions of its constituents
give the normalized vector, and mixing with zero scales it down
to $Q/E(Q)$. The hull contains zero by antiparticles.

Consequently the rational test implies $B\subseteq\overline H$ by
density and continuity. With a finite set of particles, $H$ is closed
and this is equivalent to the ordinary full-body condition. With an
infinite set, closure can miss a physically relevant obstruction.
For example in two dimensions take unit ratios on all rational rays
except one antipodal pair and give all charges on that pair twice
their Euclidean mass. The closed hull is the unit disk. Strict
convexity prevents any finite mixture from reaching the missing
boundary points. This is a mathematical example of loss of
information, without a proposed UV completion.

## The full nine-dimensional electric example

Use the standard supersymmetry algebra and spectrum of M-theory on
a two-torus. In the charge basis of
[de Wit and Lüst, (11)](https://arxiv.org/pdf/hep-th/9912225v1),
the supersymmetry bound is
$$
M\ge \|Tq\|+b|p|,\qquad
\|Tq\|=\frac{|q_1-\tau q_2|}{\sqrt{A\tau_2}},\qquad b=T_m A .
$$
Here $q$ is integral momentum, $p$ the membrane wrapping number,
$A$ the positive area and $\tau$ the complex structure. Use a common
mass unit throughout. The pure momentum modes and unit wrapped
membrane saturate on their axes. See also
[Heidenreich, Reece and Rudelius, v2, (75) and (84)](https://arxiv.org/pdf/1509.06374v2)
for the threshold sum and torus momentum examples, and the
[wave on a membrane reduction](https://arxiv.org/pdf/hep-th/9810123v3#page=8).
We take the supersymmetry bound and these protected states as physical
inputs. For the positive WGC test it suffices that a black hole
also obey this lower mass bound. No smooth finite-area horizon at
the threshold is assumed.

In coordinates $(Tq,bp)$ put $D=\{(v,z):\|v\|+|z|\le1\}$.
All charge-to-mass vectors are in $D$. Every integral charge $(q,p)$
has a threshold multiparticle representative of mass $\|Tq\|+b|p|$.
Use copies of the primitive momentum and of the unit wrapped
membrane. Thus all rational directions pass, including mixed ones.

The ordinary hull is exactly the join of the two membrane poles with
the following equatorial set,
$$
\{v:\|v\|<1\}\ \cup\
\{Tq/\|Tq\|:0\ne q\in\mathbb Z^2\}.
$$
For the lower inclusion the momentum directions are dense, so every
interior point is in a finite inscribed polygon. For the upper inclusion
apply the triangle inequality to an arbitrary state or mixture.
To saturate the sum, all nonzero momentum components must point in
the same direction and all nonzero winding components must have
the same sign. This forces a lattice direction if the momentum
part is nonzero. Even adding the full charged spectrum cannot fill
an irrational equatorial point. The closed hull is $D$. In particular
this example illustrates the caveat in the 2019 paper. It does not
refute the rational-ray WGC.

## The effect of truncation

For a mass budget $M_*$ per constituent assume $M_*\ge b$ and
that the retained momenta span the plane. The full truncated hull
is exactly the convex hull of the two membrane poles and the retained
pure extremal momentum directions with $\|Tq\|\le M_*$.
Indeed every mixed state within budget has both pure constituents
within budget by the mass inequality, and its ratio is a mixture
of those directions and possibly zero. This removes any uncertainty
about other species in this example under the stated physical inputs.

The largest $\rho$ for which $\rho D$ lies in the truncated hull is
precisely the equatorial polygon's centered inradius. One inequality
comes by restriction to the equator and the other by adjoining the
poles. The [planar formula](plane.md) determines it using at most six
primitive lines for **any** torus shape. It also shows the asymptotic
loss as the mass budget grows. This loss compares to $D$ throughout.
A deficit relative to $D$ alone need not witness a deficit relative
to a smaller black-hole region.
