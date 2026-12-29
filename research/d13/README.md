# D13 · Integral scaling with several leading monomials

29 December 2026. Research draft. Independent adversarial review pending.

[Varying frames and the cubic obstruction](rays.md) · [Arithmetic in Lean](Frames.lean) · [Second enumeration](frames.py) ·
[Realizations](models.py) · [All-site counterexamples and repair](lattice.md)

**A second approach.** [Triple intersections](polar.md) give weights
one or two for the [scalar KK spectrum](spectrum.md) and movable
oscillator scales in an unwarped Kähler model. [One pencil](fibration.md)
suffices in place of the threefold cone conjecture on many rays.
The assumptions on the spectrum and the geometry are independent
of the following argument.

**Result.** For the local homogeneous model below, the leading squared
mass has weight in $\{1,2,3\}$ if and only if the degree is at most
seven. The result allows bound states of several strings, competing
monomials, spectators, and field-dependent vectors. The individual
weight of an active, subleading KK tower can be $5/2$.

**An alternative hypothesis.** [A rigidity argument](rays.md) allows a
different frame at each ray. On a relatively compact patch we obtain
the same conclusion outside finitely many proper algebraic loci. A
continuous leading rate and a dense set of tested directions suffice
for the conclusion everywhere. Even a [strictly positive cubic](cubic.py)
can have a one-ray model with leading weight $9/4$.

**What remains open.** The lattice input below concerns the constituent
strings against the active towers throughout a sector of field ratios.
It is stronger than a rule only for objects known to be below the species
scale. There is no proof here that every string flow admits such a sector,
that the prescribed frames survive warping or quantum corrections, or
that every relevant potential has the stated form. The full physical
conjecture remains open.

## Comparison with the sources

* [Lanza, Marchesano, Martucci and Valenzuela, v3, Conjecture 2 and
  (5.1), (5.10)–(5.11)](https://arxiv.org/pdf/2104.05726v3#page=36)
  propose a positive integer power and distinguish the observed range
  one to three. We use the leading particle mass interpretation of the
  cutoff, in Planck units.
* [Grieco, Ruiz and Valenzuela, v5, (2.31)](https://arxiv.org/pdf/2504.16984v5#page=18)
  obtain the angle bound. For a single extra dimension it still permits
  weight four at degrees six and seven. The estimate below closes this
  possibility under the constituent lattice conditions.
* [Etheredge, Herráez, Lüst and Melotti, v1, §§2–3 and 5](https://arxiv.org/pdf/2607.22519v1)
  already verify the elementary leading weights in 74 frame types and
  give the additive rule for a dominant monomial. They ask about
  competing monomials, degrees above seven and the species weight.
  Their separate all-site proposal (3.52) fails on the unrestricted
  projection grids. See the [exact distinction](lattice.md).
* [Grieco, Ruiz and Valenzuela, v1, §3.1](https://arxiv.org/pdf/2607.21700v1)
  reconstruct tower arrangements taking integral scaling as an input.
  Here the integral inputs are radion and dilaton **brane projections**.
  They do not impose integer weights on individual towers. We use the
  [frame and species conventions of Etheredge et al., v1, §2](https://arxiv.org/pdf/2405.20332v1).

## Local hypotheses

Work in the leading model on an open connected cone of flowing
coordinates $s_i>0$. They may be coefficients of the generating charges
in a positive combination. Fix the other fields. Let $f=\log P$ with
$P>0$ a rational homogeneous function of positive integral degree $n$.
Allow real coefficients and require $f_i=\partial_i f>0$. In the
saxionic directions use the metric $G_{ij}=-f_{ij}/2$, possibly the
pullback of a positive ambient metric. Write $E_i$ for the coordinate
tangent. The tension and negative log-gradient of a constituent are
$f_i/2$ and $T_i=2E_i/f_i$. These are (2.7), (2.10) and (2.11) in
[the bottom-up analysis](https://arxiv.org/pdf/2607.22519v1#page=9).
Only the displayed identities along the flowing coordinates are used.

For the ray $s=\sigma e$ the bound tension is $n/(2\sigma)$ and its
negative log-gradient is $T=U/n$ with

$$
 U=2\sum_i s_i E_i=\sum_i d_i T_i,\qquad
 d_i=s_i f_i,\qquad \sum_i d_i=n,\qquad \|U\|^2=2n .
$$

These follow from Euler's identity and its first derivatives. In
particular the $d_i$ need not be integers.

Take principal vectors $Y=-\nabla\log m_Y$ for positive $C^2$ leading
masses. Use a frame that contains $U$ in its closed positive cone and
captures the leading rate. Its KK vectors have labels $k_j>0$ and

$$
 K_i\cdot K_j=\tfrac12+\delta_{ij}/k_i .
$$

An optional oscillator $S$ has $S^2=S\cdot K_j=1/2$.
The sum of KK labels is at most seven, at most six with $S$.
The **constituent lattice assumption** for each active mark in this
frame is that on an open sector around the ray,

$$
 a_i=h\,T_i\cdot Y\in\mathbb Z,\qquad
 (Y,h)=(K_j,k_j)\quad\text{or}\quad(S,2).
$$

This is the four-dimensional string projection rule. It does not
constrain the bound string itself to a grid site. Only the tested
mass functions and constituent conditions have to extend to nearby
ratios. The cone and Gram conditions can be imposed at the test ray.
For a monomial $P$ the rate calculation needs the lattice condition only on the ray itself, at every point where the rate is to be asserted.

The rate for $m_Y^2$ is $w_Y=U\cdot Y$. If $Z$ pairs to $1/2$
with each active mark, $s_* = U\cdot Z$ is the corresponding rate
for the squared species scale. The leading tower has the **largest**
rate, denoted $W$. These are power laws in the homogeneous model.
For perturbed flows, convergence of log derivatives alone gives
logarithmic exponents. Convergence of the multiplicative coefficients
also follows when the errors in those derivatives are integrable in
$d\log\sigma$.

## Why the radial projections are integers

For a fixed mark use its $h$ and $a_i$ as above. Continuity makes
the integers constant. Differentiation of the mass gives

$$
 -h\,\partial_i \log m_Y^2=a_i f_i,\qquad
 (a_i-a_j)f_{ij}=0.
$$

The second equality follows by commuting mixed derivatives. Thus
$b=h w_Y=\sum_i a_i s_i f_i$ is constant. Indeed its derivative in
direction $j$ equals $a_j(f_j+\sum_i s_i f_{ij})=0$.
Consequently along the local weighted scaling $s_i\mapsto t^{a_i}s_i$
the value of $P$ is multiplied by $t^b$. The left side is rational in
$t$. Its logarithmic derivative equals $b/t$ on an interval, hence as a
rational identity. Its order at zero gives $b\in\mathbb Z$. This works
for negative $a_i$ and for a quotient of homogeneous polynomials.

There is also a useful **absolute bound**. Put $V=2\sum_i a_i s_i E_i$.
The same mixed-derivative identity removes all terms between unequal
$a_i$. Euler's identity now gives

$$
 \|V\|^2=2\sum_i d_i a_i^2,\qquad
 V\cdot Y=\frac{1}{h}\sum_i d_i a_i^2.
$$

Cauchy–Schwarz, with the zero case immediate, gives

$$
 b\le\sum_i d_i a_i^2\le 2h^2\|Y\|^2
 =\begin{cases} k_j(k_j+2)&(K_j),\\4&(S).\end{cases}
$$

The first inequality uses $a_i^2\ge a_i$ for every integer.
In particular a single-circle KK mark has weight at most three.
For one monomial the $d_i$ are integer exponents and the off-diagonal
derivatives vanish, so both arguments apply pointwise.

## A finite norm problem

Discard marks with zero coefficient in $U$. If the oscillator is
discarded the support becomes pure. Write

$$
 U=\sum_j c_j K_j+c_0 S,\quad
 2s_*=\sum_j c_j+c_0,\quad m=\sum_j k_j ,
$$

with $c_j>0$ and $c_0>0$ precisely in a mixed support. Omit $S$
when $c_0=0$. Put $b_j=k_j w_j$. The Gram identities say

$$
 c_j=b_j-k_j s_*,\quad
 c_0=(m+2)s_*-\sum_j b_j,\qquad
 n=s_*^2+\frac12\sum_j\frac{c_j^2}{k_j}.
$$

In a mixed support $w_S=s_*$ and $2s_*$ is an integer at most four.
Marks dropped earlier have weight $s_*$, so this step preserves $W$.

**Large degree.** Since $2n=U^2\le2s_* W$, a mixed support gives
$W\ge n/2$. For a pure support Cauchy–Schwarz yields
$n\ge s_*^2(1+2/m)$, hence $W\ge\sqrt{n(1+2/m)}$.
For $n\ge8$ both bounds exceed three. The pure estimate needs no
lattice input. In particular it also answers the large-degree
question for elementary sites. An elementary mixed site already
satisfies $n\le4$ since $S\cdot T\ge1/2$.

**Small degree.** Here is the complete table. Equal KK weights are
grouped together. A pair $(k,w)$ lists total KK label and weight.
The count includes every splitting by labels up to permutation and
excludes spectators.

| $n$ | $s_*$ | Active oscillator | KK groups | $W$ | Count |
|---:|---:|:---:|:---|---:|---:|
|1|1|yes|none|1|1|
|2|1|no|$(2,2)$|2|2|
|3|1|no|$(1,3)$|3|1|
|3|$3/2$|no|$(6,2)$|2|11|
|4|2|yes|none|2|1|
|4|$5/3$|no|$(6,2),(1,3)$|3|11|
|5|2|yes|$(2,3)$|3|2|
|5|2|yes|$(4,5/2),(1,3)$|3|2|
|6|2|no|$(4,3)$|3|5|
|7|$7/3$|no|$(7,3)$|3|15|

In particular $W\le n\le3W$. Species weights can have denominator
two or three. The two rows for degree five have the same leading
weight and species rate.

## Reproducing the proof

Set $s_*=B/C$. In the pure case $C=m+2$, $B=\sum b_j$ with
$B^2\le 7m(m+2)$ by the pure estimate. In the mixed case $C=2$,
$1\le B\le4$. Write $q_j=C b_j-k_j B>0$. Then $\sum q_j=2B$ for
a pure support and $\sum q_j<2B$ for a mixed support. The integer
energy and peak are

$$
 E=840 B^2+\sum_j(420/k_j)q_j^2=840 C^2 n,\qquad
 L=\max_j (420/k_j)b_j ,
$$

where a mixed support also includes $210 B$ in the maximum.
All labels divide 420. Given remaining dimension $m'$ and remaining
budget $r$, choose $1\le k\le m'$ and
$\lfloor k B/C\rfloor < b\le\min(\lfloor(kB+r)/C\rfloor,k(k+2))$.
Subtract $k,q$ and add the energy term. An empty remainder is accepted
only with the required budget condition and a positive integral degree
at most seven.

[Frames.lean](Frames.lean) proves the nine possible triples
$(n,s_*,W)$ for arbitrary **ordered** support lists. Theorem
*complete* proves coverage by induction. Theorem *checked* uses
kernel reduction, and *classify* combines them. Lean checks this
integer implication. The geometric and differential reductions, the
finer group counts and the physical hypotheses are separate.

[frames.py](frames.py) solves the norm problem in the other direction.
It picks $n$, enumerates KK projections up to
$\lfloor\sqrt{n k(k+2)}\rfloor$ by Cauchy–Schwarz and inverts the
frame Gram matrix. Before imposing the absolute bounds there are
14 extra supports, including three with $W=4$.

[models.py](models.py) checks actual solutions for all 51 supports.
Use $P=\prod_{i=1}^n s_i$, metric $I/2$ in logarithmic coordinates,
and orthogonal spectator coordinates with the same metric. Each
listed vector $Y$ is the gradient of $-\log m_Y$ by taking
$m_Y=\exp(-Y\cdot x)$ with the metric product and logarithmic
coordinate vector $x$. Group the seed columns as specified in the
code. The tests verify the lattice, Gram and cone identities exactly.
These are local models. No UV completion is asserted.

A genuine competing example has $P(s,t)=st(s+t)$. Its negative
logarithm has positive Hessian from the two diagonal terms and a
positive semidefinite summand. The tower $m^2=P^{-1}$ has
$Y=U/2$, $Y^2=3/2$, $T_i\cdot Y=1$ and $w=3$. Neither constituent
degree $d_i$ is constant.

~~~sh
lean +leanprover/lean4:v4.36.0 research/d13/Frames.lean
python3 research/d13/frames.py
python3 research/d13/models.py
python3 research/d13/picard.py
python3 research/d13/one_ray.py
python3 research/d13/cubic.py
~~~

The Lean file imports only Std. It reports the three standard axioms
propext, Classical.choice and Quot.sound. The Python scripts use the
standard library and assertions.

## Why a single ray is insufficient

Here is an exact test of the open-sector hypothesis. Put

$$
 P=t^3\frac{131s+149t}{19s+261t},\qquad
 m_1^2=t^{-13/5},\qquad m_4^2=s^{-1/2}t^{-13/10}.
$$

On $s=t$ the degrees are $d_1=2/5,d_2=13/5$. In logarithmic
coordinates the metric is
$2G=\operatorname{diag}(d_1,d_2)-v(1,-1)^t(1,-1)$ with $v=13/70$.
It is positive definite. The two gradients have Gram entries
$3/2,1/2,3/4$, exactly those of $K_1,K_4$. Their constituent integer
columns are $(0,1)$ and $(5,2)$. Moreover

$$
 U=(6K_1+8K_4)/5,\qquad w_1=13/5,\quad w_4=9/5 .
$$

[Check the fractions](one_ray.py). The rule fails off the diagonal.
For instance $K_1\cdot T_2=(13/5)/d_2$ varies with $s/t$.

One can even keep the Gram matrix fixed near the ray. To see this,
write $r=f/3$ and $\theta=\log(s/t)$. The metric is
$(3/2)dr^2+g(\theta)d\theta^2$ since $G(U,\cdot)=df$ and $U=2\partial_r$.
Integrate $\sqrt g\,d\theta$ to straighten the second coordinate and
extend the two marks as constant vectors in this flat chart. They are
again negative log-gradients of positive masses and keep the same radial
powers. The constituent grid still fails nearby. Indeed with
$p=131s/(131s+149t)$ and $q=19s/(19s+261t)$ one has $d_1=p-q$ and
$g/d_1^2=(p+q)/(2d_1)-1/6$, which varies. Thus the transverse
component of $T_1$ varies against a fixed spanning pair.

This example tests the implication from one-ray data. No top-down
realization, spectrum of charges, or global quantum-gravity model is
claimed.
