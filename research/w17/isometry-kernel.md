# Exact common kernel for all caps built from isometries

**29 December 2026.** On the [Gross–Popescu cover $X$](scroll.md) choose a very general complex parameter and a Ricci-flat Kähler metric. We also exclude finitely many proper real analytic conditions specified in §1, to avoid antiholomorphic isometries. Measure free curve degrees by $(H,A)$.

Here is a precise class of relative periods. Take **any** finite list of integral three-cycles $P_i$ and isometries $g_i$ of $X$. Require only
$$
                 \sum_i (g_{i*}-1)[P_i]=0\quad\text{in }H_3(X,\mathbb Z).
$$
Choose any integral four-chain $W$ with boundary $\sum_i(g_iP_i-P_i)$. Evaluate $\int_W\eta_{(m,n)}$ modulo one with the harmonic four-form dual to degree $(m,n)$. This allows torsion and free classes, caps involving arbitrarily many arms, and cancellation between arms that cannot end separately.

**The common kernel is exactly**
$$
                            2\mathbb Z\times16\mathbb Z .              \tag{1}
$$
For translations alone in the same construction the answer is $\mathbb Z\times16\mathbb Z$. For translations of torsion cycles alone it was [the larger kernel $8\mid n$](translated-pair.md). Two translated pairs of free cycles suffice to distinguish the two translation tests.

This is an upper and lower calculation for a specified class of cap periods. In particular **all** these caps are blind to the [twisted vertical degree $(2,0)$](ruling-chains.md). The proof does not classify all physical ends. Nor is every isometry necessarily a symmetry of the full background. We include the whole metric group to make the invisibility test stronger.

## 1. The metric group

Every isometry is holomorphic or antiholomorphic. Its pullback of the parallel Kähler form is a parallel real two-form, and the space of those forms is one-dimensional. Indeed there are no holomorphic two-forms, and a parallel real $(1,1)$ form independent of the metric would split the tangent bundle into parallel complex eigenspaces. By simple connectivity and completeness the universal product would include a compact simply connected Ricci-flat complex curve, impossible. Hence only the two signs are possible.

Every holomorphic automorphism preserves $H,A$. It preserves the two rays of the nef cone, which cannot be exchanged by their cubes. The actual integral classes are fixed by primitivity and absence of divisor torsion. The complete system $|H|$ therefore descends the automorphism to a projective linear transformation of the nodal model. Completeness of the ambient linear forms follows from normality of the complete intersection and its resolution. The automorphism also preserves the pencil $|A|$ up to a base change.

It normalizes $G$. On a general smooth fiber it is an isomorphism of abelian surfaces up to translation, carrying the polarization kernel to the polarization kernel. Equivalently the conjugate of a translation acts fiberwise by translation by a section. All sections are among the 64 exceptional sections by [the section argument](lines.md#1-every-projective-line-is-vertical). These are exactly the $G$-orbit of the origin, so the conjugate agrees with an element of $G$ on the dense smooth locus.

For clarity we give a small independent check of the generic stabilizer in the projective normalizer, also studied by [Hosono and Takagi, §3](https://arxiv.org/pdf/2103.08150v2). The group modulo $G$ embeds into $\mathrm{SL}_2(\mathbb Z/8)$ by preservation of the scalar commutator of lifts of the shift and clock. The projective centralizer is $G$ since the conjugating scalars can be removed by a shift-clock product and the two matrices act irreducibly. The Fourier matrix $(\xi^{ij})$ and the diagonal matrix with entries $\nu^{i^2}$ for $\nu$ a primitive sixteenth root and $\xi=\nu^2$ give the generators with matrices
$$
              \begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
              \begin{pmatrix}1&0\\-1&1\end{pmatrix}.
$$
The [enumeration](checks/isometry_kernel.py) reaches all 384 matrices and tests one word per matrix on the four defining quadrics at $(a,b,c)=(1,2,3)$ modulo 97, with $\nu=5^6$. Only the four scalar units pass. A generic stabilizer must preserve the span identically in the parameters because there are finitely many words and the parameter space is irreducible. Each failed test witnesses a nonzero minor over the cyclotomic integers, by reduction to this split prime. Conversely each scalar unit is realized by $x_i\mapsto x_{ki}$ for $k=1,3,5,7$, preserving the equations as a set and lifting as in [the order-two argument](exchanged-fibers.md#1-an-involution-with-two-smooth-invariant-fibers). These automorphisms preserve the metric by Ricci-flat uniqueness.

For an antiholomorphic isometry the analogous argument between $X$ and its complex conjugate gives a projective linear equivalence of the nodal model with the conjugate model, by one of the same finite normalizer elements. Complex conjugation preserves the projective group $G$ as a set. Each condition is proper real analytic. Otherwise a holomorphically varying space of quadrics after a fixed transformation would agree on an open set with an antiholomorphically varying one, forcing constancy. The space of quadrics varies nontrivially by the defining formula. Excluding these conditions leaves precisely $G$ and the four scalar actions described above.

## 2. A criterion for the kernel

Use degree-four differential characters, regarded as functions on integral three-cycles with values in $U=\mathbb R/\mathbb Z$. A character $c$ with curvature $\eta$ has $c(\partial W)=\int_W\eta$ modulo one. Such characters exist for the harmonic forms in question and all choices for fixed curvature differ by $H^3(X,U)$. We use the Hodge character $c_Q$ of an integral two-cycle $Q$, given by the current $-d^*\mathcal G(\operatorname{PD} Q)$ for the Green operator $\mathcal G$. Its curvature is the harmonic representative, its integral class is the dual of $Q$ and it is natural under orientation-preserving isometries. See [Harvey, Lawson and Zweck, §12, especially (12.3) and Corollary 12.11](https://arxiv.org/pdf/math/0512251v1). The numbering here uses curvature degree.

For any subgroup of isometries the common kernel in this problem is precisely the set of degrees whose harmonic form admits an **invariant differential character**. Sufficiency follows by evaluation on the boundary. Conversely fix a character $c$ with the given curvature. The differences $g^*c-c$ are flat and hence define a homomorphism on the direct sum of copies of $H_3(X)$ indexed by $g$. If all cap periods vanish, this homomorphism vanishes on the kernel of
$$
                     (p_g)\longmapsto\sum_g(g_*-1)p_g .
$$
It factors through the image and extends to all of $H_3(X)$ by divisibility of $U$. Subtracting that flat character from $c$ makes it invariant.

## 3. The first degree

Let $L_x$ be a ruling on one scroll, parametrized by its elliptic curve $D$. Its Hodge character is **constant as $x$ moves on $D$**. Indeed for a path from $x$ to $y$ the swept three-chain bounds $L_y-L_x$. The difference of Hodge characters is measured by the harmonic projection of this chain, by the cited Corollary 12.11. That projection is zero.

To see the vanishing, take a harmonic three-form on $X$. Pull back to the ruled normalization and integrate along its projective line fibers. The result on $D$ vanishes. In fact by Kähler Hodge decomposition it suffices to consider each pure type, which is separately closed. Types $(3,0)$ and $(0,3)$ restrict to zero. For $(2,1)$ and $(1,2)$ the resulting closed forms are respectively holomorphic and antiholomorphic one-forms. Every period is zero since the loops of rulings sweep [torsion three-cycles](ruling-phase.md#3-the-loop-of-rulings). Thus the forms themselves vanish, proving vanishing on the open path as well.

Write $c_L$ for this character. The subgroup generated by $G$ and coordinate reversal fixes each scroll and preserves its ruling family. Hence it fixes $c_L$. It has index two in the full group of §1, with other coset represented by $s:x_i\mapsto x_{5i}$. Consequently $c_L+s^*c_L$ is invariant with curvature $2\eta_{(1,0)}$. This proves invisibility of every even pure first degree. The [odd-norm calculation](exchanged-fibers.md#4-odd-norm-and-the-half-period) gives a cap with period $1/2$ on $(1,0)$, proving sharpness on this axis.

## 4. The second degree

Take an exceptional section $R$ and its Hodge character $c_R$. For $g\in G$ set
$$
                  b_g=T_g^* c_R-c_R\in H^3(X,U).
$$
It is flat since the free degree is unchanged. Its torsion component is $\pm g$ by the [section difference formula](section-torsion.md), with a uniform sign according to pullback and Bockstein conventions. Use the [translation pairing](flat-action.md) $P(g,h)$ on a flat class of label $h$. It takes values in the connected torus $\mathcal T[8]$ and induces an injection of the symmetric square of $G$.

Summing the successive translates of $b_g$ telescopes to zero since $T_g^8=1$. They are $b_g\pm k P(g,g)$ for $k=0,\ldots,7$, as the order-eight translation pairing is fixed by translations. Hence
$$
                  8 b_g=4P(g,g),\qquad 16 b_g=0.                    \tag{2}
$$
Here $\pm28$ have the same residue four modulo eight. Thus $16c_R$ is translation invariant. Every automorphism in §1 takes $R$ to another section in the same translation orbit, and the Hodge character is natural. Consequently $16c_R$ is invariant under the entire metric group.

Now suppose a character of curvature $m\eta_{(1,0)}+n\eta_{(0,1)}$ is invariant under translations. Write it as $m c_L+n c_R+\chi$ for a flat character with label $h$. The first term is fixed. The torsion components of the translation differences of the other two force $8\mid n$ since $G$ acts trivially on the group of components. If $n$ is an odd multiple of eight, (2) then requires
$$
                       4P(g,g)+P(g,h)=0\qquad(g\in G).
$$
By injectivity on the symmetric square, testing a basis vector $e$ forces $h=4e$. Testing the other basis vector $f$ forces $h=4f$, impossible. This proves $16\mid n$ even with arbitrary $m$. Subtract the invariant $16c_R$ the requisite number of times. For the full group the odd-norm test now forces $m$ even. Conversely the two invariant characters constructed above suffice. This proves (1).

## 5. The extra translation reading with two pairs

There is an explicit choice in homology exhibiting the extra factor of two. On the embedded symmetric square choose characters $\varphi_1,\varphi_2$ with values on $(e^2,ef,f^2)$ respectively
$$
                    (1/8,0,0),\qquad (0,-1/8,0).
$$
These are evaluations by integral three-cycle classes $p_1,p_2$. Indeed extend the characters from the subgroup of $\mathcal T[8]$ to all of $\mathcal T[8]$ by divisibility, and use the perfect finite pairing with free third homology modulo eight. Each functional takes a value of order eight and thus uses a nonzero free class.

For any flat class of label $h$, evaluation on
$$
                         (T_{e*}-1)p_1+(T_{f*}-1)p_2
$$
is $\varphi_1(eh)+\varphi_2(fh)=0$. Since flat characters separate homology, this is a legitimate combined boundary. On $8R$ the cap reading is instead
$$
                       4\varphi_1(e^2)+4\varphi_2(f^2)=1/2 .
$$
On $L$ it is zero. The smooth bordism construction in [the two-arm case](translated-pair.md#2-smooth-caps-with-bounded-transverse-size) also works with these four arms, by taking the disjoint union at the boundary and separating them in the external plane. The [checks](checks/isometry_kernel.py) test the cancellation and the two-generator obstruction independently.

The expression in (1) concerns only the family of relative periods defined at the start. The physically admissible subset of that family could be smaller. Conversely other physical sources or caps without the indicated symmetry relation could give further readings. These issues prevent promoting (1) to the full magnetic dual lattice of W17.
