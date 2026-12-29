# Confined D3 pairs in the sixteen-node transition

**29 December 2026.** [Greene–Morrison–Vafa, §§2, 4](https://arxiv.org/pdf/hep-th/9608039v2#page=5) identify confined monopole pairs in type IIB with branes on a chain, its opposite, and the cylinders swept out by their boundaries. The sixteen-node transition has fifteen independent boundary differences. Here we compute the joint size of their possible harmonic readings in the surviving gauge fields.

On the small resolution, the **2610** real coordinates from all fifteen differences are algebraically independent over the field of absolute third-cohomology periods of the resolution and its conjugate for almost all complex coefficients. This applies also at a density-one set of Gaussian rational parameters under the paired period input. In particular the phase on any nonzero electric class for even **one** of the proposed tubes has infinite order in the harmonic model.

We give a second result that needs no particular formula for a charge. A continuous real assignment on the relative lattice that adds ordinary charges correctly cannot be everywhere rational, even on a finite cover of the family. For a real analytic assignment compatible with the same monodromy the independence over $\overline{\mathbb Q}$ persists at almost every parameter. These are conditions on the physical interpretation, especially on continuation of a putative endpoint.

## 1. The resolved family

Use $[s:t]$ on $\mathbb P^1$, $[x_0:\ldots:x_4]$ on $\mathbb P^4$, and write $\Pi=\{x_0=x_1=0\}$. Put
$$
     W=\{s x_1-t x_0=0\},\qquad
     X=W\cap\{s A(x)+t B(x)=0\},
$$
where $A,B$ are quartics. The fourfold $W$ is the blowup of $\mathbb P^4$ in $\Pi$ and has exceptional divisor $E=\Pi\times\mathbb P^1$. The second equation ranges over the complete system of $\mathcal O_W(1,4)$, a very ample anticanonical bundle. Indeed the kernel on sections consists of the first equation times a cubic in $x$, and $H^1(\mathbb P^1\times\mathbb P^4,\mathcal O(0,3))=0$.

Projection to $\mathbb P^4$ gives $x_0 A+x_1 B=0$. For general coefficients $A|_\Pi,B|_\Pi$ meet transversely in sixteen points. The four functions $x_0,x_1,A,B$ are then local coordinates at each, giving sixteen ordinary nodes with small resolution $X$. Elsewhere the projection is an isomorphism, with smooth target there by Bertini or the local equation. Denote the exceptional fibers by $C_i$, $0\le i\le15$. They have normal bundle $\mathcal O(-1)^{\oplus2}$ by the displayed local model.

Write $u,h$ for the hyperplane classes on the two factors. Weak Lefschetz gives $H_2(X,\mathbb Z)=\mathbb Z^2$ and all $C_i$ have degrees $(1,0)$. The Euler characteristic is
$$
 [u h^4]\ (u+h)(u+4h)
        \frac{(1+u)^2(1+h)^5}{(1+u+h)(1+u+4h)}=-168 .
$$
Thus $b_3=174$, with $h^{2,1}=86$. Also $H^3(W)=0$ by weak Lefschetz. Consequently the geometric monodromy on $V=H_3(X,\mathbb Q)$ has closure $\operatorname{Sp}_{174}$ by the [same hyperplane section theorem](quintic-periods.md#1-inputs-and-the-paired-family) for $W$ in its $(1,4)$ embedding. We use the full coefficient system and may remove any proper closed set.

The finite permutation action on the sixteen fibers is doubly transitive. Two ordered distinct points of $\Pi$ impose four independent linear conditions on $(A,B)$, so their incidence is a projective bundle over an irreducible base. On the smooth transverse open it parametrizes the ordered pairs. Therefore
$$
       0\longrightarrow V\longrightarrow M=H_3(X,\coprod C_i;\mathbb Q)
          \xrightarrow{\partial} D\longrightarrow0,\qquad
       D=\ker(\mathbb Q^{16}\xrightarrow{\sum}\mathbb Q)               \tag{1}
$$
has absolutely irreducible boundary representation as in [the line calculation](quintic-ends.md#1-the-permutation-representation).

## 2. The fixed-fiber pencil

We check the extra jet conditions required on the blowup. Fix two points $p,p'$ in $\Pi$ and the fibers $C,C'$ over them. Take a general pencil in the linear system where both quartics vanish at both points. By transitivity on ordered point pairs and the incidence argument, a general member is in the open of §1.

* Away from $E$ one of $s,t$ is a local unit, and for two points we may choose a linear combination nonzero at both. Since projection to $\mathbb P^4$ is locally an isomorphism there, we can prescribe second jets at one point by quartics vanishing at $p,p'$ (use two linear factors and a quadric). For first jets at two distinct points $a,b$, cubics suffice before the two vanishing conditions, as in [the pencil for skew lines](quintic-ends.md#2-a-pencil-with-two-fixed-lines), followed by multiplication by a linear form nonzero at $a,b$. Correct the values at $p,p'$ by quartics vanishing doubly at $a,b$. For example use a product of two linear factors through $a$ and two through $b$, all missing $p$ and one also through $p'$. This is possible since $a,b$ are off the plane. Exchange $p,p'$ for the other correction.
* At a point of $E$ off the two fixed curves, each quartic has arbitrary first jet at the projected point, using a product of linear factors through $p,p'$ nonzero there. On $W$ the values of $A,B$ give both value and vertical derivative of the section. Their derivatives give all three remaining first derivatives since projection has rank three on $E$. A singularity here thus costs at least $5-3=2$ conditions.
* On the two fixed curves the values of the quartics vanish, but their first derivatives are free at each prescribed base point. Thus the three normal derivatives of a section on $W$ are free. Singularity costs at least $3-1=2$. For the two defining sections of the axis, failure of independence of the two normal derivative rows also has codimension two at a fixed point and hence occurs nowhere on these curves for a general pair.

It follows by the jet counts and Bertini that the axis $S$ is smooth, and every singular fiber has a single ordinary node off $E$, smoothed transversely. In particular a collision of the moving plane points need not be a singular fiber of this pencil. Remove all bad parameters including collisions and take an affine open of the parameter line.
Adjunction gives $K_S=\mathcal O_S(1,4)$, of degree one on $C,C'$. Thus $C^2=(C')^2=-3$ on $S$. In $\operatorname{Bl}_S W$ the difference $(C-C')\times\mathbb P^1$ in the exceptional divisor has square **6**. Every deleted fiber has fourth homology spanned rationally by its two ambient divisor sections. This follows on a smooth fiber by weak Lefschetz and duality. For a single node use the [nonzero residue integral and collapse argument](quintic-ends.md#2-a-pencil-with-two-fixed-lines) for anticanonical hypersurfaces. The two divisor sections stay independent by the same collapse isomorphism. The images of these fiber homologies in the total fourfold are products with the fiber class, and their pairwise intersection numbers are all zero. Thus the square-six class survives restriction to the affine open.

The argument of [§3 for lines](quintic-ends.md#3-full-translation-group) now applies verbatim to (1). A flat lift of $C-C'$ would give an invariant residue on the complement, hence a global lift by Leray over the affine curve. The two surfaces would have equal class, a contradiction. Consequently the Zariski closure of monodromy contains the full vector subgroup
$$
                      \operatorname{Hom}(D,V),\qquad \dim=15\cdot174=2610 .  \tag{2}
$$
This remains true on any connected finite cover with finite-index fundamental group image. It gives a nonsplitting result even when the abelian gauge fields themselves mix under transport.

## 3. Period consequences

Choose fillings $\partial\Gamma_j=C_j-C_0$ and harmonic integral basis representatives $\omega_k$. Put $A_{jk}^{\rm harm}=\int_{\Gamma_j}\omega_k$. These are the real Betti coordinates of the Abel–Jacobi classes. Exactly as in [the reconstruction formula](quintic-ends.md#4-extracting-the-real-entries), the matrix is expressed by a pair of relative period matrices and an invertible absolute comparison block. The relative $F^2$ still maps isomorphically onto the absolute $F^2$, since the boundary curves contribute only type $(1,1)$. Translations (2) in one family and in its independently varied conjugate let the matrix take arbitrary complex values along the algebraic orbit at fixed absolute comparisons. This proves the almost-everywhere assertion by analytic continuation.

For arithmetic specialization choose any rational affine coefficient chart of the complete system (dimension $2\cdot70-35-1=104$), and count rational real and imaginary parts by height on $\mathbb P^{208}(\mathbb Q)$. The [paired argument](quintic-periods.md#2-keeping-the-image-after-specialization) on the combined relative and absolute system gives a density-one set preserving both translation groups, hence the assertion by the [conditional orbit input for smooth divisor pairs](quintic-ends.md#5-from-translations-to-independence). The blowup is along the union of the sixteen disjoint curves. Thus the same hypothesis is sufficient here. This also gives the [primitive central mass conclusion](quintic-periods.md#4-mass-equalities-and-near-equalities) for the surviving charges, with 348 independent unnormalized periods and conjugates.

## 4. A test independent of the harmonic formula

Fix the integral lattices in (1), written with a subscript $\mathbb Z$. On the cover marking an ordered pair take $d=C_i-C_j\ne0$. Its lifts in $M_{\mathbb Z}$ form a torsor under $V_{\mathbb Z}$, meaning one can add an ordinary integral charge and this operation relates any two lifts uniquely. Suppose endpoint measurements give an assignment
$$
    F_b:\partial^{-1}(d)\longrightarrow V_\mathbb R,\qquad
             F_b(m+v)=F_b(m)+v,\qquad v\in V_\mathbb Z .               \tag{3}
$$
Here $b$ is the parameter. Require a well-defined family assignment, with the ordinary charge coordinates transformed by parallel transport on changing frames. We assume no additivity among different types of boundary. The values in (3) are **real lifts** of the phases. A torus-valued phase function alone does not supply (3).

**Continuous test.** If (3) is continuous and all its values are rational, evaluation on a local flat choice $m$ is locally constant in flat coordinates, since $\mathbb Q^{174}$ is totally disconnected. Then
$$
                           m-F_b(m)
$$
is a well-defined flat rational lift of $d$, independent of $m$. This contradicts (2), whose translations move every such lift. In particular (3) cannot take values everywhere in discrete superlattices containing $V_\mathbb Z$, even if the allowed index depends on the parameter. This applies on any connected parameter domain realizing the same translations in its monodromy closure, including any finite index restriction.

**Analytic test.** If (3) is real analytic on such a domain, its 174 entries on a flat lift are algebraically independent over $\overline{\mathbb Q}$ almost everywhere. A polynomial identity on a ball would propagate to the connected universal cover. At one point the branches are obtained by applying the linear transformation on the target and changing the lift by an ordinary charge in the source. In a splitting, if a loop acts by $g$ on $V$ and sends $m$ to $m+v$, evaluation on the transported lift in the transported frame is
$$
                              g^{-1}(F_b(m)+v).
$$
This is an algebraic action. A polynomial vanishing on the orbit must vanish on its Zariski closure. That closure contains all translations of the vector by (2), since evaluation on $d$ is onto. Thus no nonzero polynomial identity holds. Countability and real analyticity finish the proof. With simultaneous assignments for fifteen basis differences, joint independence follows because the same vector subgroup acts by **all** independent translations on the fifteen vectors. Absolute period matrices can be included in the coefficient field when they vary by their usual monodromy, since these translations fix them and their conjugates. For this last assertion one continues along actual loops acting on the conjugate by the conjugate paths, with the same rational action under the topological identification. No independent complexification of the corrected measurements is necessary.

For an application just at weak coupling one can also work locally. If the readings are jointly real analytic in the parameters and positive coupling on a connected region tending to the harmonic limit on an open coefficient ball, a constant-coefficient relation would persist at that limit. Section 3 excludes it. This variant gives an almost-everywhere result in the joint variables. It does not give the assertion at a specified positive coupling.

## 5. Which claim about W17 would follow

In the [Greene–Morrison–Vafa description, pp. 12–16](https://arxiv.org/pdf/hep-th/9608039v2#page=13) the two strings wrap the two exceptional spheres with opposite orientations. Their net charge under the two-form from the exceptional degree is zero. The caps are the three-chains in (1), with opposite orientation at the two ends. They discuss confinement of the broken gauge charges. The calculation here concerns the readings on the **surviving** D3 lattice.

If a single such pair is physically admitted and gives the harmonic readings, its pairing with every nonzero integral class is transcendental at the parameters of §3. In particular the duality test $C^\vee\subseteq S$ for those electric charges has no nonzero site left to check. The conclusion holds generically under the analytic hypotheses of §4 as well. A formulation demanding a discrete superlattice would face a different problem. In this model a single admitted pair with these readings already violates discreteness. Neither observation exhibits a failing electric site with only integral pairings.

Equation (3) could fail as a physical hypothesis if the branch terminates, if the dressing changes the classification of ends, or if only a phase without a charge lift is defined. Also, zero net two-form charge alone does not settle stability, backreaction or the tension after relaxation along a flat Higgs branch. A test of the actual exterior field is needed even at the linear level.

The [checks](checks/conifold_ends.py) verify the numerical data, sample the jet ranks exactly and test the affine transformation and nonsplitting mechanism.
