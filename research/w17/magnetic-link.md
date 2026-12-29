# Quantized magnetic flux at a second boundary

**29 December 2026.** The [disk control](bent-control.md) can reproduce an escaping signal without any absolute four-form period. Here we change the geometry at the magnetic end. There is a quantized quantity on the **full** measuring link that a globally exact pulse cannot reproduce or change. An exterior flux alone can still be shifted by such a pulse.

We first give the two examples for the simply connected Gross–Popescu cover $X$. Use the same notation for free degrees $(m,n)$ against $H,A$. Let $p>0$ be the magnetic multiplicity and $b\ge1$ an arbitrary integer. Write $h$ for the indicated integral Kähler class on an auxiliary six-manifold $Y$.

| $Y$ | $h$ | Exterior two-class $\beta$ | Reading on $(m,n)$ |
|---|---|---|---|
| Smooth quintic in $\mathbb P^4$ | Hyperplane | $25p H/32$ | $25p m/32$ |
| $T^2\times T^2\times T^2$ | Sum of unit area classes | $p A/b$ | $p n/b$ |

For odd $p$ the first row detects all vertical charges outside $32\mathbb Z$. For the second row $p=1$ and all $b$ detect every nonzero horizontal degree. At this stage these are data of fillings. The issue of using one asymptotic metric for unbounded denominators is separate.

## 1. The invariant and the distinction from a capped end

Use a spin cobordism $E^9$ from $K=Y\times S^2$ to $N=(D^2\times X)\cup P$, with $P$ the new core, joined on $S^1\times X$. Equivalently it is a relative trace from $(D^2\times X)\sqcup K$ to $P$. The boundary orientations in the first description are $N-K$, with the measuring disk oriented positively. Both the trace and core are simply connected, $P\to E$ is two-connected and the spin class admits an integral half. Use an ordinary four-form curvature $G$ with integral periods, $dG=0$, $G^2=0$, and with
$$
      G|_P=0,\qquad G|_{D^2\times X}=b_\beta\wedge\Omega,\qquad
      G|_K=p\,b_h\wedge\omega_2 .                                   \tag{1}
$$
Here $b$ with a subscript denotes a closed representative, the disk form $\Omega$ is supported in the interior with integral one, and $\omega_2$ is the unit-integral round area form. The ordinary flat difference $\chi$ on $X$ is arbitrary and fixed.

If a closed four-form $e$ on $E$ restricts to $e_X$ pulled back on the disk and $e_Y$ pulled back on $K$, then
$$
           \int_N e\wedge G=p\int_Y e_Y\wedge b_h .                   \tag{2}
$$
This ordinary Stokes identity remains true when the field varies, provided the class on $K$ is unchanged. The left side is unchanged under any exact addition on the full link. When $G|_P$ is allowed to vary, the disk contributes the right side **minus** $\int_P e\wedge G$. This correction explains the [annular shift](bent-control.md#6-what-can-change-at-fixed-compact-period).

For the first row take $e=p_1/4$ with an integral division as below. On the quintic $c(TY)=(1+h)^5/(1+5h)$, so $p_1/4=-5h^2$ and $\int_Y e_Y h=-25$. On $X$ the [intersection numbers](flat-meridian.md#5-the-grosspopescu-cover) give $e_X$ dual to $-32$ times the vertical unit. Thus the full-link invariant is $-25p$. It is intrinsic to the tangent bundle and the field. It cannot occur on a smooth compact source-free filling of $N$ alone, by Stokes. For the second row use an extra integral four-class with $e_X$ dual to $b$ times the horizontal unit and $e_Y$ dual to the first two-torus. The invariant is $p$. This computation uses an auxiliary class. Section 4 shows that the resulting fraction is independent of that choice.

## 2. A labeled spin bordism including the four-classes

Here are details that also allow higher free rank. In addition to the integral line label $L$ and flat difference, we may label the bordism by finitely many maps to $S^4$. A map represents the pullback of the integral generator. For each four-label $E_i$ we need its reduced bordism class as an $S^4$ map to vanish, and to match the number
$$
                              \int L E_i                              \tag{3}
$$
between the two sides. These suffice for all additional conditions. Indeed, by the stable product splitting, the summand for $S^4$ alone is $\Omega_2^{\rm Spin}$. Its geometric representative is the spin inverse image of a regular value. The mixed summand with $\mathbb{CP}^\infty$ in dimension six comes from the bottom $S^6$ and is detected by (3). The smash with $K(\mathbb R/\mathbb Z,3)$ has bottom dimension seven, and two four-labels start in dimension eight. For the terms without four-labels use [the single-line spin bordism calculation](flat-meridian.md#2-spin-bordism-with-the-flat-background-retained).

On simply connected $X$ each required dual curve can be represented by an embedded two-sphere by Hurewicz and general position. Its oriented normal four-plane bundle is trivial because it is spin over $S^2$. Use collapse of a framed tubular neighborhood to $S^4$. The induced spin sphere bounds. On $Y=T^6$ represent the desired label by the first coordinate two-torus in the same way. Its normal bundle is trivial. Choose the framing so that the induced spin structure on this torus bounds. This can be done even for periodic ambient spin structure, by twisting a normal two-plane through one turn along a chosen coordinate circle to change the induced spin structure on that circle. The obstruction to lifting that turn to a closed spin loop is precisely the nontrivial element of $\pi_1 SO(4)$. The other four-labels on $Y$ may be constant.

In both rows we use a connected spin seven-dimensional bordism $V$ with boundary
$$
              (X,L,\chi)-(X_0,0,\chi)-(Y,L_Y,0)
                       -\sum_\alpha \varepsilon_\alpha(S_\alpha,L_\alpha,0).
$$
Here $X_0$ is a copy of $X$, the sphere products are $S_\alpha=(S^2)^3$ and all omitted four-labels on $X_0,S_\alpha$ are constant. Interior circle surgeries make $V$ simply connected since the label targets are simply connected.

For the **quintic** take $L=25H$, $L_Y=32h$ and coefficient $p/32$. The $p_1/4$ pairings with the labels are both $-800$. The cubic difference is
$$
               16\cdot25^3-5\cdot32^3=86160=6\cdot14360 .
$$
Use one sphere product with label $x+y+14360z$, where $x,y,z$ denote its unit classes. For an exact integral relation, also mark the class dual to 32 copies of the chosen vertical unit and $5h^2$ on $Y$. The numbers (3) both equal 800. This additional label can be represented by a framed sphere on $Y$ since the quintic is simply connected by weak Lefschetz. To record zero horizontal reading take a further four-label dual to the unit horizontal degree on $X$, zero on $Y$. For that pair (3) vanishes.

For the **torus** take $L=A$, $L_Y=bh$ and coefficient $p/b$. Both $p_1/4$ numbers are zero. The cubic difference is $-6b^3$. Use a negatively oriented sphere product with label $b(x+y+z)$. The extra label of §1 gives $b$ on both sides in (3). The $p_1/4$ class itself records the vanishing vertical reading. These verifications suffice since the cubic and the $p_1/4$ pairing determine the twisted spin Dirac index, and the flat difference is handled by the copy $X_0$.

## 3. Making the nine-manifold

Multiply $V$ by the measuring disk. Use the curvature $t\,b_L\wedge\Omega$ where $t$ is the displayed coefficient and $b_L$ an extended line form with prescribed boundary representatives. As in [the mixed trace](mixed-trace.md), use the ordinary character of $t\,b_L\wedge\eta$, $d\eta=\Omega$, plus the extended flat difference. Attach the sphere blocks of that construction, carving two proper disks in each to remove the two extra boundary generators. These operations preserve the four-labels, which are constant on the sphere attachings.

Join the single $Y$ face to one disk patch of $Y\times S^2\times[0,1]$. At the attaching end the curvature is $p\,b_h$ times the transported disk form extended by zero on $S^2$. Keep the opposite boundary $K$, with the round form in (1). On the cylinder use $p\,b_h$ times a closed two-form interpolating between those unit forms, product near the ends. Such a form is obtained by adding the differential of a cutoff times a primitive of their difference. Its square is zero on the three-dimensional factor, including in the interpolation. The character on this piece can be taken as the product of the line characters with the indicated coefficient. On the disk overlap its difference from the one on $V\times D^2$ is flat and is zero on $Y$ at a fixed point in the disk. That restriction detects the whole flat difference, including when $H^3(Y)\ne0$. Thus it glues. The same single overlap permits the integral spin division to glue, since $H^3(Y\times S^2)\to H^3(Y\times D^2)$ is onto. Use the same extension pulled from $Y$ for any extra label.

Both the trace and the core are simply connected. In the trace the inclusion of the disk patch on the cylinder side induces an isomorphism on $\pi_1$, and on the outgoing core $Y$ times the complementary disk adds no generator to the old core. The meridian circle in $V\times S^1$ dies on the zero-label copy. The sphere-block carvings take care of the remaining loops, and there is only one $Y$ patch so no graph generators occur. In $H_2$ the $Y$ cylinder adds at most the class of the new two-sphere. Indeed the overlap already maps onto $H_2(Y)$ and injects into $H_1$ on the cylinder side. The new generator is represented on the core as follows. Take the complementary disk at a point of $Y$, follow a path in $V$ times the meridian from that point to $X_0$, and cap by its disk there. In the trace the path times the whole disk exhibits this surface as homologous to the sphere, up to orientation. Old generators have the [earlier core representatives](mixed-trace.md#3-removing-the-extra-loops-in-the-core). This proves two-connectivity by Hurewicz.

We may therefore use the positive scalar curvature surgery trace relative to a fixed side, with the additional incoming component $K$ carrying the round two-sphere times a Ricci-flat $Y$. The required handles have index at most six in dimension nine. A one-handle can connect the two incoming components. The handle cancellation uses the outgoing inclusion on the changing part as in [the relative disk argument](spin-cylinder.md#3-an-exact-product-near-the-surgery). Along the long outgoing arm $G$ is flat throughout $P$. The inner magnetic flux now leaves through $K$.

## 4. No arbitrary choice in the resulting fraction

In these examples the auxiliary four-label is a convenient way to prove an intrinsic torsion relation. Let $Q$ be an integral two-cycle representing the specified free degree, choosing a fixed integral lift. Write $T_Q=S^1\times Q$ on the rim, oriented as the boundary of $D^2\times Q$. If an integral four-class on $P$ restricts to the pullback of the Poincaré dual of $bQ$, then
$$
                            b[T_Q]=0\quad\text{in }H_3(P;\mathbb Z)
$$
by taking the boundary of its Poincaré–Lefschetz dual. This holds for the horizontal row with the indicated integral lift. In the vertical case the extra label in §2 gives the relation with 32 for the chosen lift, avoiding any integral torsion ambiguity in the characteristic class.

More generally, whenever $T_Q$ is torsion of order dividing $s$ in $P$, choose a four-chain $C$ there with $\partial C=-s T_Q$. Suppose the real cohomology class of $G$ restricts to zero on $P$, as here. Define
$$
              \mathfrak f(Q)=\frac1s
                       \int_{s(D^2\times Q)+C}G .                    \tag{4}
$$
This uses a closed integral cycle in the full link. Changing $C$ adds a cycle supported in $P$, which pairs to zero. Passing to common multiples proves independence of $s$. Replacing $Q$ by a homologous cycle has the same property by the product chain formula. A torsion change of lift gives zero, by taking a multiple. The value is additive, lies in $s^{-1}\mathbb Z$ and depends only on the full real field class and the measured product decomposition. It needs **no preferred four-label**. For the original flat-core data (4) is exactly the real disk reading. Under a smooth closed-field evolution with links transported in a product, both the absolute class and its vanishing restriction persist, hence so does (4), even when an instantaneous disk measurement differs.

In the horizontal example at $p=1$ the meridian of the chosen horizontal unit has order **exactly** $b$ in $P$. It is killed by $b$, and the character of the flat core takes value $1/b$ on it. In the first row the corresponding vertical order is exactly 32 at odd $p$, by the same two bounds. The fraction is intrinsic to the full measured link, a stronger statement than the existence of a particular extension. Interpreting it as the physical long-distance magnetic charge still requires an argument relating full-link data and exterior flux.

## 5. General free lattices

The same construction on any simply connected closed spin six-manifold produces fractions with common integral kernel $\mathbb Z\kappa_X$ on free homology, where $\kappa_X$ is dual to $p_1/4$. Here each row may use its own topology. If $\kappa_X\ne0$, take a basis with $\kappa_X=dQ_1$, $d>0$, and dual lines $L_i$. To test direction 1 take a Calabi–Yau threefold $Y$ with hyperplane class $h$ and $j=\int_Y hp_1/4$. Use $L=jL_1$, $L_Y=dh$ and coefficient $1/d$. The characteristic pairings agree. The cubic difference is divisible by six by the spin Dirac index. A signed sphere product with label $x+y+kz$ absorbs any difference $6k$. Mark $dQ_1$ on $X$ and $p_1/4$ on $Y$ by an extra four-label. The corresponding mixed numbers are both $dj$. Mark all other unit classes on $X$ with four-labels and zero on $Y$, so their meridians die. Both auxiliary complete intersections below are simply connected by weak Lefschetz. One may use both the quintic and the smooth complete intersection of degrees $(2,4)$ in $\mathbb P^5$. For the latter $c(TY)=(1+h)^6/((1+2h)(1+4h))$, $c_2=7h^2$, $\int h^3=8$, and $j=-28$. Since 25 and 28 are coprime the two readings impose exactly $d$-divisibility in direction 1.

For any direction $i$ orthogonal to $\kappa_X$ in the sense $L_i(\kappa_X)=0$, use the torus row with $L=L_i$, $L_Y=bh$ and coefficient $1/b$. The cubic correction is again a multiple of six. Mark $bQ_i$ and the remaining units on $X$ with the corresponding four-labels, using zero on $Y$ except for the label of $bQ_i$. When $\kappa_X=0$ this applies to every direction. The numbers (3) match. Varying $b$ excludes every nonzero coefficient in these directions. The divisions on the cores and the flat meridian condition give the reverse inclusion by [the spin obstruction](flat-meridian.md#1-necessity-and-the-role-of-the-division).

The [arithmetic checks](checks/magnetic_link.py) cover the two complete intersections, sphere corrections, torus labels and denominator tests. The [magnetic throat](magnetic-throat.md) supplies the gravitational data at $K$. This construction does not assert that arbitrary changes of interior topology label dynamical sectors in a given quantum vacuum.
