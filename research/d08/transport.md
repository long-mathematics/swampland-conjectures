# D03 and D07 · The same integral levels through different models

30 December 2026. Research draft. Independent review pending.

[Rates on the marked lift](quotient.md) · [Genus-one counts](nonflat.md)
· [Surface fibers](surfaces.md)

We strengthen the common-spacing observation in the
[nonflat note](nonflat.md). The genus-one fibrations selected by
a fixed marked numerical ray agree generically. Thus the full
fiber, including its integral homology class, can be used on every
adapted model. At the level of oriented cohomology a common
two-dimensional subspace can be identified explicitly.

## 1. The generic curves coincide

Let $X_1,X_2$ be smooth projective complex threefolds related by
a specified birational map that is an isomorphism in codimension
one. Let $f_i:X_i\to B_i$ be surjections with connected fibers to
normal projective surfaces. Suppose the two general fiber classes
give the same ray in the dual of the marked numerical divisor
space. All maps are compared in the same function field of the
threefold.

Choose a very ample divisor $A_2$ on $B_2$. The strict transform
of $f_2^*A_2$ has degree zero on the generic fiber of $f_1$ by
the ray condition. Each nonzero section restricts to a nonzero
section there. Indeed the generic point of the threefold is on
the generic fiber. On the smooth proper geometrically connected
generic curve a degree-zero line bundle with a nonzero section
is trivial and its space of sections has dimension one over the
base field. Ratios of the transformed sections thus belong to
$\mathbb C(B_1)$. These ratios include generators of
$\mathbb C(B_2)$ by very ampleness. We have used here the
correspondence of sections under strict transform on normal
varieties isomorphic in codimension one, which follows by checking
regularity at divisorial valuations on the models. Interchanging
one and two gives
$$
 \mathbb C(B_1)=\mathbb C(B_2)
 \quad\text{inside }\mathbb C(X_1)=\mathbb C(X_2).
$$

The generic fibers are isomorphic over this common field since
they are smooth projective birational curves. After restricting
to smaller dense opens on the bases the two families are
isomorphic by the given birational map. For example first identify
base opens, then remove the images of the complements of the
isomorphism loci, which have dimension at most one on each
threefold. The maps to the common open agree wherever defined,
since they agree on rational functions. Equivalently spread out
the generic isomorphism and its inverse.

## 2. Homology, without removing torsion

If $Z$ is a closed algebraic subset of complex dimension at most
one in a smooth projective complex threefold $X$, the map
$$
 H_2(X\setminus Z,\mathbb Z)\ \longrightarrow\ H_2(X,\mathbb Z)
$$
is an isomorphism. By duality the relative groups in degrees
two and three identify with $H^4(Z,\mathbb Z)$ and
$H^3(Z,\mathbb Z)$ respectively, both zero. Thus the small
birational map gives a canonical identification in degree two.
These identifications compose. Restrict to the common open where
a finite sequence of small maps and their inverses are all
isomorphisms. Its complement still has codimension at least two,
as one can see at every prime divisor. Divisor pairings agree
on this identification by restriction.

Take a smooth fiber in the common isomorphism locus of Step 1.
Its integral class is therefore the same on both models.
In particular if its numerical class is $k q$ with $q$ primitive,
the positive integer $k$ is independent of the model. These
comparisons are pairwise and compatible on finite subfamilies.
They do not require a single Zariski open working for infinitely
many models.

## 3. A fixed part of the cohomology

Now assume the threefold hypotheses of [the nonvanishing
theorem](nonflat.md). Fix even $m>0$. On each model use the
orientation selected there and fix a trivialization of the sign
on the smooth open of the moduli identified with an open of the
threefold. On the common generic fibrations the stable sheaves
agree by the intrinsic extensions in [the fiber proof](fibers.md).
In particular the open identifications of moduli are compatible
with the generic isomorphisms. Fixing trivializations removes a
constant sign ambiguity. Such trivializations are choices.

For a common open $V$ above a dense subset of the base, the
comparison from compact supports factors as
$$
 H^3_c(V,\mathbb C)
   \to \mathbb H^0(M_{i,m},\phi_{i,m})_{\mathbb C}
   \to H^3(V,\mathbb C).
$$
In fact two classes in the left group can be selected compatibly
for all such shrinks. Let $E_i=X_i\setminus V$. In the sequence
$$
 H^2(E_i)\to H^3_c(V)\to H^3(X_i)\to H^3(E_i)
$$
the outer groups have zero $F^3$ for the Hodge filtration, since
$\dim E_i\le2$. Apply strictness to the mixed Hodge structures
of the pair, using $H^3_c(V)=H^3(X_i,E_i)$. See
[Deligne, Hodge III, (8.2.4) and (8.3.9)](https://www.numdam.org/item/PMIHES_1974__44__5_0.pdf#page=34).
Thus the map
$$
 F^3 H_c^3(V)\ \longrightarrow\ H^{3,0}(X_i)
$$
is an isomorphism. The holomorphic volume form and its conjugate
have unique lifts in $F^3$ and $\bar F^3$ respectively. As in
[the nonvanishing proof](nonflat.md) the restrictions of the
two classes to $H^3(V)$ are independent by the nonzero integral
of $\Omega\wedge\bar\Omega$.

These lifts agree on the common open for the two models. Indeed
the top forms correspond by smallness. Their restrictions have
the same class in $H^3(V)$, and $F^3 H^3_c(V)$ injects there by
the pairing just used. Likewise extension by zero from a smaller
open takes its lifts to the previous ones by functoriality of the
cohomology of pairs and uniqueness. It follows that the two
images in the middle group above span a plane independent of the
chosen shrink. With the sign trivializations fixed, this identifies
a common plane in the actual hypercohomologies, compatibly with
composition, without putting a Hodge structure on those entire
groups. No identification of their complements is asserted.

## 4. The combined statement and its boundary

In [the quotient theorem](quotient.md) assume the indicated
finite effective nef cover, for instance under the named cone
hypotheses. Take a unit-speed ray minimizing between any two
points on a tail. On the marked lift there is a single integral
curve charge $Q$ such that on an adapted smooth model at each
sufficiently late point **all** $nQ$, $n\ge1$, have nonzero
oriented vanishing-cycle cohomology of the stable sheaf spaces
with $\chi=1$. Moreover
$$
 -(\log (nQt))'\ge1/\sqrt3,\qquad
 nQt=n C e^{-\beta s}(1+O(e^{-cs})),\quad C,c>0.
$$

* For $\beta>1/\sqrt3$ use twice the common integral genus-one
  fiber from Steps 1–2 with the [nonflat theorem](nonflat.md).
* For $\beta=1/\sqrt3$ the remaining ray stays nef on one
  adapted model by rigidity. Use the class of the very ample
  section on the surface fiber in [the surface theorem](surfaces.md),
  multiplied by eight in the abelian case. Its mass law is exact.

This gives a resolution **in the model that defines the available
tower charges by these nonzero oriented groups and the mass by
the numerical central charge**. It gives the corresponding
five-dimensional particle bound conditional on this spectral
identification and persistence of the physical tower, including
at internal walls. It does not give a universal resolution of
D03, D07 or D08. In particular $\chi=1$ in the sheaf theory,
the choice of orientation, the one-particle interpretation,
and transport of physical states are distinct issues. At a wall
we used an ample polarization on an adapted model to define the
sheaves, even if the point of the trajectory itself is only nef.
