# The ordinary volume in the threefold flux count

We evaluate the volume in integral word coordinates for
[the threefold asymptotic](threefold.md). Work on a single
product of full modular regions. The answer is
$$
 \frac{\pi^8}{864\cdot8!}\, L^8.                           \tag{1}
$$
This is the continuous part of the global count. There is
a separate [integral cusp contribution](boundary.md).

## 1. The differential

Let $V_+,V_-$ be the two orthogonal eight-dimensional eigenspaces
of the central Weil involution $B^{\otimes4}$, using the Euclidean
metric of the integral words. In the notation of (3) in the
main proof, use Euclidean measure on $h\in V_+$ and ordinary
Lebesgue measure on the real and imaginary parts of the periods.
Write $T_h$ for the eight columns in $V_-$ obtained by acting on
$h$ in one slot at a time with
$$
 S=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$
The absolute Jacobian of $(x,y,h)\mapsto n_x a_y h$ is
$$
 2^{-8}\,|\det T_h|\,\prod_{j=1}^4 y_j^{-2}.                \tag{2}
$$
Indeed apply the inverse of the tensor frame to the entire
differential. This preserves determinant in absolute value.
The $h$ columns now span $V_+$ orthonormally. In one slot
$g=n_x a_y$ has $g^{-1}\partial_xg=(S+B)/(2y)$,
$g^{-1}\partial_yg=Z/(2y)$. The $B$ part stays in $V_+$.
Projection to $V_-$ gives (2). The determinant is nonzero
on the isolated part and that part is injective by the
[global uniqueness argument](threefold.md#1-labels-and-reduced-centers).
Critical values have measure zero. In particular (2) is
also the volume formula over any measurable period subregion.

As $\int_{\mathcal D} dx\,dy/y^2=\pi/3$, it remains to
integrate $|\det T_h|$ over $\|h\|\le1$ and multiply by
$L^8$ from scaling the eight variables and the degree-eight
determinant by $\sqrt L$.

## 2. Two real matrix blocks

In the [two-pair description](../f09/minimum.md#1-a-spectral-isolation-test-for-all-squares)
replace the coefficient matrix by the corresponding map
$A$ using $R=B\otimes B$ on the source. This is a Euclidean
isometry at the center. Use orthonormal eigenbases of $R$
on both sides. In these coordinates $V_+$ is exactly block
diagonal and $V_-$ exactly block off-diagonal, so write
$$
 A=\operatorname{diag}(X,Y),\qquad X,Y\in M_2(\mathbb R).
$$
In particular the entries of the two blocks are orthonormal
coordinates on $V_+$. The four generators on a pair become
symmetric off-diagonal block matrices. The four upper blocks
form an orthogonal basis of $M_2(\mathbb R)$ with squared
length two, since the full generators are orthogonal of
squared length four. Thus changing generator coefficients
on the two sides to their upper blocks $U,V$ contributes
a factor $(\sqrt2)^8=16$.

The variations on the source act by minus right multiplication
on $A$, those on the target by left multiplication. The
off-diagonal outputs are
$$
 (VY-XU,\ V^tX-YU^t).
$$
Use independent orthogonal singular value decompositions
on $X,Y$. They transform both domain and range by isometries.
For the two lists of squared singular values $(p_1,p_2)$ and
$(p_3,p_4)$ the outputs now separate into four two-variable
maps, giving
$$
 |\det T_h|=16\prod_{i=1}^2\prod_{j=3}^4|p_i-p_j|.         \tag{3}
$$
The [symbolic check](flux_volume.py) uses explicit orthogonal
frames and verifies this determinant on the diagonal blocks.

## 3. An elementary integral

A real two-by-two matrix acts on $\mathbb C$ by
$z\mapsto a z+b\bar z$. Entry measure becomes
$4\,d^2a\,d^2b$ by the linear change of coordinates.
The singular values are $r+s,|r-s|$, where
$r=|a|,s=|b|$. Indeed the two phases may be removed by
rotations of source and target. After integration over angles
the measure is $16\pi^2rs\,dr\,ds$. On the ordered squared
singular values $p\ge q$ this gives
$\pi^2(p-q)\,dp\,dq/\sqrt{pq}$, counting both orders of $r,s$.
For symmetric integrands on the whole positive quadrant use
$\pi^2|p-q|/(2\sqrt{pq})$ instead.

Write $\Delta(p)=\prod_{i<j}(p_j-p_i)$. Combining the two
measures with (3), the desired unit-ball integral is
$$
 16(\pi^2/2)^2
 \int_{p_i>0,\ \sum p_i\le1}
     |\Delta(p)|\prod p_i^{-1/2}\,d^4p .                    \tag{4}
$$
We show the simplex integral is $6/8!$ directly. The integral
on the whole orthant with exponential factor $e^{-\sum p_i}$
is $8!$ times the simplex integral, by homogeneity of degree
eight including the measure and integration in the radial
variable $\sum p_i$.

To evaluate this exponential integral put
$f_i(x)=x^{i-1/2}e^{-x}$ for $i=0,1,2,3$ and
$$
 a_{ij}=\int_{0<x<y}
    (f_i(x)f_j(y)-f_j(x)f_i(y))\,dx\,dy .
$$
On four ordered variables the determinant of the $f_i$
is the desired integrand. Its ordered integral is
$a_{01}a_{23}-a_{02}a_{13}+a_{03}a_{12}$.
Indeed integrating the determinant over the two conditions
$x_1<x_2,\ x_3<x_4$ gives twice this expression by expansion.
The six shuffles of the two ordered pairs have signs adding
to two, giving the assertion. Multiply by 24 for the whole
orthant.

For $i<j$ first integrate $x+y$ after setting $u=x/(x+y)$.
This gives
$$
 a_{ij}=(i+j)!\int_0^{1/2}
 [u(1-u)]^{i-1/2}((1-u)^{j-i}-u^{j-i})\,du .
$$
With $w=\sqrt{u(1-u)}$ the integrand times $du$ becomes
$2w^{2i}dw$ if $j-i$ is one or two and
$2w^{2i}(1-w^2)dw$ otherwise. Consequently
$$
 (a_{01},a_{02},a_{03},a_{12},a_{13},a_{23})
 =(1,2,11/2,1/2,2,3/2).
$$
The alternating product above is $1/4$. This proves the
value of the simplex integral, and (4) becomes $24\pi^4/8!$.
Substitution into (2) gives
$$
 2^{-8}(\pi/3)^4(24\pi^4/8!)\,L^8
       =\frac{\pi^8}{864\cdot8!}\,L^8
$$
as claimed.
