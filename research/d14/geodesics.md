# Why the kernel correction vanishes on controlled geodesics

Use the [cubic notation](README.md). Let $X(s)$ be a unit-speed
geodesic with $F(X)=1$ on a tail in a fixed chamber. Choose a linear
functional $\ell$ killing $K$ with $\ell(D)=1$. This is possible since
$D\notin K$. Define
$$
t=\ell(X),\qquad A=t^2(X-tD).
$$
Assume $t\to+\infty$ and $A$ stays in a compact set where $q(A)>0$
and $H_A|_K$ is negative definite. The shapes themselves need not be
in the open cone. We do not assume an exponential rate, convergence
of $A$ or bounds on its derivatives. We prove $J_A H_A A\to0$.

## The differential equation

Use the constrained energy Lagrangian $-H_X(X',X')/4$ on the unit
slice. Its Euler equation is
$$
H_X X''+\tfrac12 H_{X'} X'=dF .
$$
Indeed the right hand side is initially a multiplier times $dF$.
Pairing with $X$ gives $4-1=3$ by $H_X(X',X')=-2$ and the twice
differentiated constraint. Write $h=t'/t$, $B=A'-3hA$, so that
$X'=hX+t^{-2}B$. First $h$ is bounded since
$$
\|\nabla\log t\|^2=1/3-2\ell(H_X^{-1}\ell)/t^2=1/3+O(t^{-3}).
$$
Here $H_X^{-1}=t^2 H_{t^3 D+A}^{-1}$ and $\ell J_A=0$.

Set $M=H_{t^3D+A}^{-1}$. Substitution into the Euler equation gives
$$
B'=\big((1-3h^2)/2-h'\big)(t^3D+A)-\tfrac12 M H_B B .
$$
As $\ell(B')=0$, this yields both identities
$$
h'=(1-3h^2)/2-\ell(MH_B B)/(2t^3),\qquad
B'=-\tfrac12 [I-(D+t^{-3}A)\ell]M H_B B .
$$
In particular $|A''|\le c(1+|A'|^2)$ in any fixed Euclidean norm.
The operator in square brackets times $M$ tends uniformly to $J_A$
in the sense of error $O(t^{-3})$. The term involving $H_B B$ in
the expression for $h'$ is $O(t^{-6}|B|^2)$.

## Compact shape forces bounded velocity

Suppose speeds are unbounded on the tail. For each large integer
$n$ choose a late time of speed greater than $n^2$. Move to a time
within $n$ divided by the current speed if that improves the speed
by a factor greater than two. Repeat until no improvement is possible.
This terminates by continuity since total displacement in time is at
most $2/n$. Thus we have $s_n\to\infty$ of speed $v_n\to\infty$
with speed at most $2v_n$ on $[s_n-n/v_n,s_n+n/v_n]$.

Rescale to $Z_n(\tau)=A(s_n+\tau/v_n)$. These curves have bounded speed,
unit Euclidean speed at zero and bounded acceleration by the equation.
A diagonal subsequence converges locally in $C^1$ on the real line,
and the limiting equation by uniform block inversion is
$$
Z''=-\tfrac12 J_Z H_{Z'} Z'.
$$
After projection modulo $K$ this says $Z$ is affine there, hence
constant there by boundedness. On the resulting affine translate of
$K$ the equation is the geodesic equation of the positive Hessian
metric $G=-H_Z|_K$. This is an affine-linear matrix in the coordinates.
Its derivative $T$ is a constant symmetric three-tensor.

No such nonconstant complete geodesic can stay in a compact subset
of the region of positivity. Indeed for $v=Z'$,
$$
\frac{d}{d\tau}T(v,v,v)=-\tfrac32\|T(v,v,-)\|_{G^{-1}}^2.
$$
The expression on the left before differentiation is bounded by
compactness and constant metric speed. On translating toward positive
infinity extract another complete limit by the same compactness
argument. The cubic velocity is constant there, so acceleration
vanishes. A straight line in a compact set is constant, impossible
since the original limiting geodesic has positive constant metric
speed, retained in this second limit. This contradiction proves
bounded velocity.

## The radial rate and limiting shape

Now $B$ is bounded. The constraint gives $H_X(X,t^{-2}B)=-6h$,
so unit speed implies $-2=-6h^2+t^{-4}H_X(B,B)=-6h^2+O(t^{-3})$.
Eventually $h$ has fixed sign, necessarily positive since $t$ tends to
infinity. Thus $h=1/\sqrt3+O(t^{-3})$, $h'\to0$, and integration
gives $t\sim c e^{s/\sqrt3}$ with $c>0$. Put $a=\sqrt3$.

Here $A$ need not be assumed convergent. Translate time by any sequence
tending to infinity. Boundedness of $A,A',A''$ and a diagonal
subsequence give a complete limit $Z$ in $C^1$ on compact intervals,
solving
$$
Z''-a Z'=-\tfrac12 J_Z H_{Z'-aZ}(Z'-aZ).
$$
This follows by the uniform block inverse expansion. Modulo $K$ the
right side vanishes, so boundedness on the entire line forces $Z$ to
stay in one affine translate of $K$.

There use the positive metric $G=-H_Z|_K$. Its Christoffel term on
a vector $v\in K$ is $\tfrac12 J_Z H_v v$ by symmetry of the cubic.
Expanding the limit equation and using $J_Z H_Z Z'=Z'$ yields
$$
\nabla_s Z'=2aZ'+a^2\operatorname{grad}_G F.
$$
The energy $E=\tfrac12|Z'|_G^2-a^2 F(Z)$ has derivative
$2a|Z'|_G^2$. It is bounded, so the squared speed is integrable in
both time directions. Translates tending to either end again have
convergent subsequences as above. Every such limit is constant by
integrability and is critical for the restriction of $F$. There can
be only one such critical point among the limit shapes. Indeed the
region of the affine space where $-H_Z|_K$ is positive definite is
convex by linearity, and $F$ is strictly concave on it. Hence the two
limiting energies agree, forcing the whole solution to be constant.
Every original time sequence therefore has a subsequence with
$J_A H_A A\to0$, proving the assertion by compactness.

## Rate of convergence

In fact $A=A_\infty+O(t^{-3})$, $A'=O(t^{-3})$. Project the equation
for $B'$ modulo $K$. It gives $B'=O(t^{-3})$ there, since $J_A$
has image in $K$. Thus in a fixed complement the projection $U$ of
$A$ satisfies $U''-aU'=O(t^{-3})$. Integrate from infinity using
bounded velocity and $t^{-3}\asymp e^{-as}$ to obtain
$U'=O(t^{-3})$ and a limit with the same error. All limit shapes
therefore belong to a single affine translate of $K$. By the preceding
strict concavity argument they coincide, giving $A_\infty$. Also
$A'\to0$ from the complete limit argument.

Write $w$ for the $K$ component of $A-A_\infty$. The derivative
of $A\mapsto J_A H_A A$ in a direction $v\in K$ at $A_\infty$
is $2v$, since $H_{A_\infty}A_\infty$ restricts to zero on $K$.
Expanding the right hand side of the shape equation around
$(A_\infty,0)$ therefore gives
$$
(\partial_s-a)^2 w=O(t^{-3})+O((|w|+|w'|)^2).
$$
For a bounded solution and bounded derivative the inverse to
$\partial_s-a$ on a tail is integration from infinity with kernel
$-e^{-a(\sigma-s)}$ for $\sigma\ge s$. Applying it twice and writing
$M(s)=\sup_{\sigma\ge s}(|w|+|w'|)$ gives
$M(s)\le C(e^{-as}+M(s)^2)$. Since $M(s)\to0$ the quadratic term
can be absorbed. The circle Laplacian thus has error $O(t^{-3})$
in the radial coordinate of this note.

## An adversarial scaling path

Take $F=x^2y-z^3$ on $x,y,z>0$, $x^2y>z^3$, with $D=(1,0,0)$.
This cone is convex since $z<x^{2/3}y^{1/3}$ and the Hessian has
signature $(1,2)$. Here $K$ is the $z$-axis and $q$ is proportional
to $dy$. For fixed positive $z$ and $y$, $x\to\infty$ gives
$$
\Delta\log(yF^{-1/3})=1/2,\qquad
\|\nabla\log(yF^{-1/3})\|^2=4/3-z^3/(x^2y).
$$
The Laplacian is exact. This is a failed attempt at a circle
counterexample. The limit has the advertised slope, but the projection
is nonzero, and a regular geodesic as above cannot realize it.
Independently, on $F=1$ take $z^{3/2}=\sinh(\sqrt3\rho/2)$ and
$x=e^{t/\sqrt3}(1+z^3)^{1/3}$. Direct substitution gives
$d\rho^2+\cosh^2(\sqrt3\rho/2)dt^2$. A unit geodesic tending to
$\rho=0$ at $t\to\infty$ has conserved momentum one in $t$, hence
$\rho'=-\tanh(\sqrt3\rho/2)$ and $z$ decays as $e^{-s/\sqrt3}$.
The regular scaling ansatz would require $z=O(e^{-2s/\sqrt3})$.
This example is an algebraic metric test only. No physical tower or
UV realization is postulated.
