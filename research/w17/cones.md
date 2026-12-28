# A fifth-turn cone and its magnetic endpoint

**28 December 2026.** The order-five island admits a set of candidate conical tubes with a useful combination of properties. In the test below four of them detect **every** charge outside $5\Gamma$, their free twisted spectra have no tachyon and they fit the angular period of a charged accelerating horizon. A further charge test changes the interpretation. Under the stated equivariant hypotheses, their cores must carry a nonzero rational Ramond–Ramond (RR) class. A flat choice of RR field throughout the cone fails.

These are three distinct calculations. They do not establish that an orbifold boundary condition is a dynamical tube in the vacuum. In particular, the free localized spectrum is computed before introducing the required RR data.

## 1. Which phases pass the string test?

Use [the order-five conventions](electric.md), $v=\rho/5$, $E=A^*+\mathbb Zv$, $\Gamma=E^*/5$ and period lattice $5E$. In addition to the island generator $g$, rotate a transverse complex plane by $2\pi/5$ with its order-five spin lift and include a right translation of parameter $y\in E$. Denote this operation by $h$. The phase apart from the Lorentz rotation on a state of right charge $Q$ is $\exp(-2\pi i y\cdot Q)$. Reversing transport reverses the phase. This convention fixes the lift on the $g$-twisted sectors too.

Set $n=5y^2/2$. Both $n$ and $5v\cdot y$ are integral. These are the quadratic and mixed level tests for the two right translations. The transverse rotation acts on both chiralities. The internal oscillator and shift phases of the original island pass the cyclic test. Equivalently the new contributions to five times the mismatch at $(k,l)$ are integral since $5(kl v\cdot y+l^2y^2/2)$ is integral. For detection of the anomaly by cyclic restrictions here see [the symmetry note](symmetry.md). We assume the ordinary anomaly-free free-string lifts, with the phase above and no additional discrete torsion.

The exact tree-level **absence of a negative level-matched mass squared** in these sectors is
$$
 y\notin E^*\quad\hbox{and}\quad n\not\equiv1\pmod5.             \tag{1}
$$
Neither a zero mode nor a tadpole is excluded by this condition.

**Derivation.** In sector $g^k h^l$ the torus right momentum is $r=P+kv+ly$ for $P\in A^*$. If $k=0$ the unshifted $P$ is glued to the left momentum. Use the current-algebra shift convention in which $h$ translates the full momentum $P+kv$ of the island. Thus in sector $(0,l)$ the $g$ insertion on the momentum contributes $-v\cdot P$ in turns, **without** the term $-l v\cdot y$. One way to derive this is to start with the $g^j$ spatial twist and $h^l$ temporal insertion. Poisson transformation of a sum over $P+jv$ with insertion on this entire argument shifts the new momentum by $ly$ and leaves the dual insertion on the unshifted label. Equivalently the shifts alone have insertion phases in turns
$$
  -v\cdot(P+kv/2),\qquad -y\cdot(P+kv+ly/2)
$$
for $g,h$ respectively, up to simultaneous orientation conventions. Their $k,l$ combination is the change in conformal spin from shifting by $kv+ly$. This is the charge-flow calculation underlying [Heidenreich, Reece and Rudelius §3](https://arxiv.org/pdf/1606.08437v3). Adding a root to $y$ can change its action on twisted strings even when its action on the parent is trivial.

For $l=0$ the right ground energy is zero. For $l\ne0$ it is $-2/5$ at $l=\pm1$ and $-1/5$ at $l=\pm2$, by [Adams, Polchinski and Silverstein (2.3)–(2.4)](https://arxiv.org/pdf/hep-th/0108075v3). The left bosons have twist numerators $l,2k,4k,0$ and the four complex Green–Schwarz fermions have numerators $3l\pm k\pm2k$ with independent signs. Each boson contributes $j(5-j)/50$ and each fermion the negative, with $0\le j<5$ the residue. If $kl\ne0\bmod5$, the sum is zero. So all possibly dangerous states have $k=0$.

A negative matched level requires zero left momentum since the smallest positive cost in $A^*$ is $2/5$. Thus $P\in A$. For $y\in A^*\setminus A$ the right cost alone suffices. For $y\in A$ the only candidate momentum is $r=0$. The ground survives $g$ precisely for $v\cdot y\in\mathbb Z$, giving $y\in E^*$. The only other oscillators below the deficit are transverse and have the same $g$ phase. Throughout this argument, after imposing $g$ and matching levels, $h$ follows because $l$ is a unit and worldsheet translation implements $h^l$.

For $y=sv+\lambda$ with $s\ne0\bmod5$ and $\lambda\in A^*$, the five entries of $5ly$ in ambient coordinates are distinct modulo five. The unique minimum in $ly+A$ has numerator a permutation of $(-2,-1,0,1,2)$ and cost $1/5$. Any other cost is at least $2/5$ by integrality in fifths. Hence $l=\pm1$, and up to conjugation take $l=1$. The minimum $r=y+P$ needs one left transverse oscillator of frequency $1/5$. The transverse oscillator has zero internal weight. The $h$-twisted spin vacuum has zero internal Cartan weights too, since the four equal fermion shifts multiply internal spin weights that sum to zero. The projected state survives just when $v\cdot P$ is integral. Since
$$
 1=5r^2/2\equiv n+5s v\cdot P\pmod5,
$$
this occurs precisely at $n=1\pmod5$, proving (1).

## 2. A magnetic choice

Take $\alpha=(1,-1,0,0,0)$ in ambient coordinates and
$$
 y=v-\alpha=(-3,3,0,4,-4)/5 .
$$
Then $n=5$. The four readings $y,\sigma y,\sigma^2 y,\sigma^3 y$ pass (1) and generate $E/5E$ by the [order-five flag](characters.md#5-what-the-index-can-certify) or the explicit check below. Their common kernel is $E^*=5\Gamma$. For example $Q=m/5$ has zero pairing with $y$ itself, but some other reading detects it. The four shifts are separate cone prescriptions. They do not require several high-deficit strings to meet at one point. If they were realized in the same vacuum as dynamical endpoint charges, only sites with nonzero free spin count would remain to be certified electrically.

There are 625 elements in $E/5E$, including the identity. Of these 5 are perturbative periods, 100 have norm residue 1 and the other 520 pass (1). Among the 520, exactly 120 have $n=0\bmod5$. The distinction matters for RR fields.

## 3. The RR test at the cap

Assume the two-periodic, finitely generated charge theory of [the link calculation, §3](rr-link.md), including transfer and the indicated characteristic class of the nonzero theta angle. Work locally at five in the coefficient ring. For the island its groups $D^j$ are then $\mathbb Z/5$ in each parity. Write $\alpha_0\ne0\in D^0$ for the theta characteristic. A flat class has torsion characteristic by the coefficient exact sequence. On the vacuum a torsion characteristic has a unique flat lift at five since both rational groups vanish.

We make two additional assumptions.

1. The theory on a transverse disk with the $h$ action has equivariant Bott periodicity, computes the shifted family on the free boundary circle and is invariant under contraction to its center. In particular a right translation acts by an isotopy on these families. The normal representation is the complex line of weight one.
2. On contraction, rational RR charge in each parity is computed by the corresponding internal Ramond ground spaces in the $h$ orbifold of the island, with the quantum character acting by its sector label. The external normal representation enters the Euler map. This is the delocalized character prescription, assumed here for a nongeometric theory. The distinction from geometric K-theory is important, as in [Brunner and Distler](https://arxiv.org/abs/hep-th/0102018).

**Rational ranks.** Temporarily omit the external plane to count these internal spaces. The untwisted island has no massless RR fields. For $l\ne0$, the right ground at zero shifted momentum needs original charge $-ly$. Its $h$ projection is $l y^2/2\in\mathbb Z$. Thus when $5\nmid n$ the ranks vanish. For $5\mid n$ and $y\notin E^*$ the ranks are eight per parity, two from each nonzero $l$. Indeed if $y=sv+\lambda$ with $s\ne0$, the required $g$ sector has $k=-ls$. The left ground energy $-1/5$ is raised to zero by one internal boson or a fermion doublet at frequency $1/5$. The doublet gives the left Ramond contribution, and $g$ follows by level matching and $h$ invariance. If $y\in A\setminus E^*$, the left zero-momentum spinor ground instead has one surviving doublet since the four internal spin phases are all four nontrivial fifth roots and the shift selects a nontrivial one. In either case the doublet amounts to one internal left spin state after stripping the external doublet. There are two right internal spin states of each chirality.

**Extension theorem for $5\mid n$ and $y\notin E^*$.** Let $D_h^j$ be the cap groups, $I=1-\lambda_h$ for a faithful quantum character, and $B^j$ the free boundary groups. The circle is a mapping torus of a translation connected to the identity. Trivializing with a chosen path gives $B^j\simeq D^j\oplus D^{j-1}$. The exact disk sequence gives
$$
 0\longrightarrow D_h^j/I D_h^j\longrightarrow B^j
       \longrightarrow D_h^{j-1}[I]\longrightarrow0.             \tag{2}
$$
On the free part the determinant of $I$ is $\Phi_5(1)^2=25$. Thus the left group has order at least 25, the order of $B^j$. Equality forces $D_h^{j-1}[I]=0$ in both parities. No five-torsion survives in $D_h^j$, since any nonzero such subgroup would have a nonzero fixed vector on elements killed by five.

Consequently **each boundary class extends, but none with nonzero vacuum restriction extends by a flat RR class**. For any longitude convention the boundary label of interest has nonzero first component $\alpha_0$. Its lifts constitute one coset modulo $I D_h^0$ missing zero. This is a rational charge requirement at the cap, even though the distant theta is flat. On attaching an ordinary disk at the other pole, exactness of Mayer–Vietoris gives a class on the link, since the restrictions can be matched. The nonzero rational component is necessary on this link as well. An extension in the group says nothing yet about its energy, its local stress tensor or the availability of a dynamical carrier.

## 4. Why a nonsquare weight shift cannot replace it on this link

There is a different obstruction for **all** $5\nmid n$ on the link with just one fifth-order cone point. Here we additionally assume that forgetting $g$ gives the geometric parent torus family with ordinary NS-twisted K-theory and the nonzero order-five flat parent theta of [the link note](rr-link.md). No extra source intersects the link.

If a charge class on the link extended the vacuum, it would be torsion. Indeed both cap and ordinary disk groups and the boundary groups have rational rank zero by §3. So it has a flat lift, restricting to the unique vacuum lift. This remains flat on forgetting $g$. We can rule it out already on that parent.

Let $U$ be the integral generator on the base orbifold $\mathbb P(1,5)$ with integral $1/5$. Its circle bundle of unit class is $S^3$ with circle weights $(1,5)$. These normalizations follow from the unit sphere in the sum of the two weight lines over $BS^1$, whose Euler class is $5U^2$. Equivalently a section of the weight-one line has a single zero of weight $1/5$. Let $a=5y$ in **simple-root** coordinates. The prescribed Chern vector is $a U$ and the dual vector is $\beta U$, $\beta=-B^t a$ in the [triangular convention](rr-link.md). The quadratic obstruction is $\beta(a)U^2=-5n U^2=0$. The total torus bundle is smooth since some component of $a$ is a unit modulo five. An integral basis change reduces the Chern vector to $(d,0,0,0)$ for $d=\gcd(a_i)$ prime to five. The total space is then a product of $T^3$ with $S^3/C_d$ using the subgroup of the weighted circle. The action is free since $(5,d)=1$.

The parent flux is represented by $U\wedge\beta(\mathcal A)$ in normalized connection forms $\mathcal A$. Its pullback to $S^3\times T^3$ integrates on $S^3$ to $\beta(a)/5=-n$. This follows by integrating first on the ordinary fiber, with the degree $d$ of the cover included. Contributions with spectator one-forms are cohomologically trivial since $H^2(S^3)=0$. This calculation uses the specified pure flux and excludes independent internal fluxes.

On the cover the twisted K-groups at five vanish. The degree-three differential on the sphere is multiplication by $-n$, a unit, and the product with a torus gives copies in both parities. For the sphere computation see [Bouwknegt, Evslin and Mathai](https://arxiv.org/pdf/hep-th/0306062v2). Equivalently the flat groups on the cover have no five-primary part by the coefficient sequence. Restricting instead to a regular fiber pulls back the specified nonzero order-five theta by a torus covering of degree $d$, injective on five-torsion by transfer. This is a contradiction.

In particular $y$ equal to a first fundamental weight passes (1), but under these hypotheses the link cannot carry the vacuum with that endpoint flux. The obstruction does not test other link topologies, an additional brane crossing the link or a different RR theory.

## 5. A Lorentzian exterior at the specified angle

Here we check the angle and charge together in a two-derivative model, without imposing the missing RR core dynamics. Take the four-dimensional Einstein-frame action with integrand $R-2|d\phi|^2-e^{-2\phi}F_{\mu\nu}F^{\mu\nu}$. The dilaton C-metric of [Dowker et al. (2.4), (2.6) and §2.3](https://arxiv.org/pdf/hep-th/9309075v2) gives
$$
 ds_4^2=\frac{
 f(x)(G(z)dt^2-dz^2/G(z))+ f(z)(dx^2/G(x)+G(x)d\varphi^2)
 }{A_0^2(x-z)^2},
$$
$$
 f(x)=1+b x,\quad G(x)=1-x^2-p x^3,\quad
 e^{-2\phi}=f(z)/f(x),\quad F=q\,dx\wedge d\varphi,\quad
 q^2=pb/(2A_0^2).
$$
The six-dimensional string metric in the corresponding NS truncation is $e^{2\phi}ds_4^2+ds^2_{\mathbb R^2}$. Indeed the four-dimensional string-frame density after the Weyl change is $e^{-2\phi}(R+4|d\phi|^2-F^2)$ up to a divergence and the metric volume factor. With the same density in six dimensions the spectator equations in trace-reduced form are zero. Only one graviphoton direction is used, $F\wedge F=0$, and the external three-form can be set to zero at the level of the form equations. The truncation omits localized corrections.

Choose
$$
 r=\frac{1+\sqrt{21}}4,\qquad C=\frac{\sqrt{r^2+r+1}}r,\qquad
 B_0=r C,\qquad D_0=\frac{B_0 C}{B_0+C},\qquad
 p=\frac1{B_0+C-D_0}.
$$
The three roots are $-B_0,-C,D_0$. Take $-B_0<z<-C$, $-C<x<D_0$, $0<b<1/B_0$. The black and acceleration horizons are at $z=-B_0,-C$ respectively. Smoothness at $D_0$ sets the period $\Delta=4\pi/|G'(D_0)|$. The remaining angular fraction is
$$
 \frac{G'(-C)}{|G'(D_0)|}=\frac{B_0-C}{B_0+D_0}=\frac15.
$$
The metric is regular on the fivefold normal cover, also at the horizon in regular null coordinates. At the cone the induced Einstein tension from the deficit is $(1-1/5)/(4G_6)$, where $G_6$ denotes the six-dimensional Newton constant. The two horizons have different surface gravities since $|G'(-B_0)|/|G'(-C)|=(B_0+D_0)/(C+D_0)>1$. This solution gives no smooth two-bolt Euclidean creation instanton.

Let $L_F$ convert one unit of vector norm to flux of the action-normalized field. Choose $q=L_F |y|/((D_0+C)\Delta)$, align the field with $y$, and set $b=2A_0^2 q^2/p$. In vector periods the gauge potential regular at $D_0$ is
$$
 \mathcal B= y\frac{x-D_0}{D_0+C}\frac{d\varphi}{\Delta}.
$$
Every angular section carries flux $y$. The small meridian at $-C$ has integral $-y$ and on the local cover the gauge change removing the constant part has period $5y\in5E$. The spin lift is the unique order-five lift. This makes the local data compatible with the indicated orbifold vector bundle. For fixed flux one may let $A_0$ approach zero, keeping the angular fraction fixed. On compact scaled exterior regions the metric has scale $1/A_0$, the curvature in orthonormal components is $O(A_0^2)$ and $\phi=O(A_0^2)$. This suppresses smooth bulk corrections. It gives no small parameter for discarding states localized at the cone.

The axis runs outwards from a horizon. This is an accelerating exterior with a string extending to infinity, not initial data for a finite string joining a pair in an asymptotically flat end. In particular one cannot combine the small-deficit expansion of [the handle calculation](handle.md) with this fixed deficit by substitution.

## 6. Audit and open steps

[The sector check](checks/cones.py) works in ambient coordinates and tests all twists, shifts and the four independent readings. [The exterior check](checks/acceleration.py) verifies the algebraic root constraints and tests the full field equations at three rational points separately from the analytic use of the published metric. The RR conclusions use hypotheses about the charge theory, not just the sector enumeration.

The sharpest remaining issue for this construction is the physical meaning of the nonzero rational cap class in §3. Its realization may source twisted fields, change the tension or drive an instability. A source-free flat orbifold cone alone cannot settle that question. On the electric side, the [spin calculation](characters.md) is still a free-string statement. Neither a dynamical endpoint nor a physical exclusion follows from an ideal angular defect.
