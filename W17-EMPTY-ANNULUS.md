# W17 · Excluding bounded stationary returns without a global small-field assumption

27 December 2026 · [Stationary estimate](W17-STATIONARY-RETURN.md) · [Exterior signal](W17-APERTURE.md) · [Audit](W17-LENS-AUDIT.md)

**Theorem.** Keep the fixed product, smooth source-free Yang–Mills equations on the full torus cover outside the two external cap balls, both gauge blocks with RR isotropies, and the ordinary integral Bianchi hypothesis on one free annulus as in [the stationary estimate](W17-STATIONARY-RETURN.md). Drop the entire small-field and gauge-chart hypothesis (1) there. Assume convergence to the vacuum internal torus holonomies at spatial infinity as specified below. If the magnetic exterior signal persists at sublinear width, the total exterior gauge integral $E$ must tend to infinity with separation. More precisely, for a width bound $W_r\le C_w r^\gamma$, $0\le\gamma<1$, for all sufficiently large $L$,
$$
 E\ge c_\gamma \log\log L-C_\gamma .                                  \tag{1}
$$
Here $p_0>0$ is a fixed lower bound for the probe fraction averaged over each radial band $[r,2r]$ for all sufficiently large $r$ with $2r<L/2$. It is enough to use dyadic bands with the same uniform thresholds. $W_r$ is an upper bound on the tested widths there. Sublinear means $W_r/r\to0$ uniformly. All scales use fixed units. Constants may depend on the signal, the vacuum and the internal geometry. For $\gamma\le1/2$ the direct [aperture theorem](W17-APERTURE.md) already gives a stronger bound. The interest of (1) is the range where smooth trial fields can have uniformly bounded energy.

This is a result for ordinary smooth stationary gauge fields. In particular there is no singular string source between the balls, including on the fixed sites. No claim is made about other fields in the physical compactification.

## 1. Locating annuli in the vacuum branch

Let $s=|x|$ be external radius from the first centre. At $(x,y)$ take the four holonomies of straight based cycles generating the torus $Y$ in the product of the two gauge groups. Let $w(x,y)$ be the distance of this **tuple** to the simultaneous conjugacy orbit of the vacuum tuple, using bi-invariant metrics. Our condition at infinity is that
$$
 W(x)=\|w(x,\cdot)\|_{L^2(Y)}\to0
$$
along almost every external radial ray at infinity. There is no uniform rate requirement. Trivial second holonomies and nontrivial first Wilson holonomies are allowed, with the same marked cycles as in the model. This measurement uses the cover, so it does not by itself specify the orbifold lift.

Covariant variation of the four loops gives
$$
 |\nabla W|^2\le C\int_Y |F_{xY}|^2
$$
in the weak sense. Indeed variation at each base point is bounded by the integrals of mixed curvature on the four loops. Squaring and integrating in $y$ uses translation invariance. Simultaneous conjugation leaves the distance unchanged. Cut $W$ off smoothly to zero in the cap balls with a fixed transition in collars of bounded volume. The gradient square integral grows by at most $C(1+E)$ since the group is compact. The radial Hardy inequality of [the aperture proof](W17-APERTURE.md) gives
$$
 \int_{s_0<s<L/2} W^2/s^2\,dx\le C(1+E)                               \tag{2}
$$
for fixed large $s_0$. The integration to infinity uses the cut-off function, so rays passing through the distant ball are included.

For $s_0\le a\ll b<L/2$ write
$$
 D=\int_{a<s<b}\left(\int_Y |F|^2+W^2/s^2\right)dx .
$$
We will show that any such annulus with $D$ sufficiently small has a strong decay estimate well inside it. The needed smallness is independent of $a,b,L$.

**Uniform chart on the middle annulus.** On $2a<s<b/2$ the internal Coulomb gauges and small bounds of [the stationary proof](W17-STATIONARY-RETURN.md) hold if $D$ is small enough. The gauges can be taken on the cover. They need not preserve an equivariant framing because the energy estimates are gauge invariant and integrated over the full torus.

Here are details of this compactness step.

1. By the Euclidean three-dimensional Sobolev inequality applied to $W$ times a cutoff supported in $a<s<b$, one has $\|W\|_{L^6(3a/2<s<3b/4)}\le C\sqrt D$. The cutoff derivative is bounded by $C/s$. Thus on every fixed external ball in the middle both the integrated curvature and the integrated holonomy discrepancy tend to zero as $D\to0$.
2. Over such balls times $Y$, smaller fixed cylinders converge along subsequences in smooth local gauges to a flat connection. To justify interior curvature smallness, take fixed Euclidean balls below the injectivity radius in the seven-dimensional product. Price monotonicity of $\rho^{-3}\int_{B_\rho}|F|^2$ gives uniformly small scaled energy at all smaller scales centred in an interior ball. Maximizing boundary distance squared times $|F|$ and rescaling at its maximum would, if that maximum exceeded four, give $|F|(0)=1$, $\sup_{B_1}|F|\le4$ and $\int_{B_1}|F|^2\to0$. This contradicts the mean value inequality for $\Delta|F|^2\ge-C|F|^3$. Once bounded, the same inequality gives uniform decay to zero on smaller balls. This is the argument of [the cone calculation, §3](W17-WALL-CONE.md) with dimension seven. Local small-curvature gauges with any fixed exponent above seven and elliptic bootstrapping of the Coulomb Yang–Mills equation give smooth subsequential convergence on smaller charts. Transition functions satisfy the gauge change equation and converge smoothly there after taking a finite subcover and subsequence. One can identify the nearby bundles with the limiting bundle by averaging the local identifications with a partition of unity in a matrix representation and projecting to the nearest group element. The local identifications differ by maps tending smoothly to the identity and the projection is equivariant under left and right frames.
3. The limiting flat connection on a ball times $Y$ has exactly the vacuum parallel transports up to simultaneous conjugacy by the first step. These classify a flat bundle over this cylinder. In a local external frame the limit is therefore $A_0$. Fibrewise implicit function gauge fixing of nearby connections gives $d_0^*b=0$ with small smooth coefficients. The linearization $d_0^*d_0$ is invertible on the orthogonal complement of parallel sections and the right side is orthogonal to them. One may work in fixed high Sobolev norms on $Y$ and differentiate in the external parameter. This also bounds the nonparallel external components. A failure of uniform existence at any sequence of points with $D\to0$ contradicts this argument.
4. On overlaps a matrix frame change $g$ obeys $D_0g=g b_1-b_2g$. Apply $D_0^*$, use the two Coulomb equations, and pair with $g$ minus its parallel projection. The result is
$\|D_0g\|_Y^2\le C\max_i\|b_i\|_\infty\|D_0g\|_Y^2$
by the fixed gap on the orthogonal complement in the endomorphism bundle. Hence $g$ is internally parallel. All the fibre norms and scalar quantities in the stationary estimate glue.

The ordinary local gauge input is [Uhlenbeck's small-curvature theorem](https://doi.org/10.1007/BF01947069). The field equations, not an $L^2$ compactness assertion for arbitrary seven-dimensional connections, are essential in step 2.

For the second-block quarter-sphere test we use also the actual RR trivial second isotropy at the fixed sites, part of the specified smooth equivariant bundle. This step cannot be inferred just from a tuple of ordinary torus holonomies. Lift a Hopf arc in the annulus and join both ends to the fixed origin by radial segments in the internal cover. The radial transports are related by the group action, acting trivially on the second fibre at the origin. Thus up to conjugacy the closed lifted wedge has the second holonomy on the quotient loop. Its enclosed area is uniformly bounded. The small curvature from step 2 makes this holonomy close to the identity on the whole middle annulus. The same wedge also gives the second holonomy limit at infinity needed to apply the direct aperture theorem. For each fixed configuration the curvature tends uniformly to zero there by finite energy and the same fixed-ball regularity argument in step 2. Only the second-block test needs this use of the orbifold lift in the local energy argument.

## 2. Interior estimates with two unknown boundaries

Use the notation of [the stationary proof](W17-STATIONARY-RETURN.md), writing $b_Y$ for the internal perturbation there to distinguish it from the outer radius $b$, and $u=\|b_Y\|_Y^2/2$. On the middle annulus
$$
 u\le C\left(W^2+\|F_B\|_Y^2\right).                                  \tag{3}
$$
Indeed the internal Coulomb condition gives $\|c_y\|_Y\le C\|F_B\|_Y$ by projecting to the nonparallel component. The terms in $b_Y\wedge b_Y$ containing $c_y$ are absorbed by smallness, and the remaining term is parallel. The change of the tuple from $A_0+\phi$ to $A_0+b_Y$ is at most $C\|c_y\|_Y$ in the integrated distance by parallel transport and translation. For $A_0+\phi$ the variation of each generator holonomy is multiplication by the exponential of the corresponding parallel component, up to sign and fixed basis change. The derivative of this tuple map is injective transverse to the orbit. In translated coordinates each entry commutes with its respective holonomy, hence is orthogonal to infinitesimal conjugation, and the four cycles span. The tubular projection theorem gives a lower bound by $c\|\phi\|_Y$ for small $\phi$. This proves (3).

Take $b/a$ above a sufficiently large absolute constant. By (3) there exist $a'\in[4a,5a]$ and $b'\in[b/5,b/4]$ such that the sphere means of $u$ are at most $CD/a$ and $CD/b$, respectively. This follows by integrating $u/s^2$ over the two bands. If $D=0$ the curvature estimate below is immediate. Otherwise use on $a'<s<b'$ the same scalar estimate as in the stationary proof with
$$
 v=\sqrt D\left(\frac{\sqrt a}{s}+\frac1{\sqrt b}\right),\quad
 f=(2u+v^2)^{1/2},\qquad \Delta f\ge -g,\quad g=Cm/v .
$$
Here $m=\|D_0 c\|_Y^2$ is the nonparallel derivative density. The cutoff iteration in §2 of that proof now starts from $\int\|M\|_Y^2\le CD$ on $2a<s<b/2$ and runs inward from both boundaries. Thus its tail at distance $t$ from those boundaries is at most $CD e^{-ct}$ for $m$ as well. In particular on $[a',b']$ one has
$$
 \int s\,m\,dx\le C D a,\qquad \int g\,dx\le C\sqrt{Da}.              \tag{4}
$$
For the first inequality note $s\le 2a+\operatorname{dist}(x,\partial\{2a<s<b/2\})$ throughout $s\le b/4$.

Compare $f$ with the sum of the decaying exterior harmonic extension of its values at $a'$, the interior harmonic extension of its values at $b'$, and the Newton potential of $g$ on the annulus. All three functions are nonnegative. For $2a'<s<b'/2$ the Poisson kernel bound and Kelvin transform give the respective harmonic upper bounds $C\sqrt{Da}/s$ and $C\sqrt{D/b}$ by the boundary means and Cauchy–Schwarz. The Newton potential is bounded in $L^2$ on a band $[t,2t]$ by $C\sqrt{Dat}$ from (4) and the kernel square integral. Consequently
$$
 \int_{t<s<2t} u\,dx\le CD(at+t^3/b).                                \tag{5}
$$
In the estimates below all bands and enlarged cutoff bands stay between $2a'$ and $b'/2$. We only use radii $C_0 a\le t\le b/C_0$ with a sufficiently large numerical $C_0$, allowing fixed factors of slack.

The stress proof now gives
$$
 \boxed{\quad
 \mathcal E(t)\le C D\left(\frac{a}{t}
          +\frac{t}{b}\big(1+\log(b/t)\big)\right) .
 \quad}                                                                \tag{6}
$$
Here are the steps to track the two endpoint losses. Testing the scalar equation with an ordinary band cutoff as before gives $\int_t^{2t}q\le CD(a/t+t/b)$, by (4)–(5). The critically weighted cutoff from a fixed multiple of $a$ to $t$ gives $\int s(q_{m,T}+q_b)\,ds\le CD(a+t^2/b)$ on that interval, where $q_b$ is the internal curvature term in the stationary proof. The derivative errors at the two boundary scales are bounded by (5) divided by the respective scale. Average the starting radius on a band of size comparable to $a$ to give $|sP(s)|\le CDa$ there. Integrating the first inequality of (10) in the stationary proof gives $P(t)\le CD(a/t+t/b)$. Average the outer radius on a band at a small fixed fraction of $b$ to get $|P(s)/s|\le CD/b$. Integrating the second inequality of (10) backwards bounds $-P(2t)$ by the right side of (6), since the dyadic sum of $\int q(s)/s\,ds$ is at most $CD(a/t^2+(1+\log(b/t))/b)$. The identity for $P'$ then gives (6). For instance the starting band can be $[64a,128a]$ and the outer one $[b/256,b/128]$, taking $C_0=1024$ and using partial last bands as needed.

## 3. Counting annuli

Whenever $D$ is below a fixed threshold $\varepsilon_0$, apply (6) and the single-probe bound of [the aperture theorem](W17-APERTURE.md). The second holonomy check was established above. Thus for every admissible interior band
$$
 c p_0\,\frac{t^2}{W_t^2}
 \le C D\left(a+\frac{t^2}{b}(1+\log(b/t))\right).                    \tag{7}
$$
No bound on the gauge fields in the other annuli went into this conclusion.

For any uniform sublinear width law, start at a sufficiently large fixed $a$, choose a fixed dyadic $t\ge C_0a$ so large that the left side exceeds $2C\varepsilon_0 a$, then choose $b$ so large that the second term in parentheses is at most $a$. This is impossible for $D<\varepsilon_0$. Repeat using the last $b$ as the next $a$. Every resulting annulus within $s<L/2$ costs at least $\varepsilon_0$ in $D$. Their number tends to infinity, whereas (2) bounds the sum of all their $D$ by $C(1+E)$. This proves divergence and likewise excludes a single end with finite exterior energy and a persistent signal.

For $W_t\le C_w t^\gamma$ take $b=a^K$ and $t$ dyadic comparable to $\sqrt{ab}$, where $K>1$ satisfies $(1+K)(1-\gamma)>1$. The left side of (7) grows at least as $c' a^{(1+K)(1-\gamma)}$ and the right side at most as $C' a\log a$. Every sufficiently large such annulus therefore has $D\ge\varepsilon_0$. The sequence with $a_{j+1}=a_j^K$ fits at least $(\log\log L)/\log K-O(1)$ disjoint open annuli before $L/2$. This gives (1).

**Limits.** Strong fields and changes of internal holonomy can occur on the discarded annuli. This is why (1) is weaker than the [uniform small-branch bound](W17-STATIONARY-RETURN.md). The argument does not discard a nonzero current in the gauge equation, however weak, on every annulus. It also uses smooth Yang–Mills fields through the fixed sites on the cover. A sourced or excised tube, a varying background geometry, and renormalizations of the exterior energy each require further control. The theorem excludes one route to a bounded-cost pair. It neither proves existence of a physical string nor implies linear confinement in the unrestricted theory.

AI-generated research note. Internal checks only.
