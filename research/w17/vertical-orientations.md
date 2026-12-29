# The exact vertical support with a global orientation

**29 December 2026.** On the very general Gross–Popescu cover impose one more condition on [the sheaf model](translation-vanishing.md). Use orientations restricted from **one orientation datum on the stack of coherent sheaves on $X$**, compatible with exact sequences as in [Joyce and Upmeier, Definition 4.2, (4.5)–(4.6)](https://arxiv.org/pdf/2001.00113v2). Their Theorem 4.4 gives existence on a smooth projective Calabi–Yau threefold. No choice of equivariant structure under translations is required.

Let $r$ be the order of the Bockstein of the flat difference $\chi$. For $r=4$ or $8$ and every $m>0$,
$$
       \mathbb H^*(M_m,\mathcal P\otimes\mathcal L_\chi)\ne0
                           \quad\Longleftrightarrow\quad r\mid m.    \tag{1}
$$
In the nonzero cases the total dimension is at least 32. In the zero cases the derived direct image to the fibration base vanishes. In particular the remaining residue $4\bmod8$ for a primitive shift disappears with this orientation assumption.

The distinction between a global orientation datum and an arbitrary square root on each stable component matters. This is a geometric result conditional on the indicated model for the electric states. It is not an enumeration of the exact M-theory particles.

## 1. The sign as an additive function of a sheaf

Let $\mathcal O_{\rm or}$ denote the orientation line on the stack, with square the determinant of derived endomorphisms. On stable sheaves it descends to the moduli scheme. Indeed scalar automorphisms act trivially on endomorphisms and hence have weight zero on the square root, since the character group of $\mathbb G_m$ is torsion free. Equivalently one can use the universal sheaf and independence of a tensor factor from the base. Use the determinant identification in [Maulik and Toda, Theorem 3.3](https://arxiv.org/pdf/1610.07303v4).

Fix a fiber $T=X_b$ and write $U=\mathcal G_b$ for its translation group. For a coherent sheaf $F$ on $T$, use the family $F_u$ on $X$ obtained by translation by $u\in U$ and pushforward. Write $D(F,G)$ for the determinant of the relative derived Hom on $X$ between two such families over $U$. We claim
$$
                     D(F,G)\simeq
                \mathcal O_U\otimes\det\operatorname{RHom}_X(F,G).   \tag{2}
$$
In formulas on $X$ the fiber pushforwards are implicit.

On smooth fibers this follows already from the Cartier divisor calculation in §3. We detail a proof that also works on a scroll, where the sheaves on $T$ can have infinite projective dimension over $T$.

* Extend a variable $u$ locally to a translation over an étale neighborhood of the base point, also allowing the neighborhood to depend on $u$. More precisely, for an open $V\subset U$ take an étale neighborhood of $V\times\{b\}$ in $V\times B$ with a lift of that section, and a morphism to $\mathcal G$ over $B$ restricting to $u$ along the lift. Such neighborhoods exist locally on $U$ by taking relative étale coordinates on $\mathcal G$ and pulling them back along the coordinates of $u$ held constant in the base direction. By [the extended group action](translation-vanishing.md#3-the-group-including-the-eight-special-fibers) this gives an isomorphism of the corresponding threefold neighborhoods. It transports both sheaves and identifies the Hom determinants in (2) over $V$.
* We are using étale excision for sheaves supported on the distinguished fiber. One can discard the other lifts of the closed section in the étale neighborhood, since the distinguished lift is open and closed over that section. Pullback then identifies the supported derived Hom calculations. For example compute the sheaves of Ext by flat base change. They are supported on finite thickenings of the fiber, identified by the étale map inducing an isomorphism on the fiber. Their relative cohomologies and thus the derived Hom pushforwards agree.
* Two local extensions at a point differ, after a common refinement, by a translation section equal to the identity at $b$. Its action on the determinant of the Hom of the original two sheaves is the identity. To see this, choose relative étale coordinates near the identity sending the identity section to zero. In these coordinates multiply the difference section by a parameter $t\in\mathbb A^1$. Pull back the étale chart along this new coordinate map. This again gives an étale neighborhood, now of $\mathbb A^1\times\{b\}$ with the distinguished lift at the identity. By the same excision, translation gives an algebraic automorphism of the constant Hom determinant over $\mathbb A^1$. It is multiplication by a regular unit, hence constant. It is one at $t=0$ and agrees with the original determinant map at $t=1$ by the distinguished lift, using a common étale refinement. No global algebraic logarithm of the group is needed.

The local identifications agree at all closed points of the overlaps and $U$ is reduced, proving (2). The argument also works in a family of input sheaves over a smooth parameter space, with the right side then pulled back from that space. The extensions do not depend on the input sheaves and the same pointwise comparison applies.

Let $\epsilon_b(F)$ be the sign character of the pullback of $\mathcal O_{\rm or}$ along $u\mapsto F_u$, using (2) to trivialize its square. A change of algebraic trivialization is a constant by [anti-affineness](translation-vanishing.md#3-the-group-including-the-eight-special-fibers), hence has a square root. In particular a trivial underlying algebraic line with such a squaring map has trivial sign. The sign is constant for sheaves in a flat family over a connected smooth parameter space, by the family version of (2) and local trivialization of the square along that space. On a stable orbit this computes the sign in [the smooth pullback comparison](translation-vanishing.md#2-a-loop-suffices). Indeed the induced orientations there are the pulled-back orientations tensored by the corresponding relative top cotangent lines. Both relative lines are trivial on the orbit, by the group coordinate for projection and the change $(u,x)\mapsto(u,ux)$ for action. The projected orientation is constant along this orbit. All squared identifications differ from the ones just given at most by a regular unit.

For an exact sequence $0\to F'\to F\to F''\to0$ the orientation formula tensors the two outer lines with $D(F',F'')$ to give the middle line. This last determinant is trivial by (2). Using constant units again gives
$$
                \epsilon_b(F)=\epsilon_b(F')+\epsilon_b(F'')          \tag{3}
$$
in additive sign notation. This defines a homomorphism from the Grothendieck group of coherent sheaves on $T$.

Finally $\epsilon_b$ vanishes on points. On the family of all point sheaves parametrized by $X$ the determinant of endomorphisms is trivial by the exterior algebra of the tangent bundle in the Ext groups. Its square root is trivial because $X$ is simply connected by [Gross and Pavanelli, Theorem 1.4](https://arxiv.org/pdf/math/0512182v1). Pull back to the moving point and use constant units as before.

## 2. Signs on a scroll

Let $R_x$ denote a ruling with parameter $x\in D$ and $D_0$ the double curve. All $\epsilon_b(\mathcal O_{R_x})$ have a common value $\epsilon_R$, by the connected family. The structure sheaf of $D_0$ is fixed under the action with constant orbit family, so has zero sign.

In the Grothendieck group modulo classes of points, a sheaf of dimension at most one is a sum of the structure sheaves of its integral curve components with generic length multiplicities. This follows by dévissage at the generic points and localization away from a finite set. An integral curve outside $D_0$ can be replaced by its strict transform in the normalization followed by finite pushforward, again modulo points. In the ruled normalization its divisor class has the form
$$
                      d S+p^*P ,
$$
with $S$ a section above $D_0$, $p$ the projection to $D$, and $P$ a divisor on $D$, by the projective bundle formula. Modulo points the structure sheaf class of a divisor is additive in the divisor class, by the exact sequence for a Cartier divisor and the fact that twisting a sheaf of dimension one by a line bundle changes its class only by points. Thus this curve contributes $d$ copies of the double curve and $\deg P$ copies of a ruling for computing (3). Its hyperplane degree is $8d+\deg P$.

It follows for every sheaf of dimension one and degree $m$ on the scroll that
$$
                             \epsilon_b(F)=m\epsilon_R .             \tag{4}
$$
For even $m$ this is zero. For odd $m$ a shift of order four or eight already survives every sign by [the loop calculation](translation-vanishing.md#6-a-single-loop-for-the-entire-fiber).

## 3. Line bundles on a smooth abelian fiber

Let $i:T\hookrightarrow X$ denote a smooth fiber, with normal line trivial. For families $F,G$ on $T$ the triangle for $Li^*i_*F$ has terms $F$ and $F\otimes N^*[1]$, by the length-one resolution of the divisor. Hence the determinant of relative derived Hom between their pushforwards to $X$ is trivial because the two contributions from the smooth surface cancel after a choice of basis for the normal line. This applies as well when the two families vary independently. We use it below for parameter spaces that are themselves smooth, so all the relevant families on the surface are perfect.

Put $\widehat T=\operatorname{Pic}^0(T)$. For any line bundle $L$ on $T$, pull back $\mathcal O_{\rm or}$ by the family
$$
                     A\longmapsto i_*(L\otimes A),\qquad A\in\widehat T .
$$
By the determinant calculation this gives a two-torsion line $J_L$ on $\widehat T$ (allowing order one). **It is independent of $L$.** To prove this, let $C$ be a smooth connected curve on $T$. The orientation formula applied to
$$
         0\to L(-C)\otimes A\to L\otimes A\to (L\otimes A)|_C\to0
$$
reduces $J_L=J_{L(-C)}$ to triviality for the curve term. Use pushforward to $X$ throughout. The orientation line of the universal line bundle over $\operatorname{Pic}^e(C)$, $e=\deg L|_C$, also has trivial square by the same determinant calculation on $T$. Its pullback by $p\mapsto L_0(p)$ with $L_0$ fixed of degree $e-1$ is trivial. Indeed
$$
                     0\to L_0\to L_0(p)\to L_0(p)|_p\to0
$$
gives a constant factor and a moving point factor, and the cross determinant is trivial. Twists of the family by a parameter line do not change orientation lines by weight zero. The point factor is trivial by §1. This Abel map induces a surjection on first integral homology, by the period description of the Jacobian, so detects all sign systems of the Picard variety. Thus the orientation line there is trivial, and so is its pullback by restriction from $\widehat T$. This proves the assertion for changing $L$ by $C$. Taking smooth members of large very ample systems represents any line bundle as a difference of such curves and proves independence.

By biduality $J_{\mathcal O_T}$ corresponds to a point $\alpha_b\in T[2]$. These points are monodromy invariant over the smooth-fiber base. Indeed the relative dual abelian scheme has the Poincaré line normalized by the section. Its fiberwise pushforwards as sheaves on $X$ give an algebraic family over this dual scheme, using the closed incidence of points of $X$ over the same base value. The orientation line on the parameter space restricts to $J_{\mathcal O_T}$ on each dual abelian surface. Its classes give a section of the relative Picard scheme, lying in the two-torsion by the fiber calculation. This section extends as a section of $X\to B$ by properness across the missing points. By [the section argument](lines.md#1-every-projective-line-is-vertical) all sections of $X$ are exceptional, hence
$$
                        \alpha_b\in G[2]\subset\ker\phi_H,           \tag{5}
$$
where $\phi_H$ is the polarization homomorphism. A sign from an arbitrary point of $T[2]$ would not justify this last containment.

## 4. The effective shift and the support

For a line bundle $L$ on $T$ its translation orbit is the family in §3 pulled back along $u\mapsto t_{-u}^*L\otimes L^{-1}$ up to a parameter line. This map on lattices is contraction with $c_1(L)$ up to sign. Indeed the mixed class of the pullback of $L$ by addition, after removing both pure factors, is the alternating form of $c_1(L)$ in the two lattice arguments. This is the defining pairing with the Poincaré bundle. The character of $J_L$ on the dual lattice is evaluation on $\alpha_b$.

Use $\mathcal O_C=\mathcal O_T-\mathcal O_T(-C)$ in the Grothendieck group, then (3) and dévissage modulo points. For any sheaf of cycle $\sigma$ the additive orientation sign, expressed in turns on a loop $\lambda\in H_1(T,\mathbb Z)$, is therefore
$$
                     \operatorname{PD}_T(\sigma)(\lambda,\alpha_b)
                                     \quad\bmod1.                    \tag{6}
$$
The overall sign convention does not affect an order-two character. The flat system itself has the same expression with $\alpha_b$ replaced by $\pm g$ from the background, by [the smooth sweep](translation-vanishing.md#6-a-single-loop-for-the-entire-fiber). Thus the effective point is $\pm g+\alpha_b$. It remains in the polarization kernel by (5) and has the same order $r$ since $r=4$ or $8$ and $\alpha_b$ has order dividing two.

For $r\nmid m$, choose the common smooth-fiber loop from that calculation now using this effective point. The combined character has order $r/\gcd(r,m)>1$ even when this order is two. On the scrolls (4) gives nontriviality as well. [The circle argument](translation-vanishing.md#2-a-loop-suffices) only needs nontriviality after the sign is included, proving the vanishing in (1).

If $r\mid m$, use the eight smooth elliptic components of length-$m$ chains. Their orientation signs vanish by (4) and surjectivity of $\pi_1(U)\to\pi_1(D)$, since translation acts on the chain parameter by the projection to $D$. On such a smooth elliptic component the ordinary canonical orientation gives the shifted constant sheaf. Its canonical line is trivial, so the sign of any other orientation is measured by the pullback used in §1. The flat coefficient on a chain also vanishes in additive notation as its value is $m$ times the ruling character. Each component contributes dimension four, proving (1) and the claimed lower bound.

The [checks](checks/vertical_orientations.py) test the full set of allowed two-torsion corrections, the scroll parity and the failure of a lattice step if (5) is dropped. The orientation argument places no restriction on possible additional physical coefficients other than the specified global orientation and the flat difference.
