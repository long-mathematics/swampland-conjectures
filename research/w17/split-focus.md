# Focusing at the join and an exact cap evolution

**A limitation of the smooth pair, 29 December 2026.** Take the [eleven-dimensional initial data](split-pair.md) with the cylindrical join of [the replacement](split-surgery.md#1-replacement-and-metric). Two statements have different hypotheses.

1. The product join itself gives a future incomplete outward null normal and a past incomplete outward null normal in the maximal globally hyperbolic development. With the local choices fixed as the segment grows, there is an upper bound on their initial-normalized affine lengths independent of segment length. No exterior falloff in time or censorship assumption is needed.
2. There is a choice inside each inserted cap, preserving the long central data, exterior measurement and intrinsic exterior geometry, where one can prove actual scalar curvature blowup at a timelike geodesic in **both** directions. The elapsed proper times are less than the physical radius of an inserted sphere. This extra construction is not needed for the first statement.

Neither statement puts the exterior comparison experiment behind an event horizon. Its causal access to infinity is a separate problem.

## 1. A surface with nonzero shear

First put the spectator on a circle. In the collar where the old radius is frozen at $\epsilon$, before the metric interpolation, take one radial section of the join. Including the spectator this is a closed nine-manifold $S$ on the ten-dimensional Cauchy slice. Its other factor is the normal four-sphere bundle over the compact four-manifold $M$ of [the global replacement](split-pair.md#3-a-global-replacement-with-the-correct-spin-shift). It bounds the compact inserted part $D$, including any intervening collar. The outside extends to infinity. The metric of the collar is a direct product with its radial interval, so its section has zero spatial second fundamental form.

Write $n$ for the future unit normal of the initial slice, $v$ for the unit outward spatial normal of $S$. Use $\nabla n$ for the sign of $K$ in [the constraints](split-pair.md#5-the-constraints-with-one-spectator-and-the-adm-energy). Reversing this convention interchanges time directions in our calculation. The null second fundamental forms on $S$ for $\pm n+v$ are $\pm K|_{TS}$, with
$$
      K|_{TS}=\operatorname{diag}(k,k,k,k,k,k,k,k,-8k),\qquad
      72 k^2=\mathcal R-\mathcal E>0 .
$$
The signs also give zero trace for the two inward normals. Thus each outward expansion vanishes but the shear has squared norm $72k^2$.

For an affinely parametrized outward null normal with one of the stated initial vectors, until a focal point,
$$
 \frac{d\vartheta}{d\lambda}
    =-\frac{\vartheta^2}{9}-|\sigma|^2-\mathbf{Ric}(\dot\gamma,\dot\gamma).
                                                                    \tag{1}
$$
The null contraction is nonnegative. In the [four-form Einstein equation](split-stationary.md#1-setting-and-conclusions) it is proportional to the squared norm of the contraction of the four-form with the null tangent. Only components in the spacelike screen contribute in a null frame. In particular
$$
                    \vartheta(0)=0,\qquad
                    \vartheta'(0)\le -72k^2<0 .                     \tag{2}
$$
No null generic condition at an unknown later time has to be assumed.

## 2. An incomplete generator in each direction

Use the separating-surface argument of [Eichmair, Galloway and Pollack, proof of Theorem 3.2](https://arxiv.org/pdf/1204.0278v2#page=5), with screen dimension nine in (1). We recall the part that selects the **outward** family. The boundary $\partial J^+(D)$ is an achronal boundary without edge, containing $D$ as its initial part. It is noncompact. Otherwise projection along a timelike flow to the connected noncompact Cauchy surface would have nonempty compact open image by invariance of domain. Outside $D$ the boundary points are reached by null generators from $S$ going normally outward. This follows from compactness of $D$, global hyperbolicity and the first variation, since an inward start would allow a timelike connection from a nearby interior point of $D$. No focal point to $S$ can be strictly before a point on such a generator.

There is an inextendible outward boundary generator. For example take generators reaching points leaving every compact set and take a limit of the initial unit-normalized vectors on $S$. Every compact affine subinterval before the limiting geodesic's endpoint belongs to the boundary by continuous dependence and closedness. The approximating endpoint parameters cannot stay below such an interval's upper end on a subsequence, since their images would stay compact. This proves the assertion whether or not the limiting parameter range is finite.

By (2) the expansion is strictly negative after a short time. From $\vartheta'\le-\vartheta^2/9$, if $\vartheta(\lambda_0)\le-b<0$, a smooth focal-point-free congruence cannot persist beyond
$$
                             \lambda_0+9/b .                        \tag{3}
$$
The inextendible boundary generator must therefore be incomplete. Applying the same argument to $\partial J^-(D)$ gives the past assertion. This is the Penrose argument with the shear term evaluated on the data. Affine length is normalized by $|\mathbf g(\dot\gamma,n)|=1$ initially.

For fixed $\epsilon$, fixed large length rescaling and fixed cap and transition choices, the initial neighborhoods of the join consist of one repeated product and two fixed end geometries. This includes the magnetic data by [the choice of product forms and end cutoffs](split-pair.md#4-the-extension-of-the-magnetic-field). In particular $k$ has a positive lower bound there uniform in segment length. Compactness of the local models and local Cauchy evolution give a common short interval for the normal congruences and a uniform strictly negative upper bound on $\vartheta'$ there. One can take a fixed $\lambda_0$ in this interval and $b$ fixed in (3). The bound may depend on all the local scales. It is an affine bound along at least one geodesic in each direction. It gives no proper-time bound on a distant observer.

The same reasoning is stable under sufficiently small smooth perturbations on uniform initial neighborhoods of the join that preserve the constraints, the separating surface and the noncompact exterior. A small initial expansion of either sign suffices since its derivative stays uniformly strictly negative for a common short time by continuous dependence. One needs closeness in a topology controlling that local evolution and the null second fundamental forms, for example sufficiently many uniformly small derivatives in the fixed charts. This last perturbation statement uses the compact spectator or perturbations preserving its periodicity.

## 3. Unwrapping the spectator

Here are details of the spacetime quotient used to apply the argument to the original noncompact spectator. Use the usual geometric Cauchy theory, as in [Choquet-Bruhat §§4, 5 and 7](https://arxiv.org/pdf/1410.3490v1#page=16) for causal sources. In this application the metric in wave gauge has wave principal part with algebraic stress in $G$. The closedness and sourced co-closedness equations for $G$ have the Maxwell principal part on spatial three- and four-forms. The evolution block in an orthonormal slicing uses exterior differentiation and its adjoint with opposite signs. This is symmetric hyperbolic with light speed and the constraint modes of zero normal speed. Derivatives of the metric are variables in the first-order wave reduction. The Chern–Simons source is algebraic. The form constraints propagate by $d^2=0$ and $d(G\wedge G)=2dG\wedge G$, and the stress is divergence free by the form equations, with the Chern–Simons contraction zero by $\iota_X(G\wedge G\wedge G)=0$ in dimension eleven. Thus the gravitational gauge and constraints propagate as usual. This uses the field strength, requiring no global potential.

On the maximal globally hyperbolic development a translation by one period on the initial surface extends to a time-orientation-preserving isometry by geometric uniqueness. Its integer powers act freely and properly discontinuously. To see this, the causal shadow of a compact set on a Cauchy surface, its causal past and future intersected with that surface, is compact. This follows by the limit-curve argument since escaping intersections would give an inextendible causal curve missing the Cauchy surface, using transversality at any intersection. The shadow of a point is nonempty. A fixed point for a nonzero translation power would give an invariant nonempty compact shadow, impossible for translations. A compact set meeting infinitely many of its translates would have a compact shadow with the same property. The quotient is consequently a smooth spacetime with Cauchy surface the quotient of the initial surface. Indeed every inextendible causal curve lifts to one, so it meets that surface exactly once. The quotient is globally hyperbolic. The incomplete null geodesics just found there lift to incomplete geodesics upstairs, since an extension upstairs would project to an extension downstairs.

Under additional hypotheses on a domain of outer communications there are separate visibility restrictions. In particular [Chruściel, Galloway and Solis, Theorem 6.4 and Remark 6.5](https://arxiv.org/pdf/0808.3233v2#page=14) apply to weak trapping with uniform first-order Kaluza–Klein asymptotics and the stated global hypotheses. We have not derived those hypotheses from these data. Null incompleteness alone does not prove curvature blowup. We next give a variant where the latter can be checked directly.

## 4. Putting an exact solution in a cap

Choose a five-ball in the interior of the base $W$ on the inserted side near each end, disjoint from the join and all central measurements. The base metric and bundle connection there can be chosen flat on smaller balls, using an equivariant local trivialization of $\mathbb R\oplus F_W$ and a fixed interpolation in the base. The rotation acts on the fixed two-plane of external directions. The scalar curvature stays positive for small $\epsilon$, since the bundle metric has scalar $12/\epsilon^2+O(1)$ uniformly for these fixed choices. The balls can have fixed radii in reference units. In particular they can contain base balls of radius $4\epsilon$.

Inside these products take the magnetic form to be the constant multiple of sphere volume giving the prescribed unit period, with its original sign. This change is possible since on a base ball times the sphere two closed forms with the same period differ by an exact form. Average a primitive with the determinant character, multiply it by a cutoff in the ball equal to one on the smaller ball, and add its differential. The new field is still reflection odd, rotation invariant and has zero square. The global class and its periods are unchanged. There is no change to the energy prescription on the middle cross-section or to the exterior. Choose the common rescaling $H_0$ large after the changes, as allowed in the constraint calculation. Use the same formula for $K$ everywhere, including the transition. These choices change neither the product join nor the mass calculation at infinity.

Let $a_0=H_0\epsilon$ be the physical sphere radius in this product. Use units of $a_0$, dividing the spacetime metric by $a_0^2$ and the physical four-form by $a_0^3$ as required by the field equations. On the product patch the initial sphere radius is now one and
$$
     G=m\,d\mathrm{vol}_{S^4},\qquad
     |m|=\frac{(2\pi\ell_{\rm P})^3}{a_0^3\mathrm{vol}(S^4)},\qquad
     k=\sqrt{(12-m^2/2)/72} .                                       \tag{4}
$$
Here $k$ denotes the rescaled eigenvalue. Take $0<m^2\le1$, possible at large $H_0$. Flat directions consist of five base coordinates and the spectator. The patch can include $|x|<3$ in the rescaled base, all of the sphere and the whole spectator.

## 5. Exact homogeneous evolution

Use a harmonic time $u$ and the ansatz
$$
   \mathbf g=-e^{2\Sigma}du^2+e^{2A}|dx|^2
            +e^{2B}g_{S^4}+e^{2C}dy^2,\qquad
                   \Sigma=5A+4B+C .                                \tag{5}
$$
Here $x\in\mathbb R^5$ and $y$ is the spectator. The harmonic-time separation is related to [Chen, Gal'tsov and Gutperle, (6) and (31)–(35)](https://arxiv.org/pdf/hep-th/0204071v2), with a separate spectator scale required by these data. We verify the anisotropic case directly. Keep $G$ as in (4). It is closed with zero square, and its dual is a time-dependent multiple of $du\wedge d^5x\wedge dy$, hence closed. Set
$$
               U=5A+C,\qquad V=5A+3B+C .
$$
The spatial Einstein equations, in orthonormal components multiplied by $e^{2\Sigma}$, are
$$
        A''=C''=-m^2 e^{2U}/6,\qquad
        B''=m^2 e^{2U}/3-3 e^{2V}.                                 \tag{6}
$$
Indeed the proper-time expansion terms combine to the harmonic-time second derivatives, the unit sphere contributes $3e^{2\Sigma-2B}$, and the squared magnetic norm is $m^2 e^{-8B}$. Thus $U''=-m^2 e^{2U}$ and $V''=-9e^{2V}$. All log scales start at zero, with first derivatives $(A',B',C')=(k,k,-8k)$. Put $\omega=\sqrt{9k^2+m^2}$. The solution is
$$
 \begin{aligned}
    e^{-U}&=\cosh(\omega u)+(3k/\omega)\sinh(\omega u),&
    e^{-V}&=\cosh(3u),\\
    A&=(U+9 k u)/6,& C&=(U-45 k u)/6,\\
    B&=(V-U)/3,& \Sigma&=(4V-U)/3 .
 \end{aligned}                                                      \tag{7}
$$
Both exponentials are positive for all finite $u$. The first integrals $U'^2+m^2 e^{2U}=\omega^2$, $V'^2+9e^{2V}=9$ and (4) give
$$
 \begin{aligned}
  -\Sigma''+\Sigma'^2-5A'^2-4B'^2-C'^2 &=m^2 e^{2U}/6,\\
  12e^{2V}+\Sigma'^2-5A'^2-4B'^2-C'^2 &=m^2 e^{2U}/2 .
 \end{aligned}
$$
These are the time equation and scalar constraint. All mixed components vanish.

## 6. Causal reach and scalar curvature

For $0<m^2\le1$ we have $\omega<8/5$ and $k<5/12$. The explicit exponentials imply $e^{-U}\le e^{\omega|u|}$ and $e^V\le2e^{-3|u|}$. Consequently
$$
 \begin{aligned}
     e^\Sigma &\le 2^{4/3}\exp[-(4-\omega/3)|u|],\\
     e^{\Sigma-A}&\le 2^{4/3}\exp[-(4-\omega/2-3k/2)|u|].
 \end{aligned}                                                      \tag{8}
$$
The integrals on either half-line are less than one and two respectively. The first bounds proper time on a fixed-spatial-coordinate timelike geodesic. The second bounds total base travel of a causal curve by $|dx/du|\le e^{\Sigma-A}$. There is no need to bound sphere or spectator travel, since the patch contains them in full.

Every finite point of the central geodesic $x=0$ is therefore in the domain determined by the initial product patch, in both directions. This follows in the exact solution by the speed bound, and transfers to the maximal development by geometric domain of dependence. The solution at the central geodesic has
$$
                  e^{3B}=e^{V-U}\le 2 e^{-(3-\omega)|u|},
         \qquad
                  \mathbf R=\tfrac16 m^2 e^{-8B}\longrightarrow+\infty
                                  \quad (u\to\pm\infty).            \tag{9}
$$
The trace uses the physical four-form normalization in the rescaled units. Restoring dimensions multiplies $\mathbf R$ by $a_0^{-2}$ and the proper times by $a_0$. Thus each selected cap has timelike curvature blowup in proper time less than $a_0$ in either direction, independent of separation. This is a classical statement. Once curvatures are large the two-derivative approximation need not remain adequate.

The [checks](checks/split_focus.py) test the nine-dimensional shear, affine comparison equation, all nontrivial Einstein components and the constants in (8). The original pair remains evidence for the initial charge and the local exterior reading. These calculations prevent inferring a regular long-lived interior from either of those facts. They leave open other ways to support the same flux, including changes to the spatial join, the velocity and the microscopic description.
