# The least charge for an isolated critical point in the Fermat period lattice

**Result for F06 and F07, independent review pending.** At the Fermat
point of the $2^6$ model with $\tau=i$, use the $(2,1)$ lattice,
covering-space charge $Q$ and 91 closed variables of the
[rank calculation](README.md). Include all orders of the holomorphic
Minkowski equations $W=\partial W=0$.

* The **least charge for isolation is 23**. If one restricts to even
  charges the answer is **24**.
* Every positive charge below 23 leaves at least one exact flat
  direction, in the sense of a positive-dimensional complex germ.
  Of the 7,024 orbits at charge 23, **exactly one is isolated**.
  Its [local algebra](critical.md) has length six. The orbit contains
  368,640 labelled fluxes. Full Hessian rank first occurs at charge 24.

The statement takes the model equations of
[Becker et al., v2](https://arxiv.org/pdf/2407.16758v2#page=12) and
[Rajaguru, Sengupta and Wrase, v2](https://arxiv.org/pdf/2407.16756v2#page=14)
as inputs. These charges are properties of a period lattice. The [cutoff comparison](budgets.md) excludes the charge-23 orbit for
a budget of 20. Its residual charge of five or seventeen for budgets
28 and 40 cannot be filled solely by brane-image pairs of charge two. The results do not establish a brane completion,
fix open-sector fields or settle generic and asymptotic tadpole bounds.

## Verification and scope

Use the [whole-lattice proof](README.md) for exhaustion and
[the local potential](critical.md#local-potential-in-algebraic-coordinates)
for the reduction to moments. The commands below run from the repository
root and use Python 3.10+ and a C++17 compiler.

~~~sh
python3 research/f06/run.py --ranks ranks.txt
python3 research/f06/critical.py
python3 research/f06/flat.py ranks.txt
python3 research/f06/expand.py ranks.txt
g++ -O3 -std=c++17 research/f06/moments.cpp -o moments
./moments research/f06/pair-sets.txt < ranks.txt
~~~

[flat.py](flat.py) checks the ranks-file digest and verifies
positive-dimensional families on **all 4,139 orbits through 22** and
7,023 further orbits at 23. The following assignments are disjoint.
Orbits are indexed from zero in the reproduced ranks file.

| Argument | Orbits |
|---|---:|
| Product of linear forms | 10,738 |
| Single coordinate axis | 218 |
| Phase symmetry and dimension | 173 |
| Two disjoint pairs with opposite parameters | 7 |
| Fixed or moving subspaces at charge 21 | 3 |
| Symmetric ternary quartics at charge 22 | 7 |
| Ternary quartics with one interchange at 23 | 12 |
| Simultaneous restriction at 23 | 1 |
| Intersection of solution germs at 23 | 2 |
| Square deformation at 23 | 1 |
| **Total** | **11,162** |

The single remaining orbit 2099 is the isolated rank-90 example.
The last two shell commands are an additional finite test of the product
families. The arguments below prove the all-orders assertions.

## Extending the 90 quartic directions to all 126

Let $F_0=\sum_{j=0}^5 x_j^4$, $F=F_0-T$ and let
$L_0,L_1$ be the two moment functionals of [critical.md](critical.md).
For this argument allow **any** homogeneous quartic $T$. Set
$$
I_a(F)=L_a\big(\exp(F_0-F)\big),\qquad f=I_0+yI_1 .
$$
The same factorial bound gives convergence near $F_0$. At $y=0$
it suffices to prove that $I_0,I_1$ and all quartic derivatives of
$I_0$ vanish.

Each $L$ satisfies $L(\partial_j h)=4L(x_j^3h)$ on polynomials.
On a monomial this is the Gamma recurrence, with residue three giving
zero. Applied coefficientwise to $(Ax)_j\exp(F_0-F)$ and summed over
$j$, the identity gives
$$
L\big(((Ax)\cdot\nabla F)\exp(F_0-F)\big)=\operatorname{tr}(A)I(F).
$$
It follows by differentiation along a matrix path that for $B$ near
the identity
$$
 I(F(Bx))=(\det B)^{-1}I(F).
$$
Indeed, for $F(Bx)$ use $A=B^{-1}B'$ in the preceding identity.
This handles both moments and, by the chain rule for a fixed $B$, all
quartic derivatives. It applies to each flux summand separately.

The map from a quartic in the 90 specified directions and a change of
variables near the identity to a general quartic is locally invertible.
At the origin the additional 36 tangent vectors are the distinct
monomials $4x_i^3 x_j$, complementary to the allowed monomials.
Consequently an extended family whose first derivative survives in
$$
R=\mathbb C[x_0,\ldots,x_5]/(x_0^3,\ldots,x_5^3)
$$
gives a nonconstant family in the prescribed variables. This change of
coordinates matters beyond first order.

## A paired functional

Write $\zeta=\exp(\pi i/4)$. Choose disjoint ordered pairs $(i,j)$
with $i<j$, one or two pairs in total, and attach $k\in\{0,1,2,3\}$
to each. Let $\rho=\zeta \mathrm i^{\,k}$ and $\eta=\rho^{-1}$ for that
pair, with $\mathrm i=\sqrt{-1}$. The associated subspace $D$ is cut
out by $x_i=\eta x_j$ for all selected pairs.

In each pair take the three choices
$(\alpha_i,\alpha_j)=(s,2-s)$, $s=0,1,2$, with $u$-coefficients
$$
 1,\quad \mathrm i^{\,k},\quad \mathrm i^{\,1+2k}.
$$
Use their product for two pairs. Fix the remaining exponents to give
total degree four. Allow an arbitrary complex multiple. In the scaled
amplitudes $a_\alpha=\zeta^{d_\alpha}u_\alpha$ these three factors
are proportional to $1,\rho,\rho^2$. We call the resulting vector a
paired summand. Individual summands need no integrality assumption.

**Vanishing lemma.** For a paired summand, if $T$ vanishes on $D$ then
$F_0-T$ satisfies the two moment equations and all the quartic derivative
equations at $y=0$ near $F_0$.

To see this, first fix all unpaired exponents and the total degree
within each pair of a monomial being evaluated. Each paired degree must
be $4h+2$ for a nonzero moment. For the monomial
$x_i^m x_j^{4h+2-m}$, either functional has dependence on $m$ proportional
to
$$
    \eta^m\left(\frac{3-m}{4}\right)_h .
$$
In fact, let $m=4b+r$ with $0\le r\le2$. The phase from the scaled
amplitudes in $L_0$ is $\rho^{2-r}$ and in $L_1$ it is
$\overline{\rho}^r$. Both are a constant times $\eta^r$.
The rising factors are
$((1+r)/4)_b((3-r)/4)_{h-b}$. Reversing the first $b$ factors of
$((3-m)/4)_h$ gives the sign $(-1)^b$ canceled by
$\eta^{4b}=(-1)^b$. When $r=3$ the formula is zero, since $b<h$.
Thus the dependence is evaluation on the linear subspace after applying
a polynomial of degree $h$ in $x_i\partial_i$.

Apply this observation to $T^n$ for both functionals and to $x^\beta T^n$
for $L_0$ with $|\beta|=4$. The total residue degrees for $L_0,L_1$
are 8 and 4 respectively. Subtracting the residue degree from the total
degree and dividing by four bounds the sum of the paired $h$ by $n-1$.
Terms of negative resulting degree vanish. On the other hand $T^n$
belongs to the $n$th power of the ideal of $D$. This stays true after
multiplication by $x^\beta$ and extraction of each component of the
chosen degrees, since the ideal generators are homogeneous in those
degrees. Every operator of order at most $n-1$ therefore gives zero
upon restriction. This proves the lemma, including the constant terms
by their degrees.

**Product certificates.** Each line of [pair-sets.txt](pair-sets.txt)
gives an orbit index followed by one to four hyperplane indices. We use
lexicographic order on $(i,j,k)$, starting with $(0,1,0)$ at zero.
The checker verifies by Gaussian integer elimination that the flux
belongs to the span of the corresponding single-pair summands.
The product of these linear equations is nonzero in $R$, checked at
$\zeta=192$ modulo 1009. If its degree is smaller than four, multiply
it by a monomial to reach degree four while retaining a surviving
monomial. This is possible since the upper exponents are all two and
the total capacity is twelve. The resulting quartic vanishes on every
listed hyperplane. Apply the lemma to each summand and use a scalar
multiple of the quartic as $T$. Both moments vanish by additivity,
including the conjugation in $L_1$. The coordinate argument above
finishes the construction.

The product list was found by searching spans after modular reduction.
Only positive membership certificates enter the proof. [moments.cpp](moments.cpp)
separately builds the polynomial product, then checks the two moments
and all 126 quartic derivatives through order five for every such
vector over $\mathbb Z[\zeta]$. It never uses the linear span calculation.

## Axes, phase symmetries and lines

For a single deformation $T=t x^\beta$ at $y=0$, a nonzero term requires
some $m=n\beta\bmod4$ to be a support label, its complement to be a
support label, or $\mathbf 2-m-\gamma\bmod4$ to be a support label for
some allowed deformation $\gamma$. These are exactly the residue tests
for the two moments and ordinary derivatives. Test the four values of
$n\bmod4$. If all possibilities fail, the entire axis works.

For the symmetry test take $n\in(\mathbb Z/4)^6$ with last coordinate
zero and $n\cdot\alpha=t$ constant modulo four on the flux support.
Put $c=2\sum_j n_j$. Give $z_\beta$ weight $n\cdot\beta$ and $y$
weight $c-2t$ modulo four. Then $f$ has weight $w=c-t$ by the residue
rules. Let $d_j$ count variables of weight $j$. On the fixed linear
subspace of dimension $d_0$ only the $d_w$ derivatives in variables
of weight $w$ can survive. When $d_0>d_w$ we have $w\ne0$, so also
$f=0$ there. The dimension theorem for analytic equations gives a
germ of dimension at least $d_0-d_w$ in the zero set.

The seven cases marked as lines use exactly the
[opposite-parameter calculation](critical.md#two-disjoint-pairs).
The checker includes orbit 3192 in addition to the six cases there.

## Three cases at charge 21

For orbit 3668 the checker gives nine two-pair subspaces and a single
nonzero quartic in the 90 directions. It checks both the span and the
vanishing of this quartic on each subspace. The lemma applies directly.

For orbits 3909 and 3360 let the six coordinates be $(a,b,c,d,u,v)$.
First consider 3909. Take the group of all permutations and fourth-root
coordinate scalings, modulo simultaneous scaling, fixing the polynomial
$$
 abcd+(bc+ad)(u^2+v^2)+u^2v^2+
  (\mathrm i ab-ac-bd-\mathrm i cd)uv.
$$
Here $\mathrm i=\sqrt{-1}$. Put $\eta=\zeta^{-3}$ and start with the
subspace $D$ given by $a=\eta u,\ b=\eta v$. The finite checks in
[flat.py](flat.py) establish the following facts.

1. The group has order 64. Its orbit on $D$ has size 16.
   The 16 two-pair summands span a space containing the flux.
2. The stabilizer is generated by negating $(a,d,u)$ and by
   interchanging $(a,d,u)$ with $(b,c,v)$.
3. The invariant linear space of allowed quartics has dimension eight.
   On each orbit of monomials a coefficient determines the others.
   Its contribution is one if the stabilizer acts trivially there and
   zero otherwise.

Let $T$ vary in that eight-dimensional space. Move $D$ to
$a=\lambda u+\mu d,\ b=\lambda v+\mu c$. Impose the polynomial identity
on this subspace
$$
 (F_0-T)|_{D_{\lambda,\mu}}
    =\sigma\big((d+\nu u)^4+(c+\nu v)^4\big).
$$
The base values are $(T,\lambda,\mu,\sigma,\nu)=(0,\eta,0,1,0)$.
Both sides are invariant under the stated stabilizer. In the two pairs
$(d,u),(c,v)$, the allowed pure bidegrees $(4,0),(0,4)$ give five
independent coefficients after exchange. Bidegree $(2,2)$ gives a
symmetric three-by-three array. Thus there are at most 11 equations in
12 variables. The local solution set has dimension at least one.
At $T=0$ the differential in the four remaining variables is injective.
The coefficients of $u^4,u^3d,d^4,d^3u$ give the four nonzero diagonal
entries $4\eta^3,4\eta^3,-1,-4$. Hence the fibre at zero is isolated,
so the quartic really moves.

For each solution near the origin there is a linear change of variables
near the identity sending $D$ to $D_{\lambda,\mu}$ and making the
restriction equal to $d^4+c^4$ on $D$. Keep $u,v$ as coordinates and
replace the residual variables on the moved subspace by
$\sigma^{-1/4}d-\nu u,\sigma^{-1/4}c-\nu v$. Use the fourth root near
one and extend the map by the identity on a fixed complement. The
difference from $F_0$ in these coordinates vanishes on $D$. The lemma
and coordinate identity prove the moment and derivative conditions for
the corresponding summand. Group invariance transports the construction
to all 16 subspaces. Different summands can use different changes since
the conclusions are equations for the very same $F_0-T$. For 3360 first
substitute $a\mapsto-\mathrm i a$ throughout. This preserves $F_0$.
The checker verifies membership in the transformed span separately.

## The last seven cases at charge 22

The certificate in the function **triples** gives three active indices
and three phases $\rho_i\in\{1,\mathrm i,-1,-\mathrm i\}$ for each case.
Use variables $X_i=\rho_i x_i$ there and the identity elsewhere. On
this triple consider the symmetric family
$$
 T=s\sum_{i<j}X_i^2X_j^2+
   t\,X_1X_2X_3(X_1+X_2+X_3),\qquad y=0,
$$
where the active indices have temporarily been renumbered. Absorb
$\rho^{-\alpha}$ in $a_\alpha$ to get weights $w_\alpha$.
This is valid because each surviving Taylor term in a derivative
with insertion $x^\beta$ has phase
$\rho^{\mathbf 2-\alpha-\beta}$ for $L_0$, and the $y$ derivative has
phase $\rho^\alpha$ for $L_1$. The factor independent of $\alpha$
can be ignored for vanishing.

Let $j$ be the sum of the three active entries of $\alpha$. The checks
show that $j=0$ is absent. For $j=1,2,4$, fix the inactive entries and
the unordered triple of active entries. The sum of the $w_\alpha$ in
each group is zero. The factor $\zeta^{d_\alpha}$ is constant in a
group, so the computation uses only Gaussian integers.

The potential $L_0(e^T)$ vanishes because nonzero terms would require
three inactive twos in $\alpha$. For $L_1(e^T)$ only $j=4$ can contribute,
and the weights cancel by symmetry. In an ordinary derivative, the
inactive entries of $\alpha+\beta$ must each equal two. This forces
the active degree of $\beta$ to be $2-j$. Thus $j=3,4$ are impossible,
and $j=2$ cancels by symmetry as well.

For $j=1$ both active parts are unit vectors. After fixing the inactive
entries the moment depends only on whether the two unit vectors agree.
The same two analytic functions $A(s,t)$ for agreement and $B(s,t)$
for disagreement work for every inactive assignment, since there are
no Gamma shifts in inactive positions. The three weights sum to zero,
so the derivative is a constant multiple of $A-B$. The leading terms
are $A=s+O(2)$ and $B=t+O(2)$ by the two kinds of quartic monomials.
Consequently $A=B$ defines a smooth solution curve through zero.

This closes the lower bound. The length-six point at charge 23 and
the nonsingular Hessian at charge 24 supply the two upper bounds.

## Completing the census at the minimum

**Interchanging two active variables.** Use the active triples in the
function **transpositions** of [flat.py](flat.py), in the order given.
Multiply the first variable by $\mathrm i^h$. Use the phase-adjusted
weights from the preceding argument. Impose just the exchange of the
first two active variables on the allowed ternary quartics. Among the
six monomials, two are fixed and two pairs are exchanged. This gives
four parameters at $y=0$.

The active degrees $j$ of the support are in $\{1,2,3\}$. Both
potentials vanish for degree reasons and the ordinary derivative still
requires active degree $2-j$ in its insertion. Fix the inactive part of
the support label. For $j=1$ the three weights are a multiple of
$(1,-1,0)$. The same matrix of analytic functions takes this vector
to the three derivatives for every such inactive part, up to constant
phases. The matrix commutes with the exchange. It acts by one scalar
on the antisymmetric line, giving at most one equation. For $j=2$
there is only the constant active insertion. Sum the weights within
each exchange orbit of active monomials. The checker verifies that the
resulting rows for all inactive parts span at most a line. This gives
at most one further equation. The germ has dimension at least two.
This covers twelve new cases at 23 and also gives a second proof for
3360 and 3909 at 21.

**A joint restriction and two intersections.** For 3670 the checker
gives the same kind of nine-subspace certificate as for 3668. For 7537
and 7538 decompose the flux as $B-D'$, where $D'$ is the two-pair
summand on indices 11 and 23 and $B$ has support only at $\alpha_0=0$.
Work at $y=0$ in the same 90 variables for both summands.

For $D'$ the quartics vanishing on its linear subspace project to
dimension $90-19=71$ in $R_4$. In fact restriction to the four remaining
variables is surjective and takes the span of the $x_i^3x_j$ precisely
to the span of the corresponding monomials in four variables. Its
degree-four quotient has 19 standard monomials. Choose a 71-dimensional
linear family in the kernel of restriction with injective projection.
The coordinate change above and the inverse function theorem give a
smooth 71-dimensional family in the 90 coordinates.

For $B$ omit $x_0$ from $T$, leaving 45 parameters. The ordinary
potential vanishes, since a nonzero moment would require exponent two
modulo four in the omitted variable. Only the 15 ordinary derivatives
with $\beta_0=2$ and the $y$ derivative can survive. The dimension is
at least $45-16=29$. Both families contain the origin. Their intersection
has dimension at least $71+29-90=10$ by the local dimension theorem.
It solves the equations for the difference by additivity.

### A square of a quadratic and a varying axiodilaton

Orbit 2100 has rank 82. In coordinates $(a,b,c,d,e,f)$ put
$$
 P=\sqrt2\,ab+c^2-d^2+\mathrm i(e^2+f^2),\qquad
 F=F_0-uP^2.
$$
Here $\sqrt2=\zeta-\zeta^3$. This quartic family initially uses the
extended coordinates. Write $h_\beta=\overline{a_\beta}$ for the
amplitudes of the orbit and let $p=(0,0,0,0,2,2)$, so that $h_p=1$.
For both $j=0,1$ we prove the identities
$$
 L_j(e^{sP})=0,\qquad
 L_j(x^\beta e^{sP})=h_\beta L_j(x^p e^{sP})
 \quad(\beta\in R_4\text{ a standard monomial}).
 \tag{1}
$$

Compare even coefficients, replacing $s^{2k}/(2k)!$ by $u^k/k!$.
The same identities follow for $e^{uP^2}$ and the resulting series
converge near zero by the quartic estimate. Put
$H_j(u)=L_j(x^p e^{uP^2})$. We have $H_1(0)=1$, $H_0(0)=0$ and
$H_0'(0)=2$. Thus
$$
 y(u)=-H_0(u)/H_1(u)
$$
solves every standard derivative equation. Both moments vanish, so
the remaining equations, including the $y$ derivative, hold. At each
small $u$ the standard variations and the 36 changes of variables
are still complementary by openness. The latter derivatives vanish
by the coordinate identity and the vanishing of the moments. This
proves criticality in the extended coordinates even though $y$ varies.
Pass back to the prescribed 91 variables. The curve is nonconstant
since $y'(0)=-2$.

### Certifying the moment identities

Take all 365 exponent vectors $m\in\{0,1,2\}^6$ of even total degree
and form the columns $Y_j(s)_m=L_j(x^m e^{sP})$. They satisfy the same
linear system $Y'=A(s)Y$ with polynomial matrix of degree at most two.
Indeed differentiate by inserting $P$ and use
$$
 4 L_j(x^b e^{sP})=(b_i-3)L_j(x^{b-4e_i}e^{sP})
 + s L_j(x^{b-4e_i}\,x_i\partial_i P\,e^{sP})
 \quad(b_i\ge3).
$$
Omit the first term when its multiplier vanishes. This is integration
by parts applied to $x^{b-3e_i} e^{sP}$. After a square insertion,
only the increased entry can need reduction and one step suffices.
After $ab$, reducing one excessive entry can raise the other to at
most four and leaves the first at zero. Reducing the second then
finishes. This proves the degree bound and gives analytic solutions
of the initial value problems, or equivalently their formal series.

[**curve.py**](curve.py) computes exactly
$4^{n+2} L_j(x^m P^n)$ for $0\le n\le120$ by the same recurrence,
with a factor $n$ when differentiation hits $P^n$. It checks the
linear identities (1) on these columns over $\mathbb Q(\zeta)$.
Crucially, it also checks that the span $S$ of **all** these columns
for the two initial conditions has dimension ten. Multiplication by
the nonzero scaling factors does not affect this span.

As a separate check, [expand.py](expand.py) computes the same 88,330
entries by expanding powers of $4P$ with the multinomial formula.
The five monomials use disjoint sets of variables. Within each set,
test the residues and multiply the rising factorials for every possible
multiplicity. Combine the five contributions with binomial coefficients,
then sum over the support. This second computation bypasses integration
by parts and agrees entry by entry.

We include the analytic argument that makes this finite test decisive.
In a system $U'=B(s)U$ of dimension $d$ with matrix degree at most two,
let $r(s)$ be a polynomial row of degree at most two. If $rU$ is
nonzero then its order at zero is at most $d^2+2d-1$. To prove this,
form $r_0=r$ and $r_{i+1}=r_i'+r_iB$. Let $t$ be the length of the
initial independent sequence over $\mathbb C(s)$. Once dependence
occurs all later rows lie in that span by differentiation. The
exterior product of the first $t$ rows is nonzero of degree at most
$\sum_{i=0}^{t-1}(2+2i)=t(t+1)$. Right multiplication by an analytic
fundamental matrix invertible at zero preserves the order of this
exterior product.

The resulting minors are Wronskians of $t$ scalar outputs. Those
outputs, as the initial condition varies, span exactly $t$ dimensions
over the constants. A nonzero minor gives the lower bound, and the
row dependence gives an order-$t$ scalar equation at an ordinary point
for the upper bound. Consequently all nonzero minors are constant
multiples of one another. Include a chosen nonzero output of order $m$
in a basis of outputs. Its Wronskian has order at least $m-t+1$.
This yields $m\le t^2+2t-1\le d^2+2d-1$.

Now project by any constant projection $\pi$ onto $S$. On $S$ solve
$U'=\pi A(s)U$ with either original initial value. Induction on
Taylor coefficients gives agreement with the original solution
through degree 120 since all those coefficients lie in $S$. Hence
$(1-\pi)A(s)U=O(s^{120})$. Each coordinate is an output as above for
$d=10$, with order bound **119** if nonzero. The residual vanishes
identically. Uniqueness gives $U=Y_j$ and proves (1) at every order.
This completes the classification.
