# D13 · Varying frames and the exceptional rays

29 December 2026. Research draft, independent adversarial review pending.
[Sector theorem and conventions](README.md) · [Cubic checks](cubic.py)

We give a version in which the principal frame, tower labels, and
integral projections can be selected separately at each field ratio.
It has no mass functions in its hypotheses. A positive homogeneous
cubic shows why nongeneric rays need attention.

## Statement for the rates

Use $P,G,T_i,d_i,U$ of the [sector theorem](README.md) on a connected
open set of positive flowing coordinates, with $P$ rational homogeneous.
For each ray to be tested suppose there are active principal marks
$Y_j$ obeying the frame Gram and dimension rules, and $U$ is in their
positive cone. As before let $h_j=k_j$ for a KK mark and $h_j=2$
for an oscillator. Require only at the ray being tested that

$$
 A_{ij}=h_j T_i\cdot Y_j\in\mathbb Z .
$$

The leading radial rate is $W=\max_j U\cdot Y_j$. To apply the result
to masses one must identify these rates with the physical rates.

**Theorem.** On each relatively compact open patch, outside a finite
union of proper algebraic loci, every such choice has the
[listed rates](README.md) if $n\le7$, and $W>3$ if $n\ge8$.

If choices are available on a dense set of directions, and the
selected leading rate has a continuous extension, the same conclusion
on the **leading** rate holds throughout the patch. For fixed $n$ that
rate is even constant on a connected patch. In particular, directions
given by positive integral charge vectors up to rescaling suffice when
they are dense. An arbitrary alternative assignment on an exceptional
ray need not have the continuous value.

## Rigidity for logarithms of exponential sums

Let $g=\log(N/D)$ on an open ball in a Euclidean space, where $N,D$
are finite real linear combinations of exponentials of real linear
forms. Suppose neither vanishes and the ratio is positive. If
$\|\nabla g\|^2=c$ is constant, $g$ is affine.

To prove this, induct on dimension. The zero-dimensional and $c=0$
cases are immediate. Differentiation gives
$\operatorname{Hess}(g)\nabla g=0$, so the local gradient curves have
zero acceleration. At any $y$, put $v=\nabla g(y)$. For small $t$,

$$
 N(y+tv)=e^{g(y)+ct}D(y+tv).
$$

After collecting terms with equal exponents in $t$, neither side is
zero. Linear independence of distinct real exponentials shows that
$v\cdot(\lambda-\mu)=c$ for at least one pair of numerator and
denominator exponents $\lambda,\mu$. There are finitely many pairs.
The product of their analytic differences from $c$ vanishes on the
ball, so one factor vanishes identically. Thus one directional
derivative along a nonzero constant vector is fixed. On the central
slice perpendicular to that vector the squared norm of the tangential
gradient is constant. The restriction is again the logarithm of a
ratio of exponential sums. Induction makes it affine there, and
integration of the constant derivative proves the lemma on the ball.

If $g$ is affine, its gradient is a difference of original exponents.
This follows from $N=e^g D$ and linear independence, for example by
restricting to a generic line.

## Proof of the theorem

Order the marks and define the positive definite matrix
$R_{ij}=2h_i h_j Y_i\cdot Y_j$. Its entries depend only on the
labels. With $d=(d_i)$ and $b=A^t d$ we have $b_j=h_j U\cdot Y_j$.
Because $U$ belongs to the span, its squared length implies

$$
 b^t R^{-1}b=n.
$$

For fixed labels and $A$ this is an equation of rational functions of
the flowing coordinates. The labels range over a finite list, and on
compact subsets Cauchy–Schwarz bounds each integer in $A$ using
$\|T_i\|$ and $\|Y_j\|$. Discard the zero loci of the equations that
are not identities. For any remaining assignment the equation holds
identically. This argument is local. To obtain a locally finite
exceptional cover one can restrict the finite unions to members of a
locally finite relatively compact open cover.

Fix such an identity, $L=R^{-1/2}$ symmetric, and a base point $s$.
On a ball about zero consider

$$
 g(y)=\log P\big((s_i\exp((ALy)_i))_i\big).
$$

The gradient is $L b$ at the transformed point and its squared norm
is $n$. The lemma applies. At zero the gradient is therefore of the
form $LA^t(\alpha-\beta)$ for exponent vectors of the numerator and
denominator of $P$. In particular $b$ is integral. The rational
function $b(s)$ takes values in a fixed finite set and hence is constant.

For each column $a$ of $A$, differentiate $b_j=\sum_i a_i s_i f_i$
in the single direction $(a_i s_i)_i$. This gives
$-\sum_{i,l}a_i a_l s_i s_l f_{il}=\sum_i a_i^2 d_i$.
Thus the same Cauchy bound in [the sector proof](README.md) applies
at a single point, without differentiating any mark or assuming it
extends to a neighborhood. The verified finite implication and the
large-degree inequality now give the result.

For the continuity assertion, the complement of finitely many proper
algebraic loci in a patch is open dense. Its intersection with a dense
set of available directions is dense. There are only finitely many
possible rates for fixed $n$ there, since the labels and the bounded
integer radial projections are finite. This also keeps strictness
above degree seven. Continuity gives the assertion.

## A positive cubic with a fractional leading rate

Write $s=(x,y,z)$ and take

$$
 P=x^3+z^3+62y^3+29y(x^2+z^2)+16xz(x+z)
      +147y^2(x+z)+320xyz .
$$

All coefficients are positive. The leading principal minors of
$\operatorname{Hess}P$ have signs $+,-,+$ on the whole positive
orthant. Expanding them gives respectively 3, 6 and 10 coefficients,
all with the indicated signs, as checked [over the integers](cubic.py).
Hence that Hessian has signature $(1,2)$. Euler's formula shows
$\operatorname{Hess}P$ is negative definite on the kernel of $dP$,
which is orthogonal to the positive radial direction for this form.
It follows that $-\operatorname{Hess}\log P$ is positive definite.

At $(1,1,1)$ the metric in logarithmic coordinates and the degrees are

$$
 G=\frac1{32}\begin{pmatrix}7&4&1\\4&16&4\\1&4&7\end{pmatrix},
 \qquad d=(3/4,3/2,3/4).
$$

Use three squared masses $m_j^2=\prod_i s_i^{-B_{ij}}$, with
the following exponents and negative log-mass gradients on the diagonal
(written as rows of $Y$),

$$
 B=\frac14\begin{pmatrix}1&3&3\\4&2&6\\3&2&0\end{pmatrix},\qquad
 Y=\begin{pmatrix}0&2/3&4/3\\5/3&-1/6&1\\1&3/2&-1\end{pmatrix}.
$$

Direct multiplication gives $2GY^t=B$. The Gram matrix is that of
a $(3,3,1)$ frame, $U=(3/2)Y_1+(3/4)Y_2+(3/4)Y_3$, and

$$
 A=\begin{pmatrix}1&3&1\\2&1&1\\3&2&0\end{pmatrix},\qquad
 (w_1,w_2,w_3)=(2,7/4,9/4).
$$

Thus all constituent projections are integral and the leading
weight is $9/4$. This is a pointwise model. It has no claim to a
quantum-gravity completion.

**An alternative with a flat metric.** Let $L_0$ have three identical
rows $(1,2,1)/4$, let $J$ be the all-ones matrix and set
$L=L_0+\sqrt6(3I-J)/12$. All entries are positive and $L\mathbf1=\mathbf1$.
Replace $P$ by $\prod_i (Ls)_i$. The logarithms of $(Ls)_i$ make the
metric $I/2$. At the diagonal the old logarithmic coordinates have
metric $L^t L/2=G$ with the same $d$. Take the tower vectors constant
in the new coordinates, equal there to the images $L Y_j^t$.
These are gradients of linear functions and preserve the Gram matrix,
cone relation and rates everywhere. The constituent lattice fails off
the diagonal. For example the first constituent in the new coordinates
is proportional to $(L_{i1}/(Ls)_i)_i$, with nonconstant direction.
A continuous set of integer pairings with three fixed independent marks
would force it constant. The example therefore also tests the need for
lattice control when the tower geometry itself does not change.

## Two ways to use the result

**Dual coordinates.** Suppose $G$ is positive definite in the flowing
variables. Take $p_i=\partial_i f$, locally invertible, and
$Q(p)=1/P(s(p))$. Euler gives $\sum_i s_i p_i=n$, so that
$d\log Q=-\sum_i p_i\,ds_i=\sum_i s_i\,dp_i$. In particular
$d_i=p_i\partial_{p_i}\log Q$ and $Q$ is homogeneous of degree $n$.
Everything in the rigidity proof works if $Q$ is rational in place of
$P$. The exceptional sets are then algebraic in the dual coordinates.
The derivative estimate is still made in the original coordinates
after $b$ has been shown constant.

For instance the threefold volume $V(v)=\kappa(v,v,v)/6$ yields
$s=\nabla V(v)$ and $P(s)=V(v)^2$ as in
[Lanza et al., (6.20)–(6.23)](https://arxiv.org/pdf/2104.05726v3#page=51).
On an invertible positive patch, $p=v/V(v)$ and $Q(p)=V(p)$.
This covers the full homogeneous cubic change of coordinates.
A restriction where some fields have stopped flowing needs a separate
check of the new leading model.

**Bounded variation across field ratios.** Let the physical cutoff
$m_*$ be positive. Suppose along any piecewise smooth compact ratio
path $\gamma$ in a connected patch, $\log m_*(\sigma\gamma)$ is
absolutely continuous and the magnitude of its path derivative is
bounded almost everywhere by $C_\gamma$ times the speed in the
homogeneous metric, uniformly for large $\sigma$. For example, this
holds for continuous, locally piecewise smooth branches with finitely
many switches on the path and with gradients bounded by the frame
length bound. It also holds for a positive infimum of scales whose
logarithms have a common Lipschitz bound.

Dilation is an isometry of the homogeneous metric. Integrating along
the path bounds the difference of the two endpoint log masses
independently of $\sigma$. Consequently an exponent at one endpoint
holds at both. Comparability to a pure power also transfers. Thus
dense availability of the pointwise inputs and the identification
of the leading rate suffice in this setting, with no assumption about
continuity of the **limiting** rate. If the difference bound is only
$o(\log\sigma)$ the exponent still transfers. Neither bound alone
forces convergence of a nonzero multiplicative coefficient.
