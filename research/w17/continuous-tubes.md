# Continuously variable readings at a local Yang–Mills minimum

**29 December 2026.** In the [original centerless assignment](centerless.md) we can replace the [quarter instanton](quarter-flux.md) by a different field. Its limiting meridian is a turn by **any** prescribed fraction $t\in[0,1]$ in **one** real plane of the unbroken group. This time the turns have the same straight-tube tension throughout the interval. They arise from stationary nonabelian fields.

There is one choice of aspect ratio for which the straight fields are local minima of ordinary Yang–Mills tension against small localized perturbations, including fields mixing the instantons and anti-instantons. No positive gap is claimed for all variations. A change of the limiting angle is outside the square-integrable neighborhood. It can also be imposed by a distant annulus at arbitrarily small excess cost.

For a fixed finite list of readings one can choose a single large compactification scale and use the [two-cap construction](quarter-flux.md), the [gravitational constraints](quarter-gravity.md) and the [two escaping records](quarter-signals.md). In particular choosing the same irrational fraction in each of the four planes gives **zero common kernel on the electric lattice**. This is a classical field result. Counting all such readings in W17 would be a substantive physical assumption. We have not verified it.

## 1. An instanton with prescribed angular limit

Let $T$ be a fixed flat two-torus, with complex coordinate $z$ on its cover. Use $w$ on the transverse plane, $r=|w|$. For each $0\le\alpha\le1/2$ we construct a charge-four anti-self-dual $SU(2)$ connection on $T\times\mathbb C$. Its limiting internal holonomies are trivial and its angular holonomy has eigenvalues $\exp(\pm2\pi i\alpha)$. In a frame near infinity the connection differs by $o(1/r)$ in norm from the diagonal angular model. Its curvature is $O(r^{-3})$.

For context see the spectral construction of [Jardim, §6](https://arxiv.org/pdf/math/0108004v2#page=15) and the correspondence of [Biquard and Jardim, §5](https://arxiv.org/pdf/math/0005154v1#page=36). The latter sketch the existence direction of Proposition 5.12. We use [Mochizuki, Definition 2.2 and Corollary 3.6](https://arxiv.org/pdf/1712.08978v3#page=31) directly, with a metric having the desired weights. We include the analytic stability and asymptotic checks, especially at the coincident limiting torus characters.

### The normalized cover

Give $\widehat T/\{\pm1\}\simeq\mathbb P^1$ a coordinate in which the branch values are $0,b_1,b_2,b_3$ with zero the image of the trivial line. The other three values are distinct finite nonzero numbers. Pull the double cover back by $w\mapsto w^{-4}$ and **normalize**. Denote the curve by $C$ and its maps to $\mathbb P^1_w,\widehat T$ by $p,j$. At infinity the two local branches in the elliptic curve have coordinates $\pm g(w)$ with $g=O(w^{-2})$, in a local additive coordinate. They give distinct points on the normalization. There are twelve simple branch points elsewhere. Thus $C$ is connected of genus five, $\deg p=2$ and $\deg j=4$.

Let $\mathscr P$ be the normalized Poincaré line on $T\times\widehat T$ and let $N$ have degree six on $C$. Put
$$
        E=(1\times p)_*\big((1\times j)^*\mathscr P\otimes p_C^*N\big)
                         \quad\text{on }T\times\mathbb P^1 .
$$
This is a vector bundle since the finite curve map is flat. The generic fiber over $w$ is a sum of inverse degree-zero lines and the fiber at infinity is $\mathcal O_T^2$. The determinant is trivial. Indeed it is pulled back from the base by the fiber restriction, and on the base at $0\in T$ it has degree zero by $\chi(N)=2$. Also $c_2(E)=4$. For example the Euler characteristic on the product equals that of the line upstairs. Only the Poincaré square contributes, giving $-\deg j=-4$, since half the Poincaré square integrates to $-1$. On the downstairs product with trivial determinant the Euler characteristic is $-c_2$.

### Stability for the noncompact metric

On the end use the two holomorphic branches. In a smooth determinant frame the operator is
$$
        \bar\partial_E=\bar\partial+\operatorname{diag}(g,-g)\,d\bar z .
$$
This is the usual local coordinate on degree-zero lines given by the coefficient of the harmonic form. Base line factors can be trivialized on the two disks. Give the branches squared norms $r^{2\alpha},r^{-2\alpha}$ and extend the metric $h_0$ smoothly with determinant one. Its end connection has diagonal angular term $\pm i\alpha\,d\theta$, torus terms $O(r^{-2})$, and curvature $O(r^{-3})$ with zero Kähler contraction. The trace of curvature vanishes everywhere. Thus the contraction is compactly supported and the curvature is square-integrable.

For any saturated coherent subsheaf of rank one on $T\times\mathbb C$, the generic degree on $T$ is strictly negative. It is at most zero by the splitting. At degree zero the inclusion on a generic fiber would select exactly one of the two distinct lines. The determinant of the subsheaf, or its double dual, defines a single-valued holomorphic Picard map. It cannot select a branch around a simple branch point. This argument works on the open base, with no extension of the subsheaf at infinity required.

In Mochizuki's analytic degree formula the curvature contraction term is integrable. The negative projection-derivative term has infinite integral. Indeed on almost every distant torus the ambient fiber connection is unitary flat, so the integral of the squared second fundamental form of the line is at least $2\pi$ in the usual Kähler normalization by its negative integral degree. Exceptional fibers at subsheaf singularities do not affect this estimate. Thus every proper saturated subsheaf of positive rank has degree $-\infty$.

Apply Corollary 3.6 with trivial symmetry group. We obtain a determinant-one Hermitian metric $h$, mutually bounded with $h_0$, with $\Lambda F(h)=0$, $F(h)\in L^2$, and finite squared integral of the covariant derivative of the metric ratio. Here self-adjointness supplies both types of derivative from the one in the theorem. The Chern connection is anti-self-dual. Its charge equals the curvature integral of $h_0$ by equation (1) in that reference. To evaluate the latter, taper the diagonal metric powers to constant near infinity in the split frame. This preserves the curvature integral on the open product. The change is diagonal in the external directions only and its curvature pairs with no internal two-form in the end curvature. The tapered metric extends over the two disks, so the answer is $c_2(E)=4$.

## 2. Recovering the limiting angle

Mutual boundedness by itself would leave a derivative issue. Here are details for this end, using the two split branches. Compare [Mochizuki, Theorem 5.11 and Proposition 5.13](https://arxiv.org/pdf/1303.2394v2#page=49) for general decay of the nonconstant torus modes.

**Metric comparisons.** In a common holomorphic frame for two Hermitian metrics $h_1,h_2$ of determinant one satisfying $\Lambda F=0$, put $S=h_1^{-1}h_2$. With the positive-direction Euclidean Laplacian $\Delta=\sum\partial_i^2$ the trace identity gives
$$
       \Delta\operatorname{tr}S
         =4\sum_j\operatorname{tr}\big((D'_j S)^\dagger S^{-1}D'_j S\big),
                                                                    \tag{1}
$$
in orthonormal complex coordinates with $\Delta=4\sum\partial_{\bar j}\partial_j$. The connection and adjoint on the right use $h_1$. This follows by contracting $\bar\partial(S^{-1}D'S)$ and using the two equations. In particular $\operatorname{tr}S-2$ is nonnegative subharmonic.

We will use uniform smooth interior estimates where a determinant-one holomorphic frame gives upper and lower metric bounds. Here is a direct justification. Comparing to the constant metric in (1) and integrating against an interior cutoff bounds $\int|\nabla h|^2$ on a smaller ball. Compare next with the translate of $h$ by a small vector in this frame. The integral of the relative trace minus two is bounded by a constant times the squared translation length, by the derivative bound and comparability to the squared matrix difference. The subharmonic mean value estimate now gives a uniform first derivative bound inside. The equation for $h$ has ordinary Laplacian and a smooth quadratic expression in first derivatives, giving all higher interior bounds by elliptic regularity. On unit balls of the end we can remove the diagonal $\bar z$ term by local holomorphic frames for the bundle and rescale the two axes by the constant powers at the center of the ball. The boundedness with $h_0$ gives exactly the required uniform bounds in these frames. The frames and their inverses have uniformly bounded derivatives relative to the smooth $h_0$ frames there.

**Torus dependence.** In the smooth split frame, translations in $z$ preserve the holomorphic structure. For a translate $h_\tau$ set $S_\tau=h^{-1}h_\tau$ and
$$
      U_\tau(w)=\int_T(\operatorname{tr}S_\tau-2).
$$
For each $w$ use the frame rescaled to make $h_0$ the identity. Then $\int_T h(S_\tau-1)=0$. The weighted Poincaré inequality
$$
           \|S_\tau-1\|_{L^2(T)}\le C\|\partial_{\bar z} S_\tau\|_{L^2(T)}
$$
follows by first subtracting the ordinary average, then bounding the removed constant by the zero weighted average and the uniform positive bounds on $h$. Replacing the derivative by the holomorphic structure adds a commutator of norm at most $O(r^{-2})\|S_\tau-1\|_2$, absorbable far out. Self-adjointness exchanges $D',D''$. Hence integrating (1) over the torus gives
$$
                \Delta_w U_\tau\ge c U_\tau
$$
for a uniform $c>0$, since the trace excess is comparable to $|S_\tau-1|^2$ under the metric bounds. The functions are uniformly bounded, so they are exponentially small. For instance compare on a large annulus to the sum of decreasing and increasing exponential barriers measured from the inner and outer circles, with fixed sufficiently small exponent, then send the outer radius to infinity.

Average in $\tau$ and apply the local derivative bounds just proved. Interpolation gives exponential decay of the difference from the torus average with any fixed finite number of derivatives, allowing the exponent to decrease. In particular the Chern curvature component $F_{z\bar z}=O(r^{-4})$ since in the constant mode it is a commutator of two terms of size $O(r^{-2})$. Thus $F_{w\bar w}=O(r^{-4})$ as well.

**Angular term.** Let $D_w$ be the difference between the $(1,0)$ connection coefficients of $h$ and $h_0$ in the $w$ direction. It is $L^2$ in the $h_0$ norm by the metric-ratio estimate. In the original smooth split frame $\bar\partial_w$ has no connection term, so $\partial_{\bar w}D_w=O(r^{-4})$ in that norm by the preceding curvature estimate. On a disk of radius $r/3$ about $w$, use the constant diagonal rescaling at $w$. The norms remain uniformly comparable. The interior Cauchy estimate for the torus average $\overline D_w$ gives
$$
          |\overline D_w(w)|\le C r^{-1}
             \|\overline D_w\|_{L^2(\text{disk})}+C r^{-3}=o(r^{-1}).
$$
It follows by subtracting the Cauchy transform of the bounded right side and applying the holomorphic mean value bound. The nonconstant modes are exponentially small. In the torus direction the connection difference is $O(r^{-2})$. Also $F_{w\bar z}$ is $O(r^{-3})$ by differentiating $g$ and commuting it with the $O(r^{-1})$ connection coefficient. This proves the claimed curvature bound.

Finally the metric ratio has covariant derivative $o(r^{-1})$ since the connection difference equals its logarithmic derivative in type $(1,0)$ and the ratio is self-adjoint. The bounded positive square root used to pass to an isometric frame has the same derivative estimate. Thus in unitary frames the connection differs from the angular model by $o(r^{-1})$, including the vanishing internal part. The limiting holonomy follows since the circumference grows only linearly.

## 3. Uniform curvature control over the interval

It will be useful to make the aspect ratio independent of the angle. All the metrics $h_\alpha$ are on the **same holomorphic bundle**. Fix $\alpha_0$ in the closed interval. In (1) let $h_1=h_{\alpha_0}$, $h_2=h_\alpha$, $s=\operatorname{tr}S$, $P=S/s$. Then
$$
 \Delta\log(s/2)=4\sum_j \operatorname{tr}\big((D'_jP)^\dagger P^{-1}D'_jP\big)
                  \ \ge\ 4\sum_j |D'_j P|^2 .                      \tag{2}
$$
The scalar trace term cancels on expanding the logarithm. The function on the left before applying $\Delta$ is nonnegative, and is bounded above by $C_\alpha+2|\alpha-\alpha_0|\log r$ near infinity. The additive constant need not be uniform. Integrating the Laplacian over $T$ and taking circle means in $w$ gives
$$
      \int \Delta\log(s/2)\le4\pi\operatorname{area}(T)|\alpha-\alpha_0|.
$$
Indeed the mass inside each disk is nondecreasing and divided by $2\pi\operatorname{area}(T)$ it is the derivative of the normalized mean with respect to $\log r$.

Take a sequence $\alpha\to\alpha_0$. On compact sets $P$ is bounded and its covariant gradient goes to zero in $L^2$. Every subsequential local limit in $L^2$ is parallel and has trace one. The reference connection is irreducible. A parallel line would be holomorphic and would have analytic degree zero in the solution metric, contradicting the same fiber obstruction. More explicitly its negative integer degree on generic fibers forces a nonvanishing curvature integral on each, impossible with the curvature decay in §2. Thus $P\to I/2$ locally in measure. Since $\det S=1$, this implies $\log(s/2)\to0$ locally in measure.

On a fixed coordinate ball replace this last function by its harmonic extension from the boundary. The difference is nonnegative in the order harmonic minus subharmonic and its $L^1$ norm is at most a ball constant times the Laplacian mass, by the positive Dirichlet Green kernel. The nonnegative harmonic replacements converge to zero in measure inside, hence locally uniformly by Harnack's inequality. This bounds the original functions as well. Consequently $h_\alpha\to h_{\alpha_0}$ locally uniformly and then smoothly by the interior estimates of §2.

All curvatures have the same total squared integral. Smooth local convergence therefore gives tightness of the squared curvature along the sequence. The pointwise curvature cannot become unbounded at infinity. Otherwise maximization on a unit ball with the squared distance-to-boundary weight and rescaling to unit curvature would give a nonflat smooth local limit with zero energy by tightness. Here one uses the usual [local gauge estimates](https://doi.org/10.1007/BF01947069) for the rescaled anti-self-dual connections. By compactness of the angle interval,
$$
                 \sup_{\alpha\in[0,1/2]}\|F(h_\alpha)\|_\infty<\infty . \tag{3}
$$
The argument does not assert uniform constants in the whole asymptotic expansion.

## 4. Four permutations and a smooth cap

Use $T$ as the $(x_1,x_2)$ torus in the original assignment. In block $00$ use the inclusion of $\operatorname{Spin}(3)$ acting on three of the eight vector directions by its adjoint representation. Two of the three span the selected real plane $i$. Choose the torus of $SU(2)$ so that $\operatorname{diag}(e^{i\alpha\theta},e^{-i\alpha\theta})$ acts on this plane by rotation through $2\alpha\theta$, fixing the third direction. The other blocks are the screw images as in [the quarter construction](quarter-flux.md). One may transport the same asymptotic frames by those permutations. The unbroken reading is
$$
                  m=t e_i,\qquad t=2\alpha .
$$
The comparison path is in the same $SU(2)$, so its lift agrees including on spinors. The index in the half-vector norm is two by the weights $0,\pm2$ against the fundamental $\pm1$. There are two blocks of each duality sign, and the tension in units of the basic instanton energy is $4\cdot2\cdot4\,V_M/A_x$, independent of $t$.

On a large annulus one can taper to the exact limiting angular model with energy error tending to zero. Indeed for the difference $a$ from that flat model, $|a|=o(1/r)$, the cutoff curvature is bounded by a constant times $|F|+r^{-1}|a|+|a|^2$ on an annulus of comparable width. The degree of the resulting comparison clutch upstairs is $\pm4$ in $SU(2)$, by the energy integral and integrality. In the basic normalization it is $\pm8$. The sphere bit vanishes because the comparison is a loop in $SU(2)$. The integral mixed class is again zero by [the transfer proof](quarter-flux.md#3-why-the-end-obstruction-vanishes), since the screw base has $H^2$ of exponent four. Each angle therefore admits a smooth gauge cap. No cap is required to remain inside the three-dimensional rotation subgroup.

For the finite-pair construction there are three changes from exponential decay.

* On the overlap at the transition radius $D$ the integrated transverse energy of the cutoff error and deleted tail is $O(D^{-2})$. The terms are integrable along the segment since $D$ grows at least as the two-thirds power of distance to the nearer end away from fixed caps.
* For the exact flat region in the [escaping-record experiment](quarter-signals.md) replace $A\log d$ by $d^{2/3}$ for the additional tail cutoff. It costs $O(d^{-1/3})$ in total and still leaves the annulus in that experiment flat. In the [two-sided chord experiment](quarter-gravity.md) alone one can instead take a moving test radius in the central region between this cutoff and the transition at order $d$.
* In the gravitational estimates replace the exponential on the segment in (2) of [the constraints](quarter-gravity.md) by $(1+\rho^2)^{-2}$. The same curvature margin controls it. To see the corresponding bound for the vertical primitive, the squared curvature of the connection is $O((1+\rho^2)^{-2})$ including the cutoffs. The vertical operator $d_M^*\Delta_M^{-1}(1-\Pi_M)$ is bounded on bounded forms on the fixed reference compact manifold, since its kernel singularity is integrable. The harmonic projection still vanishes outside the end balls by the two active internal coordinates. In the modified slab, outside the thin support of the metric correction the bound follows from the broad term since either $\rho$ is comparable to $d$ or the point is outside the segment and far from both ends.

All estimates in this paragraph may be made simultaneously for any **finite** list, by choosing the largest required scale and cutoff constants before sending $d$ to infinity. The adjoint trace for the joint measurement is now $16+12\cos(2\pi t)$ from the two rotating coordinates and the six fixed ones.

## 5. Nonlinear energy estimate

Here the metric is the fixed flat product and only the ordinary Yang–Mills tension is varied. Put the $x_1,x_2$ radii at $A R$ and $y_1,y_2$ at $R$ in string units, keeping the other two at $R$. Choose $A$ sufficiently large. The straight fields are rescaled homothetically on the four active coordinates. We prove a local minimum in the affine Sobolev topology of order $s\ge6$ on the eight transverse and compact dimensions, modulo gauge. It is enough that the variation be small in this norm in some gauge. In particular all smooth compactly supported variations of sufficiently small size are allowed. Compare [Stern, Theorem 1.1](https://arxiv.org/pdf/0808.0667v3#page=1) for the role of commuting duality summands in a different variational setting.

Denote the straight connection by $A_*$ and use the real Frobenius norm on the Lie algebra throughout this estimate. Split the adjoint bundle into block-diagonal and off-diagonal parts. This split descends because the screw transformations only permute the blocks and the other two generators act by signs. It is parallel for $A_*$. Each off-diagonal pair of distinct blocks has **at least one antiperiodic direction** under translation through half a $y_1$ or $y_2$ period. The straight connection has zero components along these directions in the natural frame. Therefore for off-diagonal tensors $a$,
$$
       \|\nabla_* a\|_2^2\ge\mu^2\|a\|_2^2,\qquad \mu=1/R
$$
in units with full circle lengths $2\pi R$. Work on the finite torus cover and divide the integrals by its degree. By (3) the curvature is bounded by $C/(AR)^2$ throughout the angle interval. Choose $A$ so that $\|F_*\|_\infty\le\mu^2/64$. This also works for the earlier quarter construction on increasing $A$ if needed.

Write the varied connection after gauge fixing as
$$
                  A_*+b+a=B+a,\qquad d_*^*a=0 ,
$$
where $b$ is block diagonal and $a$ is off diagonal. To obtain just this partial Coulomb condition, apply the implicit function theorem with off-diagonal gauge parameters in $H^{s+1}$. The derivative of the projected condition is $\pm d_*^*d_*$ on off-diagonal functions. Its positive gap gives the inverse by the coercive form and elliptic regularity, from $H^{s-1}$ to $H^{s+1}$. The global estimates follow by bounded-geometry charts, the smooth bounded curvature derivatives and the $L^2$ gap. Sobolev multiplication is continuous at these orders. The new perturbations are small in $C^1$ and $H^s$.

For the diagonal field alone, $E(B)=\|F_B\|_2^2\ge E(A_*)$. Indeed on each block the integral of the signed curvature square on the four active coordinates, integrated also over the spectators, is unchanged by compactly supported diagonal perturbations by transgression. This identity passes by density to the indicated Sobolev space. Apply the four-dimensional square bound separately with the signs of the original blocks, and retain all other squared components as nonnegative. This step is on the cover, so a sign change of active orientation downstairs causes no problem.

Set $G=\|\nabla_* a\|_2^2$. The flat integrated exterior derivative identity for one-forms and the partial Coulomb condition give
$$
       \|d_*a\|_2^2\ge G-4\|F_*\|_\infty\|a\|_2^2.
$$
Indeed commuting the derivatives adds a contraction of $2F_*$ with $a\wedge a$, where $(a\wedge a)_{ij}=[a_i,a_j]$ and $|a\wedge a|\le2|a|^2$. In
$$
           F_{B+a}=F_B+d_*a+[b\wedge a]+a\wedge a ,
$$
$d_*a$ and $[b\wedge a]$ are orthogonal to $F_B$. Bounding the remainder in the last three terms by $\|[b\wedge a]+a\wedge a\|_2\le(4\|b\|_\infty+2\|a\|_\infty)\|a\|_2$ gives
$$
 \begin{aligned}
 E(B+a)-E(B)\ \ge\ &\tfrac12 G\\
 &-\left(2\|F_*\|_\infty+4\|F_B\|_\infty+
           (4\|b\|_\infty+2\|a\|_\infty)^2\right)\|a\|_2^2 .
 \end{aligned}
$$
In a small neighborhood $\|F_B\|_\infty\le\mu^2/32$ and $4\|b\|_\infty+2\|a\|_\infty\le\mu/8$. The gap then yields
$$
                   E(B+a)\ge E(B)+\tfrac14 G\ge E(A_*) .
$$
This is an actual local energy inequality. Diagonal moduli can have zero cost. There is no estimate here of tunneling, large deformations, or nonlinear evolution in a high Sobolev norm.

## 6. What is and is not selected

Different limiting angular **conjugacy classes** are separated by infinite $L^2$ distance between the connections in any common gauge comparison. If the conjugacy classes have positive distance, then for all sufficiently large circles the integral of the norm of the difference of connection one-forms along the circle is bounded below, by the parallel transport equation. Cauchy–Schwarz and radial integration give a logarithmic divergence, uniformly over the internal coordinates. This distinguishes those boundary conditions in the local variational problem.

Nevertheless one may add a scalar Cartan angle far out in the flat comparison frame. Taper the original tail to zero at radius $P$ and introduce the new constant angular term across $2P<r<3P$, with derivative of the angular coefficient bounded by $C/P$. The extra curvature has norm $O(P^{-2})$ on this ring and the energy change is $O(P^{-2})$. The construction leaves any fixed inner disk unchanged for sufficiently large $P$. The adjusted ring need not be stationary. This shows why small excess energy by itself cannot identify a distinguished exterior measurement.

The original [electric formula](centerless.md) continues to hold at the chosen radii with the smaller radius $R$ even and at least six. Every nonzero cost used in the upper witnesses on the enlarged $x$ circles is momentum-only and can only decrease. The twisted lower bounds still apply with the minimum radius, and the winding witness uses $y_1$ at exactly that radius. The charge $(1,1,1,1)$ still fails the tree-level single-string bound.

For $t=1/2$ the four readings recover $2\mathbb Z^4$ as their common annihilator. For any irrational $t$ their common annihilator is zero since $tq_i$ can be integral for integer $q_i$ only if $q_i=0$. Thus in a definition counting every capped local Yang–Mills minimum of the stated kind, these four readings alone would make the inclusion automatic in this vacuum. The [finite checks](checks/continuous_tubes.py) test algebraic ingredients of the cover, the energy index, trace normalization, gaps and scaling. The analytic and physical issues require separate scrutiny. In particular the classical local minimum and the admissibility of a source in quantum gravity are different assertions.
