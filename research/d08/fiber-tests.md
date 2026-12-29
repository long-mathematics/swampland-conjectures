# Fiber counts · Tests and limits of the argument

[Equidimensional theorem](fibers.md) · [Nonvanishing](nonflat.md) ·
[Sign choices](orientation.md) · [Code](verify_fibers.py) · [Output](fibers_output.txt)

## Three exact examples

The following are predicted by the flat theorem for every positive
integer $m$. They are mathematical invariants in the sense specified
there. The code integrates the Chern classes by adjunction on
products of projective spaces and checks the signs of the perverse
polynomial. It does not construct the sheaf spaces by computer.

| Threefold and projection | $e(X)$ | Base | $(n_{0,mF},n_{1,mF})$ |
|---|---:|---|---|
| General bicubic in $\mathbb P^2\times\mathbb P^2$ | $-162$ | $\mathbb P^2$ | $(162,3)$ |
| General tetraquadric, projection to two factors | $-128$ | $\mathbb P^1\times\mathbb P^1$ | $(128,4)$ |
| Enriques quotient of K3 times an elliptic curve | $0$ | Enriques surface | $(0,12)$ |

In the first two rows a whole surface fiber requires simultaneous
vanishing of respectively ten or nine coefficients. At a given
base point they are independent conditions on the defining section.
The incidence varieties therefore do not dominate parameter space.
The general members are smooth by Bertini and the remaining
curve fibers are connected. One may see the latter by the restriction
sequence on $\mathbb P^2$ or $\mathbb P^1\times\mathbb P^1$.

In the last row use
[the quotient in the earlier proof](../../papers/brane-distance.tex)
by a free Enriques involution on K3 paired with inversion on the
elliptic curve. The projection is smooth with connected fibers. The
base has Euler characteristic $24/2$ and the total Euler characteristic
is zero. Even though the genus-zero index vanishes, the genus-one
index detects every full fiber multiple. This is one reason for
tracking the perverse grading.

## A surface fiber in a genus-one fibration

Take [the general resolved triple point on the bicubic](../d14/probes.md).
Project to the first plane, with $b$ the first coordinate of the
blown-up point. The exceptional intersection is a smooth cubic
surface over $b$. Indeed every degree-three tangent form occurs
by homogenizing in the two factors, so the tangent cone is general.
For any fixed base point outside $b$, the full ten coefficients of
a plane cubic are available. Multiply any cubic in the second
factor by the cube of a linear form vanishing at $b$ but not the
specified base point. As above there are no other surface fibers
for a general choice. Connectedness of all fibers follows from
connected general fiber and Stein factorization over a normal base.

Here $U=\mathbb P^2\setminus\{b\}$ has trivial mod-two first
cohomology, for example by the support sequence at a point. Thus
all positive multiples satisfy the three bounds $(1,2,1)$ in
degrees $-1,0,1$ for the indicated orientations. The flat calculation
is **not** used at $b$. Simplicity still forces a sheaf to lie over
one point of the base, but this need not make it a sheaf on an
arithmetic-genus-one curve over $b$.

## Attempts to break the proof

* Nonreduced fibers could carry extra sections. Cohomology and
  base change in Step 1 of the fiber proof supplies the needed
  $h^0=1$ even there. Purity of the structure sheaf follows from
  the local complete intersection condition. If either input is
  removed the argument for proper ideals need not apply.
* A set-theoretic identification with $X$ would say too little
  about vanishing cycles. The scalar action on families, the
  relative extension in Step 3 and the relative scheme theorem
  address nonreduced test schemes as well as points.
* An orientation chosen independently on an open part need not
  extend. The sign proof starts on the entire moduli space. In
  particular the naive K-class of a line minus one can
  retain a second Chern class under additive doubling. In a cyclic
  cohomology summand of order four the abstract value $a^2=2$
  would persist in $c_2$ of the double. The script checks 320
  admissible cyclic inputs through order 256, including 64 where
  the Whitney term matters. These are algebraic tests, with no
  claim that all are realized by threefolds.
* A constant local system on the open space need not contribute
  its full cohomology to an arbitrary extension. Only the image of
  compactly supported cohomology in ordinary cohomology is used.
  Further components and differential cancellations in global
  cohomology have not been ruled out beyond these lower bounds.
* A general sign system might have no sections on an elliptic
  fiber. We make no statement for an unrestricted orientation
  in the nonflat result. We do not deduce physical particles from
  the existence of stable sheaves alone.
