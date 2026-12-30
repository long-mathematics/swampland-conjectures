# Birational families with sign coefficients

30 December 2026. Comparison used for [abelian surfaces](abelian.md).
Independent audit pending.

**Lemma.** Let $g_i:W_i\to U$ be smooth projective families with
geometrically connected fibers over a smooth connected complex
algebraic curve. Suppose their generic fibers have trivial
canonical bundle and are birational over the function field.
Let $\ell_i$ be sign local systems which agree on corresponding
dense opens via the birational map. Then, on a nonempty open
of $U$ and in every degree, the rational local systems
$R^j g_{1*}\ell_1$ and $R^j g_{2*}\ell_2$ become isomorphic over
$\mathbb C$.

For the [surface argument](surfaces.md) this is enough because
extension of scalars preserves the rank of the comparison between
compactly supported and ordinary cohomology. Agreement of Betti
numbers of individual fibers would not alone suffice.

## Proof

Take the finite étale double covers corresponding to the two signs
by Riemann existence. Over the common open they agree, so the covers
are likewise birational, with canonical bundles of the generic fibers
still trivial. They can be disconnected. One may treat a disjoint
union componentwise, or simply use the same open comparison on
the whole double cover. In each fiber cohomology splits into the
ordinary and sign parts by trace along the finite étale map. It
suffices to compare traces of monodromy on the original families
and then on the covers.

We give details of the relative argument. The counting method
is that of [Batyrev, v2, §3](https://arxiv.org/pdf/alg-geom/9710020v2)
and [Ito, v2, §§3–4](https://arxiv.org/pdf/math/0209269v2).
Only comparison of traces is needed, before any Hodge–Tate step.

1. On the generic fiber choose corresponding nowhere vanishing
   top forms. Indeed a regular top form is birationally invariant
   between smooth proper varieties in characteristic zero. Its
   pullback on a common smooth resolution extends across exceptional
   divisors, and conversely regularity descends by regularity at
   codimension one. A nonzero top form on a geometrically connected
   smooth projective variety with trivial canonical bundle has no
   zeros. On the covers take the pullbacks of these forms. Shrink
   the base so they generate the relative canonical bundles and
   agree over the common open. Geometric triviality on the generic
   fiber already suffices by base change for global sections.
2. Spread out these data to a smooth integral affine scheme $T$
   of finite type over a localization of $\mathbb Z$ in which
   $2$ and a chosen auxiliary prime $l$ are invertible. More
   explicitly choose a finitely generated coefficient ring for the
   complex curve, families, generators, covers and open
   isomorphisms. Take the total model of the base curve over that
   ring, then a nonempty affine open and localize as needed.
   Smoothness over an open of $\operatorname{Spec}\mathbb Z$
   follows after shrinking by generic smoothness since the
   generic point has characteristic zero. We keep the families
   smooth projective over $T$ and the common opens dense on every
   geometric fiber by removing the locus where a complement has
   full fiber dimension. The resulting complex curve after the
   chosen specialization of the coefficient ring contains a
   nonempty open of the original curve. Here the chosen embedding
   of the coefficient domain into $\mathbb C$ lies over its
   generic point.
3. For each closed point $t$ of $T$, lift it to the Witt ring
   of its residue field by smoothness. Base change the two
   families to that discrete valuation ring. The relative
   generators give equal integrals on the points over the
   fraction field. Indeed the common open identifies them,
   the omitted lower-dimensional sets have measure zero, and
   properness identifies field points with integral points.
   The integral of a generator is the number of points in the
   special fiber divided by the residue-field size to the power
   of the relative dimension, by
   [Ito, Proposition 3.1](https://arxiv.org/pdf/math/0209269v2#page=5).
   The same argument applies after every finite unramified
   extension and to the two double covers.
4. Thus the respective zeta functions agree at every $t$. The
   trace formula and purity for smooth proper varieties over
   finite fields separate the characteristic polynomials degree
   by degree, as in Ito, Proposition 4.1. By smooth proper base
   change these are Frobenius polynomials on lisse $l$-adic
   direct images on $T$. Density of the closed-point Frobenius
   conjugacy classes implies equality of trace functions on
   $\pi_1^{\rm et}(T)$. This uses the finite-type-over-$\mathbb Z$
   form of Chebotarev, for instance [Serre, §9, as stated in
   Abdurrahman and Venkatesh, §2.8](https://www.math.ias.edu/~akshay/research/RT.pdf#page=18).
   The number-field-only statement would not apply directly to
   the entire model of the curve.
5. Pull back to the complex curve and use the comparison of
   smooth proper étale and singular direct images. On topological
   loops we have equality of traces after extension to $\mathbb Q_l$,
   hence as rational numbers. Subtracting the original traces
   from the double-cover traces gives equality for the sign
   systems. By Deligne semisimplicity, recalled in
   [de Cataldo and Migliorini, v2, Theorem 3.1.4](https://arxiv.org/pdf/math/0306030v2),
   the smooth projective direct images are semisimple. So are
   the sign parts as direct summands. Equality of characters now
   gives the claimed isomorphisms by the characteristic-zero
   character criterion.

The argument need not construct a canonical comparison, preserve
a particular class under a flop, or identify Hodge filtrations.
For the application we transfer the existence of a direct summand
as a complex local system.
