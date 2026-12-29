# A long regular arm selects a torsion phase

**29 December 2026.** The phase on an instantaneous exterior loop can be shifted by [a passing field](bent-control.md#6-what-can-change-at-fixed-compact-period). There is a different test on an extended portion of spacetime. Under the metric and energy assumptions below, exterior phases on any fixed range of radii must approach a **specified** value in mean, even with time-dependent fields and without symmetry along the arm. It can be nonzero. The estimate also applies to actual meridians times displaced copies of a two-cycle, with a supremum over measurement radii before taking the mean.

For the Gross–Popescu vertical unit the value is zero for a smooth, separately bounded, source-free end in this model. It is $25p/32$ modulo one for the [quintic magnetic bridge](magnetic-link.md). These conclusions hold **if** the long regular segments exist with the indicated topology and bounds. Initial data and a finite escape experiment alone do not imply that existence.

## 1. A conserved phase inside the arm

Let $X$ be the closed oriented internal six-manifold. An oriented transverse eight-manifold consists of a fixed compact core $P$ and the end $[r_0,\infty)\times S^1\times X$, truncated as necessary. Denote the part through $r$ by $P_r$. Orient it so $\partial P_r$ is **minus** the product $S^1\times X$ with the measuring circle positively oriented. This agrees with capping by the positive disk. For an integral two-cycle $Q$ on $X$ put $T_Q=S^1\times Q$. Assume
$$
              s[T_Q]=0\text{ in }H_3(P;\mathbb Z),\qquad s>0.        \tag{1}
$$
We use an ordinary degree-four differential character $\widehat c$ in turns with curvature $G$ of integral periods, as in [the magnetic construction](magnetic-link.md#4-no-arbitrary-choice-in-the-resulting-fraction). This means in particular that its value on a boundary is the integral of $G$ on a bounding chain modulo one. We work after the indicated separation of the spin shift. Assume $[G]_{\mathbb R}$ vanishes on $P$. Take a primitive $A$ of $G$ on $P_r$. Then
$$
               \tau(Q)=\widehat c(T_Q)-\int_{T_Q} A
                              \in s^{-1}\mathbb Z/\mathbb Z .        \tag{2}
$$
Indeed the difference character is flat, so factors through homology. A closed real three-form pairs to zero with the torsion cycle, proving independence of primitive. The same construction works on a whole product of $P_R$ with a contractible parameter box of times and longitudinal positions, since it retracts onto $P$. Thus (2) is the same at every such position and radius. It also stays fixed under adding a globally defined potential with its exterior derivative to the field data.

When a measuring disk $D^2\times X$ is present across the rim, let $C$ be a chain in $P_r$ with $\partial C=-sT_Q$. Then
$$
  \mathfrak f(Q)=s^{-1}\int_{s(D^2\times Q)+C}G
       =\int_{D^2\times Q}G-\int_{T_Q}A,\qquad
                   \tau(Q)=\mathfrak f(Q)\pmod1 .                   \tag{3}
$$
The second equality follows from the character boundary rule. The phase in (2) needs no access to that disk once the core is marked.

## 2. A measurement defined entirely on the rim

Take a fixed smooth closed real four-form $e_X$ representing the Poincaré dual of $Q$ over the reals. Define, using any primitive $a$ of the restricted field on the rim,
$$
  \alpha_r(Q)=\widehat c(T_Q)-\int_{T_Q}a
                      +\int_{S^1\times X} e_X\wedge a
                          \quad\pmod1 .                              \tag{4}
$$
The two changes from adding a closed form cancel by duality. For a flat rim set $a=0$, recovering the ordinary phase. For a nonflat rim this specifies a projection with chosen $e_X$. If there is a measuring disk, (4) equals $\int_{D^2\times X} e_X\wedge G$ modulo one. In fact the disk product retracts onto its central $X$ and $[G]$ vanishes on the rim over the reals. It therefore has a primitive on the disk product, which can be used in (4).

There exists a smooth closed four-form $e$ on the core equal to $e_X$ on a collar and extended as $e_X$ down the end. The image of $H^4(P;\mathbb R)$ in $H^4(\partial P;\mathbb R)$ consists by duality and the exact sequence of the pair of the classes whose duals die in $H_3(P;\mathbb R)$. Apply (1) and adjust the representative by an exact form on a collar. Using $a=A|_{\partial P_r}$ and Stokes gives
$$
               \alpha_r(Q)-\tau(Q)
                   =-\int_{P_r} e\wedge G\pmod1.                    \tag{5}
$$
In particular at each time and longitudinal position we have
$$
  \sup_{r_0\le r\le d}\operatorname{dist}(\alpha_r(Q),\tau(Q))
                       \le C\int_{P_d}|G|_*\,d\mu_X .              \tag{6}
$$
Here distance is the shortest distance in turns. Use a smooth fixed reference metric on the core, equal to $dr^2+\nu^2 r^2d\phi^2+g_X$ on the end with $\nu>0$, and its volume $d\mu_X$. The form $e$ has bounded norm independent of $d$. The norm on the right may be the positive norm of the whole spacetime field in this reference metric augmented by Euclidean time and longitudinal coordinates. It dominates the norm of the transverse pullback.

## 3. The unprojected measurement

Suppose $Q$ is a closed oriented embedded surface with trivialized normal bundle. This suffices for the units on a simply connected spin $X$ by [the framed sphere construction](magnetic-link.md#2-a-labeled-spin-bordism-including-the-four-classes). In a fixed product tubular neighborhood let $Q_y$ be the parallel copies with normal parameter $y$ in a small four-ball $U$. Write $\alpha^y_r=\widehat c(S^1_r\times Q_y)$. Then for $d\ge r_0+1$ we have the stronger estimate
$$
 \int_U \sup_{r_0\le r\le d}
                 \operatorname{dist}(\alpha^y_r,\tau(Q))\,dy
                            \le C\int_{P_d}|G|_*\,d\mu_X .           \tag{7}
$$
The constant may depend on $U$. To see this, take the smooth real lift
$$
                        f(r,y)=\int_{S^1_r\times Q_y} A
$$
of the difference. Choose $e_X$ in (5) to be the normal volume form times a nonnegative smooth density $\varphi$ of compact support in $U$ with integral one. Then $\int_U\varphi f\,dy$ is the **real** number $-\int_{P_r}e\wedge G$, by Stokes. Also
$$
          \int_{r_0}^d\int_U
                 (|\partial_r f|+|\partial_y f|)\,dy\,dr
                      \le C\int_{P_d}|G|_*\,d\mu_X .
$$
Each derivative is the integral over the cycle of the corresponding contraction of $dA$, since the integral of an exact form over the cycle vanishes. The angular length factor in the cycle is the one in $d\mu_X$. All normal coordinate comparisons on the fixed tube are bounded. Choose a radius in $[r_0,r_0+1]$ with the integral of $|\partial_y f|$ at most the displayed upper bound. At this radius the $L^1$ Poincaré inequality with the weighted mean $\int\varphi f$ bounds $\int_U |f|$ by the same right side up to a constant. The fundamental theorem of calculus in $r$ now bounds $\int_U\sup_r |f|$, proving (7).

## 4. Long segments

Assume the [finite segment hypotheses (1)–(3)](segment-duration.md#1-result) with transverse space $P_R$ as above, $a=2$, $F=G$. In particular, on $|t|\le T,\ |z|\le L,\ P_R$ take a uniformly controlled metric
$$
   -V^2(dt+\theta)^2+h,\qquad c\le V\le C,\quad
   c h_*\le h\le C h_*,\quad V|\theta|_h\le1-c .
$$
Here $h_*$ is the longitudinal Euclidean metric plus the transverse reference metric. Require uniform $o(1)$ approach to the static product down the end and $O(1/r)$ bounds on the spacetime Hessians of $t,r,z_i$ there. The timelike Ricci bound for the field holds for the [eleven-dimensional two-derivative equations](split-stationary.md#1-setting-and-conclusions). All constants and the marked core are fixed in the family. Put $S=\min(T,L,R)$. For fixed sufficiently small $\gamma,\delta>0$, $\ell=\gamma S$, take the normalized mean over $|t|\le\delta\ell,\ |z|\le\delta\ell$. Write $E_d$ for that mean of $\int_{P_d}|G|_*^2\,d\mu_X$.

Let $H_d$ denote the mean of either left side of (6) or (7), normalizing also by $|U|$ in the latter. Then for some $D_\ell,j_\ell\to\infty$,
$$
               H_d^4 j_\ell\le C d^4 E_d,\qquad
                          r_0+1\le d\le D_\ell .                   \tag{8}
$$
Indeed average (6) or (7) and apply [the spacetime estimate (4)](segment-duration.md#1-result) to the resulting integral of $|G|_*$. For power falloff of the metric error take $D_\ell\ge\sqrt\ell$ and $j_\ell\ge c'\log\ell$ at large $\ell$. At bounded $E_d$ this gives convergence for fixed $d$ and even $d=o((\log S)^{1/4})$ under power falloff. In particular one cannot hide a fixed nonzero $\tau$ by making even one rim in this range have phase near zero on a positive fraction of the tested parameters. This conclusion concerns the supremum of the discrepancy from $\tau$, allowing the rim to change with position and time.

With a uniform pointwise bound on $|G|_*$ on a fixed $P_d$, (7) also gives a conclusion for **any fixed copy** and even uniformly over copies in a smaller ball. In fact $y\mapsto\sup_r\operatorname{dist}(\alpha_r^y,\tau)$ is uniformly Lipschitz by the contraction formula. At a maximum $m$ on a smaller closed ball it is at least $m/2$ on a ball in $U$ of radius $c_d m$, using $m\le1/2$. Thus the fifth power of this smaller-ball maximum is bounded by a constant times the left side of (7). Taking means gives a bound $C_d j_\ell^{-1/20}$ for the mean of the maximum. This estimate requires no control of derivatives of $G$.

The real exactness assumption on the core becomes automatic for a long enough family with integral periods and bounded $E_{r_0+1}$. Indeed every nonzero integral real class has at least one period of magnitude at least one on a fixed finite system of generating four-cycles in the interior of $P$. Use fixed smooth compactly supported duals and [the compact-period estimate](segment-duration.md#6-compact-flux-and-gauge-holonomy) to exclude each of these finitely many possibilities once $j_\ell$ is large. The periods are constant across a box by closedness. This argument permits the integral class to vary from box to box, with fixed topology and bounds.

## 5. Two different limits

Take $Q$ to be the unit vertical class of the Gross–Popescu cover with any integral lift. Its real dual is $-(p_1/4)/32$. Thus (1) always holds for some $s$ at a smooth product rim, by restriction of the real Pontryagin class of the core and the duality argument in §2. The following identity applies when $[G]|_P=0$ over the reals and the measuring link $N=(D^2\times X)\cup P$ is available.
$$
                    -32\,\mathfrak f(Q)=\int_N (p_1/4)\wedge G .      \tag{9}
$$
Use a representative equal to $-32e_X$ on the product disk, possible by restriction and an exact collar adjustment. The disk integral divided by $-32$ is $\int_{D^2\times Q}G$ if the rim curvature is zero, with a possible correction otherwise. For the general case, extend the core primitive $A$ smoothly as a three-form across the link. Subtract its exterior derivative from $G$. The result vanishes on $P$ and restricts to a relative closed form on the disk. Its integral over $D^2\times Q$ is exactly (3), and relative duality on the disk gives (9). No boundary representative of the field enters the left side.

* If $N$ is the sole boundary of a smooth compact end with $G$ extending as a closed real form, the right side of (9) vanishes by Stokes. Thus $\tau=0$. This also applies if the bounding link is available just once and its core is identified throughout the box. A nonzero compact return period as in [the separately capped example](spin-return.md) avoids exactness for an individual configuration but prevents the long bounded-energy family of §4.
* For the quintic bridge, (9) gives $-25p$ on the right. Hence $\tau=25p/32$ modulo one, with denominator 32 for odd $p$. The [torus construction](magnetic-link.md) uses the horizontal unit and (3) directly, giving $p/b$ modulo one. These values persist in product evolution of the central arm without an assumption that the entire bridge evolves regularly for that long.
* In a strictly stationary setting satisfying [the stationary hypotheses](split-stationary.md), the field is identically zero. Thus every phase in question agrees with $\tau$ pointwise. One would still need the corresponding complete Ricci-flat spatial metric. For an ordinary disk core every $T_Q$ dies integrally and $\tau=0$.

The [common-scale initial data](common-scale.md) supply the indicated topology and initial phases. We have **not** shown the required uniformly regular developments, or that a trapped interior can be replaced by a localized quantum source. Neither (8) nor (9) identifies the full physical spectrum of endable arms in W17. [Checks](checks/torsion_duration.py) cover the signs, lifting arithmetic, concentration exponents and the use of normalized means.
