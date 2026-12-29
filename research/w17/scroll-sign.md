# Specializing the orientation to a family of rulings

**29 December 2026.** The translations of a smooth abelian surface act on the sheaf orientation through a point of its two-torsion. A missing compatibility in testing a shift of small order is whether this point controls the signs on **all eight singular fibers** as well. We prove that it does, on the cover and every translation quotient. The argument keeps the off-diagonal terms in the self-intersection of the normalization.

## 1. The two sign characters

Let $Y=X/K$ be a very general [Gross–Popescu translation quotient](elliptic-degrees.md#1-the-degrees), including $K=0$, with $\overline G=G/K$ for $G=(\mathbb Z/8)^2$. Take a single algebraic orientation datum $\mathcal A$ on the stack of coherent sheaves compatible with exact sequences, in the sense of [Joyce and Upmeier, §4](https://arxiv.org/abs/2001.00113v2). Assume its sign on moving points is trivial. Such a choice exists by [the torsion splitting](spin-k-split.md). We will retain this assumption throughout.

For a smooth fiber $T$, apply $\mathcal A$ to pushforwards of line bundles varying in $\operatorname{Pic}^0 T$. Its square is trivial by the Cartier normal line calculation in [the orientation argument, §3](vertical-orientations.md#3-line-bundles-on-a-smooth-abelian-fiber). The resulting sign on $H^1(T,\mathbb Z)=H_1(\operatorname{Pic}^0 T,\mathbb Z)$ is evaluation on a point $\alpha\in T[2]$. This gives a section over the smooth base as in that argument. Every such section extends over the base curve by properness. It lifts to $X$ because the translation cover is étale and $\mathbb P^1$ simply connected. By [the section calculation](lines.md#1-every-projective-line-is-vertical) it comes from the exceptional sections, so
$$
                            \alpha\in\overline G[2].                \tag{1}
$$
On the quotient the point need not preserve the descended polarization. All that will be used is (1).

For a singular fiber $T$ write $D$ for its elliptic double curve, $p:S\to D$ for the ruled normalization and $f:S\to Y$ for the map. Write $R_x$ for the image of the ruling over $x$. The two disjoint sections $s_+,s_-$ are identified by translation by $\rho$, of infinite order, using $D$ as base with one section as the origin of this identification. The normal lines $N_\pm$ of the two sections in $S$ have degree zero, are inverse and have infinite order. This follows from [the two summands upstairs](scroll-index.md#1-the-possible-supports). The two sections descend separately since translations preserve the orientation of the secant step. Their presence gives a split projective bundle on the quotient, and pulling the normal lines back by the finite isogeny recovers the nontorsion lines upstairs. In particular every $R_x$ is a smooth rational curve with two distinct endpoints.

Let $\epsilon_R$ be the sign of $\mathcal A$ on $x\mapsto\mathcal O_{R_x}$ relative to the canonical orientation of this smooth elliptic component. It is a sign on $H_1(D,\mathbb Z)$. The smoothness proof for a [single ruling](ruling-phase.md#1-the-complete-list-of-degree-one-supports) uses the same local $xy$ model downstairs. The canonical line of the parameter curve is trivial.

**Claim.** Under the Abel identification $D\simeq\operatorname{Pic}^0 D$ with origin $o$, $\epsilon_R$ on $H^1(D,\mathbb Z)$ is evaluation on the translation of $D$ by $\alpha$. We use additive turns, so reversing the overall sign does not change this two-torsion character.

## 2. A determinant on the normalization

For families on $Y$ use $\mathcal D(F,G)$ for the determinant of relative derived Hom. We need
$$
     \mathcal D\big(f_*p^*\mathcal O_D(-o),\mathcal O_{R_x}\big)
                     \simeq\mathcal O_D\quad\text{as a line in }x .   \tag{2}
$$
Put $M=\mathcal O_D(-o)$ and $V=p^*M$. The ruling family in $Y\times D$ is the image of $(f,p):S\to Y\times D$, which separates the two branches because $\rho\ne0$. It is a closed immersion by the local models and properness. The relative Hom complex in (2) is therefore
$$
                     Rp_* (Lf^* f_* V)^\vee .
$$
This uses the projection formula for the perfect complex $f_*V$ on smooth $Y$.

In $K_0(S)$ we have, up to labeling the signs,
$$
 [Lf^* f_* V]
       =[V]\,(1-[\omega_S^{-1}])
         +[s_{+*}t_\rho^* M]+[s_{-*}t_{-\rho}^* M].                \tag{3}
$$
Indeed $S\times_Y S$ is the disjoint union of the diagonal and the two graphs pairing opposite sections. The map $f$ is locally an immersion as a smooth divisor on each branch. On the diagonal the degree-one Tor is the conormal times $V$, with conormal $\omega_S^{-1}$ by adjunction. At a graph the two coordinate divisors intersect transversely, and only degree zero occurs. These identifications glue since the diagonal and the graphs are disjoint and $f$ is finite. This derives (3) also where the image is singular.

On dualizing, the section terms become minus the pushforwards of $(t_{\pm\rho}^*M)^{-1}\otimes N_\pm$ by the divisor resolution. We have $Rp_*\mathcal O_S=\mathcal O_D$ and $Rp_*\omega_S=\mathcal O_D[-1]$, using the relative canonical line and $\omega_D\simeq\mathcal O_D$. Thus the resulting class after pushforward is
$$
      2[M^{-1}]-[(t_\rho^*M)^{-1}\otimes N_+]
                       -[(t_{-\rho}^*M)^{-1}\otimes N_-] .
$$
Its determinant is trivial since the normal lines cancel and
$t_\rho^*M\otimes t_{-\rho}^*M\simeq M^2$ by the divisor group law. This proves (2). Dropping both graphs would give the wrong degree.

## 3. Descent of the sign from the Picard variety

Let $J=\operatorname{Pic}^0 T$ for the singular fiber. It is the extension
$$
                 1\to\mathbb G_m\to J
                         \xrightarrow{q}\operatorname{Pic}^0 D\to1 .
$$
Indeed the pullback to $S$ is $p^*P$ for $P\in\operatorname{Pic}^0 D$, and the gluing is a choice of isomorphism between $P$ and $t_\rho^*P$. Evaluation at one point identifies those isomorphisms with the nonzero part of the corresponding Poincaré line over $\operatorname{Pic}^0 D$, of class $\pm\rho$ by biduality. This line has infinite order, so $J$ has only constant regular functions by the decomposition into all its powers. Also $q$ is onto on fundamental groups.

For the family of line bundles $L$ over $J$ use its normalization exact sequence, pushed to $Y$,
$$
       0\longrightarrow L\longrightarrow f_*p^*P
                      \longrightarrow i_*P'\longrightarrow0 ,
$$
where $i:D\hookrightarrow Y$ and $P'$ is the restriction to the double curve. The sequence is understood up to the usual parameter line twists. One may normalize a universal line at a point in the smooth locus. Scalar weight zero on the square of $\mathcal A$, hence on $\mathcal A$, removes these twists. The cross determinant is trivial. In fact for the first argument a line bundle on the Cartier fiber, the derived restriction of its pushforward to the fiber has terms the line bundle and the same line bundle shifted by one, since the normal is trivial. This gives cancellation even when the second argument on the fiber is not perfect there. The orientation line for $i_*P'$ is trivial by [the elliptic point argument](point-orientation.md#1-a-sign-determined-by-the-points), valid in degree zero by fixing a line of degree minus one in its Abel sequence. The proof uses the trivial point sign and the zero alternating normal class in $K_0(D)$.

Now put $P=\mathcal O_D(x-o)$. The family $f_*p^*P$ fits in a second exact sequence
$$
      0\longrightarrow f_*p^*M\longrightarrow f_*p^*P
                       \longrightarrow\mathcal O_{R_x}
                                \otimes\text{(parameter line)}
                       \longrightarrow0 .
$$
The cross determinant is trivial by (2), with zero virtual rank as seen in its calculation. The first family is constant. The two exact-sequence rules show that $\mathcal A$ on $J$ is isomorphic as a line to $q^*\mathcal A_R$, where $\mathcal A_R$ is its restriction to the ruling family using the Abel coordinate. Both squares have trivializations, the first by the Cartier normal line and the second by smoothness. Their ratio after this isomorphism is a regular unit on $J$, hence a constant with a square root. Thus **the signs** agree.

## 4. Passing across the singular fiber

Given $w\in H^1(D,\mathbb Z)$, the class $p^*w$ on $S$ descends to a class on $T$ by the equalizer sequence, since translation acts trivially on $H^1(D)$. Extend it to an integral class $W$ on the total space over a small disk about the singular fiber, by [the neighborhood argument](ruling-phase.md#3-the-loop-of-rulings). An integral Čech cocycle $(n_{ij})$ for $W$ gives a loop of holomorphic line bundles by transition functions
$$
                             \exp(2\pi i u n_{ij}),\qquad 0\le u\le1 .
$$
Restrict to the fibers and push to $Y$. This is a continuous family of loops in the analytified moduli stack, using the holomorphic family in a complex parameter $u$ and the flat family of fiber divisors. Equivalently these are families in the relative Picard space followed by the pushforward family of sheaves. The determinant of self-Hom has a trivialization along this family by the Cartier calculation, using a fixed local base coordinate to identify the normal. Thus the orientation sign on the loop stays constant across the disk.

On smooth fibers this sign is evaluation of $W$ on $\alpha$. On the central fiber §3 identifies it with $\epsilon_R$ on the loop corresponding to $w$ under the exponential sequence on $D$. The smooth evaluation specializes to the evaluation of $w$ on the translation of $D$ by $\alpha$. Indeed choose a path from the origin to $\alpha$ in the connected smooth locus of the singular fiber. Twice this path under the group multiplication map is a loop. Deform the path with the section endpoints into nearby fibers by submersion along its compact image. The period of $W$ on the doubled loop is constant, and divided by two modulo one gives the claimed value, also after projection to $D$. This proves the claim. The map from $\overline G$ to translations on $D$ is injective, since before quotient the group acts there by all eight-torsion.

## 5. Which points can occur

Every $\alpha$ in (1) can occur as we vary these global orientations with trivial point sign. To change it by $v\in\overline G[2]$, choose a flat difference $\eta\in H^3(Y;\mathbb R/\mathbb Z)$ killed by two with Bockstein dual to $[vR]-[R]$ for a section $R$. The section difference has order dividing two by [the integral section calculation](section-torsion.md). Such an $\eta$ exists by the Bockstein for multiplication by two on $\mathbb Z$, followed by the coefficient map sending one modulo two to $1/2$ modulo one. Use the sign on $K^1(Y)$
$$
     u\longmapsto \int_Y\eta\smile\operatorname{edge}_3(u)
                                      \quad\text{in turns},
$$
where $\operatorname{edge}_3$ is the map to $H^3$ of [the odd filtration](spin-k-split.md#3-the-odd-group-and-signs). It is zero on point loops, and gives a multiplicative algebraic sign as there.

For a loop in the Picard of a smooth fiber given by $w\in H^1(T,\mathbb Z)$ the edge is the integral Gysin image of $w$, up to overall sign. Indeed the line family minus the constant one has mixed first Chern class equal to the circle generator times $w$. The pushforward of this difference multiplies its leading filtration term by the normal Thom class, which has unit ordinary leading coefficient by the divisor Koszul resolution. Taking the circle component gives the assertion integrally. Thus the new sign changes the smooth evaluation by $\int_T\eta|_T\smile w$. This is evaluation on $v$ by the [edge argument for the flat restriction](ruling-phase.md#2-restricting-a-flat-shift-to-a-smooth-fiber), using [the quotient local system](section-torsion.md#2-an-integral-detection-argument-on-the-smooth-locus). The sign change is precisely the desired one.

The [finite checks](checks/scroll_sign.py) verify the normal and graph cancellation and the specialization arithmetic. The [vertical support calculation](quotient-vertical.md) uses this compatibility to handle twists of all orders.
