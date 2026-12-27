# W17 · A widening source with the full differential Wilson class

27 December 2026 · [Support and linear bound](W17-ENDPOINT-SUPPORT.md) · [Earlier open return](W17-WALL-CAP.md) · [Audit](W17-CHANGE-AUDIT.md)

**Result.** There is a pair of genuine opposite exterior Dirac bundles in the ten-dimensional gauge description with the RR mixed class on closed links. We construct a smooth **prescribed compensating differential source** between the excised ends. It has unit relative periods on the two exit disks with opposite orientations, satisfies the differential Bianchi matching, and can have uniformly bounded quadratic cost as the separation grows. The projected charge remains quantized. Its angular width can still tend to zero far from both ends.

This gives a counterexample to deducing a linear lower bound from those data and positive quadratic costs alone. The source is allowed to spread as a differential form. A physical wrapped brane has additional energy, can be constrained to an integral geometric current, and must supply its own worldvolume theory. The construction is not a counterexample to the confined-monopole conjecture.

## 1. The vacuum-subtracted differential class

Use the [RR notation](W17-CHANGE-OF-LIFT.md) with $Y=T_1\times T_2$ on the cover. Let $M_L$ be external $\mathbb R^3$ minus the interiors of two fixed balls of radius $r_c$ centred at $t=0,L$ on an axis, $L>4r_c$. Keep the caps excised. The two ordinary Dirac fields give a unitary line with normalized curvature $F_D$ and Chern numbers $+1,-1$ on the two linking spheres with outward orientations from their centres. Call its degree-two differential character $\check u_D$. The norm of $F_D$ in $L^2(M_L)$ is uniformly bounded by the two single-centre norms outside the balls. Embed by $m$ in the first wall and keep the flat internal torus connection. Its exterior gauge curvature is $2\pi m F_D$ in Hermitian units. In particular the relative real four-form $Q$ of this gauge field vanishes since $F_D$ is purely external.

Let $\check v_0$ be the flat equivariant degree-two character associated with $\chi_m$. Its characteristic class is $\beta\chi_m$, with the sign of the flat character chosen accordingly. For this calculation use the differential Borel theory and the standard product convention
$\iota(a)\check x=\iota(a\wedge R(\check x))$,
where $R$ denotes curvature and $\iota$ a topologically trivial differential character. See [Redden, Proposition 2.5 and §5](https://arxiv.org/abs/1602.06921) and [Bär and Becker](https://arxiv.org/abs/1303.6457). Use integral curvature units throughout.

In this prescription the change in the basic differential gauge class is

$$
 \Delta\check a=\check u_D\,\check v_0 .
 \tag{1}
$$

Indeed the integral quadratic polynomial on the maximal torus is the lattice half-norm. Its differential refinement restricts to the same polynomial in differential first Chern classes, by multiplicativity and uniqueness on the universal torus with connection. In an integral basis the polynomial has integral coefficients by evenness. Expansion gives (1) plus $\|m\|^2\check u_D^2/2$. The latter term vanishes **before pullback** since $\check H^4(M_L)=0$ by dimension and $H^3(M_L;\mathbb R/\mathbb Z)=0$. The internal contribution was subtracted. No extra microscopic flat shift is included. On either link the characteristic class in (1) is $\pm\eta\smile\beta\chi_m$, where $\int_{S^2}\eta=1$. This differs from the globally trivial open gauge bundle in the [return construction](W17-WALL-CAP.md).

## 2. Two curvature representatives

First choose a smooth nonnegative unit-integral two-form on the external normal disk with compact support in its interior. Dilate it to a width $l(t)$ and include its mixed components by defining on $0<t<L$

$$
 \alpha=\left(\frac{z}{l(t)}\right)^*(f(x,y)\,dx\wedge dy),
 \qquad \operatorname{supp} f\subset\{|(x,y)|<1\},\qquad \int f=1 .
 \tag{2}
$$

Here $z$ is the external two-vector. Take a small fixed $l_0<r_c/10$ near the two caps and extend by zero beyond the ends. Near either cutting plane its support is inside the deleted ball, so the extension is smooth on $M_L$. The form is closed as a pullback, carries one unit through each transverse plane between the balls and gives the same two Chern numbers as $F_D$, with the sign fixed by orientation. In integral cohomology the two periods determine the class, since $M_L$ retracts up to homotopy to two two-spheres joined at a point. Choose a line with connection $\check u$ representing this Thom flux, trivialized flat outside the tube. It can be constructed on a disk with a potential whose angular coefficient rises from zero to one in integral holonomy units, and a unit transition to the zero exterior frame. Use a radial $f$ for that formula and pull the connection back as in (2). The difference $\check u_D-\check u$ is topologically trivial.

Second, keep the same underlying equivariant line as $\check v_0$ on $T_1$. By the [divisor construction](papers/heterotic-fivebranes.tex) it has a section of degrees $+1,-1$ at $f_+,f_-$. Choose a new invariant connection flat in the normalized section frame off small fixed disks there. In the original disk frames its angular coefficients can interpolate smoothly from zero to the two signed windings. Denote the resulting differential character by $\check v$ and the normalized curvature by $\sigma$. Its two disk integrals are $+1,-1$ and can be taken of definite sign on each disk. Both connections live on the same equivariant bundle, so for a smooth invariant real one-form $\beta$,

$$
 \check v-\check v_0=\iota(\beta),\qquad d\beta=\sigma.
$$

The one-form records the original flat holonomies. Merely choosing any de Rham primitive of $\sigma$ without matching the connections would skip that check. Pull all data to the product.

## 3. Exact matching and the cost

Prescribe the degree-four source and the normalized three-form by

$$
 \boxed{\quad \check J=\check u\,\check v,\qquad
 J=R(\check J)=\alpha\wedge\sigma,\qquad H=-\alpha\wedge\beta .\quad}
$$

Then

$$
 \Delta\check a-\check J
 =(\check u_D-\check u)\check v_0-\check u\,\iota(\beta)
 =\iota(H),\qquad dH=Q-J=-J .
 \tag{3}
$$

The first product vanishes because $\check v_0$ is flat and the first factor topologically trivial. This is equality in the specified differential-character group, including the torsion component. It is a condition for a heterotic trivialization with this three-form. It does not specify the quantum state of that trivialization.

The product source has a relative integral lift supported in the product tubes by the two line trivializations, or equivalently by the product of their relative Thom classes. On an external disk times either internal disk its integral is the requisite signed unit. On the complement $dH=Q$. In the relative pair convention of [the support theorem](W17-ENDPOINT-SUPPORT.md), $(Q,H)$ there is cohomologous to $(J,0)$ since the difference is the relative differential of the globally defined $H$. This proves the integer-period test for the measured exit. In particular no continuous rescaling of the periods is being used.

Take $l(t)$ comparable to $(1+\min(t,L-t))^\gamma$ away from fixed cap collars, with
$1/2<\gamma<1$,
$|l'|/l\le C/(1+\min(t,L-t))$, and smooth the midpoint on a scale comparable to $L$. The proportionality constant can be taken small. From (2),

$$
 \int_{\mathbb R^2_z}|\alpha|^2\,d^2z
 =l^{-2}\int_{\mathbb R^2} f^2
   +(l'/l)^2\int_{\mathbb R^2}|x|^2 f(x)^2\,d^2x .
 \tag{4}
$$

Here $x$ denotes the two-vector and the formula applies to a full transverse slice, with an upper bound on partially excised slices. The two terms follow by expanding the two differentials in the pullback. There is no term with two $dt$ factors. Both terms have uniformly bounded integrals in $t$. In the product metric the squared norms of $H$ and $J$ factor into this same integral times fixed internal squared norms of $\beta$ and $\sigma$ with spectator volumes. Therefore for fixed positive coefficients,

$$
 \sup_{L>4r_c}
 \left(c_1\|F_D\|_2^2+c_2\|H\|_2^2+c_3\|J\|_2^2\right)<\infty .
 \tag{5}
$$

Take the same cap profile for the bounded range of separations, modifying the middle smoothly as needed. The quadratic bound includes the current density even through the exit regions. The supports grow in two external coordinates and remain narrow internally. The widths are unbounded in physical distance as $L$ increases, violating the uniform tube hypothesis of the linear lower bound. Their angular aperture on distant links shrinks. Keeping only an angular localization condition cannot restore that lower bound.

### What a tension term changes

The same current has first-power norm bounded below by
$2B_0(L-2r_c)$
in quotient units, where $B_0=\operatorname{area}(T_2)/3$. Indeed $\int_{T_1}|\sigma|=2$, and $\int_{\mathbb R^2_z}|\alpha|\ge1$ on each complete transverse slice. In the product metric the internal and external degrees are disjoint. The reverse order bound follows from (2) and bounded $l'$. Thus an action with a positive linear price on this source has linear growth despite (5).

There is also a width-independent conditional bound for a **geometric** source. Suppose it is an oriented integral three-chain on the spatial product modulo $G$ outside the two endpoint balls, closed relative to the ends. Assume on the free locus that it represents the dual of the compensating class, with no other carriers or boundaries there, and has the regular slicing properties of [the area theorem](W17-AREA.md). On almost every linking sphere about either end, the slice projects to $\pm[D_+-D_-]$ by the same pushforward and free-locus duality used in [§3 of the support theorem](W17-ENDPOINT-SUPPORT.md). Equivalently intersect the dual current with a regular level of distance, then integrate the restricted class over the external two-sphere. Coarea on the two disjoint shells gives

$$
 \operatorname{mass}(\text{source})\ge A_{\min}(L_1/L_2)(L-2r_c).
 \tag{6}
$$

Here $A_{\min}$ denotes the explicit lower bound there. The product of the two opposite fibres with the straight segment outside the caps attains this mass bound when $L_1/L_2\ge4/3$. This is a statement about mass. A physical energy comparison additionally requires a lower bound by a positive multiple of that mass, including control of interactions and backreaction.

**Limit of the counterexample.** A smooth differential source with an integral characteristic class is more general than an integral rectifiable brane current. We have allowed the former as prescribed data and have neither derived a microscopic realization nor shown that its cost is quadratic. The second $E_8$ has not been assigned an arbitrary Wilson line. Nothing in (3) implies an independent reservoir of such compensators in the RR vacuum. The [singular cap calculation](W17-CAPPED-EXIT.md) gives a filling with a prescribed compensator and a different large-field cost. A quadratic charge-density cost diverges at those caps. A physical filling is still required. The distinction between (5) and (6) isolates a dynamical issue that persists even after exact differential charge matching.

AI-generated research note. Internal checks only.
