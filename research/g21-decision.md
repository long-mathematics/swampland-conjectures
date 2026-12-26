# Deciding period reality under an absolute endomorphism hypothesis

This note concerns one threefold at a time. It gives an algorithm in the mathematical sense, with no practical runtime claim. The numerical examples in the [checks](check_g21_extensions.py) exercise the finite arithmetic steps. They do not implement general-purpose triangulation or point counting.

## Statement

Let $X$ be a smooth rigid projective Calabi–Yau threefold given over an embedded number field, with $K_X$ trivial and $h^{1,0}=h^{2,0}=h^{2,1}=0$. Write $V=H^3_B(X,\mathbb Z)/\mathrm{tors}$ and use the [comparison conventions and field test](g21-arithmetic.md). Assume the absolute Hodge endomorphisms of $V_{\mathbb Q}$ contain a nonscalar element.

**Theorem.** There is a terminating test for whether the integral period invariant is real on this class. In fact one can determine the exact quadratic equation of an integral period ratio. No absolute Hodge conjecture is assumed. In particular the test terminates for every such $X$ dominated by a product of curves or an abelian variety, by the splitting and absoluteness argument in the [arithmetic note](g21-arithmetic.md). The domination need not be supplied as part of the input. This is a promise about the input class, not an algorithm to recognize the class.

On arbitrary rigid inputs nonreality admits an unconditional terminating search whenever it holds. Reality admits a terminating search if it is witnessed by a rational algebraic correspondence inducing an integral isomorphism. Together these give a decision algorithm for arbitrary rigid inputs **conditional** on the rational Hodge conjecture in codimension three on $\bar X\times X$. None of the decision statements forces the same answer on all inputs.

## 1. Two good reductions bound the integral order

The absolute endomorphisms form the entire imaginary quadratic Hodge endomorphism field $E$, by the dimension bound in the arithmetic note. Let $\mathcal O=E\cap\operatorname{End}_{\mathbb Z}(V)$, with discriminant $D<0$. Its opposite ring acts on the dual lattice by transposition and is the full endomorphism ring there, since transposition is reversible over $\mathbb Z$. Thus $D$ is also the discriminant of the period multiplier ring, independently of the choice of complex embedding.

For a good finite place $w$ of residue characteristic $p$ write
$$
 P_w(x)=x^2-a_w x+Q_w^3,\qquad
 \Delta_w=a_w^2-4Q_w^3,\qquad Q_w=\#k(w).
$$
If $a_w\Delta_w\ne0$, then
$$
 \Delta_w/D\in(\mathbb Q^\times)^2,\qquad
 v_\ell(D)\le v_\ell(\Delta_w)\quad(\ell\ne p).
$$
Indeed $E$ is stable under the realization-wise Galois action on absolute tensors. A nonzero trace forces Frobenius to centralize $E$ since an element inducing its nontrivial automorphism exchanges the eigenlines. For each $\ell\ne p$ the centralizer in the rational matrix algebra is $E\otimes\mathbb Q_\ell$ by the rank-one module property. Its intersection with the integral matrices is $\mathcal O\otimes\mathbb Z_\ell$ by saturation, or by taking the kernel of integral linear equations for the rational subspace and using flatness. Thus Frobenius generates a rank-two suborder of the latter. In the basis identity and Frobenius its discriminant is $\Delta_w$, so the quotient by $D$ is the square of the local index up to the choice of generator of the index ideal, in particular a square in $\mathbb Z_\ell$. A rational nonsquare cannot be a local square away from just one prime, by Chebotarev. This proves both assertions. We draw no integrality conclusion at $p$ from this one place.

Two good places of **distinct residue characteristics** with $a_w\Delta_w\ne0$ always exist. Take rational primes splitting completely in the normal closure over $\mathbb Q$ of the extension cut out by the action on free $3$-adic cohomology modulo $3$, excluding $3$ and bad reduction. At a place over such a prime $p$, $a_w\equiv2\bmod 3$ and $4p^3$ cannot be a square. Chebotarev gives infinitely many such primes. One need not compute the extension. Enumerate degree-one good places and stop upon finding two with the required nonvanishing. Smooth projective models exist after removing finitely many primes and good reductions of the defining model can be checked by elimination. Point counts over finite extensions suffice to compute the polynomials. Indeed the zeta function is rational with numerator and denominator degrees bounded by the total Betti number $B$ and reciprocal roots separated by weight. The coefficients through degree $2B$ suffice by cross multiplication. See [Poonen–Testa–van Luijk, Propositions 7.8, 8.1 and 8.2](https://arxiv.org/pdf/1210.3720), and the Weil conjectures.

In particular $|D|$ divides $|\Delta_1\Delta_2|$. Retain only negative discriminants satisfying both square and local divisibility tests. If the two fields disagree, the absolute endomorphism hypothesis has failed. If every primitive positive reduced binary form of the remaining discriminants satisfies $B'=0$, $|B'|=A$ or $A=C$ for its coefficients $(A,B',C)$, the answer is already affirmative. Otherwise it is essential to determine the class, not merely the order.

## 2. Recovering the period ratio

Choose an integral basis of free third homology and a nonzero algebraic volume form. The latter can be found by solving for a global section, or by enumerating rational expressions on affine charts and checking regularity and agreement. Divide the second period by the first and, if necessary, change its sign to get $\tau=x+iy$ with $y>0$. This terminates by independence over $\mathbb R$. For the primitive integral equation
$$
 A\tau^2+B'\tau+C=0,\qquad A>0,
$$
the multiplier ring of $\mathbb Z+\mathbb Z\tau$ has basis $1,A\tau$. Indeed multiplication by $r+s\tau$ for integers $r,s$ is integral exactly when $A\mid sB'$ and $A\mid sC$, equivalent to $A\mid s$. Hence $D=(B')^2-4AC$. From any certified bounds $y>y_0>0$ and $|x|<x_0$ one obtains
$$
 A<\sqrt{|D|}/(2y_0),\qquad |B'|<2Ax_0,\qquad C=((B')^2-D)/(4A).
$$
Thus even the **unreduced** ratio belongs to a finite explicit list. Keep refining certified enclosures until only one distinct upper-half-plane root remains. This terminates by separation. Then use exact quadratic arithmetic to test for an antilinear lattice automorphism as below. No equality is inferred just from numerical proximity.

Here are details ensuring that the approximations are effective.

* Regard $X(\mathbb C)$ as a compact real semialgebraic set over the real algebraic numbers, for instance via rank-one orthogonal projectors in projective coordinates. By [Ohmoto–Shiota, Theorem 1.1](https://arxiv.org/pdf/1505.03970) there is a finite semialgebraic triangulation with $C^1$ realization. Enumerate finite complexes and graph formulas, using real closed field quantifier elimination. Require a continuous bijection onto $X$ and, on each closed simplex, derivatives in its affine span continuous up to the boundary. These requirements, including existence of continuous extensions of the interior derivatives, are first order by the epsilon-delta definitions. Existence of real parameters for a given graph formula transfers to real algebraic parameters, which can be found by search. Compactness gives a homeomorphism. Integer boundary matrices give the free homology basis.
* The form has semialgebraic real and imaginary parts over the real algebraic numbers in each chart. Its pullback to a closed three-simplex has continuous semialgebraic coefficients. Subdivide with rational mesh tending to zero in standard simplex coordinates. Quantifier elimination gives rational upper and lower bounds of arbitrarily small slack for extrema on the pieces. The integral enclosures converge by uniform continuity. This computes periods on actual integral cycles by addition. A degenerating differential on a face creates no denominator since forms are pulled back. All projective charts agree on overlaps.

## 3. Two searches without the endomorphism hypothesis

In the basis $1,\tau$, let $G$ be the real Euclidean Gram matrix. A lattice-preserving antilinear map has modulus-one coefficient by area. Equivalently there is an integral matrix $R$ with
$$
 \det R=-1,\qquad R^t G R=G,
$$
since every orientation-reversing orthogonal map of the plane is antilinear. Enclose the trace from above by $T$ and the determinant from below by $d>0$. The smallest eigenvalue is at least $d/T$, so each column has squared norm at most $T^2/d$. The candidate list is finite. In §2 one can test the equations exactly. In general, refine enclosures until one entry of the difference excludes zero for each candidate. This stops precisely in the nonreal case.

In parallel enumerate algebraic subsets of $\bar X\times X$ of complex dimension at most three over $\overline{\mathbb Q}$. For each compute its rational sixth homology and push a basis into the product. These groups are spanned by fundamental classes of three-dimensional components, since their singular loci and mutual intersections have real dimension at most four, by the exact sequence for Borel–Moore homology and the top homology of oriented connected smooth strata. Thus enumerating rational combinations yields precisely the required algebraic span. Use semialgebraic triangulation, integer boundary matrices and simplicial approximation to compute the maps. In the last step one may search subdivisions and test open-star containment by real quantifier elimination. Evaluate products of pullbacks from the factors on the pushed classes, then use the perfect pairing to recover the action on free third cohomology. Accept if the action is integral of determinant $\pm1$.

Complex algebraic witnesses may be taken over $\overline{\mathbb Q}$ by specializing in a connected family on a Hilbert scheme, since the class of a flat family in the fixed smooth projective ambient variety is locally constant. The rational Hodge tensor required is the one corresponding to the integral isomorphism by Poincaré duality. The conditional argument needs no integral Hodge conjecture.

These arguments give no useful bound on the running time of either search. Even a decision algorithm for each input would require further geometry to settle a universal assertion.

## 4. Field of definition without a CM elliptic comparison

Let $K$ be **any** number field of definition of $X$, retain the absolute endomorphism hypothesis, and write $A=\operatorname{Pic}(\mathcal O)$ for the invertible ideal class group. Let $H_{\mathcal O}/E$ be the ring class field, with group $A$ via [Artin reciprocity, Voight, Proposition 2.1](https://jvoight.github.io/articles/quadforms-mcom-fixed-errata-071918.pdf). Then
$$
 H_{\mathcal O}^{A[3]}\subseteq KE,
 \qquad |A/A[3]|\mid [KE:E].
$$
This recovers the field-degree restriction for this rigid case without assuming a specified absolute isomorphism to the cube of an elliptic motive. It does not give the whole [transport law for conjugate ideal classes](../CUBE-LAW.md).

Indeed $G_{KE}$ fixes the endomorphisms. On the de Rham top line, defined over $K$, evaluation is a faithful embedding of the field into $\overline{\mathbb Q}$ with image $E$ by comparison. The evaluation is Galois equivariant for simultaneous absolute tensors. At a good degree-one place of $KE$ outside finitely many exceptions, the rational prime $p$ therefore splits in $E$ and Frobenius centralizes $E$ even without any trace assumption. Its discriminant is nonzero since $4p^3$ is nonsquare. The same local calculation as in §1 shows that its two roots belong to $E$. They are algebraic integers and belong locally to $\mathcal O$ away from $p$, since either embedding of the local quadratic algebra preserves the order. At $p$ exclude the conductor primes, so the order is maximal. Hence each root lies in $\mathcal O$.

A root has norm $p^3$, so its principal ideal factors as $\mathfrak p^i\overline{\mathfrak p}^{3-i}$ for $0\le i\le3$, with $\mathfrak p$ above $p$. Unique factorization here concerns ideals away from the conductor. Thus $[\mathfrak p]^{2i-3}=1$ and $[\mathfrak p]^3=1$. By Chebotarev every element of $\operatorname{Gal}(H_{\mathcal O}KE/KE)$ occurs at a degree-one place outside the exceptions, since higher residue degrees have density zero. The restricted Frobenius is the Frobenius at the underlying prime of $E$ since the relative residue degree is one. Consequently the image in $A$ lies in $A[3]$, proving the inclusion and the divisibility. For a classical antecedent with rational Hecke coefficients and maximal orders see [Schütt, Proposition 3.1](https://arxiv.org/pdf/math/0511228), following Serre.

[Audit and priorities](g21-extension.md)
