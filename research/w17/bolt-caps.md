# One asymptotic end, compact CHL cores and a long segment

**Classical result in six noncompact dimensions.** Take $p=5,7$, a smooth isometric symplectic K3 action of order $p$, a fixed periodic covering-circle radius $Y$, and the CHL identification combining that action with a shift by $1/p$. For each odd $J\ge3$ prime to $p$, and each fixed finite list of [integral Wilson shifts](bolt-shell.md#1-the-shell), the two-derivative bosonic equations admit smooth initial data with the following properties.

* The transverse geometry is simply connected with just one asymptotic end, the prescribed CHL vacuum. The two compact core regions have bounded size as the separation grows. The central stabilizer has order $J$.
* At fixed $J$ the KK orbit in the exterior stays bounded in size. The ADM mass per unit spectator area divided by separation tends to the conical tension $(1-1/J)/(4G_4)$ in reduced units. The extra ADM cost compared with the unmodified rotating data is bounded independently of separation.
* No compact weakly outer trapped surface crosses the middle on this initial slice. This includes arbitrary such surfaces after compactifying the parallel spectator directions for the test, or invariant surfaces per unit spectator area.
* A smooth development through the middle lasts at least a fixed positive multiple of the length in the local time of the construction. The classical abelian readings in [the specified convention](bolt-reading.md) have kernel $J\Gamma$ for the finite test list. Using all these slopes gives zero common kernel.

The results do **not** show that a distant observer can access the apparatus, that the resolutions occur as physical states of a given quantum vacuum, or that all the classical holonomies are readings of confined monopoles. The constants depend on $J$. The elementary spin test does not control the microscopic corrections at a short cycle or a small resolution.

## 1. Replace the poles before taking the quotient

Use [the rotating scalar-flat base](bolt-data.md), including both fixed points, and the local profile $A$ of [the harmonic calculation](bolt-local.md#2-an-exactly-flat-gauge-field-in-the-middle). We use the same symbols $s_\pm,u,\delta,t_{\min},W_*$. Set
$$
    U=1+B_*\left(\frac1{s_++\delta}+\frac1{s_-+\delta}\right)
$$
with **no singular pole terms**. This is smooth and positive on the whole base. For a smooth cutoff $\theta$ zero up to $1/4$ and one from $1/2$ on, use
$$
 A_{\rm cut}=A\,\theta(s_+/\delta)\theta(s_-/\delta),\qquad
 c_3=\frac{A_{\rm cut}}{2\pi}\wedge\lambda,\quad F=dc_3,\quad
 H=-c_3\wedge F/2 .
 \tag{1}
$$
All are smooth even at the original fixed points. For large $R$ these new cutoffs have disjoint transition regions far from the middle. The bounds $|A_{\rm cut}|_h\le C$, $|dA_{\rm cut}|_h\le C/t_{\min}^2$ continue to hold with a changed constant, since $|\nabla s_i|_h^2=s_+s_-/\Sigma\le1$ and $t_{\min}\le(1+J)\delta$ where the new derivatives occur. Here $\delta$ stays between positive constants for fixed $Y,J$. The changes cost a bounded amount in the magnetic norm. We do not use the vanishing norm increment proved for the central cutoff alone.

By (6)–(7) of [the localized estimates](bolt-local.md#3-pointwise-control-of-the-constraints-without-a-distant-source) a common fixed $B_*$ sufficiently large gives $\mathcal E<\mathcal R/2$ everywhere for the metric $U^2h+g_X$ times two flat spectators. The scalar curvature is strictly positive near both poles. The form strengths and potential in (1) vanish on whole neighborhoods of the poles. At infinity the value is still $-e_y\wedge\lambda$ modulo decaying terms, so the main-end vacuum is unchanged.

The caps do not require taking a smaller and smaller neighborhood as $R\to\infty$. For example near the positive pole put $v=R(1-x)$ and keep $u=r-R$ bounded. With $\delta_0=Y/(2J)$ and $H_0=\delta_0+u+v$ the limit of $h$ is
$$
 \begin{split}
  H_0\left(J\frac{du^2}{u}+\frac{dv^2}{v}\right)
  +\frac{u}{JH_0}(Ydy+2v\,d\phi)^2
  +\frac{v}{H_0}\big(2(\delta_0+u)d\phi-Ydy\big)^2 .
 \end{split}
 \tag{2}
$$
This follows from $\Sigma/(2R)\to H_0$, $\Delta/(2R)\to u/J$ and $P/(2R)\to\delta_0+u$. The apparent polar singularities use $\sqrt u,\sqrt v$ and angles $y,\beta=\phi-Jy$. Convergence is smooth on compact sets in the regular Cartesian coordinates of these two planes. Indeed the even coefficients have smooth limits after division by the polar powers, with the radial and angular leading terms equal. At their intersection the mixed angular term is divisible by $uv$. The same calculation applies at the other pole. Here $s_+\to u+v/J$, $s_-\to\infty$ and the conformal factor has a positive smooth limit. The scalar lower bound on fixed small balls follows also from (7) there. Thus fixed small surgery scales may be chosen uniformly in $R$.

## 2. The local surgeries

Divide by the diagonal order-$p$ action. Since $p\nmid J$, the only nonfree points are the isolated points above the two poles at fixed points of the K3 action. The local unit sphere quotients have weights
$$
                         (d_X,-d_X,1,-J)\pmod p
$$
up to signs, with $d_X$ a unit. The two spatial polar planes here are exactly the planes of (2). Choose disjoint balls inside the neighborhoods where (1) vanishes. The [positive scalar curvature neck](chl-filling.md#4-turning-the-local-metric-into-a-product-near-a-cut) in dimension eight and the [recursively filled spin lenses](chl-free.md#3-spin-fillings-of-the-seven-dimensional-lenses) replace the singular orbits by compact smooth pieces with strictly positive scalar curvature. Briefly, for $dt^2+g_{r(t)}$ on a polar collar the scalar curvature is
$$
 (r')^2\mathcal R_{\rm old}+(1-(r')^2)\mathcal R(g_r)-2r'' H_r .
$$
The leading terms $42/r^2$ and $7/r$ give the positive margin $28\epsilon^2/r^4$ when $1-(r')^2=\epsilon^2/r^2$. Cutoff inside the region of positive scalar curvature, flattening to a product and rounding the small section proceed as in the cited estimates. All operations can be made equivariant for the two angular circles and the finite isotropy. The linear torus action on each round link is diagonal on the complex coordinates and descends through the weighted-circle quotient used for the filling. The fixed spin lift and gluing are covered by [the integral spin calculation](bolt-spin.md).

On the resulting transverse manifold $p_1/2$ is even. No additional curvature is required on the replacements for the elementary shifted period test. Extend the fields (1) there by zero. Use
$$
       \mathcal K=\sqrt{(\mathcal R-\mathcal E)/2}\,
                                (d\xi_1^2-d\xi_2^2)
$$
throughout. The spectators remain parallel on the slice. Thus the square root stays smooth, the momentum and Hamiltonian constraints hold, and the form constraints are unchanged. This procedure avoids introducing any throat ends. A short product neck in the construction may itself have individual minimal sections.

On the cover the starting transverse space $X\times\mathbb R^2\times S^2$ is simply connected. Removing a finite collection of small balls preserves this fact. The quotient complement consequently has fundamental group $\mathbb Z/p$, and each original lens inclusion surjects onto it by the connected sphere lift. The fillings are simply connected. On each free piece the prequotient is obtained by deleting the nonfree orbits in $S^7\times D^2$, which preserves simple connectivity by codimension. Quotienting by the connected circle preserves simple connectivity there. Gluing smaller simply connected fillings along the connected links leaves the fundamental group trivial. Van Kampen now kills the exterior deck group. The changes are compact and the original KK end is the only transverse end.

## 3. The exterior estimates survive

Choose fixed cuts $s_i=s_0$ outside the surgeries. Their compact insides have uniformly bounded diameter by (2), the fixed K3 and the fixed fillings. The exterior orbit bound is $Y(1+2B_*/\delta)$, uniformly bounded for large $R$. The distance between these regions is asymptotic to $2R$ by the height and bolt-length estimates of [the two-throat calculation](bolt-throats.md#1-exact-green-factors) with $b$ replaced by $B_*$. They apply to the portion of any connecting path between its last exit from one core and first entry into the other. The main-end energy is exactly
$$
                         G_4 M=m/2+3B_* .
$$
These statements use the reduced Newton convention of [the original mass calculation](bolt-data.md#2-length-mass-and-the-local-cone). They give the ratio claimed above at a single asymptotic vacuum.

Use the maximum arguments from [the initial barrier test](bolt-throats.md#2-localization-of-any-weakly-outer-trapped-surface) **on the exterior portion** of a hypothetical surface crossing $x=0$. Increase $B_*$ so that the surgery boundaries all have $u<12B_*$ and $|x|>3/4$. The first maximum if $u\ge12B_*$ lies off these boundaries and gives a contradiction by the radial mean curvature. Now the maximum of $u-64 B_* x^2$ on this portion is nonnegative and cannot occur on the boundaries. Its Hessian trace gives the second contradiction. When the ambient gradient is nonzero the normal at contact lies in the base, so the tangential trace of $\mathcal K$ vanishes. At zero gradient the Hessian argument is independent of the mean curvature. This proof permits individual trapped cores. It excludes the common initial barrier that occurred for [a different family](chl-barrier.md).

In particular the local solutions of [the propagation argument](bolt-local.md#4-propagation-and-periods-with-no-wilson-gradient-near-the-apparatus) remain available with the same exterior potentials (8) there. No step uses a domain containing a surgery. The classical phase of a charged probe with labels $(x,n,k/p)$ at the main end is
$$
     \chi_{\lambda,J}
        =\frac{n-(x,\lambda)_I-k(\lambda,\lambda)_I/(2p)}{J}
                                             \pmod1 .
$$
For the [finite list](bolt-shell.md#3-what-is-fixed-in-the-transition) its kernel at that slope is $J\Gamma$. All relative shifts have the same spatial geometry at fixed $R,J$. The spin calculation removes the earlier need for an unspecified background winding offset in this classical construction. The [checks](checks/bolt_caps.py) include the pole limit, the angular weights, the conformal profile and the effect of the excised neighborhoods on the two maximum arguments.

The use of all slopes for a zero kernel assumes that the geometry can be admitted for each $J$ in the same theory. At fixed radius the short circle in the middle has size of order $Y/J$. One may raise local scales at a cost by [a radial transition](bolt-shell.md#1-the-shell) or examine finite lists separately. Neither option proves microscopic control for the full family. Control of the exterior charge identification at finite coupling and of the causal future remains necessary.
