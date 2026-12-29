# Stationary arms at the optimal escape threshold

**29 December 2026.** Continue with the [base sweep](dual-sweep.md) in the shrinking-circle regime $\lambda\asymp\epsilon$. Fix a sufficiently small positive $\epsilon$. A cycle in the slice $Y$ of class $u=[T^{-1}D-D]$ has vertical end reading $1/a$ and bounds in $Z$. Let $w(C)$ be the infimum of the maximum mass along flat-continuous paths of integral four-cycles from $C$ to zero in $Z$, using a supremum along each path. Define
$$
     w=\inf\{w(P):P\subset Y,\ [P]=u\},\qquad
     m(B)=\inf\{\mathbf M(P):P\subset Y,\ [P]=u,\ w(P)\le B\}.
$$
Here $P\subset Y$ means a cycle supported in the fixed slice. The sweep proves $w\asymp\epsilon^3$. We obtain the following conclusions in this same volume model.

* The infimum defining $w$ is realized by a stationary integral current with nonnegative second variation in the full $Z$.
* For every $B>w$ there is a local mass minimum $P_B$ in $Z$ with $[P_B]=u$ in the slice and
$$
            \mathbf M(P_B)=m(B)<w\le w(P_B)\le B.                    \tag{1}
$$
  Thus one arm has both a positive escape barrier at fixed metric and an escape path with maximum mass arbitrarily close to the best threshold if we choose $B$ close enough to $w$.
* $P_B$ admits smooth connected embedded approximations in $Y$ whose escape thresholds are exactly $w(P_B)$ and whose masses converge to $m(B)$. Each admits a smooth embedded cap in the product with three external directions.

Attainment by a starting cycle does not assert attainment by a path. We do not identify $m(B)$ with the unrestricted least mass in $Y$, or obtain a uniform positive relative excess as $\epsilon\to0$.

## 1. Local paths with a small mass allowance

We give the interpolation detail because volume could concentrate at points in a minimizing sequence. On a fixed closed Riemannian manifold, for integral cycles of dimension four and any mass bound $L$ and allowance $\eta>0$ there exists $\rho>0$ such that
$$
 \mathbf M(A),\mathbf M(C)\le L,\quad {\mathcal F}(A-C)<\rho
 \quad\Longrightarrow\quad
 \text{there is a flat-continuous path of mass at most }
                     \max(\mathbf M(A),\mathbf M(C))+\eta .          \tag{2}
$$
Here $\mathcal F$ is the integral flat norm. Only paths in this topology are claimed. Use the [compactness, slicing and small fillings](dual-stability.md#1-the-set-of-minimizers-that-can-slide) for the fixed metric.

If (2) fails, pass to two sequences with the same flat limit $A_\infty$, and take subsequences with weak limits of their mass measures. It suffices to connect each sequence to $A_\infty$ within the allowance. Write $A_j$ for one sequence and $\mu$ for its limiting measure.

**Removing concentrations.** Fix a small $\xi>0$. At the finitely many atoms of $\mu$ of mass at least $\xi$, use disjoint normal balls shrinking to the atoms sufficiently slowly that each ball of radius $r_j$ captures the limiting atom mass up to $o(1)$, and each annulus from $r_j$ to $2r_j$ has mass $o(1)$. This follows by diagonal choice at continuity radii. Choose a radius in each annulus with three-slice mass $o(1)/r_j$. Replace the inside by the cone on that slice. There is a path relative to the sphere, given in normal coordinates by contracting the old interior by a factor $t$ from one to zero and attaching the radial part of the cone between radii $t$ times the chosen radius and the original radius. The attachments have mass $o(1)$ by the cone bound. The contracted part has mass at most $(1+o(1))t^4$ times the original interior mass. The path is flat-continuous by the homotopy formula. The final change is flat-small by coning the difference in the small ball.

Call the resulting cycles $\widetilde A_j$. Their limiting mass measure is $\mu$ with the selected atoms deleted. The mass measure of $A_\infty$ has no atoms. Take a finite cover by small inner balls with slightly larger concentric normal balls on which the sum of the two limiting measures is at most $2\xi$. Use continuity radii and make the charts small enough for radial contraction of a four-cycle to have mass at most twice its initial mass.

**Changing one cell at a time.** Choose integral five-chains $H_j$ with $\partial H_j=A_\infty-\widetilde A_j$ and $\mathbf M(H_j)=o(1)$ by flat convergence and small fillings. Partition by the balls, cutting at radii between the inner and outer ones and removing previously assigned cells. Coarea permits cuts with sum of interface masses of $H_j$ tending to zero, since the cover is fixed. Use the restriction boundary formula successively. We may also take cuts with zero mass on the cutting spheres for the two four-cycles.

The replacement on a cell $U$ adds $\partial(H_j\llcorner U)$, a cycle in the larger ball of mass at most $2\xi+o(1)$. This consists of the difference in that cell and small interface terms. Process cells where the mass decreases first, then the rest. After each full replacement the mass is at most the larger total endpoint mass plus $o(1)$, since the accumulated interface errors are bounded by twice the sum of cut masses. Within a replacement add the cycle by expanding it from the center of its ball. This costs at most another $4\xi+o(1)$ in mass. The path ends exactly at $A_\infty$. Lower semicontinuity gives $\mathbf M(A_\infty)\le\liminf\mathbf M(A_j)$. Taking $\xi$ small relative to $\eta$ proves (2).

In particular $w(C)$ is lower semicontinuous for flat convergence. Indeed if a subsequence has bounded thresholds, join its limit to a sufficiently late term by (2) and concatenate with a path to zero. The limit mass is bounded by the lower limit of the thresholds. Also, for $L<B$ there is a fixed flat radius on the mass sublevel $L$ within which any two cycles agree on the test $w(C)\le B$. Use (2) with $\eta<B-L$ in both directions.

Compactness in the slice and continuity of inclusion now give a minimizer of $w$ and a minimizer of $m(B)$ for every $B\ge w$. In particular $m(B)\le w$.

## 2. Isolation below a relaxed budget

Fix $B>w$ and put $m_*=m(B)$. We adapt the [gap argument](dual-stability.md#2-cutting-in-one-unoccupied-interval). We have $m_*\le w<2b_0$ by the powers $\epsilon^3$ and $\epsilon^2$ there. Use $r$ for the coefficient of $D$ in a slice class, and let $\mathcal L_B$ consist of sums of cycles in finitely many distinct slices which satisfy all of the following.

* Each class has $r=0$ and the classes sum to $u$.
* The mass is $m_*$.
* The escape threshold is at most $B$.

This set contains the slice minimizers at budget $B$. Moving any finite list of pieces in the circle coordinate to one slice does not increase mass along the path. The identifications use deck isometries and preserve the classes with $r=0$. Also a cycle in any product band over a proper arc can be projected to one slice by moving all $t$ coordinates linearly to a common value in a lift. This motion is nonexpanding on the band, and the final slice can be moved to the fixed one. As long as the mass is at most $m_*$ these operations preserve the budget test.

No nonzero summand can have arbitrarily small mass. A sufficiently small summand has zero slice homology, and deleting it changes the flat distance by less than the radius in (2) for the budget test at $L=m_*$. Moving the remaining pieces together would then contradict the definition of $m_*$. This bounds the number of pieces at fixed metric and budget. The set is compact by passing to limits of positions and currents in slice charts. The class sum is preserved even at collisions. Lower semicontinuity preserves the budget, and a drop in mass would again contradict $m_*$ after moving the pieces together.

Suppose cycles $C_j$ of mass at most $m_*$ outside this set converge flatly to a member. By (2) the $C_j$ pass the budget test. Cut inside an interval missed by the limiting positions, exactly as in [§2 of the fixed-metric proof](dual-stability.md#2-cutting-in-one-unoccupied-interval). The closed cycles $C'_j$ left in a product band are flat-close to the limit, have projected class $u$ in the band and satisfy
$$
                \mathbf M(C'_j)\le\mathbf M(C_j)-V_j/2
$$
where $V_j$ is the removed mass. Thus $C'_j$ also pass the budget test. Projecting to one slice now gives
$$
              m_*\le\mathbf M(\operatorname{pr}_\# C'_j)
                  \le\mathbf M(C'_j)\le m_*-V_j/2 .
$$
All inequalities are equalities. As before, $C_j$ lies in a product band and its tangential $dt$ vanishes almost everywhere.

Good cuts therefore split it into cycles of additive mass. Any sufficiently small nonzero piece has zero projected homology and can be discarded by the same flat-radius argument, a contradiction after projection of the remainder. Hence the measure of slice positions has finite support. The bound $m_*<2b_0$ excludes any piece with $r\ne0$ since the rest would have opposite nonzero coefficient. This forces $C_j\in\mathcal L_B$, a contradiction.

Consequently this compact set is isolated in the mass sublevel $m_*$. The elements are local minima in the full cycle space. On a small fixed sphere of flat distance about the set the mass has infimum strictly greater than $m_*$ by compactness. Every escape to zero must cross this sphere. If $m_*=w$, a slice representative attaining the optimized width $w$ has mass exactly $m_*$ and belongs to $\mathcal L_B$. Its positive escape barrier would contradict its width. This proves (1).

## 3. An exact optimizing stationary current

Take $B_j\downarrow w$, $B_j>w$, and pass to a flat limit $P$ in the slice of the minimizers $P_{B_j}$. By §1, $w(P)\le w$, hence $w(P)=w$. Since $P$ qualifies at each $B_j$,
$$
             \lim_j m(B_j)\le\mathbf M(P)\le\liminf_j m(B_j) .
$$
The limit on the left exists by monotonicity. This is convergence of the masses as well as of the currents.

For clarity, this convergence suffices to pass both variations under smooth flows to the limit. Take the mass measures on oriented unit simple four-vectors of a subsequence. Any weak limit on that compact bundle has barycenter $P$, by current convergence. Its projection dominates $\|P\|$ and has the same total mass, hence equals $\|P\|$. In the disintegration the mean unit vector has norm one almost everywhere. Strict convexity forces a point mass on the oriented tangent four-vector of $P$. Thus the integrals of any continuous function of point and tangent plane converge. This applies to the first two parameter derivatives at zero of the four-Jacobian of any fixed smooth ambient flow in $Z$.

Each $P_{B_j}$ is a local minimum in $Z$ by §2, so $P$ is stationary with nonnegative second variation. If $m(w)<w$, a cycle attaining $m(w)$ already has a positive escape barrier to zero by definition. The argument permits $m(w)=w$. We only assert strict excess for the relaxed choices in (1).

## 4. Smooth representatives with the same threshold

Fix $P_B$ from §2. On $Y$ its class is nonzero and smoothly representable by a transverse section of the associated complex line. Apply [Almgren, Browder, Caldini and De Lellis, Theorem 1.1](https://arxiv.org/pdf/2411.17678v1) in dimension four and codimension two. This supplies smooth embedded representatives converging flatly with converging masses. Join components by arbitrarily thin oriented tubes along disjoint arcs in $Y$ if needed, with added volume and flat change tending to zero.

Call these representatives $Q_j$. By (1) and (2) they can be joined to $P_B$ with maximum mass strictly less than $w(P_B)$ for all sufficiently large $j$. Concatenating in each direction proves
$$
                             w(Q_j)=w(P_B).
$$
Indeed a strictly smaller threshold for $Q_j$ would supply a cheaper path from $P_B$ to zero. The approximations have the same vertical reading since the entire change of representative can be made with a filling in the slice.

For any such oriented embedding its normal two-plane bundle in $Y$ has Euler class the restriction of $\operatorname{PD}_Y u$. Its first Pontryagin number as a four-manifold vanishes by the torsion pairing with $p_1(TY)-(\operatorname{PD}_Y u)^2$. The [bordism and neck construction](dual-collapse.md#5-smooth-filling-and-its-volume) therefore applies and gives a smooth embedded cap. No estimate on the volume of this particular smooth cap uniform in $\epsilon$ is needed or inferred. Convergence of the variations against fixed smooth fields follows as in §3. This gives no pointwise mean curvature bound for the approximations.

## 5. Scope

All these statements concern integral currents in a classical metric. Even the exact second-variation assertion allows singularities. The escape paths allow topology changes, and the threshold omits their time and action costs. Smooth caps for the approximating cross sections do not by themselves give an interacting M5 solution or a physical inverse duality. [The finite checks](checks/dual_selection.py) cover the interpolation accounting, a finite example distinguishing the two optimizations, and second-variation algebra.
