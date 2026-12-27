# W17 · The fivebrane link, the mixed tensor phase and a constraint on the wall lift

27 December 2026 · [Background transport](W17-TRANSPORT.md) · [Endpoint index](W17-DEFECT.md) · [Rotation probe](W17-TENSOR-PROBE.md) · [Wall response](W17-BOUNDARY-WARD.md) · [Audit](W17-SUSY-AUDIT.md)

**Follow-up.** The [half-index calculation](W17-TENSOR-INDEX.md) evaluates the mixed phase in the invariant extension and checks its dependence on the shifted background.

There are two tensors in these tests. The wrapped M5 has a chiral tensor whose **intrinsic** flat source is at issue. The candidate six-dimensional wall theory has a tensor on its tensor branch with a calculable Green–Schwarz coupling. No identification of the two tensor fields is assumed.

We compute the angular self-product on the actual normal representation of the interior germ. We then give a single test for the mixed flat phase under a smooth spin-background hypothesis. Finally we show that a particular attempt to carry an extra stabilizer action all the way to the Wilson wall is incompatible with the principal pole. This last obstruction concerns an additional group action. The ordinary correlated projective flux of the [boundary calculation](W17-BOUNDARY-WARD.md) passes its separate integrality test.

## 1. The self-product of the magnetic class

Write $G=\mu_3$, $L$ for the weight-one line on $BG$ and $y=c_1(L)$. Use integral Borel cohomology localized at 3, so division by two is unambiguous. Use the class of the doubled shifted flux divided by two as in [the transport calculation](W17-TRANSPORT.md). This convention keeps the physical shift included. It does not set a potentially nontrivial odd-primary spin characteristic class to zero.

At a fixed point of the wrapped torus the tangent complex line has weight $-1$. The rank-five real normal representation of the brane has sphere bundle

$$
 \pi:E=S(\mathbb R^3\oplus L_{\mathbb R})\longrightarrow BG .
$$

Take a unit section $i$ in the trivial three-plane and set $z=i_!1$ with $\pi_*z=1$. The ring and the fixed-set restriction are

$$
 H^*(E)=H^*(BG)\{1,z\},\qquad z^2=0,\qquad
 j^*z=\eta y,\quad j:S^2\times BG\longrightarrow E ,
 \tag{1}
$$

where $\int_{S^2}\eta=1$ with the compatible orientation. Indeed the section and fibre generator give Leray–Hirsch. The self-intersection is zero by the trivial two-plane in the section normal bundle. On the fixed sphere that two-plane gives the point class and the excess complex line contributes its Euler class $y$. Equivalently apply the Thom product formula in a section chart. These computations hold on finite skeleta and stabilize in each degree.

For an oriented charge $n=\pm1$ the most general degree-four class is $g=nz+\pi^*(x y^2)$ with $x\bmod3$. In particular

$$
 \int_{S^2}j^*g=n y,\qquad
 \frac12\pi_*g^2=n x y^2,\qquad
 \frac12\int_{S^2}j^*g^2=n x y^3 .
 \tag{2}
$$

The first identity is mandatory even at $x=0$. It is a mixed flux on the fixed two-sphere. It does **not** induce a pure angular self-square. An observer at any fixed pole in the trivial three-plane measures precisely $x y^2$, since $i^*z=0$ and the poles are joined by fixed sections. Thus extending the background along a fixed ray without another jump fixes $x$ from that background. Under minimal corner transport and no additional pure flux it is zero. This conclusion would change for a different background or a new localized source.

The middle expression in (2) is the cohomological version of [Monnier (2.10)–(2.11)](https://arxiv.org/pdf/1310.2250) **if** the smooth prescription extends to this Borel sphere bundle. It uses a fixed orientation of the sphere for both signs. Orienting each link by its charge changes the corresponding pushforward sign. No vanishing statement depends on that choice. The smooth equation (2.12) also contains a separate torsion term. The angular calculation does not compute that term.

## 2. One mixed probe for an intrinsic linear shift

Here is a way to specify the missing datum without using a perfect pairing on the singular wrapped torus. Consider the difference of two anomaly theories after matching their local polynomials. Suppose this difference on smooth closed spin seven-manifolds is a flat invertible bordism character for two independent inputs

- a rotation background $a\in H^1(M;\mathbb Z/3)$,
- an integral change $c\in H^4(M;\mathbb Z)$ of the **effective** tensor background at fixed shift.

Remove pure phases by forming $Z(a,c)Z(0,0)/(Z(a,0)Z(0,c))$. Under this hypothesis its three-primary part is necessarily

$$
 \mathcal P_k(M;a,c)=
 \exp\left(\frac{2\pi i k}{3}
 \int_M a\smile\overline{\beta_{\mathbb Z}a}\smile\bar c\right),
 \qquad k\in\mathbb Z/3 .
 \tag{3}
$$

Here bars mean reduction modulo three and $\beta_{\mathbb Z}$ is the integral Bockstein for multiplication by three. The integral in (3) is modulo three.

**Proof.** Stable splitting of the based product leaves the mixed summand
$\widetilde\Omega^{\mathrm{Spin}}_7(BG\wedge K(\mathbb Z,4))_{(3)}$.
In the homological Atiyah–Hirzebruch spectral sequence the first possible reduced homology degree of the smash is five. In positive coefficient degrees one through three spin bordism vanishes at three. Thus the only entry in total degree seven is $(7,0)$. No differential reaches it, and all possible targets vanish. For the spectral sequence and low spin groups see [Davighi, Gripaios and Lohitsiri, §§3–4](https://arxiv.org/abs/1910.11277).

The space $K=K(\mathbb Z,4)$ has reduced integral homology through degree six localized at three given just by $\mathbb Z_{(3)}$ in degree four. One proof uses the classifying map $\mathbb H P^\infty\to K$ of the universal second Chern class. It is an isomorphism on $\pi_4$, $\pi_5(\mathbb H P^\infty)=\pi_4(S^3)=\mathbb Z/2$ and $\pi_6(K)=0$. Hence the map is six-connected at three. Relative Hurewicz and the cells of quaternionic projective space give the assertion. The reduced Künneth formula now gives just

$$
 \widetilde H_7(BG\wedge K;\mathbb Z_{(3)})
   =H_3(BG;\mathbb Z_{(3)})\otimes H_4(K;\mathbb Z_{(3)})
   =\mathbb Z/3 .
$$

The torsion-product terms vanish since the degree-four factor is free. Evaluate on
$M=L^3(3;1,1)\times S^4$ with $a$ classifying the lens cover and $c$ the positive generator on $S^4$. The integral Bockstein on the lens space maps the nonzero $a$ to a generator of $H^2(L^3;\mathbb Z)$. Its reduction pairs nontrivially with $a$ by duality. Orient the lens so the pairing is one. Both factors are spin. Formula (3) then gives $\omega^k$, where $\omega=e^{2\pi i/3}$, proving detection and completeness in the indicated category.

**Relation to the source.** On $BG$ the flat degree-three $\mathbb R/\mathbb Z$ class $(a/3)\smile y$ has integral Bockstein $y^2$ for $y=\beta_{\mathbb Z}a$. Its product with $c$ evaluates to (3) at $k=1$. Thus a linear shift of the quadratic theory paired with the probe by the ordinary differential product is measured by this test, up to the convention for the sign of the coupling. Fix that sign by writing the source as $+k y^2$. For quadratic and linear terms in a smooth Wu Chern–Simons description compare [Monnier, (4.16)](https://arxiv.org/pdf/1706.01903). The phase is locally constant under continuous variations including infinitesimal supersymmetry transformations within a topological sector. Local perturbative Ward identities alone cannot distinguish its values. Equation (3) does not prove that each value is realized by a supersymmetric M5 theory.

Three consequences sharpen the test.

1. If the mixed ratio is even under $c\mapsto-c$ in these effective variables, $2k=0$ and hence $k=0$. Evenness of just the quadratic term does not imply evenness around an arbitrary background.
2. A **flat** mixed difference extending to an independent continuous circle vanishes. Replace $BG$ by $BU(1)$ in the proof. The smash starts in degree six and its seventh homology is zero at three. The same statement applies after taking a double cover of the circle to lift spin rotations. A continuous term with local polynomial $\nu c_1^2 c$ and integral differential product normalization can instead give $k=\nu\bmod 3$ on restriction. Such a term is not flat on the continuous backgrounds. This agrees with [the twisted rotation test](W17-TENSOR-PROBE.md).
3. In the smooth formula [Monnier (3.7), (3.18)](https://arxiv.org/pdf/1310.2250) the tensor and bulk inflow contain opposite $\tfrac12 G_M^2$ terms. There is no extra explicit rotation-times-$G_M$ term in their sum. In comparing just the tensor term one must keep track of the shift. Expanding a square about a rotation-dependent reference field can itself produce a linear term. Only after matching those local responses can one apply the flat test.

On a positive link with the [endpoint lift](W17-DEFECT.md) of weights $a_6,a_4$ the combined necessary condition in these conventions is

$$
 x+k-(a_6-a_4)=0\pmod3 .
 \tag{4}
$$

With orientations fixed as in (2), replace $x$ by $nx$ and use the oriented index difference for opposite charge. Under minimal transport and an identified index line, the conditional criterion is simply that the mixed phase be one at each site. The three point restrictions detect the wrapped degree-four class. This uses the Borel source prescription and a linear intrinsic coupling represented by (3). The lens experiment is a test of that proposed anomaly theory. It does not identify geometric fixed-point data with independent internal symmetry bundles. An intrinsic theory tied to the singular stratum, a noninvertible tensor sector or a choice of global state need not be classified by the smooth spin calculation.

### A filling with the actual two rotation weights

The mixed generator can also be probed on a **free boundary of a space with the required fixed representation**. This allows a direct test of whether a putative phase could extend with no mixed fixed-locus anomaly.

Take $Z=S^2\times S^4$, write $u$ for the degree-two class of the first sphere and $c$ for the positive degree-four class of the second. Let $E_d$ be the complex line of Chern class $d u$, with $d=2$. Use the eight-dimensional disk bundle $D(E_d)$ with fibre weight $-1$. Equip it with the extra normal data $E_d^*\oplus\mathbb R^3$ with line weight $+1$, pulled back from $Z$. Both bundles relevant to spin are spin since $Z$ is spin and $d$ is even. The odd-order action lifts to spin, using the order-three lift of the two-plane rotation. The zero section has exactly the required weights. The boundary action is free. Its quotient is

$$
 M_d=S(E_d^{\otimes 3})\simeq L^3(3d;1,1)\times S^4
$$

up to orientation, by cubing the frame. The extra normal line has a nowhere-zero equivariant section on the boundary, the dual of the tautological unit vector. Thus its descended bundle there is trivial. The degree-four probe extends over the disk bundle.

Let $a$ classify the boundary cover. Its restriction to the circle fibre generates $H^1(S^1;\mathbb Z/3)$. The lens factor has $H^2(-;\mathbb Z)=\mathbb Z/(3d)$ generated by the pullback of $u$, by Gysin. Since integral $H^1$ of the lens factor is zero, the Bockstein is injective and $\beta_{\mathbb Z}a=\pm d\,\pi^*u$. Fibre integration modulo three now gives

$$
 \int_{M_d} a\smile\overline{\beta_{\mathbb Z}a}\smile\bar c
       =\sigma d\ne0\pmod3,\qquad \sigma=\pm1
$$

with sign determined by orientation. This test detects the same three phases as the smaller lens space. Choosing even degree avoids using a nonspin filling.

**Extension obstruction.** Suppose the mixed difference in (3) obeys bordism invariance also on these quotient fillings with the specified normal data, after removal of continuous bulk terms, and has no mixed fixed-stratum contribution. Then $k=0$. Indeed the mixed character on this free boundary must be one. For the comparison with the trivial bundle one may fill the same manifold by the ordinary $D(E_d^{\otimes3})$ with trivial extra normal data. The bounding spin structures agree, as restriction along the odd cover is injective on differences of spin structures and the pullback of the bounding fibre spin structure along a degree-three circle map is bounding. Equivalently one may test the already normalized mixed character. If the fixed stratum gives a mixed phase $\exp(2\pi i\int_Z \gamma\, c_1(E_d)c)$ in the convention that it equals the boundary phase, it must instead satisfy

$$
 2\gamma=\sigma\,2k/3\pmod1 .
$$

Thus a nonzero $k$ requires an order-three contribution on this probe or a failure of the extension assumptions. The inference needs the geometric quotient prescription for the **difference** theory, including its allowed defect data and its behavior on the free boundary. The free-boundary classification alone supplies none of this. In particular the unflavoured transverse orbi-instanton inflow of [Zhang](https://doi.org/10.1007/JHEP12(2026)194) does not evaluate this mixed probe of a wrapped brane.

## 3. Can an extra stabilizer be carried by the proposed wall group?

Use the correlated group $\mathcal G$ and magnetic cocharacter $P$ of [the wall response, §4](W17-BOUNDARY-WARD.md). Test the **additional** hypothesis that the geometric generator acts at the wall by an ordinary element of order three in $\mathcal G$, commuting with the magnetic circle, with the nine-block projection the nontrivial scalar holonomy in $SU(9)/\mu_3$. The holonomy is central there since its centralizer has the full local $\mathfrak{su}(9)$ algebra, and has order three for the occupied shifts. In the cover it is a primitive ninth root. We do not assume that this extra action exists in the physical reduction.

Commutation with the magnetic circle lifts by continuity because the kernel of the covering group is discrete. Simultaneously diagonalize the lifts. Write the extra action as $\exp(2\pi i Q/3)$ and invert the generator if necessary so its cube upstairs equals $\exp(2\pi iP)$. The traceless logarithms may be chosen with

$$
 Q_9=d-\mathbf1/3,\qquad Q_7=l-\mathbf1/3,\qquad
 Q_c=-(h-\mathbf1/3),\qquad
 \sum d_i=3,\quad \sum l_i=\sum h_i=1 ,
 \tag{5}
$$

where all entries of $d,l,h$ are integers and $d_i$ are all congruent modulo three. Conversely these conditions give the specified type of lift. The last congruence is exactly the scalar condition.

**Principal-pole obstruction.** The seven-block lift has cube $\omega^{-1}I_3$. No such element normalizes the principal compact $\mathfrak{su}(2)$ in $SU(3)$. Every automorphism of that algebra is inner, and the centralizer in the irreducible three-dimensional representation is the scalar centre. The normalizer is therefore $\mu_3\cdot SO(3)$ in the spin-one representation. The cube of an element of this normalizer, if scalar, must be the identity since $SO(3)\cap\mu_3=1$. This contradicts the required cube. Even allowing an R rotation of the triplet cannot repair this **particular** lift. The argument also applies at the regular moment vacuum where the three moment entries span the principal algebra. The inverse generator gives the same obstruction.

### A separate tensor-branch test of that hypothesis

Use just the gauge part of the rank-one wall tensor coupling on $S^2\times BG$. Take the product of the magnetic and stabilizer backgrounds through the commuting torus. Because $Q$ is a joint cocharacter, restriction of the integral torus polynomial from the two circles gives

$$
 X_4^{\mathrm{gauge}}=q(Q)y^2+b(P,Q)\eta y,\qquad
 q(Q)=\tfrac12(|Q_c|^2-|Q_9|^2-|Q_7|^2),\qquad
 b(P,Q)=P_c\cdot Q_c-P_9\cdot Q_9-P_7\cdot Q_7 .
 \tag{6}
$$

These coefficients are integral before reduction. Ignore tangent and R terms and other tensor sources in this diagnostic. It tests the gauge coupling itself, without imposing vanishing of that coupling as a general law.

For a triple $w=h,l$ its residues are a permutation of $(r,r,r+1)$ modulo three, by the sum condition. Denote the repeated residues by $r_c,r_7$. Let $\delta_c,\delta_7$ indicate that the exceptional residue is in the distinguished line, the third for $P_c$ and first for $P_7$. Then

$$
 q(Q)=r_c-r_7-1,\qquad
 b(P,Q)=r_c-r_7+\delta_c-\delta_7+1\pmod3 .
 \tag{7}
$$

Indeed $\tfrac12|Q_9|^2=(\sum d_i^2-1)/2=1\bmod3$ and $P_9\cdot Q_9=\sum_{i\le3}d_i-1=-1\bmod3$. For either triple the half norm is $1/3+(\sum w_i^2-1)/2$ and the integral part is $r\bmod3$. Finally $P_c\cdot Q_c=h_3-1/3$ and $P_7\cdot Q_7=l_1-1/3$.

The two components vanish together precisely for
$r_c-r_7=1$, $\delta_c=1$, $\delta_7=0$ modulo three. This gives six of the 81 ordered pairs of triple residues at fixed nine-block. None fixes the surviving rank-one link $E_{23}$ of the positive winding in the diagonal frame without compensation. Fixing that link requires $l_2=l_3\bmod3$, hence $\delta_7=1$. This last test is frame-specific and assumes an uncompensated action. The principal-pole obstruction above is independent of that frame.

An orbifold acting on the ambient geometry, a central correlation of projective **bundles**, and an extra action on the wall fields are different data. The ALE rotation already participates in the reduction circle. The obstruction excludes the extra-action prescription, leaving open a description directly on the coarse seven-plane, an enlarged group, or a coupling through additional degrees of freedom. It neither sets the intrinsic $k$ in (3) nor rules out the physical RR endpoint.

AI-generated research note. Internal checks only.
