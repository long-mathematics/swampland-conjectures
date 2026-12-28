# Selecting the magnetic field by energy minimization

**Result.** In the ungauged six-dimensional theory of the [order-five calculation](rotating.md), time-symmetric initial data with one transverse end can be built so that the magnetic field is the unique minimum of the **proper magnetic energy at fixed metric, dilaton and integral periods**. In a dilute limit it approaches the ordinary vector-valued Coulomb field of any prescribed finite list of magnetic charges of sum zero. The construction requires no prescribed return field. The [field at the ends of a long array](polarization.md) can then be determined. All fields, including the scalar, are smooth and single-valued. The magnetic scalar potentials used to compute them can jump by constants.

This tests a different condition from exact staticity of a long middle. The geometry is dynamical. It is not varied in the magnetic minimization. Scales for the approximation can depend on the length of the list.

For background on inversions and topology see [Giulini](https://arxiv.org/abs/gr-qc/9804055v1). For dilaton initial data and the problem with identifying ends having different scalar values see [Ortín, especially §5](https://arxiv.org/abs/hep-th/9501094v1). The argument below uses a scalar-flat seed with an extra point filled in, constant jumps of magnetic potentials and a separate scalar Poisson equation.

## 1. A one-ended scalar-flat seed

Take $M\ge2$ distinct points $x_i\in\mathbb R^3$, minimum spacing $d$, and remove open balls of equal radius $a\ll d$. Glue two copies of the exterior at all boundary spheres, and include the point at infinity only on the minus copy. Near seam $i$ use inversion in the corresponding sphere to change sheets. In coordinates centered at $x_i$ the inversion and Kelvin transform are
$$
 I_i(X)=a^2 X/|X|^2,\qquad K_i f(X)=\frac{a}{|X|}f(I_i(X)).
$$
Translations to and from the center are implicit. These operators are involutions and preserve harmonicity. Let $w=i_1\ldots i_l$ range over words with consecutive indices unequal, $K_w=K_{i_1}\cdots K_{i_l}$ and $h_w=K_w1$. Use
$$
 H_+=\sum_{|w|\ {\rm even}} h_w,\qquad H_-=\sum_{|w|\ {\rm odd}}h_w,
 \qquad \bar g=H_\pm^4\,\delta .
$$
The empty word contributes one. Every nonempty word is a positive multiple of a reciprocal distance with pole inside the first indexed ball. The initial weight is $a$. Each added outer letter sends a pole $y$ to its inverse about the new center and multiplies its weight by $a/|y-x_i|\le a/(d-a)$. The new pole is within $a^2/(d-a)$ of its center. Thus both sums converge with derivatives across a neighborhood of every seam if $(M-1)a/(d-a)<1$, taking $a$ small enough also for the poles to stay inside the half-radius balls. Extra polynomial factors in the word length do not affect convergence.

Near each seam $H_+=K_i H_-$ by cancellation of a doubled initial letter or addition of a letter. This is precisely the conformal change needed for $\bar g$ to be smooth. The metric has zero scalar curvature by harmonicity. At minus infinity, $H_-=C_-/|x|+O(|x|^{-2})$ with $C_->0$, and its Kelvin transform at that end is smooth and positive at the added point by the pole expansion. At plus infinity $H_+\to1$. The seed is complete with one asymptotically flat end and $M-1$ handles. The sphere classes generate with the single sum relation, as in [the finite cap](dilaton-cap.md#3-one-visible-end-and-a-smooth-hidden-cap).
## 2. Exact periods and a Coulomb limit

Choose constant vectors $c_i$ in the real gauge space. Give a word $w=i_1\ldots i_l$ the vector weight
$$
 C(w)=\sum_{j=1}^l (-1)^{l-j+1} c_{i_j} .
$$
In particular the last letter always has negative sign. Let $P_\pm$ be the same two sums as $H_\pm$ with the extra weight $C(w)$, including zero for the empty word. Then
$$
 P_+=K_i(P_-+c_i H_-),\qquad f_\pm=P_\pm/H_\pm,\qquad f_+=f_-\circ I_i+c_i .
$$
Indeed prepending $i$ to an odd word adds $c_i$ to the weight and cancellation of the first letter gives the same rule. The gradients of these potentials glue. Let $\bar *$ use the global orientation, with the positive Euclidean orientation on the visible plus sheet. The vector-valued two-form
$$
 F_0=-\bar *df
$$
is globally smooth, closed and co-closed. For closure use
$\operatorname{div}(H_\pm^2\nabla f_\pm)=H_\pm\Delta P_\pm-P_\pm\Delta H_\pm=0$
in flat coordinates. The field has finite energy. It is smooth at the filled point and $O(|x|^{-2})$ or better in the flat end.

For each sphere use the normal pointing from its center into the visible sheet, and write $q_i=\int_i F_0/(2\pi)$. Then
$$
 \sum_i q_i=0,\qquad
 q_i=2a^2\sum_{j\ne i}\frac{c_i-c_j}{|x_i-x_j|}+O(a^4\max |c_j|).       \tag{1}
$$
The sum relation follows by closure on the compact side. For the second formula integrate on fixed-radius spheres around the separate centers. On compact subsets away from the centers, with any fixed number of derivatives,
$$
 H_+=1+O(a^2),\qquad
 P_+=a^2\sum_i\frac{1}{|x-x_i|}\sum_{j\ne i}
                       \frac{c_i-c_j}{|x_i-x_j|}+O(a^4\max |c_j|).
$$
These follow from the length-two images, whose poles move by $O(a^2)$, and the geometric bound on lengths four and higher. On this sheet $F_0=-*_\delta(H_+dP_+-P_+dH_+)$. Integrating gives (1), including the factor two. The implied constants can depend on the list.

A common shift of all $c_i$ gives a constant change on the compact side and zero change on the visible side. On the sum-zero subspace the leading map divided by $2a^2$ is a positive definite graph Laplacian, by its quadratic form $\sum_{i<j}|c_i-c_j|^2/|x_i-x_j|$. Hence every list $q_i\in\Lambda$ of sum zero is achieved **exactly** at all sufficiently small $a$, with $\max |c_i|=O(a^{-2})$ for fixed $q$. Substituting back gives
$$
 F_0=-*_\delta d\left(\sum_i\frac{q_i}{2|x-x_i|}\right)+O(a^2)          \tag{2}
$$
on those compact subsets, with derivatives. In fact at plus infinity the monopole coefficient vanishes exactly by the sum relation. The visible remainders can be controlled also in the exterior of any fixed sphere enclosing the list, by expanding the same bounded poles there.

## 3. Magnetic energy in the seed

For a smooth closed competitor of finite energy with the same periods, let $G$ be its difference from $F_0$. Then
$$
 \int\langle F_0,G\rangle_{\bar g}\,dV_{\bar g}
 =-\int df\cdot G=0 ,
$$
where the product on the right denotes wedge and contraction of gauge indices. Integrate on both sheets. The seam terms are the constant jumps times the zero periods of $G$. At infinity $f_+=O(|x|^{-1})$, so the remaining boundary term tends to zero along a sequence by Cauchy–Schwarz and integrability of the squared surface norm of $G$ in the radial variable. The volume pairing converges absolutely. Thus the energy excess is exactly $\int |G|^2_{\bar g}dV_{\bar g}$ in squared-norm units. This also proves uniqueness without specifying the jumps in advance. The result is about the curvature. Flat connection data around handles need not be unique.

## 4. Solving the gravitational constraint without changing the minimum

This step can start from any smooth seed of the above type. Use a **direct product on the initial slice** in six dimensions, writing
$$
 g_5=g+dy_1^2+dy_2^2,\quad g=w^4\bar g,\quad
 \Phi=2\sqrt2\log w,\qquad F=\epsilon F_0 .
$$
All normal momenta, including extrinsic curvature and electric fields, are zero. There is no two-form excitation. The vector two-forms have legs only in the three-dimensional factor so their wedges vanish. We allow the spectator metric and scalar to evolve independently afterwards. This is a different ansatz from the static solution with a prescribed relation between the two.

The Hamiltonian constraint from [the six-dimensional equations](rotating.md#2-six-dimensional-equations) is
$$
 \mathcal R(g)=\tfrac12|\nabla\Phi|_g^2+
                      \tfrac12 e^{\Phi/\sqrt2}|F|_g^2 ,
$$
in form norms. The momentum and Gauss constraints hold identically. Since $\mathcal R(g)=-8w^{-5}\bar\Delta w$, the equation becomes
$$
 -8 w\bar\Delta w=4|\bar\nabla w|^2+\tfrac12\epsilon^2 |F_0|^2_{\bar g}.
$$
Consequently for $u=w^{3/2}$ one needs just
$$
 -\bar\Delta u=\frac{3\epsilon^2}{32}|F_0|_{\bar g}^2 u^{-1/3},
 \qquad u\to1 \text{ at infinity}.                                     \tag{3}
$$
Meanwhile for **any** transverse two-form $J$,
$$
 e^{\Phi/\sqrt2}|J|_g^2\,dV_g=w^2 w^{-8} w^6 |J|_{\bar g}^2\,dV_{\bar g}
 =|J|_{\bar g}^2\,dV_{\bar g}.
$$
Thus $\epsilon F_0$ still gives the unique minimum of proper magnetic energy for its periods at fixed final geometry and scalar. Allowing competitors with spectator legs cannot lower this minimum. On each transverse slice the periods of a closed competitor are constant in the spectator coordinates, and the extra components contribute nonnegative energy density. The statement is per unit spectator area, or integrated on a flat spectator torus. For a noncompact spectator plane, strictness is understood on any region with nonzero excess, before an infinite-volume average.
For completeness, (3) has a unique smooth positive solution for each $\epsilon$. Here are details for these seeds. Put $S=3|F_0|^2_{\bar g}/32$, which is smooth and decays at least as $|x|^{-6}$ by zero total charge. Solve $-\bar\Delta W=S$ in the gradient completion of compactly supported functions. This space embeds in $L^6$ by the three-dimensional Sobolev inequality on the asymptotically flat end and elementary patching. Indeed the $L^2$ trace at a fixed large sphere is bounded by the exterior gradient norm by outward integration with the weight $r^2$. A compact Poincaré inequality with this trace then bounds the $L^2$ norm in the core. Apply the ordinary Sobolev inequalities to cutoffs on the end and core. Since $S\in L^{6/5}$, Riesz representation gives the weak solution. Testing with its negative part gives $W\ge0$, and local elliptic regularity gives smoothness.

On the end $-\Delta_\delta(H_+ W)=H_+^5 S$. After an interior cutoff the right side is a smooth integrable source decaying as $|x|^{-6}$. The Newtonian potential is $O(1/|x|)$, and the difference from the cutoff solution is an entire harmonic $L^6$ function, hence zero. This also gives the usual first derivative decay, or one can apply rescaled interior estimates. Now $1$ and $1+\epsilon^2 W$ are lower and upper solutions of (3). On bounded exhaustions use boundary value one and monotone iteration with $-\bar\Delta+C$, choosing $C$ large enough to make $C u+\epsilon^2 S u^{-1/3}$ increasing on this interval. The bounds and elliptic regularity give a smooth exhaustion limit tending to one. The same exterior estimate gives asymptotic flatness. The decreasing right side gives uniqueness by the maximum principle. For a fixed seed the solution tends to one smoothly on compact subsets as $\epsilon\to0$.

Finally take the length scale $L=1/(e\epsilon)$, scaling the physical two-form by $L$. Then $e\int F_{\rm physical}/(2\pi)=q_i$ at the mouths and $e F_{\rm physical}=F_0$ in cell coordinates. For any fixed list first choose $a$ small for (2), then $\epsilon$ small for the geometry. Curvatures can be made small in physical units for each fixed smooth seed. This order of choices asserts no uniform bound on the required length scale when the list grows.

## Scope and tests

The [script](checks/images.py) verifies the constraint and energy powers, checks finite Kelvin sums on both sides of a seam, and tests second-order convergence toward the field of the graph Laplacian. These tests do not certify the continuum estimates. The magnetic minimum excludes a cheaper rearrangement of the field **alone** in the specified class. It gives no lower bound against moving the mouths, varying the metric or changing the topology. No horizon property of the seam spheres is required.
