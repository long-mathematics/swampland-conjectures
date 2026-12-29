# A quarter instanton gives a smooth cap for the individual half rotation

**29 December 2026.** In the **original** [centerless model](centerless.md), a different choice of instanton and internal plane supplies all four magnetic readings $e_i/2$ modulo $D_4^*$. Each reading has the following properties.

* A smooth static Yang–Mills tube has that holonomy at infinity, positive finite tension and zero projection of its curvature on the internal constant gauge modes.
* Its gauge bundle admits a smooth end over a ball times the unmodified internal manifold. The [order-two obstruction](pauli-flux.md) of the reflected rank-two construction does not occur here.
* There are smooth Yang–Mills initial data for two opposite ends at separation $d$ with energy $Td+O(1)$, where $T$ is the tension. Their central domain has an exactly stationary tube for time proportional to $d$. The exterior contains opposite Coulomb fields. No external currents are needed in the constraint.
* The spatial gauge contribution to the three-form Bianchi identity has a smooth primitive of bounded energy per length, with bounded contributions from the ends. This assertion concerns the differential form equation on the fixed flat geometry.

Consequently the dual of these **classical gauge readings** is $2\mathbb Z^4$, which passes the **free single-string test** in the same assignment. This statement combines two approximations. It does not assume that every smooth Yang–Mills configuration defines an allowed defect in the full theory. In particular it leaves gravitational and dilaton backreaction, physical end dynamics, and the interacting spectrum open.

## 1. A primitive fourth root on the external circle

Let $E$ be a flat rectangular elliptic curve. We need a projectively anti-self-dual instanton on $E\times\mathbb R^2$ of charge $1/4$, with coprime internal twist and angular transport a primitive fourth root in $SU(4)$. Here the two-plane is transverse to the string. We adapt [the half-instanton proof, §2](pauli-flux.md) and give the changes, including the lift at infinity. For comparison see [González-Arroyo](https://arxiv.org/abs/1910.12565v1) for the fractional twisted problem on the compact torus.

Let $\pi:E'\to E$ be a cyclic étale isogeny of degree four and let $J$ have degree one on $E'$. The bundle $P=\pi_*J$ has rank four and degree one. Its pullback is a direct sum of four degree-one lines, so it is semistable, hence stable by coprimality. It has a section by Riemann–Roch and the section is nowhere vanishing by stability after saturation. With $\deg L=1$ on $E$, the stable bundle
$$
                         V=P^\vee\otimes L
$$
has degree three and a line quotient $V\to L$. Over the product with the external square elliptic curve $C_t$ of side $t$, modify $p_E^*V$ by this quotient on the fiber at $0\in C_t$. With $\alpha,\beta$ the respective point classes we get
$$
 c_1=3\alpha-\beta,\qquad \operatorname{ch}_2=-\alpha\beta,\qquad
 c_2=-2\alpha\beta,\qquad c_2-\tfrac38c_1^2=\tfrac14\alpha\beta .
$$
For a proper subsheaf of rank $r=1,2,3$, the generic slope on $E$ is at most $(r-1)/r\le2/3$ and on the second factor at most zero. The bundle slope is $(3t^2-\operatorname{area} E)/4$, greater than $2t^2/3$ for $t^2>3\operatorname{area} E$. Thus the modified bundle is stable. The [Hermitian Yang–Mills theorem](https://doi.org/10.1002/cpa.3160390714) gives projectively anti-self-dual connections of energy $1/4$ in units where an ordinary unit instanton has energy one.

Take $t$ to infinity, translating an external maximum to zero. The compactness and gap proof cited above applies as follows.

1. A curvature blowup would yield a nonzero finite-energy anti-self-dual field on $\mathbb R^4$ of energy at most $1/4$. [Removability](https://doi.org/10.1007/BF01947068) and lifting over $S^4$ give integral energy, a contradiction.
2. The projective twist on $E$ is three modulo four. The two flat internal lifts satisfy $CS=\omega SC$ for a primitive fourth root $\omega$. Diagonalizing $C$, an eigenvector and its first three $S$ translates exhaust the four eigenspaces. The lifts are the clock and shift up to phases and conjugation. Their common Lie algebra centralizer in $\mathfrak{su}(4)$ vanishes. This gives the uniform slice gap near flat connections, so the integrated curvature identity excludes a maximum tending to zero.
3. The smooth nonflat limit has energy at most $1/4$. The same gap, cutoff identity and radial integration give smooth exponential convergence in radial gauge to a flat connection at infinity. Here no inversion symmetry is required.
4. Mixed twists with the angle vanish by the disk. The angular lift therefore commutes with $C,S$ themselves and is central. Cap off the limiting projective flat connection as in the half-instanton proof. Write $l\in\mathbb Z/4$ for the sphere obstruction with the convention that the total obstruction is $3\alpha+l\beta$ on $E\times S^2$. A $U(4)$ lift exists since this class lifts integrally. Its energy number modulo one is
   $$
                  -\tfrac38(3\alpha+l\beta)^2=-9l/4\pmod1
   $$
   in the product pairing. Cutting to the flat connection farther and farther out has vanishing error. Positive energy at most $1/4$ therefore forces energy exactly $1/4$ and $l=3$. The angular lift is $\zeta I$ for $\zeta=i$ or $-i$ according to conventions.

Choose the limiting internal identification at angle zero in the flat frame of $C,S$. The commuting projective automorphisms generated by $C,S$ realize all independent changes of central lift signs, here fourth roots. Equivalently one can carry out the following pullback first. In determinant-one normalization $C^4=S^4=-I$. Take the cover with periods **eight** times those of $E$ in both directions. Its untwisted $SU(4)$ connection has trivial limiting internal holonomies. In a periodic frame with the angle-zero identification made, angular transport is a path $L_\theta(x)$ from $1$ to $\zeta I$, periodic in the large internal torus. The curvature on that torus in the original twisted frame transforms by $\operatorname{Ad} C,\operatorname{Ad} S$ under the two small periods. The flat identification can preserve these laws by the lift choice just described.

## 2. The gauge embedding

Use the coordinates of [the electric model, §1](centerless.md), with $g,h$ acting on the four real eight-dimensional blocks by $X_1,X_2$ and the two translation signs by $Z_1,Z_2$. Put the large cover in the $(x_1,x_2)$ plane. Thus choose the two lengths of $E$ to be one eighth of the actual $x$ periods. Use $s=(s_1,s_2)$ for the external transverse coordinates and $z$ for the axial direction. The field is independent of $x_3$ and the three $y$ coordinates on the cover.

In the block marked $00$ embed $SU(4)=\operatorname{Spin}(6)$ on six of the eight real directions, leaving one chosen real two-plane, say plane $i$, fixed. The other three blocks are the images under the two geometric screws $g,h$ and their product, permuted by the block action. The pullbacks are consistent since squares and commutators on the $x$ torus are translations by whole periods. The signs $Z_1,Z_2$ act by scalars in each block. The field descends as a connection on the given semispin bundle. It is anti-self-dual in two blocks and self-dual in two, because $g,h$ each reverse the orientation of the active internal pair. Consequently it solves Yang–Mills on the full flat quotient, also after static extension along the tube.

Each block on the large torus has energy $64/4=16$ in instanton units. The embedding has index one in the basic Spin normalization. Indeed the six complexified weights are the pair sums of the four eigenweights $x_j$ with $\sum x_j=0$, and
$$
              \sum_{j<k}(x_j+x_k)^2=2\sum_j x_j^2 .
$$
Thus the half-vector trace gives the fundamental trace. If $V_M$ denotes the internal volume and $A_x$ the area of the large $(x_1,x_2)$ torus, the tension is $64(V_M/A_x)$ times the energy of a unit four-dimensional instanton in the chosen bulk normalization. This uses the normalized torus average before the free quotient. At each external point the internal average of every curvature component vanishes in the twisted frame, since the conjugation average over the small cells is projection onto the common centralizer. Pairing with any constant unbroken generator therefore gives zero. Projection of the full curvature onto this background mode is a gauge-fixed statement. The angular holonomy is the gauge-invariant conjugacy-class test.

To compute the holonomy, for $\zeta=i$ use the comparison path in $SU(4)$
$$
 D_\theta=\operatorname{diag}
 (e^{i\theta/4},e^{i\theta/4},e^{i\theta/4},e^{-3i\theta/4}).
$$
Use its inverse for $-i$. On the real six-space this makes half rotations in all three active planes, with signs depending on the orientations. Choose the same embedding and path in every block. The repeated path is an unbroken Cartan path with reading $m$ having three entries $\pm1/2$ and one zero. On each block $D_\theta^{-1}L_\theta$ is a **closed loop already in $SU(4)$**. There is no residual lift sign on spinors. For $q\in D_4$,
$$
          e^{2\pi i q\cdot m}=(-1)^{\sum_{j\ne i}q_j}=(-1)^{q_i}.
$$
Thus $m=e_i/2$ modulo $D_4^*$. Varying $i$ gives the four readings in one vacuum.

## 3. Why the end obstruction vanishes

Use the same gauge filling problem as in [§4 of the reflected construction](pauli-flux.md). At the equator glue the limiting tube disk to an unbroken disk by the angular comparison just computed. The loop $K$ takes values in the four $SU(4)$ factors, with the factors permuted by the screws. It is constant along the $y$ fibers in flat local frames. In particular its sphere bit vanishes. We must check the **integral** mixed basic class $\eta$.

Use the base $B=T^3_x/\langle g,h\rangle$ and projection $M\to B$ of that calculation. This time the loop of subgroups is associated to the permutation cover $p:T^3_x\to B$. More precisely $K$ is a section of the bundle of based loops in $SU(4)^4$ over $B$ with permutation monodromy. Mapping to the actual gauge group over $M$ is well defined because $u,v$ conjugate all four factors trivially. Injectivity of the subgroup map is unnecessary.

The primary obstruction to contracting this section has coefficients $\mathbb Z^4$ permuted by the cover. Indeed $\Omega SU(4)$ is connected and simply connected and its $\pi_2$ is $\mathbb Z$. Over a triangulation one may contract on the one-skeleton, then record on each two-cell the integer of the sphere family of loops. In the permutation system this is just an ordinary two-cochain upstairs, one integer per lift of a cell. Passage to the basic class of the full group sums the four integers with a common sign by the index-one calculation. This is exactly cohomological transfer. To identify this obstruction with $\eta$, trivialize the clutched bundle relative to the vacuum on $S^2$ times the one-skeleton using the contractions. On a remaining two-cell the relative class is evaluated on the smash of two two-spheres, the ordinary basic degree on $S^4$. This also shows why torsion in the target is retained by the cochain computation.

Upstairs the angular comparison depends only on $x_1,x_2$. Its degree on their torus is $\pm16$. Indeed glue the large torus instanton to the comparison disk. The latter is purely external, with zero curvature square. The exponential cutoff costs a vanishing error in the degree integral and the former has absolute charge 16. Thus the upstairs class is divisible by four. Its transfer is zero since $H^2(B,\mathbb Z)$ has exponent four, by orientation, duality, and $H_1(B)=(\mathbb Z/4)^2$. The same holds upon pullback to $M$. This argument uses the permutation of the labels, not just the cancellation of signed integrals on a finite cover.

As before, the gauge data pull back after forgetting $Y_3$. Over the resulting five-manifold times the two-sphere, the sphere bit and $\eta$ exhaust the relative bundle obstructions by the low homotopy calculation in [§4](pauli-flux.md). Thus the gauge bundle extends over the ball times $M$. The extension may use the full gauge group. An extension constrained to the four separate instanton factors upstairs would still see the individual nonzero charges.

## 4. A finite pair with a stationary middle

We give actual spatial connections. Use fixed units, with all compact lengths fixed throughout the limit $d\to\infty$. Denote the transverse radius by $\rho$ and angle by $\theta$. In the exterior comparison frame the straight tube has the form
$$
                 A_0 + m\,d\theta + a ,
$$
where $A_0$ is the internal vacuum, $m$ denotes the corresponding Lie algebra generator with the angular period convention of §2, and $a$ and its derivatives decrease exponentially with $\rho$. The frame is used on the annulus only. The full instanton field is smooth in the inner frame.

Put the ends at $z=\pm d/2$. Away from the inner tube and end balls use $A_0+m f\,d\theta$ with
$$
 f(\rho,z)=\tfrac12\left(
 \frac{z+d/2}{\sqrt{\rho^2+(z+d/2)^2}}
 -\frac{z-d/2}{\sqrt{\rho^2+(z-d/2)^2}}\right).
$$
This is smooth on the exterior parts of the axis since there $f$ vanishes quadratically. In the abelian frame its magnetic field is
$$
        \frac m2\left(\frac{\mathbf r_+}{|\mathbf r_+|^3}
                        -\frac{\mathbf r_-}{|\mathbf r_-|^3}\right),\qquad
        \mathbf r_\pm=(s_1,s_2,z\mp d/2).
$$
In particular the flux in units of $2\pi$ is that of charges $\pm m$.

Inside the segment set $v=(z+d/2)(d/2-z)/d$. It lies between half the distance to the nearer end plane and that distance. Choose a smooth cutoff $0\le\psi\le1$ vanishing for $v/d\le1/8$ and equal to one for $v/d\ge1/5$. Use
$$
           D=c\big((1+v)^{2/3}+v\psi(v/d)\big)
$$
with a fixed small $c>0$. Use the exact straight tube for $\rho\le D$, the exterior for $\rho\ge2D$, and interpolate in the exterior frame on the annulus by replacing $f$ by $1+\chi(\rho/D)(f-1)$ and $a$ by $(1-\chi(\rho/D))a$, with $\chi=0$ up to one and $\chi=1$ from two on. The construction is outside two fixed large end balls. Choose them large enough that the transition always uses the annular frame. At $z=\pm d/2$ the whole narrow transition lies inside a ball. The linking spheres intersect the two charts with exactly the transition of §3 or its reverse. The bounded-radius collars of these spheres have uniform smooth local bounds, converging after translation at either end. The bundles there can be identified using the same two charts and fixed overlap in the annular region. Extend over each ball by §3, using a fixed smooth reference connection and cutoff interpolation of the connection differences in a collar. This gives uniform bounds of every fixed order inside the balls. Set the electric field to zero. Gauss's law holds exactly.

Here are three estimates.

1. **Energy.** The loss from deleting the exponential tail at each $z$ is bounded by $C e^{-\gamma D}$ for some $\gamma>0$, integrable in $z$ with uniform bound. On the transition $1-f=O(\rho^2/v^2)$ and $|df|=O(\rho/v^2)$ by the axis formula. Since $D'$ is bounded, the extra abelian curvature is $O(v^{-2})$. Its squared integral is bounded by a constant times $\int D^2 v^{-4}\,dz$ away from the fixed balls and hence uniformly bounded. The other transition terms are exponentially small. The full exterior Coulomb energy outside the two balls is bounded by the sum of twice the two individual energies there. The caps have bounded cost. Thus the energy is $Td+O(1)$ with the actual straight-tube tension, in both directions of the estimate.
2. **Reading.** On a linking sphere of radius $b\to\infty$ with $b/d\to0$, the transition near the tube is in a polar cone of opening $O(b^{-1/3})$. Integrating the abelian field over the complementary sphere gives $\pm m$ up to $O(b^{-2/3}+(b/d)^2)$ in flux units. The tube's own meridian tends to the same half-turn conjugacy class. The charge here uses the vacuum frame of the punctured sphere, with simultaneous Weyl changes allowed.
3. **Duration.** There is an exact straight cylinder of both length and radius at least $\epsilon d$ in the middle for some $\epsilon>0$. Its local domain of dependence contains a shorter such cylinder for times $|t|\le\epsilon' d$ for some $\epsilon'>0$. There the solution agrees up to gauge with the static solution. This uses only smooth finite propagation. In local Lorenz gauge the equations reduce to semilinear wave equations with wave principal part and a homogeneous gauge constraint, so uniqueness on interior cones follows by the usual wave energy estimate. See [Pecher, §1](https://arxiv.org/pdf/1703.01949v9) for the local equations in higher dimensions. One may continue the known static solution inside this domain irrespective of how long the ends stay regular. The statement is local, with no uniform lower bound on a global smooth lifespan asserted.

## 5. The spatial three-form equation

For the gauge contribution to the modified Bianchi identity, see for example [Candelas, de la Ossa, McOrist and Sisca (1.2)](https://arxiv.org/pdf/1810.00879v2#page=3). Absorb the fixed normalization and sign into $S=\mathrm{const}\cdot\operatorname{tr}(F\wedge F)$. The Riemann curvature of the fixed metric is zero. We solve $d\mathcal H=S$ at the level of real spatial forms. The cancellation of the basic mixed integral class in §3 is a separate check.

Outside the end balls $S$ is closed and has zero projection on internal harmonic forms at every external point. Indeed its internal forms involve only $dx_1,dx_2$, since the block frames, transition maps and abelian generator on the cover depend internally only on these two coordinates. Internal degree zero is impossible in three external dimensions. The flat harmonic forms are parallel, and none of $dx_1,dx_2,dx_1\wedge dx_2$ is invariant under both screws. In the pure exterior $S$ vanishes. This argument also covers the nonlinear annular interpolation.

On the complement of the balls use the vertical homotopy
$$
              h_M=d_M^*\Delta_M^{-1}(1-\Pi_M)
$$
with the graded product sign, where $\Pi_M$ is fiber harmonic projection. It satisfies $d h_M+h_M d=1-\Pi_M$. Thus $\mathcal H=h_M S$ works there. Its straight-tube norm per length is finite since $h_M$ is bounded on $L^2$ by the positive spectral gap away from the kernel. Its squared norm integrated over the finite segment is that straight value times $d$ up to $O(1)$, by exponential decay and the bounds of §4. The purely abelian deformation alone has zero curvature square on the three external coordinates.

Cut this primitive off through a collar of each ball. The residual closed four-form is supported in the interior of an enlarged fixed ball times $M$. Its compact-support cohomology obstruction lies in
$$
       H^4_c(\mathring D^3\times M,\mathbb R)=H^1(M,\mathbb R)=0 .
$$
There is a compact primitive with bounded norm uniformly in $d$. In detail, on this residual form apply the same vertical homotopy, preserving the external support. The harmonic remainder is a finite sum of closed compactly supported external forms times a fixed harmonic basis. Their external degrees are below three since the degree-one internal space is zero. A closed compactly supported zero-form is zero. In positive degrees below three use the compact Poincaré homotopy on a fixed larger box. For instance integrate out one coordinate at a time, subtracting its total integral times a fixed unit-integral bump before taking the antiderivative. The remaining term is the bump form wedged with the fiber integral in one fewer dimension. This gives a bounded operator on these uniformly smooth compact families. This proves the asserted end estimate.

For the infinite straight tube one can also require co-closure by using $d^*(\Delta_{\mathbb R^2}+\Delta_M)^{-1}S$ on $\mathbb R^2\times M$. The inverse is bounded on the complementary internal subspace and commutes with $d$ there. The resulting form has finite squared norm by the gap. None of this includes its force on the gauge field and metric.

## 6. Interpretation and checks

The [checks](checks/quarter_flux.py) verify the clock and shift lifts, averaging, charge and degree arithmetic, embedding index, four electric characters, and the sign and normalization of the exterior field. The elliptic arguments, gluing and propagation estimates require analytic review.

The four half rotations have image of order eight on the root lattice. A weight pairing integrally with all of them must be in $2\mathbb Z^4$, and [the untwisted witnesses](centerless.md) work on every such weight. This is an explicit way a **noncentral** magnetic measurement could account for the missing one-string states despite a trivial connected center. No quotient by the center could produce these characters. The fields are classical configurations of the ordinary gauge sector. Their existence alone gives no theorem that an endpoint has a quantum sector, that a freely evolving defect has a protected reading, or that the interacting spectrum realizes the required bound.
