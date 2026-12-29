# A second decomposition of the sextic and an eighth Hodge parameter

For the specific rank-415 $G_b$ in [the curve paper](../../papers/fermat-curve.tex),
the local dimension in the marked sextic deformation space is **at least
eight**. In fact all summands in the decomposition of
[the moving triples note, §1](cubics.md) stay Hodge on an
eight-parameter family. This includes the two classes $J_1,J_3$
separately. The [upper bound ten](README.md) is attained
in the [extension by two parameters](ten.md).

The method is to complete a square in three cubic forms. The remaining
ternary sextic admits two useful presentations. The first keeps the
moving triples. The second uses three conics and moves the remaining
cycles as complete intersections. The difficult identity for the
second presentation is computer-assisted. The proof below explains
the finite certificate, including how its checks over finite fields
give identities over the original field.

## 1. Choosing the plane cubics

Keep the notation of [cubics.md](cubics.md), except that we write
$S_{\rm old},A_{\rm old},B_{\rm old}$ for the ternary cubics in its
equation $F$. Set
$$
 w=u^4,\quad X=d/u^9,\quad Y=e/u^5,\quad Z=-f,\qquad
 S=X^3+Y^3+Z^3-3qXYZ.
$$
Here $w$ is a primitive cube root of unity, distinct from the fourth
argument of the quadratic form in the previous note. Take $q,k,l$
small and write
$$
 U=X+qY+Z,\quad V=Y+qX+Z,\quad
 L=X+wY+wZ,\quad H=X+wY+w^2qZ .
$$
Define
$$
\begin{aligned}
 A&=U\big[(Y+w^2qX+wZ)(Y+wqX+w^2Z)\\
   &\hspace{44mm}-(1-q^3)(3kX^2+3k^2XV+k^3V^2)\big],\\
 B&=(X+wqY+w^2Z)\big[(X+w^2qY+wZ)V\\
   &\hspace{44mm}+(wq^2+q-w-1)(3lL^2+9l^2LH+9l^3H^2)\big].
\end{aligned}
$$
With $g=1+q+q^2$, put
$$
\begin{aligned}
 \alpha&=-3kg\,[1+(1+2q)k+gk^2],\\
 \beta&=-3lg\,[2+w+3l(3+2w+wq)+9l^2(1+w+wq)] .
\end{aligned}
$$

The four required plane cubics, up to constants, are
$A,A-\alpha S,B,B-\beta S$, in that order.

* The contacts with $S$ are triple. For the conic $A/U$ use
  $V(A/U)=S-(1-q^3)(X+kV)^3$. For the conic
  $B/(X+wqY+w^2Z)$, multiplication by $H$ gives
  $cS+(q-c)(L+3lH)^3$ with $3c=-wq^2+2q+w+1$.
  These identities follow by expansion. The lines $U,V,H,X+wqY+w^2Z$
  each cut $S$ in one triple point, by substitution. Subtracting the
  divisor of the multiplier shows that the two conics also cut
  divisors divisible by three. The distinct central points and the
  degree ensure the same three separate triple contacts per cubic
  nearby.
* The line factors of $A,B$ retain the two marked transverse
  intersections of each plus row in [the node table](cubics.md).
  They are line 1 for $A$ and line 2 for $B$. The minus rows have
  ordinary nodes specializing to $(1,0,0)$ and $(-w,-1,1)$ in
  $(X,Y,Z)$. For this last assertion the polynomial coordinates in
  the function **test_nodes** of [conics.py](conics.py) give points
  where the cubics and all first partials vanish identically, as
  verified in §5. At zero these are exactly vertices 23 and 13,
  respectively. The central transverse crossings guarantee ordinary
  nodes nearby.

Take the parameters $r,t,m,p$ of [cubics.md, §3](cubics.md) and
$\sigma$ near one, besides $q,k,l$. Prescribe
$$
\begin{aligned}
 S_{\rm old}&=i\sigma S,\\
 A_{\rm old}+\lambda S_{\rm old}/R_+&=u^7 A,&
 A_{\rm old}+\lambda S_{\rm old}/R_-&=u^7(A-\alpha S),\\
 B_{\rm old}+\mu T_+S_{\rm old}&=u^{23} B,&
 B_{\rm old}+\mu T_-S_{\rm old}&=u^{23}(B-\beta S).
\end{aligned}
$$
These equations determine $\lambda,\mu,A_{\rm old},B_{\rm old}$
analytically, with the prescribed central values. Indeed at zero
the line factors of $u^7 A,u^{23} B$ give exactly the previous
triangles in their respective orders, up to reordering the factors.
Use these data in $F$. The six mixed directions in §3 of the
previous note remain independent since the linear terms of
$\lambda,\mu$ are nonzero multiples of $k,l$. The parameter $\sigma$
scales $S_{\rm old}$ at the center. For the $q$ derivative set
$k=l=0$. Then
$$
 AB=(X^3+Z^3-3qXYZ+q^3Y^3)(Y^3+Z^3-3qXYZ+q^3X^3).
$$
The derivative of $-S^2+2AB$ at $q=0$ is $-6XYZ^4$, giving the
eighth independent direction. By [the moving triples proof, §4](cubics.md)
all the indicated groups and individual planes move.

## 2. The residual ternary sextic

Write $F$ as a polynomial in $\xi=(x,y,z)^t$ with
$x=a^3,\ y=b^3-3pabc,\ z=c^3$. Its quadratic matrix is the identity
at zero. Completing the square and taking a local symmetric square
root of that matrix gives
$$
 F=x'^2+y'^2+z'^2+D(S,A,B),
$$
where the new cubic forms start at $a^3,b^3,c^3$. Treat $S,A,B$
as independent symbols here. The quadratic form $D$ starts at
$-S^2+2AB$. Divide by its coefficient $\delta$ of $S^2$.

The restriction of $D$ to each of the four lines
$A=0,A=\alpha S,B=0,B=\beta S$ is a square up to a constant.
Indeed the substitutions in §3 of the previous note provide an
affine line of zeros in the three formal variables $\xi$ for each
value on the indicated line of the parameter plane. Its direction
is constant in $(S,A,B)$ and isotropic. In the completed coordinates
the linear offset belongs to the orthogonal complement of that
direction. The quadratic form on this complement has rank one.

The restrictions at $A=0,B=0$ give
$$
 D/\delta=(S+d_1 A+d_2 B)^2-\kappa AB
$$
with $\kappa$ near two. The other two square conditions imply
$\kappa\alpha=4d_2(1+\alpha d_1)$ and
$\kappa\beta=4d_1(1+\beta d_2)$ by binary discriminants, first for
$\alpha\beta\ne0$ and then everywhere. Hence
$d_2=\nu\alpha,\ d_1=\nu\beta$ and $\kappa=4\nu(1+\nu\alpha\beta)$
with $\nu$ analytic near $1/2$. It follows that $D/\delta$ belongs
to the following four-parameter family, with $h=\nu-1/2$.
$$
 \Delta=(S+\nu(\alpha B+\beta A))^2
                 -4\nu(1+\nu\alpha\beta) AB .
$$

## 3. The certificate and why it gives conics

Write
$$
 m=(Z^2,YZ,Y^2,XZ,XY,X^2),\qquad
 G=(1+2h)(1-q^3)^2 .
$$
The [integer table](conics.txt.gz) supplies three objects over
$\mathbb Z[w][q,k,l,h]$. They are a scalar $R$, a ternary cubic $J$
and a cubic $C$ in **six** variables $s_0,\ldots,s_5$. Here $J$ is a
polynomial, distinct from the classes $J_s$. The identities below
are checked by [conics.py](conics.py) as detailed in §5.
$$
 4R\Delta-J^2+8G C(m)=0 .
$$
At $q=k=l=h=0$ the entries are
$$
\begin{aligned}
 R&=1,\qquad J=2(X^3+Y^3-Z^3),\\
 C(s)&=\prod_{j=0}^2
      (s_4-w^j s_1-w^{j+1}s_3+w^{2j+1}s_0).
\end{aligned}
$$

Here is how to prove that $C$ continues to factor into linear forms.
Use the matrix $T$ with rows the six derivative indices $i$, columns
the 21 unordered pairs $jk$ and entries $C_{ijk}$ of third derivatives.
The pivot rows are $0,1,4$ and the columns are $00,01,04$. The
determinant is nonzero at the origin. The certificate verifies that
every four-rowed minor bordering this pivot vanishes identically.
Thus $T$ has rank three nearby. Its left kernel gives three independent
directions along which $C$ is constant. In particular $C$ is the
pullback of its restriction $c$ to the three pivot coordinates by a
linear projection. This projection depends analytically on the
parameters, since the pivot is invertible.

Let $K$ denote the Hessian determinant of $c$ and $o=(1,0,0)$. The
second check gives
$$
 K(s)c(o)=K(o)c(s),\qquad c(o)K(o)\ne0\text{ at the center}.
$$
To see why this suffices, a repeated factor would give a cubic in at
most two independent variables, contrary to $K\ne0$. At any smooth
point of the reduced plane cubic choose homogeneous coordinates
putting it at $(0,0,1)$ with tangent $y=0$. By Euler's identity the
last row of its Hessian there is $(0,2c_y,0)$. The vanishing of the
determinant forces $c_{xx}=0$, so the map to the tangent line in the
dual plane has zero derivative. In characteristic zero it is constant
on each irreducible component. Thus every component is a line.

The three distinct linear factors can be labeled holomorphically
near the center. For instance, cut with a fixed line avoiding the
three central crossings and use the tangent lines at the three
simple intersection points. Lift by the projection and absorb a
unit into one factor. Substituting $m$ now gives
$$
 C(m)=N_0N_1N_2,\qquad
 N_j\big|_0=(X-w^j Z)(Y-w^{j+1} Z).
$$
No irreducibility of the individual conics is needed.

## 4. The remaining planes move

Take $\Gamma=\sqrt{\delta}\,J/(2\sqrt R)$, taking the two roots
at zero to be $i$ and $1$. We have
$$
 F=x'^2+y'^2+z'^2+\Gamma^2-(2\delta G/R)N_0N_1N_2 .
$$
For each $j$ take the complete intersection
$$
 x'-i y'=0,\qquad z'+i\Gamma=0,\qquad N_j=0 .
$$
It lies in $F=0$. At the center, $\Gamma=d^3+e^3+i f^3$.
The conic is the pair $d=v_{2j+1}f$ or $e=v_{2j+1}f$ in the
notation of [cubics.md](cubics.md). On these lines $\Gamma$
reduces to $e^3$ or $d^3$, respectively. The first cubic has the
three even phases for $a/b$ and the second has the three even
phases for $e/c$ or $d/c$. The central intersection therefore
has exactly the 18 planes of $J_{2j+1}$ with multiplicity one,
as is also seen generically on each plane. It has the expected
codimension and is a complete intersection there. This persists
in a neighborhood and gives a flat family by the relative complete
intersection criterion. Its primitive cohomology class is the
parallel transport of $J_{2j+1}$.

This proves simultaneous persistence of $J_1,J_3$ and hence of the
whole $G_b$ on the eight-dimensional family.

## 5. Reproduction and proof of exactness

From the repository root, with Python 3 and NumPy, run

~~~sh
python3 research/f07/conics.py
~~~

The gzip file contains only decimal integers. The first block has
shape $(2,11,18,7,7,3)$ in row-major order. The leading index is
the coefficient of $1$ or $w$. The next selects $R$, then the ten
coefficients of $J$ in increasing exponents of $X$, then $Y$. The
last four indices are exponents of $q,k,l,h$. The second block has
shape $(2,56,22,10,10,3)$ with the 56 coefficients of $C$ ordered
by lexicographic nondecreasing triples in $0,\ldots,5$. The small
central values are checked directly in the power basis.

The following are the degree bounds in parameter order. The code
checks the displayed degrees of the input blocks by their shapes
and the vanishing of the last $q$ slice for $R$.

| Object or identity | $q$ | $k$ | $l$ | $h$ |
|---|---:|---:|---:|---:|
| $R$ |16|6|6|2|
| $J$ |17|6|6|2|
| $C$ |21|9|9|2|
| $\Delta$ |18|6|6|2|
| Sextic identity |34|12|12|4|
| Bordered minors and Hessian identities |84|36|36|8|

Indeed $A,B$ have $q$-degrees at most six and five, and
$\alpha,\beta$ at most four and three. Each pair involves only
its own parameter $k$ or $l$ to degree three. For the minus nodes
the point coordinates in **test_nodes** have $q$-degree at most
four and respective parameter degree at most three. Substitution
in the cubics or a translate by a constant gives degrees at most
18 and 12. The check uses 21 by 13 points with $k=l$ since each
node identity involves just one of them. For each affine cone
coordinate the values at steps $0,1,2,3$ with weights
$-11,18,-9,2$ give six times the exact derivative.

The other tests use consecutive integers starting at zero with one
more point than each degree bound in the table. For the sextic in
$X,Y,Z$ it suffices to put $X=1$ and use $Y,Z\ge0$ integral with
$Y+Z\le6$. For the ternary Hessian identity use the analogous
triangle of order three. Unisolvence follows by removing successive
rows and dividing by the corresponding linear factors.
**test_split** computes the bordered determinants by the adjugate,
without dividing by any pivot at the sampled points. It evaluates
$6c$ by contraction of its Hessian with the sample vector twice.
All grids are complete. In particular, no random polynomial identity
test enters the proof.

To lift from finite fields, bound a polynomial by the sum of the
complex absolute values of its coefficients in the displayed root
embedding. This bound is submultiplicative. For the input arrays the
sum of the absolute integer entries bounds it, giving bounds
$2^{23},2^{28},2^{42}$ for $R,J,C$ respectively. Each third
derivative of $C$ has bound $6\cdot 2^{42}$. For the Hessian
determinant as a polynomial in the three coordinates, each entry
has bound $18\cdot 2^{42}$. The bordered determinants and scaled
Hessian identities therefore have bounds below $2^{195}$.
For the remaining checks $S,A,B,\alpha,\beta$ have respective
bounds $6,153,2295,63,432$ by their formulas. The coefficients of
each node coordinate have absolute sum below $2^{12}$, including
the change of coordinates for the second point. The translated
cubic tests, their derivative combinations and the cleared sextic
identity all have bounds below $2^{100}$.

The eight primes are checked by trial division and each exceeds
$2^{27}$. For each, both distinct roots of $w^2+w+1$ are used.
Thus both integer coordinates of each coefficient of a tested
identity are divisible by the product of the primes. A nonzero
Eisenstein integer has magnitude at least one, so a nonzero
multiple of that product has magnitude above $2^{216}$. This
contradicts the bounds. The identities therefore hold exactly.

For machine arithmetic every prime is below $2^{28}$. During grid
expansion the longest dot product has 22 terms of reduced residues.
The initial linear combination uses input entries below $2^{31}$
in absolute value. In the determinant tests third derivatives have
magnitude below $6p$, adjugate entries are reduced after differences
of two products, and a three-term dot product has at most one
unreduced derivative per summand. All are within signed 64-bit
range. On the sextic triangle each quadratic monomial is at most
36, so even the unreduced 56-term evaluation is bounded by
$56\cdot36^3p$. The remaining field operations reduce at each step.

### Finding the certificate

We looked for a second presentation of $\Delta$ as a cubic square
minus twice a product of conics, starting with the three central
pairs of lines. Along parameter lines through zero one can fix the
$XY$ coefficients of two conics, then solve successively for the
ten cubic and sixteen remaining conic coefficients. The initial
linear system has rank 26. Modular power series suggested that the
cubic becomes polynomial after multiplication by a common square
root, and that the product in six formal variables, multiplied by
its square, is polynomial too. Interpolation and rational lifting
supplied the table after removing the common factor $G$ from the
latter product. The proof uses the verified table alone. Independent
mathematical review is pending.
