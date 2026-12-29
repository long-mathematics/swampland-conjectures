# F22 · A unit of charge with unbounded Hessian rank

29 December 2026 · Research draft awaiting independent review · [Exact tests](verify.py)

[Grimm and Monnee, Conjecture 3](https://arxiv.org/pdf/2311.09295v3#page=28)
allow unspecified variation dependence in the dimension thresholds.
[Long, Theorems 1 and 3](https://hexagonmath.org/pdf/2612.02826v1)
already excludes uniformity in weight alone, even with an immersive
top period line. Theorem 3 has quadratic middle Hodge number.

Here the middle Hodge number grows **linearly**, the fourth iterated
period derivative is nonzero, and the moving primitive part needs no
constant summands. We also impose a list of integral cup-product and
index constraints. This excludes a uniform threshold depending only on
weight, the two lower Hodge numbers and these conditions. It leaves open
a threshold using other data, especially geometric realization.

The [complementary geometric result](elliptic.md) proves a uniform
bound for products of elliptic curves. The [rigidity and optimal
squares](rigidity.md) determine all equality examples with independent
Legendre variables in primitive degree four.

## Statement

For every integer $k\ge2$ set $m=240k-218$, $n=m-4$. There is a smooth
quasi-projective base of dimension $m$ with an even unimodular polarized
integral variation of weight four with Hodge numbers
$$
(1,m,4m-14,m,1).
$$
The top infinitesimal period map is an isomorphism everywhere. At one
point a primitive integral class of square two cuts out a reduced isolated
Hodge pair, also isolated for self-duality. Its holomorphic Hessian has
rank $m$. The fourth iterated Higgs map from the top line is nonzero.

The variation fits as the primitive middle part of a graded integral
Poincaré duality algebra of formal dimension eight with Hodge structures,
hard Lefschetz and the Hodge–Riemann signs. Its lower Hodge numbers
are $h^{1,1}=2$, $h^{2,1}=32$ with $h^{p,0}=0$ for $0<p<4$.
It satisfies the fourfold Hodge identities, the Todd genus equation,
a characteristic even second Chern candidate, and integral line-bundle
Riemann–Roch polynomials as detailed below. This is an abstract algebra.
We do not construct a manifold, a tangent bundle or a compactification.

## Periods and the integral lattice

Write $U$ for the even hyperbolic plane. Take
$$
P=U^2\oplus E_8(-1)^{(n-2)/8},\qquad
S=\langle1,1,-1,-1,-1,-1\rangle.
$$
Here $n\equiv2\pmod8$. Use the weight-two type IV domains of oriented
positive planes for signatures $(2,n)$ and $(2,4)$. The isotropic line
$\ell$ of a plane is of type $(2,0)$, its conjugate of type $(0,2)$
and the negative orthogonal complement of type $(1,1)$. The filtration
is $\ell\subset\ell^\perp$ and horizontal by differentiating isotropy.
Take the tensor product. The two sign reversals needed on the individual
weight-two forms cancel. Its middle Hodge number is $4n+2=4m-14$.

The original lattice $T=P\otimes S$ is even unimodular. In the two
hyperbolic planes let $p_1,p_2$ be the sums of the standard null bases,
and take $q_1,q_2$ the two positive coordinate vectors of $S$. Set
$$
w=p_1\otimes(q_1+q_2)+p_2\otimes(q_1-q_2),\quad
T_0=\{t\in T:(t,w)\equiv0\pmod2\},\quad
T'=T_0+\mathbb Z w/2 .
$$
The square of $w$ is eight and a null basis vector tensored with $q_1$
pairs to one. Hence $T_0$ has index two on both sides, and $T'$ is
even integral and unimodular. The vector $v=w/2$ has square two and
is primitive. Principal congruence subgroups of level four on each factor
preserve $T'$ since $w$ changes by an element of $4T$. Use torsion-free
arithmetic subgroups inside them preserving the chosen components.
The corresponding domain quotients are smooth quasi-projective by
[Baily–Borel](https://doi.org/10.2307/1970457). The lattice thus works
globally on the product. Only finite-index level changes are used.

## Isolation

At the specified point choose generators
$u=p_1+i p_2$ and $s=q_1-i q_2$, choosing the components accordingly.
Then $(v,u\otimes s)=0$ since
$1-i+i-1=0$. The pairings with the two first derivative spaces also
vanish, as they have one negative factor. By reality $v$ has type $(2,2)$.
In contrast $(v,\bar u\otimes s)$ and $(v,u\otimes\bar s)$ are
nonzero conjugates. For negative-complement coordinates $z,t$ use
$$
u(z)=u+z-\frac{(z,z)}{2(u,\bar u)}\bar u,\qquad
s(t)=s+t-\frac{(t,t)}{2(s,\bar s)}\bar s.
$$
These are exact isotropic lifts. The potential
$W=(v,u(z)\otimes s(t))$ is the sum of two nondegenerate quadratics
in disjoint variables. Indeed terms with a negative slot and the
quartic term vanish. Its Hessian is invertible. The top line and its
first derivatives span $F^3$ by the two independent tangent blocks,
at every point by the same coordinates. Thus the Hodge equations are
$W=dW=0$. For self-duality use the real vector's orthogonality to
$H^{3,1}$, given by subtracting smooth multiples of the top line from
the derivatives. This changes $dW$ by smooth multiples of $W$, leaving
the real differential invertible at the origin. The inverse function
theorem proves both isolation assertions. For the **period** itself
the cross term $(z,z)(t,t)\bar u\otimes\bar s$ has nonzero coefficient
modulo $F^1$, giving the fourth iterated Higgs map.

## A compatible cohomology algebra

Use integral degrees zero and eight of rank one, zero in degrees one
and seven, degree two generated by $x,y$ of type $(1,1)$, degree three
a constant polarized rank-64 symplectic Hodge structure of types
$(2,1),(1,2)$ with unimodular alternating form $J$. Take degrees six
and five dual to two and three under the top pairing, with complementary
Hodge types. In degree four adjoin an orthogonal constant $U$ of type
$(2,2)$ with null basis $a,b$, $(a,b)=1$, to $T'$.

Define $x^2=a,xy=b,y^2=0$. Multiply degree four classes by pairing
into degree eight. Products of degrees two and four are determined by
pairing with degree two, and products involving two degree-three slots
are determined by
$$
\int (r x+s y)\alpha\beta=rJ(\alpha,\beta).
$$
Use graded commutativity, the stated duality products and zero otherwise
in positive degrees. Associativity can be tested by a final complementary
factor. The only four positive degrees summing to eight are four twos,
and the pairings of quadratic products give the symmetric quartic
$\int (r x+s y)^4=4r^3s$. Triple products of degree eight agree by
definition. All operations respect the Hodge structures.

For $r,s>0$, writing $H=r x+s y$, the matrix on degree two induced by
$H^2$ is
$$
\begin{pmatrix}2rs&r^2\\ r^2&0\end{pmatrix}.
$$
It has signature $(1,1)$ with $H$ positive. Multiplication by $H$ on
degree three induces $rJ$, whose sign we choose to polarize that
primitive piece with the conventional degree-three sign. For instance
take copies of a symplectic plane with the complex line chosen so
$-iJ(\alpha,\bar\alpha)>0$ in type $(2,1)$. The degree-four primitive
kernel is exactly $T'$ since $H$ times degree two spans the added
hyperbolic plane over the reals. These checks give hard Lefschetz and
the primitive signs in every degree.

## Numerical checks and their limit

The full $h^{2,2}=4m-12$ equals $44+4h^{1,1}+4m-2h^{2,1}$.
The Euler number is $\chi=6(m-22)=1440(k-1)$.
See [Klemm, Lian, Roan and Yau, (2.4)–(2.6)](https://arxiv.org/pdf/hep-th/9701023v2#page=8).
Take formal $c_1=0$, $c_2=10a+24k b$, $\int c_4=\chi$.
Then $c_2$ is even and characteristic on the even middle lattice,
$3\int c_2^2-\chi=1440$, and $\int c_2 H^2>0$ in the displayed cone.
The degree-eight part of $e^H\operatorname{td}$ integrates to
$$
2+\frac{4r^3s+20rs+24kr^2}{24}
=2+kr^2+s\frac{r^3+5r}{6},
$$
integral for all integers $r,s$ by divisibility of $r^3-r$ by six.
The shifted quantization test $v+c_2/2$ is integral and the numerical
charge $Q(v,v)/2=1$ leaves $60(k-1)-1$ units of $\chi/24$.

The construction tests whether these particular conditions alone force
a positive linear lower cost. They do not. It does not show that a
Calabi–Yau fourfold can have this period map or cohomology ring. In
particular a geometric restriction on the tensor decomposition of the
primitive variation could exclude the entire sequence.
