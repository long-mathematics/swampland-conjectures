# W17 · Order-three cones and monopole junctions

26 December 2026 · [Singular fivebranes](W17-EXCISION.md) · [Audit and prior work](W17-CORES-AUDIT.md) · [Exact check](check_w17_cores.py) · [Independent computation](audit_w17_cores.py)

**Result.** In two heterotic models a transverse cone with just the desired magnetic phase fails cyclic level matching. There are, however, pairs of cone backgrounds whose *relative* phase gives any of the target characters. We classify which of those differences admit a smooth equivariant gauge filling in a specified junction model. Allowing singularities changes the answer. For every Wilson-charged root profile we construct a trial junction with finite Yang–Mills energy and zero pointwise gauge source in the Bianchi identity. The connection fails the source-free stationarity test in Section 3.

**Physical status.** These are spectral tests and off-shell fields on a prescribed geometry. Both sides of the junction carry a cone. The construction neither makes the cone dynamical nor computes the energy of its string-scale core. [W17](RESULTS.md#w17) remains open.

## 1. Magnetic target and cone test

Use the marked models and mass prescription of [the index calculation](W17-INDICES.md), before any anomalous-vector projection. Write $\Lambda=E_8^2$, $S_0=3V$, $S_j=3W_j$ and

$$
 M=\Lambda+\sum_{j=1}^r\mathbb Z W_j,\quad L=M^\vee,\quad
 \Gamma=M+\mathbb Z V,\quad E=L+\mathbb Z V .
$$

In RR, $r=1$ and the first block has $S_0=(1,-1,0^6)$ and $S_1=(0,0,1,1,2,0,0,0)$, with zero second block. In W24, $r=2$ and we use [these numerators](papers/w24-resolution.tex). The Cartan phase of $m$ on $P$ is $\exp(2\pi i m\cdot P)$. One sufficient fixed group is

$$
 E^\vee/\Gamma^\vee,\qquad E^\vee=\{m\in M:m\cdot V\in\mathbb Z\}.
$$

It has order $3^{2r}$ and exponent three. The subgroup from $\lambda\in\Lambda$ with $\lambda\cdot V$ integral has order $3^r$ and detects all nonzero winding labels. The other directions matter across marked moduli.

Take a rotation of one external complex plane by $2\pi/3$ with spin lift $v=-2/3$, and the Cartan action $h=x/3$ on the **whole** original orbifold theory. Thus $x\in\Gamma^\vee$, equivalently $x\in\Lambda$ and $x\cdot S_i=0\bmod 3$ for every $i$. Fix the phase on twisted states by the actual charge $P$. The order-three cyclic level test is

$$
 3(h^2-v^2)/2\in\mathbb Z,\qquad x^2/2=2\bmod 3. \tag{1}
$$

Here and below we test the conventional shift construction. The surviving free left Cartan currents have unit Euclidean form. Twisting their modules by $h$ translates the Cartan zero modes by $h$ and changes the left weight by $h\cdot P+h^2/2$, leaving the commuting stress tensor unchanged. This follows by completing the square in the Cartan stress tensor, or shifting the Cartan bosons by a linear function around the cylinder. It works in each internal sector. The right fermion contributes the analogous change with $v$, and the external bosonic twist has equal zero-point shifts on the two sides. Three times the linear terms are integral, including on spin weights since $3v=-2$. Changes of oscillator moding are in thirds. This gives (1) from the threefold modular $T$ test. The inverse sector follows by charge conjugation. This calculation uses the usual cyclic level and free-field mass rules. We make no inference of all-genus consistency from a mass bound.

**Single phase obstruction.** For $m\in M$, $3m^2/2$ is integral by the Wilson Gram relations and evenness. Thus $h=m$ fails (1), including every representative of a target class. More generally a primitive odd-order $N>1$ rotation with even spin numerator $a$ coprime to $N$ fails the analogous test for a nontrivial target phase alone. Its order requires $3\mid N$, so $Nm^2/2$ is integral but $a^2/(2N)$ is not. This says nothing about compensating internal twists or a core lacking a cyclic quotient description.

**Pairs.** Put $d(c)=\min_{\ell\in\Lambda}|c+3\ell|^2$. In addition to (1) and $x\in\Gamma^\vee$ impose

$$
\begin{aligned}
 d(x+\textstyle\sum b_j S_j)&\ge16,\\
 d(x+aS_0+\textstyle\sum b_j S_j)&\ge
 \begin{cases}12&\text{RR},\\10&\text{W24},\end{cases}
 \qquad a=\pm1,
\end{aligned} \tag{2}
$$

for every Wilson label $b$ over $\mathbb F_3$. These are **sufficient** for no tree-level tachyon in the conventional spectrum. The external twist contributes $1/9$ to the left bosonic zero point, and the internal nontrivial twists contribute $2/9$ or $3/9$. The least allowed gauge contribution is bounded below by the corresponding $d/18$. The remaining left oscillator and internal momentum contributions are nonnegative. Subtracting one proves the assertion even before level matching and projection. The sector untwisted externally is a projection of the supersymmetric parent. There is no claim of stability under interactions or absence of tadpoles.

For every passing $h$ and $m=\lambda+\sum b_jW_j\in M$, $h+m$ also passes. Indeed $3m\in\Gamma^\vee$, and adding $3m$ permutes the tests in (2). Every block has maximum minimum eight, so the first bound forces equality and implies (1). Thus *two* passing shifts give any prescribed target difference. The effective thin-cone deficit is $4\pi/3$ on **each** side, corresponding to $1/(6G_d)$ in the pure-tension Einstein formula $\delta=8\pi G_d T$. This is a geometric normalization, with no calculated microscopic tension difference.

| Model | Passing $x\bmod 3\Lambda$ | Rank of their span mod $3\Lambda$ | Original gauge roots invariant under each passing shift |
|---|---:|---:|---:|
| RR | 230400 | 14 | 84 of 276 |
| W24 | 5760 | 11 | 0 of 12 |

The counts concern marked residues. Each has $3^{r+1}$ lifts modulo $3\Gamma^\vee$, since $\Lambda/\Gamma^\vee$ has that order. Shifting by a lattice vector can change phases on winding and twisted states. We count neither inequivalent theories nor central elements. In particular the individual passing shifts act nontrivially on unbroken roots.

For reproducibility, in one block encode a vector by its coordinates mod three, with $1/2=2$. The kernel is $3E_8$, by the integral or half-integral parity and even-sum conditions. Enumerating squared lengths through eight gives multiplicities $1,240,2160,2240,1920$ at minima $0,2,4,6,8$. They exhaust $3^8$ residues. At minimum eight there are nine shortest lifts. In RR one finds 120 first-block residues and all 1920 second-block choices. In W24 there are 144 possibilities per block before pairing. Pair with the **same** Wilson label in both blocks, imposing the total twist pairing and mixed bounds. [Two algorithms](W17-CORES-AUDIT.md) give the table.

## 2. Smooth equivariant caps

Consider the two polar rays of one external rotation axis in $\mathbb R^3$, with complex coordinate $Z$ transverse to the axis and axial coordinate $z$. Suppress any additional parallel dimensions. On a linking sphere give the north and south frames external isotropies $\exp(2\pi i h)$ and $\exp(2\pi i(h+m))$, and take the north-to-south clutching function

$$
 g(\phi)=\exp(i n\phi),\qquad \phi=\arg Z,\qquad n=3m\in\Lambda . \tag{3}
$$

Our Cartan exponential convention has kernel $2\pi\Lambda$ in the microscopic group. Under $\phi\mapsto\phi+2\pi/3$ the transition transforms correctly. The cover flux is $n$ and the quotient flux is $m$ up to overall orientation. We ask for a smooth equivariant $E_8^2$ bundle filling the ball times the internal torus with these data, keeping the internal action and the external rotation. Arbitrary interior connections are allowed. A junction on a through-going axis has two polar rays. An endpoint with only one ray cannot itself be a global finite rotation quotient of a smooth linking sphere with just one branch value, since the once-punctured sphere is simply connected.

**Theorem 1.** For shifts passing (1)–(2) and $m\in M$, the only possible classes of $m$ modulo $\Gamma^\vee$ for this filling are zero in W24 and the line generated by $W$ in RR. All the listed classes occur for suitable representatives in the gauge-bundle problem.

**Proof.** At each internal fixed point, in each block, put $s=S_0+\sum w_j S_j$ for its local numerator and $K=Z_{E_8}(\exp(2\pi i s/3))$. This centralizer is connected by simple connectedness of $E_8$. A filling restricts to an equivariant $K$ filling there, since the frames identifying the internal isotropy form a reduction. The isotropy stays in a single conjugacy class on the ball by equivariant radial transport. Use the universal cover $\widetilde K$, including its vector center.

The two elements $\exp_{\widetilde K}(2\pi i h)$ and $\exp_{\widetilde K}(2\pi i(h+m))$ must be conjugate **in this cover**. Indeed use radial transport for an averaged connection on the filled ball to make the external action constant. The hemisphere frame changes $u_N,u_S$ then satisfy $u_N=u_Sg$ and lift on their disks. Choose lifts agreeing with the exponential lift of (3) at $\phi=0$, hence along the whole interval. For a fixed lift of the constant action, the two lifted rotation equations may each have a constant deck factor. Substituting $u_N=u_Sg$ shows the factors are equal, because the lifted $g(\phi+2\pi/3)$ equals the south lift times $g(\phi)$ times the inverse north lift. Evaluate at the two poles to get conjugacy. Merely comparing the exponential images in $E_8$ loses this condition.

Consequently some Weyl element of $K$ sends $x$ to $x+n$ modulo $3Q_K$, where $Q_K$ is the coroot lattice of $K$. Indeed the exponential kernel in the simply connected semisimple part is the coroot lattice and the vector center has no periods. Every coroot here pairs with $s$ in $3\mathbb Z$. Reflections in these roots change each lattice vector by a member of $Q_K$. Hence the multiset

$$
 \{s\cdot y\bmod 9:\ y\in x+3E_8,\ |y|^2=8\}
$$

must translate by $s\cdot n$ to the multiset for $x+n$. To see the stronger modulus, for the Weyl element $u$ write $y=x+3l$. Then $uy-y-n\in3Q_K$.

Here is the entire finite reduction. Take $b_j=0,1,2$ and $n=n_0+3\lambda$ with $n_0=\sum b_j S_j$. For each candidate block use $p_i=\lambda\cdot S_i\bmod3$ as unknowns. At $w$ test the translation

$$
 s\cdot n_0+3(p_0+\textstyle\sum w_j p_j)\pmod 9 .
$$

Try every $p$, even if some tuples were unrealizable. The following are the outputs of the [finite certificate](check_w17_cores.py). The displayed answers hold separately at every input residue in the row.

| Block | Residues | $b$ | Tuples surviving all fixed points |
|---|---:|---|---|
| RR first | 120 | any | $p=0$ |
| W24 first | 144 | zero / nonzero | $p=0$ / none |
| W24 second | 144 | zero / nonzero | $p=0$ / none |

The RR spectator has no internal shift. Thus $\lambda\in\Gamma^\vee$ in all surviving cases. The zero class is immediate. In RR take the same vector $x_*=(-2,1,-1,0,-1,-1,0,0)$ in both blocks. In the first block reflect first in $-e_3-e_5$ and then in $-e_3+e_4$. Both roots survive and the result on $x_*$ is $x_*+S_1$. Let $u_t$ be a smooth path from identity to the Weyl representative in the connected surviving group. Then

$$
 e^{i(x+S_1)\phi}u_t e^{-ix\phi}
$$

deforms (3) equivariantly to a constant. It is periodic and commutes with internal holonomies. This trivializes the clutching data over the rotation sphere and gives a filling. Reverse the junction for the negative class. A Dirac connection outside a ball can now be extended across it by invariant interpolation. The exterior energy integral is bounded by a constant times $\int_1^\infty r^{-2}dr$. This proves the gauge assertion. $\square$

The RR line alone is insufficient even at large radius. Choose $\lambda\in\Lambda$ with $\lambda\cdot W=-W^2\bmod1$, possible by unimodularity and the order of $W$. Then $\lambda+W$ is a nonzero winding class invisible to this line and fails the tree-level mass test at sufficiently large radius. For a pure three-dimensional Yang–Mills filling, dilation by a factor $R$ scales energy by $R^{-1}$. Smooth fillability supplies no preferred core size.

**Trace-energy strengthening.** For a forbidden smooth cap, at some fixed internal point and block the gauge energy on the punctured three-dimensional slice is infinite if the only omitted external point is the origin and the link data persist. On every small sphere use radial gauges from the two poles for the invariant connection. The length of their equatorial transition loop is at most $\int_{S^2}|F|$ up to a fixed metric constant, by integrating the curvature on meridians in polar gauges. If this is small the loop is contained in a convex normal ball of $K$. The rotation acts isometrically by left and right multiplication and preserves the loop measure. Its unique small-ball center of mass is fixed, and geodesic contraction to it is equivariant. Equivalently minimize mean squared distance, whose global minimizer is in twice the containing radius by the triangle inequality and is unique there by strict convexity for small radii. This would fill the sphere equivariantly, contradicting the failed local test. Cauchy–Schwarz gives $\int_{S_r^2}|F|^2\ge c/r^2$ in the flat cover, proving divergence. This fixed slice has zero bulk measure.

**Bulk strengthening.** Let $d=4$ in RR and $d=6$ in W24. Suppose an invariant connection is smooth for $0<|(Z,z)|<r_0$ over an internal ball about a fixed site where the necessary test fails. The same link bundle persists by radial transport. For any finite $p\ge(3+d)/2$,

$$
 \int_{0<|(Z,z)|<r_0,\ |y|<r_0}|F|^p=\infty
$$

in flat cover coordinates centered at that site, shrinking $r_0$ as needed. This holds with comparable metrics. In particular the RR quartic divergence is compulsory in this model. The W24 bound starts at $9/2$.

To prove it, restrict to $S^2_r\times B^d_r$ and scale both factors to unit size. There is a uniform positive lower bound on the rescaled tangential curvature $L^p$ norm. Otherwise choose a sequence tending to zero. In stereographic coordinates from either pole use two rotation-invariant Euclidean balls in the product coordinates, each containing its closed hemisphere at internal coordinate zero in its interior. For instance scale stereographic coordinates to put the equator at radius $1/2$ and take balls of radius $3/4$. The product metric is uniformly comparable there. By [Uhlenbeck's local gauge theorem](https://inspirehep.net/literature/178223) in dimension $l=2+d$, choose gauges on each ball with connection forms tending to zero in $W^{1,p_0}$ for $p_0=(l+1)/2\le p$. In particular they tend to zero in $L^q$ for $q=lp_0/(l-p_0)>l$.

In these gauges the transition and all the finite group action matrices have first derivatives bounded in $L^q$ by a constant times the connection norms, by the gauge transformation equation. Morrey's inequality on smaller balls and a connected overlap collar gives uniform convergence along a subsequence to constants. Use a faithful orthogonal representation of the compact structure group. The limiting actions on the two balls are representations, and the constant transition intertwines them. Thus the limit is an equivariant product. For precision, on each ball an approximate constant action $a_\gamma(y)$ uniformly close to its limiting representation $b_\gamma$ is straightened by a change of frame close to identity. Take the center of mass of the maps $a_\gamma(\gamma^{-1}y)b_\gamma^{-1}$ in a small convex group ball. The cocycle law and bi-invariance make the resulting frame equivariant from the constant action to the given one. This uses only continuous frames. After identifying the two limiting representations by the constant transition, the new equatorial transition is uniformly close to identity. Its logarithm contracts equivariantly. This would give an equivariant filling at the fixed site, contradicting the lifted clutching test, which applies also to continuous frames.

Undoing the scaling gives a lower bound $c r^{2+d-2p}$ on the original slice integral. Integrating in $r$ diverges already at equality. If the connection is independent of some flat internal spectators pulled out of this local problem, one may instead apply the argument to the active dimensions provided the restricted rotation action and failed link test persist. No assertion about the sign or size of a particular string action follows from divergence of an absolute curvature norm.

## 3. Finite bulk gauge energy at a singular junction

**Theorem 2.** In each model there is a passing $x$ for which every root profile $(\alpha\cdot S_i\bmod3)_i$ with nonzero Wilson part has a representative admitting the following trial junction with $m=\alpha$.

* The gauge connection is smooth on the cover away from two real codimension-five loci. It is equivariant for both rotations and the Wilson data.
* It has the Dirac exterior of (3), finite positive total Yang–Mills energy per spectator volume and $\langle F\wedge F\rangle=0$ pointwise on the complement. Its fourth curvature power is nonintegrable.
* The two poles have the same microscopic gauge isotropy. The mixed order-three trivialization data on fixed-site links differ by the root character, up to orientation, in the degree-four model of Section 4.

Take $x=(x_*,x_*)$ in RR and

$$
 x=(-2,0,-1,-1,0,0,1,1\,;\,-2,-1,0,0,1,0,1,-1)
$$

in W24. The finite root check finds all $3^{r+1}$ profiles even with $x\cdot\alpha\ne0\bmod3$. For the pure Wilson generators use $-e_3-e_4$ in RR and $-e_1+e_2,-e_3-e_4$ in W24, all in the first block. These are independent representatives for individual constructions. No superposition principle for their fields is assumed.

**Construction.** Write $k=\pm1$ for $x\cdot\alpha\bmod3$. In the flat root line use the [equivariant section of Paper II](papers/heterotic-fivebranes.tex). Explicitly the Wilson part defines a primitive projection to a hexagonal elliptic curve using coefficients $0,\pm1$. At its three fixed points the line weights are $a+j$, $a=\alpha\cdot S_0$. Take the divisor section of the point of weight $+1$ times the metric dual of the divisor section of the point of weight $-1$. The resulting degree-zero line has the desired lift and invariant flat metric, since the three weights determine the equivariant flat character. Pullback gives a section $s$ vanishing to real first order along two disjoint fibres, of local degrees $+1,-1$. In parallel frames its phase $\psi$ transforms by multiples of $2\pi/3$, and $e^{3i\psi}$ is a scalar after fixing the parallel cube trivialization.

Set, with $\ell>0$ a length,

$$
 R^2=|Z|^2+\ell^2|s|^2,\qquad w=|Z|^2/R^2,\qquad t=z/R .
$$

Exclude only $z=R=0$. Use two charts separated by an equatorial band of bounded $t$. In the root $SU(2)$ take a transition $g=\left(\begin{smallmatrix}a&b\\-\bar b&\bar a\end{smallmatrix}\right)$ with the following entries. Let $u(w)$ equal one near both endpoints and zero on a band about $1/2$. On either transition use a smooth angle so $\sqrt u,\sqrt{1-u}$ are smooth, constant on collars.

$$
 a=\sqrt{u(w)}
 \begin{cases}e^{-3ik\psi}&w<1/2,\\ e^{3i\phi}&w>1/2,\end{cases}
 \qquad b=\sqrt{1-u(w)}\,e^{i(k\phi+\psi)} .
$$

Take $a=0$ in the middle band. Each missing angular coordinate drops out on a neighborhood of its axis. The external rotation and internal flat actions act by conjugation as required. At large $|Z|$, $g$ is precisely the coroot transition of winding three. At $Z=0$ and $s\ne0$ the other diagonal phase allows a smooth chart.

Let $f(t)$ equal zero near the north end and one near the south end, with compact transition. Write $\omega=g^{-1}dg$ in parallel frames. Use $A_N=f\omega$ and $A_S=(f-1)dg\,g^{-1}$ in the two charts, extended by zero in the respective polar regions. Thus $F=f' dt\wedge\omega+(f^2-f)\omega^2$ in the north frame. The invariant four-form factors as

$$
 \langle F\wedge F\rangle=P'(t)B'(w)\,dt\wedge dw\wedge d\phi\wedge d\psi .
$$

Indeed $\omega^4$ vanishes by the three-variable dependence. The invariant cubic trace in the coordinates $(u,\arg a,\arg b)$ is a constant times $du\wedge d\arg a\wedge d\arg b$. The two phase determinants are $3k^2=3$ and $3$ respectively. Hence take $B=u-1$ on both bands and absorb the common signed trace factor in $P'$, a constant times $f'(f^2-f)$. In particular $B$ is compactly supported in $(0,1)$. The second diagonal phase is essential. Replacing it by a constant would lose one signed degree.

**Pointwise cancellation.** Choose a unit Cartan generator perpendicular to $\alpha$, commuting with this $SU(2)$. In that direction add the same one-form in both charts,

$$
 C=\tfrac12 P(t)H(w)d\phi+B(w)J(t)d\psi .
$$

Here $H$ is supported in $(0,1)$ and one near the support of $B$. Take $J$ compactly supported and one throughout the transition of $f$. Use for $P$ a primitive on a neighborhood of $\operatorname{supp}J$ and taper it smoothly to zero outside a larger interval. Since $H' B=0$ and $J=1$ wherever the original $P'$ is nonzero, $dC\wedge dC$ is exactly the negative of the displayed four-form. The new terms are smooth in the charts, have zero net flux and vanish in the exterior. Orthogonality removes cross terms.

**Energy.** In the band $|z|\le cR$, the connection in its gauges is $O(R^{-1})$ and curvature is $O(R^{-2})$ near either missing fibre. The derivatives of the section are bounded and every angular derivative is taken where its radius is comparable to $R$, or its coefficient vanishes. Elsewhere the fields are flat. Four transverse real directions give radial measure comparable to $R^3 dR$ and the $z$ interval contributes $O(R)$. Thus the local squared-curvature integral costs $O(\int_0^1 dR)$. At large external radius one has the Dirac tail with finite energy. On an open angular sector with $w$ near one and $|f'|$ bounded below the curvature is at least $cR^{-2}$, proving divergence of $\int |F|^4$. This also explains why finiteness in the quadratic model gives no control of a string correction expansion. $\square$

**A stationarity test.** The displayed fields actually fail the source-free quadratic Yang–Mills equation. The added direction commutes with the entire root algebra. Its projection of that equation would be the ordinary Maxwell equation $d^*dC=0$ on the complement. The one-form $C$ has bounded external support and near a missing fibre satisfies $|C|=O(R^{-1})$, $|dC|=O(R^{-2})$ in the band above. Test the equation with $C$ cut off within distance $\delta$ of the singular sets. The cutoff term costs $O(\delta^5\delta^{-1}\delta^{-1}\delta^{-2})=O(\delta)$ in five normal dimensions. Hence $\int|dC|^2=0$, impossible since the root Pontryagin density is nonzero somewhere. In fact the test gives smooth variations supported off the singularities that lower the quadratic energy. The pointwise cancellation solves a characteristic-form constraint only. This argument applies also to the leading gauge equation with constant weights and vanishing three-form on the prescribed flat cover.

## 4. The mixed phase on the punctured space

Here is a separate topological check. Use the basic integral $E_8$ degree-four invariant, restricting to $q(c)=c^2/2$ on Cartan Chern classes, summed over the blocks, minus the corresponding spin invariant. Use ordinary Borel cohomology for the two finite groups, and flat differential classes in $H^3(-;\mathbb R/\mathbb Z)$ for a degree-four class of zero curvature. This is the usual characteristic-class model of the Bianchi test. We work upstairs with flat tangent connection and finite isotropies.

**First, the class vanishes on the complement.** Removing the two invariant submanifolds of codimension five preserves $H^3$ with these coefficients by the relative Thom sequence, also on finite Borel approximations. The ambient space contracts equivariantly in the external directions to a north polar slice $Z=0,z>0$. Consequently restriction from the complement to this slice is an isomorphism in degree three. By pointwise cancellation the differential anomaly is flat. On the slice all holonomies factor through an elementary abelian group with generators for the external rotation, the internal rotation and the Wilson labels. In that order the gauge numerators are $x,S_0,S_j$. The corresponding spin numerators are $-2$ on the external plane, $(1,-1)$ or $(1,1,-2)$ on internal planes and zero for translations. The diagonal half-norm differences and all mixed dot-product differences vanish modulo three by (1), the original shift conditions and $x\in\Gamma^\vee$. This kills the integral polynomial on the finite group. The Bockstein is an isomorphism from degree-three circle coefficients to integral degree four there, since positive-degree real cohomology vanishes. Thus the flat difference pulls back from zero. This permits a zero-three-form trivialization on the complement in this model.

**Second, the relative trivialization is measurable.** Where the local internal numerator $s_f$ has $\alpha\cdot s_f\ne0\bmod3$, the section vanishes. On the external linking sphere at that point the connection is Cartan with the diagonal clutching (3). Denote the external rotation group by $C$ and the internal stabilizer by $D$, both cyclic of order three. Put $Q=S^2//C$ for the homotopy quotient. Up to orientation the extra Cartan Chern class is $\alpha c$ with $c$ the pullback of the degree-one class from the coarse quotient sphere. In fact the equatorial map is the degree-one coroot loop in $\theta=3\phi$ after canceling the same external isotropy from both charts. If $\eta$ generates $H^2(BD;\mathbb Z)$, the change of the **mixed internal/external** part of the polynomial is precisely

$$
  (\alpha\cdot s_f)c\smile\eta .
$$

Subtract the common background, using the same local trivialization convention for it on both polar charts. Purely external terms play no role in this mixed comparison. Cover $Q$ by the two polar disks modulo $C$, each retracting to $BC$, with overlap equivalent to the free equatorial quotient $S^1$. The class $c$ is the Mayer–Vietoris boundary of $[d\theta/(2\pi)]$. Accordingly the mixed gluing class on the overlap is $(\alpha\cdot s_f)[d\theta/(2\pi)]\smile\eta$. This follows also by taking the two disk primitives of the clutching Chern cocycle and multiplying their difference by $\eta$.

The restriction $H^3(BC\times BD;\mathbb Z)\to H^3(S^1\times BD;\mathbb Z)$ is an isomorphism of groups of order three. Indeed the source generator is the integral Bockstein of the product of the two degree-one mod-three characters. The external character restricts to a generator on the equator, which lifts integrally there. Hence the difference of polar trivializations required by the gluing is $\alpha\cdot s_f\bmod3$, with a common orientation convention. A global degree-three change shifts the two by the same amount. At a fixed point of weight zero the section is nonvanishing and the fixed axis connects the two poles through the complement, giving zero jump. This recovers the affine fixed-site character of [Paper II](papers/heterotic-fivebranes.tex). It tests a relative torsion datum, without identifying the full spectrum of junction operators.

## 5. What this decides

For the specified cyclic quotient and clutching model, single target cones fail, smooth gauge caps are sharply restricted, and singular trial fields can carry the Wilson profiles at finite quadratic energy without a local Pontryagin source. A smooth equivariant filling would contradict Theorem 1 for the nontrivial $\Lambda$ profiles, so the singularities in this construction matter. A nonzero jump of local trivializations is compatible with vanishing of the obstruction class on the complement.

The construction has a through-going conical background. A pair of equal deficits gives no positive energy per length *difference* by this argument. The displayed singular gauge field fails the source-free quadratic stationarity test. The backreacted metric has not been constructed. Existence of a finite-energy string completion across the missing loci, a tube in the original vacuum with positive tension, and dynamical end states remain separate questions. Even the singular construction here is restricted to the Wilson-charged root profiles. It does not give all fixed-group generators. Neither an affirmative nor a negative answer to the general confinement proposal follows.
