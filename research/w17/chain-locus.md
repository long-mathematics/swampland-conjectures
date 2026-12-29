# A proper algebraic exceptional set for the chain calculation

**29 December 2026. Conditional on the recent Hodge and period inputs below.** The density-one arithmetic result for [all lines of a quintic](quintic-ends.md) and [the sixteen exceptional spheres](conifold-ends.md) can be strengthened. Use the indicated rational affine charts of the two systems. In either case there is a **nonzero rational polynomial** $F(a,b)$ in the real and imaginary coefficient lists such that at every smooth parameter $a+ib$ on the specified open with $a,b$ real algebraic and $F(a,b)\ne0$ the following hold.

* All $2b_3$ unnormalized volume periods and their conjugates are algebraically independent over $\overline{\mathbb Q}$.
* All $m b_3$ harmonic readings from an integral basis of the boundary differences are jointly algebraically independent over the field of the absolute comparison matrices of both varieties and the Tate period.

Here $b_3=204,m=2874$ for the lines and $b_3=174,m=15$ for the exceptional spheres. The polynomial is not calculated. This conclusion covers arbitrary algebraic degrees with no height condition. It still allows all points of certain special loci to be exceptions. A separate single-family assertion below is useful [on the real locus](real-conifold.md), where independence of periods from conjugates fails.

## 1. Variations and inputs

Let $S$ be either smooth coefficient open, using the full spaces of dimension 125 and 104. For the first require the $2875$ lines to be reduced and mutually disjoint. For the second require the transverse plane intersection at the sixteen points. On a component of a finite étale cover order all the curves. Take $V=H_3(X,\mathbb Q)(-1)$ and the relative sequence (1) of [the pointwise result](chain-relations.md#1-paired-mixed-hodge-structures). Mark a basis of the now constant $D$. We use $h=b_3/2$. This mixed variation, with the torsion-free integral lattice, is admissible and graded polarizable after shrinking if needed. Equivalently use localization for the complement of the smooth disjoint supports and the extensions from the $m$ algebraic differences, as in [Goel, mixed Zilber–Pink v4, §8.1](https://zenodo.org/records/25679703/files/mixed_hodge_zilber_pink_conjecture_v4.pdf#page=19). The compact-support sequence dualizes to the complement description by duality on the smooth open threefold. Any required shrinking may be included in the exceptional set.

We impose the following conditional inputs, keeping their roles distinct.

* For the **pure** system and its two independent copies over the product base use [Goel, Hexagon 2612.05291v3, Theorem 1.1(1)](https://hexagonmath.org/pdf/2612.05291v3#page=3), algebraicity of the entire strict Hodge locus in level at least three. This is the version that includes zero-dimensional period images.
* For the **mixed** system in one family use [Goel, Zenodo 25679703, v4, §1.1 and Theorem 6.3](https://zenodo.org/records/25679703/files/mixed_hodge_zilber_pink_conjecture_v4.pdf#page=14). In its notation $d$ is dimension of the generic Mumford–Tate orbit on the flag, $r$ the period-image dimension, and $\delta=d-r$. In particular the loci with a strict drop in $\delta$ are contained in a finite union of proper closed subvarieties. For a point with $\delta(x)<\delta(S)$ use the maximal enlargement argument in that proof.
* Use [Goel, Hexagon 2612.04102v2, Theorem A](https://hexagonmath.org/pdf/2612.04102v2#page=3) at 2 over finitely generated fields to descend the exceptional sets. At number field points use the [mixed orbit input](chain-relations.md#3-exact-orbit-calculation), including the OpenAI period theorem. The latter step can use the stated conditional comparison results of Zhang–Yang with their hypotheses.

None of these new preprints has been independently certified here. The geometric construction of the translation monodromy uses the [fixed-curve pencils](quintic-ends.md#2-a-pencil-with-two-fixed-lines), inspired by [Barez](https://hexagonmath.org/pdf/2612.07067v1#page=3). We do not assume that the Abel–Jacobi points vanish.

## 2. Generic group and dimensions

By [the line monodromy](quintic-ends.md#3-full-translation-group) or [the fixed-fiber pencil](conifold-ends.md#2-the-fixed-fiber-pencil), the connected algebraic monodromy contains the whole translation group $\operatorname{Hom}(D,V)$ and projects onto $\operatorname{Sp}(V)$. The ordering cover does not change this connected group. By [André, Theorem 1](https://www.numdam.org/article/CM_1992__82_1_1_0.pdf#page=11) it lies in the generic Mumford–Tate group. The alternating form and the Tate line bound the pure group from above by the similitude group, and the weights supply the connected multipliers. Thus the generic pure group is $\operatorname{GSp}(V)$ and the generic translations are $V^m$. On the product of two coefficient opens the two symplectic factors are independent, with common Tate multiplier. Each real adjoint factor has level at least three. Indeed in $\mathfrak{sp}(V)$ the symmetric square description with the polarization twist gives a type $(3,-3)$ direction from the square of the highest Hodge line. The pure input therefore applies both on a single base and on the product. For the pure statement the twist can also be dropped without changing the adjoint group.

For the mixed system on a single marked base the dimensions satisfy
$$
     d(S)=d_{\rm pure}+mh,\qquad d_{\rm pure}=\frac{h(h+1)}{2}+h-1,
                        \qquad r(S)\le h-1 .                         \tag{1}
$$
The pure flag is a Lagrangian $h$-plane and a line in it. The translation contribution is the dimension of $V_\mathbb C^m/F^0 V_\mathbb C^m$, as translating a lift of a unit by a vector in $F^0$ exactly preserves its filtered lift modulo $F^0 V$. The last inequality is important. Using the full coefficient dimension instead would lose the estimate.
For the ordinary quintic the $\operatorname{PGL}_5$ orbits have dimension 24 and are isotrivial as pairs, including locally on the marking cover. For the resolution use the stabilizer of the plane in $\operatorname{PGL}_5$, of dimension $24-6=18$. It acts on the blowup preserving the anticanonical system and transports the set of exceptional curves. In either case the stabilizer of a smooth fiber in this action has dimension zero. Indeed $H^0(T_X)=H^{2,0}(X)=0$ by the volume form and weak Lefschetz. A projective transformation acting trivially on the fiber is trivial since its image in $\mathbb P^4$ is irreducible and spans. Thus (1) follows from
$$
                  125-24=101<102,\qquad 104-18=86<87.
$$
Equivalently the marked periods are locally constant along the connected orbit directions, since the actions provide a family of pair isomorphisms.

## 3. Loss of even one independent translation

First remove the proper pure Hodge locus in a single family. At a remaining point $x$, the translation subspace of $V^m$ is a subrepresentation for the full symplectic group (acting through the pure quotient). Since $V$ is absolutely irreducible, this subspace is $V\otimes D_1$ for a subspace $D_1\subseteq D^\vee$. A proper translation subspace loses at least one copy of $V$. The flag orbit at $x$ then satisfies
$$
 d(x)\le d_{\rm pure}+(m-1)h=d(S)-h
                     <d(S)-r(S)=\delta(S).
$$
To see the upper bound, the projection of the mixed Lie algebra onto the pure one is surjective and strict for the Hodge filtration. Orbit tangent dimension is dimension modulo $F^0$ of the Lie algebra. The translation kernel has weight $-1$, hence contributes half its dimension. See also [the extension calculation in §8.1, p. 20](https://zenodo.org/records/25679703/files/mixed_hodge_zilber_pink_conjecture_v4.pdf#page=20). Since $\delta(x)=d(x)$, the mixed input applies. Pushing the resulting finite exceptional union down the finite cover and including any deleted locus gives a proper closed subset in the coefficient space.

In particular off a proper algebraic subset of the **single** coefficient space the pure group is full and the unipotent translations are all of $V^m$. This assertion about Mumford–Tate groups applies to complex points. It implies that no nonzero rational boundary combination splits in mixed Hodge structures. It does not yet assert arithmetic independence of real period coordinates.

On $S\times S$ remove both pullbacks of the last exceptional set and the exceptional locus of the joint pure system. There the joint translations are all of
$$
                        V_1^m\oplus V_2^m .
$$
Indeed the joint kernel on pure pieces surjects onto each single kernel. Its projection is normal in the single group by surjectivity of the joint group on the single datum, and killing that projection leaves a quotient of the joint reductive pure group. The whole single unipotent radical must therefore be in the projection. The two simple symplectic factors of the joint pure system act independently, so there are no common irreducible subrepresentations between the two displayed halves. This proves the assertion. It avoids having to compare a single loss of $h$ directly with the larger period dimension of the product.

## 4. Descent and specialization

For the single system and the joint pure system we may take the exceptional sets over $\mathbb Q$ in the indicated rational charts. Indeed consider the set of points with smaller Mumford–Tate dimension than the displayed maximal dimension. This is contained in a proper closed subset by the preceding proof. The dimension is invariant under $\operatorname{Aut}(\mathbb C/\mathbb Q)$ by the stated mixed dyadic comparison. Each point and the relevant pair are defined over a finitely generated field in $\mathbb C$. Transport by a field automorphism gives the isomorphic Galois representation after the corresponding change of field, preserving the connected algebraic image dimension. For a finite marking one can enlarge the field and permute the labels without changing this dimension. The entire disjoint union of the curves is defined before marking. Hence the Zariski closure of the dimension-drop set is invariant as well, and descends to $\mathbb Q$, for instance by considering the spaces of equations in each bounded degree in row-reduced form. The same argument applies if one first keeps the original coefficient open and takes the closure of all failures there, since any required shrinking affects only a proper locus.

Choose a nonzero rational polynomial vanishing on the resulting proper exceptional union in the product chart. Substitute the two coefficient lists $a+ib$ and $a-ib$ and multiply by the coefficient conjugate of the resulting polynomial. This gives a nonzero rational polynomial $F$ because the complex change of variables is invertible. At a real algebraic $(a,b)$ off its zero set the conjugate pair therefore has the full product translation space. Equation (6) of [the pointwise calculation](chain-relations.md#3-exact-orbit-calculation) gives the $m b_3$ assertion. The two symplectic groups move the unnormalized volume period vectors independently by the [paired-period argument](quintic-periods.md#3-moving-the-periods-independently), proving the other assertion.

In particular for a rational affine line in $(a,b)$ not contained in this exceptional hypersurface there are only finitely many exceptional algebraic parameter values, including values of unbounded degree. This finiteness does not apply to a line forced into the exceptional set, for instance the real slice with identical paired models. No control of physical endpoint existence is implied. The [checks](checks/chain_locus.py) verify the orbit, group and dimension comparisons.
