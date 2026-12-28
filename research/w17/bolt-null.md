# An outgoing null extension of the compact measurement surface

**Partial causal result, vacuum metric sector.** The compact geometry with the KK reading admits an enclosing cut through the central measurement region with strictly positive outward null expansion. One can keep its full corner data and give a single outgoing characteristic prescription for which the generators have infinite affine length. After a finite interval the intrinsic sections are round two-spheres times the original internal vacuum. Every finite part admits a smooth two-sided vacuum realization. The future sides can be chosen consistently for all finite parts.

This construction **chooses a new exterior**. It gives no theorem about the maximal development of the original asymptotically flat spacelike slice. A one-sided characteristic solution and a family of finite two-sided realizations do not yet put the whole outgoing hypersurface inside one spacetime with a complete asymptotically flat spacelike end. The explicit calculation in §4 shows why matching only the intrinsic section metric at a large sphere would miss transverse data.

## 1. A cut that reaches the measurement radii

Use [the compact cores](bolt-caps.md) with $\lambda=0$, so there is no physical four-form. Make the same two angularly invariant surgeries and use a complete fixed transverse initial geometry with $R$ large. Temporarily compactify the two parallel spectators to use compact characteristic sections. The translation symmetries of the data will allow unwrapping. In the collar of the cut the fields are a product with the fixed K3 on the cover. Use $u_b=r-R$ for the spatial radial variable, distinct from the null coordinates used below.

Choose a smooth even function $\eta(x)$ between zero and one, zero for $|x|\le1/4$ and one for $|x|\ge1/2$. Fix $h>0$ with $h<Y/(100J)$, and take
$$
      e_R=Y(Y/R)^{1/3},\qquad
      u_b=e_R+h\eta(x).
 \tag{1}
$$
Here the letters $h$ and $e_R$ denote lengths. Make the surgeries in regions $u_b<h/2$ near the poles. The cut is a smooth $S^2$ times the internal mapping torus and the two spectators. At the equator its physical developed radius is asymptotic to $R\sqrt{2e_R/d}$, unbounded but $o(\sqrt{RY})$ at fixed $J,Y$. This is within [the charged-probe range](bolt-signal.md#2-the-time-dependent-connection).

Let $\theta_+$ be the expansion with future normal given by the sum of the unit slice normal and the unit outward spatial normal. The spectator extrinsic tensor has zero tangential trace on the cut, so we need just the positive mean curvature. On the polar portions, (1) is a constant radial level. The bracket in [the conformal mean curvature formula](bolt-throats.md#2-localization-of-any-weakly-outer-trapped-surface) is at least
$$
                         \frac1{2u_b}-\frac3\delta>0
$$
for large $R$, since $-U_r/U\le 1/\delta$, $\delta=R-a\to Y/(2J)$ and $u_b\le2h$ there. On $|x|\le1/2$ apply the scaled Hessian argument of the same reference to the defining function $u_b-e_R-h\eta(x)$. After dividing by $R$, the new term has vanishing $C^2$ norm and the limiting normal-plane Hessian has two positive eigenvalues. Its trace on every hypersurface tangent plane is positive. Since $u_b>0$ on the cut, the defining differential never vanishes there. This proves strict outward expansion on the whole cut.

## 2. Prescribing a complete intrinsic null metric

Start in an actual small spacetime neighborhood of the cut, and follow its future outgoing null geodesics on a uniform short interval. The induced metrics $q(v)$ on the sections, pulled along the generators, have strictly increasing volume forms. On the cover one can leave the K3 fixed and work in seven spacetime dimensions, with five-dimensional sections $S^2\times T^3$. The three torus directions are the covering $y$ and the two auxiliary periodic spectators. Below all data can be chosen invariant under these translations, and the K3 and finite action are restored at the end.

Choose a smooth continuation of $q$ which has positive volume derivative everywhere and is exactly
$$
                 q(v)=v^2\gamma_{\rm round}+h_{\rm flat}
                         \qquad(v\ge v_1),
 \tag{2}
$$
where $h_{\rm flat}$ is the prescribed torus metric. Here $v$ is a positive parameter increasing along the rays and need not be affine in the transition. For an explicit construction, take the log of the section volume relative to the unit product measure. On the initial interval retain its original value. Continue it by a smooth increasing reparameterization of that short interval with positive integrable derivative and bounded image, so it stays bounded. In a sufficiently late interval $[V,2V]$, the target log volume $2\log v$ in fixed units strictly exceeds this bounded function everywhere. A cutoff increasing from zero to one in the convex interpolation between the two logs preserves positive derivative. For the shape interpolate the two volume-normalized metrics by a convex combination in the same charts and renormalize the resulting positive tensor to unit relative volume. All operations are tensorial on the fixed section manifold. Multiply by the chosen volume factor to power $2/5$. The original collar, including all jets, is preserved.

Put $B=q^{-1}\partial_v q/2$, $\theta=\operatorname{tr}B$ and use the nonaffinity
$$
                   \kappa=\frac{\partial_v\theta+\operatorname{tr}B^2}{\theta} .
 \tag{3}
$$
This is the vacuum Raychaudhuri constraint in [Chruściel and Cong (4.1)–(4.3)](https://arxiv.org/pdf/2302.06928v2#page=11). It agrees with the original value on the starting interval. On (2), $B$ has eigenvalues $1/v,1/v,0,0,0$, so $\kappa=0$. An affine parameter $s$ satisfies $\partial_v\log(ds/dv)=\kappa$. Its derivative is a positive constant along each generator on the entire final part. Thus the prescribed null metric has no caustic and each generator is future complete in the affine parameter. The distinction between a round **two-sphere** and an expanding five-dimensional metric is important here.

## 3. What is realized

Give the initial section all the transverse data of the true local solution. The vacuum transport hierarchy of [Chruściel and Cong, Propositions 4.2–4.3](https://arxiv.org/pdf/2302.06928v2#page=13) determines the complete jet along the outgoing hypersurface from these data and (2)–(3) with the specified interpolation. At every finite order the equations left to solve are linear transport and algebraic equations with smooth coefficients on a compact interval. The overlap with the true local solution has identical jets by uniqueness of these equations.

For any finite terminal parameter, [Proposition 6.1](https://arxiv.org/pdf/2302.06928v2#page=19) realizes the resulting data in the interior of a smooth vacuum spacetime. Use the incoming characteristic data to the future at the initial cut from the original local solution. For the other side, the proof uses separate compatible transverse data to the past at the terminal section. These may be given in invariant form using invariant tensors in the smooth jet extension and the same volume and Raychaudhuri prescription in a short transverse interval. Characteristic uniqueness preserves the translations. The product with the fixed K3 and the free diagonal identification on the covering $y$ circle therefore give a smooth collar of the physical cut, allowing the spectators to be unwrapped.

For the **future side alone** use the same incoming data at the initial cut for every terminal parameter. [Theorem 2.1 and Remarks 2.2–2.3](https://arxiv.org/pdf/2302.06928v2#page=7) give solutions on the future side of the two intersecting initial sheets, including a one-sided neighborhood along each finite outgoing segment. Their germs there agree by characteristic uniqueness, after fixing the same gauge. Exhaust the ray parameter by compact intervals. Keep a smaller positive-width collar on each compact subinterval inside the overlap of the two adjacent realizations. This gives a single smooth solution up to the entire outgoing boundary from the future side, with no lower bound on that width as $v\to\infty$. The past sides in Proposition 6.1 need not agree under this exhaustion. Local extension at every finite point does not imply a two-sided extension at once.

The initial outgoing sheet starts with the KK period of the cut in (1) and the original local gravitational jets. At the equator the initial period differs from $1/J$ by $O_J(e_R/Y)$ by [the exact connection formula](bolt-data.md#2-length-mass-and-the-local-cone). The vacuum result uses $\lambda=0$ throughout. It has no assertion about exterior characteristic data for a nonzero four-form.

## 4. Exact first transverse data in the round region

In the coordinates of [Chruściel and Cong (4.1), (4.5), (4.6)](https://arxiv.org/pdf/2302.06928v2#page=11), with $v$ along the outgoing sheet $u=0$, use
$$
      g=2(-du+u\kappa\,dv+u\beta_A dx^A)\,dv+q_{AB}dx^A dx^B .
$$
Set $H_{AB}=\partial_u q_{AB}|_{u=0}$, and write $a,b$ for sphere indices and $I,K$ for torus indices in this section only. Let $D$ be the derivative on the product and use $\gamma=\gamma_{\rm round}$ and $h_{\rm flat}$ for all unscaled contractions. On the tail $\kappa=0$. The equation $R_{vA}=0$ gives
$$
                      \beta_A=b_A/v^2
$$
since $B$ is parallel on each section. The $R_{AB}=0$ equations become
$$
 H'_{AB}+\operatorname{Ric}(q)_{AB}
 -(B_A{}^C H_{CB}+B_B{}^C H_{CA})
 +\frac{H_{AB}}v+\frac{\operatorname{tr}_q H}{4}\,q'_{AB}
    =D_{(A}\beta_{B)}+\tfrac12\beta_A\beta_B .
 \tag{4}
$$
Here prime means $\partial_v$. Decompose $H$ into its internal block $I_{IK}$, mixed block $C_{aI}$, trace-free sphere block $E^0_{ab}$ and sphere trace $e=\gamma^{ab}H_{ab}$. The coefficients below depend on sphere position, with $i_0=\operatorname{tr}_{h_{\rm flat}} i$ and subscripts $s,t$ denoting the sphere and torus parts of $b$. Then
$$
 \begin{aligned}
 I_{IK}&=\frac{i_{IK}}v-\frac{b_I b_K}{4v^3},\\
 C_{aI}&=c_{aI}-\frac{D_a b_I}{2v}-\frac{b_a b_I}{6v^3},\\
 E^0_{ab}&=v e^0_{ab}-\frac{(D_{(a}b_{b)})^0}{2v}
                                   -\frac{(b_a b_b)^0}{8v^3},\\
 e&=-(2+i_0)v+c_0-\frac{\operatorname{div}b_s+|b_t|^2/4}{v}
                                      -\frac{|b_s|^2}{6v^3}.
 \end{aligned} \tag{5}
$$
For example, the trace equation is $e'+v\operatorname{tr} I+2=(\operatorname{div}b_s)/v^2+|b_s|^2/(2v^4)$. Consequently
$$
       \operatorname{tr}_q H=-\frac2v+\frac{c_0}{v^2}
                  -\frac{\operatorname{div}b_s+|b_t|^2/2}{v^3}
                  -\frac{|b_s|^2}{6v^5}.
$$
The universal leading inward expansion therefore coexists with unconstrained-by-roundness leading shear, mixed and internal transverse coefficients. For instance $E^0/v$ need not be zero. The actual coefficients here are determined from the starting data through the chosen interpolation. Setting them to their Minkowski values without solving a further matching problem would be unjustified.

The [checks](checks/bolt_null.py) differentiate the spacetime metric directly on the null sheet and test every transport block and the affine tail. The missing global extension is consequential. A complete outgoing initial boundary gives no guarantee of a signal emitted strictly to its future reaching infinity.
