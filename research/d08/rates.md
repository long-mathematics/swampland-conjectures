# D07 and D08 · Rates on a whole tail and rigidity at equality

29 December 2026. Proof draft. Independent adversarial audit pending.

[Earlier volume theorem, §4 and Theorem 9](../../papers/brane-distance.pdf) ·
[Extension to a quotient with flops](quotient.md) ·
[Source of the alignment question](https://arxiv.org/pdf/2308.01331v1#page=17)

## Result in a fixed cone

Use the hypotheses of Theorem 9 of [the earlier draft](../../papers/brane-distance.tex).
In the marked Kähler slice of a smooth projective Calabi–Yau threefold,
let $t(s)$ be a unit-speed geodesic, minimizing between every two
points on a tail, contained there in one finitely generated rational
nef cone. Normalize $t^3=1$. The metric on $t^2 W=0$ is
$|W|^2=-3tW^2$. Theorem 9 gives
$\alpha^2-\alpha\beta+\beta^2=1$, $\beta/2\le\alpha\le2\beta$
and fixed numerical classes. We prove that the same choices can
achieve

$$
 -\frac{d}{ds}\log(qt)=\beta+O(e^{-cs}),\qquad
 -\frac{d}{ds}\log(t^2L)=\alpha+O(e^{-cs})\quad(2\alpha>\beta).
$$

Here $c>0$ can decrease between estimates. In particular, a fixed
nonzero rational nef product $q$ satisfies

$$
 -\frac{d}{ds}\log(qt)\ \ge\ \frac1{\sqrt3}
$$

at **every** sufficiently late point. When $\beta=1/\sqrt3$,
the inequality is equality on a tail and the geodesic is an
explicit integral curve of the log-tension gradient. No bound on
derivatives follows by formally differentiating the remainder in
the earlier volume estimate. We use the geodesic equation.

These are results on central charge and tension functions.
For a physical application they require the tower to exist with
the given mass law. A bounded ratio between a mass and the volume
does not suffice for instantaneous alignment.

## 1. A one-sided second derivative

Let $D$ be a nonzero nef divisor, or a prime effective divisor, and
write $Q=t^2D>0$, $h_D=\log Q$. On the normalized slice the
geodesic equation is

$$
 2t\,t''+(t')^2=t^2
 \tag{1}
$$

as curve classes. Indeed varying the constrained energy gives
the left side proportional to $t^2$ and pairing with $t$ fixes
the multiplier by $tt'^2=-1/3$ and $t^2t''=2/3$.
Thus $Q''=Q+D(t')^2$. The form $D U V$ has at most one positive
direction by approximation in the nef case and Hodge index on
a resolution in the prime case. Hence

$$
 Q''\le Q+\frac{(Q')^2}{4Q},\qquad
 h_D''\le 1-\frac34(h_D')^2\le1,\qquad
 (Q^{3/4})''\le\tfrac34 Q^{3/4}.
 \tag{2}
$$

One consequence for **any** forward-complete geodesic in the chamber
is $h_D'\ge-2/\sqrt3$. Otherwise comparison from that point with
the solution of $f''=3f/4$ with equal data forces $Q^{3/4}$ to
vanish or become negative at a finite later time. The comparison
follows by the positive hyperbolic sine kernel. This lower bound on
the logarithmic derivative of a prime divisor holds even when the
pointwise cometric norm of its log volume is large.

A second consequence is the following derivative test. Suppose
$h(s)=\lambda s+c_0+O(e^{-cs})$ and $h$ is a locally finite minimum
of $C^1$ functions $h_j$ with locally absolutely continuous first
derivatives and $h_j''\le1$ almost everywhere. For any active branch
at $s$, use

$$
 h(s\pm\delta)\le h_j(s\pm\delta)
 \le h(s)\pm\delta h_j'(s)+\delta^2/2 .
$$

Setting $\delta=e^{-cs/2}$ gives $h_j'(s)=\lambda+O(e^{-cs/2})$
uniformly over the active branches. The singleton case proves the
claimed divisor rate using Theorem 9.

## 2. The curve derivative away from the threshold

Suppose $2\beta>\alpha$. In the proof of Theorem 9 the curve class
$q$ is the stabilized ray of a nef square of numerical dimension
two. Normalize $qH=1$ for a fixed ample $H$. The proof there gives
$v=\log(t^2H)=\beta s+c_0+O(e^{-cs})$ and a pointwise splitting
$t=A+B$ into nef classes, possibly changing discontinuously, such
that

$$
 A^3=0,\quad A^2\in\mathbb R_{>0}q,\quad
 \|t\|_0=O(e^u),\quad \|B\|_0=O(e^{-v}),\quad
 2v-u\ge cs.
 \tag{3}
$$

Here $\|\cdot\|_0$ is a fixed ambient norm and $u=\alpha s+o(s)$.
Indeed $A$ is the sum up to but excluding the first big prefix and
$B$ is the remainder in the ordered decomposition. The same split
works in interior directions as on the edge $\beta=2\alpha$.

We claim the **differentials in the entire tangent space** satisfy

$$
 |d\log(qt)+d\log(t^2H)|=O(e^{-(2v-u)/2}).
 \tag{4}
$$

In particular the calculation works with a different bounded movable
$H$ at each point if $qH$ is bounded below and $t^2H\asymp e^v$.
For this version we only need $tH^2\ge0$ and the positive pairing
$t^2H$. Write $\epsilon=e^{u-2v}$. By expansion,

$$
 t B^2=O(\epsilon),\quad A^2t=A^2B=\tfrac13+O(\epsilon),\quad
 b=t^2 B=\tfrac13+O(\epsilon),\quad t^2A=1-b .
$$

Let $W$ be any unit tangent. Hodge index with $t$ gives
$|tBW|\le b/\sqrt3$ and the analogous estimate for $A$.
Hodge index with $A$ gives $AW^2\le(tAW)^2/(t^2 A)$,
so $BW^2=-1/3-AW^2$ is bounded below. Hodge index with $B$,
applied after orthogonal projection off $t$, gives

$$
 \left| B^2 W-\frac{(t B^2)(t B W)}{b}\right|^2
 \le
 \left(\frac{(t B^2)^2}{b}-B^3\right)
 \left(\frac{(t B W)^2}{b}-B W^2\right)
 =O(\epsilon^2).
$$

Consequently

$$
 d\log(qt)(W)=\frac{A^2 W}{A^2 t}
   =-\frac{2t B W}{b}+O(\epsilon).
$$

On the other hand $R=H/(t^2H)-B/b$ lies in $t^\perp$ for the form
$tUV$ and

$$
 0\le -tR^2\le\frac{2tHB}{b\,t^2H}=O(\epsilon).
$$

Pairing $R$ with $W$ now proves (4). There is no differentiation
of a discontinuous splitting. Combining (4) with Step 1 for $v$
proves the curve derivative in this case.

## 3. Rigidity at the sharp rate

The only remaining case is $\alpha=2\beta=2/\sqrt3$. Here the proof
of Theorem 9 has $u=-\log(t^2L)$ for a fixed nonzero square-zero nef
generator $L$ and $u=2s/\sqrt3+c_0+O(e^{-cs})$. At each late point

$$
 t=aL+Y,\qquad Y\ \text{nef},\quad
 3aQ=1-Y^3,\quad Q=t^2 L,\qquad Y^3=O(e^{-cs}).
 \tag{5}
$$

The last bound follows by removing the dominant coefficient in the
ordered decomposition. Set $r=-\sqrt3\log Q/2$. Directly,

$$
 \nabla r=\frac1{\sqrt3}\left(\frac{L}{Q}-t\right),\qquad
 |\nabla r|=1 .
$$

Step 1 gives $r'\to1$. We show $r'=1$ identically on a tail.
Since the norm of $dr$ is constant, the Hessian of $r$ kills
$\nabla r$. For a tangent $W$ perpendicular to $\nabla r$ we have
$tLW=0$ and $Y^2W=0$. Thus $YW^2\le0$ by Hodge index, also
when $Y^3=0$ because $Y$ is then a nonradical null vector for
the form $Y U V$ by $Y^2L>0$. Likewise $LW^2\le0$.
Using $|W|^2=-3tW^2\ge-3aLW^2$ and (1) in the direction of $W$
with its actual speed gives

$$
 \operatorname{Hess}\log Q(W,W)
   =|W|^2+LW^2/Q
   \ \ge\ -\frac{Y^3}{1-Y^3}|W|^2 .
$$

Apply this to the transverse part of $t'$. Hence
$r''\le C e^{-cs}(1-r'^2)$. The nonnegative function
$\delta=1-r'$ satisfies $\delta'\ge-2Ce^{-cs}\delta$.
Any positive value would keep $\delta$ bounded away from zero
forever, a contradiction. This proves the equality.

In fact for any sufficiently late $s_0$, writing
$\tau=(s-s_0)/\sqrt3$, the exact solution is

$$
 t(s)=e^{-\tau}t(s_0)
       +\frac{e^{2\tau}-e^{-\tau}}{3Q(s_0)}\,L .
$$

It follows by integrating $t'=\nabla r$, using the exponential
formula for $Q$. For **every** fixed linear charge $q$ with
$qL=0$ and positive initial mass, $qt$ decays exactly at $1/\sqrt3$.
In particular $q=LH$ works. With semiampleness the surface fiber
gives a multiple of $L$, and one can take the tower class cut out
on that fiber as in Proposition 8 of the earlier draft.

## Scope of alignment

When $\beta>1/\sqrt3$ the exponential derivative estimate implies
the required non-strict inequality eventually. At equality the
rigidity argument supplies it exactly. This proves the **numerical**
version of weak tower alignment along these eventually minimizing
five-dimensional rays. To use it for particles requires a fixed
tower in the spectrum. Exact proportionality of its scale to the
curve volume suffices. In the strict case a vanishing derivative of
the log ratio suffices as well. At equality even a vanishing error
can have the wrong sign. For the broader distance statement with
asymptotic exponents see [Etheredge, Heidenreich and Rudelius, (1.2)](https://arxiv.org/pdf/2407.20316v1#page=3).
