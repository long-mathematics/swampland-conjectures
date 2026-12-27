# W17 · Minimizing the incoming magnetic and gravitational energy

26 December 2026 · [Product trial](W17-CONVERSION.md) · [First variation](W17-FLUX-RELAXATION.md) · [Seven-plane correction](W17-PLANE-ENERGY.md) · [Audit](W17-MINIMUM-AUDIT.md)

There are two distinct limits. At fixed smooth source profiles and sufficiently weak coupling the incoming energy has a unique global minimum in the warped magnetic ansatz. We give its equations, a global certificate and the first energy improvement over the product trial. At fixed positive coupling, shrinking **both** opposite sources gives infimum tending to **zero**. Any such sequence has unbounded spatial curvature. This last limit is a failure of the unrestricted two-derivative model as a microscopic energy test.

The key step is an exact convex formulation of the **infimum**. Recovering the divergence equality from the convex inequalities uses smooth flux concentrated around curves in five normal dimensions. There is no uniform bound on derivatives in that step.

## 1. Problem and boundary ensemble

Use the incoming branch of [the constraint calculation](W17-BACKREACTION.md) on $N=D_R^2\times B\times[0,H]$, with flat reference metric, hexagonal torus $B$, lateral side $S$ and end faces $F$. Work on the invariant cover. The coordinate source profiles $r_\pm\ge0$ are smooth, supported away from $S$, with $r=r_++r_-$ and $q=r_+-r_-$. Initially there is no wall current. A source approaching a face can be approximated entirely in the bulk. In units of one wrapped tension, with $b>0$ as in the constraint calculation, put $W=\sqrt U$. The magnetic data and the gravitational constraint are

$$
 -\operatorname{div}j=bq,\qquad -\Delta W=\frac{br}{2W}+\frac{|j|^2}{4W^3},
 \qquad j_n=\partial_n W=0\ \text{on }F,\qquad W=1\ \text{on }S .
 \tag{1}
$$

Take the side magnetic trace free unless specified. This includes the old product data. The energy and interaction are

$$
 E(j)=-\frac2b\int_S\partial_n W
 =\int_N\frac rW+\frac1{2b}\int_N\frac{|j|^2}{W^3},\qquad
 E_{\rm int}=\inf E-E_+-E_- .
 \tag{2}
$$

For the free side, a single sign has exact minimum $E_\pm=\int r_\pm$. Indeed with $u=\log W$, $a=j/W^2$ one has

$$
 b(E\mp\textstyle\int q)
 =\int_N \left(2|\nabla u\mp a/2|^2+b(r\mp q)e^{-2u}\right).
 \tag{3}
$$

Equation (3) follows by integrating the corresponding equation in (4). Equality for one sign follows from $U=1+bG r$, $j=\pm\nabla U$, where $G$ is the inverse of $-\Delta$ with Dirichlet side and Neumann faces. Comparing the neutral pair with two isolated units therefore subtracts exactly 2 in this ensemble.

We take classical fields, for instance $j\in C^{1,\alpha}$ and $W\in C^{2,\alpha}$ up to the boundary, $0<\alpha<1$. Even reflection of scalar equations at the faces gives ordinary Dirichlet regularity. For each admissible $j$ there is a unique positive solution, bounded below by 1 and above by $1+G(br/2+|j|^2/4)$. This follows by sub- and supersolutions and monotonicity. The slice is time symmetric and the magnetic four-form is $-*_{5}j$. Its wedge square vanishes. Only the warp factor varies in the metric. We impose neither a static spacetime equation nor a derivative cutoff.

For the convex equivalence use a reflected pair, meaning an isometry interchanges $r_+$ and $r_-$. The RR pair at equal depth has this symmetry. One can instead fix $j_n=0$ on $S$ for arbitrary balanced data. The latter ensemble excludes isolated sources. We specify below which assertions require symmetry. The order-three rotations of $B$ may always be imposed for invariant sources. At fixed normal trace, changes of flux then have zero real relative class since $H^4(N,\partial N;\mathbb R)\simeq H_1(N;\mathbb R)$ has no rotation invariants. This says nothing about torsion or quantum defect states.

## 2. Exact convex problem

Minimize the linear functional $-2\int_S\partial_n u/b$ over $u,a$ with $u=0$ on $S$, $\partial_n u=a_n=0$ on $F$, and the two convex constraints

$$
 v_\pm=\nabla u\pm a/2,\qquad
 -\operatorname{div}v_\pm\ \ge\ |v_\pm|^2+b r_\pm e^{-2u}.
 \tag{4}
$$

For a closed side add $a_n=0$ there. Use the same classical regularity as above. Equalities in (4) are equivalent to (1), by the product rule. Inequalities correspond exactly to solving (1) with

$$
 r'_\pm=b^{-1}e^{2u}(-\operatorname{div}v_\pm-|v_\pm|^2)\ge r_\pm,\qquad
 W=e^u,\quad j'=e^{2u}a .
$$

**Infimum theorem.** The convex and equality problems have the same infimum in either ensemble just described. The same conclusion holds with rotational symmetry imposed. In particular the convex inequalities may be used for upper bounds as well as lower bounds. Attainment does not follow.

**Proof.** The inequality in one direction is immediate. Given a convex competitor, average $(u,a)$ over rotations if desired and, for the free side, over the exchange reflection with $a$ changing sign under exchange. The objective is preserved. In the RR geometry the symmetries generate a finite group. For general reflected data take an involution. The excess signed charge $h=q'-q$ now has zero integral. For a closed side the divergence theorem gives this without exchange. Pointwise $r'-r\ge|h|$. We construct fields with the exact prescribed divergence and energy at most the convex value plus an arbitrarily small error.

**Replacing a diffuse excess by small balls.** Approximate $h$ in $L^2$ by $\sum_i s_i\lambda_i$, $s_i=\pm1$, with disjoint interior Euclidean balls of radii at most $l$, smooth nonnegative radial bumps $\lambda_i$ supported in the balls, masses $m_i$, and $\sum_i s_i m_i=0$. Both the approximation error and $l$ may tend to zero. To see this, pack all but arbitrarily small measure by finitely many disjoint coordinate balls from a Vitali covering, use the centre values and taper on thin outer shells. Reduce the larger total sign by a common factor to balance, omitting the construction for $h=0$. For finite symmetries pack the interior of a fundamental region and copy with signs. For a residual $d=\sum_i s_i\lambda_i-h$ take $k=\nabla(-\Delta_{\rm Neu})^{-1}bd$ with homogeneous Neumann condition everywhere. Thus $-\operatorname{div}k=bd$, $\|k\|_2\le Cb\|d\|_2$ by Poincaré. Reflection at the ends suffices for Hölder regularity.

Within each ball use a common translated radial probability bump $\delta_{i,\eta}$ of tiny radius $\eta$, radially nonincreasing, and solve

$$
 -\Delta u_i=b(m_i\delta_{i,\eta}-\lambda_i)
$$

with $u_i=0$ outside the ball. The enclosed mass difference lies between 0 and $m_i$ for all small enough $\eta$ by boundedness of $\lambda_i$ and the radial mass bound $(t/\eta)^5$ from below for $t<\eta$. Radial integration gives smooth $u_i\ge0$, zero exterior derivative and $\int|\nabla u_i|\le b m_i l$. Put

$$
 c_i=\min_{\text{ball }i} W,\quad S_i=\sqrt{c_i^2+u_i},\quad
 \widehat W=W+\sum_i(S_i-c_i),\qquad
 \widehat j=j'+k+\sum_i s_i\nabla u_i .
$$

Now $-\operatorname{div}\widehat j=b(q+\sum_i s_i m_i\delta_{i,\eta})$. On the balls $\widehat W\ge S_i$, and

$$
 -\Delta S_i=\frac{b(m_i\delta_{i,\eta}-\lambda_i)}{2S_i}
                    +\frac{|\nabla u_i|^2}{4S_i^3},\qquad
 \int\frac{|\nabla u_i|^2}{S_i^3}\le 2b m_i/c_i .
$$

The bound follows by integrating the identity. Consequently

$$
 \left\|\left(\frac{br}{2\widehat W}
       +\frac{|\widehat j|^2}{4\widehat W^3}+\Delta\widehat W\right)_+\right\|_1=o(1)
 \tag{5}
$$

uniformly in small $\eta$ at each packing. In detail, the self squares are covered by the displayed identity. The negative bump terms cost at most $b\sum\lambda_i/(2c_i)$ against the available $b(r'-r)/(2W)$. Their positive shortfall has integral $O(\|d\|_1+l\sum m_i)$ by disjointness and Lipschitz continuity of $W$. Cross terms with $j'$ use its boundedness and the $L^1$ gradient estimate. Those with $k$ use Cauchy–Schwarz with weight $\widehat W^{-3}$ and the integrated self-square estimate. The remaining cost is $O(\|k\|_2+\|k\|_2^2)$. Adding $G$ of the positive residual in (5) produces a supersolution $W_b$ for $\widehat j$ with the original tension $r$. Its side energy increases from the convex value by $o(1)$ since the compact ball corrections leave the side unchanged.

**Canceling the atoms.** Split the equal positive and negative masses into finitely many matched portions. For one portion of mass $m$, convolve an oriented interior polygonal path current with the same probability bump, multiplying by $bm$. Choose the orientation so that the resulting $j_\gamma$ cancels the two unwanted atoms in $-\operatorname{div}\widehat j$. Paths can be taken in local flat charts, or lifted on the torus. The endpoint identity follows by integrating a test function along the path. Average copies if necessary. For fixed paths the norm is at most $Cbm\eta^{-4}$ on a tube of volume $O((L+\eta)\eta^4)$ about a path of length $L$.

Let $Z_\gamma=G F_\gamma$, where $F_\gamma$ is a smooth nonnegative cutoff of height $A\sqrt{bm}\,\eta^{-7/2}$ on the doubled tube, supported in the tripled tube. The local Green lower bound $G(X,Y)\ge c|X-Y|^{-3}$ on this scale gives $Z_\gamma\ge c A\sqrt{bm}\,\eta^{-3/2}$ throughout the original tube by integration on a ball. For sufficiently large fixed $A$,

$$
 -\Delta Z_\gamma\ge \frac{|j_\gamma|^2}{4Z_\gamma^3},\qquad
 \int F_\gamma=O\big(\sqrt{bm}(L+\eta)\eta^{1/2}\big).
$$

Indeed the two sides on the tube scale as $\eta^{-7/2}$. For positive $W_i$,

$$
 \frac{|\sum j_i|^2}{(\sum W_i)^3}\le\sum\frac{|j_i|^2}{W_i^3}
$$

by Cauchy–Schwarz and $\sum W_i^3\le(\sum W_i)^3$. Thus $W_b+\sum Z_\gamma$ is a supersolution for the corrected field, even where tubes overlap. It has the required boundary data. Comparison bounds the exact solution from above and hence bounds its outward energy by that of the supersolution, since both equal 1 on the side. Take $\eta\downarrow0$ **before** refining the packing. The cost of all paths tends to zero at each finite stage. The final field has the exact original divergence and the side trace of the symmetrized competitor. This proves the infimum assertion. $\square$

## 3. A global certificate and the smooth weak-coupling minimum

For an exact datum $(W_0,j_0)$ solve

$$
 \left(-\Delta+\frac{br}{2W_0^2}+\frac{3|j_0|^2}{4W_0^4}\right)\psi=0,
 \quad \psi|_S=1,\quad \partial_n\psi|_F=0 .
$$

Write $p=W_0\psi$, $f=\psi/W_0$, $t=\psi/W_0^3$. The maximum principle gives $0<\psi\le1$. Suppose there is a potential $\varphi$ with

$$
 \nabla\varphi=t j_0,\qquad \varphi|_S=0,\qquad |\varphi|\le f .
 \tag{6}
$$

The zero trace is needed for free side variations. It can be dropped when both magnetic traces are the same. These hypotheses certify a global minimum. Strict inequality certifies uniqueness. Reflection symmetry is unnecessary here.

In fact let $v=\log(W/W_0)$, $A=j/W^2-j_0/W_0^2$, $y=W_0^2\varphi$, and $h(v)=e^{-2v}-1+2v$. For any other exact datum with the prescribed sources,

$$
 \begin{aligned}
 b(E-E_0)={}&\int_N
 \left(2p|\nabla v|^2+\tfrac p2|A|^2+2y A\cdot\nabla v\right)\\
 &+b\int_N(fr+\varphi q)h(v).
 \end{aligned} \tag{7}
$$

To verify this, multiply (4) by $p\pm y$ respectively and sum after integrating by parts. The side term is $bE$ up to the same fixed magnetic work for both data. On subtracting the base expression the term linear in $A$ vanishes by $\nabla y=2y\nabla\log W_0+p j_0/W_0^2$. The coefficient of $\nabla v$ is $2(\psi\nabla W_0-W_0\nabla\psi+\varphi j_0)$ with divergence $-2b(fr+\varphi q)$ and zero end flux. It cancels the linear exponential term. This gives (7), or a lower bound for convex competitors when $p\pm y\ge0$. Both terms on the right are nonnegative since $p\ge|y|$, $r\ge|q|$ and $h\ge0$.

Conversely, at a smooth free-side minimum stationarity forces $t j_0=\nabla\varphi$ with zero side trace by the [first variation](W17-FLUX-RELAXATION.md) and orthogonal projection off solenoidal fields tangent to $F$. For reflected data the inequality in (6) is necessary as well. Indeed adding small nonnegative amounts to $r_\pm$ changes the energy at first order by $\int(f\pm\varphi)\,\delta r_\pm$, using the adjoint equation and any corresponding divergence correction. Such enlarged data are competitors in (4). A negative coefficient would contradict the infimum theorem. When the minimum is sought with symmetry imposed, take the perturbations in symmetry orbits, interchanging signs under exchange. The potential of an exchange-symmetric field changes sign under exchange.

**Existence at weak coupling.** Fix smooth profiles supported away from the edges and use a free side. Set $j_0=bW_0^3\nabla\Theta/\psi$. Solve (1), the adjoint equation and

$$
 -\operatorname{div}\big((W_0^3/\psi)\nabla\Theta\big)=q,\qquad
 \Theta|_S=0,\quad\partial_n\Theta|_F=0 .
$$

At $b=0$ the solution is $(1,1,Gq)$. In Hölder spaces with these boundary conditions the linearization is triangular with three invertible mixed Laplacians on its diagonal. Reflection at $F$ reduces the argument to an ordinary Dirichlet problem. The implicit function theorem gives an analytic small-$b$ solution. Now $\varphi=b\Theta=O(b)$, $f=1+O(b)$ uniformly, proving strict (6). This is a global result even against fields outside the small-field neighbourhood.

**First improvement over the product trial.** Put $R_0=Gr$, $Q=Gq$. Let $P$ be the orthogonal projection onto divergence-free fields with zero normal component on $F$ and free side, and $J=P(R_0\nabla Q)$. Then

$$
 \begin{aligned}
 W_0&=1+bR_0/2+O(b^2),&\psi&=1-bR_0/2+O(b^2),\\
 j_0&=b\nabla Q+2b^2J+O(b^3),&
 j_{\rm prod}&=b\nabla Q+b^2J+O(b^3),\\
 E_{\min}&=E_{\rm prod}-\tfrac12 b^3\|J\|_2^2+O(b^4),&
 E_{\rm int}&=-2b\langle r_+,G r_-\rangle+O(b^2).
 \end{aligned} \tag{8}
$$

Indeed $1/t=1+2bR_0+O(b^2)$ and the higher flux coefficients are solenoidal. In $D\nabla C-C\nabla D$ the second-order nongradient term before projection is $(R_0\nabla Q-Q\nabla R_0)/2$. The discarded gradients have potentials zero on $S$. The two $W$ fields differ by $O(b^3)$ by the scalar equation. Substitution in (7) gives (8). The last equality follows by expanding $r_+/D+r_-/C$ in the product energy. Nonzero $dR_0\wedge dQ$ anywhere suffices for strict cubic improvement.

For shrinking separated units this two-form is nonzero somewhere for all sufficiently small radii. Otherwise the two distinct limiting Green functions would have parallel gradients everywhere off their poles by local smooth convergence. On a regular patch one would then be a function of the other. Harmonicity forces that function to be affine, and unique continuation contradicts the distinct poles. The estimates in (8) are **not uniform** in the radii.

## 4. The other order of limits

Suppose the two unit profiles have supports of diameters at most $C\epsilon$ near separated points away from the side and densities at most $C\epsilon^{-5}$. They may approach an end face. Then in the reflected free-side problem or the balanced closed-side problem,

$$
 c\min(1,\epsilon^{3/2}/\sqrt b)
 \ \le\ \inf E\ \le\
 C'\min(1,\epsilon^{3/2}/\sqrt b).
 \tag{9}
$$

The constants depend on the fixed box and profile bounds. For the lower bound let $\nu=-\Delta W$ with $\nu(N)=bE/2$. Then $W=1+G\nu$, $\|Gr\|_\infty\le C\epsilon^{-3}$ by the five-dimensional Green singularity, and

$$
 4\le \int rW \int r/W \le (2+C b E\epsilon^{-3})E .
$$

For the upper bound choose $a=0$, $-\Delta W=br/W$. These are enlarged sources $r'_+=r'_-=r$. The convex value is $2\int r/W\le4$. On either support the local Green lower bound gives $W\ge c b\epsilon^{-3}\int r_\pm/W$ there, and hence $\int r_\pm/W\le C\epsilon^{3/2}/\sqrt b$. The Neumann image preserves these bounds up to a fixed factor. The infimum theorem proves (9). For **any** balanced pair with free side the same upper bound follows from the closed-side construction, even without reflection.

In particular the iterated free-side limits of the total energy are 2 if the weak-coupling limit comes first and 0 if the point limit comes first. Their interaction energies are 0 and $-2$, respectively. The latter limit is independent of separation at fixed distinct centres. It does not supply a continuous low-barrier path or an admissible singular state. At any fixed nonzero radius the lower bound is positive.

**Curvature test.** The sectional curvature of a plane spanned by two parallel fibre directions of the spatial metric is

$$
 K_{\parallel}=-\tfrac14|\nabla W^{-2/3}|^2
$$

with the flat coordinate gradient. This follows from the fibre warp $W^{-1/3}$ over $W^{4/3}dY^2$. For $E$ small (2) forces $\max W\ge 2/E$. With $K=\sup |K_{\parallel}|$, the Lipschitz estimate for $W^{-2/3}$ therefore gives $W\ge2$ on a ball of radius $l=c\min(1,K^{-1/2})$ about a maximum, intersected with $N$. Reduce $c$ for the fixed box. Its volume is at least $c' l^5$. Uniformly in $Y$, the integral of $G(X,Y)$ on such a ball is at most $C l^2$ by the local singularity and reflection. Integrating $W-1$ gives $l^3\le C bE$. Thus for sufficiently small $E$ and $bE$,

$$
 \sup |K_{\parallel}|\ \ge\ c(bE)^{-2/3}.
$$

Even a bound on this one family of sectional curvatures precludes the zero-energy limit at fixed $b$. The result does not show the physical energy is zero, and imposing a curvature bound by hand would introduce a new model parameter.

## 5. Scope

The convex problem concerns arbitrary smooth magnetic fluxes at fixed coordinate sources in a restricted gravitational metric. It does not vary the reference metric, impose a bound on curvature, resolve the six fixed-plane intersections or handle the anisotropic junction of a general outgoing wall instanton. The smooth minimum is a useful background on which to compute the [first localized correction and its magnetic response](W17-PLANE-ENERGY.md). Adding a point interaction to the limiting number in (9) would discard the field dependence of that correction.

AI-generated research note. Internal checks only.
