# W17 · How much wall curvature is needed to move the centre twist?

27 December 2026 · [Change of lift](W17-CHANGE-OF-LIFT.md) · [Stationary fields](W17-WALL-CONE.md) · [Audit](W17-CHANGE-AUDIT.md)

**Main result.** The wall has four internal directions normal to a fixed site. The corresponding trace problem has a sharp threshold. A nontrivial lifted meridional holonomy can be realized with arbitrarily small bulk cost even measuring $|F|^4$, $|DF|^2$ and $|F|^4\log^3(2+|F|)$. Every power strictly above four, or an increase of the logarithm exponent strictly above three, gives infinite cost. The lower bounds allow all $E_8$ fields, with no reduction of the bulk connection to a Cartan. The cheap fields require curvature growing faster than any fixed power of inverse distance. They do not solve the source-free Yang–Mills equation.

This threshold concerns the **ten-dimensional wall**. The earlier power-two threshold concerned a two-dimensional cost added to seven-plane magnetism. Here the latter magnetism can be absent after a change of boundary lift.

## 1. Which holonomy survives a change of gauge?

Use the six normal coordinates $X=(z,w_1,w_2)\in\mathbb C^3$ at an occupied site, with $z$ external and
$\gamma X=(z,\omega w_1,\omega^{-1}w_2)$. Put $G=\langle\gamma\rangle$. Work on the punctured ball in the restriction of the vacuum equivariant $E_8$ bundle. In a parallel frame its isotropy is $a=\exp(2\pi i S/3)$, $S=S_0\pm S_1$, with connected centralizer $K=SU(9)/\mu_3$. The fixed circle $C_b$ on a sphere of radius $b=|X|$ lies at $w=0$.

An invariant connection restricts there to a Lie-algebra-valued one-form for $K$. Lift parallel transport from the identity to $SU(9)$ in the given frame and call its endpoint $U_b$. In the example $U_b$ is a nontrivial scalar of order three, despite its trivial image in $E_8$. The estimates below need only

$$
 d_{SU(9)}(1,U_b)\ge d_0>0\qquad(0<b<b_0).
 \tag{1}
$$

**Frame lemma.** An equivariant gauge transformation on the whole sphere restricts on $C_b$ to a loop lifting to a closed loop in $SU(9)$. Consequently (1) is gauge invariant under these transformations.

To see this, form the mapping torus of the gauge transformation on the sphere. Slant its basic integral $E_8$ class in degree four by the mapping circle. The result lies in $H^3_G(S^5;\mathbb Z)=0$, by the sphere bundle sequence over $BG$ ($H^3(BG;\mathbb Z)=0$). On the fixed circle, a loop in $K$ is homotopic to a torus cocharacter $m'$. There the mapping torus is a torus bundle with one class $m'$ on the two ordinary circles and fixed isotropy $S$ on $BG$. The half-norm polynomial gives the slant term

$$
 (m'\cdot S)[d\theta/(2\pi)]\, y
 \quad\text{in}\quad H^3(C_b\times BG;\mathbb Z)=\mathbb Z/3 ,
$$

where $y$ is the weight-one class. The functional $m'\mapsto m'\cdot S\bmod3$ identifies $\pi_1 K$ with $\mathbb Z/3$ by [the index-three lattice calculation](W17-DEFECT.md). Hence the loop is null in $\pi_1 K$. A change of frame only on the fixed circle need not have this property. This is precisely the distinction used in [the replacement of the seven-plane charge](W17-CHANGE-OF-LIFT.md).

## 2. A trace estimate on the unit five-sphere

Write $C=C_1$ and $s(x)=\operatorname{dist}(x,C)$. In this section $F$ denotes tangential curvature on the **unit** sphere. For a smooth equivariant connection satisfying (1), either $\|F\|_{L^4}$ is bounded below by a positive constant, or

$$
 \int_{S^5}(1+s^{-3})|F|\,dV\ge c(d_0)>0 .
 \tag{2}
$$

Here and below constants absorb the fixed norm comparison on the embedded algebra.

**Small gauge and equivariance.** We give details because using arbitrary $E_8$ frames at the circle could destroy the test. For sufficiently small $L^4$ curvature there is a smooth small Coulomb form $B$ with $d^*B=0$ and $\|B\|_{W^{1,4}}\le C_0\|F\|_4$. One can use [Feehan, Theorem 1 and Corollary 2](https://arxiv.org/abs/1906.03954) in the isolated flat case. Here is also a compactness argument avoiding a uniform linear estimate near a general flat moduli space. If curvatures tend to zero, Uhlenbeck weak compactness at $4>5/2$ gives, up to frames and subsequence, a weak $W^{1,4}$ limit and strong $L^8$ convergence to a flat connection. The sphere is simply connected, so use its parallel framing. Cut down to Coulomb gauge for the small $L^8$ form by the implicit function theorem on mean-zero $W^{1,8}$ gauge parameters. The linearization is the scalar Laplacian to mean-zero $W^{-1,8}$ and $8>5$. This gives $B$ small in $L^8$. The Hodge estimate with $H^1(S^5;\mathbb R)=0$ gives

$$
 \|B\|_{W^{1,4}}\le C_0(\|F\|_4+\|B\|_8^2).
$$

Absorb by Sobolev embedding into $L^8$. Regularity follows by elliptic bootstrapping the gauge equation from the original smooth form, first gaining $W^{2,4}$ for the gauge map from its first derivatives in $L^8$, then using $W^{1,4}\subset L^{20}$. The argument by sequences gives uniform smallness for all sufficiently small curvatures.

In the new frame the rotation acts by a gauge map $g$ between $B$ and $\gamma^*B$. This map is constant. In a faithful orthogonal representation its first derivative has form $dg=gB_1-B_2g$ for the two Coulomb forms in suitable order. Apply the divergence and test against $g-\bar g$ with $\bar g$ its matrix average. The divergence terms of both forms vanish, so Hölder and Sobolev–Poincaré give

$$
 \|dg\|_2^2\le C_1\|B\|_5\|dg\|_2\|g-\bar g\|_{10/3}
 \le C_2\|B\|_5\|dg\|_2^2 .
$$

Smallness forces $dg=0$. Normalize the framing change to be the identity at one fixed point by a constant rotation. Then the new lift of the generator is exactly $a$ everywhere. The framing change is equivariant, so the frame lemma applies. In particular the length bound on the lifted transport gives $\int_C |B|\ge c_0d_0$.

**Trace.** Use $B=\Delta^{-1}d^*(F_B-B\wedge B)$ for the Hodge Laplacian on one-forms. Its order-minus-one kernel has size $O(1+\operatorname{dist}(x,y)^{-4})$, by the local Green parametrix in dimension five. Integrating this kernel in $y$ on the circle gives $O(1+s(x)^{-3})$, by integration of $(s^2+t^2)^{-2}$ along a short arc. The weight belongs to $L^{10/9}$ since the circle has codimension four. Hence the term in $|B|^2$ contributes at most $C_3\|B\|_{20}^2=O(\|F\|_4^2)$. Absorb it in the transport lower bound to obtain (2).

## 3. The sharp lower bounds

Put $\Psi_\beta(t)=t^4\log^\beta(e+t)$ in fixed length units. The following estimates apply on the cover and hence on the quotient, after the volume factor.

* If $\beta>3$, then $\int_{S^5}\Psi_\beta(|F|)\ge c_\beta>0$ under (1).
* At exponent zero, even when the $L^4$ norm is small, there is a quantitative cost in terms of the maximum $M=\sup_{S^5}|F|$,

$$
 \int_{S^5}|F|^4\ \ge\ \frac{c}{\log^3(e+M)} .
 \tag{3}
$$

For the first assertion suppose the integral tends to zero. Far from the circle the left side of (2) tends to zero. In a small tube $s<\delta$, the part with $|F|\le s^{-1/2}$ costs at most $C\sqrt\delta$ in (2). On the rest $\log(e+|F|)$ dominates $\log(1/s)$, so Hölder bounds the singular weighted integral by a constant times

$$
 \left(\int\Psi_\beta(|F|)\right)^{1/4}
 \left(\int_0^\delta\frac{ds}{s\log^{\beta/3}(1/s)}\right)^{3/4}.
$$

This contradicts (2) exactly in the indicated range. For (3) take $\delta=c'/(1+M)$ with $c'$ small. The inner tube costs at most $C M\delta$ in (2). On its complement Hölder gives $C\|F\|_4(1+|\log\delta|)^{3/4}$. This proves (3).

On a link of radius $b$ the unit-sphere curvature is the pullback and is bounded in size by $b^2|F_{\mathrm{ambient}}|$. The volume rescales by $b^5$. We obtain, for $0<2b<\min(b_0,1)$,

$$
 \begin{aligned}
 \int_{b<|X|<2b}\Psi_\beta(|F|)\,d^6X
   &\ge c_\beta b^{-2}\qquad(\beta>3),\\
 \int_{b<|X|<2b}|F|^4\,d^6X
   &\ge c b^{-2}\log^{-3}(e+4b^2\sup_{b<|X|<2b}|F|).
 \end{aligned}
 \tag{4}
$$

For $p>4$ the unit-sphere bound for $L^p$ follows by domination of any fixed $\Psi_\beta$ above threshold on large values and Hölder on small values. It gives a shell lower bound $c_p b^{6-2p}$. In particular finite fourth-power cost requires superpolynomial peaks. More precisely if the fourth-power integral on the shell is $K_b$, the logarithm in (4) is at least $c b^{-2/3}K_b^{-1/3}$. A bound on curvature by any fixed inverse power of $b$ makes the sum of fourth-power costs diverge.

## 4. A simultaneous nine-site construction at the endpoint

Let $r=|z|$, $u=|w|$ in product flat frames about the fixed sites. Use the global Cartan $m$ of the [lift calculation](W17-CHANGE-OF-LIFT.md). Fix a smooth function $h_0(r)$ zero for $r<R$, one for $r>2R$, obtained by dilation of one fixed profile. In disjoint internal balls of fixed radius $\delta<1$ introduce

$$
 s=\log(\delta/u),\qquad
 L(r)=N+r^{-1},\qquad
 b(r,u)=G_0\!\left(\frac{\log(1+s)}{L(r)}\right),
 \qquad N\ge2 ,
$$

where $G_0$ is smooth from zero to one, identically zero up to argument one and one from argument two onwards. Set $b=0$ outside the ball and $b=1$ on its centre line for $r>0$. With the sum over disjoint balls put

$$
 h=h_0+(1-h_0)\sum_f b_f,\qquad
 A=A_{\mathrm{vac}}+m h\,d\theta .
 \tag{5}
$$

Use all nine balls so the restriction is exactly $m\,d\theta$ at every fixed site for $r>0$. The three zero-character sites do not need a change of lift. Their extra singularities in this simple formula carry no required winding. They can instead be left out if only the six occupied traces are prescribed. At a zero-character site the particular $m$ is a root of the centralizer and gives a contractible loop in its root $SU(2)$.

The field is equivariant, smooth off the isolated origins, identically vacuum near each point $z=0,w\ne0$ locally in the internal balls and pure gauge on $r>2R$. It has the same exterior winding as [the wall family](W17-WALL-SPREADING.md). There is no term at an axis away from the origins. Its curvature is $m\,dh\wedge d\theta$, with zero Pontryagin form. At the fixed trace the lifted meridian is the required centre element for either sign. The localized joint vacuum is taken in the exterior lift as specified [here](W17-CHANGE-OF-LIFT.md). A regulator that instead requires a smooth nine-block field in the interior lift all the way through the origin would exclude (5).

On the entire open normal space, per longitudinal volume, define the nonnegative diagnostic

$$
 \mathcal E=\int\left(|F|^2+|DF|^2+|F|^4\log^3(e+|F|)\right)d^6X .
 \tag{6}
$$

All lengths and coefficients are expressed in one fixed system of units. The infimum of (6) for the prescribed meridians and exterior winding, allowing the punctures, is **zero**. It is not attained, by (2). This controls the same infimum for any finite positive linear combination of the three terms. The choice of these norms tests sensitivity to a regulator. We make no identification of (6) with the exact heterotic effective action.

**Proof.** For fixed $R$, first send $N\to\infty$. In the support of a bump the internal radius is at most
$u_{\max}=\delta\exp(1-e^L)$. Wherever a derivative of $G_0$ occurs,
$e^L\le1+s\le e^{2L}$. We have

$$
 |b_r|\lesssim r^{-1},\quad |b_{rr}|\lesssim r^{-2},
 \quad |b_u|+r|b_{ru}|\lesssim [u(1+s)L]^{-1},
 \quad |b_{uu}|\lesssim [u^2(1+s)L]^{-1}.
$$

These follow from $r|L'|+r^2|L''|\le3L$. Constants for the factor $1-h_0$ are harmless since its derivatives are supported at $r\asymp R$. The curvature of each added term is bounded by a constant times

$$
 r^{-2}+\frac1{r u(1+s)L}
$$

on its support, the second term required only on the transition. The derivative of curvature is bounded by a constant times
$r^{-3}+[r^2u(1+s)L]^{-1}+[r u^2(1+s)L]^{-1}$ with the same convention. These estimates include the angular derivatives of $d\theta$ in Cartesian coordinates. All commutators vanish.

The volume element is proportional to $r\,dr\,u^3du$. Terms retaining a positive power of $u_{\max}$ after the internal integration tend to zero, even against a fixed inverse power of $r$, by the double exponential. For the last term in $|DF|$ the remaining bound on the squared integral is

$$
 C\int_0^{2R}\frac{dr}{r L^2}
 \int_{e^L-1}^{e^{2L}-1}\frac{ds}{(1+s)^2}.
$$

For the fourth-power cost of mixed curvature use $\log(e+|F|)\lesssim_R 1+s$ in the transition. Its integral is bounded by

$$
 C_R\int_0^{2R}\frac{dr}{r^3 L^4}
 \int_{e^L-1}^{e^{2L}-1}\frac{ds}{1+s}
 = C_R\int_0^{2R}\frac{dr}{(1+Nr)^3}
 \le \frac{C_R}{2N}.
 \tag{7}
$$

The bound for the purely radial contribution follows directly by applying the increasing function $\Psi_3$ to $C/r^2$ and using the tiny supporting volume. We used $\Psi_3(a+b)\lesssim\Psi_3(a)+\Psi_3(b)$ for nonnegative $a,b$. This proves that the bumps cost arbitrarily little at fixed $R$. The remaining smooth base field has terms of orders $R^{-2},R^{-4},R^{-6}$ in (6) as $R\to\infty$ by dilation in two dimensions. This proves the infimum assertion and the sharpness of the logarithmic exponent in (4).

For an approximation in the ambient bulk norms, multiply each added bump term by a smooth cutoff zero on $r<\varepsilon$ and one on $r>2\varepsilon$. The same derivative estimates apply on the new annulus by $O(\varepsilon^{-j})$ for cutoff derivatives of order $j$. The mixed terms are still supported on the indicated internal transition. Dominated convergence or (7) on $r<2\varepsilon$ gives convergence of the added fields in curvature and curvature-derivative costs. The potentials themselves are locally integrable with convergence by the volume bound. In particular the ambient distributional curvature has no extra delta term. This approximation does **not** converge in a norm that charges the change of the lifted fixed-plane trace. At $u=0$ it inserts a two-dimensional magnetic disk of radius $O(\varepsilon)$, for which a quadratic localized curvature term costs order $\varepsilon^{-2}$. For example this follows immediately by Cauchy–Schwarz at fixed flux. Thus the two orders of taking a trace and passing to the ambient completion are inequivalent.

## 5. Physical limitations

The six-dimensional singularities in (5) store a discontinuous choice of the fixed-plane lift in a set of vanishing ambient cost. The topological mixed class on compactification persists. In particular the construction does not produce a smooth compact heterotic vacuum with the magnetic twist removed. It also gives no uniformly string-scale-controlled sequence, by (4). In the source-free gauge equations, even the fourth-power finiteness of (6) is impossible with this meridian, by [the annulus estimate](W17-WALL-CONE.md). The cost of a physical operator realizing the change of lift can therefore be decisive, even though its infimum in (6) vanishes.

AI-generated research note. Internal checks only.
