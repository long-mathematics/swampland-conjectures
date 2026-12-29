# A smooth pair with a measurable quarter turn

**A dynamical result in the rigid K3 model, 29 December 2026.** The [two parent monopoles](split-monopole.md) can be joined through the Higgs phase without prescribing sources in the evolution. We show this using a stationary exterior, two freely evolving ends and a loop selected by the field itself. There is a sharp separation cost even allowing variations of all the rigid fields under an exterior regularity condition on the symmetry breaking.

## 1. Result and conventions

Take the flat rigid model of [the enhancement](split-monopole.md#1-fields-at-enhancement), with the two spectator spatial directions along the membranes suppressed. Write $X_0$ for the split vacuum of [§3 there](split-monopole.md#3-the-two-circles-and-a-unit-higgs-field), $G=Sp(8)/\{\pm1\}$ and $T$ for its stabilizer. The real plane $U$ of the complex field $\zeta$ is a unit relative-charge plane normal to the orbit $GX_0$. Indeed the contracted commutator of the corresponding off-diagonal mode with the diagonal modes is zero by [the matrix identities](split-monopole.md#2-matrices-for-a-consistent-reduction). Fix the Higgs vacuum
$$
                   X_\infty=X_0+v w,\qquad |w|=1,\quad w\in U
$$
with $v>0$ sufficiently small at fixed split parameters. Thus the surviving circle is $Q$. We normalize the scalar kinetic term as $\tfrac12|D X|^2$, so $v$ here corresponds to $\sqrt2$ times the magnitude in [the Abelian energy calculation](higgs-energy.md). All flux integrals below use units of $2\pi$ unless displayed otherwise.

For **either** $m=m_3=q+b$ or $m=m_5=q-b$, let $p=1\mp 1/4$ be its free photon period, and let $L$ tend to infinity in fixed units. Put $\ell=\log L$. There are smooth initial data with zero velocities and smooth global evolutions solving all the rigid field equations, with the following properties.

* There are two smooth parent cores at separation $L$ on the initial slice. On every slice $|t|\le L/6$ a pair of fixed disjoint balls encloses opposite nonzero degrees in the corresponding adjoint in the exact reduction. In particular that adjoint must vanish somewhere inside each ball. The cores have no prescribed worldlines or external boundary conditions.
* On a sphere of radius in $[L/4,L/3]$ enclosing the first core, deleting a set of vanishing relative area gives a $Q$ flux tending to $p$. **A single smooth simple loop** on this sphere measures a quarter turn up to sign, modulo integers, on a unit probe. Its length is between $c\ell$ and $CL/\ell^{21/4}$, the scalar modulus along it tends uniformly to $v$, and the reading is stationary for $|t|\le L/6$. A timelike two-path measurement fits in this interval. It also fits while the central parts of both ends are still exact stationary parent solutions.
* The energy per longitudinal area of the data is
  $$
           E=\frac{\pi v^2 L}{\ell-\log\ell}+O(L/\ell^2).            \tag{1}
  $$
  This agrees to the stated accuracy with the **infimum in the full rigid model** with the following exterior condition at the initial time. Outside balls of radius $d=L/\ell^3$ centered at the ends, the field lies in a fixed sufficiently small tubular neighborhood of $GX_0$, and the nearest-orbit reduction has $T$ periods $m,-m$. At infinity use the weak vacuum condition $\operatorname{dist}(X,GX_\infty)\in L^6$. The size of this neighborhood is independent of $L$, and $v$ is chosen well inside it. No derivative bounds, axial symmetry, preferred direction for the remaining scalars or fixed traces at the balls are imposed in this comparison.

The exterior condition retains information about the two-circle stage of symmetry breaking. It is automatic for the constructed exterior. Allowing arbitrary excursions or disappearance of these degrees can change the variational problem. The construction is time symmetric. It does not derive the data by scattering from infinity.

## 2. A stationary exterior

First take the [Abelian equations](split-monopole.md#3-the-two-circles-and-a-unit-higgs-field) on the complement of **unit** balls. Give the $Q,B$ circles their indicated fluxes $(1,\pm1)$ and negatives at the two ends. Put $\zeta=0$ on their boundaries and use the vacuum at infinity. The energy density is
$$
       |F_*|^2+\tfrac{15}{16}|F_B|^2+\tfrac12 |D_B\zeta|^2,\qquad
              F_*=F_Q-F_B/4,\quad D_B=d+\mathrm i A_B .             \tag{2}
$$
Here the $F$'s in the density are unscaled curvatures. Choose the free field $F_*$ to be the difference of the two radial Coulomb fields of flux $2\pi p$. This has bounded energy uniformly in $L$. Since $F_Q=F_*+F_B/4$ has the required integral periods after division by $2\pi$, a $Q$ connection exists. The variation of (2) with respect to the free field is stationary in the interior.

Use an actual weak minimizer for the broken connection and scalar terms, by [the direct method](higgs-flux.md#3-attainment-with-fixed-cores). All electric fields and momenta may be zero. One may cap $|\zeta|$ at $v$ by radial projection. This preserves the vacuum condition, contracts the covariant kinetic norm and costs no potential. We use this bounded minimizer. The choice of the free field is independent of the broken variational problem and changes the minimum by at most $O(1)$. The [energy and residual estimates](higgs-energy.md#5-sharp-lower-comparison) with the indicated change of normalization give (1) and
$$
 \int \left(|F_B|^2+u^2|j|^2\right)\le C L/\ell^2,\qquad
 u=|\zeta|,\qquad j=d\arg\zeta+A_B\quad(u>0).                        \tag{3}
$$
The phase summand is taken as zero off this set. The one-scalar version follows by the vacuum-line projection of [the split problem](split-photon.md#4-the-fixed-source-confinement-problem), or directly with $dj=F_B$ on the nonzero set.

These fields are smooth in interior gauges. For example choose local Coulomb gauge with $A_B\in H^1$ on a ball. The current is in $L^2$ by boundedness of $u$, so the Maxwell equation gives $A_B\in H^2_{\rm loc}$. Then the covariant harmonic equation gives $\zeta\in H^2_{\rm loc}$ by boundedness of $A_B$ and the Coulomb condition. Interior elliptic regularity iterates. The free field has smooth potentials locally. Thus the fields solve the full stationary rigid equations away from the balls by the two exact reductions. We need no boundary regularity at radius one.

## 3. Opening the ends to free evolution

At each end change the data only at radii less than $d$. Use the following operations on successive annuli of widths comparable to $d$, proceeding inwards.

1. Cut the scalar $\zeta$ to zero by a smooth multiplier $0\le a\le1$ with $|\nabla a|^2/(1-a^2)\le C/d^2$ wherever $a<1$. A cosine of a cutoff works. The excess in scalar energy is $O(d)$, since
   $$
        |D(a\zeta)|^2\le |D\zeta|^2+
                           |\zeta|^2|\nabla a|^2/(1-a^2).
   $$
2. With this scalar zero, change the two connections to the radial Dirac connections of the same periods. On an annulus the difference of the two curvatures in each circle is exact. It has a smooth primitive $\alpha$ with $\|\alpha\|_2\le Cd\|d\alpha\|_2$ by the [curl estimate](higgs-flux.md#3-attainment-with-fixed-cores) scaled from a fixed annulus. Since $H^1$ of the annulus vanishes, identify the gauges so this primitive is the potential difference. Multiply it by a cutoff with derivative $O(1/d)$. The resulting magnetic cost is bounded by a constant times the incoming annular magnetic energy plus $O(1/d)$. This is $O(L/\ell^2)$ by (3) and the Coulomb bound. The Cartan adjoints are parallel throughout.
3. In the magnetic block use [the smooth solution (7)](split-monopole.md#4-two-smooth-cores) or its opposite, clipped to $K=0$ and $f=v_j$ in the outer part of the remaining annulus. There the adjoint direction is parallel and the connection is exactly the required radial one in its two local frames. The tail correction costs $O(1/d)$ from $f-v_j=O(1/r)$ and exponential decay of $K$ with its derivatives. The other block stays constant. Take the exact solution at least on $r<d/5$.

The periods $m_j$ are periods of the individual simply connected quaternion factors. Thus this gluing is on an ordinary smooth two-factor bundle trivial over $\mathbb R^3$, with the Abelian reduction away from the two ends. No singular Dirac string remains in the fields. All operations stay in the nonabelian reduction with two adjoints and a bifundamental. Zero momenta solve Gauss. The upper bound in (1) follows, and the lower bound will follow in §5.

**Evolution.** After the two spectators are removed the reduced system is precisely Yang–Mills with a covariantly massless linear scalar representation on $1+3$ dimensional Minkowski space. Use the real representation with the invariant metric of [the reduction](split-monopole.md#2-matrices-for-a-consistent-reduction), or its unitary complexification restricted to the real form with the scalar norm adjusted for the factor $1/2$. There is no potential in these equations. The smooth fields evolve for all time. One applicable local-in-space estimate is [Wei, Yang and Yu, §1.1 and Theorem 1.1](https://arxiv.org/pdf/2203.12143v1#page=4). On every finite ball their weighted initial energies through order two are finite since our data are smooth across its closure. Their bounds on the scalar, covariant gradient and curvature are finite on every strictly smaller closed causal diamond. No decay of the scalar to zero at infinity is needed.

To see the continuation and locality explicitly, in temporal gauge evolve the spatial connection, electric and magnetic fields, scalar, its velocity and its spatial covariant gradient. The principal parts are the Maxwell curl pair, a gradient and divergence pair and time derivatives. The other terms are algebraic in these variables, from replacing ordinary derivatives by covariant ones, commuting the time derivative and the spatial gradient, and forming the current. The defining relations for the magnetic field and scalar gradient propagate by construction and Gauss by current conservation. This symmetric hyperbolic system has speed at most one. A finite bound on these variables continues smooth solutions on smaller diamonds by the differentiated energy inequality and the product estimate for smooth algebraic terms. The spatial connection is bounded there by integrating the electric field in time. Equivalently one can use the ball estimate on successively larger balls and patch by uniqueness. Time reversal gives the past. Embedding back into (4) of [the enhancement](split-monopole.md) solves the full rigid equations, including all the equations normal to the reduction.

Consequently the fields agree locally with the unchanged stationary exterior at distance more than $d+|t|$ from both centers. The balls of radius $L/4$ about the centers are disjoint. Their boundaries stay in this stationary region for $|t|\le L/6$ at large $L$. In a smooth trivialization the unit adjoint of the magnetic block has degree of absolute value one there, opposite at the two ends. This follows from the circle bundle of the adjoint direction, with the primitive $Sp(1)$ period $m_j$ and the Hopf fibration, or by homotopy to (7) through the initial nonvanishing adjoint on the intervening annuli. A change of trivialization extends over the ball. A nonvanishing adjoint throughout the ball would extend this direction, impossible at nonzero degree. The degree statement uses the exact reduction. For $|t|<d/10$ even the portions $r<d/10$ remain the stationary parent cores.

## 4. One loop and the open sphere

About the first center choose a sphere $S$ of radius $r\in[L/4,L/3]$ on which
$$
    \int_S (|du|^2+|D_B\zeta|^2)\le C/\ell,\qquad
    \int_S (|F_B|^2+u^2|j|^2)\le C/\ell^2,\qquad
    \int_S |v-u|^6\le C L^2/\ell^3 .                                \tag{4}
$$
This follows by integration in radius using (1) for the original exterior, (3) and Sobolev on the scalar deficit extended by $v$ in the unit balls as in [the flux proof](higgs-flux.md#5-measuring-outside-the-low-higgs-region). This whole radius range is stationary for the stated interval. On rescaling $S$ to unit radius the $H^1$ norm of the deficit is $O(\ell^{-1/2})$. By the two-dimensional Sobolev inequality its $L^{40}$ norm has the same bound.

Set $\delta=\ell^{-1/4}$ in fixed units. The area with $u\le v-\delta$ is $O(L^2\ell^{-10})$. Coarea in $[v-2\delta,v-\delta]$ gives a regular value $s$ such that on $\Gamma=\{u=s\}\subset S$,
$$
           \operatorname{length}(\Gamma)\le C L\ell^{-21/4},
                \qquad \int_\Gamma |j|\le C\ell^{-5/4}.              \tag{5}
$$
Indeed integrate the first quantity against $ds$ using Cauchy–Schwarz on $du$ and the band area. For the second use $\int_{\rm band}|du||j|$ and (4), since $u\ge v/2$ there. Divide both estimates by the band width and use a common good level. The loops are smooth and finite in number by compactness and regularity.

On $S^+=\{u>s\}$ we have $F_B=dj$, so $|\int_{S^+} F_B|\le C\ell^{-5/4}$. The free field has size $O(L^{-2})$ on the full sphere and flux $2\pi p$. It follows that
$$
                 \frac1{2\pi}\int_{S^+}F_Q=p+O(\ell^{-5/4}) .        \tag{6}
$$
The full sphere still has integral $Q$ flux.

Each component of $\Gamma$ bounds a small disk on $S$ of diameter at most a constant times its length. Indeed the loop lies in a geodesic ball of that radius and the exterior of the ball lies on one side. Use the disk on the other side. Take the maximal disks under inclusion. They have disjoint interiors, contain every smaller disk and have total area $O(L^2\ell^{-21/2})$. Their common exterior is connected and has $u>s$, since the whole low set has vanishing area fraction. The broken line bundle on $S$ has degree $\pm1$ up to the sign convention for $D_B$. Trivialize it outside the disks by the nonzero scalar. In disk frames the resulting boundary windings $n_a$ sum to $\pm1$, so at least one is odd. In that disk $D$, oriented by $S$, with boundary $\gamma$,
$$
 \begin{split}
   \frac1{2\pi}\int_D F_B
      &=-n_a+\frac1{2\pi}\oint_\gamma j=-n_a+O(\ell^{-5/4}),\\
   \frac1{2\pi}\int_D F_Q
      &=-n_a/4+O(\ell^{-5/4}) .                                    \tag{7}
 \end{split}
$$
Thus reversing orientation if necessary fixes a common quarter reading modulo one. The contribution of the free field on the small disk is bounded by its area times $O(L^{-2})$. The absolute broken flux is bounded below by a constant. Cauchy–Schwarz in (4) and the disk area bound force the loop length and even its diameter to be at least $c\ell$.

For any fixed electric lift $(Q,B)$ the phase in period units is $-Qn_a/4+o(1)$ modulo one, up to the holonomy sign convention. The broken lift has dropped out. Split $\gamma$ into equal arcs between two points and traverse them in opposite directions with equal constant speed less than one. The two future timelike paths have common endpoints in spacetime. In the static temporal gauge their relative Wilson factor is the spatial loop factor since the fields on the paths take values in a common torus bundle. Their duration can be taken to be the loop length, which is $o(d)$ by (5). This measurement resolves the $2\bmod 4$ class with limiting factor $-1$ even if the odd disk winding changes with $L$.

## 5. Separation cost against the other gauge and scalar fields

Here we prove the lower half of (1). The comparison uses the normal space at the split orbit and the fact that the relative Higgs plane is a genuine normal summand. The fields need not be in either exact reduction.

### 5.1. The distance detector

In the fixed tubular neighborhood use local frames from the nearest projection to the orbit $GX_0$, so
$$
         X=X_0+Y,\qquad Y\perp\mathfrak g\cdot X_0,\qquad
         \mathcal A=A+P,\qquad A\in\mathfrak t,\quad P\perp\mathfrak t.
$$
The frames have transition functions in $T$. Denote by $z$ the projection of $Y$ to $U$ in these frames. It is a unit-charge section for $A_B$. For a small enough fixed neighborhood,
$$
       |P|+|D_A Y| \le C|D_{\mathcal A}X|,\qquad
       |F_{A,B}|\le C(|F_{\mathcal A}|+|D_{\mathcal A}X|^2).          \tag{8}
$$
Indeed $D_A Y$ is normal, $P\cdot X_0$ is tangent with norm at least $c|P|$, and the perturbation $P\cdot Y$ is small. The first estimate holds separately in each spatial direction. The second follows by projecting curvature to $\mathfrak t$, where $D_A P$ has no component.

Use the invariant scalar
$$
               h=(v-\operatorname{dist}(X,GX_\infty))_+ .
$$
We have $|dh|\le |D_{\mathcal A}X|$ by metric compatibility and the Lipschitz property. The important inequality with no loss of constant is
$$
                            h\le |z| .                              \tag{9}
$$
Here is a verification. Consider first any $Y'$ perpendicular to both the orbit tangent and $U$. We show $|X_0+Y'-gX_\infty|\ge v$ for every $g$. Away from a fixed neighborhood of $T$ this follows by compactness for small $v$ and $|Y'|$. Near $T$ write $g=\exp(P_0)t_0$ with $P_0\perp\mathfrak t$ small and $w'=t_0w\in U$. The squared distance becomes
$$
       |Y'-v w'|^2+|P_0\cdot X_0|^2
                   +O\big((v+|Y'|+|P_0|)|P_0|^2+v|Y'||P_0|\big).
$$
The cross term against $P_0\cdot X_0$ vanishes by normality, and $\langle w',P_0\cdot w'\rangle=0$. The first term is $v^2+|Y'|^2$. Absorbing the errors proves the bound uniformly. Apply it to $Y'=Y-z$ and use the triangle inequality to obtain (9).

### 5.2. Flux on a sphere

Write $E$ for total energy and use only its nonnegative spatial terms. It suffices to consider $E\le C L/\ell$ with a sufficiently large fixed $C$. Use the regularized magnitude $w_\epsilon(h)=\sqrt{h^2+\epsilon^2}-\epsilon$ and put
$$
     e=\mathcal E-\tfrac12 |d w_\epsilon(h)|^2,\qquad
     \mathcal R=\int e,\qquad
     \mathcal M=\tfrac12\int |F_{\mathcal A}|^2\le\mathcal R .
$$
On the inner balls one can take $e=\mathcal E$. Use radii $[2d,L/2]$ about both centers. Discard spheres with $\int_S\mathcal E>\eta$ for a sufficiently small fixed $\eta>0$. Their total radial length is $O(L/\ell)$. Write $e_r=\int_S e$, $k_r=\tfrac12\int_S|F_{\mathcal A}|^2$ for the remaining spheres.

Set $a=C_0(\epsilon+e_r/\epsilon)$ with $C_0$ large. The low region $P_r=\{h\le 2a\}$ has area at least $c/k_r$. To prove this choose a cutoff $\chi(h)$ rising from zero at $a$ to one at $2a$, with derivative bounded by $C/a$. By (9) the phase current $j_z=d\arg z+A_B$ exists on its support, with $dj_z=F_{A,B}$. On a sphere choose the first unit tangent vector along the tangential gradient of $h$ wherever nonzero. In the other unit direction $e_2$ the derivative of $h$ vanishes. Hence
$$
       |j_z(e_2)|\le C |D_{\mathcal A,e_2}X|/a\le C\sqrt e/a
$$
by (8), since the subtracted scalar gradient uses none of this direction. On the transition band $|d\chi|\le C\sqrt e/\epsilon$ using the residual factor $\epsilon^2/(h^2+\epsilon^2)$ on $|dh|^2$. At zero tangential gradient the wedge term vanishes. Thus
$$
      \left|\int_S \chi F_{A,B}\right|
        \le \int_S |d\chi\wedge j_z|\le C e_r/(a\epsilon).
$$
These identities also hold for the Lipschitz detector by the weak chain rule and integration on the sphere. The lost derivatives from the variation of the normal frame do not cost any of the leading scalar coefficient.

The full broken period is $\pm1$. Take $C_0$ large so that the right side is less than $\pi$. By (8) the remaining integral is bounded in absolute value by
$$
                   C |P_r|^{1/2} k_r^{1/2}+C\eta .
$$
Taking $\eta$ small proves the asserted area bound, including when the whole sphere is low.

### 5.3. Capacity

As in [the capacity argument](higgs-energy.md#4-capacity-of-the-low-sets) put uniform probability on each $P_r$ times $dr$, on the retained radii only, to obtain a measure $\nu$. Its mass is $L-O(L/\ell)$ and
$$
 \int h\,d\nu\le C(\epsilon L+\mathcal R/\epsilon),\qquad
 I(\nu)=\iint\frac{d\nu(x)d\nu(y)}{4\pi|x-y|}
        \le \frac L{2\pi}\left[\log(1+C L\sqrt{\mathcal M/L})+C\right].
$$
In the second estimate the sphere density is bounded by $Ck_r$. Omitting radii only decreases the integrals of the pointwise kernel bounds there, with $k_r$ extended by zero in the concavity step. Cut the deficit $w_\epsilon(v)-w_\epsilon(h)$ to zero inside the balls as in §3, leaving it unchanged outside radius $2d$. Denote the resulting function by $f$. It is in $L^6$ by the weak vacuum hypothesis. The cutoff costs $O(d)$ in Dirichlet energy, so
$$
  E\ge\mathcal R+\tfrac12\int|df|^2-O(d)
    \ge \mathcal R+\lambda\int f\,d\nu-\tfrac12\lambda^2 I(\nu)-O(d).
$$
Use $\lambda=2\pi v/(\ell-\log\ell)$ and $\epsilon=K/\ell$ for a fixed large $K$. The term $C\lambda\mathcal R/\epsilon$ absorbs into $\mathcal R/2$, and discarding the bad radii costs $O(L/\ell^2)$ in the linear term. With $x=\ell\sqrt{\mathcal M/L}$ this yields
$$
 E\ge\frac{\pi v^2 L}{\ell-\log\ell}+\frac{\mathcal R}2
        -\frac{\pi v^2 L}{(\ell-\log\ell)^2}
                              \log(\ell/L+C x)-O(L/\ell^2).
$$
Since $\mathcal R\ge Lx^2/\ell^2$ the last three terms together are bounded below by $-O(L/\ell^2)$. This proves (1) and the comparison. The constructed exterior satisfies the neighborhood condition since $|\zeta|\le v$ and this plane is normal to the split orbit. Its nearest projection is exactly the split reduction.

## 6. Limitations and charge test

The phase measured here is an actual holonomy in a source-free solution of the specified rigid theory. Its persistence uses a prepared exterior, finite propagation and two unbounded spectator directions. We have not proved relaxation from general data, unlimited stability of a fixed segment, or that a different preparation with comparable energy must have the same reading. The energy estimate is conditional on maintaining a regular exterior reduction. In particular one can neither infer an absolute lower bound after complete unwinding nor rule out extra monopole production from (1).

If this family defines a physical magnetic reading in the compactification and the single-particle spectral-flow comparison of [the electric test](split-photon.md#5-single-strings) holds, one obtains $C^\vee\subseteq4\mathbb Z\subseteq S$ at the stated level. Corrections to the rigid field equations, the interpretation of the family at fixed quantum couplings, particle survival and the general W17 question are separate issues.

The [finite checks](checks/split_evolution.py) cover the two primitive lifts, phases for all residues, the interval and energy exponents, and algebraic steps in the estimates. Smooth evolution and the variational proof require analytic review.
