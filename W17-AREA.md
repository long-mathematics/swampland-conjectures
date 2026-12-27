# W17 · A geometric barrier at the Reece–Rudelius orbifold

26 December 2026 · [Paper II](papers/heterotic-fivebranes.tex) · [Smooth relative](papers/w17-torsion-fivebranes.tex) · [Audit and priority](W17-AREA-AUDIT.md)

**Result.** In the flat singular quotient itself the oppositely wrapped fibre pair is a strict local minimum of internal area at **every** aspect ratio. It is the unique global minimum in its homology class for $L_1/L_2\ge4/3$. For $L_1/L_2<\sqrt3/4$ we give a cheaper representative in the same class. In this latter regime there is a quantitative barrier even to decay to another wrapped configuration.

This is a result for integral geometric sources with the leading volume action. The existence of the source as a physical brane is a separate question. In particular, Paper II's uncorrected tensor equation would exclude it. The result does not assume that the smooth mapping torus result continues through a singular limit.

## 1. Sector and normalization

Put $T_i=\mathbb C/L_i\mathbb Z[\omega]$, $\omega=\exp(2\pi i/3)$, and
$$
 X=(T_1\times T_2)/\langle(\omega,\omega^{-1})\rangle,\qquad
 B=\operatorname{area}(T_2)/3=L_2^2/(2\sqrt3).
$$
Use the coarse quotient with its flat length metric. Label the three fixed points in each torus by $0,+,-$, choosing opposite nonzero points. Write $D_i$ for the image of $\{i\}\times T_2$ with complex orientation. The reference cycle is $C=D_+-D_-$, of area $2B$. Permutations and reversal cover every nonconstant affine character $a+bi$ in Paper II. The two fixed columns with opposite signs are exactly the zero and pole of its root line upstairs. This identifies the candidate source, without identifying coarse homology with the full physical charge group.

Take finite oriented piecewise smooth integral surface chains, with cancellation, in $[C]\in H_2(X;\mathbb Z)$. One can use piecewise analytic triangulated chains with regular cuts throughout. We require the usual slicing and Stokes formulas, finite loop decompositions at almost all cuts, and well-defined link cycles (for instance conical near the nine sites). Allow multiplicity, reconnection, and passage through the singularities. All area statements concern the reduced cycle. Extra coincident opposite sheets only increase the unreduced cost.

Three times each $D_i$ is homologous to the same generic fibre by sweeping along a path in $T_1$ and projecting the product with $T_2$. At a site the relative local group is $\widetilde H_1(S^3/\mathbb Z_3)=\mathbb Z/3$. The oriented fibre gives a generator, since its lifted link covers the quotient circle with degree three. Thus $[C]$ has exact order three. Its link residues are $+1,-1,0$ in the respective columns, using the fibre orientation as generator. In particular a modification confined to disjoint contractible cone caps cannot erase this class.

## 2. A global lower bound by slicing the second torus

Let $x=L_1/L_2$. Every representative $S$ satisfies
$$
 \frac{\operatorname{area}(S)}{2B}\ \ge\
 \begin{cases}
 1-(1-3x/4)^2,&0<x<4/3,\\
 1,&x\ge4/3.
 \end{cases} \tag{1}
$$

**Proof.** Project to $Q=T_2/\mathbb Z_3$. In the plane the lifts of the three marked points form a triangular lattice of spacing $L_2/\sqrt3$. Its Voronoi hexagons have inradius $h=L_2/(2\sqrt3)$ and side $L_2/3$. In $Q$ there are three cells, each a hexagon modulo rotation. Slice a cell by concentric homothetic boundaries of inradius $s\in(0,h)$. The inradius coordinate has gradient one off the ridges. The perimeter downstairs is $P(s)=4s/\sqrt3$.

Over this circle the ambient space is a mapping torus of $T_1$ with monodromy $\omega^{\pm1}$. The intersection of $S$ with it has the same homology class there as the intersection of $C$. Indeed, intersect a bounding three-chain for $S-C$ with the same regular hypersurface. Equivalently use the connecting map for the cover by the two sides with a collar. The class is the difference of the two fixed-point sections. In
$$
 H_1=\mathbb Z\oplus \mathbb Z[\omega]/(1-\omega)\mathbb Z[\omega]
$$
it has winding zero and nonzero torsion. To see the second assertion, lift a fixed point $p$ to the plane. Its section differs from the origin section by the translation $(1-\omega^{\pm1})p$ modulo $(1-\omega)L_1\mathbb Z[\omega]$ in length coordinates. This distinguishes all three points.

If any loop winds around the base, the sum of absolute windings is at least two. Otherwise a loop must carry nonzero fibre translation, of length at least $L_1$ in the product cover. Thus the total slice length is at least $\min(2P(s),L_1)$. Coarea gives
$$
 M:=\operatorname{area}(S)\ge 3\int_0^h\min(8s/\sqrt3,L_1)\,ds,
$$
which is (1). In the sharp range equality forces two opposite unit windings at almost every slice, with zero $T_1$ velocity. Equality in coarea also forces the horizontal radial direction to be tangent. No area can remain over the ridges or cell walls. Hence the tangent plane is horizontal almost everywhere. In a flat product chart a closed horizontal chain is locally a sum of constant sheets (the two distributional derivatives of its multiplicity measure along the base vanish). Continuing over the punctured base gives monodromy orbits. Nonfixed orbits cost $3B$, and the link residues determine the two fixed sheets uniquely. This proves uniqueness, including the threshold where the tie occurs only at the outer cut.

## 3. A cheaper cycle for a thin first torus

Choose a shortest segment $p$ from $-$ to $+$ in $T_1$ and put $P=p-\omega p$. In $T_2$ take the two straight paths $q_\pm$ from zero to the opposite marked points with opposite displacement vectors. Project
$$
 P\times(q_++q_-)
$$
as a chain, **without** dividing its area by three. The boundary cancels because over every marked endpoint the paths $p,\omega p$ project identically. At an outer endpoint and an end of $p$ the two corner arcs join in the link to a generator: lifting the joined path goes from a direction in the second plane to its rotation by one deck step, via the common first-plane ray after identifying the two rectangles. The sign reverses at the other end of $p$. At zero the boundary coefficient is $-2$, congruent to one. Thus after an overall orientation choice the links agree with $C$.

For precision, the corner calculation uses the product boundary sign at each end. Changing the ray of $q$ rotates both arcs together and does not change the deck step. There are no other singular corners. Rationally the projected class is zero: invariant constant two-forms compute real cohomology by finite-group averaging on the torus. Pure forms vanish on the rectangles and mixed periods cancel by the opposite displacements. Finally the complement of small open cones has torsion-free $H_2$: it embeds on $H_2$ into the K3 resolution by Mayer–Vietoris since the links have zero integral $H_2$. Its $H_2$ also injects into $H_2(X)$ by the same argument. Exactness therefore makes the link map injective on torsion. This proves equality of integral classes.

The area is at most $4L_1L_2/3$, strictly below $2B$ for $x<\sqrt3/4$. No claim is made about the exact transition point.

## 4. Local barrier for every shape

Let $d$ be distance in the first torus to the nearer of the two occupied fixed points. Set
$$
 w=L_1/(8\sqrt3),\quad \lambda=\min(2\pi w/3,L_2),\quad
 e=\min(w^2,\lambda w/4,B/4),\quad
 \delta=\min(e/16,ew^2/(32B),\lambda^2w^2/(48B)).
$$
Let $\Omega$ be the oriented area form of $T_2$ and $\chi$ equal the reference sign on each disk $d\le2w$, tapering linearly to zero at $3w$ and zero beyond. Use
$$
 F(S)=\int_S\chi\,\Omega,\qquad E=M-\int_S|\Omega| .
$$
The absolute value means the absolute density on the tangent plane. The form descends in orbifold charts and the integral ignores the isolated points. In particular $F(C)=2B$.

**Barrier theorem.** If $F\ge2B-e/2$ and $M\le2B+\delta$, then
$$
 M\ge2B,\qquad E\le 2(M-2B),\qquad F>2B-e/4. \tag{2}
$$
Equality $M=2B$ forces $C$. Consequently every path continuous in $F$ from $C$ to a cheaper cycle must exceed $2B+\delta$. The same holds for escape to $F\le2B-e/2$.

**Cut estimate.** Write $m(r)$ for area outside the two disks of radius $r$ and $l(r)$ for total slice length. For $w\le r<4w$ the disks are embedded and disjoint. If $l(r)<\lambda$, each slice loop is null in the corresponding boundary mapping torus: any base winding costs at least $2\pi r/3$, any residual translation at least $L_2$. Cap the loops on that boundary. Lift a loop to $\mathbb R\times\mathbb R^2$ and fill its planar projection with signed area bounded in absolute value by length squared over $4\pi$ (planar isoperimetry with winding, or Wirtinger's inequality). Extend the real angular coordinate over the disk. Only projected area enters. Total absolute error in the **integrals** is at most $l(r)^2/(4\pi)$.

Each capped chain is in a disk bundle quotient retracting by radial contraction onto $D_i$. Its degree there is $\pm1$ modulo three by the link at any one site of the column. Its $\Omega$ integral is this integer times $B$ by projection to $Q$. Thus
$$
 2B\le M-E+l(r)^2/(4\pi),\qquad
 2B\le M-m(r)+l(r)^2/(4\pi). \tag{3}
$$
For an annulus of width $w$ and area $m$ on the chain, some regular cut has
$$
 l(r)^2\le 2mE/w^2. \tag{4}
$$
Indeed the tangential gradient of $d$ has squared norm at most $1-J^2\le2(1-J)$ where $J=|\Omega|$ on a unit tangent bivector. A unit tangent in the steepest direction has horizontal projection of length at most $\sqrt{1-|\nabla_S d|^2}$. Apply coarea and Cauchy–Schwarz. Also the mean length is at most $m/w$, so one may use the smaller of the two mean bounds.

**Bootstrap.** Since $m(3w)\le M-F<e$, a cut between $3w$ and $4w$ has $l<\lambda$ and $l^2\le2eE/w^2$. By (3),
$$
 (1-e/(2\pi w^2))E\le M-2B.
$$
This proves the first two estimates. Now cut between $w$ and $2w$. By (4), $l^2\le12B\delta/w^2\le\lambda^2/4$. The cap error $u=l^2/(4\pi)$ is at most $3e/(32\pi)$. The two capped degrees have absolute sum at most $(M+u)/B<3$, so each is the prescribed signed unit. The signed contribution inside the cut is at least $2B-u$ and $m(r)\le\delta+u$. Hence $F\ge2B-\delta-2u>2B-e/4$. At equality in mass use horizontality as in Section 2. This proves (2).

## 5. What the barrier costs and what it cannot decide

For a piecewise smooth interpolating three-chain in $[a,b]\times X$ with continuous marker and regular slices in this class, write $v(t)$ for volume per unit parameter. Assume an absolutely continuous marker and ordinary coarea disintegration (for example a smooth sweep without horizontal slabs). Stokes and $|d\chi|\le1/w$ give
$$
 v(t)\ge\sqrt{M(t)^2+w^2|F'(t)|^2}.
$$
Indeed the time-containing and purely internal parts of the unit tangent three-vector have complementary squared norms. Integrate their norms with the coarea weight and use the triangle inequality. On a crossing of the forbidden marker band, the excess over $2B$ per unit parameter therefore integrates to at least
$$
 \frac{we}{4}\sqrt{1-\left(\frac{2B}{2B+\delta}\right)^2}.
$$
This follows by supporting the Euclidean norm with a unit vector of first coordinate $2B/(2B+\delta)$. It is an interface cost for the volume action, not a bounce exponent. Multiplication by the fivebrane tension gives the cost per spectator volume. For fixed shape the area gap scales quadratically and the interface bound cubically in internal length.

**Robustness to excision.** Remove disjoint open metric balls of radius $\rho$ about the sites. Fix $\rho<R<\min(L_1,L_2)/(2\sqrt3)$. Allow arbitrary boundary length on the new links, and assign zero cost to everything inside. Collapse each boundary to its site, linearly stretching the radial coordinate on $[\rho,R]$ to $[0,R]$, and use the identity elsewhere. The resulting map $p$ has local length distortion at most $K=R/(R-\rho)$ since the angular factor is at most one. For a relative surface $S'$ whose collapsed class is $[C]$,
$
 M(S')\ge K^{-2}M(p_*S').
$
Here boundary curves become points, equivalently one first attaches cones and then collapses them. This also works on a resolution with arbitrary interiors, provided the exterior has the indicated metric and all added pieces collapse to their respective sites. If the exterior metric dominates $c^2$ times the flat metric, multiply the bound by $c^2$. No estimate on cap perimeter, multiplicity or the intrinsic cost of a cap enters.

In particular the truncated pair maps to $C$. At a crossing in the marker of the collapsed chain the exterior area alone exceeds $K^{-2}(2B+\delta)$ for the flat exterior. This exceeds the full uncut pair area whenever $\rho/R<1-(1+\delta/(2B))^{-1/2}$. At fixed aspect ratio this allows a fixed microscopic cutoff at sufficiently large scale. The statement compares exterior areas. Core energies or couplings of either sign in the **difference** of actions still require control. Charge transfer that changes the collapsed class is outside this argument.

**Wall test.** On the second RR wall let a smooth equivariant $E_8$ bundle on $S^2\times T_1\times T_2$ have the vacuum (trivial) stabilizer action at each fixed site over one external basepoint. On the whole connected $S^2$ over each site the action stays trivial: an order-three element cannot move continuously out of the identity component of the order-three locus. The bundle there descends from $S^2$. Its degree-four characteristic class restricts to zero on $S^2\times B\mathbb Z_3$. It cannot absorb the nonzero mixed site coefficients $[S^2](a+bi)y$ of the pair by itself, where $y$ generates degree two on the classifying space. This argument allows non-Cartan smooth bundles. On wall one the stabilizers are nontrivial and Paper II supplies a gauge concentration family.

**Scope.** The proof controls internal geometry. Motion of the pair in the interval can leave $F$ unchanged. Conversion to wall curvature, localized degrees of freedom or fractional sources need not give a path of cycles at all. In particular the smooth-wall test does not rule out singular wall events. At an RR site the unshifted tensor residue of Paper II is still $2y^2$. Neither the area bound nor the existence of a coarse chain cancels it. A physical proof needs the fixed-plane theory and its inflow, stabilization against motion to the first wall, and a dynamical endpoint. A disproof would have to exclude alternative carriers as well. The confined-monopole conjecture remains open.

AI-generated research note. Internal verification only.
