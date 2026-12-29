# W03 · An exact two-charge mass cutoff

[Physical interpretation](README.md) · [Integer verification](plane.py)

Let $\Lambda\subset\mathbb R^2$ be a Euclidean momentum lattice with
area $\Delta$ and shortest nonzero length $s$. For a cutoff $M$ take
the convex hull of $v/\|v\|$ for all nonzero $v\in\Lambda$ of length
at most $M$. If these do not span, the centered inradius is zero.

**Theorem.** In the spanning case the largest angular gap has an
endpoint on a primitive line of length strictly below $2s$. There
are at most six such lines. For each retained short representative
$u$ choose $v$ completing a positive basis, and write $a=\|u\|$.
For each sign set
$$
t=\pm\langle u,v\rangle,\qquad
D_\pm(u)=t+a^2\left\lfloor
\frac{\sqrt{a^2 M^2-\Delta^2}-t}{a^2}
\right\rfloor.
$$
Let $D$ be the minimum of these values. Then the inradius is
$$
\rho(M)=\cos\left(\tfrac12\operatorname{atan2}(\Delta,D)\right)
       =\sqrt{\tfrac12\left(1+\frac D{\sqrt{D^2+\Delta^2}}\right)}.
$$

## Proof

The primitive representatives of consecutive directions $u,w$
form a basis. The triangle $0,u,w$ lies in the cutoff disk and
contains no other lattice point. A nontrivial lattice coset in the
half-open parallelogram of $u,w$ would give such a point, using
$u+w-x$ if the coordinates of $x$ sum to more than one.
Thus their unsigned determinant is $\Delta$. Also
$\|u+w\|>M$, or the sum gives an intermediate direction. Each gap
is less than $\pi$ by spanning and antipodal symmetry.

Fix a gap with endpoints of lengths $a,b$ both at least $2s$.
Then $ab\ge s(a+b)>sM$. The gap angle $\theta$ must be acute.
Indeed $\|u+w\|>\max(a,b)$ implies $\cos\theta>-1/2$. If
$\theta\ge\pi/2$, then
$$
\Delta=ab\sin\theta > ab\sqrt3/2,\qquad
s M<s\sqrt{a^2+b^2}\le ab/\sqrt2,
$$
contradicting $\Delta\le sM$ from any independent retained vector
and a shortest one. But an acute angle with sine $\Delta/(ab)$
is strictly smaller than a gap incident to a shortest vector,
since the latter has sine at least $\Delta/(sM)$. This proves
the short endpoint assertion.

Every neighbor on a given side of a primitive $u$ must be a
basis mate, hence has form $\pm v+ku$. Among those in the disk
the angle is minimized by the largest dot product with $u$, because
the absolute determinant is fixed. A mate on each side exists by
the consecutive-direction argument. The squared norm of a mate
is $((t+ka^2)^2+\Delta^2)/a^2$. This gives the displayed floor,
including when the largest admissible dot product is negative.
The minimum dot product among the selected neighbors gives the
widest gap. The distance to its chord gives the formula for $\rho$.

To count the short lines take a shortest vector $(s,0)$ and complete
it to a reduced basis with second vector $(x,h)$, $0\le x\le s/2$,
using shifts and reflection. Then $h\ge\sqrt3s/2$.
For a primitive short vector with coefficients $(u,v)$ take $v\ge0$.
If $v=0$ there is one line. If $v=1$ the inequality
$|us+x|<\sqrt{4s^2-h^2}$ leaves only $u=-2,-1,0,1$.
If $v=2$ then $|us+2x|<s$, so only the odd integer $-1$ is
possible. No larger $v$ can occur. The spanning threshold is
$\sqrt{x^2+h^2}$, since vectors with second coefficient of magnitude
at least two have vertical component at least $2h$.

## Consequences and checks

For fixed $\Lambda$ and large $M$ the widest gap does touch a
shortest direction. For every other short line of length $a>s$
its neighbor has length greater than $M-a$. For sufficiently large
$M$ the gap is acute by the floor formula and $a(M-a)>sM$.
Only finitely many such lines need consideration. At a shortest
line the neighboring length is in $(M-s,M]$. Hence
$$
1-\rho(M)=\frac{\Delta^2}{8s^2M^2}+O_\Lambda(M^{-3}).
$$

One cannot keep just the shortest lines for every cutoff. With
Gram matrix $\operatorname{diag}(400,441)$ and $M^2=2041$, the two
gaps at the shortest line have dot product 800, while the widest
gap has dot product 441 between $(-1,1)$ and $(0,1)$.

[plane.py](plane.py) implements the formula with integers after
clearing denominators. As a separate check it sorts the entire
primitive half-circle by determinant at every shell of the indicated
test grid. Run python3 research/w03/plane.py from the repository
root. The present grid gives 30,419 exact comparisons.
