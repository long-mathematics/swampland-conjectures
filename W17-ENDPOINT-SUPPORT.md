# W17 · What must leave a magnetic endpoint?

27 December 2026 · [Lift change](W17-CHANGE-OF-LIFT.md) · [Geometric bound](W17-AREA.md) · [Open return flux](W17-WALL-CAP.md) · [Audit](W17-CHANGE-AUDIT.md)

**Result.** In the RR product geometry with a real Bianchi trivialization, gauge defects of codimension at least five cannot by themselves end the Wilson charge. This includes the six wall point defects swept out along a ray. If an integral class extends through the interior and the exit set has dimension at most two on the linking space, the exit supports a weighted integral surface projecting to the wrapped fibre-difference class. This derives a wrapped-support requirement from the endpoint test. It does not postulate a fivebrane at the start.

The key distinction is between real and integral cohomology. On the linking sphere the obstruction is torsion, invisible to real forms. In the presence of a cap with sufficiently small singular set, a failure to extend it would have to be visible in **real** local cohomology. The real Bianchi equation then forbids that failure.

## 1. Data and boundary condition

Take the covering spaces and the group action of [Paper II](papers/heterotic-fivebranes.tex),

$$
 Y=T_1\times T_2,\quad G=\mathbb Z/3,\quad X=Y/G,\quad
 W=D^3\times Y,\quad B=\partial W=S^2\times Y .
$$

The compact group here is finite and rotates the internal coordinates with weights $(1,-1)$. It acts trivially on the external ball. Use integral Borel cohomology unless stated otherwise. All dimensions and codimensions of sets refer to the ordinary cover. Work with finite equivariantly triangulated subpolyhedra, or equivalent tame pairs admitting compatible regular neighbourhoods. Let $Z\subset W$ be a closed invariant excision set, $T=Z\cap B$, and write $U=W\setminus Z$. The remaining worldvolume coordinates are spectators.

Let $a\in H_G^4(U;\mathbb Z)$ be the **total** vacuum-subtracted integral Bianchi class under test, including the relevant wall and gravitational contributions. Assume

1. Its realification extends from $W$. In particular it may vanish on $U$, as happens for a real primitive of its normalized de Rham representative on $U$. A fixed background pulled back from $Y$ is harmless.
2. On $B\setminus T$ it agrees with the restriction of
   $a_B=a_{\mathrm{int}}+\eta\smile\beta\chi_m$,
   where $a_{\mathrm{int}}$ comes from $Y$, $\eta$ is the positive integral class of $S^2$, and $\beta\chi_m$ is the nontrivial Wilson class of [the clutching calculation](W17-CHANGE-OF-LIFT.md). Its restrictions at the nine sites are $i y$ in the notation of that calculation.

The second condition states what a monopole exterior means in this test. It requires the **residual mixed class** after including all contributions carried on the linking space. A return channel may change these data. For a covering sphere carrying a through-going external cone there is also a different external group action and a different linking class, as in [the cone junction note](W17-CORES.md).

## 2. Endpoint extension theorem

Let $\delta$ be the connecting map for $(W,U)$. The class $\delta a$ lies in the torsion of $H_G^5(W,U;\mathbb Z)$ by the real condition. Hence the following suffice for $a$ to extend integrally over $W$.

* The group $H_G^5(W,U;\mathbb Z)$ is torsion-free.
* In particular, $\dim Z\le2$ suffices.
* Alternatively, a disjoint union of smooth invariant cooriented codimension-four submanifolds meeting the boundary neatly suffices. One can include orbits of components with compatible coorientations.

**Proof.** These pairs have finite type in each degree. Realification detects the quotient by torsion. The first assertion follows immediately by the pair sequence. For the second, ordinary duality with supports gives

$$
 H^j(W,U;\mathbb Z)=H_{7-j}(Z,T;\mathbb Z).
 \tag{1}
$$

Indeed excise outside a regular neighbourhood of $Z$, use the frontier as the relative part of the cohomology pair, and apply Poincaré–Lefschetz duality with the part on $\partial W$ as the relative part of the homology pair. Retraction gives (1). See [Hatcher, §3.3](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf) for duality with divided boundary. For dimension at most two, the groups vanish below degree five and the degree-five group is free since the top relative homology is a subgroup of the relative simplicial two-chains. The relative Borel spectral sequence has entries $H^p(G;H^q(W,U;\mathbb Z))$. In total degree five it reduces to

$$
 H_G^5(W,U;\mathbb Z)=H_2(Z,T;\mathbb Z)^G .
$$

There is no incoming differential to column zero and all outgoing targets vanish. This proves the claim. For the third case equivariant Thom gives $H_G^1(Z;\mathbb Z)$, torsion-free by the universal coefficient theorem. These arguments do not assume torsion-freeness for an arbitrary branching three-complex.

**No endpoint from point defects alone.** If $a$ extends and $\dim T\le1$, condition 2 is impossible. In fact $H_G^4(B,B\setminus T)=0$ by the same argument in dimension six. Restriction in degree four is injective. But every extension from $W$ has zero mixed summand under

$$
 H_G^4(B)=H_G^4(Y)\ \oplus\ \eta\,H_G^2(Y),
$$

while $a_B$ has nonzero mixed summand. This is a contradiction. In particular if $\dim Z\le2$ and $\dim T\le1$ no such $a$ exists. A finite set of wall singularities on each transverse section tracing curves up to an otherwise pointlike endpoint falls under this exclusion.

For smooth codimension-five holes there is a local interpretation. The obstruction is a collection of integer four-sphere periods on the generic transverse links. Such a period of a gauge second Chern form cannot be nonzero with finite $\int|F|^{5/2}$ near a regular piece of the hole. Indeed a nonzero period forces $\int_{S_b^4}|F|^2\ge c$, so Hölder gives $\int_{S_b^4}|F|^{5/2}\ge c'/b$. This is an alternative sufficient test for vanishing gauge residues, provided all terms in the obstruction are treated. The real Bianchi argument needs no curvature integrability assumption.

## 3. The necessary exit cycle

Suppose $a$ extends and $\dim T\le2$. The class $a_B$ minus the boundary restriction of an extension is supported on $T$. There is therefore a class

$$
 \xi\in H_G^4(B,B\setminus T;\mathbb Z)
       \simeq H_2(T;\mathbb Z)^G
 \tag{2}
$$

whose image is that difference. The identification again follows by duality and the lowest row of the relative spectral sequence. This is **an integral cycle with multiplicities**. Its projection, in the sense specified below, represents the class of $D_+-D_-$ in $X$, up to the overall orientation. In particular the pointlike change of lift cannot be the only carrier reaching the linking sphere under these hypotheses.

Here are details keeping track of the quotient. Let $F$ be the nine fixed points of $Y$, and $X^\circ=(Y\setminus F)/G$. Restrict the supported class to $S^2\times X^\circ$, where equivariant cohomology is ordinary cohomology. Under duality its locally finite two-cycle is obtained by descending the invariant chain in (2) on the free locus, counting **one** copy of each free orbit. This follows by testing in a small evenly covered ball. There is no division of a torsion homology class by three. Pieces entirely over $F$ do not contribute there.

Project the locally finite cycle properly to $X^\circ$ along the compact sphere. Under duality this is integration of the supported class's image over $S^2$. The internal part integrates to zero. The resulting ordinary degree-two class is $\beta\chi_m|_{X^\circ}$. Its dual locally finite class determines an absolute integral class because

$$
 H_2^{\mathrm{lf}}(X^\circ;\mathbb Z)
   =H_2(X,F;\mathbb Z)\simeq H_2(X;\mathbb Z),
$$

where $F$ also denotes its image. For the identifications use the compact triangulated pair and $H_1(F)=H_2(F)=0$. In geometric terms one can project the finite descended chain relative to the points. Its possible one-boundary supported on points represents zero and can be removed there with zero area.

The equivariant line of character $\chi_m$ has a transverse smooth section with oriented zero set the two opposite fibres, by the divisor construction in [Paper II](papers/heterotic-fivebranes.tex). Restriction to the free locus identifies its first Chern class with the dual of their difference. It follows that the projected class is exactly $[D_+-D_-]$. In particular it has the six nonzero link residues and has order three. The free-locus argument is essential. Forgetting equivariance on the cover would turn the fibre difference into zero.

**Area consequence.** Give $B/G$ the product metric and count the area of the free descended cycle with absolute integer multiplicities. Projection to $X$ is distance nonincreasing. For piecewise regular representatives under the slicing hypotheses of [the area theorem, §2](W17-AREA.md), that area is at least

$$
 2B_0
 \begin{cases}
 1-(1-3x/4)^2,&0<x<4/3,\\
 1,&x\ge4/3,
 \end{cases}
 \qquad x=L_1/L_2,\qquad B_0=L_2^2/(2\sqrt3).
 \tag{3}
$$

In the second range the bound is sharp at the level of the support class. Take the exit set to consist of the two fibres over one external point with their two signs. Their equivariant Thom difference maps to the mixed class by the same line construction. The mixed class thus restricts to zero on their complement, allowing the zero relative class in the interior after the internal background is removed. This last check is purely cohomological. It constructs no gauge dynamics on the cap.

The bound concerns the weighted cycle. It does not control the volume of an arbitrary thick region. An assumption assigning a positive price per unit of its mass would give a corresponding energy estimate. Such a price has not been derived from the microscopic theory. If the exit set is a disjoint union of embedded surfaces, the weighted cycle simply assigns an integer to each component orbit.

## 4. Linear energy growth from a measured exit of bounded width

There is a stronger conclusion if a relative Bianchi measurement is available. We give the full assumptions because the integral assumption, the width bound and the matter sector being measured all matter. This result also works on a single link independently of any extension through the ball.

At a linking radius $r$, let $B_r=S_r^2\times Y$. Suppose there are disjoint invariant or permuted smooth closed oriented surfaces $S_j$ upstairs, with compatible oriented normal disks embedded to radii $2R_j$, $0<R_j\le R_0$. Let $N$ be their open radius-$R_j$ tubes. Assume the normal coordinates on the cover compare the integral of the nonnegative energy below with the product of area on each surface and Euclidean normal-disk integrals from below by a uniform factor $c_g>0$, after restriction of the forms to the disks. Uniformly bounded metric distortion and inverse distortion in the tubes suffice. Use the standard product metric for the projection bound (3). Intersections with orbifold sites are allowed, with the calculation performed on the cover.

Require an **integral relative class**

$$
 \xi_r\in H^4_G(B_r,B_r\setminus N;\mathbb Z),
 \qquad \int_{S_r^2} \operatorname{image}(\xi_r)=\beta\chi_m .
 \tag{4}
$$

A trivialization on the exterior of an integral Bianchi class with the specified mixed term gives just such a relative class. Assume also that its realification is represented by the relative de Rham pair $(Q,H)$, with $dH=Q$ on the exterior and $Q$ a global smooth closed four-form on the link. This is an assumption on the **chosen** trivialization. A real primitive chosen freely need not represent that lattice element. In the basic gauge case $Q=\operatorname{tr}(F\wedge F)/(8\pi^2)$, in either sign convention, and $H$ is normalized in the same units. We require a nonnegative density controlling the absolute pullback of $Q$ on every normal disk. For a sum of gauge squares use the corresponding sum of norms. A gravitational term of uncontrolled sign or size, an unpriced delta source inside the disk or an energy with an unbounded negative subtraction is not covered by the following estimate.

Measure the link energy in these units by

$$
 E_r=\frac1{8\pi^2}\int_{B_r/G}|F|^2
       +\ell^2\int_{(B_r\setminus N)/G}|H|^2,\qquad \ell>0 .
$$

The norms use tangential restrictions. More generally take the first density to be the controlling one just specified. Put
$s_0=3\ell^2/(16\pi^2 R_0^2)$ and

$$
 c(s)=
 \begin{cases}
 s,&0<s\le1/2,\\
 1-1/(4s),&s\ge1/2 .
 \end{cases}
$$

Then, denoting the right side of (3) by $A_{\min}(x)$,

$$
 \boxed{\qquad E_r\ \ge\ c_g\,c(s_0)\, A_{\min}(x).\qquad}
 \tag{5}
$$

**Proof.** The equivariant Thom isomorphism assigns an integer $n_j$ to each component, constant on its orbit. Evaluating the realification on a normal disk of radius $b\in[R_j,2R_j]$ gives

$$
 n_j=\int_{D_b^4} Q-\int_{S_b^3}H .
$$

The formula uses ordinary covering disks and is valid almost everywhere on the surface. In particular it applies even when the absolute ambient class has no real period. Write $a$ for the first energy integrated over the full normal disk of radius $2R_j$. The elementary four-dimensional bound $|\operatorname{tr}(F\wedge F)|\le |F|^2dV_4$ implies $|\int_{S_b^3}H|\ge (|n_j|-a)_+$. For the product estimate use Euclidean normal components and let $c_g$ absorb metric comparisons for both terms. Cauchy–Schwarz on each sphere and integration across the annulus yield

$$
 \ell^2\int_{R_j<|y|<2R_j}|H|^2d^4y
 \ \ge\ \frac{\ell^2}{2\pi^2}\int_{R_j}^{2R_j}
          \frac{(|n_j|-a)_+^2}{b^3}\,db
 \ \ge\ s_0(|n_j|-a)_+^2 .
$$

For $k=|n_j|\ge1$, divide the sum of the two costs by $k$ and put $v=a/k$. Its lower bound is $v+s_0 k(1-v)_+^2\ge v+s_0(1-v)_+^2$. Minimizing for $v\ge0$ gives exactly $c(s_0)$. The zero multiplicity costs nothing in the estimate. Thus

$$
 E_r\ge \frac{c_g\,c(s_0)}{3}
             \sum_j |n_j|\operatorname{area}(S_j) .
$$

The division by three is the covering integration convention. The area of the free projection with multiplicities is bounded above by this weighted covering area divided by three, even if there are pieces lying entirely over fixed points. By (4) the argument in §3 identifies the projected class with the wrapped difference. Apply (3). This proves (5).

### From a link to a pair of endpoints

Let the separation be $L>2r_c$. Assume that the relative measurements and uniform constants above hold for almost every sphere of radius $r_c<r<L/2$ about **each** endpoint, with opposite magnetic characters and the stated slicing regularity. Use the positive seven-dimensional spatial energy per spectator volume controlling the integrals $E_r$ by radial coarea. In the flat product one simply discards components with a radial index. The two shells are disjoint. Thus

$$
 \boxed{\quad E_{\mathrm{pair}}(L)\ge
      c_g c(s_0) A_{\min}(x)(L-2r_c) .\quad}
 \tag{6}
$$

One can allow exceptional radii by subtracting their total length from $L-2r_c$. There is no assumption that the exit stays at a fixed angle or that it is a literal brane. The surfaces may change from link to link. In this version the relative class itself specifies the integer multiplicities, so no selection of an arbitrary real representative of a torsion class is involved.

The bound places the confinement question in a specific form. A uniformly inexpensive pair with the indicated kinetic comparison must lose the integral relative measurement, bounded width, controlled geometry or the regular slicing hypothesis on enough links. For example when $R_0$ grows, the coefficient can decay as $R_0^{-2}$, consistent with the [widening trial](W17-WALL-CAP.md). A relative class supported only in real cohomology without integral multiplicities could not imply (5). No assumption of a positive microscopic sheet tension has gone into (6). The assumptions do require the gauge density in the cores to be counted or controlled and the exterior trivialization to persist. They have not been established for the full RR quantum theory.

### A nonempty exterior problem and a matching order of growth

First consider the **exterior variational problem** just defined, with endpoint balls removed, the gauge action measured everywhere else and the three-form action measured outside the exit tubes. One can carry the absolute charge on the linking spheres entirely in the transition to a gauge core.

Place the endpoints at $t=0,L$ on the real axis of $\mathbb C_z\times\mathbb R_t$ and remove balls of fixed radius $r_c$. Choose $a\ll r_c$. Use the vacuum in the outer frame off the cylinder $|z|<a$, $0<t<L$. In a collar of its rim glue to an inner patch by the coroot loop $\exp(i m\theta)$, with sign set by the orientation. This is an actual bundle transition. In Hermitian units use $m\,d\theta$ in the inner frame at the rim and zero in the exterior parallel frame. The end disks are inside the removed balls, so there are no exposed terminal faces.

Fill the inner cylinder by a $t$-independent relative instanton pair in $(z,w)$, where $w$ denotes the first internal torus coordinate. Use the root map of [Paper II, §2](papers/heterotic-fivebranes.tex) with the internal section cut off before $|z|=a$ so it is exactly the coroot loop near that radius. Its two zeros have local models $(z,w)$ and $(z,\bar w)$ in parallel frames. Away from two small fixed normal four-balls take its pure gauge. In each ball insert a unit BPST connection of scale $\rho$, multiplying the angular Maurer–Cartan form by $b^2/(b^2+\rho^2)$ for normal radius $b$, then interpolating to one before the ball boundary. Use balls where the section has the indicated linear models. This is a smooth equivariant connection. The two normal integrals of $Q$ are exactly opposite units by the degrees of the angular maps and Chern–Simons transgression. Their gauge energies in the units of (5) each tend to one by the BPST integral and the vanishing tail and interpolation costs at fixed ball size.

Undoing the pure gauge by the root map on the complement of the smaller tubes gives the vacuum, since the map agrees with the specified transition near the rim. Thus $H=0$ works on that exterior. On each linking sphere the cylinder picks out just one pole disk. Its clutching is $m$ up to the sign at that end. Equivalently the relative Thom coefficients are the two signed normal integrals in the regular frame and their pushforward is the required mixed class by §3. This verifies (4), including its real measurement. There is no extra Dirac potential in the outer frame here. Using the same pure gauge on both sides of the rim in a single frame would erase the clutching.

For spheres with $r\ge r_c$, the small fixed transverse balls meet the sphere in disk tubes about the two fibres, with uniformly bounded distortion by $r_c\gg a$. Use $R_j$ large enough to contain the curvature support there and $2R_j$ within the normal charts. Constants and core scales can be fixed independently of $L$. The total measured energy satisfies

$$
 E_{\mathrm{pair}}(L)\le 2B_0(1+\varepsilon)L+O_{\varepsilon,r_c}(1)
$$

for any fixed $\varepsilon>0$ by first choosing the scale sufficiently small. Thus linear order is achievable in this restricted exterior problem.

For a second example with a genuine exterior Dirac field, take the [differential source construction](W17-DIFFERENTIAL-EXIT.md) with fixed small width throughout. Then the gauge class comes from the Dirac bundle alone and the relative periods come from $-\int H$. The normal tubes can contain the supports of the product sources with the same uniform metric comparisons. Its own formula (4) gives linear growth of the three-form cost. One must not add another copy of the clutching to that exterior.

**Important consistency check.** If the same $H$ extended regularly through every exit disk with $dH=Q$ everywhere, Stokes would force $n_j=0$ for every $j$. A nonzero relative measurement necessarily demands an additional term, a singularity, or a failure of that extension in the core. For instance a term in $dH$ of opposite signed integral to the instanton number can balance a disk. The gauge construction has not supplied its microscopic realization, its self-energy or a finite endpoint cap. The upper estimate applies only to the displayed measured terms.

## 5. Scope and possible failures

* If integral extension fails despite real extension, $\delta a$ is a nonzero torsion class. In the situation $\dim T\le1$ its order must be divisible by three. Otherwise multiplying by its order would give an extendible class still carrying the nonzero mixed term. This gives a necessary test for a proposed more complicated singular set.
* The smooth open trials with [a widening return region](W17-WALL-CAP.md) do not have the prescribed total linking class on the complement of a low-dimensional set. They do not contradict the theorem. A classical field that looks Dirac outside a tube of positive width need not satisfy condition 2 with a point exit.
* The proof is for the product cap and the specified integral characteristic class. Replacement of the internal geometry, different differential charge rules, an extra extended compensator, or a change of framing must be examined in the corresponding pair. The result does not assume a dynamical mechanism that keeps the linking condition fixed.

This extends the [smooth cap test](W17-INFLOW.md) to singular supports with a real Bianchi equation and relates the surviving obstruction to an area bound. It is a necessary condition on an endpoint in this charge sector. It supplies neither a stable string nor a no-go theorem for all confined monopoles.

AI-generated research note. Internal checks only.
