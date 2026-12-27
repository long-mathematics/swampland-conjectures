# W17 · A four-sphere obstruction and two sharp source-energy tests

27 December 2026 · [Endpoint support](W17-ENDPOINT-SUPPORT.md) · [Differential exterior](W17-DIFFERENTIAL-EXIT.md) · [Audit](W17-CHANGE-AUDIT.md)

**Question.** Can the gauge field actually end on a wrapped singular core? In the Reece–Rudelius (RR) product geometry the two gauge factors cannot simply supply opposite Yang monopoles at that core. Their instanton numbers obey **different congruences modulo three**. We derive the required source period and construct capped pairs in an enlarged variational class allowing a prescribed compensating differential character. In that class we obtain necessary and sufficient conditions on its local cost for bounded energy at arbitrarily large separation.

This is a singular, off-shell existence theorem in a specified model. The extra source is freely assignable subject to the conditions below. The cap comes with a nonzero gauge residue and an equal source residue. We have no derivation of that source as a localized quantum state.

## 1. Why the other wall cannot cancel the charge by itself

Use the product of external $\mathbb R^3$ and $Y=T_1\times T_2$ with $G=\mathbb Z/3$ acting by weights $(1,-1)$ on $Y$. Use the [Wilson character and root $m$](W17-CHANGE-OF-LIFT.md). Consider one magnetic end at $x=0$ with singular sheets

$$
 Z_\pm=\{0\}\times\{f_\pm\}\times T_2,
$$

the two fibres selected by the root line. In its ball assume smooth equivariant gauge bundles on the complement of these sheets. Require the first block on an exterior $S^2\times Y$ to have the mixed class $\eta\,\beta\chi_m$. Here $\int_{S^2}\eta=1$. The second block has the RR trivial isotropy at the nine sites. Keep the product tangent bundle. Use the basic integral classes giving the half-norm polynomial on the two gauge tori, so the real representatives add in the Bianchi equation. All periods here are on the cover. Reversing the magnetic end reverses the signs of the mixed terms.

At a fixed point of $T_2$ take a small normal four-sphere to $Z_i$, $i=+,-$. This is the unit sphere of $\mathbb R^3\oplus\mathbb C_1$ up to scaling, with fixed two-sphere at vanishing complex coordinate. Write $N_{a,i}$ for the ordinary integral of the basic class of block $a$ on the four-sphere. Choose the orientations from the external orientation and the complex normal line. Then

$$
 \boxed{\quad N_{1,+}\equiv1,\quad N_{1,-}\equiv-1,\quad
             N_{2,\pm}\equiv0\pmod 3 .\quad}                                   \tag{1}
$$

All three assertions are congruences. A simultaneous sign change is possible with reversed characteristic-class convention.

**Proof.** For this sphere the degree-four equivariant group splits as $H^4(BG;\mathbb Z)$ plus the free class $\tau$ of a fixed point, normalized by ordinary integral one. Indeed delete that point. Its complement contracts equivariantly to the opposite pole, and the relative group is given by the oriented Thom class of the tangent representation. Pullback from $BG$ splits restriction to the opposite pole. The restriction of $\tau$ to the fixed sphere is

$$
 \eta\,y,\qquad y=c_1(\mathbb C_1)\in H^2(BG;\mathbb Z).
$$

This is the ordinary point class on the fixed sphere times the Euler class of the moving normal line, by multiplicativity of the Thom class. Thus the mixed coefficient on the two-sphere is the four-sphere number reduced modulo three. The fixed two-sphere can be moved radially to the exterior linking sphere at that internal site. The first mixed coefficient there is $+1$ or $-1$ by the root pairing. Trivial isotropy makes the second block over the fixed sphere the pullback of an ordinary bundle on $S^2$, with no mixed coefficient. This proves (1). As an independent check, with trivial isotropy the second bundle on the four-sphere descends to the coarse quotient, again a four-sphere, and the quotient map has degree three. The integer normal periods are locally constant along each connected sheet by moving the normal spheres. The restriction therefore applies to **every** point of the sheet, including its free part.

For the ordinary product tangent bundle any gravitational characteristic form of degree four has zero ordinary period on each of these spheres, since the bundle extends across the disk. This argument uses no reflection symmetry of the metric. In the Bianchi equation on the regular complement write

$$
 dH=Q-J,\qquad Q=Q_1+Q_2+Q_{\mathrm{grav}},
$$

with the indicated integral gauge normalization. If $H$ is a global three-form there and $J$ is a smooth closed four-form there, it follows that

$$
 \int_{S^4_b} J=N_{1,i}+N_{2,i}\ne0                                      \tag{2}
$$

on every sufficiently small normal sphere. In particular the ordinary two-block cancellation with charges $(1,-1)$ fails at such a core. Yang monopoles ending fivebranes and the pair of opposite instanton numbers are familiar from [Bergshoeff, Gibbons and Townsend](https://arxiv.org/abs/hep-th/0607193) and [Kaidi, Tachikawa and Yonekura, §2.3.2](https://arxiv.org/abs/2411.04344). The obstruction here uses the RR isotropy and the specified wrapped geometry. It leaves their unorbifolded constructions intact. An additional singular set crossing the normal spheres, a different isotropy, an altered gauge group, or a change of tangent topology would require a new calculation.

## 2. Two tests on the compensating sector

Put two opposite ends at $0,L$ on an axis with fixed cap radii $r_c$ and $L>4r_c$. Use the product cover and divide integrals by three to get quotient units. At each end use the two sheets and bundle data of §1, with the appropriate sign. The gauge fields and the forms are smooth away from the sheets. Require the Bianchi equation and the following additional **exterior measurement**. On almost every sphere of radius $r_c<r<L/2$ around each end require

$$
 \left|\int_{S^2_r\times D_i\times\{v\}} J\right|\ge1                        \tag{3}
$$

for fixed small disjoint disks $D_i\subset T_1$ about $f_i$, for almost every $v\in T_2$. The integral uses tangential pullback. For instance the [product differential source](W17-DIFFERENTIAL-EXIT.md) has signed unit periods there. This is a real flux requirement on the source in addition to an integral characteristic class. Torsion in absolute cohomology alone does not imply (3). The lower bound below also works if only a uniformly positive lower bound on the integral of $|J|$ over the whole link is given.

There is a useful way to check (3). Keep $v$ fixed and remove a tiny normal ball from $B^3_r\times D_i\times\{v\}$. Stokes for $J$ gives the oriented balance

$$
 \int_{S^2_r\times D_i}J
  -\int_{B^3_r\times\partial D_i}J=N_{1,i}+N_{2,i},
$$

where the minus sign comes from the three external dimensions. Thus vanishing net flux through the side boundary implies (3) and a strict uniform bound below one on its absolute value suffices for a positive lower bound. Transport between the two columns can invalidate this inference.

Take a finite, nonnegative, nondecreasing convex function $\Phi$ with $\Phi(0)=0$. Use fixed units and any fixed positive coefficients on the three terms in

$$
 \mathcal E_L=\int \left(|F|^2+|H|^2+\Phi(|J|)\right)dV .                   \tag{4}
$$

Here $|F|^2$ counts the two gauge blocks. The model has a fixed flat metric. We allow arbitrary compensating differential characters $\check J$ with curvature $J$ such that
$\Delta\check a-\check J=\iota(H)$
on the regular complement, using the [vacuum subtraction and conventions here](W17-DIFFERENTIAL-EXIT.md). We charge no separate energy on the sheets, for the choice of character, or for a microscopic localized field. This is an enlarged class of sources.

**Theorem.** In this class there exist configurations with $\sup_{L>4r_c}\mathcal E_L<\infty$ if and only if

$$
 \boxed{\qquad
   \int_1^\infty \frac{\Phi(s)}{s^{9/4}}\,ds<\infty,
   \qquad
   \int_0^1 \frac{\Phi(s)}{s^{5/2}}\,ds<\infty .
 \qquad}                                                               \tag{5}
$$

The first condition already follows from the local hypotheses of §1 and finite energy at one end. The second is necessary under (3). The upper construction works even if the exterior support of the source curvature is required to have shrinking angular aperture far from both ends.

**Lower bounds.** From (2) the integral of $|J|$ on every small normal four-sphere is at least one. Jensen and integration in the normal radius $b$, followed by integration over the sheet, bound the cost below by a positive constant times

$$
 \int_0^\delta b^4\Phi(c b^{-4})\,db .
$$

The substitution $s=c b^{-4}$ gives the high-density integral in (5), up to constants and a finite interval. For the other bound, integrate (3) in the spectator coordinate. This bounds the integral of $|J|$ on the whole link from below by a fixed positive constant. The link has volume proportional to $r^2$. Hence the cost on the disjoint shells is bounded below by a positive multiple of

$$
 \int_{r_c}^{L/2} r^2\Phi(c' r^{-2})\,dr .                               \tag{6}
$$

Let $L$ tend to infinity and use $s=c' r^{-2}$. This gives the low-density integral in (5). No assumption about the angular shape was used. In both substitutions any positive multiplier in the argument gives the same integrability test.

## 3. A cap with the correct equivariant clutching

We give the construction to show that (5) suffices. Start on the exterior with exactly the Dirac pair, flat internal connections, $\check J$ and $H$ of [the differential matching note](W17-DIFFERENTIAL-EXIT.md). Keep the second block in its vacuum. The external Thom form has integral $+1$ or $-1$ on every sphere enclosing just the specified end. The internal curvature has unit signed disk integrals. Thus (3) holds. The choice of width far from both ends is given in §4.

Near one end use $x=(z,t)\in\mathbb C\times\mathbb R$ with $t>0$ toward the other end. Let $w$ be the coordinate on $T_1$. Choose $0<a\ll r_c$ and let $g$ be the [Paper II root map](papers/heterotic-fivebranes.tex),

$$
 g=\frac{1}{\sqrt{|z|^2+|s|^2}}
      \begin{pmatrix}z&s\\-\bar s&\bar z\end{pmatrix}
       \quad\text{in }SU(2)_m .
$$

Here $s$ is the equivariant root-line section with local expressions $w-f_+$ and $\overline{w-f_-}$ in local flat coordinates, multiplied by a cutoff in $|z|$ equal to one near zero and zero near $a$. The map is defined off the two zeros in the four transverse coordinates. It transforms by conjugation in parallel frames and equals the coroot loop at the rim. Use the inverse transition if needed to select the end sign.

In an external ball use two patches, always taking the product with the spectator torus.

* The outer patch omits the closed half-sheets $t\ge0,\ z=0,\ w=f_i$.
* The inner patch is $t>0,\ |z|<a$ with all internal points included.

They cover the complement of $Z_+\cup Z_-$. Glue the two vacuum bundles by $g$ on the overlap, in the convention that the pure gauge in the inner frame corresponds to the vacuum in the outer frame. On a sphere $|x|>2a$ we may use the inner frame on just the north pole disk and the outer frame on its complement with a collar. The transition on that collar is exactly $\exp(i m\theta)$ up to sign. This proves that the bundle is isomorphic throughout a fixed annulus to the exterior Dirac bundle, including its internal equivariance. The other Dirac centre has trivial bundle on this ball and adds a smooth bounded field. The signs can be chosen independently at the two ends. No second copy of the clutching is added to the Dirac field.

Here is an explicit connection in this bundle. Near each zero let $u^2=|z|^2+|w-f_i|^2$. Fix a small $\kappa>0$ so that $u<\kappa t$ in the ball lies inside the linear coordinate regions and away from the rim. In the inner frame take the pure gauge of $g$, multiplied inside each such cone by a smooth profile $h(u/(\kappa t))$ equal to its argument squared near zero and one from argument one onwards. In flat frames the Maurer–Cartan form of the linear normalized map is a linear numerator divided by $u^2$. The profile makes the result smooth for $t>0$ including $u=0$. In the outer frame use its transform on the overlap and the vacuum elsewhere. The support of the change in that frame shrinks to the omitted points as $t\downarrow0$, so it extends smoothly to the rest of $t=0$. In the inner ball the construction is homogeneous in the five normal coordinates wherever the curvature is nonzero. For $b=(t^2+u^2)^{1/2}$ it gives

$$
 |F|\le C b^{-2},\qquad |Q|\le C b^{-4} .                               \tag{7}
$$

On a small normal four-sphere the two frames are related around the north pole by the normalized linear map on a three-sphere. Its degrees are opposite units at the two zeros. This gives the minimal residues in (1) by the index-one root embedding. It also follows from integrating the transgressed second Chern form. One can choose the orientations by matching the exterior, since (1) distinguishes the two possible signs of a unit charge.

On a fixed annulus, for instance $r_c/2<|x|<r_c$, interpolate connections with a smooth radial cutoff in the common bundle, keeping the exterior connection near the outer boundary. Use the standard local monopole frames with the chosen transition and a smooth potential for the distant centre there. The change of scale from this ball to the other centre gives a uniformly bounded contribution to the potential and its derivatives on the ball for $L>4r_c$. For example use radial gauge for that smooth distant field. Thus the interpolation has uniformly bounded curvature on the annulus. Keep the exterior width constant near the cap and extend the exterior three-form a little inward by its same formula. Cut $H$ off to zero within the annulus.

Now set on the whole regular complement

$$
 \check J=\Delta\check a-\iota(H),\qquad J=Q-dH .                        \tag{8}
$$

This agrees *as a differential character* with the prescribed exterior by the product calculation there. Near the sheets $J=Q$ and $H=0$. Both $Q$ and $J$ are locally integrable by (7). The Bianchi identity holds distributionally across the sheets as well, since their difference vanishes in a neighbourhood there. Individually they have equal magnetic residues in their current derivatives. Neither has been extended as a smooth closed four-form through a charged sheet. In particular (8) is a choice of source in the enlarged model, not an equation of motion producing it.

By (7) the gauge energy near a sheet is bounded by a constant times $\int_0^\delta b^4 b^{-4}db$, and the source cost by a constant times $\int_0^\delta b^4\Phi(C b^{-4})db$. The latter is finite by (5). The remaining bounded regions of the caps have uniformly bounded cost. This fills the excised balls up to the specified singular sheets with finite **integrated** cost. The curvature at each charged sheet is unbounded.

## 4. Spreading the exterior and sharpness

Use the [external Thom form](W17-DIFFERENTIAL-EXIT.md) with width $l(t)$, fixed in cap collars. Write $d=\min(t,L-t)$ between the two centres. If $l'$ is bounded, then the pointwise sizes of $J$ and $H$ are at most $C l^{-2}$ on a section of external area at most $C l^2$. This includes all the mixed components from the pullback by $z/l(t)$. With $l$ comparable to $1+d$ the integral of $|H|^2$ is bounded and the exterior source cost is bounded by a constant times

$$
 1+\int_1^\infty t^2\Phi(C t^{-2})\,dt ,
$$

finite by the second test in (5). Smooth the midpoint by using $t(L-t)/L$ in place of $d$ away from the collars. This function is between $d/2$ and $d$ with derivative bounded by one. The Dirac gauge energy is uniformly bounded in this exterior regardless of width.

For shrinking angular aperture, let $D(u)\ge1$ tend to infinity as slowly as necessary, smooth and nondecreasing with $uD'(u)$ bounded. Outside fixed collars use

$$
 u=1+t(L-t)/L,\qquad l(t)=c\,u/D(u)
$$

with a fixed small $c>0$. Then $l'$ is bounded independently of the slow growth and $l(t)/(1+d)\to0$ as $d\to\infty$. In particular the curvature support occupies a shrinking angular region on distant links. To see that one can keep both integrals bounded, take $D=1$ initially. Choose $R_k$ tending to infinity with $R_{k+1}>4R_k$ so large that

$$
 \int_{R_k}^\infty
 \left[
    t^2\Phi(C_0(k+1)^2/t^2)+(k+1)^2/t^2
 \right]dt<2^{-k}.
$$

Here $C_0$ absorbs the fixed profile, width and derivative bounds. For each $k$ the integral converges by (5). Increase $D$ from $k$ to $k+1$ smoothly on $[R_k,2R_k]$ and hold it fixed until the next increase. For $1+d$ in $[R_k,R_{k+1}]$ one has $D(u)\le k+1$, $u\ge(1+d)/2$. Bounding support area by $C(1+d)^2$ for the source term and using $C/l^2$ for the section integral of $|H|^2$ gives a summable bound by construction. The initial compact range costs a uniform constant. Widths and collars for bounded separations can be kept fixed and small. This proves sufficiency, including the aperture assertion.

## 5. Consequences and physical limits

| Cost of the prescribed source | Charged core | Bounded pair cost as $L\to\infty$ |
| --- | --- | --- |
| $\Phi(s)=s$ | Finite | Excluded by (6), at least linear |
| $\Phi(s)=s^2$ | Infinite | Bounded on the exterior alone |
| $\Phi(s)=s^p$, $p\ge1$ | Finite exactly for $p<5/4$ | The exterior requires $p>3/2$, so no single power passes both |
| $\Phi(s)=\sqrt{1+s^2}-1$ | Finite | Bounded including the singular caps |

The last example is a positive convex function, quadratic at small amplitude and asymptotically linear at large amplitude. We use it as a counterexample to a deduction from the specified charges and generic positivity or convexity. It is **not** an effective action derived for the RR compactification. A power at either borderline in the table gives a logarithm in the corresponding radial test. For a linear source cost the matching linear upper order follows already with fixed width in the exterior and the same caps.

**Removing the exterior measurement.** Without (3) or a replacement, the first integral in (5) alone is necessary and sufficient for a uniformly bounded pair in this enlarged class. Indeed keep the same capped gauge field but set $H=0$ and $\check J=\Delta\check a$ everywhere on the regular complement. Then $J=Q$ vanishes outside the caps because the Dirac curvature is purely external. Inside the caps the same high-density bound applies. The exterior differential source is flat with a nonzero torsion characteristic class. It has zero cost in (4), even with a linear price on its curvature. Its side flux in each cap accounts for the missing period in (3). This variant illustrates the strength of allowing a free choice of the flat part of a source. It does not describe a localized physical compensator.

The gauges in this construction have the nontrivial compact first-block class. The **total** class after including the freely chosen source vanishes, as it must for (8). This is consistent with the [endpoint extension theorem](W17-ENDPOINT-SUPPORT.md). The model includes neither the charged localized fields needed to supply a joint lift at the six sites nor the action of a seven-plane charge-changing event. The gauge field is a trial field. A microscopic source could have a quantized geometric mass, an additional fixed-plane action, or no admissible state at all. A singularity of the metric or dilaton could change both energy integrals. The construction therefore resolves the two energy tests for this enlarged model only. It does not settle physical confinement.

AI-generated research note. Internal checks only.
