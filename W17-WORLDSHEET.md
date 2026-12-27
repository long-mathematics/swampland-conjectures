# W17 · Probing the Wilson obstruction with closed worldsheets

27 December 2026 · [Quantitative lens bound](W17-LENS-BOUND.md) · [Compensating sources](W17-CAPPED-EXIT.md)

**Claim.** On a smooth lens collar, two types of loops of sphere worldsheets suffice for the period identities used in the quantitative bound. They test the ordinary heterotic anomaly on the regular locus without taking a worldsheet through an orbifold point. Under that anomaly law, a zero-thickness defect of finite two-dimensional Hausdorff measure on a link cannot support the required charge with a locally $L^{4/3}$ three-form and smooth ambient anomaly curvature. This includes finite bare quadratic cost in a nondegenerate metric. We give an independent removability proof.

## 1. Anomaly input and sign

Take the usual heterotic sigma model on the smooth region with two level-one $E_8$ current algebras, spin target bundle and no exchange of the blocks. Assume its usual Green–Schwarz cancellation on loops of smooth worldsheet maps avoiding the defect. We work in integral curvature units with

$$
 a=a_1+a_2-\lambda,\qquad \lambda=p_1/2,\qquad
 Q=R(\check a),\qquad dH=Q .
$$

Here $a_i$ are the basic integral classes, $\check a$ the corresponding degree-four differential character, and $R$ its curvature. Data may be subtracted against a consistent vacuum throughout. The sign of $H$ is reversed relative to the convention with gravity first. For a closed family $f:S^2\times S^1\to M$ on the regular locus with oriented image cycle $P=f_*[S^2\times S^1]$, the required identity is

$$
 \exp\left(2\pi i\left[\int_P H-\check a(P)\right]\right)=1 .                \tag{1}
$$

The inverse phase is equivalent. Equation (1) concerns holonomy of the anomaly line, including when the partition function has zero modes.

See [Yonekura, §§2.2 and 2.4, equations (2.27), (2.43)–(2.46)](https://arxiv.org/abs/2207.13858) for the worldsheet cancellation and period law. For the Pfaffian and three-form transport law see [Witten, §2, (2.10)–(2.13), (2.21)–(2.22)](https://arxiv.org/pdf/hep-th/9907041) in the orthogonal gauge example. For simply connected groups and the level of the worldsheet current anomaly see [Tachikawa and Yamashita, §§2.1–2.2 and Appendix C](https://arxiv.org/pdf/2108.13542). Compare the two-block normalization in [Kaidi, Tachikawa and Yonekura, (2.14)](https://arxiv.org/pdf/2411.04344).

Here is why the usual anomaly input gives (1) for these probes. Remove the pure worldsheet gravitational phase by comparison with a constant map on the same worldsheet family. The two current anomalies each have level one. The target spin anomaly of the opposite chirality has class $\lambda$. Thus the relative anomaly polynomial is the representative of $a$ up to the overall sign. The pullback bundles for $\operatorname{Spin}(10)\times E_8^2$ are trivializable on the three-manifold, since the classifying space is 3-connected. They extend over $D^3\times S^1$, with any boundary connections extended over a collar and then into the interior. The sphere spin structure bounds and either spin structure on the circle is allowed. The usual inflow formula on this filling gives the Chern–Simons character modulo one, independent of filling by integrality. Equivalently one can interpolate the pulled-back connections from zero in a trivialization and use the local anomaly on the cylinder. A flat bordism ambiguity depending only on these bundles and spin data vanishes on this boundary. The filling extends the **background bundles**. No filling of the map in the target is presumed.

Even an extra flat spin bordism phase depending on these data and an independent $\mathbb Z/3$ cover vanishes on these families. Any such cover on $S^2\times S^1$ comes from the circle, so extends over the same filling. This argument does not classify extra sectors depending on a reduction of the gauge group, the target map itself or a defect whose influence persists on the collar.

## 2. The two probes

On a six-dimensional link use a free collar $M=S^2_r\times I\times L$, with $I$ an open radial interval and $L=S^3/(\mathbb Z/3)$ around one occupied site. Let $\gamma$ generate $H_1(L;\mathbb Z)$ and let $\partial\Sigma=3\gamma$ as integral chains in a lens slice. One choice projects a hemisphere bounded by a great circle invariant under the deck group, split into three congruent arcs. Write

$$
 \Gamma=S^2_r\times\gamma,\qquad C=S^2_r\times\Sigma,\qquad
 \partial C=3\Gamma .
$$

Assume $\check a$ extends across the collar with smooth curvature, and that only the probes' three-dimensional images must avoid the closed defect set $Z$. In particular the four-chain itself can meet $Z$.

* Transport the external sphere around $\gamma$. If $\Gamma$ misses $Z$, (1) gives $\check a(\Gamma)=\int_\Gamma H\bmod1$.
* Each product of two triangular cells in a subdivision of $C$ is a parametrized four-ball $D$ with corners. If its boundary misses $Z$, take a degree-one map $S^2\times S^1\to S^3$ and compose with the parametrization of $\partial D$. A degree-one map is obtained by collapsing the complement of an oriented coordinate ball and smoothing. This gives a loop of sphere maps, allowing nonembedded maps. Both the pulled-back character and the integrated three-form on the boundary scale with the degree, since the character on $S^3$ is flat by dimension. For piecewise smooth boundaries one can first round the corners in the parameter ball. The boundaries stay in the regular locus by compactness, and the integrals on the rounded balls and faces converge by smoothness of $Q$ and of $H$ near the faces. Consequently (1) and the defining boundary rule of a differential character imply

$$
 n_D=\int_D Q-\int_{\partial D}H\in\mathbb Z .                             \tag{2}
$$

The probe tests ordinary off-shell worldsheet maps. No saddle point of the string action is required.

Take a real cochain lift $h$ with integral characteristic cocycle $c=I_Q-\delta h$, where $I_Q$ integrates $Q$. The [Wilson clutching](W17-CHANGE-OF-LIFT.md) gives $a$ on the collar with mixed summand $\eta\smile\beta\chi_m$, where $\eta$ integrates to one on $S^2_r$. Its evaluation on $C\bmod3$ is $\epsilon=\pm1\bmod3$. Indeed a real lift of the character evaluates on $3\gamma$ to $3\chi_m(\gamma)$ modulo three, giving the Bockstein evaluation on $\Sigma$. Pure internal terms pair trivially. Therefore

$$
 \int_C Q-3\int_\Gamma H
   \equiv \langle c,C\rangle\equiv\epsilon\pmod3 .                        \tag{3}
$$

When the cell faces miss $Z$, the left side is also $\sum_D n_D$. In the flat case $\check a(\Gamma)=-\epsilon/3\bmod1$. Changing both signs conjugates the primitive phase. Adding a globally defined closed three-form on the collar cannot change its period on this torsion cycle.

## 3. An independent removability test

Assume $Z$ has locally finite two-dimensional Hausdorff measure in $M$. Let $H$ be smooth on $M\setminus Z$, with $dH=Q$ there and $H\in L^{4/3}_{\mathrm{loc}}(M)$ in the product metric. First $dH=Q$ holds on all of $M$ as distributions. Indeed on any compact test region cover the relevant part of $Z$ by finitely many balls of radii $b_j<\delta$ centred on $Z$ with $\sum b_j^2$ uniformly bounded. Use the maximum of Lipschitz cutoffs equal to one on each ball and zero beyond its double, with slopes $O(1/b_j)$. The resulting cutoff $\zeta$ satisfies

$$
 \int |d\zeta|^4\le C\sum_j b_j^{6-4}\le C' .
$$

Testing off $Z$ with $(1-\zeta)$ times a smooth test form is valid by approximation. The error from differentiating $\zeta$ tends to zero by Hölder and the vanishing $L^{4/3}$ norm of $H$ in shrinking neighbourhoods. The other errors vanish by absolute continuity.

Choose $\Gamma$ missing $Z$. Such choices exist by generic rotations and radial translation. More explicitly, use independent rotations of $S^2$ and the transitive $SU(2)$ action on $L$ in coordinates $(u,\bar v)$ where the deck action becomes scalar. Together with radial translation these make evaluation at each point a submersion. In parameter space times the three-dimensional domain, the preimage of $Z$ has Hausdorff dimension at most the parameter dimension minus one, by local product coordinates. Its projection therefore has measure zero. Move $C$ by the same transformation.

On a smaller collar containing $C$, average $H$ by these transformations against smooth approximate identities near the group identity. The averages $H_j$ are smooth since the action is locally transitive, equivalently convolution in the group followed by a local smooth section of the orbit map. Exterior differentiation commutes with averaging. Thus $dH_j=Q_j$ with $Q_j\to Q$ uniformly on $C$, and $H_j\to H$ uniformly near $\Gamma$. Ordinary Stokes gives

$$
 \int_C Q=\lim_j\int_C Q_j
 =3\lim_j\int_\Gamma H_j=3\int_\Gamma H ,
$$

contradicting (3). Only the first family was needed here. The borderline exponent agrees with the local three-form flux of fixed nonzero period on normal three-spheres, of size proportional to $b^{-3}$ in four normal dimensions.

The conclusion is a divergence of **bare** energy under the stated continuation and metric assumptions. A finite core, a singular gauge character without a smooth ambient extension, a degenerating kinetic weight or a subtraction changes the question. The [prescribed spreading source](W17-DIFFERENTIAL-EXIT.md) modifies the Bianchi law on an extended region. Its flat alternative can instead change the holonomy in (1). Neither is produced by a mere choice of ordinary heterotic $B$-field on the free collar. Establishing the microscopic law and energy at a defect in the full compactification remains necessary.

AI-generated research note. Internal checks only.
