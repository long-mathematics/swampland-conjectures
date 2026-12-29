# Initial instanton number obstructs long regular evolution even with spreading

**A stronger test for the gauge tubes, 29 December 2026.** The [finite segment estimate](segment-duration.md) allows a gauge phase to move to wider disks. We now allow arbitrary motion or spreading of the field and use only a nonzero block degree at the initial time. This tests the [quarter instanton](quarter-flux.md) and the [continuous-angle instantons](continuous-tubes.md) in the [coupled field model](quarter-gravity.md). We do not assume that the total instanton density has a sign. Its integral can vanish.

**Conclusion.** Under the uniform metric and conical end bounds below, and with gauge coupling coefficient bounded below, unbounded duration on arbitrarily long and wide central segments would force unbounded mean gauge energy per unit length. For power falloff the growth is at least logarithmic. With the additional first metric derivative bound $O(1/r)$ on the end, this logarithmic growth is forced inside a **fixed core**. In particular it is impossible with bounded mean square first metric derivatives there as well. There is no assumption of energy minimization, a stationary limit or persistence of the initial shape.

We first prove a geometric estimate for products of fields. Two issues are the loss of one boost factor per field near a null slice and the possible escape of the field to distances comparable to the observation time.

## 1. A product estimate

Use [the finite segment notation and (1)–(3)](segment-duration.md#1-result), with $a$ longitudinal variables, available scale $S=\min(T,L,R)$ and $\ell=\gamma S$. Define
$$
         \mathcal P(F)=(F^i\wedge F^j)_{ij}
$$
in orthonormal fiber coordinates, with norm taken on the tensor product. In particular this retains the different Lie algebra indices. Let
$$
    d\omega=\ell^{-a-1}dt\,d\mu,\qquad
    \mathcal B=\{|z|\le\delta\ell,\quad |t|\le\delta\ell,\quad x\in X_{\delta\ell}\}
$$
for a sufficiently small fixed $\delta>0$. The spatial reference measure is $d\mu$ and $m$ is the positive reference spacetime metric. We claim
$$
 \left(\int_{\mathcal B}|\mathcal P(F)|_m\,d\omega\right)^2
             \le e_\ell \int_{\mathcal B}|F|_m^2\,d\omega,\qquad
                         e_\ell\longrightarrow0 .                   \tag{1}
$$
Under power decay $b(r)\le C r^{-\sigma}$ for $\sigma>0$ we can take $e_\ell=C/\log\ell$.

For **any** future unit timelike vector $n$ one has pointwise
$$
                  |\mathcal P(F)|_m\le C |F|_n |F|_m .              \tag{2}
$$
Indeed the positive frame norm for $U=\partial_t/V$ is uniformly comparable to $m$. Work in the frame of $U$ with spatial axis chosen along the boost to $n$. In a null coframe orthonormal for the positive norm, the component multipliers for changing to the $n$ norm are $e^b,1,e^{-b}$ for some $b\ge0$, in any exterior degree. All components that shrink have a common null covector. Products of two such components vanish under exterior multiplication. In each remaining term at least one factor is bounded by the new norm, giving (2). Thus it suffices to find observers on patches with small total integral of $|F|_n^2$. They need not match on overlaps.

## 2. An estimate linear in the lapse

Use the graphs, $N,W,Q$ and cutoffs of [the segment construction §§3–5](segment-duration.md#3-maximal-graphs-and-uniform-height-comparison). The lapse satisfies $\Delta_g N=Q N$ with $Q=|A|^2+\mathbf{Ric}(n,n)$ and $0<N\le C$ in the interior. Use the $j$ dyadic shells starting at $D_\ell$ there. For a fixed graph use a cutoff $\chi_1$ equal to one through the first half of the shells, decreasing linearly in log radius to zero across the second half. The squared-lapse estimate also gives
$$
      \int|\nabla_g(\chi_1 N)|^2\,d\mathrm{vol}_g\le C\ell^a/j
$$
by the same integrated identity. Take $\chi_2$ equal to one through $D_\ell$ and decreasing to zero on the first half of the shells. Its Dirichlet energy is at most $C\ell^a/j$ by [the annular estimate (9)](segment-duration.md#4-lapse-on-the-belt-and-tilt-throughout-a-shell). On the part of the wall where $\chi_2\ne0$ we have $N=0$ and the outward derivative of $N$ is nonpositive. Hence
$$
       \int \chi_2 Q N\,d\mathrm{vol}_g
          \le -\int \langle\nabla_g\chi_2,\nabla_g N\rangle\,d\mathrm{vol}_g
          \le C\ell^a/j .                                          \tag{3}
$$
Rounding the half-shell count has no effect on the bound.

Now $t=u_s$ and $P=\partial_s u_s=NW/V$, so that exactly
$$
           N\,d\mathrm{vol}_g\,ds
                =V\,d\mathrm{vol}_h\,dt=d\mathrm{vol}_{\mathbf g}.   \tag{4}
$$
Use absolute Lorentzian volume. Integrating (3) over the available wall times, restricting to the covered central box and using (3) of the segment hypotheses gives
$$
           \int_{\mathcal B\cap\{x\in X_{D_\ell}\}} |F|_n^2\,d\omega
                              \le C/j .                            \tag{5}
$$
Here and below $n$ denotes the graph normal at the corresponding spacetime point. We may also start the shells at any larger radius $d<\ell/4$ with $j$ replaced by the available count through $\ell/4$, provided this count is large enough. This flexibility will be useful for qualitative falloff.

## 3. What happens far out on the cone

For $d$ large, $2d\le 2\delta\ell$, write
$$
         B_d=d^{-1}+\sup_{d/2\le r\le 5d/2} b(r),\qquad
                      \eta_d=B_d^{1/(a+4)} .
$$
We show that the shell $d\le r\le2d$ in the central box admits a choice of observers with
$$
                    \int_{\rm shell}|F|_n^2\,d\omega\le C\eta_d .    \tag{6}
$$
The constants are uniform. We can take the full shell with $|t|,|z|\le\delta\ell$ when it reaches just beyond $\mathcal B$.

**Local graphs.** Center at $(t_0,z_0)$ and use the spatial region
$$
           \mathcal D=\left\{(r-3d/2)^2+|z-z_0|^2<d^2\right\}
                           \times S^1\times Y .
$$
Use constant wall times $|s-t_0|\le d$. Spacelike graphs take values in $|t-t_0|\le C d$ by the gradient bound from the metric hypothesis. Choose $\delta$ sufficiently small once so that all these boxes with centers in the central range lie inside the prescribed spacetime, including the height allowance. Construct the maximal family by the same continuation as in [§3 of the segment argument](segment-duration.md#3-maximal-graphs-and-uniform-height-comparison), now with comparison graph $t=s$. In particular the fixed-domain boundary gradient estimate applies. With $u_s$ denoting a maximal graph, volume comparison with $t=s$ gives
$$
    \int_{\mathcal D}|du_s|_{h_*}^2\,d\mu\le C B_d d^{a+2},\qquad
                        |u_s-s|\le C\eta_d d .                      \tag{7}
$$
The first inequality follows by $1-W\ge V^2|du_s+\theta|_h^2/2$ and the volume and shift errors. For the second, the Dirichlet Poincaré inequality costs $C d^2$ on squared norms by scaling the $(r,z)$ ball where $r\asymp d$. The uniform Lipschitz bound gives volume $\gtrsim M^{a+2}$ at comparable height for large supremum $M$ as before.

**Sharp wall lapse.** Here one can use the wall barrier $s\pm(k y-B_0 y^2/d)$ with $y$ the inward Euclidean distance in $(r,z)$ to the boundary. On $0\le y\le k d/(4 B_0)$ its Hessian input satisfies $|\mathbf{Hess}\,y|_m\le C/d$ by (2) of the segment hypotheses. Fix $B_0$ large as in [the wall comparison](split-duration.md#3-existence-including-the-wall-estimate) and take $k=C_0\sqrt{\eta_d}$. The inner height $3k^2d/(16B_0)$ dominates (7) for $C_0$ large. This gives $|du_s|_{h_*}\le k$ at the boundary and therefore
$$
                    0<N\le1+C\eta_d,\qquad P\le1+C\eta_d             \tag{8}
$$
by the maximum principle and $V=1+O(B_d)$. In particular at fixed spatial position
$$
           \int_{t_0-d}^{t_0+d}|N-1|\,ds\le C\eta_d d .              \tag{9}
$$
Indeed $\int(1-P)\,ds=O(\eta_d d)$ by (7) at the two endpoints. Its negative part is bounded in integral by (8), and $P\le N(1+C B_d)$.
**Tilt in the interior.** Denote concentric regions of fractional radius $c$ by $\mathcal D_c$. With $\nu=1/W$, we need
$$
       \int_{\mathcal D_{3/4}}(\nu-1)\,d\mu\le C\eta_d d^{a+2}.       \tag{10}
$$
First $\int_{\mathcal D_{9/10}}\nu\,d\mu\le C d^{a+2}$ by [the positive-part test](split-duration.md#4-a-lapse-and-a-bound-on-the-tilt-in-annuli). Explicitly take the positive part of $u_s-s+\epsilon d\psi$, with fixed small $\epsilon$ and $\psi$ equal to one through $9/10$, minus one near the boundary and of gradient $O(1/d)$ in the model. Estimate (7) ensures the required support and positivity for large $d$. The estimates $|\Delta_g u_s|\le C\nu^2/d$ and $|\nabla_g u_s|^2\ge c\nu^2-C$ follow from maximality, the time Hessian bound and uniform temporality. Absorb the $O(\epsilon)$ errors as there.

Next test $\Delta_g u_s$ against $\zeta^2(u_s-s)$ with a cutoff through $3/4$ supported inside $9/10$ and $|\nabla_g\zeta|\le C\nu/d$. By (7) and $|\nabla_g u_s|\le C\nu$ this gives
$$
      \int\zeta^2|\nabla_g u_s|^2\,d\mathrm{vol}_g
                \le C\eta_d\int_{\mathcal D_{9/10}}\nu^2\,d\mathrm{vol}_g
                \le C'\eta_d d^{a+2} .
$$
Use $\nu^2-1=V^2|du_s+\theta|_g^2$ and $|\theta|_g\le C B_d\nu$. Since $d\mathrm{vol}_g\asymp d\mu/\nu$ and $\nu-1\le(\nu^2-1)/\nu$, this proves (10).

**Integrated source.** Choose a nonnegative radial-in-$(r-3d/2,z-z_0)$ cutoff $\chi$ equal to one on $\mathcal D_{2/3}$, supported inside $\mathcal D_{3/4}$, with first and second coordinate derivatives of order $1/d$ and $1/d^2$. Its graph Laplacian is bounded by $C\nu^2/d^2$, by maximality and the assumed Hessians of $r,z_i$. Integrating by parts twice,
$$
    \int\chi Q N\,d\mathrm{vol}_g
           =\int (N-1)\Delta_g\chi\,d\mathrm{vol}_g
           \le \frac C{d^2}\int_{\mathcal D_{3/4}}|N-1|\nu\,d\mu .
$$
Integrate in $s$. Use (9) for the weight one and (8), (10) for the weight $\nu-1$. The right side is at most $C\eta_d d^{a+1}$. By (4) this bounds the ordinary spacetime integral of $Q$ in $\mathcal D_{2/3}$ through $|t-t_0|\le d/2$, which is covered by (7)–(8). This includes the entire radial shell with $|z-z_0|\le d/4$ there. At most $C(\ell/d)^{a+1}$ such boxes cover the test region. Choose the observer from any one of the covering boxes on overlaps, for instance the first in a fixed finite ordering. Dividing by $\ell^{a+1}$ proves (6).

## 4. Combining the regions

For power decay, use (5) through $D_\ell$ and dyadic shells from there to $\delta\ell$. The sum of (6) is $O(D_\ell^{-\beta})$ for some $\beta>0$, and $D_\ell\ge\ell^{1/2}$. Thus $\int_{\mathcal B}|F|_n^2\,d\omega=O(1/\log\ell)$ with the piecewise choice of observer. For qualitative decay, start the capacity estimate at $\ell/K$ for fixed large $K$, possible since $D_\ell=o(\ell)$. Its bound is $C/\log K$ and the finitely many larger shells have total bound tending to zero for fixed $K$. Let $K$ increase. Equivalently one may choose a diagonal sequence of $K$ tending to infinity. Estimate (2) and Cauchy–Schwarz prove (1).

An additional localization follows under power decay. Suppose
$$
            \int_{\rm shell}|F|_m^2\,d\omega\le C                    \tag{11}
$$
for all large dyadic radii in the test range. Then (2) and (6) show the integral of $|\mathcal P(F)|_m$ beyond any large fixed $d_*$ in $\mathcal B$ is $O(d_*^{-\beta/2})$ uniformly, by a geometric series. If the left integral in (1) before squaring stays above a fixed positive constant, choose $d_*$ so this exterior contribution is less than half of it. By (2) and (5),
$$
           \int_{\mathcal B\cap\{x\in X_{d_*}\}} |F|_m^2\,d\omega
                               \ge c_*\log\ell .                    \tag{12}
$$
No control of the tilt of the central graphs or of the physical core energy was assumed.

## 5. A lower bound from just the initial slice

Work on the finite torus cover of the [centerless model](centerless.md) with $a=1$, $X$ the transverse disk plane times $T^6$, and $F$ the gauge curvature. Use a reference rotational metric on the plane matching the end cone, and the fixed internal flat metric. Finite covering only changes volume constants. Use [the two-derivative equations](quarter-gravity.md#1-field-equations-used-and-gauge-data) with $c_F$ uniformly bounded below, for which [the timelike Ricci sign](segment-duration.md#6-compact-flux-and-gauge-holonomy) gives (3) of the segment hypotheses. We do not include heterotic curvature-squared corrections.

On the central initial region the gauge connection is block diagonal and the electric field vanishes. The four labelled eight-dimensional blocks make sense on the cover, including across the gauge comparison annuli. Outside the end balls the comparisons in [the finite construction](quarter-flux.md#4-a-finite-pair-with-a-stationary-middle) preserve the blocks. They need not do so on a cap.

**Why we can retain one block.** In a causal development of such a region the block reduction persists. Choose temporal gauge by transporting the initial frames. Conjugating by the independent sign changes of the eight-dimensional blocks fixes the initial fields. These signs act as Lie algebra automorphisms, commute with the block transitions, and their common fixed algebra is exactly block diagonal. One can equivalently use a single sign involution separating a given block from the rest. For prescribed smooth metric, scalar and three-form of the actual solution, the gauge equation has the Yang–Mills principal part with a positive scalar coefficient. The three-form term is covariant and linear in the curvature with these fields fixed. Thus all conjugates solve the same equations. In temporal gauge the electric and magnetic evolution has Maxwell principal part on each color, with commutators of the potential entering at order zero and evolution of the spatial potential given by the temporal curvature. The usual local energy uniqueness and finite propagation follow by the symmetric first-order energy estimate for the difference, whose lower-order coefficients are smooth on each compact region. Consequently the Lie algebra fields retain all the sign symmetries. This argument needs no vector representation of the full semispin gauge group. It uses the invariant trace on each labelled algebra and can be carried out with local lifts. By the uniform coordinate light-speed bound in (1) of the segment hypotheses, the entire smaller test box is in this development on choosing $\delta$ small. Allow an initial longitudinal margin before the tips larger than the maximum coordinate travel. It is enough for the available scale to be a sufficiently small fraction of the separation.

Write $J$ for the basic four-form proportional to $\mathrm{tr}(F_{00}\wedge F_{00})$ of block $00$, normalized by the half-vector trace convention of [the gauge embedding](quarter-flux.md#2-the-gauge-embedding). In this region $dJ=0$ by the gauge Bianchi identity and $|J|_m\le C|\mathcal P(F)|_m$. On the initial slice the transverse plane and $(x_1,x_2)$-torus integral, cut off at radii tending to infinity in the central portion, tends uniformly to a signed number of absolute value
$$
       16 \quad\text{for the quarter instanton},\qquad
       8 \quad\text{for the continuous family}.                     \tag{13}
$$
The first number is $8^2/4$ on the large torus and the second is $4$ times [the embedding index two](continuous-tubes.md#4-four-permutations-and-a-smooth-cap). The other internal coordinates are passive initially. For the finite data take the measurement support in the central region where the main transition radius is proportional to the separation. The additional cut to an exactly flat connection at $A\log(\text{separation})$ or at the two-thirds power of separation costs a vanishing tail integral, by the estimates in the two constructions. This remains true if the test radius grows more slowly than the cutoff. In particular (13) holds with a smooth radial cutoff equal to one through a small fixed fraction of $\ell$ and zero beyond twice that fraction. One can use any fixed finite list of the initial fields.
On the part $t\ge0$ use the closed form
$$
            \Lambda=dz\wedge dx_3\wedge dy_1\wedge dy_2\wedge dy_3
$$
in the cover coordinates. Take a nonnegative smooth product cutoff $\chi(t/\ell,z/\ell,r/\ell)$ supported within the test box, with the radial and time factors one near zero and a longitudinal factor of positive integral. The cutoff has $|d\chi|_m\le C/\ell$. Use the smooth disk center for the radial cutoff. Stokes and (13) give
$$
       c\ell\le\left|\int_{t=0}\chi J\wedge\Lambda\right|
              =\left|\int_{t\ge0}d\chi\wedge J\wedge\Lambda\right|
              \le\frac C\ell\int_{\mathcal B}|\mathcal P(F)|_m\,dt\,d\mu .
                                                                    \tag{14}
$$
Thus $\int_{\mathcal B}|\mathcal P(F)|_m\,d\omega\ge c'>0$. The time and radial derivative terms both count. We did not need to assume a retained charge on any later cut. In particular rapidly carrying the degree out through the side is included.

Combining (14) and (1) proves the mean energy conclusion. This lower bound uses the selected **initial** block. Summing the four traces first could erase precisely the information needed by the argument.

## 6. A fixed core and evolution only to the future

Suppose in addition $|\nabla^m\mathbf g|_m\le C/r$ on the end. For this application the reference metric there is locally flat, including on the compact factor. Then (11) holds even on each time slice in the sense
$$
   \ell^{-1}\int_{|z|\le\delta\ell,\ d\le r\le 2d}|F|_m^2\,d\mu\le C .
                                                                    \tag{15}
$$
To see this use the Hamiltonian constraint with a nonnegative cutoff supported on $d/2\le r\le5d/2$ and a slightly larger longitudinal interval, equal to one on the required region. Its first derivative costs at most $C/d$ in reference norm. The spatial connection difference from the reference and the second fundamental form are $O(1/d)$. Integration by parts on the derivative of the connection difference bounds the integrated scalar curvature above by $C/d^2$ times the support volume $O(\ell d^2)$, as in [the compact estimate](split-duration.md#7-core-energy-and-scope). There is no background curvature term on this end. The constraint has nonnegative scalar and three-form energy and includes the positive gauge term. This proves (15). For power falloff (12) therefore forces mean gauge energy at least $c\log\ell$ inside a fixed radius. In that core, bounded mean square first metric derivatives on a slightly larger fixed region would bound this mean energy by the same integration by parts. This is a contradiction.

**One-sided time interval.** The preceding argument used a comparison slab around the initial slice. The fixed-core result also holds if the controlled cylinder is given only for $0\le t\le T$. Here use (15), or assume its uniform per-slice bound on the relevant exterior shells. Center the whole geometric argument at $t_c=T'/2$ with $T'=\min(T,L,R)$, taking the available scale $T'/2$ and $\ell=\gamma T'/2$. Reduce $T'$ by a fixed factor first if necessary for the causal margin from the physical tips. Use exactly the same central spatial cutoffs in (14). Choose the temporal factor one from time zero through $t_c-\delta\ell/2$, tapering to zero before $t_c+\delta\ell/2$ with derivative $O(1/\ell)$. Its derivative is thus in the box of (1) centered at $t_c$. The $z$ derivative contributes nothing since $\Lambda$ contains $dz$.

It suffices to check that the radial derivative term is $o(\ell)$ or smaller than half the initial lower bound. Its support is at radii comparable to $\ell$ with fixed small constants. Up to time $\varepsilon\ell$ it costs at most $C\varepsilon\ell$ by (15) and $|J|_m\le C |F|_m^2$. Choose $\varepsilon>0$ small. For the remaining times in the cutoff support the integral of $|J|_m$ on that shell, divided by $\ell^2$, tends to zero. Indeed cover this part by a fixed number depending on $\varepsilon$ of smaller boxes of §3, now with spatial radius $d'=c_\varepsilon\ell$ in the $(r,z)$ variables, centered anywhere on the shell. Choose $c_\varepsilon$ small so the graph-height time allowances stay within the future slab and the boxes stay in the end. Use the full angle and internal factor. On each box the radii are comparable to $\ell$, the Hessians are bounded by $C/d'$, and the metric errors tend uniformly to zero. The proof of (6) applies with $r$ centered at the box radius instead of $3d'/2$, with constants allowed to depend on $\varepsilon$ and the fixed cutoff radii. The measure $r\,dr$ is still comparable to $d'\,dr$ there with these constants. Use (2) and (15) to conclude the asserted smallness. The radial derivative is $O(1/\ell)$, as required.

Thus the time derivative term alone gives the positive lower bound on the product integral in the new box, and (12) applies. The past version follows by time reversal of this geometric and closed-form argument. This one-sided proof needs only the exterior slice-energy bound for the early part. It does not assume that the field was flat outside the initial core or that the solution also lasted for a comparable interval in the opposite time direction.

## 7. Scope

For the two explicit families this result tests any putative evolution in the stated coupled model on uniform conical segments with controlled coefficients. The scales $L,R,T$ need only tend to infinity together, with no fixed ratio. Use the central region well away from end transitions and, when needed for the initial metric comparison, take the spatial test scales sublinear in the full separation. An initial measurement is consistent with this obstruction. In particular [the escaping records](quarter-signals.md) do not require a large regular spacetime cylinder through the core.

The dynamical alternatives include failure of the conical or derivative estimates, growth of the core energy, degeneration of the coupling, singularities, different initial gauge reductions and changes to the microscopic equations. A different tube with the same angle need not have these initial degrees. This is not an exclusion of all confined magnetic charges in the heterotic vacuum.

The [checks](checks/block_duration.py) test simultaneous boost weights, the block fixed algebra, the degree factors, a transported Stokes test and the measure conversion. The geometric estimates and causal argument are analytic.
