# Moving triples of planes on the sextic

Let $G_b$ be the specific shifted flux of
[the curve paper, §2](../../papers/fermat-curve.tex). Its marked Hodge
locus has local dimension **at least seven** at the Fermat point. Together
with the [quintic obstruction](README.md) this gives
$7\le d\le10$ and $416\le426-d\le419$.

We construct an eight-dimensional family of sextics. Most of the class
moves as unions of ruled surfaces. A correspondence reduces the Hodge
condition for the rest to at most one scalar equation. The [three-conic construction](conics.md) subsequently removes that
last equation by moving the other classes as complete intersections.
This note proves a local dimension estimate. It does not require a smooth hypersurface of solutions
in the eight parameters.

## 1. The class to be transported

Write $(a,b,d,e,f,c)=(x_0,x_1,x_2,x_3,x_4,x_5)$,
$u=\exp(\pi i/6)$ and $v_j=u^{2j+1}$. As in the paper, $C_\pi^{hkl}$
denotes the primitive projection of the plane imposing ratios
$v_h,v_k,v_l$ on the three consecutive pairs in $\pi$. All phase
indices are taken modulo six. For $h,k$ of like parity put
$j=k-2(h\bmod 2)$, $n=k+2(1-(h\bmod 2))$ and

$$
\begin{aligned}
 D_{hk}&=C_{012435}^{h4k}+C_{012534}^{hj0}+C_{012534}^{hk4},\\
 E_{hk}&=C_{031524}^{kh0}+C_{031524}^{nh2}+C_{021534}^{nh2},\\
 J_s&=\sum_{l,q\in\{0,2,4\}}
         (C_{012435}^{lsq}+C_{012534}^{lqs}).
\end{aligned}
$$

Then
$$
 3G_b=\sum_{h,k}(M_{hk} D_{hk}+N_{hk} E_{hk})
        -3C_{012435}^{040}+3C_{031524}^{222}+J_1+2J_3 .
$$

Rows are indexed by $h=0,\ldots,5$. Within a row the three allowed
$k$ occur in increasing order.

$$
 M=\begin{pmatrix}
 1&0&-1\\0&-1&1\\-1&1&0\\1&0&-1\\0&-1&1\\-1&-2&0
 \end{pmatrix},\qquad
 N=\begin{pmatrix}
 0&-1&1\\0&2&1\\-2&0&-1\\1&0&2\\-1&-2&0\\-1&1&0
 \end{pmatrix}.
$$

This identity can be verified in the primitive residue pairing. For
each plane take the sign of the printed permutation times the product
of the three corresponding $v^{\alpha_i+1}$, using the first index in
each pair. The coefficient is zero unless each pair of exponents sums
to four. [The check](cubics.py) computes the left side independently
using Jacobian determinants on the 38 original terms and compares all
coordinates over $\mathbb Z[u]$. See the [paper](../../papers/fermat-curve.tex)
for normalization and [Braun et al., §3](https://arxiv.org/pdf/2401.00470v2#page=13)
for the linear cycles. The pairing is nondegenerate. Each $J_s$ is
invariant under independent cube roots of unity on $a,b,c$, already
by permuting the planes in its sum.

## 2. Four plane cubics with prescribed nodes

Use $Y=(d,e,f)$ as coordinates on a projective plane. Start with
$$
\begin{aligned}
 S_0&=d^3+e^3-i f^3,\\
 A_0&=(d-u^9 f)(e-u f)(e-u^9 f),\\
 B_0&=(d-u f)(d-u^5 f)(e-u^5 f).
\end{aligned}
$$
The factors in each triangle are numbered $1,2,3$ in this order.
Thus $S_0^2-2A_0 B_0=d^6+e^6+f^6$.

Use six small parameters $r,t,m,p,\lambda,\mu$. Let $R_\pm$ be the
roots of $R^2+2rR+1=0$ and $T_\pm$ those of $T^2+2tT+1=0$, with
the plus branches taking the value $i$ at zero. For a general nearby
ternary cubic $S$ we choose cubics $A,B$ close to $A_0,B_0$ so that

* On $S=0$ the divisor cut by each of $A,B$ consists of three triple
  points near its original ones.
* The four cubics in the table retain ordinary nodes near the indicated
  intersections of lines. A pair $ij$ means lines $i$ and $j$.

| Cubic | Marked nodes |
|---|---|
| $A+\lambda S/R_+$ | $12,13$ |
| $A+\lambda S/R_-$ | $23$ |
| $B+\mu T_+ S$ | $12,23$ |
| $B+\mu T_- S$ | $13$ |

Here is the local existence argument. Each line of a triangle cuts
$S_0$ in a single triple point away from the vertices. In local
coordinates on the varying smooth curve $S=0$, prepare the restriction
of $A$ at each point as a unit times a monic cubic. Killing the linear
and constant coefficients after depressing the cubic imposes two
analytic conditions there. These account for the entire intersection
by degree. Each marked node imposes a single condition, vanishing of
the critical value near the vertex in an affine chart. The critical
point is analytic by its nonsingular Hessian.

The nine conditions on $A$ have independent linear parts with $S$ and
the parameters fixed at their base values. Indeed a variation in the
kernel must vanish at all three vertices. This seven-dimensional space
of cubics is precisely obtained by varying the three line factors. To
see this, differentiate their product. Restriction to each line shows
the kernel on triples of linear forms consists of rescalings with
sum zero. Now the two contact conditions per line say its variation
vanishes to order at least two on $S_0$ at the flex. The other two line
factors are units there. Only the tangent line has this property, up
to scalar. Thus the kernel consists just of multiples of $A_0$. The
same proof works for $B$. After fixing one nonzero coefficient of each
cubic, the implicit function theorem supplies the required analytic
choices. By shrinking the base, the marked nodes remain ordinary and
away from $S=0$.

## 3. The sextic and its independent parameters

Put $H=p^3$, $x=a^3,\ y=b^3-3pabc,\ z=c^3,\ w=S(Y)$. Set
$$
\begin{aligned}
 Q={}&x^2+y^2+z^2+(1+H^2+2H(m-2rt))w^2\\
 &+2\big(rxy+tyz+mxz+(t-Hr)xw+(2rt-m-H)yw+(r-Ht)zw\big),\\
 F={}& Q-2(A+\lambda z)(B+\mu x).
\end{aligned}
$$
At zero we have the smooth Fermat sextic. Direct substitution gives
$$
\begin{array}{ll}
 Q=0 &\text{if }x=R(y-Hw),\quad z=w/R,\\
 Q=0 &\text{if }y=Tz+Hw,\quad x=Tw.
\end{array}
$$
In the first line we impose $A+\lambda S/R=0$ and in the second
$B+\mu T S=0$. The remaining cubic equations in the two cases factor
as
$$
\begin{aligned}
 x-Ry+R^2p^3z&=\prod_{v^3=R}(a-vb+pv^2c),\\
 y-Tz-p^3x/T&=\prod_{v^3=T}(b-vc-p a/v).
\end{aligned}
$$

There are eight independent directions in moduli. At zero the mixed
derivatives for $r,t,m,p,\lambda,\mu$, meaning the parts involving at
least one of $a,b,c$, are
$$
 2(xy+zS_0),\quad 2(yz+xS_0),\quad 2(xz-yS_0),\quad
 -6ab^4c,\quad -2z B_0,\quad -2x A_0 .
$$
They are independent in the Fermat Jacobian ring by the first three
pair products, the monomial $ab^4c$ and the last two distinct external
cubes. Changes of $A,B$ in these derivatives contribute only in $Y$.

Two more directions are obtained with all six parameters zero. First
scale $S_0$ while keeping the triangles fixed. This gives $2S_0^2$,
nonzero modulo $(d^5,e^5,f^5)$. Second put
$K=f^3-3qdef$ and $S=d^3+e^3-iK$. Replace every line
$d-u^j f$ by $d-u^j f+u^{2j}q e$ and interchange $d,e$ in the
rule for the other lines. Each still meets $S$ triply, by substituting
$f=u^{-j}d+u^j q e$ or its interchange. All vertices persist.
The product of the six lines is
$$
 (d^3-q^3e^3-i K)(e^3-q^3d^3-i K).
$$
Thus this direction gives $-6def^4$ in $F$, independent of $2S_0^2$.
The coefficient normalizations in §2 can be chosen as those of
$de^2$ in $A$ and $d^2e$ in $B$, unchanged to first order by these
line variations. Even a rescaling correction adds only a multiple of
$A_0 B_0$, proportional to $S_0^2$ in the Jacobian ring. Use the two
indicated variations of $S$ together with the six parameters. The
classifying map of this polydisc to a marked deformation slice is a
local embedding by the independent differentials.

## 4. Why the indicated groups move

Fix one row of the table and partially normalize the family of plane
cubics at the marked nodes alone. This is a proper flat family of
curves. Locally at each marked section the equation is analytically
$uv=0$ over the base by the parameterized Morse lemma. Separate these
two branches and leave the rest of the family unchanged. At zero the
result is a union of projective lines with a forest as its dual graph,
possibly disconnected.

For the first two rows solve $c^3=S/R$ on this partial normalization,
with $c$ a section of the pulled back $\mathcal O(1)$. For the last
two solve $a^3=T S$ in the same way. The right sides vanish exactly to
order three on disjoint smooth sections. Dividing out their cubes
locally gives an unramified three-sheeted cover, also at the zeros.
Equivalently one twists the line bundle down by the three sections and
takes cube roots of a nowhere zero section of its third power.

On each connected component at zero the cover is trivial, since a
tree of projective lines is simply connected. The three sections on
each component extend after shrinking the base. In detail, separate
the finitely many compact components of the central curve into
disjoint neighborhoods and do likewise for the central cover.
Properness ensures these neighborhoods cover all nearby fibers.
Over each base neighborhood of the curve the three corresponding
pieces of the cover have degree one near every point of the central
component, by local triviality. Shrinking once more by compactness
gives degree one throughout. Restoring the zeros gives the asserted
sections. This works also when an unmarked node smooths.

We verify the choice of sections explicitly. Take the plus row for
even $h$ and the minus row for odd $h$. In the $A$ rows choose the
linear factor starting at $a=v_h b$. At zero the three prescriptions
for $c$ on lines $1,2,3$ of $A_0$ are respectively
$$
 c=e/v_k,\qquad c=d/v_j,\qquad c=d/v_k.
$$
They cube to $S_0/R$. On the plus row they agree at the unmarked
vertex $23$. On the minus row they agree at both $12$ and $13$,
using $v_j/v_k=u^{-4}$ there. For the $B$ rows take the linear
factor starting at $b=v_h c$. The prescriptions on $B_0$ are
$$
 a=v_k e,\qquad a=v_n e,\qquad a=v_n d.
$$
They cube to $T S_0$. They agree at $13$ for the plus row since
$v_n/v_k=u^4$, and at $12,23$ for the minus row. This verifies all
gluing needed on the partial normalizations.

For each resulting section, join its graph to the free remaining
coordinate using the chosen linear factor of §3. More explicitly, on
the $A$ rows take the projective bundle of lines in
$\mathcal O(-1)\oplus\mathcal O$ on the partially normalized curve.
The tautological vector gives $Y$ and hence $c$ by the section. The
other coordinate gives $b$ and the factor determines $a$. On the $B$
rows the section gives $a$, the free coordinate gives $c$ and the
factor determines $b$. These maps are everywhere defined including
where $Y=0$. Their images lie in $F=0$ by §3.

The pushed forward fiber cycles specialize with multiplicity one to
the indicated planes. Indeed over each original line the bundle maps
generically one-to-one to the plane. Flatness of the projective bundle
family and proper pushforward give flat **cohomology classes** in the
smooth hypersurface family. One can restrict to an analytic parameter
disc, take the fundamental class of the total cycle and intersect
with the fibers. Flatness gives their fundamental cycles and proper
pushforward commutes with this intersection. The restrictions of the
total class agree under parallel transport.

Taking all components gives $D_{hk},E_{hk}$ after primitive projection.
In the plus rows one may also take the separate line $1$ of $A_0$,
or line $2$ of $B_0$. At $(h,k)=(0,0)$ for $A$ and $(2,0)$ for $B$
these give exactly $C_{012435}^{040}$ and $C_{031524}^{222}$. The
hyperplane square is flat, so primitive projection causes no change
in the conclusion.

## 5. One equation for the remaining class

Set $J=J_1+2J_3$. Over the same polydisc consider an auxiliary smooth
family $F'$ obtained by using $(a'^3,b'^3,c'^3)$ for $x,y,z$, keeping
**all** coefficients, including $H=p^3$. This family admits independent
cube roots of unity acting on $a',b',c'$. The flat continuation of $J$
on it is invariant. At zero the invariant space inside $F^3$ of the
Hodge filtration has dimension one. The holomorphic four-form has the
product character from the differential form. A degree-six Jacobian
monomial giving $H^{3,1}$ is invariant after this shift exactly when
the exponents on all three variables are $2$, leaving the unique
monomial $a'^2 b'^2 c'^2$. The invariant rank is constant nearby by
the averaging projector. The real primitive class $J$ therefore stays
Hodge wherever its period against one local generator of that line
vanishes. This holomorphic function vanishes at the origin.

To transfer this conclusion to $F$, use the incidence correspondence
in projective eight-space with common coordinates $Y$ and
$$
 a'^3=a^3,\qquad b'^3=b^3-3pabc,\qquad c'^3=c^3,\qquad F=0 .
$$
The maps to the two sextics are everywhere defined, finite and flat of
degree 27. In affine projective charts adjoining the other coordinates
amounts to three monic cubics, solving for the outer two first.
This relative cycle gives a flat map of cohomology preserving Hodge
types, by pullback and pushforward via its cycle class. At zero it is
the sum of the graphs of the 27 group elements, each with multiplicity
one on the dense open where the three coordinates are nonzero. On
$J$ it acts as multiplication by 27. Thus whenever $J$ on $F'$ stays
Hodge, so does its continuation on $F$, even for $p\ne0$.

We have transported every summand of §1 on the zero set of a single
holomorphic function on the eight-dimensional polydisc. That set has
local dimension at least seven. The embedding in §3 proves the claim.

## Reproduction and remaining questions

From the repository root with Python 3, NumPy and SymPy run

~~~sh
python3 research/f07/cubics.py
~~~

The computation checks the cyclotomic identity and the polynomial
factorizations in §§2–3. The incidence, gluing and dimension arguments
are mathematical arguments. Independent review is pending. See the [continuation](conics.md) for
the remaining classes. The [two extra parameters](ten.md) give equality in the upper bound.
