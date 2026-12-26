# Real graviphoton periods for rigid Schoen threefolds

**Semistable theorem.** Let $S_i \to B=\mathbb P^1_{\mathbb C}$ be relatively minimal rational elliptic surfaces with section and only multiplicative singular fibers. Let $X$ be a smooth projective small resolution of $S_1\times_B S_2$ which is a rigid Calabi–Yau threefold. Then $X$ is birational to its complex conjugate and the $j$-invariant of its integral three-period lattice is real. The base identification can be arbitrary. The surfaces need neither be identical nor come with real models.

**Reduced-fiber extension.** The same conclusion holds if fibers are reduced and no base point has additive fibers on both sides. The proof below identifies the only additional pair of fiber lists.

The argument uses no complex multiplication assumption. It concerns period reality and leaves the physical symmetry of the entire compactification open.

## Rigidity and projectivity

Write $I_m$ for a multiplicative fiber, allowing $m=1$. On each semistable surface the indices sum to $12$ and the Néron–Severi lattice is unimodular of rank $10$. Shioda–Tate gives Mordell–Weil rank $s_i-4$ where $s_i$ counts the bad points. In particular $s_i\ge4$. See [SS], Corollary 6.13 and §8, especially §8.8. Write $K=\mathbb C(B)$ and $E_i/K$ for the generic fibers. Their $j$-functions have poles, so their geometric endomorphism rings are $\mathbb Z$. Thus $\delta=\operatorname{rank}\operatorname{Hom}_K(E_1,E_2)$ is zero or one.

Let $c$ count common bad points and $u$ sum the indices at unmatched bad points. Then

$$
h^{2,1}(X)= c+u+\delta-5 .
$$

This is the semistable case of [Cynk–Schütt, formula (4)](https://arxiv.org/pdf/0910.2349#page=6). Their Proposition 4 in the preprint (Proposition 3.1 in print) gives the four rigidity cases below. We include the calculation to track the isogeny contribution. Each common $I_m\times I_n$ gives $mn$ ordinary double points, locally $xy=zw$. The fiber has Euler number $mn$ before resolution, and each exceptional line adds one. All other fibers have Euler number zero, so $e(X)/2=\sum_{\rm common}mn$. Restriction of line bundles to the generic fiber is onto by closure of divisors on the smooth $X$. The vertical kernel has rank $1+\sum(mn-1)$, summed over the union of the bad sets and counting a smooth factor with index one. Smallness adds no divisors, all components have multiplicity one, and functions with vertical divisor come from the base by properness and geometric integrality of the generic fiber. The base contributes rank one.

Restriction to the two axes splits the generic Picard group into the two curve Picard groups and a normalized part $\operatorname{Hom}_K(E_1,E_2)$. A normalized bundle sends $x$ to its degree-zero restriction over $x$ on $E_2$, with inverse given by pullback of the normalized Poincaré bundle by the see-saw principle. This works over $K$ since both origins are rational. The ranks from the curves are $s_i-3$ by the degree map and Shioda–Tate. Since $h^{1,0}=h^{2,0}=0$, subtracting $e(X)/2$ from the rank of $\operatorname{Pic}(X)$ gives the formula.

For $\delta=0$ no common pair may contain $I_1$. Indeed every divisor is, modulo vertical divisors, a sum of pullbacks from the two surfaces by the generic calculation and closure on each surface. At $I_1\times I_n$ every vertical prime is itself pulled back from the corresponding component on the second surface with multiplicity one. Other vertical primes are disjoint from the exceptional curves there. Thus every divisor has degree zero on each of those contracted lines, contradicting ampleness. This includes $n=1$.

Since $u\ge s_1+s_2-2c\ge8-2c$, rigidity forces the following possibilities up to order.

| $\delta$ | $c$ | $u$ | $(s_1,s_2)$ | Unmatched fibers |
|---|---|---|---|---|
| 1 | 4 | 0 | (4,4) | none |
| 0 | 3 | 2 | (4,4) | one $I_1$ on each side |
| 0 | 4 | 1 | (4,5) | one $I_1$ on the second side |
| 0 | 5 | 0 | (5,5) | none |

The first row includes distinct isogenous generic fibers. The projectivity exclusion is used only in the other rows.

## Fiber lists and torsion

Abbreviate the unordered indices by their digits. For torsion subgroup $T$ and free Mordell–Weil lattice $L$, the determinant and height formulas are

$$
|T|^2=(\prod m)\det L,\qquad
h(P)=2+2(P\cdot O)-\sum \frac{j_m(m-j_m)}{m}\quad(P\ne O),
$$

where $j_m$ represents the component met in $\mathbb Z/m$. See [SS], Corollary 7.5, §§11.8–11.10, Table 4 and (22). The component maps are homomorphisms and jointly injective on torsion. Each nonzero torsion section is disjoint from the zero section $O$ since $h(P)=0$ and the sum is at most $\sum m/4=3$.

With four points the product is a square. The partitions of 12 into four positive parts passing this test are precisely the six Beauville configurations

$$
9111,\quad 8211,\quad 6321,\quad 5511,\quad 4422,\quad 3333.
$$

With five points the generator's height has denominator dividing $\operatorname{lcm}(m)$. Hence $(\prod m)/\operatorname{lcm}(m)$ divides $|T|^2$. With four indices at least two and one $1$ the candidates are $52221,43221,33321$. With all indices at least two they are $42222,33222$. The divisibility test forces 2-torsion for $52221,43221$ and 3-torsion for $33321,33222$. The first and last of these four are impossible since their order-two and order-three corrections respectively total at most $3/2$ and $4/3$. Compare [SS], Proposition 10.4. In $42222$ one has $4\mid |T|$. Order four is impossible since doubling such a section would leave only the $I_4$ available for a nonzero correction, at most one. Thus full two-torsion is rational. This also holds in $4422$ since $|T|=8$ and the component groups have exponent dividing four.

## Recovering the marked surfaces

We need uniqueness over a **fixed** base, with specified marked points. All uniqueness statements below concern the generic elliptic curve up to $K$-isomorphism. Write global Weierstrass coefficients of weight $i$ as binary forms of degree $i$, as appropriate for rational elliptic surfaces [SS, §8]. A torsion section disjoint from $O$ has regular coordinates of weights two and three. Translating a chosen section to the affine origin gives the forms

$$
\begin{array}{ll}
2\text{-torsion}& y^2=x^3+a x^2+b x,\qquad \Delta\sim b^2(a^2-4b),\\
3\text{-torsion}& y^2+a xy+b y=x^3,\qquad \Delta\sim b^3(a^3-27b).
\end{array}
$$

Here $\sim$ suppresses nonzero constants. For order three, shear the flex tangent to be horizontal. Its slope $s$ at $(X,Y)$ on a short Weierstrass model satisfies $s^2=3X$ by triple contact, so it is a regular section of weight one. The displayed discriminant factors have disjoint supports since a common zero would make $c_4$ vanish at a bad point. The section specializes to a singular point on the Weierstrass cubic exactly at $b=0$, equivalently where it meets a nonidentity component on the minimal surface.

**Types $6321,43221,33321$.** For the first two, choose order two. The height forces a nonzero component at all even indices since their sum is eight. Thus the divisor of $b$ is obtained by halving the even indices and $a^2-4b$ vanishes triply at the $I_3$. The positions of all fibers except the $I_1$, with indices, determine the model. Indeed fix the scalar of $b$ by Weierstrass scaling. The quadratic $a$ is uniquely determined up to sign by the square root of $4b$ modulo the cube of the local parameter at $I_3$, since $b$ is a unit there. The sign is absorbed by scaling. In $33321$ choose order three. Its $b$ vanishes simply at the three $I_3$ and $a^3-27b$ vanishes doubly at $I_2$. The linear $a$ is recovered in the same way by a cube root modulo the square of the local parameter. The ambiguity is again removed by scaling.

**Types $9111,3333$.** In $9111$ the order-three section gives $b$ with a triple zero at $I_9$. Put that point at infinity. Then $b$ is constant in the affine coordinate and the three finite points are the roots of $a^3-27b$. In $3333$ one has full three-torsion by order nine and component injection. Choose a nonzero section in the kernel of the component map at any designated point, placed at infinity. Height forces it to meet nonidentity components at all three other points. Now $a^3-27b$ is constant and the finite points are the roots of $b$. In both cases these three points have the form $d+e\{1,\omega,\omega^2\}$ with $e\ne0$ and $\omega$ a primitive cube root of unity. Their center gives the zero of $a$ and $e^3$ fixes the constant relative to the cube of its leading coefficient. Weierstrass scaling removes the remaining scalar. Thus the support determines the surface, with only the $I_9$ distinguished if present. Normalized support is $\{\infty,1,\omega,\omega^2\}$. Its cross-ratio is equianharmonic, so the holomorphic permutations form $A_4$ by the cross-ratio test. Conjugation induces a transposition, hence each odd permutation is realized antiholomorphically.

**Types $4422,42222$.** Full two-torsion gives $y^2=x(x-p)(x-q)$ with quadratics $p,q$ without common roots by semistability. The three fibers over $0,1,\infty$ of the degree-two map $r=p/q$ give the bad points with indices twice the local degrees. Permuting the three values amounts to relabeling the cubic roots and the common scalar is absorbed by scaling. In $4422$ put the two ramification points at zero and infinity and relabel the target. Then $r=t^2$ after rescaling and the simple preimages are $\pm1$, giving a real model with real support. In $42222$ the deck involution fixes the unique $I_4$ and swaps the other four points in pairs. Conversely the support and involution determine the model. The doubled fixed point on the support prescribes the pole divisor, one exchanged pair the zeros and the other the fiber over one.

**Types $8211,5511$.** Both have real models with all four points real. In $8211$ the order-two section must meet the nonidentity component only at $I_8$ by the height formula. Put $I_8$ at infinity and $I_2$ at zero. Then $b$ is constant and $a^2-4b$ has a double zero at zero. Normalize $b=1$, $a(0)=2$. Rescaling the coordinate gives $a=2-4t^2$, with remaining points $\pm1$. In $5511$ use a point of order five. Translate it to $(0,0)$, shear its nonvertical tangent to $y=0$ and scale to Tate form

$$
y^2+(1-d)xy-by=x^3-bx^2 .
$$

The coefficients of $x^2$ and $y$ before scaling are nonzero by nonflexion and smoothness, and scaling makes them equal. The double and triple are $(b,bd)$ and $(d,b-d)$, so $d=b$. The discriminant is $b^5(b^2-11b-1)$ and $c_4=(b^2-6b+1)^2+24b(1-b)$ is coprime to it. Thus $j$ has degree twelve in $b$, already its full degree on the base by the pole orders. Hence $b$ is a coordinate and all four bad values, including infinity, are real.

## A common conjugation

An anti-Möbius map preserving the determining data identifies the generic curve with its conjugate over that base change by the uniqueness arguments above. It suffices to find one such map for both factors.

* **Isogenous row.** Each four-point support is either equianharmonic or real in a suitable coordinate. For $6321$ normalize the three determining points to $0,1,\infty$. Conjugation gives an isomorphic model by uniqueness, so the remaining point is real too. The equianharmonic and real alternatives have respectively nonreal and real cross-ratio and cannot coincide. In the real case the coordinate change between the two normalized bases takes three distinct real points to real points and is real. In the equianharmonic case at most two points are distinguished by an $I_9$. Transpose two of the others.
* **Three common points, $\delta=0$.** Both surfaces must be $6321$ by the unmatched and projectivity restrictions. Normalize the three common points to $0,1,\infty$ and use ordinary conjugation.
* **Four common points, $\delta=0$.** The first surface is $4422$ or $3333$, the second $43221$ or $33321$. In $4422$ use its real coordinate. In $3333$ transpose two equal-index common fibers of the second surface. The marked uniqueness for the second surface uses only the four common points, so the unmatched $I_1$ imposes no further constraint.
* **Five common points, $\delta=0$.** Both surfaces are $42222$. Their deck involutions must differ since equal involutions give isomorphic generic curves. They generate a finite dihedral group acting faithfully on the five points. Each involution is a double transposition there, so their product has order $m=2,3$ or $5$. Normalize the product to $t\mapsto\zeta_m t$ and one involution to $t\mapsto1/t$. Indeed the latter exchanges the two fixed points of the product, since otherwise it would be the unique diagonal involution and the other generator would be trivial or identical. Order two gives only even-sized orbits, impossible. For $m=3$ the set is $\{0,\infty\}$ and one rotation orbit of size three. For $m=5$ it is one rotation orbit of size five. In either case the nonpolar orbit is $t^m=\pm1$ by inversion symmetry. The map $t\mapsto1/\overline t$ preserves the set and commutes with both involutions, as required.

The two generic identifications over a common base map give a birational map $X\dashrightarrow\overline X$. No compatible choice of small resolutions is required. Resolve the graph by a smooth projective variety. Each projection induces a surjection on integral third homology by Poincaré duality and the degree-one projection formula. The two pulled-back volume forms span the same line by birational invariance of holomorphic top forms. Consequently the integral period lattice and its conjugate are homothetic. Rigidity gives a rank-two lattice in $\mathbb C$ and hence real $j$. A mere isogeny between the two period tori would not suffice for this step.

## Allowing additive fibers on one side at a time

**Extension.** The claim still holds if both surfaces have reduced fibers and **at each base point at most one surface has additive reduction**. Thus the allowed singular types are $I_n$, II, III, IV, subject to that condition and the original smooth projective small resolution hypothesis.

Let $u$ now be the sum of the *Euler numbers* of the unmatched singular fibers. Let $k$ count common bad points with one additive fiber. For each surface let $a_i$ count additive fibers. Since the component count at a reduced additive fiber is its Euler number minus one, Shioda–Tate gives rank $s_i+a_i-4$. A common II with $I_n$ is excluded by the local factorial singularity. For III or IV with $I_n$ the resolved local contribution to the Euler number of the whole fiber is twice the product of the component counts. Indeed each of the $n$ singularities contributes an increment one or two to $3n$ or $4n$, respectively, as in [Kapustka–Kapustka, §1, Propositions 1.1–1.2 and the calculation following](https://arxiv.org/pdf/0802.3760). The common $I_1$ exclusion for $\delta=0$ applies unchanged, since the other side is reduced. Applying the preceding Picard calculation gives
$$
h^{2,1}=c+k+u+\delta-5.
$$
Equivalently one subtracts from $19+\delta$ the sum of the two component counts minus one at each common point. These calculations also follow by computing on the stated local small resolutions, using crepant invariance for projective resolutions when needed.

For this extension do not assume at the outset that the two $j$-functions have poles. If $\delta>0$, isogenous generic fibers have the same good places and the same distinction between potentially good and multiplicative reduction, by the isomorphism of their rational Tate modules and the monodromy criterion. Thus both surfaces are semistable, already treated. Otherwise
$$
 8\le s_1+a_1+s_2+a_2\le 2c+k+u=5+c.
$$
Here an unmatched additive fiber contributes two to the middle expression and at least two to $u$. Hence $c\ge3$. If $c=5$ all fibers are semistable. With $c=4$ and $k=0$ the only unmatched contribution is an $I_1$, so this too is covered.

We use the elementary bound that at an additive fiber in characteristic zero the torsion injects into the component group. The formal kernel has no torsion and the smooth identity component is additive. The fiber component group has order $1,2,3$ in types II, III, IV respectively [SS, Lemma 7.8]. If $c=3$ equality holds throughout and each surface has $s_i+a_i=4$. Its single extra contribution beyond the three common points must be either one unmatched $I_1$ or one common additive fiber. A common III or IV would give a rank-zero surface with two multiplicative indices $m,n\ge2$. The square of the torsion order would then be $2mn$ or $3mn$ by the discriminants of $A_1$ or $A_2$, larger than $2^2$ or $3^2$ respectively. Thus this case adds nothing.

It remains to consider $c=4,k=1,u=0$. One surface is $4422$ or $3333$. The other has rank one, one III or IV and three multiplicative fibers of index at least two. At III the alternatives are $522,432,333$, and at IV they are $422,332$. In the determinant divisibility test above include the additive component group order as another factor and in the lcm. This works since the nonzero local height corrections are $1/2$ for III and $2/3$ for IV [SS, Table 4]. The required divisors of $|T|^2$ are respectively $4,4,9$ and $4,9$. The torsion bound excludes III with $333$ and IV with $422$. In III with $522$, the order-two section would have correction at most $1/2+1/2+1/2$, impossible.

* In III with $432$ the order-two section has nonzero component at III, $I_4$ and $I_2$, by the height formula. In the displayed order-two equation $b$ vanishes to orders $2,1$ at $I_4,I_2$. The remaining simple zero is at III, where $a$ also vanishes by additive reduction. At $I_3$ the factor $a^2-4b$ vanishes triply. The same square-root interpolation proves marked uniqueness. In fact this support is real in an appropriate coordinate. Put $I_3,I_4,I_2$ at $\infty,0,1$ and III at $\lambda$. Normalize $b=t^2(t-1)(t-\lambda)$. Triple vanishing at infinity forces
  $a=2t^2-(1+\lambda)t-(1-\lambda)^2/4$
  up to sign, by cancelling the top three coefficients. Then $4a(\lambda)=(3\lambda+1)(\lambda-1)$, so $\lambda=-1/3$. Its cross-ratio orbit $\{-1/3,-3,4/3,3/4,4,1/4\}$ is neither equianharmonic nor harmonic. Thus it matches neither $3333$ nor $4422$.
* In IV with $332$ the order-three section has nonzero component at IV and at both $I_3$ by height. In the order-three equation $b$ has simple zeros there. At $I_2$ the factor $a^3-27b$ vanishes doubly, so cube-root interpolation again proves marked uniqueness. Put IV at infinity and the two $I_3$ at zero and one. Then $a$ is constant since it vanishes at infinity as a section of weight one. Normalize $b=-4t(t-1)$. The double root forces $a^3=27$ and $I_2$ at $1/2$, giving harmonic support.

In both arguments the torsion section is disjoint from the origin since the available corrections sum to exactly two. At the additive place the section reduces to the singular point of the Weierstrass cubic, forcing $b=0$. Its multiplicity also follows by degrees. Thus only IV with $332$ against $4422$ can occur. Both have real normalizations with every bad point real. Any matching is then real since it takes three real points to three real points. This gives the common conjugation. $\square$

**A concrete mixed example.** Take the relatively minimal surfaces defined by
$$
 y^2+3xy-4t(t-1)y=x^3,\qquad
 v^2=u(u-1)\big(u-(2t-1)^2\big).
$$
The first has discriminant proportional to $t^3(t-1)^3(2t-1)^2$, with order four at infinity, where $c_4$ has order two. The second has discriminant proportional to $(2t-1)^4t^2(t-1)^2$ and a multiplicative fiber of index four at infinity. Here one uses the degree-one fundamental line bundle, so $c_4$ and $\Delta$ homogenize to degrees four and twelve. The minimal models with section are rational elliptic surfaces. At $0,1,1/2,\infty$ the component counts are $(3,3,2,3)$ and $(2,2,4,4)$. The reduction types at infinity exclude an isogeny. Kapustka–Kapustka Proposition 1.2 gives a projective small resolution. Then $h^{2,1}=0$ and $h^{1,1}=32$ by the formulas above. This illustrates the theorem without claiming a new threefold.

## Attribution and scope

The fiber-product construction, Hodge calculations and elliptic-surface lists are classical. The argument here assembles a common conjugation for the marked pair and checks the integral period consequence. A targeted search for prior work on rigid fiber products and real periods located related constructions and classification results. It cannot certify priority for this consequence. No assertion is made about nonprojective resolutions, simultaneous additive fibers, nonreduced fibers, or the general rigid case.

* C. Schoen, [On fiber products of rational elliptic surfaces with section](https://doi.org/10.1007/BF01215188), Math. Z. 197 (1988), 177–199.
* G. Kapustka and M. Kapustka, [Fiber products of elliptic surfaces with section and associated Kummer fibrations](https://arxiv.org/abs/0802.3760), on reduced fibers and Hodge numbers.
* S. Cynk and M. Schütt, [Non-liftable Calabi–Yau spaces](https://doi.org/10.1007/s11512-010-0130-4), Ark. Mat. 50 (2012), 23–40, especially p. 29, (4) and Proposition 3.1.
* A. Beauville, *Les familles stables de courbes elliptiques sur* $\mathbb P^1$ *admettant quatre fibres singulières*, C. R. Acad. Sci. Paris 294 (1982), 657–660.
* [SS] M. Schütt and T. Shioda, [Elliptic surfaces](https://arxiv.org/pdf/0907.0298), in particular Corollaries 6.13 and 7.5, §§8–10, Proposition 10.4, §§11.8–11.10, Table 4 and (22).

[Exact checks](check_g21_extensions.py) · [Audit and priorities](g21-extension.md)
