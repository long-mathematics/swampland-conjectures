# A budget exclusion at the large-complex-structure end

**Claim, pending independent review.** On the smooth Dwork sextic,
a shifted primitive Hodge flux $G$ with $Q(G,G)\le 435/2$ forces
$|m|<10^6$, where $m=6s$. This includes mixed fluxes and all complex
parameters. It uses the period equations, lattice and certified
arithmetic below. It is independent of the conjectural Hodge
transport theorems.

Write $v=AG$, where $A$ averages the product-one group. Then
$v\ne0$, its square is at most $435/2$, and its coordinates in
the [projected lattice basis](../f24/lattice.md) are in

$$
 \tfrac12(1,0,1,0,1)^t+\mathbb Z^5.                      \tag{1}
$$

Here we used positivity on both primitive Hodge summands and the
[half-shift argument](../f24/README.md). The rest of this proof
excludes even this necessary condition.

## 1. A rational basis at infinity

Use the marking of [the period computation](periods.md). We may
rotate $m$ by any sixth root via a coordinate change, and write

$$
 L=\log(m/\eta)=2\pi(U+iw),\quad |w|\le1/12,\quad
 U=\log|m|/(2\pi)>2.19,\quad \eta=\exp(\pi i/6).
$$

Assume $|m|\ge10^6$. Continue first along the ray $m=R\eta$,
then in the sector at large radius. All paths use flat marking.
Use the normalized periods $m\zeta^jP_1(\zeta^jm)$.

[cusp.py](cusp.py) first computes the integral monodromy $T$ of
a sixth of a turn from $12\eta$ to $12i$, identifying the fibres
by scaling $x_0$ by $\zeta$. Use the chord, which stays in
$|m|>6$. The factor $m$ cancels the scaling of the residue,
so the value and the first four $\theta=m\,d/dm$ derivatives
at the end equal the starting matrix times the integral cycle
matrix $T$. It is integral because the identification preserves
$K=AL$. The starting matrix is invertible by the order-five
Wronskian. Solve the matrix equation using the
[certified step rule](periods.md#2-a-certified-continuation-rule)
and require one and only one integer in each resulting complex
ball. The result is

$$
 T=\begin{pmatrix}
 6&-15&20&-15&5\\
 1&0&0&0&-1\\
 0&1&0&0&-1\\
 0&0&1&0&-1\\
 0&0&0&1&-1
 \end{pmatrix}.
$$

Rotating the path by successive sixth roots and composing the
identifications gives full monodromy $T^6$. Set $N=6\log T$,
a polynomial since $(T-1)^5=0$, and take
$\delta_j=N^{4-j}b_0/1296$ for $j=0,\dots,4$.
Write $B_\infty$ for their columns in the $b$ basis and
$G_\infty$ for their Gram matrix. In particular
$\delta_0=(5,4,3,2,1)^t$ and $N\delta_j=\delta_{j-1}$
for $j>0$. The computation checks the matrix identities below
over the rationals.

Let $c=B_\infty^{-1}v$ in these coordinates. Four consequences
of (1) are

$$
 r=c_4/1296\in\mathbb Z,\qquad c_3/216\in\mathbb Z,\qquad
 c_2/18\in\mathbb Z,\qquad 24c_0\in\mathbb Z.                \tag{2}
$$

For example the corresponding four rows acting on the $b$
coordinates are $(1,-5,10,-10,5)$, $(0,1,-4,6,-4)$,
$(0,1,-2,0,2)$ and $(0,1,10,0,-10)$. For constants

$$
 \beta=5/288,\qquad \lambda=1/7776-\beta^2,\qquad
 H_{ij}=(-1)^i [i+j=4],
$$

let $E_{ij}=[x^{j-i}]\exp(\beta x^2+\lambda x^4)$, interpreted
as zero below the diagonal. Then
$279936 G_\infty=E^t H E$. Adding any linear term to the
exponent in $E$ does not change this identity: the one-step
upper shift is skew for $H$.

## 2. Connection and uniform series error

For the normalized solutions the order-five equation is

$$
 \theta^5 W=-6^6e^{-6L}\prod_{i=1}^5(\theta-i) W .
$$

A Frobenius basis for $|m|>6$ consists of

$$
 \psi_j=\frac{1}{(2\pi i)^j}[\rho^j] e^{\rho L}
 \sum_{n\ge0}d_n(\rho)(-6^6e^{-6L})^n,\qquad
 \frac{d_n}{d_{n-1}}=\prod_{i=1}^5(1-i/(6n-\rho)),\quad d_0=1
$$

for $0\le j\le4$. Substitution leaves only an error divisible by
$\rho^5$ in the generating series, and the leading log polynomials
are independent. Full continuation $L\mapsto L+2\pi i$ acts by
the exponential of the one-step lowering operator on these
solutions. Since the logarithm acts in the same way on the
$\delta_j$, their periods are
$\sum_{k=0}^j b_{j-k}'\psi_k$ for constants $b_i'$ with
$b_0'\ne0$. Indeed the intertwining matrices of two equal
single blocks are polynomials in the shift. Divide through by
$b_0'$.

Only an enclosure for the connection constants is needed.
At $m=12\eta$ evaluate the series through $n=64$.
For $|\rho|\le1$ each factor of $d_n$ has modulus at most one,
since $2\operatorname{Re}(6n-\rho)\ge10$. The absolute error
on each coefficient before the $(2\pi i)^{-j}$ is therefore
at most $12/(63\cdot64^{64})$ by Cauchy's bound on the unit
circle. Solve the triangular equations for the constants using
the continued values at that point. The script verifies, for
$j=0,\ldots,4$,

$$
 \left|b_j'/b_0'-[x^j]\exp(x/12+\beta x^2+i\gamma x^3+
                        \lambda x^4)\right|<10^{-29},
 \qquad
 \gamma=0.001570470238544083290438884446 .
$$

Here $\gamma$ is exactly the displayed rational decimal. No
identity for the connection constants is presumed.

Now put $z=L/(2\pi i)=w-iU$, $q=(6/|m|)^6<5\cdot10^{-32}$.
For $\psi_j/U^j$ replace $\psi_j$ by its leading term $z^j/j!$.
Since $|z|/U<2$ and $U>2$, the neglected part after scaling is
at most $8q/(1-q)$ by multiplication of the coefficient series
and the same unit-circle bound for $d_n$. For the derivative
$2\pi i\,\partial_L\psi_j$ scaled by $U^{1-j}$ the error is at most

$$
 \frac{8q}{1-q}+\frac{96\pi Uq}{(1-q)^2}<10^{-27}.
$$

The second term accounts for differentiating the powers of
$e^{-6L}$. Here $Uq$ is decreasing and is less than
$1.5\cdot10^{-31}$ in our range. These estimates are uniform
as $U$ tends to infinity.

## 3. Four real equations

Write $X_j=c_j U^j$ and $w_0=w+1/12\in[0,1/6]$.
For a truncated power series $D$ with constant term 1 denote by
$D\cdot X$ the upper triangular operation
$(D\cdot X)_j=\sum_{k=j}^4 [x^{k-j}]D\,X_k$.
Set

$$
 Y=\exp(w_0x/U+\beta x^2/U^2+\lambda x^4/U^4)\cdot X,
 \qquad g=\gamma/U^3,\qquad M=\max_j |Y_j|.
$$

The coefficient sum in absolute value for this operation and
its inverse is below 2, by bounding the exponential series.
Consequently $\max|X_j|\le2M$. The normalized period equation
and its $2\pi i\,U\partial_L$ derivative, where $U$ is used
only as a multiplier after differentiation, are

$$
 \sum_{j=0}^4Y_j\frac{(-i)^j}{j!}
      +ig(Y_3-iY_4)=0,\qquad
 \sum_{j=1}^4Y_j\frac{(-i)^{j-1}}{(j-1)!}+igY_4=0
$$

up to errors of modulus $<10^{-24}M$ each. To see the bound,
each of at most 15 products of a connection coefficient and
a basis value uses coefficient error below $10^{-29}$, true
coefficient size below 2, scaled leading term below 8 and series
error below $10^{-27}$. Multiply by at most $2M$. The omitted
powers of $1/U$ only decrease this estimate. The real exponential
in $Y$ combines the angle and the connection polynomial. The
remaining imaginary cubic contributes the displayed terms since
its square has degree six.

Taking real and imaginary parts and using $0<g<0.001$ gives,
with each error below $10^{-22}M$,

$$
 Y_3=0,\quad Y_1=0,\quad Y_2=(1/6+g)Y_4,\quad
 Y_0=(1/24-g/2)Y_4.
$$

For example eliminating $Y_1$ gives
$|(1/3-g)Y_3|\le2\cdot10^{-24}M$. The other equations follow
by back substitution. Since $M>0$, these bounds imply
$M=|Y_4|=|c_4|U^4$, so $r\ne0$. Reverse sign to take $r>0$.

The exact Gram congruence in §1 gives
$Q(v,v)=Y^t H Y/(279936 U^4)$. Substitution shows

$$
 Q(v,v)=6r^2 U^4\big((1/3-g)^2+\epsilon\big),
 \qquad |\epsilon|<10^{-20}.
$$

By $U>2.19$ and the budget, $1\le r\le3$ and $U<4.3$.
In particular the remaining search is over bounded real
variables. Neither an upper height conjecture nor a lower
bound on a transcendental number has entered the proof.

## 4. Final integer tests

The first off-diagonal inverse relation gives
$|c_3/216+6r w_0|<10^{-18}$. Hence there is an integer
$j=0,\ldots,r$ with $|w_0-j/(6r)|<10^{-18}$.
Set $w'=j/(6r)$ and put

$$
 A=(w')^2/2-\beta,\qquad
 B=(w')^4/24-\beta(w')^2/2+\beta^2/2-\lambda .
$$

The remaining inverse relations and (2) require that each of

$$
 \begin{aligned}
 k_2(U)&=r(12U^2+72\gamma/U+72 A),\\
 k_0(U)&=31104r\left(U^4/24-\gamma U/2
                     +A(U^2/6+\gamma/U)+B\right)
 \end{aligned}
$$

be within $10^{-12}$ of an integer. In detail, before replacing
$w_0$ the scaled inverse has coefficient sum below 2. The
$10^{-22}M$ errors thus contribute at most
$2\cdot10^{-22}\cdot31104\cdot3\cdot4.3^4<10^{-13}$
even for $k_0$. For the angle replacement the respective
derivatives in $w'$ are below 100 and $10^5$ in absolute
value on this box.

On $[2.19,4.3]$ we have $k_2'>50$ and $|k_0'|<2\cdot10^6$.
The script enumerates all integers in the enlarged $k_2$ ranges
and bisects 72 times with rational arithmetic, clipping to the
endpoints if the integer lies just outside the range. Any
admissible $U$ is within $10^{-12}/50+3/2^{72}$ of the resulting
midpoint. Thus $k_0$ at the midpoint must be within $10^{-5}$
of an integer. The 3284 tests have minimum gap greater than
$1/2000$. This is a strict exclusion.

Run [cusp.py](cusp.py) with python-flint 0.8.0 and assertions
enabled. It uses 768-bit working precision in the continuation
and exact rationals for the last step. The script checks the
monodromy, connection bounds, rational identities and finite
tests. The analytic estimates and the relation of the periods
to the lattice are mathematical inputs to review.
