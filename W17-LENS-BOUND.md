# W17 · A tension bound from worldsheets away from the fixed points

27 December 2026 · [Worldsheet input](W17-WORLDSHEET.md) · [Magnetic measurement](W17-WILSON-MEASUREMENT.md) · [Audit](W17-LENS-AUDIT.md)

An order-three magnetic class at one occupied site can be tested in a smooth internal annulus. The ordinary heterotic anomaly there forces a quantitative alternative. There must be gauge or gravitational curvature, three-form energy at the cutoff scale, or a sufficiently large region where the ordinary description fails. The estimate requires neither an integral brane current nor a bound on the width or number of components of that region.

This revisits the [bounded-width estimate](W17-ENDPOINT-SUPPORT.md) and the [spreading construction](W17-CAPPED-EXIT.md). In the latter one was free to insert a compensating differential character. We now require ordinary worldsheet anomaly cancellation outside a closed set and measure how large that set must be.

## 1. The local estimate

Use [the two worldsheet probes](W17-WORLDSHEET.md) on the link
$$
 M=S_r^2\times A_R,\qquad A_R=\{R\le |w|\le 2R\}/(\mathbb Z/3).
$$
Take $2R$ below the radius of the flat cone chart at one of the six occupied RR sites. The annulus is smooth with links $L=S^3/(\mathbb Z/3)$. Conjugate the second complex coordinate to make the deck action scalar. Use the product metric.

Let $\check a$ be a smooth differential character on $M$ of curvature $Q$ with
$$
 a=c(\check a)=k\,\eta\,y\in H^4(M;\mathbb Z),\qquad k=\pm1\bmod3,     \tag{1}
$$
where $\eta$ integrates to one on the external sphere and $y\in H^2(L;\mathbb Z)$ is the order-three class of the covering character. Indeed $H^4(M;\mathbb Z)=\mathbb Z/3$ by Künneth. In the RR clutching sector $m=e_3+e_6$ the mixed gauge coefficient is $m\cdot(S_0+iS_1)=i\bmod 3$ at a column $i=\pm1$. The unshifted block and product tangent bundle have zero mixed coefficient. We need the **net** (1) and work directly in ordinary cohomology. See [the second-wall test](W17-SECOND-WALL.md) for fields defined only on the free region.

Let $Z$ be closed in $M$, possibly thick. Outside $Z$ require a smooth three-form $H$ with $dH=Q$ and
$$
 \check a(B)=\int_B H\pmod{\mathbb Z}                                 \tag{2}
$$
on the indicated worldsheet probes avoiding $Z$. The character and its curvature are defined across $Z$ and the cost below counts that curvature. We remove this extension cost in §4 by a different alternative.

For $0<h\le\min(r,R)$ define
$$
 D_h(Z)=\inf\sum_j \min\{\rho_j^3/h,\rho_j^2\}
$$
over countable covers by metric balls of radii $\rho_j$. This quantity has units of area. It penalizes a thick set according to its covering sizes and can be zero for a two-dimensional sheet.

**Theorem.** There are universal constants $c,C>0$ such that, writing $N$ for the $Ch$ neighbourhood of $Z$ in $M$,

$$
 \boxed{\quad
 c R^2\ \le\
  \int_{N} |Q|\,dV
  +h^2\int_{N\setminus Z}|H|^2\,dV
  +D_h(Z) .\quad}                                                     \tag{3}
$$

This also holds with comparison constants for a uniformly comparable metric, retaining the indicated product tests. Both integrals may be enlarged to the whole link and its regular part respectively.

## 2. Proof

Pick the internal radius $s\in[R,2R]$ with density proportional to $s^3$, rotate the projected hemisphere $\Sigma$ by Haar $U(2)$, and rotate the external sphere independently by Haar $SO(3)$. Each parameter point of $C=S^2_r\times\Sigma$ is uniform in $M$. One can take a fixed internal parameter domain of radius $R$ and account separately for the bounded distortion $s/R\in[1,2]$. The boundary of $C$ is $3\Gamma$ with $\Gamma=S_r^2\times\gamma$, where $\gamma$ traverses the projected Hopf circle once. These are identities of chains with suitable subdivisions, including multiplicities.

Partition each two-dimensional parameter factor into cells of diameter $O(h)$, area comparable to $h^2$, with a bounded number of edges of length comparable to $h$. Use uniformly bi-Lipschitz rescalings of squares. The external sphere uses radial projection of subdivided cube faces. Split the hemisphere into three equal sectors so the three boundary arcs match. Stereographic projection from the opposite pole takes each sector to a planar circular sector. The two halves of the arc and the two radii give four boundary segments. Map a square boundary to these by arclength on each segment and cone from interior points of the two convex domains. The positive inradii give bounded Lipschitz constants both ways on these fixed shapes. Use the same subdivision number on adjacent sectors. Further triangulation gives piecewise smooth chains.

Take product four-cells $D$. Suppose all their three-faces miss $Z$. Their union contains $\Gamma$. The [worldsheet identities](W17-WORLDSHEET.md) give
$$
 n_D=\int_D Q-\int_{\partial D}H\in\mathbb Z,\qquad
 \sum_D n_D=\int_C Q-3\int_\Gamma H=k\pmod 3 .                        \tag{4}
$$
Indeed for a real lift $u$ of the character, the characteristic cocycle is $I_Q-\delta u$ with $I_Q$ integration. Its value on $C$ modulo three is $k$, by evaluating the Bockstein on $\partial\Sigma=3\gamma$. Equation (2) on $\Gamma$ allows the substitution of $\int_\Gamma H$ for $u(\Gamma)$ in (4). Keeping the factor three is essential.

At least one cell has $|n_D|\ge1$. A cell missing $Z$ has $n_D=0$ by Stokes. Hence the nonzero cell lies inside $N$. Either its $|Q|$ integral is at least $1/2$, or its boundary has $|H|$ integral at least $1/2$. In the second case Cauchy–Schwarz and the $O(h^3)$ boundary volume give $h^3\int_{\partial D}|H|^2\ge c_0>0$. Therefore the indicator of a skeleton missing $Z$ is bounded by
$$
 C_1\left(\sum_D\int_D \mathbf{1}_{N}|Q|
  +h^3\sum_D\int_{\partial D}\mathbf{1}_{N\setminus Z}|H|^2\right).
$$

### Averaging and exceptional sets

The total four-volume of parameter cells is $O(r^2 R^2)$ and the total three-volume of faces is $O(r^2R^2/h)$. The target has volume comparable to $r^2R^4$. Consequently expected integrals of a nonnegative density over all cells and over all faces are bounded respectively by

$$
 C_2 R^{-2}\int_M f,\qquad C_2 R^{-2}h^{-1}\int_M f .                 \tag{5}
$$

Integrate over the rotation and radius parameters first. No trace inequality for a prescribed surface is needed.

For a ball of radius $\rho\le h$ a hit by a face places at least $c_1\rho^3$ of parameter three-volume in the double ball, by the shape bounds even at corners. By (5) and the six-dimensional volume bound $C_3\rho^6$ the probability is at most $C_4\rho^3/(hR^2)$. For $h\le\rho\le\min(r,R)$ a hit by the full four-probe places at least $c_1\rho^4$ of parameter four-volume in the double ball, using the unsubdivided product. Thus the probability is at most $C_4\rho^2/R^2$. If $r<\rho<R$, bound the target ball volume by $C_3r^2\rho^4$ and the parameter volume at a hit below by $c_1r^2\rho^2$ to get the same result. For $\rho\ge R$ use the trivial probability bound. Enlarging the double ball by a fixed factor if necessary has no effect on these constants.

Apply the union bound to any cover and take its infimum. Adding the hit probability to the averaged estimate on the good event gives (3).

## 3. Consequences with and without a cutoff

**Thin supports.** If $Z$ has zero three-dimensional Hausdorff measure, $D_h(Z)=0$ for every $h$. If $Q$ is integrable and $H$ square integrable then the other terms of (3) tend to zero as $h\to0$. Thus this thin, finite bare energy scenario is impossible. The [independent distributional argument](W17-WORLDSHEET.md) gets a stronger exponent on two-dimensional supports.

**Thickening a surface.** If $Z$ is covered by at most $A/\epsilon^2$ balls of radius $\epsilon\le h$, then $D_h(Z)\le A\epsilon/h$. For a family of uniformly regular sheets of bounded area this gives an inverse-square loss in the exterior three-form integral at small thickness unless the gauge or gravitational term concentrates, or the charge condition changes. More precisely take $h=K\epsilon$ with $K$ fixed so large that $A/K<cR^2/2$. Either $\int_{N}|Q|\ge cR^2/4$ or the three-form cost is at least $cR^2/(4K^2\epsilon^2)$ for sufficiently small $\epsilon$.

**A finite resolution.** For $h\le\min(r,R)$ a maximal $h$-separated set in $Z$ gives
$$
 D_h(Z)\le C_5 h^{-4}\operatorname{vol}_6(N_h(Z)).
$$
Indeed the disjoint half-radius balls have volumes bounded below by $c_2 h^6$ even against the boundary of the annulus. Consequently for fixed resolution $h$ it suffices to count a volume cost in a neighbourhood of the set where ordinary anomaly cancellation fails. This allows arbitrary geometry, changing multiplicity and unbounded physical width.

For endpoints at separation $L>2r_c$ apply (3) to the two disjoint spherical shells $r_c<r<L/2$ about the two ends. Assume (1) and (2) on almost every link, with the sign at the second end reversed and $0<h\le\min(r_c,R)$. A direct sufficient condition for linear confinement in this charge sector is
$$
 E_{\mathrm{pair}}+E_0 \ \ge\
 \kappa\sum_{\mathrm{ends}}\int_{r_c}^{L/2}
 \left(\int_M |Q| + h^2\int_{M\setminus Z}|H|^2 +D_h(Z)\right)dr,
 \qquad\kappa>0 .                                                      \tag{6}
$$
It follows that $E_{\mathrm{pair}}\ge c\kappa R^2(L-2r_c)-E_0$. The integrals in (6) are tangential. Radial coarea and deletion of radial components suffice for a positive kinetic comparison in the flat product, since $|Q|$ is controlled by a fixed constant times the corresponding curvature squares. One may instead use a measurable upper bound for $D_h$ such as the volume expression, or the outer integral. The volume of the full spatial $h$-neighbourhood controls the integrated link volume by inclusion. The estimates add for the six disjoint annuli if the comparison counts their sum. Missing radii cost their length in this argument. Neither a positive cost of arbitrary excisions nor a lower comparison of a subtracted gravitational energy with these terms follows from the topology.

## 4. A test that needs no curvature in the holes

Suppose the nonzero *reference* integral class (1) restricts to zero on $M\setminus Z$, as required for an ordinary integral Bianchi trivialization there if this is the total class. No ambient extension of the **fields** is needed. Then every four-probe $C$ must hit $Z$, by the pairing in (4) on the mod-three cycle. Use the four-dimensional hit estimate at every radius, independently of the mesh, to get
$$
 \boxed{\quad \mathcal H^2_\infty(Z):=\inf\sum_j\rho_j^2\ \ge\ c_3 R^2 .\quad} \tag{7}
$$
Thus even the covering area, without counting any multiplicity, must be large. The bound applies to arbitrary closed sets. A relative failure of the gauge extension can instead change the premise about the reference class.

Equivalently, if $Q$ extends but only the worldsheet conditions are assumed on the complement, a four-probe missing $Z$ would have $\int_C Q=3\int_\Gamma H$ by Stokes, contradicting the same nonzero pairing. This gives (7) as well. For thin geometric sources the [earlier area theorem](W17-AREA.md) gives sharper constants and detailed minimization in its own class.

Suppose for example that the anomalous region sits in the projection of a closed spatial support $P$ in seven dimensions or in the product with a compact interval. If it is possible to use (7) for almost all $r$, then even the three-dimensional Hausdorff **content** of $P$ in fixed product units is at least $c_4 R^2(L-2r_c)$ for $L\ge 4r_c$, using either end. To see this, use a cover by balls of radii $\rho_j$. The projection of a ball meets at most $2\rho_j$ of radial length. In each spherical section its diameter in the intrinsic product metric is at most $C\rho_j$ by the chord-arc inequality and the uniform annular metric comparison (use the product annulus as internal domain). Apply (7) and integrate the covering sum to get the assertion. This proof makes no rectifiability assumption on the projected carrier. A uniform positive price on covering content, for instance through physical area and a tension bound, suffices.

## 5. A direct eleven-dimensional bound, including wall contact

Let $I=[0,d]$ be the physical interval. Assume product geometry and work on $\widehat M=I\times M$ with the interval first. Use a normalized degree-four differential character on $\widehat M\setminus P$ with closed curvature $G$, where $P$ is a closed defect set that may meet the walls. Subtract a fixed vacuum with the same gravitational shift so the difference is an honest character. Alternatively use doubled characters throughout since replacing $k$ by $2k$ preserves the nonzero residue modulo three. At the two walls require smooth ambient characters $\check b_d,\check b_0$ on $M$, agreeing with the restrictions where defined, such that

$$
 \check b_d-\check b_0=\check a,\qquad Q_i=R(\check b_i).
$$

Choose the interval orientation accordingly. In the parity prescription for the two walls the normalized classes are $a_1-\lambda/2$ and $\lambda/2-a_2$, before the indicated subtraction or doubling. See [Diaconescu, Freed and Moore, §12](https://arxiv.org/abs/hep-th/0312069) and [Freed and Moore, §5.3](https://arxiv.org/abs/hep-th/0409135). These are ordinary boundary data away from singularities. They are hypotheses on the free annulus, not an extension of the seven-plane quantum theory through a corner.

For $h\le\min(r,R,d)$ put $\widehat N=N_{Ch}(P)$ in the product metric, and use the same definition of $D_h$ with balls in that product. For every fixed $1\le p<\infty$ one has

$$
 \boxed{\quad
 c_p R^2\ \le\
 \sum_{i=0,d}\int_{\widehat N\cap M_i}|Q_i|
 + h^{4p-5}\int_{\widehat N\setminus P}|G|^p
 +D_h(P),\quad}                                                       \tag{8}
$$

where $M_i$ denotes the indicated wall, all measures are induced volumes, and $c_p>0$ is independent of $d$. In particular the coefficient at $p=2$ is $h^3$. Using only $H=\int_I G$ in (3) would instead cost $d h^2$ and would project the entire exceptional set.

**Proof.** Use the previous four-cells and an independent interval partition of mesh comparable to $h$. Put $n=\lfloor d/h\rfloor$. If $n\ge2$, perturb each interior vertex of the equal partition independently and uniformly by at most $d/(4n)$ in either direction. Lengths remain between $h/2$ and $3h$ and the expected interior vertex counting measure is bounded by $C\,ds/h$. For $n=1$ there are no interior vertices.

For a five-cell $J\times D$ with $J=[s_-,s_+]$, count as tested faces the lateral part $J\times\partial D$ and any end face at an interior partition vertex. Do **not** require the four-dimensional wall faces to miss $P$. If the tested faces avoid $P$, set
$$
 m_{J,D}=\int_D Q_{s_+}-\int_D Q_{s_-}
               -\int_{J\times\partial D}G ,
$$
where $Q_s=G|_{M_s}$ at interior vertices and $Q_i$ on an actual wall is the ambient form. These numbers are integers. Evaluate the bulk character on the boundary of $J\times\partial D$, which lies entirely on the tested part. Its two values on $\partial D$ are the integrals of the indicated end curvatures modulo one. At a wall one uses the boundary character to fill $\partial D$, even if $D$ itself hits a defect. This is how contact enters the calculation.

With all tested faces good, the sum telescopes to
$$
 \int_C(Q_d-Q_0)-3\int_{I\times\Gamma}G \equiv k\pmod3 .
$$
Indeed the cylinder over $\Gamma$ is among the tested faces and $\int_{I\times\Gamma}G=\check a(\Gamma)\bmod1$. The cochain argument of (4) applies. At least one integer is nonzero. Stokes makes it zero on any five-cell missing $P$. For the selected cell either the wall terms cost an absolute constant in $L^1$ or the tested faces cost at least $c_p h^{-4(p-1)}$ in the integral of $|G|^p$, by Hölder on total four-volume $O(h^4)$. The whole cell lies in $\widehat N$.

The wall terms average as the cells in (5). The vertical faces use the second estimate of (5) integrated over the interval. Interior horizontal faces use the first estimate times the expected counting density $C/h$ of vertices. Thus the tested faces together have expected measure density at most $C/(R^2 h)$. The net power is $4(p-1)-1=4p-5$. For a ball of radius $\rho\le h$ a tested-face hit places at least $c\rho^4$ of parameter four-volume in an enlarged ball with ambient seven-volume at most $C\rho^7$. For larger balls forget the interval and use the previous full four-probe hit bound on the projection. This gives the same two costs in $D_h$, proving (8).

For support of locally finite two-dimensional Hausdorff measure in the link product and smooth wall characters the argument excludes $G\in L^{5/4}$ across that support, by shrinking $h$ and absolute continuity. For supports covered by at most $A/\epsilon^2$ balls of radius $\epsilon$, with fixed $A$, take $h=K\epsilon$ as in §3. Then either the wall curvature term stays above a positive constant, or $\int |G|^2\ge c'\epsilon^{-3}$ for sufficiently small $\epsilon$. This order agrees with the normal flux calculation $\int_\epsilon^1 b^4(b^{-4})^2\,db$ in five transverse dimensions. The estimate is local and makes no assumption of spherical symmetry of the carrier. At fixed resolution one can use $D_h(P)\le C h^{-5}\operatorname{vol}_7(N_h(P))$ and integrate as in §3.

## 6. What this rules out

The [prescribed flat compensator](W17-CAPPED-EXIT.md) changes the phase on $\Gamma$ by a nontrivial third of a turn. A quantized shift of an ordinary three-form period cannot implement it. The [diffuse exterior](W17-DIFFERENTIAL-EXIT.md) changes the differential Bianchi law where its source curvature is supported. With bounded gauge and three-form costs and a fixed flat gravitational background, (3) requires a region of failure of ordinary cancellation of extensive integrated covering size. The formula for that source never charged for this failure. Neither example establishes a cheap channel in the ordinary worldsheet or interval description.

These are statements about a **specified charge sector**. The [open return field](W17-WALL-CAP.md) can look like a monopole outside a thin angle with zero absolute magnetic class. A measured charge on a closed free probe, an extension of a punctured bundle, a physical choice of localized sector and the energy of a renormalized defect are distinct inputs. No estimate here constructs a physical endpoint or rules out every other way of defining its charge.

AI-generated research note. Internal checks only.
