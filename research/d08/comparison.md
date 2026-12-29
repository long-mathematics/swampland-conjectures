# D07 and D08 · Comparing distant endpoints on different models

29 December 2026. Part of [the quotient argument](quotient.md).
Independent review pending.

We work after Step 5 there. At two sufficiently late times we can
represent the endpoints in a fixed finite collection of marked
charts preserving the stabilized charge or charges. The path used
to bound distance need not follow the original lift. The estimates
below control the error over intervals of unbounded length.

## 1. A finite collection of polynomials

The cones and the finite auxiliary classes chosen below generate a
rational polyhedral cone of effective movable classes. We use the
following finite decomposition on this cone, independently of a
global cone conjecture. It is covered by finitely many rational
polyhedral pieces on each of which the classes are nef on a fixed
small model. Indeed enlarge by a full-dimensional rational cone of
ample classes if needed and apply
[Gachet, Lin, Stenger and Wang, v2, Remark 2.6 and Propositions 4.11 and 4.13](https://arxiv.org/pdf/2406.07307v2#page=19).
The enlarged cone is still effective movable and its interior is in
the movable interior. Thus a Mori chamber meeting this cone in its
interior can be taken to be a small model. More explicitly a finite
closed chamber covering on the enlargement covers its open interior
away from finitely many polyhedral boundaries by small models,
hence covers the original cone by their closures.

On each piece the volume $F$ is the cubic and $S$ is its square.
Both agree on common faces. For the second assertion take a
rational class $P$ nef on two models. A multiple gives the same
complete linear system under strict transform by smallness and
semiampleness. On a common resolution its pullbacks agree.
Intersect with the pullback of any marked divisor on either side.
The difference of the latter pullbacks is exceptional and makes
zero contribution by projection. Use rational density in the
common polyhedral face for real $P$.

It follows that $S$ is Lipschitz on bounded subsets of the finite
cone and, for $P$ and $P+V$ in the cone,

$$
 F(P+V)=F(P)+3 S(P)V+
 O\big((\|P\|_0+\|V\|_0)\|V\|_0^2\big).
 \tag{1}
$$

Indeed integrate along the segment, using continuity and the
finite quadratic pieces of $S$. All ambient norms are taken in
the fixed marked coordinates. Integrating piecewise is legitimate
even when a segment lies on the boundary.

We also need the following invariance. If the same rational
semiample square-zero class $L$ defines a map to a curve on two
small models, the bilinear form $L U V$ is identical on both.
The maps agree over the same curve by the complete section ring.
The small map on geometric generic surfaces is an isomorphism off
finite sets, hence an isomorphism. Restrictions of marked divisors
correspond there. This proves the assertion by computing intersections
on a general fiber. The numerical dimension of such an $L$ is
unchanged on any model where it is nef, since the same section
ring is used.

### Two length estimates

For $W$ of positive volume use its normalization $W/F(W)^{1/3}$.
In one piece its squared speed, with $F=F(W)$, is

$$
 \frac{\dot F^2}{3F^2}-\frac{3W\dot W^2}{F}.
 \tag{2}
$$

For an affine segment with $F=1+O(\epsilon)$ uniformly,
its normalized length is $O(\sqrt\epsilon)$ even across models.
Parametrize each polynomial piece separately on the unit interval.
The first and second derivatives of $F-1$ there are $O(\epsilon)$
by bounded degree, and $6W\dot W^2=\ddot F$. There is a bounded
number of pieces since the decomposition is finite and the pieces
are convex. We will use the same estimate with different values of
$\epsilon$ at different joins. All connecting paths below have
positive volume. They lie in the movable interior since they contain
a positive multiple of an interior point as a summand together with
movable classes. In the ample-only version of the theorem take all
charts on the same model and use the analogous observation with
ample and nef classes.

## 2. Two growing gaps

Suppose $2\alpha>\beta$ and $2\beta>\alpha$. Put $p=(u,\bar v)$.
At a late endpoint $t$ use case II in [the main proof](quotient.md).
Write

$$
 t=aL+U+V,\qquad LU=bq,\qquad qV=d.
$$

Here $U$ contains the coefficients from the second up to but
excluding the first big prefix index, and $V$ the rest. Then
$qL=qU=0$, $a=x_1$, $b\asymp x_2$, $d\asymp x_k$,
$\|U\|_0=O(b)$ and $\|V\|_0=O(d)$.
In all formulas below $\epsilon_s$ denotes any quantity
$O(e^{-cs})$ for some $c>0$ that may decrease. We have
$b/a+d/b=\epsilon_s$ and

$$
 6abd=1+\epsilon_s,\qquad
 2bd=e^{-u}(1+\epsilon_s),\qquad
 2ab=e^{\bar v}(1+\epsilon_s).
$$

Use the chart cubic, $L^2=0$, the zero triple products before
the big prefix and (2) of the main proof. Choose a fixed aligned
chart with nef $L$ and a fixed nef rational $D$ from the second
slot, scaled to $LD=q$. Choose a fixed ample $H$ on that model
with $qH=1$. Define

$$
 W(p)=\tfrac13 e^u L+\tfrac32 e^{\bar v-u}D+
              \tfrac13 e^{-\bar v}H .
$$

We claim that the normalized $W(p)$ is within quotient distance
$\epsilon_s$ of $t$. This requires comparing different cubic
polynomials, since $t$ and $W(p)$ may be on different models.

On the affine segment joining them every point has the form
$a' L+b' P+d' H'$ with $a',b',d'$ within relative $\epsilon_s$
of $a,b,d$, respectively. The class $P$ varies in the convex
hull of $U/b$ and $D$, and $H'$ in that of $V/d$ and $H$.
These sets stay bounded in the finite cone. We have $qP=0$,
$qH'=1$. Set $Z=a'L+b'P$. Since $qZ=0$, $F(Z)=0$.
Every member of the finite decomposition containing $Z$ on a
sufficiently late segment has $L$ nef on its model, by taking the
limit of $Z/a'$ and using closedness. The invariance proved in
Step 1 gives $LP=q$ on this model. Consequently

$$
 S(Z)=2a'b'q+O((b')^2),\qquad
 F(Z+d'H')=6a'b'd'+O((b')^2d'+a'(d')^2)
           =1+\epsilon_s
$$

by (1). The affine length estimate proves the claim.

Use the same fixed model $W$ on the straight segment between
$p(s)$ and $p(2s)$. The two gaps stay bounded below by a positive
constant times $s$. The only leading term of $F(W)$ is
$6a'b'd'=1$, with log velocities
$\dot u,\dot{\bar v}-\dot u,-\dot{\bar v}$. Formula (2) gives
squared speed $\|\dot p\|_*^2(1+\epsilon_s)$ by expanding the
cubic. All discarded relative monomials are exponentially small,
including after inserting the log velocities twice. As
$\|p(s)\|_*+\|p(2s)\|_*=O(s)$, the endpoint estimates and
minimization give

$$
 s\le\|p(2s)-p(s)\|_*+\epsilon_s .
$$

Along the actual ray the projected speed on this whole interval
is at most $1+\epsilon_s$ by the Gram estimate. If $e_s$ denotes
the unit chord direction, expansion of the square yields
$\int_s^{2s}\|p'-e_s\|_*^2=O(e^{-cs})$. Overlap with the next
interval starting at $3s/2$ shows
$\|e_s-e_{3s/2}\|_*=O(e^{-cs})$. The directions converge to
$(\alpha,\beta)$ by the directional limit already proved.
Telescoping on this geometric sequence and summing the integrated
error over dyadic intervals give

$$
 p(s)=s(\alpha,\beta)+p_0+O(e^{-cs}).
$$

## 3. A boundary direction

Use the following orthogonal coordinates. At the first edge $v$
has its original meaning, and at the second $\bar v=v-\log m$.

| Edge | $r$ | $w$ | $h$ | Distinguished class |
|---|---|---|---|---|
| $\alpha=2\beta$ | $\sqrt3\,u/2$ | $v-u/2$ | $-u$ | $E=L$ |
| $\beta=2\alpha$ | $\sqrt3\,\bar v/2$ | $u-\bar v/2$ | $\bar v$ | $E=H_i$ |

Here $H_i$ is chosen ample on the current aligned model with
$qH_i=1$. In either row $r(s)/s\to1$, $w(s)=o(s)$ is bounded
below and $r'\le1$ almost everywhere by the height bound.
The function $f(s)=s-r(s)$ is nondecreasing.

### A subsequence

There are times $T\to\infty$ with $w(T)=o(\sqrt T)$. Otherwise
$w(s)\ge\delta\sqrt{s}$ eventually. Both gaps then exceed a
positive multiple of $\sqrt{s}$. The Gram estimate for the
coordinates of that row, including the constant shift in $v$
when used, gives

$$
 R'^2+R^2\theta'^2\le 1+C e^{-c\sqrt s},\qquad R^2=r^2+w^2 ,
$$

where $\theta$ is the angle in these coordinates. The distance
bound gives $R-s$ bounded below, and its derivative has integrable
positive part. It has a finite limit. Thus the integral from $s$ to
infinity of $1-R'^2$ tends to zero by
$1-R'^2\le 2(1-R')$ and the lower bound from the speed estimate.
Consequently $\int_s^\infty R^2\theta'^2=o(1)$. Cauchy–Schwarz
with $\int_s^\infty R^{-2}=O(1/s)$ gives
$|\theta(s)-\theta(\infty)|=o(1/\sqrt{s})$, contradicting the
assumed lower bound for $w$.

### Endpoint normalizations

At either edge an endpoint at time $s$ is within length
$\epsilon_s$ of the normalization of

$$
 W=e^{h/2}P+\tfrac13 e^{-h}E,\qquad EP^2=1,\quad
 \|P\|_0\le C e^w.
 \tag{3}
$$

At the first edge $t=x_1L+U$ and $P=e^{u/2}U$.
Then $LU^2=e^{-u}$, $\|U\|_0\lesssim e^{v-u}$ and
$x_1=e^u(1-U^3)/3$ with $U^3=\epsilon_s$. The comparison only
changes the coefficient of $L$ by relative $\epsilon_s$.

At the second edge use $t=A+B$ from (3) of
[the rate note](rates.md) and $P=A/\sqrt{A^2 H_i}$.
Then $S(P)=q$, $\|A\|_0\lesssim e^u$ and (2) of the main proof
gives $A^2 H_i=e^{\bar v}(1+\epsilon_s)$,
$qB=e^{-\bar v}(1+\epsilon_s)/3$. On the comparison chord
the leading part changes by relative $\epsilon_s$ and the smaller
part remains $O(e^{-\bar v})$ with this same leading pairing
against $q$. Expanding the local cubic gives $1+\epsilon_s$
throughout. The affine length estimate applies in both rows.

## 4. A path between normalized endpoints

For any $T\ge2s$ we will show

$$
 T-s\le\sqrt{(r(T)-r(s))^2+D^2}+C e^{-cs},
 \qquad D\le C(1+|w(s)|+|w(T)|).
 \tag{4}
$$

In the two rows the construction of the transverse path differs.
Use time $\tau\in[s,T]$ and $\lambda=(\tau-s)/(T-s)$,
interpolate $h$ linearly, and use (3) along the path.

### First edge

Use the common form $L U V$ on the whole marked space, justified
by Step 1. It has Lorentz signature after removing its radical.
The two $P$'s lie in the same positive component. For example
their pairing against the same marked big movable class is positive
on the respective models, and that class has nonnegative square
for the form by movability. Put $d=\operatorname{arcosh}(LP_s P_T)$
and take
$$
 P(\lambda)=
 \frac{\sinh((1-\lambda)d)}{\sinh d}P_s+
 \frac{\sinh(\lambda d)}{\sinh d}P_T .
$$

Use the limiting linear weights when $d=0$, even for distinct
lifts differing by a radical vector. Then $LP^2=1$ and
$-L\dot P^2=d^2/(T-s)^2$. By the bounds for the lifts,
$d\le C+|w(s)|+|w(T)|$. We take $D=d$. Both
$\|P\|_0,\|\dot P\|_0$ are at most $\exp(o(\tau))$ uniformly as
$s\to\infty$, $T\ge2s$. To see this, fix a marked class $H$ ample
on one of these models with $LH^2>0$. The function
$\log(LPH)$ is 1-Lipschitz on the hyperboloid by Hodge index.
For either endpoint $LPH\asymp e^w$. Indeed
$P=e^{u/2}U$, the leading mixed term $LUH\asymp x_2$ by
bigness and the finite chart choices, and $x_2\asymp e^{v-u}$.
It follows that $w(T)\le w(s)+d+C$. For $d\ge1$ bound the
weights and their time derivatives by constant multiples of
$e^{-\lambda d},e^{-(1-\lambda)d}$ using $d/(T-s)=o(1)$.
The resulting bound is $C\exp(w(s)+\lambda d)$, which is
$\exp(o(\tau))$ since $w(t)=o(t)$ and
$\tau=(1-\lambda)s+\lambda T$. For $d\le1$ use bounded
weights and $w(T)\le w(s)+O(1)$.

The path lies in the finite effective movable cone of Step 1.
At any point choose an incident model there. For late $s$ it
has $L$ nef by the uniform convergence of the projective directions
to $L$. Thus the same bilinear form is available everywhere
along this path, even though $P(\lambda)$ need not be nef on
the incident model. The cubic coefficients are uniformly bounded
in the finite decomposition. The path is interior because one
can subtract a sufficiently small multiple of an original endpoint
$t$ for which the corresponding weight is positive, leaving a
nonnegative combination of movable classes.

### Second edge

Here we do not identify surface intersection forms on unrelated
models. For each of the finite reduced charts choose a fixed nef
anchor $P_i$ in the face $q^\perp$ with $P_i^2=q$. One can use
a rescaled rational prefix $N$ as in Step 3 of the main proof.
On the first third of the interval use the preceding hyperbolic
formula for the form $H_i U V$ between $P_s$ and its own anchor.
Both endpoints are nef on that model with $H_iP^2=1$.
The length in this form is at most $C+|w(s)|$. On the last third
use the reverse procedure for $P_T$ on its model, at cost at
most $C+|w(T)|$. On both pieces $qP=0$ and $P^3=0$ since a
big class cannot pair to zero with $q$. The lift and its velocity
have norms at most $\exp(o(\tau))$ using bounded hyperbolic weights
and the endpoint bounds. On the last third $\tau$ is already
comparable to $T$.

For the middle third there are only finitely many pairs of anchors.
Join each pair by the affine chord $Z(\lambda)$ of the anchors
in the effective movable cone. Along this chord $S(Z)$ is a
strictly positive multiple of $q$. Here are details.

* $qZ=0$, hence $F(Z)=0$. For any fixed big movable interior $H$,
  $S(Z)H$ is bounded below by
  $\max((1-\lambda)^2,\lambda^2)qH$. This follows from
  monotonicity of $F(Z+\epsilon H)$ under addition of effective
  classes, followed by (1) as $\epsilon\downarrow0$.
* For rational directions in the chord the nef model gives a
  semiample class of numerical dimension two. The fiber argument
  in Step 3 of the main proof implies proportionality to $q$.
  Rational directions are dense since the endpoints are on
  rational rays. Use continuity of $S$ on the closed cone.

Divide $Z$ by the square root of that positive multiple. This gives
a compact piecewise smooth path with $S(P)=q$ on finitely many
nef charts by Step 1. On each choose an ample $H_i$ with $qH_i=1$.
New auxiliary ample classes here are chosen from a finite list.
If needed enlarge the finite effective cone by these classes for
the estimates on the short segments below. Parametrize the compact
path at bounded speed on a unit interval, then rescale to the
middle third. At its joins $P$ agrees on both sides. Switch between
the two choices of $H_i$ in (3) by inserting a straight segment at
that time. Since $S(P)=q$, (1) shows the volume on the segment is
$1+O(e^{-3h/2})$. The affine length estimate makes the total extra
cost $O(e^{-cs})$. This includes changes at the anchors.

On all the long pieces $EP^2=1$, $P^3=0$ in the current model.
The transverse speed satisfies $-E\dot P^2\le D^2/(T-s)^2$
with $D=C(1+|w(s)|+|w(T)|)$ for a fixed sufficiently large $C$.

### Length and the far endpoint

In both rows write $W=aP+bE$, $a=e^{h/2}$, $b=e^{-h}/3$.
The leading cubic is $3a^2 b=1$. In the first row the only other
term is $a^3P^3$. In the second row the others are
$3ab^2PE^2+b^3E^3$. They are $O(e^{-c\tau})$ also when inserting
velocities in one or two slots. Indeed $|h|=2\tau/\sqrt3+o(\tau)$
uniformly, $|\dot h|$ is bounded and the lift norms already estimated
are subexponential. The leading terms use $EP\dot P=0$, giving

$$
 F=1+O(e^{-c\tau}),\qquad
 \dot F=O(e^{-c\tau}),\qquad
 W\dot W^2=a^2 b(E\dot P^2-3\dot h^2/4)+O(e^{-c\tau}).
$$

Apply (2) almost everywhere. The normalized speed is at most
$\sqrt{3\dot h^2/4+D^2/(T-s)^2}+O(e^{-c'\tau})$ with $c'>0$.
Integrate and add the endpoint and join errors to get (4).

Finally fix a sufficiently late $s$ and take $T\to\infty$ through
the subsequence of Step 3. Then $D^2=o(T)$ and
$r(T)-r(s)\sim T$. The nondecreasing $f=s-r$ satisfies
$0\le f(\infty)-f(s)\le C e^{-cs}$. This gives the asserted
exponential accuracy for $r$ in both rows and completes the
[main proof](quotient.md).
