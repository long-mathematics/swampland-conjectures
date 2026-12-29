# The shifted flux forces an exceptional Dwork parameter

**F04, F05 and F21–F24.** Consider the smooth sextic fourfolds

$$
 X_s:\sum_{j=0}^5 x_j^6=6s x_0x_1\cdots x_5,\qquad
 s\in S=\mathbb A^1_{\mathbb C}\setminus\mu_6 .
$$

Write $H=h^2$ for the square of the hyperplane class, $Q$ for
intersection and $L=H^\perp\subset H^4(X_s,\mathbb Z)/\mathrm{tors}$
for the Lefschetz primitive lattice. Then $Q(H,H)=6$ and
$c_2(X_s)=15H$. We count **shifted primitive Hodge fluxes** $G$
with

$$
 G\in L_{\mathbb Q}\cap H^{2,2},\qquad
 G+\tfrac{15}{2}H\ \text{integral},\qquad B(G)=Q(G,G)/2.
$$

Count actual pairs $(s,G)$ in the cohomology bundle, retaining signs
and multiples when allowed. We impose no quotient by automorphisms,
no full-rank condition and no requirement of an elliptic fibration.
The charge bound $T$ varies in the counting problem. The fixed
physical budget on this fourfold is $435/4$.

Here are the conclusions. The unconditional ones use the cited
mathematical results and await independent review.

1. **Every shifted primitive flux has a nonzero invariant projection.**
   The shift is essential. The statement holds even without the Hodge
   condition. We compute the [exact integral splitting and correlated
   cosets](lattice.md) below.
2. At most $O_\varepsilon(T^\varepsilon)$ parameter values carry any
   shifted primitive Hodge flux of charge at most $T$. This includes
   **all mixtures of the two summands**, globally on the open curve.
   It follows from [Urbanik, Theorem 1.10](https://arxiv.org/abs/2512.04491v1)
   after checking a rank-four stabilizer with two simple factors.
3. The [marked counts](counts.md) have different growth. For
   invariant flux alone, the cumulative count has a positive
   square-root main term. For all shifted fluxes the cumulative
   exponent is $1751/2$. The exact-charge count has order
   $T^{1749/2}$ on **every sufficiently large permitted charge**
   $T\in\mathbb Z+3/4$ and vanishes off that progression.
4. **Conditional finiteness.** If the finiteness of optima in
   [Goel, Theorem 1.1(2), v3](https://hexagonmath.org/2612.05291v3)
   holds for the invariant variation, only finitely many parameters
   support a shifted primitive Hodge flux of **any** charge. Under the
   same input the remaining invariant-line question in the
   [Dwork Hodge conjecture reduction](../../DWORK-AUDIT.md) concerns
   only finitely many fibres. This gives no list of those parameters
   or representing surfaces.

**Follow-up.** At charge at most $435/4$, the [cusp and period tests](../f23/charge.md)
exclude $|6s|\ge10^6$ unconditionally. For rational $(6s)^6$,
under the comparison hypotheses, only three smooth parameter
values in that coordinate remain for mixed shifted flux, including
Fermat. The [global invariant bound](../f23/global.md) leaves only
the two signs of $F$ at Fermat for purely invariant solutions over
all complex parameters, independently of the comparison hypotheses.

## 1. A half-integral pairing

Let $D=\mu_6^6/\mu_6$ be the Fermat diagonal group, $J\subset D$
the kernel of the product character, and $A$ the average over $J$.
The group $J$ of order $6^4=1296$ acts on the whole family. Only
the Fermat fibre requires the larger group $D$. Set
$V=AL_{\mathbb Q}$ and $W=(1-A)L_{\mathbb Q}$. The projection $A$
is self-adjoint, flat and preserves Hodge type.

At Fermat put $\zeta=\exp(2\pi i/12)$ and let $P_a$, for
$a\in(\mathbb Z/6)^3$, be the plane defined by the three equations
$x_{2j}=\zeta^{1+2a_j}x_{2j+1}$ for $j=0,1,2$. Define

$$
 Z=\sum_{a\in\{0,2,4\}^3}[P_a],\qquad
 F=Z-\tfrac92 H.
$$

Then $F\perp H$ because $Z$ has degree 27. Replacing the even
indices by the odd indices in one slot replaces $Z$ by $9H-Z$.
Indeed, for each of the nine choices in the other slots the six
planes add to the linear section cut by the two fixed equations.
Multiplying a single coordinate by a primitive sixth root thus
negates $F$. In particular $F$ is $J$-invariant.

For two planes agreeing in $m$ slots, intersection is
$I_m=(1-(-5)^m)/6$, including $I_0=0$. For $m>0$ the clean
intersection is a projective $(m-1)$-space with excess bundle of
virtual class $m\mathcal O(1)-\mathcal O(6)$, giving this number.
Summing over the 27 labels gives

$$
 Q(F,P_a)=\tfrac92(-1)^{a_0+a_1+a_2},\qquad Q(F,F)=243/2.
$$

This recovers the charge $243/4$ of the familiar invariant flux
in [Braun, Fortin, Lopez Garcia and Villaflor Loyola, §5.4](https://arxiv.org/abs/2401.00470v2).

Transport $F$ along any path to $s$. It stays invariant, primitive
and shifted integral because $F+15H/2=Z+3H$. We make **no**
assumption that the transported $F$ is Hodge. All shifted primitive
fluxes form $F+L$. For $x\in L$, $Q(F,x)=Q(Z,x)$ is integral.
Consequently

$$
 Q(AG,F)=Q(G,F)\in 243/2+\mathbb Z,\qquad G\in F+L.
$$

This proves $AG\ne0$ immediately. The argument uses no calculation
of the Smith form. Changing the path changes the representative
by an element of $L\cap V$, leaving the conclusion unchanged.

For Hodge $G$, both projections are Hodge and positive definite on
their real middle parts. The class $1296\,AG$ is integral because
$2F$ is integral and $1296A$ preserves $L$. Thus

$$
 0<Q(1296\,AG,1296\,AG)\le 2\cdot1296^2 B(G). \tag{1}
$$

## 2. The invariant period domain

The variation $V$ has Hodge numbers $(1,1,1,1,1)$. At Fermat the
Jacobian residues have exponents $0,\ldots,4$ in each variable and
$J$-invariance forces all exponents equal. The multiplicities stay
constant by smooth proper base change and the character projectors.
Use the saturated lattice $M=L\cap V$ and twist by two to have weight
zero. The real form has signature $(3,2)$ with the indicated sign.
[Katz, *Another look at the Dwork family*, Theorem 8.6](https://web.math.princeton.edu/~nmk/dworkfam64.pdf#page=29)
gives Zariski closure $\mathrm O_5$ for the monodromy in this
summand, taking $n=d=6$ and all weights one. Its identity component
is $\mathrm{SO}_5$. By the containment of connected monodromy in
the generic derived group, the generic special Mumford–Tate group
is $\mathrm{SO}(V,Q)$. Its adjoint is absolutely simple. We may
pass to a finite étale cover to make monodromy connected in
Zariski closure and in the identity real component. Bounds there
imply the same bounds downstairs.

The graded Lie algebra is $\bigwedge^2 V$ after the twist. The
weights of $V$ are $2,1,0,-1,-2$. Adding distinct weights gives
four negative grades counted with multiplicity, so the complex
domain has dimension four. A nonzero rational Hodge class $v$
spans the unique middle line. Its stabilizer is
$\mathrm{SO}(v^\perp)$, with two negative grades $-3,-1$, each once.
Thus the domain fixing $v$ has dimension two. It is locally the
Hodge condition on $v$, as can also be seen by taking flags on
$v^\perp$. No nonzero vector stays Hodge on an open set, since
the generic group has no invariant vector.

The codimension is two and the base has dimension one. Each such
point is an atypical point and a maximal strict special subvariety.
The point group itself can be much smaller than the stabilizer.
It is the **generic group of the fixing domain** that must be
checked for Urbanik's Definition 1.9.

## 3. The two simple factors and the global count

The complex Lie algebra of $\mathrm{SO}(v^\perp)$ is the sum of
two copies of $\mathfrak{sl}_2$. The grading element projects
nontrivially to both. Indeed the zero grade has dimension two,
whereas a trivial projection would put a three-dimensional ideal
in grade zero. It follows that the Lie ideal generated by the
circle is the entire stabilizer algebra. Hence the real connected
conjugates of the circle generate a Zariski-dense subgroup of
the stabilizer.

For each proper rational algebraic subgroup the flags of this
domain whose circles lie in it form a closed real analytic locus
with empty interior, by analyticity and the preceding generation
argument. There are countably many rational subgroups. The same
conclusion in the usual Hodge-generic sense follows by removing
the proper loci of rational Hodge tensors. Thus the generic
special Mumford–Tate group of this domain is exactly the stabilizer
of the **degree-one** tensor $v$ inside the ambient group.

The point is a component also for the inverse image in the period
quotient. In a relatively compact marking the positive Hodge
metrics are uniformly comparable to one fixed Euclidean metric.
Only finitely many integral labels of the given square can be
Hodge there. Each such label has isolated zeros on the curve,
as proved above. Use an arithmetic group preserving the lattice.
This verifies [Urbanik, Definitions 1.8–1.9 and Theorem 1.10](https://arxiv.org/abs/2512.04491v1).
Counting degrees of points on the curve gives, for $X\ge1$,

$$
 \#\{s:\exists\,0\ne v\in M_s\cap H^{2,2},\ Q(v,v)\le X\}
 \ll_\varepsilon X^\varepsilon. \tag{2}
$$

An alternative derivation is the high-level case of the
[rank paper, §4](../../papers/hodge-rank.tex). Here the
connected monodromy has a single simple factor of level three,
and a curve has no positive-dimensional strict special subvariety.
Combining (1) and (2) proves the mixed parameter bound.

Finally $d(S)-\dim S=4-1=3$ for the generic flag dimension $d$.
At any such point the flag dimension is at most two. The only
strict enlargement on a curve is the whole curve, so every point
in (2), for arbitrary $X$, is an $e$-optimum with $e=d-\dim$.
The invariant variation is geometric, being a direct summand of
primitive cohomology. This proves the stated conditional finiteness.

## 4. Scope

The result addresses Hodge fluxes. Self-duality can also allow
$(4,0)+(0,4)$ components and then (1) does not produce a Hodge
vector. Counting marked classes does not bound the complexity of
a description in a sharp o-minimal structure. A nonzero invariant
part does not bound the rank of a mixed Hessian by the rank of
the invariant part. The conditional assertion leaves the proof
of the external finiteness theorem to independent audit.

* [Exact lattice and shifted glue](lattice.md)
* [Cumulative and exact charge counts](counts.md)
* [Finite arithmetic checks](check.py)
* [Prior character and Hessian computations](../../check_dwork.py)
