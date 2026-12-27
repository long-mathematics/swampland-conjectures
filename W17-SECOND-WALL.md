# W17 · Linear cost for compensation on the unshifted wall

27 December 2026 · [Endpoint support](W17-ENDPOINT-SUPPORT.md) · [Singular caps](W17-CAPPED-EXIT.md) · [Differential source example](W17-DIFFERENTIAL-EXIT.md)

**Result.** Suppose the first gauge block retains its nonzero mixed class on one free lens annulus about an occupied site. An ordinary second $E_8$ connection asymptotic to the unshifted vacuum cannot cancel this class with sublinear Yang–Mills energy, **even if the orbifold sites are excised**. More generally the sum of its kinetic integral and the three-dimensional measure of any additional excised support is at least linear in the separation. The support can interrupt the gauge bundle. No fixed tube width, integer multiplicity or absence of holes is required.

The proof detects torsion with a three-dimensional Chern–Simons invariant. It uses an integral Bianchi condition on the free region. A real four-form equation alone would lose the obstruction. The estimate is a necessary condition for the listed carriers. It gives no kinetic comparison for an arbitrary microscopic source.

## 1. Precise hypotheses

In external $\mathbb R^3$ remove balls of a fixed radius $r_c>0$ about $0$ and $Le_3$. Call the exterior $M_L$. At one of the six charged sites of the [RR Wilson generator](W17-CHANGE-OF-LIFT.md) take a fixed free internal annulus

$$
 A=\{a<|y|<b\}/\mu_3,\qquad 0<a<b
$$

inside a flat quotient chart. Conjugating one complex coordinate changes the weights $(1,-1)$ to $(1,1)$, so a radial level is the round lens space $P_\rho=S^3_\rho/\mu_3$. Work in the product metric on $M_L\times A$. Fix a background-subtracted integral class $u$ of degree four defined throughout this product such that

$$
 \int_{S^2_r}u\ \in H^2(P_\rho;\mathbb Z)=\mathbb Z/3
 \quad\text{is nonzero},\qquad L/4<r<L/3 .                            \tag{1}
$$

The spheres are centered at $0$. For the prescribed first block this is the restriction of $\eta\,\beta\chi_m$, since the covering character on the lens space generates its flat line characters. The class may include other contributions extending over the product with zero mixed term. A smooth first gauge block there with the specified character suffices. Only its integral topology enters.

Let $Z$ be relatively closed in the product with locally finite three-dimensional Hausdorff measure. On its complement assume a smooth connection $A_2$ on a principal $E_8$ bundle with basic class $a_2$ satisfying

$$
 (u|_{Z^c}+a_2)=0\qquad\text{in }H^4((M_L\times A)\setminus Z;\mathbb Z).     \tag{2}
$$

A change of sign in front of $a_2$ is immaterial. For a smooth gauge compensator with no further carriers take $Z=\varnothing$. This case requires a smooth second block on the **whole free annulus for every exterior point**, with no assumption at its omitted centre. In the general case include all places of failure of the regular data in $Z$. This permits a three-dimensional brane support, portions thereof ending on singularities, and lower-dimensional singular sets.

Require the second block to tend to its **unshifted vacuum** at external infinity. Precisely, the holonomy along almost every Hopf fibre of almost every $P_\rho$ must tend to the identity in distance along almost every eventually unobstructed outward ray $t\theta$, $\theta\cdot e_3<0$, as $t\to\infty$. This applies whenever some ray tail times the fibre misses the support, even if an earlier segment met it. An asymptotically trivial connection suffices. There is no hypothesis on a branch of its holonomy near the ends.

**Theorem.** With fixed length units and invariant gauge norm there are $c>0$ and $L_0$ independent of the fields and $Z$ such that for $L\ge L_0$,

$$
 \boxed{\quad
 \int_{(M_L\times A)\setminus Z}|F_2|^2\,dV
     +\mathcal H^3(Z)\ \ge\ c L .
 \quad}                                                                 \tag{3}
$$

The constants can depend on $a,b,r_c$, and the gauge norm. The integral can be restricted to $r\in[L/4,L/3]$ together with the outward half-region $r\ge L/4,\ \theta\cdot e_3<0$ in this annulus. Only the portion of $\mathcal H^3(Z)$ in the stated shell is needed. For physical units, multiply each term by any fixed positive coefficient and rescale $c$. To infer a lower bound on total energy requires a uniform lower comparison with these measured terms, up to an allowable subtraction. In particular a positive tension bound on a geometric source suffices for its measure term. Singularities of dimension less than three contribute zero to this term.

## 2. One lens measurement

Choose a great circle in $S^3_\rho$ which is a Hopf orbit. Its projection $\gamma$ traversed once generates $H_1(P_\rho;\mathbb Z)=\mathbb Z/3$. A round hemisphere in a great two-sphere spanning the upstairs circle projects to a parametrized disk $D$ with oriented boundary $3\gamma$. We use integrals with pullback multiplicities. Rotate this pair by $g\in U(2)$. Write $S=S^2_r$ and suppress the rotation. Suppose $S\times D$ avoids $Z$.

Use any differential character refining $u$ on $S\times P_\rho$ and the basic differential characteristic class for $A_2$ where defined. Denote the respective normalized curvature four-forms by $Q_1,Q_2$, and their evaluations on $S\times\gamma$ by $h_1,h_2$ in $\mathbb R/\mathbb Z$. In particular $|Q_2|\le C|F_2|^2$ and $h_2$ is the normalized Chern–Simons invariant. By fibre integration the first character gives a line with connection of nonzero torsion first Chern class on $P_\rho$. Its difference from the flat line of the same class is a globally defined one-form modulo forms of integral periods. The flat line has holonomy $\pm1/3$ in turns, by the Bockstein isomorphism for this lens space. Hence by ordinary Stokes for that one-form,

$$
 h_1=\pm\frac13+\frac13\int_{S\times D}Q_1\pmod1 .
$$

By (2) the sum of the two differential characters is represented on the regular part of $S\times P_\rho$ by a global three-form $H$ modulo integral forms. It satisfies $dH=Q_1+Q_2$. Thus $h_1+h_2=\int_{S\times\gamma}H=\tfrac13\int_{S\times D}(Q_1+Q_2)$ modulo one. Subtracting gives

$$
 h_2=\mp\frac13+\frac13\int_{S\times D}Q_2\pmod1 .                      \tag{4}
$$

Here division by three was performed on real integrals of global forms. Dividing a congruence would introduce exactly the ambiguity that this proof needs to avoid. For the differential-character operations see [Bär and Becker](https://arxiv.org/abs/1303.6457). All spaces used here are on the free locus.

## 3. Selecting a disk and its holonomy

Write $E$ for the curvature integral and $M$ for the support measure in (3). Suppose $\lambda=(E+M)/L$ is small. Average independently in $r$ uniform on $[L/4,L/3]$, $\rho$ uniform in the middle third of $(a,b)$, and $g$ with normalized Haar measure. On $S$ put $U(x)=\operatorname{Hol}_{A_2}(\gamma_x)$ and $w(x)=d(1,U(x))$ in a bi-invariant metric. Put $S^-=\{x\in S:x\cdot e_3<0\}$. We can choose parameters such that $S\times D$ misses $Z$ and

$$
 e=\int_{S\times\gamma}|F_2|^2+\int_{S\times D}|F_2|^2\le C\lambda,
 \qquad
 \frac1{|S^-|}\int_{S^-}w^2\le C\lambda .                               \tag{5}
$$

For the integrals in $e$ use the ambient norm at the sampled points. Uniform averaging over rotations of a circle or disk bounds each expectation by $CE/L$ by transitivity, since the internal radii stay in a fixed compact range. Set the integrand equal to zero on $Z$ for this averaging step.

Here is the avoidance estimate. For almost every $r,\rho$ the intersection of $Z$ with $S\times P_\rho$ has one-dimensional Hausdorff measure with average at most $CM/L$ by the coarea inequality for the two radial coordinates. Projection to the lens factor does not increase intrinsic product length. For a set of length $m$ there the probability that $gD$ meets it is at most $Cm$. Indeed cover the set by balls of radii with total at most $C(m+\epsilon)$. For one ball of radius $h$, a hit has probability at most $Ch$ because the $h$-neighbourhood of the fixed projected disk has volume $O(h)$ and the centre is uniformly distributed under inverse rotation. Sum and let $\epsilon\to0$. The coarea inequality used here also follows by covering $Z$ in the shell with balls of radii $\delta_j$ at successively finer scales. Each ball meets level pairs of parameter area $O(\delta_j^2)$ and contributes at most $C\delta_j$ to a length cover of each slice, giving the bound by Fatou's lemma. This argument works without transversality.

Almost every choice of $\theta$ on the opposite hemisphere and of $\rho,g$ has the whole outward ray times its fibre disjoint from $Z$. In fact on compact exterior radial ranges the map to $(\theta,\rho,\text{Hopf base point})$ is Lipschitz and its image of $Z$ has zero five-dimensional measure. Use a countable exhaustion. Along such a ray, variation of holonomy by curvature gives

$$
 |\partial_t w(t\theta)|^2\le C\int_{\gamma_{t\theta}} |F_2|^2,\qquad
 w(r\theta)^2\le \frac1r\int_r^\infty t^2|\partial_t w(t\theta)|^2dt .
$$

The second inequality uses the vacuum at infinity. The first follows by parallel transport around the varied loop, taking the covariant derivative at its base point and using Cauchy–Schwarz. The distance is invariant under conjugation. Averaging gives the bound $CE/L$ for the expected hemispherical mean. Markov's inequality for both nonnegative quantities together with the avoidance probability $CM/L$ proves (5) for sufficiently small $\lambda$.

**Removing exceptional patches of large holonomy.** The hemisphere estimate alone is an area average. We need an unnormalized bound on the whole sphere. Write $z(x)=d(1,U(x)^3)$. The disk curvature inequality applied on each fibre disk and the variation formula along $S$ give

$$
 \|z\|_{L^2(S)}+\|dw\|_{L^2(S)}\le C\sqrt e .
$$

See [Chanillo and Van Schaftingen](https://arxiv.org/abs/1905.01869) for the holonomy estimate. Choose a fixed small $\delta>0$ so $z=3w$ on $w\le2\delta$ by the logarithm chart. Let $h_0$ be a smooth cutoff of $w$, zero below $\delta$ and one above $2\delta$. By (5) it vanishes on at least one quarter of $S$ for small $\lambda$. The two-dimensional Sobolev–Poincaré inequality with this zero set gives, uniformly under scaling of the round sphere,

$$
 \|h_0\|_2\le C\|dh_0\|_1
 \le C_\delta\|z\|_2\,\|dw\|_2\le C_\delta e .
$$

The middle step uses $z\ge3\delta$ throughout the transition. Compactness of the gauge group now gives $w\le z/3+C h_0$ and

$$
 \|w\|_{L^2(S)}\le C\sqrt e                                                     \tag{6}
$$

for $e\le1$. This excludes a large region switching to a different order-three flat holonomy at negligible mixed curvature cost. It does not assert a pointwise estimate on the original connection.

## 4. A uniform Chern–Simons estimate

**Lemma.** Let $A'$ be a smooth $E_8$ connection on $N=S^2_r\times S^1$ with $r\ge1$ and the circle length in a compact subinterval of $(0,\infty)$. Write $U$ for circle holonomy based at time zero, $\epsilon=\|F_{A'}\|_{L^2(N)}$ and $h=\|d(1,U)\|_{L^2(S^2_r)}$. For $\epsilon+h$ sufficiently small,

$$
 d_{\mathbb R/\mathbb Z}\big(\mathrm{CS}(A'),0\big)
 \le C(\epsilon^2+\epsilon h).                                           \tag{7}
$$

All constants and smallness thresholds are uniform in these geometries. The choice of invariant norm and basic integral normalization of Chern–Simons are fixed.

**Smoothing.** Use Yang–Mills heat flow $A(s)$ starting at $A'$ in flow temporal gauge, $\partial_s A=-d_A^*F_A$. Use smooth existence on each closed three-manifold by [Råde, *On the Yang–Mills heat equation in two and three dimensions*, J. reine angew. Math. 431 (1992)](https://www.digizeitschriften.de/download/pdf/243919689_0431/log10.pdf). No uniform smoothing theorem in the radius is needed. The energy identity gives

$$
 \|F_{A(s)}\|_2^2+2\int_0^s \|\partial_\sigma A\|_2^2d\sigma=\epsilon^2 .
$$

Choose $s\in(0,1]$ with $\|d_{A(s)}^*F_{A(s)}\|_2\le\epsilon$. Integrating the flow gives $\|A(s)-A'\|_2\le\epsilon$. Variation of the Chern–Simons invariant is bounded by $C\int_0^s\|\partial_\sigma A\|_2\|F_{A(\sigma)}\|_2d\sigma$. Variation of holonomy by the connection difference is bounded pointwise by the circle integral of that difference in norm. Consequently

$$
 d_{\mathbb R/\mathbb Z}(\mathrm{CS}(A(s)),\mathrm{CS}(A'))\le C\epsilon^2,
 \qquad \|d(U_s,U)\|_2\le C\epsilon ,
 \qquad \|F_{A(s)}\|_6\le C\epsilon .                                  \tag{8}
$$

To verify the last inequality, abbreviate $F=F_{A(s)}$. The integrated Weitzenböck identity on two-forms with the covariant Bianchi equation gives
$\|\nabla_{A(s)}F\|_2^2\le C(\epsilon^2+\|F\|_3^3)$
since the ambient curvature is bounded and the connection commutator contributes at most $C|F|^3$. The scalar Sobolev estimate on $|F|$ gives
$\|F\|_6^2\le C(\epsilon^2+\epsilon^{3/2}\|F\|_6^{3/2})$
by interpolation and the norm derivative inequality. Absorb by Young's inequality. The Sobolev constant with an $L^2$ term is uniform by a cover of fixed-radius normal balls of bounded overlap and bounded metric distortion. Summing local squared $L^6$ norms controls the global squared norm.

For **any fixed conjugacy class** $\mathcal C$ let $h_{\mathcal C}=\|d(U,\mathcal C)\|_2$. Holonomy variation and (8) show that

$$
 \|D_{A(s)|_{t=0}}U_s\|_p\le C\epsilon\quad(p=2,6),
 \qquad
 \|d(U_s,\mathcal C)\|_\infty\le C(h_{\mathcal C}+\epsilon) .           \tag{9}
$$

Here $t$ is the circle variable. The first inequality follows by integrating the mixed curvature transported along the circle. For the second, distance to a conjugacy class is invariant and Lipschitz, so its weak gradient is bounded by the norm of that covariant derivative. Apply the local two-dimensional $W^{1,6}$ estimate with the function controlled in $L^2$ on fixed-radius disks. This proves (8)–(9) independently of the identity branch assumption.

**Periodic gauge and transgression.** Take $\mathcal C=\{1\}$. By (9) the smooth logarithm $\phi=-\log U_s$ is defined everywhere for sufficiently small $\epsilon+h$. Use a period-one circle coordinate $t$, with the length absorbed in uniform constants. Choose a global frame on the base at $t=0$, possible because $E_8$ is simply connected. Parallel transport followed by the correcting exponential gives a smooth periodic frame with connection $B(t)+\phi\,dt$, since the exponential cancels the monodromy. Then
$\|\phi\|_2\le h+C\epsilon$,
$\|\phi\|_\infty\le C(h+\epsilon)$
and $\|D_{B(0)}\phi\|_2\le C\epsilon$ by conjugation equivariance and bounded derivative of the logarithm. With $F_t$ denoting the mixed curvature,

$$
 \partial_t B=F_t+D_{B(0)}\phi+[B-B(0),\phi] .
$$

Integration from zero and Grönwall in the base $L^2$ norm give $\sup_t\|B(t)-B(0)\|_2+\|\partial_t B\|_{L^2(N)}\le C\epsilon$. In this frame the Chern–Simons integral, modulo integers and with the fixed basic pairing, is the integral in $t$ of the base integral of

$$
 2\langle\phi,F_{B(t)}\rangle-\langle B(t)\wedge\partial_t B(t)\rangle .
$$

This follows by expanding the cubic formula and integrating by parts on the closed base. In the second term subtract $B(0)$ from $B(t)$ by periodicity. Cauchy–Schwarz bounds the result by $C(\epsilon h+\epsilon^2)$. Together with (8) this proves (7).

## 5. Conclusion and physical scope

On the selected $S\times\gamma$, (5)–(6) give $\epsilon+h\le C\sqrt e$. Therefore (7) gives $d_{\mathbb R/\mathbb Z}(h_2,0)\le Ce$. But (4) bounds that distance below by $1/3-C'e$. For sufficiently small $\lambda$ the two inequalities are incompatible. This proves (3).

Several features of the hypotheses matter.

* The primary wall class stays fixed on the free lens annulus. If the first gauge bundle itself ceases to supply that class, its topology and its asymptotic Wilson branch require a separate argument.
* The second block is tested in its actual RR vacuum at infinity. A flat nonidentity Wilson line paired with an external Dirac flux can already produce nonzero torsion with bounded exterior energy, as the [differential example](W17-DIFFERENTIAL-EXIT.md) shows. The hemisphere selection and (6) exclude such an initially shifted second block.
* An independent diffuse differential source can violate (2) on the entire annulus. The [prescribed capped source](W17-CAPPED-EXIT.md) was allowed precisely such freedom. An ordinary unshifted second gauge block governed by its curvature integral cannot reproduce that escape at bounded cost, even in the presence of extra thin supports with sublinear mass. The smooth two-block test at the [normal four-sphere](W17-CAPPED-EXIT.md) uses a different link and a more specific cap.
* No field equation is imposed on the original connection. Heat flow is only an auxiliary argument on a three-dimensional slice. A microscopic existence theorem for endpoints, a kinetic comparison for the interacting theory and the possible effect of further singular or flat sectors remain open.

AI-generated research note. Internal checks only.
