# A growing lifetime including the turns in the full classical probe system

**29 December 2026.** In the [translation-invariant nonlinear M5 probe theory](moving-evolution.md), one can make the **entire joined configuration** evolve smoothly through a growing time interval. This includes the two turns at which each pair of arms joins. We give a version with zero net dissolved charges on the middle and magnetic readings on every nonzero free degree under the [linear field measurement](turn-reading.md).

There is a cost. We use two disjoint probes, and the turns have size $O(W)$ and energy $O(W)$ per spectator length, where $1\ll W\ll L$ is adjustable and $L$ is the straight length. The central width, field strengths, charge densities and geometry of the compactification stay fixed. The elapsed time guaranteed below is $c_*\log W$ for some $c_*>0$. This does not establish fixed-size persistent physical ends in a backreacted theory.

## 1. Replace the flux reversal

Use the [holomorphic pencil disk](moving-caps.md#4-enough-disks-for-a-basis) and its parameter $w$. Pick a small smooth loop $w_+(s)$ around a regular center and take $w_-(s)=w_+(-s)$, $s\in\mathbb R/2\pi\mathbb Z$. Both have the same internal kinetic integral $I_{\rm int}=\int |V|^2J\,ds$ of [the profile calculation](profile-form.md#1-flux-and-the-size-of-a-level). The cap functional between them is twice the signed disk integral when the loop is simple. For any nonzero free test degree $Q$ we can select a disk with this value nonintegral on $Q$.

Take the spectator $z$ noncompact. Use a smooth stadium center line $\gamma(\ell)$ with $\ell$ arclength and straight segments with $d\ell=\pm du$. Their centers are at $x=\pm d_0/2$, $y=0$ in the transverse plane. Use the space curve and its normal frame for the circular sections as in [the closed spatial construction](moving-caps.md#1-a-closed-spatial-brane). On the first probe take the two internal profiles $w_+,w_-$ and keep $a=1$, $b=+1$, $c>0$ constant on **both** arms in [the flux formula](moving-curves.md#2-a-profile-with-variable-normal-speed). Choose $N\in\mathbb Z_{>0}$ with $N\mu c>I_{\rm int}$. Their common squared radius is
$$
              R^2=(N\mu c-I_{\rm int})/(2\pi A_C).
$$
The two external M2 currents cancel on the middle, while the two wrapped M2 densities add.

A second stadium is a translate in the $y$ direction by a fixed distance $d_1$. Use $a=1$, $b=-1$ and identical $c,N$. On it take the constant internal profile at the center, with squared radius $R_0^2=N\mu c/(2\pi A_C)$. Then the wrapped densities too cancel in the sum on each straight cross section, since they use the same curve class. This second stadium has zero magnetic cap reading since its internal projection has rank only two. Use $d_0,d_1>10R_0$ and planar stadium curves in parallel $u,x$ planes. The circular frames have the same two orientations up to reflection on the straight sections as in [the current calculation](moving-signal.md#1-matching-radii-and-reflecting-electric-densities). The reflected electric experiment will now use the symmetry $x\mapsto-x$.

## 2. Geometry at scale W

At each end make the straight segments flare out smoothly over axial distance $W$, with transverse coordinates
$$
                x=\pm\big(d_0/2+W h(q/W)\big),
                     \qquad 0\le q\le W ,
$$
where $q$ is outward axial distance from the end of the straight segment. Take $h$ nonnegative and nondecreasing, zero near zero and one near one. Join the resulting parallel ends by a smooth planar U-turn obtained by scaling a fixed embedded template with straight collars by $W+d_0/2$. The template has endpoint separation two and stays on the exterior side of the joining line. This gives lengths $O(W)$ for each turn and arclength derivatives of order $j$ of curvature bounded by $C_j W^{-1-j}$. Use the planar normal and a perpendicular constant unit vector for the frame. Normal disks of radius $2R_0$ remain embedded uniformly for large $W$. Indeed the local curvature bound gives local injectivity on an arclength fraction of $W$ by the tangent projection. At separated parameters the scaled template and flares have a fixed positive separation in scaled units, except near the parallel portions of the two opposing branches. Those branches have $x$ separation at least $d_0$ before adding the disks. The two stadiums are separated by their $y$ coordinates.

On the first stadium smoothly contract each profile to the center on the corresponding flare by scalar multiplication by a cutoff of $q/W$ in disk coordinates. Take a sufficiently small initial circle around zero so every such intermediate loop has $I_{\rm int}\le I_{\max}<N\mu c$. Keep the radius on each slice at
$$
             R(\ell)^2=
              \big(N\mu c-I_{\rm int}(w(\ell,\cdot))\big)/(2\pi A_C).
$$
It stays uniformly positive. Thus all the zero-order data stay in a compact collection of regular profiles. Every positive $\ell$ derivative of any of these profile parameters costs at least $W^{-1}$, as does a derivative of the normal frame. For the second stadium keep the internal profile and radius fixed.

## 3. A closed field with small equation error

Identify all internal cross sections with $P_0=S^1_s\times C$. Let $\beta(\ell)$ be the first term of [the static magnetic three-form](moving-curves.md#2-a-profile-with-variable-normal-speed), calculated at each $\ell$ by freezing that curve loop and radius. It is a three-form on $P_0$, with no $d\ell$ component. By construction $\int_{P_0}\beta(\ell)=N\mu$. With a fixed product metric on $P_0$ let $K=d^*\Delta^{-1}$ on exact three-forms and set
$$
             B=\beta(\ell)+d\ell\wedge K(\partial_\ell\beta)
                                 +bc\,dz\wedge d\ell\wedge ds .       \tag{1}
$$
Indeed $d_{P_0}K(\partial_\ell\beta)=\partial_\ell\beta$, so $dB=0$. The first two terms differ from any fixed $\beta_*$ with the same integral by $d(K(\beta-\beta_*))$. The last term is exact with noncompact $z$. Thus all compact periods have the required values. On the turns the correction is $O(W^{-1})$ with any fixed number of derivatives, by the fixed compact elliptic estimate and smooth dependence of the data.

Give the embedding zero initial velocity and use the regular algebraic electric law [derived here](moving-evolution.md#1-reduction-to-a-regular-electric-problem). This supplies exact initial constraints for each brane. To estimate evolution error, consider also the time-independent continuation of the embedding and field data as a **reference**, allowing residuals in the evolution equations. The reference solves the equations exactly on both straight segments. On the turns its residual and all fixed-order spatial derivatives are $O(W^{-1})$ in local coordinates of bounded geometry. In detail, at any slice compare to the stationary profile extending along the tangent line there with all parameters and frame frozen. On a fixed size patch the center lines agree in value and first derivative at the slice and have second derivative difference $O(W^{-1})$. The frame and profiles agree in value with derivative differences $O(W^{-1})$. The magnetic field differs from the frozen one by $O(W^{-1})$ from these variations and (1). These comparisons hold in every fixed finite jet norm on that patch. Smoothness of the electric law and of the first-order equations gives the residual bound by comparison with the exact stationary solution. No expansion at zero electric field is used.

The two straight energies per unit $z$ on each stadium total $2LT_5(N\mu+2\pi c A_C)$ and the compact turn contribution is $O(W)$ by boundedness of the local densities and the volume estimate. The constants for the turn estimates are independent of $W$ and $L$.

## 4. Uniform evolution including both bends

Here are details of the estimate giving a growing time. Divide out $z$ and use the [symmetric hyperbolic graph system](moving-evolution.md#2-principal-system-including-the-embedding). Use normal graph coordinates over the initial spatial embedding, with time unchanged. These are available with uniform chart sizes. In fact the embeddings into the normal disks of the two center lines separate all nonadjacent patches except possibly points with nearby $\ell,s$. On each such patch the internal curves are embeddings in a compact smooth family with a uniform tubular radius. The circular direction has external speed bounded below and the slow longitudinal tangent stays uniformly independent of it. A finite family of local graph types, bounded derivatives and the separation just described give a common normal neighborhood. The same arguments give a cover of the four-dimensional spatial domains with bounded chart sizes from above and below, bounded overlap, and subordinate cutoffs with uniform derivative bounds. Repeat the longitudinal patches along $\ell$ as needed.

In a graph chart take variables $U$ consisting of the normal coordinates and the skew field in the cited first-order reduction. The reference $U_0$ uses zero normal displacement and the static extension of the induced initial field. Its timelikeness and electric admissibility margins are uniform by the compact family and [the strict determinant inequality](moving-evolution.md#1-reduction-to-a-regular-electric-problem). Thus a uniform neighborhood has smooth symmetric equations
$$
         A^0(U)\partial_t U+\sum_i A^i(U)\partial_i U=F(U)
$$
with $A^0$ uniformly positive. Smooth background coordinate dependence is implicit. The number of charts grows, but the coefficient and reference bounds in each do not. In the sum of squared local $H^k$ norms, the reference residual has **norm** at most $C_k W^{-1/2}$, by §3 and the $O(W)$ volume of its support.

For completeness let $D=U-U_0$ and take an integer $k\ge 6$. While the summed $H^k$ norm of $D$ is small, the symmetric energy norm $e_k(t)$, formed with $A^0(U)$ on derivatives through order $k$, satisfies
$$
         e_k(0)=0,\qquad
         \frac{d}{dt}e_k(t)\le C_k e_k(t)+C_k W^{-1/2}.             \tag{2}
$$
To see the uniformity, subtract the reference equations. The extra undifferentiated forcing besides the residual is smooth in $D$ and vanishes at zero, with coefficients involving bounded reference derivatives. Apply each spatial derivative through order $k$ in the equations for the difference. Integration by parts in the symmetric principal terms costs first derivatives of matrices and cutoffs. The commutators have the usual product bounds from $H^{k-1}$ control of first derivatives and the embedding into $L^\infty$ in dimension four. Time derivatives up to spatial order $k-1$ can be bounded directly from the difference equation with $(A^0)^{-1}$. Equivalently normalize the equation first by this inverse and use $A^0$ as symmetrizer. Each local nonlinear contribution to the squared energy estimate is bounded by a constant times the squared difference norm on a slightly larger patch, using smallness of the first derivatives of $D$ and uniform smooth bounds on $U_0$. The residual contributes $C e_k W^{-1/2}$. Summation uses bounded overlap. Graph changes for physical solutions transform field components and first derivatives by smooth bounded transition functions on this neighborhood. This proves (2), with an upper right derivative or by regularization at zero.
It follows that $e_k(t)\le C W^{-1/2}\exp(C'|t|)$. Choose $c_*>0$ with $C'c_*<1/4$. Up to $|t|\le c_*\log W$ the right hand side is $O(W^{-1/4})$. This improves the small-norm assumption. The local continuation criterion for the [symmetric hyperbolic problem](moving-evolution.md#3-evolution-and-constraints) now applies. The solution stays uniformly in the coordinate and hyperbolicity region with bounded local $H^k$ norms, so a common short local existence time is available at any prospective earlier stopping time. Higher smoothness persists by the differentiated estimates. The uniform normal neighborhood and norm bound ensure embeddedness. This proves the claimed lifespan without restricting the actual motion to a subspace of profiles.

In particular the turns may accelerate. Their distance from the initial embedding is uniformly small in this estimate, and any signal into the straight portion has external speed at most one. For $W=L^{1/4}$ we can use trial durations $(\log L)^{3/4}$ and radii $(\log L)^{1/2}$ while both entire probes remain smooth. [The end calculation](turn-reading.md) checks the charge and propagation errors on these scales. The argument applies to the probe equations with fixed ambient metric and no mutual interactions. It does not estimate the force of one brane on the other.

The [checks](checks/slow_turns.py) verify the flux correction on a varying family, the integrated residual scaling and the separation of the trial and turn scales.
