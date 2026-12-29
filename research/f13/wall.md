# A smooth curve on each positive-volume rational ray

This strengthens §2 of [the boundary argument](boundary.md), independently
of either polyhedral covering assumption. Use its notation. If $b(q)>0$
then for some $N$ **every** $jNq$, $j\ge1$, is represented by a smooth
connected curve on the original threefold. The previous [interior
argument](../../papers/curve-towers.tex) inverts multiplication by a
big nef class. On a divisorial wall this map can have a kernel. The
second divisor below need only become nef on a general surface.

## The kernel along a face

On the smooth flopped model $Y$ write $q=D^2$ with $D$ big and nef.
Take the birational contraction $f:Y\to W$ of the face containing $D$
in its relative interior. Then $D=f^*D_W$ with $D_W$ ample real, by
[Kawamata, Theorem 1.9](https://arxiv.org/pdf/alg-geom/9701006).
Write $T_A(L)=A L$ as a map to the dual space.
For $A$ in the relative interior of the same big nef face,
$$
\ker T_A=\ker T_D .
$$
Indeed $T_A$ as a bilinear form has one positive direction and is
negative semidefinite on the orthogonal complement of any positive
vector, by the ample Hodge index theorem and a limit. For $L$ in its
kernel apply this to $A+tD$ for both signs of sufficiently small $t$
and use $A$ as positive vector. Then
$$
t D L^2\le
\frac{((A+tD) A L)^2}{(A+tD) A^2}=0.
$$
Thus $D L^2=0$. Since $D A L=0$ and $D A^2>0$, the same semidefiniteness
for $D$ shows that $L$ is in its radical (apply the quadratic inequality
to $L+sV$ for every $V$ in the orthogonal complement). Interchange
$A,D$ to conclude.

Hence the image is fixed too. Choose rational $A=f^*A_W$ approaching
$D$ within the face. There are rational $B$ approaching $D$ with
$A B=q$: solve on a fixed complement of the kernel with the kernel
component of $D$ held fixed, then approximate in the rational affine
solution space. This produces a **real** solution near $D$ first,
and rational ones by density since $A,q$ are rational.

## Uniform positivity off the exceptional locus

Take a very ample integral $H$ on $Y$ and a very ample $J$ on $W$.
For some integer $l$, the sheaf $f_*\mathcal O_Y(-H)\otimes\mathcal
O_W(lJ)$ is globally generated. Consequently $lf^*J-H$ has no base
points over the isomorphism locus. For every irreducible curve $C$
meeting that locus,
$$
H\cdot C\le l f^*J\cdot C.
$$
Choose $\delta>0$ such that $D_W-2\delta J$ is ample. Then
$(B-D)+(\delta/l)H$ is ample for all sufficiently close $B$.
Thus $B\cdot C\ge\delta f^*J\cdot C$ simultaneously on these curves.
Fix such rational $A,B$ with $B^2 A>0$.

Take a general smooth surface $S\in |rA|$ for $r$ divisible and large,
pulled back from a very ample system on $W$. It avoids the exceptional
images of dimension zero, and meets every one-dimensional exceptional
image at general points. Indeed the image of the non-isomorphism
locus has dimension at most one by normality, and there are only
finitely many exceptional components. Thus every curve of $S$ lying
entirely over that locus is contracted to a point and belongs to a
divisorial exceptional component $E$ dominating a curve. Here finitely
many jump points, intersections of image curves and images of exceptional
curves not in divisors can all be avoided.

For each such $E$, $A B E=q E=D^2 E=0$. We explain why this kills the
degree of $B$ on **each** curve in the general fibers of $E$, even
when they are reducible. The generic fiber of the integral surface
$E$ over its image curve is integral over the function field. Its
geometric irreducible components are conjugate and geometrically
reduced in characteristic zero. They have equal $B$-degree. The sum
of degrees vanishes by $A B E=0$ and the positive degree of $A_W$
on the image. After finite base extension spread out the components
and shrink the image curve until they give geometrically integral
fibers of constant degrees exhausting the fiber. This is the
generic flatness and geometric integrality argument over a curve.
The hyperplane defining $S$ may avoid all removed points.

It follows that $B|_S$ is nef and big. Moreover $K_S=rA|_S$ by
adjunction, so $(hB)|_S-K_S$ is nef and big for sufficiently divisible
large $h$. For curves meeting the isomorphism locus use the uniform
bound above and $A_W\le cJ$ in nef order. On the remaining curves
both degrees vanish. Bigness follows from the positive leading square.
The basepoint-free theorem on the smooth surface makes $pB|_S$
globally generated for some integer $p>0$.

## Transport and torsion

Arrange that $S$ contains no component of the codimension-two bad set
for the small map back to $X$. General curves in the complete linear system on $S$ of the restriction
of $jpB$ are smooth and irreducible by Bertini, since the system has two-dimensional image.
They avoid the finitely many bad points on $S$. Their free class
on $X$ is $jrpq$. For clarity on integral homology, the inclusion of
$S$ minus finitely many points into $S$ induces an isomorphism on
$H_2$ by excision and the relative homology of the real four-ball.
Thus the integral transported class for $j$ is exactly $j$ times
the one for $1$. Taking $j$ divisible by the torsion exponent gives
the assertion for $N=rp\,\exp H_2(X,\mathbb Z)_{\rm tors}$.
