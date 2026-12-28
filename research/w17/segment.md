# A finite magnetic array with one asymptotically flat end

**Classical result.** A fixed periodic cell from the [magnetostatic construction](periodic.md), chosen sufficiently dilute, can be retained in successively longer exact Einstein–Maxwell initial data. The central part remains static in its local development for a time growing as a positive power of the number of cells. An exterior return field near the two tips gives opposite fractional fluxes with uniformly bounded Maxwell energy outside the cut. The entire slice has one asymptotically flat end. The construction uses no matter current or prescribed surface stress.

There is an important limitation for W17. The local electromagnetic energy per cell is positive, but the ADM mass per cell tends to zero. The magnetic periods are integral through handles, and the fraction is a continuous property of the geometry. The construction does not establish a conserved fractional magnetic sector, a confining force on a pair of objects, or the realization of the initial topology in quantum gravity.

## 1. Statements and scales

Fix $0<f<1/2$. Use the unit-period coordinates of the [periodic note](periodic.md). Choose its positive lapse exponent $0<\kappa<1/4$ sufficiently small as specified below. Put
$$
 A=\kappa(1-\kappa),\qquad B=1-\kappa,\qquad
 \lambda(\rho)=(1+\rho^2)^{(1-A)/2}.
$$
The Weyl functions $U,k,a$ have $U\sim\kappa\log\rho$, $k=\kappa^2\log\rho+k_\infty+o(1)$ and $a\to\epsilon f$. Restore the **same** length factor $L=1/(e\epsilon)$ for every segment, scaling the two-form by $L$. Thus the local charges in units of $2\pi/e$ are integers. All order bounds below are in cell units. Constants may depend on the chosen cell and exclude the length parameter $n$.

For every sufficiently large integer $n$ the construction gives the following.

* The charges of the retained bifurcation spheres consist of $2n+1$ opposite pairs and $2n$ neutral spheres. They are identified in pairs to give $3n+1$ handles and no inner boundary.
* The Maxwell energy on the whole initial slice is $(2n+1)E_{\rm cell}+O(1)$, where $E_{\rm cell}>0$ is the proper Maxwell energy of one complete periodic cell. The ADM mass satisfies $0\leq m_{\rm ADM}\leq C n^{1-A}$. These are different energy statements.
* At a cut across either tip a meridian at radius $1\ll r\ll n$ has an exterior spanning surface reading $\pm f+O(e^{-\delta r})$ in magnetic units. The return field has finite energy uniformly in $n$. The field near a middle meridian can be observed in the exact static region for times $|t|<c n^{B^2}$, in the Killing coordinate of the cell.
* All compact minimal surfaces are excluded from the large-radius part of the retained body and the added exterior. This is an initial-slice assertion. It is not a determination of the spacetime event horizon.

The time interval is for the central region. Evolution at the ends, including how far they accelerate, is not fixed by this estimate.

## 2. Cutting a mean-convex sphere with positive intrinsic curvature

The retained body in Weyl coordinates is symmetric about $z=0$. Its upper boundary has a tip at $Z=n+3/8$ in a zero-potential gap. For small enough rods this choice is strictly between the right charged rod and the neutral rod. Write the boundary as $z=Z-P_R(\rho)$ until it meets the equator at $\rho=R$. Choose a smooth nonincreasing function $\chi$ equal to one through $1/4$ and zero from $1/2$ onwards. Use
$$
 P_R(0)=0,\qquad P_R'(\rho)=\frac{\rho}{\sqrt{R^2-\rho^2}}+
    c_0\chi(\rho/R)\frac{\rho}{\sqrt{1+\rho^2}} .
$$
Fix $0<c_0<1/4$ with $c_0\|\chi'\|_\infty<1/2$. Choose $R$ by $P_R(R)=Z$. This is possible with $R\asymp n$, by continuity and the bounds $R\leq P_R(R)\leq(1+c_0)R$. Near the equator $z=\sqrt{R^2-\rho^2}$ exactly. The tip is smooth by evenness. Use the reflected lower half.

Let $\sigma$ be Euclidean profile arclength on the upper half, with tangent $(\cos\alpha,-\sin\alpha)$ and outward normal $\nu=(\sin\alpha,\cos\alpha)$ in $(\rho,z)$. Dots below denote $\partial_\sigma$. The two Euclidean principal curvatures obey
$$
 c[(1+\rho)^{-3}+R^{-1}]\leq\dot\alpha
 \leq C[(1+\rho)^{-3}+R^{-1}],\qquad
 \frac{c}{1+\rho}\leq\frac{\sin\alpha}{\rho}\leq\frac{C}{1+\rho}.
$$
Indeed $\tan\alpha=P_R'$, with $\dot\alpha=P_R''/(1+P_R'^2)^{3/2}$. On the transition interval the only negative contribution to $P_R''$ is smaller than $1/(2R)$. Outside the transition use the explicit derivatives near zero and the circle near the equator.

Let $h,H,K$ denote the induced two-metric, outward mean curvature (trace convention) and intrinsic Gaussian curvature. With $s$ proper profile arclength and $b=\rho e^{-U}$ the orbit radius, one has
$$
 ds=e^{k-U}d\sigma,\qquad h=ds^2+b^2d\varphi^2,\qquad
 H=e^{U-k}\left[\dot\alpha+\frac{\sin\alpha}{\rho}
                  +\partial_\nu(k-2U)\right],
$$
$$
 b_s=e^{-k}\left[(1-\rho U_\rho)\cos\alpha+\rho U_z\sin\alpha\right],
 \qquad K=-b_{ss}/b .
$$
The following bounds are uniform for large $n$:
$$
 H\asymp\lambda^{-1},\quad
 c\,e^{2(U-k)}(1+\rho)^{-4}\leq K\leq C\lambda^{-2},\quad
 |F_{\rm tan}|_h^2<K/4,\quad
 |\nabla_h\lambda|\leq C,\quad |\Delta_h\lambda|\leq C/\lambda.          \tag{1}
$$

Here are details of the smallness choices. First choose the neutral rod parameter $\tau$ small, then the magnetic parameter $\epsilon$ small for this fixed $\tau$. On a short initial tip interval the coordinates stay a fixed distance from all rods, by the choice of $Z$ and the bound on $P_R'$. There the metric functions are uniformly close to flat in smooth norms. This follows for the neutral seed from the rod integrals with separated observation points, and for the magnetic deformation by the fixed-rod estimates and smooth parameter dependence. The axis conditions give $b_s=1+O(\rho^2)$ and the perturbation of $\dot b_s$ from the Euclidean value is small times $\rho$. The tip bound thus includes the pole itself.

Starting a fixed small positive distance in $\rho$ from the pole, the error in $U-\kappa\log\rho$ and in $k-\kappa^2\log\rho-k_\infty$ is bounded through two derivatives by $\eta e^{-\delta\rho}$, with $\eta$ arbitrarily small by these choices. For the neutral solution this follows by the rod kernels on compact subcylinders and the nonzero Fourier modes outside. For the magnetic solution use the end norms in the local assertion of the periodic note, decreasing $\delta$ if needed. Also $k_\infty$ stays bounded by integration from a fixed gap. In $-\dot b_s$ the two leading terms after factoring out $e^{-k}$ are
$$
 B\sin\alpha\,\dot\alpha+B\kappa^2\cos^2\alpha/\rho .
$$
The first dominates a positive constant times $(1+\rho)^{-3}$ here. The errors are at most $C\eta(1+\rho)e^{-\delta\rho}$ and the mean-curvature error relative to its Euclidean bracket is bounded by $(2\kappa-\kappa^2)\sin\alpha/\rho+C\eta e^{-\delta\rho}$. This proves both curvature estimates. Differentiating $\lambda$ in $h$, using $b_s/b$ and pole regularity, gives the last bounds. Finally the tangential field has norm $e^{2U-k}|\dot a|/\rho$, smooth at the tips, arbitrarily small there and exponentially decaying away from them. Its squared norm can therefore be made less than $K/4$ everywhere. In the same gauges $\mathcal A=a\,d\varphi$ on the sphere satisfies $|\mathcal A|_h\ll1$ uniformly. It is globally smooth because $a=0$ on both tip axes.

## 3. The constraint equation on the exterior collar

On a layer outside the cut use a coordinate $t$ increasing outwards, unrelated to spacetime time. Write
$$
 g=N^2dt^2+h_t,\quad \bar A=\tfrac12\partial_t h_t,\quad
 \bar H=\operatorname{tr}_{h_t}\bar A,\quad F=dt\wedge\alpha+\beta .
$$
Use $|F|_g^2=|\alpha|_{h_t}^2/N^2+|\beta|_{h_t}^2$ in form conventions. Extrinsic curvature of the spatial slice and electric field both vanish. Take $F$ closed. The only remaining equation is scalar curvature $\mathcal R(g)=2|F|_g^2$. The mean curvature variation formula, or direct computation, gives
$$
 \bar H\,\partial_t N=N^2\Delta_{h_t}N+
 \frac N2\left(\bar H^2+|\bar A|^2+2\partial_t\bar H+2|\alpha|^2\right)
 -N^3(K_t-|\beta|^2).                                                  \tag{2}
$$
Here $K_t$ is Gaussian curvature and the Laplacian has nonpositive spectrum. This uses the parabolic scalar curvature method of [Bartnik](https://doi.org/10.4310/jdg/1214453422). If $\bar H>0$ and $K_t>|\beta|^2$, smooth positive data continue over any fixed compact smooth collar with these strict conditions. At extrema one obtains a finite upper exponential bound from the linear term, then a positive lower bound from the resulting bounds on the reaction coefficients. The scalar uniformly parabolic equation then has interior Hölder estimates and smooth continuation by parabolic regularity.

First take a short Gaussian normal collar of the cut in the original periodic solution, writing its leaves as $h^{\rm old}_q$, $q=0$ at the cut. This is available on the whole sphere for a short distance for every fixed $n$. The potential has only an azimuthal component, since the normal geodesics have zero angular momentum. Denote its pullback by $\mathcal A^{\rm old}_q$. Take nonnegative smooth derivatives $p',q'$ with sum one, initially $(0,1)$ and finally $(1,0)$ over a layer $[0,\gamma_n]$, both functions starting at zero. Set
$$
 h_t=e^{2p(t)}h^{\rm old}_{q(t)},\qquad F=d\mathcal A^{\rm old}_{q(t)}.
$$
Then $\bar H=2p'+q'H^{\rm old}_{q(t)}>0$. For a short enough layer (1) implies $K_t>|\beta|^2$. Start (2) with $N=1$. It agrees exactly with the old solution during the initial unmodified subinterval. Hence the match is smooth.

One needs control despite a potentially rapid change of $p'$. Put $w=N/\bar H$. Then the large derivative cancels, leaving
$$
 \partial_t w=w^2\Delta_{h_t}(\bar H w)+
 \frac{w}{2\bar H}(\bar H^2+|\bar A|^2+2|\alpha|^2)
 -\bar H w^3(K_t-|\beta|^2).                                           \tag{3}
$$
For fixed $n$ all spatial coefficients and the derivatives in this formula stay bounded independently of small $\gamma_n$, with lower bound for $\bar H$. The trial barriers $H^{-1}\pm C_n t$ bound $w$ for sufficiently short time, by evaluating (3) on them and taking $C_n$ large. Choose $\gamma_n$ so the Maxwell energy of this first layer is below $1/n$, and its final metric $\hat h$ retains (1)'s intrinsic estimates with fixed slack. Indeed $N$ and $1/N$ stay bounded for fixed $n$ and $|\alpha|,|\beta|$ are bounded there independently of layer thickness. The final lapse is uniformly comparable to $2/H$ since $\bar H=2$ at that end. No lower bound on $\gamma_n$ is required.

## 4. Return field with bounded energy

Restart the collar coordinate at zero and follow the homothetic leaves over a fixed small interval $0\le t\le t_*$. Use
$$
 h_t=e^{2t}\hat h,\quad N=e^t u,\quad
 F=d(\xi(t)\hat{\mathcal A}),
$$
where $\hat{\mathcal A}$ is the last old potential, and $0\leq\xi\leq1$ equals one near zero and vanishes near $t_*$. Choose $\|\xi'\|_\infty\le C/t_*$. The metric and field agree with the previous prescription on an overlap. Equation (2) becomes
$$
 2u_t=u^2\Delta_{\hat h}u+
 (1+e^{-2t}(\xi')^2|\hat{\mathcal A}|^2)u
 -u^3(\hat K-e^{-2t}\xi^2|d\hat{\mathcal A}|^2),                       \tag{4}
$$
where all norms and derivatives on the right are intrinsic to $\hat h$. There are bounds
$$
 c\lambda\le u\le C\lambda .
$$
Initially they follow from (1) and (3). A small constant times $\lambda$ is a lower barrier, since $|\lambda\Delta_{\hat h}\lambda|+\lambda^2\hat K$ is bounded. For an upper barrier take $D(t)\lambda$ with $D(0)$ larger than the initial ratio. With $\|\xi'\hat{\mathcal A}\|_\infty\le1$ it suffices to take $2D'=2D+C D^3$ by the same estimates. First choose $t_*$ smaller than the existence time of this scalar upper barrier, then shrink the cell magnetic parameter if needed to enforce the bound on $\xi'\hat{\mathcal A}$. All geometric constants in (1) and the initial ratio bounds may be fixed uniformly for sufficiently small $\epsilon$. Choose the short collars afterwards. These choices are independent of $n$ except for $\gamma_n$.

After integrating in $t$, the proper Maxwell energy of this layer is bounded by a constant times
$$
 \int \left(\lambda^{-1}|\hat{\mathcal A}|^2+\lambda|d\hat{\mathcal A}|^2\right)dA_{\hat h}.
$$
The second term is bounded by exponential decay away from the tips. In using the original sphere for these estimates we can require the first collar to change the two integrals by less than $1/n$, by continuity for fixed $n$. The first integrand with its area element on the original sphere is
$$
 a^2\,\frac{e^k}{\rho\lambda}\,d\sigma\,d\varphi .
$$
At a pole $a=O(\rho^2)$. For $\rho\ge1$ this is bounded by $C\rho^{-2+\kappa}d\sigma\,d\varphi$ because $\kappa^2-1-(1-A)=-2+\kappa$. The integral stays bounded. On $\rho<R/2$ use $d\sigma\le C\,d\rho$, and on the remaining arc use its length $O(R)$. This is why spreading the return over the local meridian scale in the collar matters. A fixed-thickness transition independent of position need not give such a bound.

## 5. Vacuum continuation and mass bound

Past the cutoff the initial magnetic field vanishes. The last two-sphere has positive Gaussian curvature. It is a smooth surface of revolution and embeds as a strictly convex Euclidean surface. In arclength coordinates the orbit radius $b$ satisfies $b''=-K b<0$ off the poles and the end slopes are $1,-1$. Use this radius and height derivative $\sqrt{1-b'^2}$, with the polar expansions ensuring smooth caps.

Let $h^{\rm E}_v$ be the metrics of its outward parallel surfaces in Euclidean space, starting at $v=0$. To avoid a corner when changing foliations, use another short transition $h_t=e^{2p(t)}h^{\rm E}_{q(t)}$ with the roles of $p',q'$ reversed from §3. The initial homothetic prescription continues unchanged for a short time. The terminal prescription is that of parallel surfaces, after a constant scaling and a change to their Euclidean distance parameter. Both $\bar H$ and $K_t$ are positive. Equation (2) therefore joins the two prescriptions smoothly. Take this transition no longer than one in the indicated coordinate.

Now use [Shi and Tam, Theorem 2.1 and Lemma 4.2](https://arxiv.org/abs/math/0301047v1) with the resulting smooth positive lapse on the convex surface. Their outward scalar-flat metric is asymptotically flat, with
$$
 m_{\rm ADM}\leq\frac1{8\pi}\int (H_{\rm E}-H_{\rm actual})\,dA
 \leq\frac1{8\pi}\int H_{\rm E}\,dA ,
$$
where the mean curvatures are traces in the Euclidean and constructed metrics. Use the theorem only for the parallel part. The preceding collars already provide smoothness across all interfaces.

The generating profile length of the original sphere is $O(R^{1-A})$ by integrating $e^{k-U}d\sigma$. This bound persists through the thin first transition, the fixed homothety and the last transition. For the last one a Euclidean parallel shift adds at most the shift times $\pi$ to the convex profile length before scaling. For a convex surface of revolution the integral of the parallel principal curvature is at most $2\pi$ times the profile length, and that of the meridional curvature is at most $2\pi^2\max b$ by total turning. Thus $m_{\rm ADM}\le C n^{1-A}$. Nonnegativity follows from the positive mass theorem after the completion below.

## 6. Handles and compact minimal surfaces

Before identification the retained static exterior is a ball with $6n+2$ disjoint spherical boundaries removed from its interior, followed by the extension to infinity. Each Weyl rod represents a two-sphere. The corner coordinates in the [periodic calculation](periodic.md) give the smooth structure. Equivalently the rotational orbit half-plane has disjoint boundary intervals for the rods, and collapsing the azimuthal circle on the intervening gaps gives the ordinary exterior of disjoint balls.

At each integer $j$ from $-n$ to $n$, pair the two charged spheres centered on opposite sides of $j$ by $z\mapsto 2j-z$. Pair the $2n$ neutral rods at successive half integers in adjacent pairs by reflection about their integer midpoint. These are orientation-reversing isometries of the boundary spheres with their induced boundary orientations. Each reflection preserves the two-form, since $a$ is even about the corresponding midpoint. The proper normal expansion across a throat has even tangential metric and two-form components and odd mixed components. This follows from the rod and corner expansions or from the local reflection in the doubled static slice. Gluing the collars by the indicated boundary identification and reversal of normal coordinate is therefore smooth. Pairing nearest neighbors avoids inserting a direct shortcut between distant cells.

The resulting complete orientable manifold has one end and $3n+1$ handles. Topologically it is a connected sum of that many copies of $S^2\times S^1$ with a point removed. Its two-periods are generated by the identified spheres. Each has magnetic flux $0$ or $\pm2\pi/e$ by the rod calculation. Thus all closed periods are integral in probe units and an ordinary circle connection exists. There is no distributional magnetic current. The Maxwell energy per full static cell is
$$
 E_{\rm cell}=\frac14\int_{\text{one period}}\frac{e^U}{\rho}|\nabla a|^2\,d\rho\,dz .
$$
It is finite by the regular corner expansions, smooth axes and exponential decay. It is strictly positive by the distinct gap constants. For bounded $\rho$ the cut changes the integral relative to $2n+1$ full cells by at most a fixed number of periods. For $\rho\ge1$ use $P_R(\rho)\le(1+c_0)\rho$ and exponential decay, including the omitted part $\rho>R$. This proves the asserted $O(1)$ bound after adding §§3–5. The factor $L$ for physical units multiplies both the masses and the bound on the excess by a fixed constant.

A compact minimal surface cannot enter the outward extension past the cut. Its maximum outward foliation parameter would be a tangency on the inner side of a strictly mean-convex leaf. In the static part, a coordinate cylinder with large enough $\rho$ has outward mean curvature
$$
 e^{U-k}(\rho^{-1}+\partial_\rho k-2\partial_\rho U)
 =e^{U-k}\left(B^2/\rho+O(e^{-\delta\rho})\right)>0 .
$$
Taking the maximum of $\rho$ excludes compact minimal surfaces from this region as well. The coordinate $\rho$ is continuous down to the identified rods, where it vanishes. This does not exclude more complicated horizons close to the cores.

## 7. Flux through the exterior of an end

At the upper tip the axis value of $a$ is zero. On the cutting sphere take the meridian at Weyl radius $r$, with $1\ll r\ll R$. Sweep it through the exterior collar keeping its angular coordinates on the leaves fixed. The azimuthal coefficient of the potential goes from $a(r,Z-P_R(r))$ to zero. By direct integration the flux through this annulus, divided by $2\pi$ before length rescaling, is
$$
 -a(r,Z-P_R(r))=-\epsilon f+O(e^{-\delta r})
$$
in one orientation. It can be closed at the outer circle with a cap in the field-free region, or continued farther there without changing the result. Reversing the end with consistent outward orientation reverses the sign. The variation where $\xi$ changes is through a proper thickness comparable to $\lambda(r)$, by (4). Thus the result also measures flux in the added exterior. It does not depend on counting a formal string on the axis.

For a smaller puncture, complete the spanning surface by an inward annulus of fixed $z=Z-P_R(r)$ in the original geometry, down to radius $r_0$ with $1\ll r_0\ll r$. This replaces $r$ by $r_0$ in the exponential bound. The meridian bounds in the explicit exterior gauge of this surface. Restoring $L$, the reading is $\pm f+O(e^{-\delta r_0})$ in magnetic units. This agrees modulo integers with the AB phase in the body. Surfaces going instead through handles can differ by integer periods. The field outside the cap has been prescribed through a smooth free choice of spatial Maxwell data. No calculation here selects a unique dynamical distribution for it.

## 8. Lifetime in the middle

In the original static exterior the meridional optical line element is $e^{k-2U}(d\rho^2+dz^2)^{1/2}$. A causal curve pays at least this much Killing time for any meridional displacement. The optical distance to a rod diverges, including at its endpoints, by the Rindler form of the metric. Throughout the retained region
$$
 e^{k-2U}\geq c(1+\rho)^{\kappa^2-2\kappa}.
$$
This follows at large $\rho$ from the end expansion and at bounded $\rho$ from the fixed cell, regular gaps and the horizon expansions. The Euclidean distance to the cut from $|z|\leq c_1 R$, $\rho\leq c_1 R$ is at least $c_2 R$ for positive constants with $c_1$ small. Hence the optical travel time from the cut is bounded below by
$$
 c R^{1+\kappa^2-2\kappa}=c R^{B^2}.
$$
By domain of dependence, the part of the periodic exterior within this time range in the middle embeds in the local development of the constructed data. Indeed one uses the common open exterior on the initial slice, omitting the bifurcation spheres. Neither the changed topology beyond them nor the exterior extension can send a signal there within the indicated static time. This is an application of uniqueness for the Einstein–Maxwell Cauchy problem. It presumes no future global regularity of the caps.

For instance a timelike meridian path at $\rho=R^\gamma$, $0<\gamma<1$, with fixed subluminal local speed has circuit time $O(R^{\gamma(1-2\kappa)})$ in these coordinates. The difference of the exponents is $(1-\gamma)(1-2\kappa)+\kappa^2>0$. Thus an unbounded number of circuits can fit. These are allowed paths of test observers. Their propulsion, charged detector coherence and the quantum lifetime of the geometry are independent questions.

## 9. Implications and tests

The [free pulse](pulse.md) can imitate a measurement but loses its core. This array maintains a static central field and a fixed cell geometry for times tending to infinity. It is still a composite of ordinary magnetic throats, and the constraint construction puts the end flux in by a choice of data. Finite electromagnetic excess does not give finite excess in the ADM mass after subtracting a **positive** linear term in the number of cells. Such a subtraction would diverge negatively by the upper bound in §5. Proper distance measured on the central line, minimum distance in the exterior and length defined through the asymptotic geometry need not agree. An interpretation requiring a force law, a fixed end species or a preferred quantum state needs additional evidence.

The [companion script](checks/finite_chain.py) checks the scalar curvature in diagonal coordinates, the lapse substitution, homothetic flow, power counts and pairings. The geometric estimates, elliptic construction of the periodic input and parabolic existence argument are analytic. This is a research calculation without external verification.
