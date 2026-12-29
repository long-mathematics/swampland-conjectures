# D13 · Convergence of every fixed scalar KK level

29 December 2026. Research draft, independent adversarial audit pending.
[Volume theorem and scope](polar.md) · [Checks](spectral_check.py)

The class asymptotic alone does not imply an eigenvalue asymptotic.
We prove a fixed-measure spectral statement which also treats a
collapse in stages by composing two fibrations. No curvature bound
is used in the convergence argument.

## Metric input

Let $X$ be a smooth connected projective threefold, $p:X\to Z$
a morphism with connected fibers onto a normal projective variety of
dimension $1\le d\le3$, $A$ a real ample class and $L=p^*A$.
Put $r=3-d$. Use Kähler classes $\beta_t\to L$ with
$V_t=\beta_t^3$, $v_t=(\beta_t|_{F})^r$ for the general fiber, and

$$
 V_t/(\tbinom{3}{d}v_t A^d)\to 1,\qquad 3 L\beta_t^2/V_t\to d.
 \tag{1}
$$

These are the two numerical identities proved in the
[volume argument](polar.md). Fix a probability measure $\mu$ on $X$
with an $L^{1+\epsilon}$ density against a smooth volume form.
Let $\nu=p_*\mu$. Suppose the following hold.

* The positive closed currents $\omega_t\in\beta_t$ and
  $\theta\in A$ have bounded potentials and
  $\omega_t^3=V_t\mu$, $\theta^d=A^d\nu$.
  Use the bounded-potential products, on a resolution for $Z$.
* On fixed dense Zariski opens $X^\circ,Z^\circ$ they are smooth
  Kähler metrics with smooth positive probability densities.
  Shrink the opens so $p$ is a proper submersion over $Z^\circ$
  before deleting the exceptional set upstairs, and
  $X^\circ\subset p^{-1}(Z^\circ)$ meets each such fiber in a
  connected dense open. This is possible in the application below.

An important example uses a projective Calabi–Yau fibration
$f:M\to X$ from a smooth projective manifold with trivial canonical
bundle and connected fibers. Push down the normalized volume of its
holomorphic volume form to get $\mu$. Take the canonical base metrics
for $f$ and $p f$, respectively. The metric input is the
[Calabi–Yau setting and (2.4) of Gross, Tosatti and Zhang, v2](https://arxiv.org/pdf/1911.07315v2).
It includes $f$ the identity on a Calabi–Yau threefold. The density
condition on $\mu$ follows directly. For fixed smooth Kähler forms
$\eta$ upstairs, $\xi$ downstairs, put
$g=(f^*\xi^3\wedge\eta^{\dim M-3})/\eta^{\dim M}$.
In charts $g$ is comparable to a sum of squares of holomorphic
maximal minors. A small negative power is integrable by local
integrability for a nonzero holomorphic function and compactness.
On regular fibers the density is the integral of a smooth bounded
factor times $g^{-1}$ against $\eta^{\dim M-3}$. The fiber volume is
constant by closedness. Jensen followed by fiber integration bounds
the $1+\epsilon$ moment by a constant times $\int_M g^{-\epsilon}\eta^{\dim M}$.
The critical locus carries no volume. Remove the critical values of
the two fibrations and of $p$, shrinking downstairs further if needed.
A connected smooth complex fiber stays connected on removing a
proper analytic subset.

## Statement

Use the scalar Dirichlet form $\int |du|_\omega^2\,d\mu$ on the
regular open, closed from smooth compactly supported functions.
We use the same metric normalization upstairs and downstairs.
The eigenvalues of the nonnegative Friedrichs Laplacian are discrete,
including a simple zero. For every $j\ge0$, counting multiplicity,

$$
 \lambda_j(\omega_t)\ \longrightarrow\ \lambda_j(\theta).
 \tag{2}
$$

For comparison, [Székelyhidi, v1, Introduction](https://arxiv.org/pdf/2505.14939v1)
studies Gromov–Hausdorff limits of Ricci-flat metrics along a linear
semiample degeneration. Here we ask only about the spectrum and
currents. The intermediate space can already be a base with singular
metric and the classes need not trace a straight line.

For the unscaled metric $\widehat\omega_t=t^\rho\omega_t$ in $J_t$
this gives the promised coefficient, in the convention $m_j^2=\lambda_j/B$,

$$
 \frac{\lambda_j(\widehat\omega_t)}{B(t)\mathcal T(t)^w}
 \ \longrightarrow\
 \frac{\lambda_j(\theta)}{B_0(n/2)^w},\qquad w=\rho+n/2 .
$$

This concerns each fixed index. It is not a uniform counting law as
$j$ increases, nor does it identify all physical states.

An [exact check](spectral_check.py) uses Fourier modes on products
of square elliptic curves. Run from the repository root with

~~~sh
python3 research/d13/spectral_check.py
~~~

It checks the first 64 levels, including zero and repeated values,
on 78 rays at two scales and the separate [fractional proxy](bundles.md)
at three scales. The check tests the normalization and the power
laws on split products. It does not simulate a singular fiber.

## 1. Form domains and compactness

The analytic complements have zero capacity for these forms. On a
resolution enclose the complement in a hypersurface, and let
$u\le0$ be a logarithm of the squared norm of a defining section.
Choose smooth convex truncations $u_N$ equal to $u$ for $u\ge-2N$
and constant below $-3N$, with derivative between zero and one.
Then $|u_N|\le 3N+O(1)$ and $dd^c u_N\ge-C\omega_0$ for a fixed
smooth Kähler form. For a metric current $T$ in dimension $a$,
integration by parts with the closed positive current $T^{a-1}$
gives

$$
 \int du_N\wedge d^c u_N\wedge T^{a-1}=O_T(N).
$$

Indeed $dd^c u_N\wedge T^{a-1}$ has total integral zero and uniformly
bounded negative mass. Cut off at levels $-2N,-N$ with derivative
$O(1/N)$. The energy tends to zero, and the cutoff tends to one
almost everywhere. Extra hypersurfaces used in this construction
have measure zero. Thus constants belong to the form domains.
The same cutoffs and truncation in function values show that any
locally weakly differentiable function on the regular open with
finite energy and finite squared norm belongs to the closed domain.
One first handles bounded functions by the product rule, then
truncates general ones and uses ordinary local smooth approximation.
In particular shrinking either open by further analytic subsets
has no effect.

On $X^\circ$ we have, for a fixed $q>1$ and all large $t$,

$$
 \|u-\mu(u)\|_{L^{2q}(\mu)}^2
 \le C \int |du|_{\omega_t}^2\,d\mu .
 \tag{3}
$$

Here we use [Guo, Song and Sturm, v1, Corollary 1.1](https://arxiv.org/pdf/2612.34995v1#page=2).
For the smooth approximation choose a smooth probability density
approaching the fixed density in $L^{1+\epsilon}$, strictly positive
and uniformly bounded in that norm. Solve the smooth volume equation
in the fixed class $\beta_t$ for each approximation. The estimate
uses only that bound, the fixed background and an upper bound on
$\beta_t\cdot[\xi]^2$, uniform here. For each fixed $t$ the normalized
potentials converge uniformly by
[Dinew and Zhang, v2, Corollary 1.4](https://arxiv.org/pdf/0711.3643v2).
The bounded-potential wedge products then converge weakly, also by
integration by parts in their telescoping difference. This passes
(3) to compactly supported smooth tests since the energy uses
$\omega_t^2/V_t$. Density gives (3) on the domain. In this use of
the recent Sobolev estimate one can instead assume directly the
uniform inequality (3).

Now let a sequence of functions have uniformly bounded squared norms
and energies as $t\to\infty$. On a compact coordinate patch in
$X^\circ$ their first derivatives are bounded in $L^1$. Indeed for a
fixed smooth background use
$|du|_0\le |du|_{\omega_t}\sqrt{\operatorname{tr}_0\omega_t}$,
Cauchy–Schwarz, and the bounded mass of the classes against the
background. The smooth measure $\mu$ is locally comparable to the
background volume. Local compactness in $L^1$ and a diagonal choice give
almost everywhere convergence on a subsequence. By (3) and uniform
integrability this is strong $L^2(\mu)$ convergence. The argument
also works with $t$ fixed, giving a compact form embedding on $X$.

## 2. The current limit

Pass to a weak subsequential limit $T$ of $\omega_t$. It belongs
to $L$ and is positive and closed. On the regular fibration it is
$p^*S$ for a positive current $S$ in $A$ on the base, interpreted on
a resolution. Here are details. Use a smooth semipositive representative
of $A$ coming from projective embeddings and positive real combinations,
and a global potential for $T$ relative to its pullback. On every
compact connected smooth fiber it restricts to a plurisubharmonic
function, hence is constant or identically minus infinity. Local
sections give the descended potential. It extends across the omitted
analytic set on a resolution by the removable singularities theorem
for locally bounded-above plurisubharmonic functions, after adding
local smooth potentials. The uniform upper bound comes from compactness
of $X$. In particular

$$
 \int_{Z^\circ} S\wedge\theta^{d-1}\le A^d .
 \tag{4}
$$

For this inequality form the product with the bounded potentials of
$\theta$ on the resolution. It has the cohomological total mass even
if $S$ has an unbounded potential, since one starts with $S$ and
wedges successively with bounded-potential currents.

We show $S=\theta$ on $Z^\circ$ using a determinant comparison.
Choose a smooth horizontal splitting locally over the regular base.
Let $H_t$ be the horizontal block of $\omega_t$, and $\gamma$ any
smooth positive Hermitian form on this coordinate open with
$\gamma^d=\theta^d$. Use complex traces. Disintegrate
$\mu=\nu(dz)\mu_z$. On the smooth part of a fiber write
$\omega_t^r|_{F_z}/v_t=h_t\,\mu_z$. The integral of $h_t$ is at most
one. This follows by restricting the bounded potentials to the compact
smooth fiber, or by fiber integration of the closed product. For
$r=0$ use the one-point measures.

Taking the determinant by the vertical block replaces $H_t$ by its
Schur complement, which is no larger than $H_t$. Arithmetic-geometric
mean and the volume equation therefore give

$$
 \frac{\operatorname{tr}_\gamma H_t}{d}\ \ge\
 \left(\frac{V_t}{\binom3d\,v_t A^d h_t}\right)^{1/d}.
$$

The factor $\binom3d$ comes from the top wedge of the two blocks.
For $0\le\chi\le1$ smooth compactly supported upstairs,
Jensen's inequality gives, for almost every $z$,

$$
 \int\chi h_t^{-1/d}\,d\mu_z
 \ge \left(\int\chi\,d\mu_z\right)^{1+1/d}.
$$

Multiply the trace estimate by $\chi$ and a nonnegative test function
of $z$, and integrate. The left side passes to the weak current limit
because the support upstairs avoids the singular sets. For $p^*S$ the
horizontal trace is just the base trace. Sending the cutoffs increasingly
to one gives $\operatorname{tr}_\gamma S\ge d$ as a measure inequality
relative to $\nu$, by (1). More explicitly on the left the fiber
weight is $\int\chi\,d\mu_z$ computed using the smooth relative
density on the regular open. Its increasing limit is at most one
everywhere by lower semicontinuity and the almost everywhere
probability normalization. Thus dropping that weight only increases
the left side, including for a singular part of $S$.

With $\gamma=\theta$, (4) forces equality and rules out a singular
part there. Taking a countable dense set of determinant-one changes
in a smooth local $\theta$-orthonormal frame gives the inequality
almost everywhere for every such $\gamma$. A positive matrix of
trace $d$ with these inequalities is the identity. For example,
differentiate at the identity in all traceless Hermitian directions.
Hence the weak limit is $p^*\theta$ on the regular open, independently
of the subsequence.

## 3. Energy convergence

Suppose $u_t\to u$ in $L^2(\mu)$ with bounded energies. For any
smooth real vector field $W$ compactly supported in $X^\circ$,

$$
 \liminf_t\int |du_t|_{\omega_t}^2\,d\mu
 \ \ge\ 2\int du(W)\,d\mu-\int |W|_{p^*\theta}^2\,d\mu .
$$

This follows by completing the square, integrating the first term
by parts against the fixed smooth density on the support, and using
the current limit in the second. Varying the size and sign of every
vertical $W$ forces the vertical distributional derivatives of $u$
to vanish. By local product charts and connectedness of the regular
fiber, $u=v\circ p$ almost everywhere. Taking the supremum over
horizontal test fields gives the lower bound
$\int |dv|_\theta^2\,d\nu$. In detail the distribution on horizontal
fields is bounded in the $L^2$ norm pulled back from $\theta$,
so it has an $L^2$ covector representative. In product coordinates
this representative is the weak derivative of $v$ in base variables,
independent of the fiber. Fiber integration gives its norm. Step 1
then places $v$ in the base form domain.

For the other inequality consider the positive horizontal inverse
forms on $p^*T^*Z$, measured against $\mu$. In a local coframe these
are matrix-valued measures. For any fixed smooth horizontal covector
$\xi$ the pointwise inequality

$$
 |\xi|_{\omega_t}^2\ge 2\xi(W)-|W|_{\omega_t}^2
$$

and the current convergence imply that every local weak limit
dominates the inverse form of $\theta$ times $\mu$. Use a horizontal
lift of the $\theta$-dual of $\xi$ and test with compactly supported
nonnegative functions. In complex trace convention the available mass is

$$
 \int_{X^\circ}\operatorname{tr}_{\omega_t}p^*\theta\,d\mu
 \ \le\ \frac{3 L\beta_t^2}{V_t}\longrightarrow d.
$$

The upper bound follows from the cohomological mass of the bounded
products. The limiting lower bound already uses all $d$ units.
Consequently the matrix measures converge on compact subsets,
and no trace mass escapes. For every $v$ smooth compactly supported
on $Z^\circ$ the pullbacks therefore converge in energy to its
base energy. Indeed the integrands are bounded by a fixed multiple
of the trace outside compact subsets. The real-form convention merely
doubles both complex traces. Pullback preserves the $L^2$ norm.

By density and a diagonal choice every base form-domain function
has a sequence of lifts with convergent energies and strong norm
convergence to its pullback. Applying Step 1 to lifts of a bounded
sequence in the base domain proves compactness of that embedding too.
The domains contain constants and the opens are connected, so zero
is simple. Apply the min-max principle to a fixed finite family of
smooth approximations of base eigenfunctions for the upper bound.
For the lower bound take orthonormal eigenfunctions up to index $j$
on a subsequence attaining the lower limit. Strong compactness
preserves orthonormality and the lower energy inequality applies to
all fixed linear combinations. This proves (2).
