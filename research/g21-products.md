# G21 beyond abelian quotients

## Main statement

[Cecotti–Vafa, §3, equation (6)](https://arxiv.org/pdf/1808.03483#page=5) propose reality of the modular invariant of the integral periods for every rigid Calabi–Yau threefold. We treat the geometric period assertion. The argument does not establish a symmetry of all fields in a compactification.

Let $X$ be a smooth projective complex threefold with trivial canonical bundle, $h^{1,0}=h^{2,0}=0$ and $h^{2,1}=0$. Its holomorphic volume form $\Omega$ has a rank-two lattice $\Lambda$ of integral periods. The real and imaginary parts of $\Omega$ span $H^3(X,\mathbb R)$, so integration identifies the free integral homology with this lattice.

**Product theorem.** Suppose $X$ is birational to $(E\times S)/G$, where $E$ is an elliptic curve, $S$ a smooth projective K3 surface, and $G$ any finite group preserving the product volume form. Then the multiplier ring of $\Lambda$ is an order of conductor at most four in either the Gaussian or the Eisenstein field. Consequently $j(\Lambda)$ is real. This allows noncyclic actions, translations, positive-dimensional fixed loci and smooth birational models with no specified morphism to the quotient.

**Birational consequence.** Together with the abelian threefold argument in [G21](../papers/graviphoton-quotients.tex), this proves reality whenever $X$ has a normal projective birational model $Y$ with $K_Y\sim0$, at worst klt singularities, and positive augmented irregularity. Here $\widetilde q(Y)$ is the supremum of $h^1(V,\mathcal O_V)$ over connected finite surjective quasi-étale covers $V\to Y$ with $V$ normal, meaning étale away from codimension at least two. The conductor assertion is specific to the product theorem. The positivity hypothesis concerns a possibly singular model.

## Hodge comparison and integral periods

Use effective actions throughout. A nonidentity stabilizer element preserving the volume cannot be a pseudoreflection, by finite local linearization. Each product or abelian quotient under consideration has Gorenstein canonical quotient singularities and trivial canonical bundle, by the local determinant-one condition and descent of the form in codimension one. On a common resolution with $X$ the relative canonical divisors coincide by the birational minimal model comparison. Equivalently, the descended volume and the volume on $X$ extend to proportional holomorphic forms on that resolution, since both have canonical singularities and $h^0(K_X)=1$. Their divisors give the two relative canonical divisors. Thus [Yasuda, Theorem 1.5 = Corollary 3.16](https://arxiv.org/pdf/math/0110228) applies. Its hypotheses concern equality of these divisors, so one can use a common resolution even if $X$ has no morphism to the quotient.

In particular the untwisted part of $H^{2,1}$ is the invariant cohomology of the covering manifold. The remaining contributions are direct summands, one per conjugacy class and centralizer orbit of fixed components. For a curve component of a nonidentity element the normal eigenvalues are reciprocal and have age one, giving $H^{1,0}$ invariant under the subgroup of the **centralizer** preserving that component. Isolated points have no contribution in bidegree $(2,1)$. Rigidity forces every such summand and the untwisted part to vanish individually. This comparison also applies afresh after resolving an intermediate K3 quotient and taking the residual product quotient. We never identify the cohomology of a singular surface with that of its resolution or discard exceptional classes by hand.

A dominant rational self-map of $X$ scaling $\Omega$ by $z$ gives $z\Lambda\subseteq\Lambda$. Indeed resolve the graph with projections $p,q$ and $p$ birational. For any $\gamma\in H_3(X,\mathbb Z)$ the cap product of $p^*\operatorname{PD}(\gamma)$ with the fundamental class is an integral lift by the degree-one projection formula. Integrate $q^*\Omega=z p^*\Omega$ over this lift. This is the integral period argument of G21 §1. A birational change of smooth model consequently preserves the periods up to homothety. An isogeny of elliptic period tori alone would not suffice.

## Reduction to a faithful diagonal action

Every automorphism of $E\times S$ splits. Projection to $E$ is the Albanese map up to origin, and any family of automorphisms of $S$ parametrized by $E$ is constant since $H^0(S,T_S)=0$. Write $\chi$ for the multiplier of $G$ on the holomorphic differential of $E$. The multiplier on the K3 form is $\chi^{-1}$. The Künneth summand $H^{0,1}(E)\otimes H^{2,0}(S)$ has character $\chi^{-2}$. Its invariants vanish, so the elliptic lattice forces $m=|\chi(G)|\in\{3,4,6\}$. This excludes the ordinary involution case.

Let $K$ be the kernel of projection to $\operatorname{Aut}(S)$ and $H$ the kernel of projection to the full affine group $\operatorname{Aut}(E)$. Then $K$ consists of pure translations, and $H$ acts symplectically on $S$. They commute and form a normal direct product. Put $E'=E/K$ and let $T$ resolve $S/H$ minimally. Finite symplectic surface quotients are Du Val by the local $SL_2$ condition, and $T$ is a K3 surface. Indeed the symplectic form extends without zeros by crepancy and irregularity vanishes by rationality of the singularities and the finite quotient cohomology formula.

The group $\Gamma=G/(K\times H)$ acts on $E'\times T$ preserving the volume. The lift on $T$ is unique by minimality of the surface resolution, and the new quotient is birational to the old. The projections of $\Gamma$ to both factors are faithful. If the elliptic action is trivial on $E'$, the original elliptic component belongs to $K$ by the deck property. Removing it leaves an element of $H$. If the action on $T$ is trivial, the original surface component lies in $H$ by the same argument on function fields, and removing it leaves an element of $K$. The character $\chi$ descends unchanged. After this reduction the untwisted part includes
$$
(H^{1,0}(E')\otimes H^{1,1}(T))^\Gamma
\quad\text{and}\quad
(H^{0,1}(E')\otimes H^{2,0}(T))^\Gamma,
$$
both zero by the comparison above. Only the latter is needed to force $m$.

The group $B=\ker(\chi:\Gamma\to\mathbb C^\times)$ now embeds as translations on $E'$ **and** as symplectic automorphisms of $T$. In particular it is abelian. A lift $g$ of a generator of $\chi(\Gamma)$ has a fixed point on $E'$ since $1-\chi(g)$ is a nonzero isogeny. Take it as origin. Faithfulness on $E'$ gives $g^m=1$, all translation parts belong to $B$, and conjugation makes $B$ stable under $\chi(g)$. Set $R=\mathbb Z[\chi(g)]=\mathbb Z[\omega]$, with $\omega=i$ for $m=4$ and $\omega=e^{2\pi i/3}$ for $m=3,6$. The elliptic lattice is a rank-one module over this Euclidean ring, so up to scale $E'=\mathbb C/R$.

## Annihilator, invariant factors and fixed-point bound

The inverse image of $B$ in $\mathbb C$ is a fractional $R$-ideal containing $R$, hence equals $\delta^{-1}R$ for some nonzero $\delta=a+b\omega\in R$. This includes $B=0$ by taking $\delta=1$. Thus
$$
 B\simeq R/\delta R,\quad \operatorname{Ann}_R B=\delta R,\quad
 B_{\mathrm{add}}\simeq C_f\times C_e,\qquad f=\gcd(a,b)>0,\quad e=N(\delta)/f.
$$
Here $C_n$ is cyclic of order $n$ and $C_1$ trivial. The last equality follows from Smith normal form since multiplication by $\delta$ has columns $(a,b)$ and $(-b,a+b\operatorname{Tr}\omega)$. In particular $f\mid e$ and $E'[f]\subseteq B$.

For $\beta\in\delta R$ the endomorphism $[1+\beta]\times 1_T$ commutes with every affine group element because $\beta$ kills its translation. For $1+\beta\ne0$ it induces a dominant rational self-map of $X$ scaling the volume by $1+\beta$. Zero is automatically a multiplier. Subtracting $1$ gives
$$
 \operatorname{Mult}(\Lambda)\ \supseteq\ \mathbb Z+\delta R=\mathbb Z+fR.
$$
The equality follows by taking the gcd of the two $\omega$ coefficients in the columns above. Thus it is the **smaller** invariant factor that controls the order.

For a nonidentity finite symplectic automorphism of a complex K3 surface of order $n$, the fixed-point count is
$$
 L(n)=\frac{24}{n\prod_{p\mid n}(1+1/p)},\qquad n\le8 .
$$
See [Huybrechts, *Lectures on K3 Surfaces*, ch. 15, Corollaries 1.5 and 1.8](https://ncatlab.org/nlab/files/HuybrechtsLecturesOnK3.pdf#page=309), following Mukai and Nikulin. If $e>1$, choose $b_0\in B$ of order $e$. Each point of its fixed set has cyclic stabilizer in $B$ because finite abelian subgroups of $SL_2(\mathbb C)$ are simultaneously diagonalizable and cyclic, and linearization is faithful. A cyclic stabilizer containing $b_0$ has order exactly $e$ by the exponent. Since $B$ is abelian it preserves the fixed set, with each orbit of size $f$. Hence $f\mid L(e)$. In particular $f^2\le fe\le24$ and $f\le4$. The trivial case gives $f=1$.

For completeness the arithmetic possibilities after these necessary tests are exhaustive. The values $L(2),\ldots,L(8)$ are $8,6,4,4,2,3,2$. Write $\delta=f\delta_0$ where $\delta_0$ has coprime coefficients. Then $e/f=N(\delta_0)\le8$. Checking the two norm forms $u^2+v^2$ and $u^2-uv+v^2$ gives primitive norms $\{1,2,5\}$ and $\{1,3,7\}$ within this bound. For the latter form $|u|,|v|\le3$ suffices by completing the square. The resulting module possibilities are as follows.

| Ring | Possible $(f,e)$ |
|---|---|
| Gaussian | $(1,1),(1,2),(1,5),(2,2),(2,4),(3,3),(4,4)$ |
| Eisenstein | $(1,1),(1,3),(1,7),(2,2),(2,6),(3,3),(4,4)$ |

For the two split primes $5$ in the Gaussian case and $7$ in the Eisenstein case one includes both conjugate ideals. Each norm $1$ gives the unit ideal and each ramified norm gives the unique prime above it. Multiplication by $f$ recovers the full annihilator ideal in every row. These are necessary module possibilities, without a claim of geometric realization.

## The actual period order and reality

The multiplier ring contains a nonreal quadratic element. Its rational span lies in the same quadratic field, since the map taking a multiplier to its value on any fixed nonzero period embeds this span in $\Lambda\otimes\mathbb Q$, of dimension two. Every multiplier is integral by its matrix on the lattice, so this ring lies between $\mathbb Z+fR$ and $R$ and equals $\mathbb Z+dR$ for some $d\mid f$.

Choose a reduced period ratio $\tau$ with primitive equation $A\tau^2+B_1\tau+C=0$, $A>0$. An element $r+s\tau$ for integers $r,s$ preserves the lattice precisely when $A$ divides $sB_1$ and $sC$, equivalently $A\mid s$. The multiplier order thus has basis $1,A\tau$ and discriminant $D=B_1^2-4AC$. Enumerating $|B_1|\le A\le C$ and $1\le A\le\sqrt{|D|/3}$ gives the following full list with $B_1\ge0$, counting signs together as in G21 §2.

| $D$ | Primitive reduced triples |
|---|---|
| $-3$ | $(1,1,1)$ |
| $-12$ | $(1,0,3)$ |
| $-27$ | $(1,1,7)$ |
| $-48$ | $(1,0,12),(3,0,4)$ |
| $-4$ | $(1,0,1)$ |
| $-16$ | $(1,0,4)$ |
| $-36$ | $(1,0,9),(2,2,5)$ |
| $-64$ | $(1,0,16),(4,4,5)$ |

Each has $B_1=0$, $|B_1|=A$ or $A=C$, identifying $\tau$ and $-\overline\tau$ by the identity, translation or inversion respectively. Therefore $j(\Lambda)$ is real. If $B$ is cyclic, $f=1$, giving $j=1728$ or $0$.

The $(2,6)$ Eisenstein possibility shows why a bound solely by the exponent loses information. Its annihilator is generated by $2(1-\omega)$ up to a unit, so adjoining integers gives conductor two. A scalar bound by six would instead permit discriminant $-108$ and the strictly interior primitive form $(4,2,7)$, yielding nonreal $j$ despite isogeny to the hexagonal lattice. Likewise at Gaussian conductor seven, $(5,2,10)$ has discriminant $-196$ and is strictly interior. The latter conductor is excluded by the fixed-point argument.

## Positive augmented irregularity on a birational model

Let $Y$ be as in the birational consequence. Since $K_Y$ is Cartier, klt implies canonical by integral discrepancies. Every connected finite quasi-étale cover has canonical singularities and trivial canonical bundle, by the ramification formula in codimension one and preservation of klt under quasi-étale covers. The needed Albanese theorem, including the bound $q\le3$ and the product after an isogeny, is [Greb–Kebekus–Peternell, Proposition 3.3 and Remarks 3.4–3.5](https://arxiv.org/pdf/1110.5250#page=5), citing Kawamata, Proposition 8.3.

Pick a connected normal quasi-étale cover $V\to Y$ attaining maximal irregularity $q>0$. We may take the cover Galois by passing to its Galois closure over the big open set of étaleness and normalizing $Y$ in that function field. The resulting cover is still quasi-étale, and trace splitting of $\mathcal O_V$ in the finite pushforward makes $H^1(V,\mathcal O_V)$ inject into the new irregularity space. Maximality forces equality.

For $A=\operatorname{Alb}(V)$, write $\alpha:V\to A$ for the Albanese fibration. An isogeny onto $A$ trivializes it, so choosing multiplication $[n]:A\to A$ factoring through that isogeny yields
$$
 V_n=V\times_{A,[n]} A\simeq F\times A .
$$
The fibre $F$ is connected, normal and canonical with $K_F\sim0$. Maximality and Künneth give $q(F)=0$. The composite $V_n\to Y$ is Galois. Indeed each deck transformation $g$ of $V/Y$ induces $a\mapsto L_ga+t_g$ on $A$. Each of the $|A[n]|$ choices $[n]s=t_g$ gives a lift $(v,a)\mapsto(gv,L_ga+s)$. They give exactly as many distinct automorphisms over $Y$ as the degree of the composite. This count requires no compatible choice of the lifts.

If $q=3$ the cover is an abelian threefold. Its group preserves a volume form pulled back from $Y$. Apply G21 with the Hodge comparison on a common resolution above. In the [abelian proof](../papers/graviphoton-quotients.tex) the crepant morphism is needed only to justify that comparison and extension of the volume. The integral arguments there are birational. If $q=2$ the fibre would be a smooth projective curve with trivial canonical bundle and irregularity zero, impossible.

If $q=1$ the fibre is a canonical surface with Du Val singularities whose minimal resolution $S$ is a K3 surface. Indeed the resolution is crepant with $K_S\sim0$ and the rational singularities give $q(S)=q(F)=0$. The deck action splits on $F\times A$. Morphisms $F\to A$ are constant by pulling back to $S$ and using $\operatorname{Alb}(S)=0$. Each deck transformation therefore acts by an automorphism on $A$ and by a family of automorphisms on $F$ parametrized by $A$. A fixed very ample line bundle on $F$ has constant pullback class along that family, since $q(F)=0$ makes its Picard scheme discrete. Comparing with one fibre gives a morphism from $A$ to the projective linear group of the complete embedding by this bundle. It is constant by completeness and affineness. Equivalently the polarized automorphism group is a closed subgroup of that projective linear group. Each surface automorphism lifts uniquely to $S$, and the product form remains invariant because it is pulled back from $Y$ and the surface resolution is crepant. This produces a volume-preserving product quotient birational to $X$ and proves the stated consequence.

## Free covers and scope

For a smooth $X$ as above infinite $\pi_1(X)$ is impossible. By Beauville–Bogomolov decomposition an infinite fundamental group gives a connected finite étale cover by an abelian threefold or by $E\times S$ as above. Taking the normal core gives a connected finite étale Galois cover of the same kind. In fact a connected finite étale cover of a torus is a torus with a finite-index sublattice, and for $E\times S$ the universal cover is $\mathbb C\times S$ with the lattice acting solely on $\mathbb C$ since $S$ is simply connected. The Galois action is free and preserves the pullback volume. This reduction is classical, as in [Hashimoto–Kanazawa, §1](https://arxiv.org/pdf/1409.7601).

On an abelian threefold the linear part of each group element must have eigenvalue $1$, since otherwise $1-g_{\rm lin}$ is surjective and the affine map has a fixed point. In determinant one each trace is real by the reciprocal pair of remaining eigenvalues. Thus the tangent representation $V$ is isomorphic to its conjugate, hence to $V^*$ by unitarity. Consequently $(V\otimes V)^G\cong H^{2,1}(A)^G$ is nonzero, violating rigidity. On $E\times S$, take an element with $\chi$ of order $3,4$ or $6$. It has a fixed point on $E$, and on $S$ its holomorphic Lefschetz number for $\mathcal O_S$ is $1+\chi\ne0$, again forcing a fixed point. Thus freeness is impossible. This gives no contradiction for singular birational models with positive augmented irregularity.

For prior geometry see [Oguiso–Sakurai, Theorem (3.7), especially (4) and Remark 2](https://arxiv.org/pdf/math/9909175#page=27). Their type IIK $c_2$-contractions include the semidirect product form and normal K3 surfaces handled here. The classification and the Gorenstein quotient descriptions are prior work. Cyclic generalized Borcea–Voisin constructions and Hodge calculations are treated by [Cattaneo–Garbagnati](https://arxiv.org/pdf/1312.3481), including rigid examples and extra automorphisms. The integral period step here uses the annihilator after removing both projection kernels, even when multiplication by a primitive unit fails to centralize the affine translations.

A targeted search on rigid Borcea–Voisin quotients, intermediate Jacobians, and the graviphoton conjecture did not identify an earlier proof of this full product statement. This search does not establish priority. In particular the abelian argument, the geometric classifications, the splitting theory, and the fundamental-group and differential criteria cited here should be distinguished from the period application.

This argument leaves open rigid threefolds for which all such birational models have zero augmented irregularity. No assertion that every rigid threefold admits a positive-augmented-irregularity model follows from the decomposition theorem. Neither the impossibility of infinite fundamental group in the smooth rigid case nor an isogeny of period tori proves the general conjecture.

## Equivalent tests on the singular model

In this section $Y$ is any normal projective klt complex threefold with $K_Y\sim0$ Cartier. It need not itself be rigid. The following conditions are equivalent.

1. $\widetilde q(Y)>0$.
2. The étale fundamental group of $Y_{\rm reg}$ is infinite.
3. $H^0(Y,\operatorname{Sym}^{[m]}\Omega_Y^1)\ne0$ for some $m>0$, where brackets indicate the reflexive hull.
4. $Y$ admits a finite surjective endomorphism of degree greater than one.

The equivalence of 1 and 3 is [Greb–Guenancia–Kebekus, Theorem H = Theorem 11.1](https://arxiv.org/pdf/1704.01408#page=6).

For 1 implies 4, the Albanese construction above gives an **actual** quotient $Y=(F\times A)/G$ with $\dim A>0$, each transformation splitting across the two factors. Use the possibly singular $F$ itself. Write the actions on $A$ as $a\mapsto L_ga+t_g$ with $t_{gh}=t_g+L_gt_h$. Put $r=|G|$ and choose an origin $o$ with $[r]o=\sum_h t_h$. Summing over $h$ shows $[r]\big(L_go+t_g-o\big)=0$. In the shifted coordinates all translations are killed by $r$, so $1_F\times[1+r]$ commutes with $G$. It descends to a finite self-map on $Y$ of degree $(1+r)^{2\dim A}$. Finiteness follows from properness and finite fibres, and the degree follows by composing with the quotient map.

For 4 implies 2, each iterate has zero ramification divisor by the canonical divisor formula since an effective divisor linearly equivalent to zero on a projective variety is zero. By purity of the branch locus the finite map is étale over $Y_{\rm reg}$. Its preimage there is a nonempty open subset of an irreducible variety, hence connected. The degrees grow without bound.

For 2 implies 1 take the finite quasi-étale cover $W\to Y$ of [Greb–Kebekus–Peternell, Theorem 1.5](https://arxiv.org/pdf/1307.5718#page=3) for which $\pi_1^{\rm et}(W_{\rm reg})\to\pi_1^{\rm et}(W)$ is an isomorphism. Over $Y_{\rm reg}$ this is a connected finite étale cover by purity, hence has infinite étale fundamental group. Its total space differs from $W_{\rm reg}$ only in codimension at least two, which leaves the étale fundamental group unchanged by purity. Thus $\pi_1^{\rm et}(W)$ is infinite. The topological group $\pi_1(W)$ has this profinite completion, so is infinite too. Since $W$ is projective canonical with trivial canonical divisor, [Greb–Kebekus–Peternell, Corollary 8.25](https://arxiv.org/pdf/1110.5250#page=33) gives virtual abelianity. A finitely generated infinite abelian subgroup of finite index corresponds to a connected finite étale cover $W'\to W$ with positive first Betti number. A resolution $Z\to W'$ induces a surjection on topological fundamental groups, since the inclusion of the smooth locus of a normal variety induces a surjection and factors through a resolution isomorphic there. Hence $q(Z)=b_1(Z)/2>0$. As $W'$ has rational singularities, $q(W')=q(Z)$, and $W'\to Y$ is quasi-étale. This proves 1.

One may also use the ordinary topological fundamental group of $Y_{\rm reg}$ in test 2, by the stronger virtual abelianity result of [Braun–Figueroa, Theorem 6](https://arxiv.org/pdf/2401.01315#page=3). An infinite finitely generated virtually abelian group has infinite profinite completion, as is seen by taking finite-index subgroups of unbounded index inside its abelian subgroup. The preceding proof of the étale version is independent of this preprint.

These criteria are applied on a **single** model $Y$. Given such a model birational to $X$, any positive test suffices for real $j$ by the birational consequence. Failure on one model, even on smooth $X$, says nothing about the other models. In particular a dominant rational self-map of degree greater than one on $X$ does not automatically give the finite self-map in test 4.

## An application to contractions

Suppose $X$ has a $c_2$-contraction to a normal projective target of dimension at least two, meaning a surjective morphism $\varphi$ with connected fibres and $c_2(X)\cdot\varphi^*D=0$ for an ample Cartier divisor $D$ on the target. Then $j(\Lambda)$ is real. The same conclusion holds if such a contraction exists on a smooth projective Calabi–Yau birational model, by birational invariance of the periods and of the Hodge numbers here.

Indeed [Oguiso–Sakurai, Theorems (3.3), (3.4), (3.6), (3.7) and Remark 2 following (3.7)](https://arxiv.org/pdf/math/9909175#page=26) give the needed birational models. In dimension three for the target the contraction is birational, and one obtains an abelian quotient, including the type A case for isomorphisms. For targets of dimension two their type IIA and the first three type IIK alternatives again give abelian quotient models. The last type IIK alternative gives a Gorenstein quotient of an elliptic curve times a normal K3 surface. Its minimal surface resolution lifts the action, giving the product case above. The classification is used only for this application. No conclusion about $c_2$-contractions onto curves follows from the classification step here.

[Exact ideal and form checks](check_g21_k3.py) · [Audit and priorities](g21-extension.md)
