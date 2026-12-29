# A common receiver with an escaping signal

**29 December 2026.** Use the [bent pair data](bent-metric.md). There is an ideal classical phase experiment in their development, with one source event and **one receiver event**. The receiver can then emit a signal on a future-complete null geodesic to unbounded radius, with the internal metric tending to the specified vacuum metric. Both alternatives follow the free probe equations. Their proper actions from the area term are equal and their relative contribution from the ordinary gauge character is
$$
                       \exp(2\pi i\,\beta(Q))                         \tag{1}
$$
up to orientation. There is no need to meet again after the light signals of two different detectors have escaped.

The common large scale $B$ is fixed before the length goes to infinity. The same exterior measurement can be performed for either $\beta=(H-A)/32$ or $\beta=tA$ with irrational $t$ in that vacuum. Hence the common kernel on the free curve lattice is $32\mathbb Z\times\{0\}$, just as for the [initial measurement](spin-pair.md). The angular deficit may be small but is held strictly positive. The experiment straddles the initial slice.

This is a classical action comparison. The source event is local. No preparation from past infinity is assumed or proved. It is also important that the receiver can escape **before** receiving a disturbance from the initial core. There is no test here of late evolution through the interior.

## 1. The cone limit on annuli

Fix the parameters of the bent metric including $\delta,\lambda,B$, in the order there. Let $L\to\infty$ and let $c=c(L)\to0$ with $cL\to\infty$, for instance $c=L^{-1/3}$. In the central annulus use
$$
        s=r/(cL),\quad q=z/(cL),\quad
        \nu=1-\delta,\quad
        \psi=\phi-\delta\int_0^\phi J(p)\,dp .
$$
The developed angle $\psi$ has period $2\pi\nu$. On compact subsets of $s>0$, $q$ bounded, $G$ vanishes identically for all large $L$. In fact $A_m=1$ there. The ordinary character restricted to the annulus still has (1) for one angular winding. The initial spatial metric on this region, after removing the common factor $B^2$, has external three-block divided by $(cL)^2$ tending to
$$
                  \Psi_*^{4/7}(ds^2+s^2d\psi^2+dq^2),\qquad
                     \Psi_*=1+\lambda U(0).
$$
The initial internal block tends to $\Psi_*^{4/7}g_X$ and the spectator to its unit metric.

We give the derivative detail for the velocity since its scalar root can be small near the edge of the angular sector. Use $k$ at the reference scale $B=1$ and put $W=(cL)^2\mathcal R$ on the annulus. For every fixed finite derivative order $j$ and every $\eta\in(0,1)$ the following estimates hold on each such compact subset, with constants allowed to depend on the chosen parameters and the subset.
$$
 W\ge C^{-1}(c^2+cJ),\qquad
       |\partial^j W|\le C_{j,\eta}(c^2+c J^{1-\eta}).              \tag{2}
$$
For the lower bound use (7) of [the metric estimates](bent-metric.md#4-closing-the-curvature-estimate). For the upper bounds the rescaled three-metric has $N=1$, $C=1+K_0\lambda c s\cos\phi$ and $f/(cL)=s(1-\delta J(1+B_0 K_0\lambda c s))$. In (2)–(3) of that note each nonzero curvature term on the compact annulus contains $c$ and a factor $J$ or an angular derivative of $J$. The scaled radial potential is a constant plus $O(c^2)$ with every fixed number of derivatives. The smooth exponential edge of $J$ supplies the stated bounds. Differentiating the square root, a term with $p$ numerator factors is bounded by a constant times
$$
            \sqrt c\, (c+J)^{1/2-p\eta}.
$$
Choose $\eta$ small at each finite order. Thus $cL k=\sqrt{W/72}$ tends smoothly to zero on the annulus.

Use the [four-dimensional vacuum reduction with two scalar fields](spin-escape.md#1-the-spherical-comparison-and-its-equations). Here the term vacuum concerns the eleven-dimensional equations where the field strength is zero. In the divided Einstein metric of that reduction, scale lengths once more by
$$
                            R_c=c\Psi_*^{8/7}.
$$
The spatial metric now tends to the unit cone times the $q$ line. The Einstein second fundamental form is zero. The scalar velocities in these units tend smoothly to zero by (2), and the scalar values approach constants. The same product reduction is valid on this nonspherical annulus, since the two internal warp factors have isotropic velocities on their respective blocks. No collapse of a compact fiber in a high-dimensional Cauchy estimate is involved.

It follows that on compact subsets of
$$
             s>|T|
$$
we have convergence to the cone spacetime $-dT^2+ds^2+s^2d\psi^2+dq^2$ in the rescaled Einstein metric. Use local Cauchy stability and the strictly positive distance of the corresponding causal feet from the missing axis, as in [the annular argument](spin-signal.md#1-a-vacuum-annulus). The wave equations of the two scalars have the same principal cone as the metric. The comparison can be made in Gaussian normal coordinates on the compact domains of interest, using convergence first in wave gauge and then of the regular normal exponential map there. Here $T$ is signed normal time in units of $R_c$. One may enlarge each compact set a little inside the cone domain and take its causal hull toward time zero. All these assertions use fixed $\delta>0$, with no uniform margin required as $\delta$ decreases. Reflection $\phi\mapsto-\phi$ is a local metric symmetry since $J$ is even. We use it only where $G=0$.

## 2. One winding with coinciding endpoints

Use the normals from $s=1$, $q=0$, $\phi=\pi$ for the source and $\phi=0$ for the receiver. Put
$$
            b=\sin(\pi\nu/2)<1,\qquad t_0=(1+b)/2 .
$$
Mark the source at $T=-t_0$ and receiver at $T=t_0$. On the developed cone the two straight chords have angular changes $\pm\pi\nu$ and speed $b/t_0<1$. They remain in the comparison region since
$$
         s(T)^2-T^2=1-b^2-(1-b^2/t_0^2)T^2\ge1-t_0^2>0 .
$$
In fact $s(T)-|T|\ge1-t_0$ since the speed is below one. The time contraction of the chords to the initial slice also has strict clearance.

For a stationary smooth internal surface representing $Q$ use the [product membrane action](spin-escape.md#4-the-four-flights). After a constant multiplier its area term is proper time in $e^{4b_X-V}g_4$, where $b_X$ is the logarithmic scale of the six-manifold and $V$ the logarithmic internal volume including the spectator. This probe metric in the rescaled chart tends to a constant multiple of the cone metric. Alternatively one can use the corresponding ideal charged particle action. The limiting endpoint maps for the two developed flights are nonsingular by local flatness along each chord. Thus for every sufficiently large finite $L$ there are connecting timelike geodesics between the actual events, by the inverse function theorem. They stay in the indicated domains and have the same winding difference. Reflection fixes both events and exchanges the paths. Consequently their area actions agree exactly.

The ordinary character on one path times $Q$ relative to the other is computed on the closed difference. Time contraction in the actual flat-field domain reduces it to a single meridian times $Q$. The initial value follows from $\int\Theta=1$ and $A_m=1$ there. This proves (1). It uses no extension of the reflection to a symmetry of the global gauge character.

## 3. Identifying the outgoing ray at finite length

In the spherical spacetime use the normal of the **Einstein metric** starting at Euclidean radius $c$ in the $+Y$ direction. Up to normal time $t_0 R_c$ its outgoing retarded label $a=-u$ decreases from the initial $c\Psi_0(c)^{8/7}$ to
$$
                         a=R_c(1-t_0+o(1)).                         \tag{3}
$$
This follows either by smoothness at the center for a fixed short time or directly by the local flat limit of the regular spherical data scaled by $R_c$. To check the null normalization, the initial Einstein area radius equals $R_c(1+O(c^2))$ there and $u=-r$ initially. In the scaled regular chart outgoing characteristics have radial speed tending to one on the required compact segment, so their initial feet in radius units $R_c$ approach $1-T$ uniformly for $0\le T\le t_0$. The normal remains at positive radius in direction $+Y$.

For large $L$ the right side of (3) is positive and much larger than $1/L$. With $e=2/L$ the [bent light-front estimate](bent-light.md#3-a-bent-cylinder-that-stays-out-of-causal-contact) applies to the outgoing line from every event on this normal segment, including the last one. In fact the initial disagreement has $|z|/L\le3$, $r/L\le2$ and either $r/L\le1/L$ or $\cos\phi\le-1/2$. It is therefore disjoint from **all** causal feet of these rays. There is room for an open buffer. This establishes the spherical identification of the complete normal segment in the physical development, without first assuming the physical receiver stays close to a ray for unbounded time.

The initial point of this normal is exactly $s=1,q=0,\phi=0$ in the annular construction. The two Einstein metrics and their normal geodesics agree on the common development by Cauchy uniqueness. Hence the final event on the spherical segment is the very receiver used in §2, including its prescribed proper time. Its radial null signal escapes with infinite affine length and internal sizes tending to the asymptotic ones by [the spherical exterior argument](spin-escape.md#2-the-exterior-triangle). As in that argument the restricted solutions can be joined to a Cauchy neighborhood of the remaining compact data by retaining a buffer on the initial slice. Here the spherical and annular solutions in their overlapping local domains use the same initial metric, scalar data and vanishing field strength. One can also work first with just the spherical domain, and then extend the solution on the remaining part of the annular domain by local uniqueness on successive time slabs. The full time range of the annular experiment is finite for each pair.

## 4. Combining the domains of dependence

Here are details about using the spherical and annular comparisons in one spacetime. We work with the metric and field strength, keeping the holonomy separately on the region of zero curvature. The smooth local Einstein theory used here has the usual matter extension. In wave coordinates, take first-order variables for the metric and its first derivatives. Evolve the spatial restrictions of the four-form and its Hodge dual by the spatial evolution parts of $dG=0$ and $d{*G}=c_1 G\wedge G$ with the fixed supergravity coefficient $c_1$. Their principal system is the Maxwell one for forms, symmetric hyperbolic with energy the sum of the electric and magnetic squared norms in the normal frame. In that frame the spatial principal operations are wedge by the spatial symbol and its adjoint contraction between electric and magnetic components, with the shift adding scalar transport. Metric derivatives and the Chern–Simons term are lower order in this first-order system. Taking the exterior derivative propagates the form constraints. Stress conservation follows as usual, with the putative extra force proportional to $(\iota_v G)\wedge G\wedge G=0$ by contracting the identically zero twelve-form. The wave-gauge constraints therefore propagate by the contracted Bianchi identity. This gives local existence, geometric uniqueness by wave coordinates, and finite propagation as used above.

For the domain argument one may quotient the spectator by a period and lift at the end. In either comparison choose a slightly smaller smooth open set $U_0$ on the initial slice with a collar on both sides of its compact boundary in the agreement region. For the spherical one excise a slightly larger compact neighborhood of the initial disagreement and of the origin. The estimates (1) of [the light-front proof](bent-light.md) and (3) above leave a strict buffer for the entire ray at each large finite $L$. For the annular one use the compact set of feet with a buffer. Work in the respective regular comparison development, keeping $D(U_0)$ with its initial surface $U_0$. The spherical exterior triangles used here already give a development of the region outside a sufficiently small initial sphere, in both time directions. No condition at the missing center is required.

Each such restricted development embeds in a development with the **full** initial slice. To see this, add a short Cauchy neighborhood of the remaining data extending a little inside $U_0$. On a wider two-sided collar of $\partial U_0$ the two short developments are identified by local uniqueness in normal coordinates. Choose the added piece to stop on the inside at a fixed positive collar distance and its time extent small enough that this inside edge, with a buffer, lies in $D(U_0)$. On the outside edge of the wider collar, $D(U_0)$ is absent at such short times, as the normal goes back to a point outside $U_0$. Glue on the full overlap in the common chart. The buffers ensure Hausdorffness since any putative two limits on opposite sides of this join would both lie in the wider chart and there coincide. The initial slice is Cauchy. For instance a past causal curve in the future part of $D(U_0)$ stays in that domain down to the initial slice. A curve starting in the added future piece reaches the slice there or enters that domain. The past side is identical with times reversed. Short neighborhoods on the asymptotic part can be chosen uniformly at fixed $L$ by the smooth product asymptotics.

Now apply [Sbierski, §2 and Theorem 2.7](https://arxiv.org/pdf/1309.7591v3#page=11) to the two developments of the same data. The common-extension proof applies with matter admitting local existence and uniqueness, as specified there. The embeddings agree on the shared initial points and therefore on the identified normal segment by uniqueness of the geodesic equation. Lifting the spectator quotient preserves the horizontal light ray and the flights, all at fixed spectator coordinate. This also explains why a later endpoint of the spherical ray does not require a long-time solution on the whole initial manifold.

## 5. Interpretation

[The algebraic checks](checks/bent_light.py) verify the chord and light-front identities. The measured winding, phase and escape are exact in the stated classical model at sufficiently large finite length. The limiting arguments prove persistence of the required strict inequalities. Both source and receiver lie at a distance of order $cL$ from the replacement in the initial coordinates and the elapsed physical time is also of that order.

A final coincident readout removes the need to compare two causally separated detector records. It does not establish coherence, the absence of extra quantum phases, or that this configuration belongs to a quantum sector of confined monopoles. In particular the common kernel calculation alone cannot distinguish a true confining object from a transient field carrying the same angular term. The first family's compact unit period is additional topology. The operational significance of that period requires a separate test.
