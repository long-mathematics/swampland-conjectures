# F02 · Counting self-dual pairs on the Legendre curve

29 December 2026. Research draft, pending independent review. [Symbolic checks](verify.py).

For the symmetric three-torus problem with vanishing
superpotential, see the [exact orbit count and discrepancy
in published totals](torus.md) and the [two-term asymptotic
and simultaneous cuts](torus-asymptotic.md).

For three independent elliptic curves and an axiodilaton see the
[smooth threefold asymptotic](threefold.md), including the integral
contribution at the cusps. The present note treats a rank-five lattice.

Take the Legendre elliptic family over the thrice punctured sphere. Use the
permutation **invariants** in the tensor fourth power of integral first
cohomology, with the fourth tensor power of the alternating polarization,
as in [the F03 construction](../../papers/self-dual-semialgebraicity.tex).
Count pairs of a point and an integral class fixed by the Weil operator,
of positive self-intersection at most $L$. Keep both signs. Write $I$ for
the number of isolated pairs and $N$ for the number of connected components.

**Claim.** For either count the answer is
$$
\frac{7\pi^2}{15\sqrt6}L^{5/2}+O(L^{9/4}).
$$
In particular this includes the full self-dual locus in this variation,
including classes outside the middle Hodge type. The problem of finiteness is
treated generally by [Bakker, Grimm, Schnell and Tsimerman](https://arxiv.org/abs/2112.06995v3).
For context compare [Bhargava and Shankar](https://annals.math.princeton.edu/2015/181-1/p03)
on counting binary quartics by invariants. Here the single quadratic cutoff,
the specified tensor lattice and the inclusion of reducible forms matter.
No priority claim is intended. This calculation does not count distinct
projected vacua or implement additional physical constraints.

## Reduction and isolation

The base is $Y(2)$ because ordering the three finite roots labels the nonzero
two-torsion, and their cross ratio with infinity recovers the parameter.
The sign of the lift of the projective monodromy disappears in degree four.
Use the upper half-plane with its usual projective modular action, identifying
the standard integral representation with its dual by the alternating form.
A tensor is recorded by its five word coefficients $(a,b,c,d,e)$, or
$$
aX^4+4bX^3Y+6cX^2Y^2+4dXY^3+eY^4.
$$
The group acts on the column of basis coefficients, so upper unipotent
translation by $x$ replaces $Y$ by $Y+xX$ in one convention. We use the
reversed basis, with $X$ the **second** vector, so translation replaces
$X$ by $X+xY$. The diagonal taking $i$ to $iy$ acts with weights
$y^{-2},y^{-1},1,y,y^2$ in the displayed order.

At $i$ the Weil operator is induced by a quarter turn. Hence all solutions
over $z=x+iy$ are obtained by translating
$$
(A/y^2,B/y,C,-By,Ay^2)
$$
by $x$. The pairing is
$$
Q=2ae-8bd+6c^2=2A^2+8B^2+6C^2.
$$
Equivalently, use primes for coefficients after translation by $-x$.
Then $d'=-b'y^2$ and $e'=ay^4$.

For a fixed nonzero tensor the solution is empty, a point or a complete
geodesic. Indeed two distinct half turns fixing it have hyperbolic product.
In coordinates taking their axis to the vertical this product is diagonal,
so only the middle word sum can survive. Its two double real roots must
be exchanged by any fixing half turn, which is equivalent to the center
lying on that axis. Every center there works. In particular a simple
root rules out a geodesic. The fixed-label sets descend by the label
stabilizers. They give individual components since the integral lattice
is locally discrete in the bundle and each orbit of labels is locally
open and closed among labels.

For geodesics it suffices to count labels meeting a compact truncation
of the full modular domain $D=\{|x|\le1/2, |z|\ge1\}$, then multiply
by at most six. A complete geodesic cannot stay inside the disjoint open
translates of $y>2$ (each has only one ideal endpoint). On the truncation
the labels lie in a box of size $O(R)$ for $R=\sqrt L$ and have zero
quartic discriminant. This gives $N-I=O(R^4)$ by the polynomial grid
bound. For isolated pairs in the interior of $D$ the multiplier is
exactly six, the index of the level group in the projective modular
group. We bound all side contributions below, so elliptic stabilizers
do not affect the leading term.

## Labels with nonzero first coefficient

Use the map from $(A,B,C,x,y)$ to the translated label above. Its absolute
Jacobian is
$$
|4A(A+3C)-8B^2|/y^2.
$$
At $i$, after eliminating the first three columns, the last two columns
are $(A+3C,-4B)$ and $(-2B,4A)$. Equivariance and invariance of $dx\,dy/y^2$
give the general formula. A geodesic gives a kernel direction. Thus the
image of geodesic solutions has measure zero, and the change of variables
counts isolated labels once, by uniqueness. Side images also have measure
zero. The condition $a\ne0$ removes a null set from this volume.

With $(u,v,w)=(\sqrt2 A,\sqrt8 B,\sqrt6 C)$ the signed numerator has
eigenvalues $3,-1,-1$. Its absolute angular mean on the unit sphere is
$\int_0^1|4s^2-1|\,ds=1$. The label volume is therefore
$$
\frac{\pi}{3}\frac{4\pi R^5}{5\cdot4\sqrt6}
=\frac{\pi^2}{15\sqrt6}R^5.
$$

Here are details controlling the unbounded domain. We use the following
elementary quadrature observation. On any bounded box a semialgebraic
indicator of fixed formula with real parameters has uniformly bounded
variation on coordinate lines, by real quantifier elimination and the
univariate root bound. The same holds for any uniformly bounded
semialgebraic function of fixed formula by applying this argument to
superlevel sets and integrating over levels. Replacing one integral by
mesh $h$ times the grid sum costs $O(h)$ for bounded $h$, including
open or closed ends. Other coordinates may be integrated or summed with
bounded total mesh weight. This also applies to conditions of isolation,
expressible by excluding a second distinct center anywhere in the plane.

Split into half-open slabs $Y\le y<2Y$ with dyadic $Y$ starting at
$\sqrt3/2$. Scale the label coordinates by dividing by
$$
(R/Y^2,R/Y,R,RY,RY^2).
$$
These boxes are uniformly bounded by the parametrization, with product
of scales $R^5$. For $Y>\sqrt R$ no integral $a\ne0$ occurs, and the
omitted volume is $O(R^{9/2})$. Otherwise replace grid sums in all
coordinates except the first by integrals. The cost per slab after
restoring scale is $O(R^4Y)$ by the observation above.

For the first coordinate the mesh is as large as $Y^2/R$. But the
four-dimensional section volume as a function of $a$ has total variation
$O(1/Y)$ in scaled units. Indeed hold $A=ay^2$ in the Jacobian formula,
using $dA=y^2 da$ in the full change of variables. The section density
in unscaled units integrates
$$
|4ay^2(ay^2+3C)-8B^2|\,
\mathbf1_{2a^2y^4+8B^2+6C^2\le R^2}
$$
over $B,C,x,y$ in the slab. This works for each fixed nonzero $a$
by the same injectivity and zero-Jacobian argument on that slice
(the geodesic tangent preserves $a$). Set the section to zero at zero.
For fixed integration variables the variation is $O(R^2)$ including
the possible puncture. Integration gives $O(R^4Y)$, divided by the
product $R^4Y^2$ of the last four scales. Thus the last quadrature cost
is also $O(R^4Y)$. Side-only slices have zero volume and obey the same
bounds. Summing geometrically gives error $O(R^{9/2})$.

## The missing cusp term

If $a=b=0$, any nonzero solution has $d'=e'=0$, hence a geodesic.
If $a=0$ and $b\ne0$, infinity is a simple root, so every solution is
isolated. Take $b>0$ and double for signs. Put
$$
s=c-2bx,\qquad t=-d+3cx-3bx^2=by^2.
$$
For fixed $b,c,d$ the required last coefficient is
$$
e=4xd-6x^2c+4x^3 b,\qquad de/dx=-4t.
$$
The conditions are $|x|\le1/2$, $t\ge b(1-x^2)$ and
$6s^2+8bt\le R^2$. The valid set has boundedly many intervals and points,
and distinct valid centers cannot give the same label. Counting integer
$e$ costs $O(1)$ beyond integrating $4t$ over these intervals, also for
strict sides. There are $b\ll R, |c|\ll R, |d|\ll R^2/b$, so this error
totals $O(R^3\log(2R))$.

For fixed $b,x$ replace summation over $c,d$ by integration. Scaling by
$R,R^2/b$ and dividing the integrand by $R^2/b$ gives bounded support
and height. The quadrature observation bounds the cost by
$O((R^5/b^2)(1/R+b/R^2))$, totaling $O(R^4)$. The change to $s,t$
has unit absolute determinant. Relax the lower limit to zero at cost
$O(Rb^2)$ per $b$ and extend the resulting sum from $b\le R$ to infinity
at cost $O(R^4)$. Both signs together now give
$$
2\sum_{b\ge1}\int_{|s|\le R/\sqrt6}
\int_0^{(R^2-6s^2)/(8b)}4t\,dt\,ds
=\frac{\zeta(2)}{15\sqrt6}R^5.
$$
The same leading term holds for open and closed sides. Adding the bulk
and multiplying by six proves the claim. In particular a volume-only
argument loses one seventh of the main term.

## Exact minimum for the entire primitive cohomology

[All groupings and every even number of factors from four on](minimum.md)
admit a complete count at square two. The proof reduces the
tensor to two complementary words in integral bases, forcing
the periods onto modular translates of the imaginary axis.
The projection and marked component counts are different.

## Two independently varying curves

For both [three copies and one](pairs.md) and [two copies
of each](balanced.md), the full primitive count has main
term $K L^{11}$ and error $O(L^{21/2})$, with different
constants. Isolated pairs above centers with complex
multiplication by orders in a common imaginary quadratic
field account for the leading term. [Exact checks](pairs.py)
include both kernel determinants and tail enclosures.

## Geometric extension and checks

[For the entire primitive lattice](geometric.md) of the fourth fiber
power the exponent becomes 11. Run `python verify.py` in a SageMath
environment with SymPy. The test expands the translation and determinant,
checks the integrals, and independently takes saturated integer kernels
of the tensor equations for all 255 reduced primitive matrices through
determinant 60, including 34 with even diagonal. It bounds
$11!\sqrt3 K/\pi^{11}$ between 45555399068 and 45555399101 in units
of $10^{-15}$ by summing through determinant 1024. Reduction selects the
positive off-diagonal on the paired edges of the standard modular domain.
The only nontrivial projective stabilizers are at the square and hexagonal
points. These checks do not independently certify the asymptotic arguments.
