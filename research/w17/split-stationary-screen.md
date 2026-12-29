# Charged screening of synchronized circuits

**Stationary comparison in the rigid K3 model, 29 December 2026.** Here we strengthen [the two timelike measurements](split-screening.md). There are smooth data for the full rigid equations on which the screened region stays exactly stationary for time $L/1000$. The end regions still evolve. On one solution we obtain two synchronized tests at the vacuum scalar limit. One reads the quarter and the other the identity. On the original reference **both** would read the quarter, even with polynomially bounded free photon waves.

The point of the long stationary interval is that the circuits can be arbitrarily slow on the scale of their size. The free radiation test uses that feature. The screened solution has a charged field and need not be an Abelian solution anywhere in the measuring annulus.

## 1. Result

Fix either of the two axial reference families of [the screening construction](split-screening.md#2-an-axial-stationary-reference), with broken period $b=\pm1$. Let $L$ tend to infinity in fixed units with $v>0$ sufficiently small and the auxiliary radius $R$ sufficiently large. For each fixed exponent $\beta\ge0$ the following holds.

* There are compactly supported changes of the smooth initial data in $L/5\le r\le3L/8$ with zero velocities, retaining the same vacuum at infinity and both unaltered smooth ends. Their Hamiltonian excess per unit spectator area is nonnegative and at most $L^{-1+o(1)}$. Here $r$ measures distance from the first end.
* There are two sets of [synchronized circuits](split-circuits.md#5-a-circuit-product-insensitive-to-free-waves) on a common sphere $L/4\le r\le L/3$. The paths are timelike, last $L/1000$ and have spatial sizes $o(L)$. The larger set of radii starts at a scale asymptotically larger than the largest of the inner radii. Along all paths the scalar approaches the original vacuum orbit uniformly.
* The ordered integral-power products of the relative transports on the changed solution approach respectively the quarter element and the identity. Use split frames as specified below and any fixed finite-dimensional unitary representation. On weights $(Q,B)$ the quarter is $\exp(2\pi\mathrm i Qb/4)$, giving $-1$ at charge two.
* On the original axial reference both products approach the quarter, even with any additional free photon field of initial energy $O(L^\beta)$ in the ball used for the radiation test. This last robustness assertion is on the **reference**, in its exact Abelian reduction. We do not add a free Maxwell solution to an interacting solution and assume it still solves the equations.

No external sources or boundaries are imposed during the physical evolution. The construction uses a minimization with prescribed data outside an annulus to find initial fields. The stationarity and the measurement refer to its interior. The comparison is in an equivariant class, with no assertion of full stability of this new solution.

## 2. A relative compactness argument

We give details because removing gauge drift by unrestricted gauge transformations can also move the prescribed rotational action or the fields being held fixed.

Let $A$ be a round open annulus in three dimensions with a fixed smooth lift of axial rotations to a compact gauge group bundle. Use a slightly larger concentric annulus $A'$ with open collars on both sides of $\bar A$. Suppose invariant $H^1$ connections agree with fixed smooth data on $A'\setminus A$ and have uniformly bounded curvature in $L^2$. On a slightly smaller $A'$ still containing both collars, there are $H^2$ gauges, **identity off $A$ and commuting with the lift**, in which a subsequence is bounded in $H^1$. Throughout this argument the domain and bounds are fixed. No uniformity in $L$ is needed.

### 2.1. Local compactness and patching

Use [Uhlenbeck's local Coulomb theorem](https://doi.org/10.1007/BF01947069) in the form of [Feehan, Theorem 4.1](https://arxiv.org/pdf/1502.00668v8#page=11) with dimension three and $p=q=2$. The $L^{3/2}$ curvature norm on a radius $s$ ball is at most $C s^{1/2}$ times the $L^2$ bound. Thus on a fixed finite cover by sufficiently small balls there are $H^2$ gauges giving bounded $H^1$ local connections. Shrink the region slightly within the frozen collars to use only interior balls.

In an orthogonal representation write $T_{ij,n}$ for the resulting changes of frame from chart $j$ to chart $i$ for the $n$th connection. They are bounded in $H^2$ on smaller overlaps. Indeed $dT$ is the difference of the two connection actions on $T$, hence bounded in $L^6$, and differentiating gives an $L^2$ bound using the $H^1$ connection bounds. Take the representation faithful. After a subsequence all transition matrices converge uniformly on compact suboverlaps by the three-dimensional compact embedding. Choose one late atlas, denoted by $*$, and a smooth subordinate partition of unity $\phi_j$. On chart $i$ the matrix
$$
                         \sum_j\phi_j T_{ij,*}T_{ji,n}
$$
is uniformly close to the identity and transforms on overlaps as a map of the $n$th bundle presentation to the fixed one. Use compactly contained partition supports and smaller charts still covering the region. Nearest projection to the group is equivariant under left and right orthogonal group actions by elements of the gauge group, and gives bundle isomorphisms with bounded local $H^2$ norms. Returning via the fixed atlas to the original bundle gives gauges $g_n$ with bounded transformed $H^1$ connections.

On the frozen collars $g_n$ themselves have bounded $H^2$ norm by the same change-of-frame equation. Pass to a subsequence converging uniformly there, including up to $\partial A$. Postcompose by the inverse of a fixed late $g_j$. The new gauges are uniformly close to the identity on the collars. Their collar logarithms have bounded $H^2$ norm and extend as Lie algebra sections with that bound into the annulus by the ordinary Sobolev extension on smooth collars and a cutoff. Postcompose with the exponential of the negative extension. This makes the gauges identity off $A$ while retaining the connection bound.

### 2.2. Keeping the axial lift

Write $R_\theta$ for the fixed lifted rotation and $R_{n,\theta}=g_n R_\theta g_n^{-1}$ for the lift preserving the transformed connection. The latter action agrees with the original on the frozen parts. We claim the maps of fibers over rotations are uniformly equicontinuous in space and angle, in fixed smooth frames.

For each angle their spatial $H^2$ bounds are uniform by the same change-of-frame equation, now between the transformed connection and its rotate. The rotation preserves the domain and is an isometry. To bound angular variation, let $K$ be the spatial rotation generator and $\mu$ the connection pairing with its lifted generator before transformation. The invariant connection obeys
$$
                           D\mu=-\iota_K F .
$$
This follows from the Lie derivative formula for the connection form and holds weakly for $H^1$ invariant connections by smooth approximation and rotation averaging. Thus $d|\mu|$ is bounded in $L^2$. On the frozen collars $\mu$ is fixed. Poincaré with this anchor bounds $\|\mu\|_2$ on the entire region. After transformation its norm is unchanged. In a smooth frame the angle derivative of the transport by the lifted rotations is a group action by the vertical component, bounded by a constant times $|\mu|+|K||g_n(\mathcal A_n)|$ evaluated at the rotated point, with a bounded frame term. Here $g_n(\mathcal A_n)$ denotes the transformed connection. This estimate also follows by differentiating $g_n R_\theta g_n^{-1}$ weakly, so only an $L^2$ angular derivative bound in space is required. The maps are consequently uniformly Lipschitz in angle in spatial $L^2$. Together with the spatial $H^2$ bound this gives equicontinuity in uniform norm by compact embedding, or interpolation. One may compare fiber maps using the fixed lift to identify the target fibers with the source fibers.

After another subsequence choose a late index $j$ so that the lifts are uniformly close to $R_{j,\theta}$. Average the bundle maps
$$
               M_n(x)=\frac1{2\pi}\int_0^{2\pi}
                       R_{j,\theta}(x)^{-1}R_{n,\theta}(x)\,d\theta .
$$
By the action law these intertwine the two lifts. They have bounded $H^2$ norm, are close to the identity and equal it off $A$. Project to the group as above, obtaining $h_n$. The gauges $g_j^{-1}h_n g_n$ now have all the asserted properties. This proves the compactness assertion.

If associated scalars have bounded covariant gradients and bounded $L^2$ norms, their transformed $H^1$ norms are bounded as well. First bound their $L^6$ norms by Kato and Sobolev, then use the $L^6$ connection bound. In these gauges weak $H^1$ convergence and strong $L^4$ convergence on a subsequence give lower semicontinuity of the total energy and of each unit-ball energy, including the squared distance from the split orbit. The quartic potentials pass by strong convergence. All symmetry and frozen conditions persist.

## 3. Selecting a stationary annulus

Use the notation and cutoffs of [the weak screening data](split-screening.md#3-initial-data-with-a-second-charge). For now take $N\to\infty$, $N^2/L\to0$, $m=\log N$, $w=N/L$, $\ell=\log L$. Use the auxiliary comparison data with $H=L/m$ as well as the actual compactly changed data. They agree on an open neighborhood of the closed annulus with interior
$$
                   A=\{247/1000<r/L<337/1000\} .
$$

Minimize the spatial energy on $A$ over invariant $H^1$ fields agreeing outside $A$ with the prescribed fields, using $H^1$ on a larger annulus to impose matching traces. Require the small unit-ball condition for the energy plus squared split-orbit distance from [the local barrier](split-local-barrier.md#1-statements), with centers in $\bar A$. Take the threshold $\eta$ small enough that even twice the threshold suffices for the scalar replacement. Balls just outside $A$ that meet the changes cost at most a fixed covering factor times the threshold plus the unchanged local bound. This factor is absorbed when choosing $\eta$. The two extensions agree on the entire region involved in this constraint. Initial trial data satisfy the constraint strictly.

### 3.1. Existence and removal of the obstacle

For each fixed $L$ the bounds of §2 hold for a minimizing sequence, the scalar $L^2$ bound following by covering and the orbit distance condition. The compactness assertion gives a minimizer. The altered energy in $A$ has not increased, so the total auxiliary spatial excess is at most
$$
                            C w^2 L/m .                              \tag{1}
$$
This includes the unchanged auxiliary magnetic energies and compares to the original stationary reference. The actual compact extension has excess at most $Cw^2 L$.

The [displaced-vacuum comparison](split-screening.md#41-the-comparison-with-a-displaced-vacuum) applies to the auxiliary extension with no time derivatives. For smooth fields with (1) it gives the unit-ball bound $C(v^2+R^{-4}+w^2+w^2 L/m)$ and the following estimates, where $S$ is the scalar replacement, $A_T+P$ is the gauge potential in its split frames and $S=X_0+Z+Y$ there:
$$
 \begin{split}
  \int_{\rm retained}\left(|D_{\mathcal A}\Psi(X)|^2+
               |X-S|^2+|P|^2\right)&\le C w^2 L/m,\\
  \int|\widehat B_*-B_{*,0}|^2&\le C w^2 L/m .                       \tag{2}
 \end{split}
$$
Here $\Psi$ is the equivariant second scalar projection from [the earlier calculation](split-screening.md#42-an-observable-of-the-actual-scalar). The retained exterior starts at the two radii $H/2$. The second line uses the actual free component in the split frames. It follows by [the free square estimate (10)](split-local-barrier.md#3-exact-lower-bound-and-the-cost-of-leaving), since the truncated excess, tail squares and $P$ square have the bound (1) up to constants. The induced free curvature differs from the actual component by at most $C|P|^2$.

For use with the weak minimizer approximate its differences from the smooth data by smooth compactly supported differences in $A$ in $H^1$. This follows from the zero trace condition, with rotational averaging for invariance. At fixed $L$ energies converge and the unit-ball integrals converge uniformly in the center by $L^1$ convergence of the densities. Therefore the estimates for smooth fields apply with arbitrarily small extra errors and pass to the minimizer for the unit-ball bound. Choose $v$ small, $R$ large and then $L$ large so this bound is less than $\eta/2$. Thus the obstacle is inactive. For orientation, (2) will only be needed on the smooth approximants.

There is also a strict positive lower bound on the actual excess at each sufficiently large $L$. In fact it is at least $c w^2 L$. Apply the [undisplaced comparison (9)–(11)](split-local-barrier.md#3-exact-lower-bound-and-the-cost-of-leaving) to the actual compact extension, in the axial class. Where a scalar competitor is noninvariant use the rotation average at fixed projected connection, as in [the earlier bootstrap](split-screening.md#41-the-comparison-with-a-displaced-vacuum). It gives
$$
                         \|\Psi(X)\|_6^2\le C\Delta_{\rm actual}
$$
on the stationary comparison exterior. Indeed $|\Psi(S)|\le |Y|$ and $\Psi$ is Lipschitz, while $\|X-S\|_6$ is bounded by the covariant derivative norm of that difference. On an unchanged shell between $245/1000$ and $247/1000$ in $r/L$ with $\rho\ge L/10$, the initial prescription gives $|\Psi(X)|=wu/v$. Its volume is comparable to $L^3$, and $\int|v-u|^6\le C(L/\ell)^3$ by Sobolev and (1) of the axial construction, extending the deficit by $v$ across the two balls. This proves the lower bound by approximation.

### 3.2. Interior equations and smoothing only outside the experiment

First variation now vanishes on invariant compact interior tests. By averaging tests it vanishes on arbitrary compact interior variations in all rigid fields. In local Coulomb gauges as in §2 the weak Euler equations have diagonal Laplacians as leading terms. The remaining terms are sums of fields times first derivatives and polynomials of degree at most three. Starting in $H^1$, the right hand sides are locally in $L^{3/2}$, giving $W^{2,3/2}$ on smaller balls. This gives first derivatives in $L^3$ and fields in every finite $L^q$. Taking $q=12$ gives right hand sides in $L^{12/5}$, hence bounded continuous fields and enough derivative integrability to bootstrap to smoothness. The local frame changes are smooth by their first-order equations.

Here is how to make genuine smooth data in the original bundle. The smooth Coulomb charts define a smooth bundle on the interior with an $H^2$ isomorphism from the given one, continuous since the dimension is three. On a slightly smaller closed subannulus approximate this isomorphism uniformly by a smooth bundle isomorphism. One can smooth in the ambient matrix bundle using partitions of unity, then project to the group by the equivariant nearest projection of §2. Composing the first isomorphism with the inverse of the smooth one gives an $H^2$ gauge uniformly close to the identity in the original bundle. It puts the fields in smooth form on this subannulus. Cut off its logarithm within $A$ and exponentiate, retaining this smooth representative throughout
$$
                248/1000\le r/L\le336/1000 .
$$
No equivariance of this final change of frame is required. The geometric rotational symmetry on the interior is carried along with it.

Finally smooth the remaining weak data in the original bundle in $H^1$, preserving exact agreement with the smooth solution on $497/2000\le r/L\le671/2000$ and with the prescribed data outside an arbitrarily small enlargement of $A$ inside the common plateau. This is done by ordinary local approximation of the scalar and the affine connection difference with cutoffs in smooth collars. Keep the velocities zero. The total energy changes by arbitrarily little at fixed $L$, so the two-sided actual excess estimate persists. In temporal gauge the solution stays stationary throughout $1/4\le r/L\le1/3$ up to $|t|\le L/1000$ by finite propagation. In particular the smoothing and the changes at the ends cannot affect any circuit there. This uses the same [global rigid evolution](split-local-barrier.md#4-the-time-interval) as before.

## 4. Two scales on a common sphere

We work first on the smooth invariant approximants to the minimizer in §3.1. Use the actual extension for the first scalar distance below and the auxiliary extension for the second. Both coincide in $A$. Let
$$
              f=\operatorname{dist}(X,GX_\infty),\qquad
              h=\left||\Psi(X)|/w-1\right| .
$$
Here $X_\infty$ is the original vacuum at radius $v$. For $h$ fill the balls of radius $H/2$ by the value one. This matches because $\Psi=0$ in the collars there. For $f$ use the actual smooth ends. By the energy, (2), the norm derivative and Sobolev,
$$
     \|df\|_2^2+\|f\|_6^2\le C L/\ell,\qquad
     \|dh\|_2^2+\|h\|_6^2\le C L/m .                                \tag{3}
$$
These functions are rotationally invariant in the annulus of interest and vanish at infinity in the Sobolev sense appropriate to each extension.

### 4.1. A uniform value bound over a range of radii

On spheres in $L/4\le r\le L/3$ let $s$ be chord distance from the pole facing the other end. For a fixed small exceptional fraction of $r$, outside that fraction one has simultaneously
$$
 \begin{split}
     f(s)&\le C\sqrt{(1+\log(L/s))/\ell},\\
     h(s)&\le C\sqrt{(1+\log(L/s))/m}
 \end{split} \qquad(0<s\le r).                                     \tag{4}
$$
Indeed the tangential Dirichlet integrals and the two mean sixth powers are bounded by fixed multiples of their averages in $r$. For $f$ these are $O(1/\ell)$ and $O(1/\ell^3)$ by (3). Thus at some $s\in[r/2,r]$ we have $f\le C/\sqrt\ell$. In polar coordinates about the pole the area element is $s\,ds\,d\theta$ and the squared gradient of $s$ is $1-s^2/(4r^2)$. Integrate the radial derivative by Cauchy–Schwarz with weight $s$. This proves the first bound, and $h$ is identical with $m$ in place of $\ell$. The constants are independent of the number of circuits. The same first bound holds for the original reference by its energy.

Fix a sufficiently large integer $n$ for now. Take
$$
    N=L^{1/n},\qquad D_i=L^{1-2/n},\qquad D_o=L^{1-1/n^2}.
$$
Use circles at chord radii $\sqrt j\,d_i$ and $\sqrt j\,d_o$ for $1\le j\le k+1$ at fixed $k$, with $d_i\in[D_i,2D_i]$, $d_o\in[D_o,2D_o]$. Equation (4) gives
$$
                 f\le C/\sqrt n\ \text{on both lists},\qquad
                 h\le C/\sqrt n\ \text{on the outer list} .          \tag{5}
$$
Here $L$ may be taken sufficiently large depending on $n,k$. The powers in the two radii separate closeness to the original vacuum from closeness **relative to the small field $w$**.

### 4.2. Choosing the circles

Sample $r,d_i,d_o$ uniformly and independently in the indicated intervals. For any fixed circle on either list, with scale $D$ and its factor $\sqrt j$, the spatial probability density after uniform angular averaging is at most $C/(L jD^2)$. This follows from the chord area formula. In particular the expected square of the integral of a norm along the circle is at most $C/L$ times the spatial integral of its square. Constants here absorb the circumference factor.

For all the inner circles we may achieve, with errors tending to zero at fixed $n,k$,
$$
 \begin{split}
  \oint |P|&=o(1),\qquad \oint |D_{A_T} Z|=o(1),\qquad
                     |X-S|=o(1)\ \text{on the circle},\\
             \left|\int_{\rm cap} F_{A_T,*}\right|&=o(1).             \tag{6}
 \end{split}
$$
The first and third follow from (2) and invariance of the difference norm. For the second, the truncated scalar gradient integral is $O(L/\ell)$ by the bound on the truncated excess. For the last, the Coulomb contribution is $O(jD_i^2/L^2)$. The mean squared cap error of the actual free component relative to the Coulomb field is $O(j D_i^2 w^2/m)$ by (2) and cap Cauchy–Schwarz, tending to zero since $D_i w=L^{-1/n}$. Passing to the induced component adds an error of mean at most $C w^2/m$ by radial averaging of the $P$ square. The outer list has
$$
                \oint |D_{\mathcal A} X|=o(1),\qquad
                  w^{-1}\oint |D_{\mathcal A}\Psi(X)|=o(1)           \tag{7}
$$
by the total energy and (2).

All these conditions hold together on a set of choices of probability bounded below, say by $1/2$, after discarding the small exceptional fraction in (4) and taking $L$ large. Use Markov's inequality and a finite union at fixed $n,k$. For the reference impose also $\oint |D_B u|=o(1)$ on both lists by its energy. In (6)–(7) the integrals of norms use arc length and unit tangents for one-forms, or one may use full spatial norms.

### 4.3. Holonomies

On inner circles (5)–(6) imply $|Z|\ge v/2$ for sufficiently large $n$ and then large $L$, by [the distance detector](split-evolution.md#51-the-distance-detector) applied to $S$. In an equivariant frame over the complement of the segment the scalar $Z$ is constant around the circle. A regular frame on the cap changes its phase by winding $-b$, by the fixed fiber action of §2 of [the axial construction](split-screening.md#2-an-axial-stationary-reference). Consequently the broken cap integral in turns is $b+o(1)$, by Stokes and $\oint|D_{A_T}Z|=o(1)$. The projected free cap term in (6) goes to zero. Thus the projected torus holonomy tends to the quarter, and so does the actual holonomy by $\oint |P|=o(1)$ and unitarity. These statements are in split frames for $S$. At the starting point use the nearest frame for the actual scalar $X$ instead. The projections differ by $o(1)$ by smoothness on the tube and (6). They may be related by a group element tending to the identity, with any remaining torus choice commuting with the limiting element.

On outer circles the two small derivatives (7) imply that the holonomy approximately fixes $X$ and $\Psi(X)/w$ at each starting point. They jointly have trivial stabilizer, uniformly in the following sense. Use a nearest split frame. By (5) the first scalar is close to the vacuum, its nearest projection is $X_0$ in this frame and its component in the first plane has magnitude at least $v/2$. The second vector is in $U_\chi$ of magnitude between $1/2$ and $3/2$. Any common stabilizer preserves $X_0$, hence is in the torus, and is then trivial by the two primitive charges. This remains true on the compact closure of these pairs of vectors for sufficiently large $n$. Compactness gives convergence of the holonomy to the identity, with no need for a rate depending on a choice of weight.

On the reference, (4) and the additional derivative estimates give $u\ge v/2$ and the broken azimuthal coefficient tending to zero on both lists. The reference Coulomb term in the cut frame tends to $-p$ in turns on both. Thus each reference circle gives the quarter before adding radiation.

### 4.4. Passage to the stationary solution

The conclusions on scalar distance and on holonomies of the actual connection pass from the smooth approximants to the stationary representative on the measurement annulus. Here are details to avoid assuming continuity of line integrals under general weak convergence. At each fixed $L$ the approximants in §3.1 converge **strongly** in $H^1$ to the weak minimizer in the same frames. For connections, the integrals of the difference norm along sampled circles tend to zero in mean by the spatial density bound, hence also the transport differences by unitarity. For scalars the norm of the difference is invariant around a circle and tends to zero in mean by the same density argument. The nearest-frame comparison is continuous modulo the torus on the smaller tube. These estimates allow arbitrarily small further error with arbitrarily small loss of sampling probability at fixed $L$. The $H^2$ gauge carrying the minimizer to a smooth interior representative is continuous and has Sobolev restrictions along almost every such circle by slicing. It conjugates the holonomies and carries the split frames along. The final smoothing in §3.2 leaves that representative unchanged on these circles. Thus suitable common choices exist for the actual stationary solution, with errors tending to zero as stated. No limiting normal frame for the replacement $S$ is required.

## 5. Rejecting free radiation

For the given exponent choose $k=\lceil(\beta+2)n^2\rceil$ and $M>k$ with $M\equiv1\bmod4$. On each circle of index $j$ rotate a regular $M$-gon of probes once over $\tau_0=L/1000$, comparing each probe with its stationary path and using the same smooth angular law constant near both endpoints. Take each factor to integer power $(-1)^{j-1}\binom{k+1}{j}$. The paths are timelike for large $L$ at fixed $n,k,M$. Each actual factor is just its spatial transport in the stationary temporal gauge. Use nearest split frames at the starts with the first charged component given a common phase. Any residual torus choices commute with the limiting inner element. The two ordered products have the respective limits of §1 at fixed $n$ as $L\to\infty$, since the coefficients sum to one and $M\equiv1\bmod4$.

For the reference products, [the Fourier estimate (14)](split-circuits.md#52-the-fourier-bound) applies directly with duration $\tau_0$. The same local ball suffices since $\tau_0+O_k(D_o)<L/32$. The squared error from a free wave on either product is at most
$$
                  C_{n,k,Q}\,L^{\beta+1-2(k+1)/n^2}=o(1)
$$
for a fixed energy prefactor. In particular the error control is uniform over such waves. The products use only integer powers of transports. The result distinguishes the charged data from a free dressing of the original reference.

Finally increase $n$ along a diagonal sequence of separation thresholds. At fixed $n$ impose the indicated transport errors smaller than $1/n$ for the full products, including the number and powers of the factors, using group distance for the stationary fields. Use free energy prefactors and weights bounded by $n$, and require the innermost outer radius to exceed $n$ times the largest inner radius and all radii to be at most $L/n$. Increase the thresholds so that all these conditions and (5) hold beyond each one. This makes the scalar distances tend to zero and the excess of order $L^{-1+2/n}=L^{-1+o(1)}$. It proves the stated conclusion without assuming any uniform estimate in the cancellation order.

This is a classical obstruction to identifying a unique magnetic sector from slow measurements alone. The inner reading persists, and the two-scale result does not classify physical confined charges or establish an electric mass gap. W17 remains open.

The [checks](checks/split_stationary_screen.py) test the compactness exponents, collars, logarithmic trace and simultaneous circuit scales. The analytical proof and the interpretation of the charged field remain separate review tasks.
