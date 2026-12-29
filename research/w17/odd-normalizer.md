# A spatial reflection detects the ambiguous order-five ray

**29 December 2026.** At the shortest [ambiguous perturbative charge](electric.md) $\lambda$ of the order-five island, and on **every positive multiple** $n\lambda$, we find a free trace obstructing complete recombination. The insertion includes a spatial reflection. Its lift fixes the nonzero discrete background in the integral parent test. This last sign is essential. Reversing the relative Ramond sign in the insertion would give zero.

The [proper-rotation calculation](selection.md) excluded spatial reflections. Indeed this case uses determinant minus one on **each** internal four-plane. We take the type IIA parent with the [order-five shift and twist](triangles.md#1-two-lattices-of-the-perturbative-theory) and the [RR conventions](rr-link.md#2-a-parent-flux-and-one-unfluxed-sheet). We use the ordinary geometric action on RR forms for simultaneous left and right changes of coordinates, composed with a spacetime reflection when the internal orientation changes.

This gives a new conditional electric test for W17. The actual symmetry must still exist at nonzero coupling, and a trace counting poles must survive the continuum. The integral calculation alone does not prove either statement. It is important also that an insertion at a single ray need not fix general lattice charges.

## 1. Two permutations and their signs

Use **original** ambient coordinates numbered $0,\ldots,4$ in the two copies of $A_4$. Thus
$$
 \lambda=e_2-\mathbf1/5,\qquad \rho=(2,-2,0,4,-4).
$$
The left orbifold rotation is $r=(0\,1\,2\,3\,4)$ and the right translation is specified by $\rho/5$. Use the four-cycles
$$
         p=(0\,3\,4\,1),\qquad s=(0\,4\,1\,3).
$$
Both fix $\lambda$. We have $p r p^{-1}=r^2$ and $s\rho\equiv2\rho\bmod 5A_4$. In the simple-root basis $s\rho=(4,0,0,-2)^t$ and $\rho=(2,0,0,4)^t$. Also $s=l p l^{-1}$ for $l=(3\,4\,1)$, a proper change fixing $\lambda$.

Write $K,J$ for the positive and negative embeddings of the [split torus lattice](rr-link.md#2-a-parent-flux-and-one-unfluxed-sheet) and $c$ for its Clifford action. Denote by $V$ the transformation acting as $p,s$ on these two planes. For a four-cycle $a$ through zero define
$$
 B_D(a)=\prod_{i=3,2,1}c\big(D(e_0-e_{a^i(0)})\big),\qquad
                 U_0=B_K(p) B_J(s),                                  \tag{1}
$$
where ambient differences are put in simple coordinates before applying $D=K,J$. Then $U_0 c(z) U_0^{-1}=c(Vz)$ by the reflection formula. Both four-cycles have determinant minus one on their planes. Pair them with the **same orientation-reversing operation** on the five external spatial directions. Both resulting actions on the nine spatial directions are proper, allowing spin lifts preserving the GSO choices.
Here is a sign calibration of (1) independent of the theta test.

1. Replace $p$ by $s$ in (1), keeping the right factor unchanged. This diagonal transformation acts geometrically on the torus up to a two-form shift. Indeed $K-J$ has image the cotangent plane over the reals, so that plane is preserved. The action on the tangent quotient is $s$ in simple coordinates. With an external reflection the ordinary configuration is an orientation-preserving change of the ten-dimensional frame. In the polyform representation the geometric lift, including a wedge exponential from the two-form shift, has scalar-to-scalar entry $+1$. It acts as a coordinate transformation on the internal forms before the two-form shift. In particular an external component of the RR one-form acquires no extra sign from the internal diffeomorphism.
2. The scalar entry of $B_K(s) B_J(s)$ is $+1$. For one diagonal transposition with root $a$ the product $c(Ka)c(Ja)$ has scalar entry $-1$ by contraction, since $a^t B^t a=1$ for the triangular matrix of the torus conventions. Each such product preserves the cotangent plane by conjugation and hence preserves the filtration of forms by minimum degree. The scalar entries multiply. Reordering the three left and three right factors into three pairs gives a further $(-1)^3$ by their orthogonality. This fixes the otherwise ambiguous overall sign.
3. Conjugate the diagonal action by $l$ on the left plane alone to recover (1), using the inverse conjugation on the left. Its lift is even, commutes with the right Clifford factors and maps the three ordered left roots to those of $p$. At the level of the spin representations in the two spatial frames this is a proper identification preserving the momentum $\lambda$. Thus $U_0$ corresponds to **matched geometric spin lifts** after this identification. This argument uses a comparison of frames, regardless of whether $l$ by itself preserves the orbifold.

Use the odd column $t=5\theta$ in increasing mask order from the link calculation. Direct multiplication gives
$$
 \begin{aligned}
      U_0 t&=(-4,3,0,3,2,-3,5,-4)^t\equiv-t\bmod5,\\
      U&=-U_0,\qquad
      (Ut-t)/5=(1,-1,0,-1,0,1,-1,1)^t .                            \tag{2}
 \end{aligned}
$$
So the theta-preserving choice differs from the matched geometric one by **one** Ramond sign. Indeed the RR ground transforms in the product of the two spin representations. We assign the additional sign to the left Ramond sector. Reversing both spin lifts is still possible and acts on spacetime fermions. We will use the choice of this common sign below.

## 2. Integral and free lifts

Let $G=T_\theta(R\oplus S_+)T_{-\theta}$ and $g$ be the affine orbifold operation of [the parent calculation](symmetry.md#1-constructing-the-symmetry), where $S$ is the lift of $r$ of order five and $+$ denotes restriction to even forms. With the external coordinate transformation understood separately, take the internal affine operation
$$
   W(z)=T_\theta(V\oplus U_+)T_{-\theta}z+
                 \left(0,\frac{(0,1,0,1,2,2,3,2)^t}{5}\right).
$$
Here the translation is purely RR, in even mask order. The linear part is integral and its fourth power is one. The odd-plane transformation reverses the internal polyform pairing, $U^t H U=-H$ for the [Mukai convention](torus-phase.md#1-what-the-point-measures), as expected already for an orientation-reversing coordinate transformation. We use it with a spacetime reflection throughout. It is outside the connected internal duality group. One has $US=S^2U$, and $W g W^{-1}$ differs from $g^2$ by the integral translation with two blocks
$$
        (0,0,0,-2,0,0,0,2)^t,\qquad (1,2,-2,2,2,-2,2,-2)^t .
$$
Also $W^4$ is an integral translation. These statements use the RR shear, not just a symmetry of the two positive definite lattices. The translation has no perturbative fundamental-string action in this model. We do not infer a microscopic gauging from these identities.

For the free trace we only need an action on the untwisted parent sector normalizing $g$. The chiral momenta $P_L,P_R$ are glued with $P_L-P_R\in A_4$. The lattice vector $K P_L-J P_R$ is integral and equal chiral momenta are ordinary pure momenta in the cotangent plane. A reversal of the common shift convention gives the same normalizer test. The permutation actions preserve the gluing. We can take an $r$-invariant sign cocycle by multiplying five transforms of an initial bimultiplicative lattice cocycle. Its commutator remains unchanged. The ratio under $V$ is an $r$-invariant symmetric bimultiplicative sign, hence a coboundary of a sign cochain on the free abelian lattice. Explicitly use pairwise products of coordinates for off-diagonal entries and $\binom{x_i}{2}$ for diagonal entries in the exponent. Multiplying the five transforms of the cochain gives an invariant trivialization. Thus the lift intertwines the pure rotation with its square. It does the same for the shifted generator by the congruence for $s\rho$. Spin conjugation gives the order-five lift of the squared rotation by uniqueness of the odd-order sign. The free lift may contribute a common momentum phase at a fixed pair of momenta. This will not affect nonvanishing.

## 3. A spin trace vanishing on every long multiplet

Take a positive right momentum $n\lambda$ and rest frame in six dimensions. The right supercharges of the parent type IIA string are the surviving sixteen. In the eight transverse spatial directions orthogonal to $\lambda$ in the nine-dimensional spatial frame, the right rotation is the chosen external operation on five directions and $s$ on the remaining three. On these three the eigenvalues are $-1,i,-i$. Use the external operation with eigenvalues
$$
        -1,\quad e^{\pm i\pi/4},\quad e^{\pm i\pi/4}.
$$
In the transverse eight dimensions this gives plane angles $(\pi,\pi/2,\pi/4,\pi/4)$ up to orientation and ordering. Call the full insertion with the extra left Ramond sign $J_{\rm sp}$. Write $\operatorname{Str}$ for the graded trace with spacetime statistics.
Put $v_0=2\sqrt2-2$. The vector trace is $v_0$, and the two half-spin traces are $v_0,-v_0$. More precisely for a choice of lift the lists of exponents of $e^{i\pi/8}$ are
$$
    (2,2,4,8,8,12,14,14),\qquad(0,0,4,6,6,10,10,12) .              \tag{3}
$$
These follow by summing the four signed numbers $(4,2,1,1)$ at the two parities of the number of minus signs. Only the second list has a fixed vector. Changing the common sign interchanges the two spectra.

At the right BPS bound the sixteen real supercharges split into eight active and eight null ones. These are the two half-spin representations, by restricting a ten-dimensional Majorana–Weyl spinor to the transverse group, with the time-momentum Clifford product distinguishing the two. Choose the common spin sign so the **null** eight have the second spectrum in (3). In any massive long representation at this charge, a real supercharge from this fixed space has strictly positive square and commutes with $J_{\rm sp}$. It pairs the two statistics. Thus
$$
                 \operatorname{Str}_{\rm long} J_{\rm sp}=0 .       \tag{4}
$$
The same holds for the sum of threshold representations obtained by continuous shortening of such a multiplet. This uses finite representation spaces with a continued symmetry action. For instance the eigenspace with eigenvalue one in (3) is real upon complex conjugation and contains a nonzero real vector.

The right ground polarizations are a transverse vector and a spinor **opposite** to the active supercharge chirality, so the fermion has the same transverse chirality as the null charges. This follows from the vector-to-spinor action of a supercharge by Clifford multiplication. For the free chiral spectra and the IIA switch see [Forcella, Hanany and Troost, (3.3)–(3.5) and §3.3.1](https://arxiv.org/pdf/1007.2622v3). The right graded trace is $2v_0$. At equal left momentum the geometric left fermion has the opposite chirality to the right one and trace $v_0$, by IIA and the proper momentum-preserving identification of §1. With the additional sign (2) this becomes $-v_0$. Thus the **left** graded trace also equals $2v_0$. Without (2) it would vanish.

## 4. Projection and all multiples

At $P_R=n\lambda$ only the untwisted sector occurs since $P_R\in A_4^*$ and the shift has order five modulo that lattice. In the untwisted BPS level space before projection use the orbit trace
$$
 \operatorname{Str}_{\rm inv} J_{\rm sp}
       =\tfrac15\sum_{j=0}^4\operatorname{Str}(g^j J_{\rm sp})
       =\operatorname{Str} J_{\rm sp}.                             \tag{5}
$$
Indeed $J_{\rm sp}g J_{\rm sp}^{-1}=g^2$, so conjugation by powers of $g$ relates all five insertions. This step also covers a left momentum with a nontrivial stabilizer under $g$.

In the last trace only $p$-fixed left momenta contribute. They have the form $P_L=t\lambda$, $t\equiv n\bmod5$, $t\in\mathbb Z$, by the single fixed line and gluing. Their oscillator level above the left ground is
$$
                        N=\frac{2}{5}(n^2-t^2)\ge0 .
$$
There are three cases.

* At $t=n$ the contribution is $4v_0^2$ times the common momentum phase, by §3.
* At $t=-n$, allowed only for $5\mid n$, the two transverse chiralities on the left are exchanged. Indeed reversing the momentum exchanges the eigenspaces of the time-momentum Clifford product. The left graded trace is now zero.
* If $|t|<n$, the ten-dimensional left momentum is timelike. The full sixteen **parent left** supercharges at this fixed label act on the pre-projection left level and have nondegenerate positive anticommutator there. They preserve the level. Their transformation consists of both transverse half-spin spectra, multiplied by the additional sign in (2). In particular they include eigenvalue one, since the first list in (3) includes $-1$ as an eigenvalue before the sign change. A real invariant supercharge with positive square pairs the left statistics, giving zero. This is an argument before projection inside (5). It does not assume survival of any left supercharge in the orbifold.

Consequently the absolute value is
$$
              \boxed{\left|\operatorname{Str}_{\rm inv}J_{\rm sp}\right|
                        =4(2\sqrt2-2)^2=48-32\sqrt2>0}.             \tag{6}
$$
For $5\nmid n$ this includes only levels $5(n\lambda)^2/2=2n^2$ of the two residues for which the [ordinary free spin test](characters.md) permits complete recombination. The reflection supplies information lost by that test. In particular the free space of 256 polarizations at $\lambda$ cannot become a single long multiplet with this continued symmetry. The combined transformation is not one of the proper internal stabilizers of [the earlier calculation](selection.md).

## 5. Physical boundary of the result

If the continued representation is an isolated finite cluster with no change except by complete long multiplets and their threshold limits, (4)–(6) require half-BPS states in it. At $\lambda$ the [charged breakup estimate](aligned.md#1-where-the-threshold-can-occur) even gives a strict gap above the bound for separated charged constituents. This does not remove the neutral continuum. At higher multiples there can be aligned thresholds as well. The one-string result does not alone define a deformation-invariant one-particle index.

The calculation uses an explicit affine lift and the perturbative action of the relative sign. Additional quantum actions on the RR data, obstructions to the reflection, or an altered interpolation of states require separate analysis. Even a proof of the physical conclusion here would only settle these sites and their genuine symmetry images. A generic charge in a recombinable residue has trivial stabilizer. The missing magnetic realization and the spectrum at charges outside the perturbative lattice are independent issues.

The [checks](checks/odd_normalizer.py) verify the conjugation, sign calibration, affine translations, spin traces, oscillator-level pairing and projection identities.
