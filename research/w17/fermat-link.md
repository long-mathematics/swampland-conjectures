# An obstruction from the Fermat link over a free five-sphere

**29 December 2026.** The [screened three-sphere example](zero-winding.md) does not require its individually based meridians to form a geometric system in cyclic order. Here we keep this freedom and go up one free complex coordinate. The obstruction comes from fifth roots of differences of positions, including the case where these roots need extra covers near fourfold collisions.

## 1. Statement and hypotheses

Let $G=C_5$ act on $M=S^5\subset\mathbb C^3$ by scalar multiplication by $\zeta=\exp(2\pi i/5)$. Use a fixed external disk and five continuous interior positions $p_i$ satisfying $p_i(\zeta s)=p_{i+1}(s)$. Assume the following.

* The regular set $U$ of pairwise distinct positions is connected. Every parameter has arbitrarily small open neighborhoods whose intersections with $U$ are nonempty and connected. There is **no common position of all five**.
* Use [flat affine transport off the graphs](collision-test.md#1-the-family-and-the-local-equations) with the original boundary longitude $g$. One positive meridian has linear shear $T_b$ for the [unfluxed normal](rr-link.md#2-a-parent-flux-and-one-unfluxed-sheet). The others have the transported shears. Orient the cyclic comparison as in the braid test. We impose **no** simultaneous cyclic tuple on the translations, no restriction on RR translations, and no particular braid for the circuit to the next sheet.
* On the circuit obtained by a path in $U$ to its translate, use the [extended NS bundle and return flux](total-clutch.md#1-real-periods-around-the-strands). Thus $Jy=N\widehat z$ is the real filled NS flux of the northern disk, where $N=\sum_{i=0}^4 R^i$ and $\widehat z$ lifts the NS translation of the chosen meridian. The exterior product $P$ has graph lift $v$, and the total flux $c=v-y$ is in $E^*\setminus\Lambda$. This last condition is the nonordinary total class required in the [relative charge model](rr-link.md#4-the-physical-sphere).

**Theorem.** The order of $P$ is infinite or divisible by five. In particular the [right rotation](symmetry.md#2-no-bounded-denominator-hypothesis), if it preserves physical readings, supplies the required magnetic subgroup in the finite case and a dense subgroup in the infinite case. The assumptions about the physical realization of the family, endability and electric spectrum have not been established.

The graph lift is available because the linear shears sum to zero and the product is fixed by $g$. The NS periods in the third hypothesis use only abelian transport of the NS part on the circuit. They do not require the based meridians to be the exact cyclic translates of one another. At a regular fiber label them so that their NS translations and shears are $R^i z$ and $T_{S_-^i b}$. This follows by transporting individual meridians around the circuit. The induced braid can conjugate one by words in the others, which changes only its RR translation.

## 2. A small space of possible winding residues

Suppose $P$ has finite order $d$ prime to five. Then $dv\in\Lambda$, whence
$$
                   dy\in A,\qquad \pi(dy)=(0,f)^t,\quad f\ne0
$$
in the [total flux coordinates](total-clutch.md#3-the-obstruction). On loops of $U$ the pair windings $l_{ij}$ have to stabilize each meridian by flatness at the boundary basepoint. The commutators depend only on the NS translations and shears. Thus the row equations in the [missing-label test](missing-label.md#1-what-a-stabilizing-braid-can-do) hold. In applying the test use $z'=d\widehat z$. The all-one row on $z'$ is integral because $Nz'=Jdy$ is integral. This deals with the possibility that the all-one row for the original real lift was not integral.

For clarity, a nonconstant row modulo five gives the two-block matrix $\mathcal D$ from (3) of that test after subtracting a constant. Its rank is eight, six or four modulo five. The 150 lift checks there show that a solution has denominator at five at most five, with no factor of five at rank eight. At rank eight $\pi(dy)=0$ since $N\mathbb Z^8=J(5A^*)$. At rank six the matrix
$$
                     L=\frac15
                \binom{\rho^t C}{m^t C}N_{\rm top}
$$
takes the residual kernel to the line of $(2,1)^t$. Here $C$ is the Cartan matrix and $N_{\rm top}$ consists of the first four rows of $N$. Indeed $L$ is integral and $\pi(dy)=L(5z')\bmod5$, reducing rational entries with unit denominators at five. The [finite check](checks/fermat_link.py) tests all five rank-six kernels. Both ranks contradict $\pi(dy)=(0,f)^t$.

The rank-four alternative gives affine rows. By symmetry of winding and the [support calculation](missing-label.md#2-the-remaining-possibility), every loop therefore has
$$
                    l_{ij}=a+b'(i+j)+c'ij\bmod5 .                  \tag{1}
$$
Locally about a parameter, nonzero residues are possible only where four labels agree. Omitting $e$, they are multiples of $(i-e)(j-e)$. These possibilities cannot just be discarded. The script gives an admissible NS residue satisfying all five of those local stabilizer tests.

## 3. Separating the branch regions

Let $D_e$ be the closed set where the four positions other than $e$ coincide. These five sets are disjoint. Put
$$
                z_i=p_i-p_{i+1},\qquad
                Q_{ie}=(i-e)(i+1-e)\bmod5 .
$$
Here $z_i$ is a complex difference of positions, distinct from the NS lift used in §2. We claim there are cyclically permuted classes $h_e\in H^1(M\setminus D_e,\mathbb F_5)$ such that the winding classes on $U$ satisfy
$$
                  [\arg z_i]=\sum_e Q_{ie} h_e|_U .                 \tag{2}
$$
In this formula an argument class is measured in turns modulo five.

In fact for $j:U\hookrightarrow M$, local connectedness in the stated sense gives $j_*\underline{\mathbb F}_5=\underline{\mathbb F}_5$. The [Leray argument](missing-label.md#4-the-same-circuit-computed-near-the-collisions) applies because $H^1(M)=H^2(M)=0$ with these coefficients. It identifies $H^1(U)$ with the space of global sections of $R^1j_*\underline{\mathbb F}_5$. At a germ the vector of all pair windings is zero off the $D_e$, and on $D_e$ has the unique scalar coefficient of the line in §2. Project onto that coefficient on disjoint neighborhoods of the $D_e$ chosen by cyclic shifts, and use zero elsewhere. The sections glue because the original germs vanish off the closed sets. The resulting five classes on $U$ extend uniquely to $M\setminus D_e$ respectively, by the low-degree exact sequence for $j$ restricted to that open set, since their germs there are zero. This proves (2).

Set $K=(C_5)^5$ with one factor for each $e$, and let $G$ permute the factors by the deck permutation on labels. For each $h_e$ take its principal $C_5$ cover on $M\setminus D_e$, completing over $D_e$ with a single point per fiber. Near such a point take inverse images of base neighborhoods as a neighborhood basis. This is a compact Hausdorff space, since distinct points are separated either downstairs or on the covering locus, and neighborhoods covering the compact closed set leave only a compact subset of the covering locus downstairs. Take the fiber product $X$ of the five completed covers over $M$. Make $G$ act by using translates of a single cover, with the cyclic identification after five shifts. The group $K\rtimes G$ acts on $X$. Over $M\setminus\bigcup_e D_e$ the map is a principal $K$ cover. No simple branching geometry is assumed.

On $\mathbb C^5$ let $K$ multiply entry $i$ by $\zeta^{\sum_e Q_{ie}k_e}$ for $k\in K$, and let $G$ permute entries compatibly. Equation (2) supplies a $K$-equivariant fifth root $v_i$ of $z_i$ over the inverse image of $U$. Indeed the principal cover of fifth roots is the associated cover for that character, by equality of monodromies. Choose the roots as translates of the first one. They extend over $X$.

* Where $z_i=0$, set $v_i=0$ and use $|v_i|=|z_i|^{1/5}$.
* Where $z_i\ne0$, all covers in the character with nonzero coefficient are locally ordinary covers. In fact a missing label $e$ at such a point would have to be $i$ or $i+1$, and in both cases $Q_{ie}=0$. The root is independent of that factor. Trivialize the contributing covers and choose a continuous local fifth root of the nonzero difference downstairs. On each such sheet the ratio to this local choice is locally constant on the regular set. Arbitrarily small neighborhoods with connected regular parts give unique continuous extensions.

Since the positions are never all equal, normalization to length one now gives a $K\rtimes G$-map
$$
      X\longrightarrow \mathcal F=
           \left\{v\in S^9\subset\mathbb C^5:\sum_i v_i^5=0\right\}. \tag{3}
$$
The equation follows by telescoping. We prove that this map is impossible.

## 4. An integral cycle away from the Fermat link

The argument from here on uses integral cohomology. Write $L=K\rtimes G$ and $H^*_L$ for Borel equivariant cohomology, the cohomology of $EL\times_L(-)$. We construct
$$
             \Omega\in H^4(BL,\mathbb Z),\qquad
             \Omega|_{\mathcal F}=0\text{ in }H^4_L(\mathcal F),
             \qquad \Omega|_{BG}\ne0 .                              \tag{4}
$$

We give the cycle directly. For related simplex cycles on affine Fermat varieties see [Looijenga, §2, on Pham's calculation](https://webspace.science.uu.nl/~looij101/fermatperiod4.pdf#page=5). Only the following construction on the sphere is used here.

For every $a\in\mathbb F_5^5$ take the oriented piece
$$
    v_i=e^{i_{\mathbb C}t}\zeta^{a_i}r_i,\qquad
    r_i\ge0,\quad\sum_i r_i^2=1,\qquad 0\le t\le 2\pi/5 ,
$$
oriented by the interval and the ordered spherical orthant, where $i_{\mathbb C}=\sqrt{-1}$. Give it coefficient
$$
           {\bf1}_{\sum a_i=0}-{\bf1}_{\sum a_i=1}
           \quad\text{with sums in }\mathbb F_5 .
$$
The interval ends cancel by increasing every $a_i$ by one. On a side $r_i=0$ the five coefficients obtained by varying $a_i$ sum to zero with the same face orientation. These pieces give an integral 5-cycle. Its compact support $J_0$ is disjoint from $\mathcal F$, since all the nonzero fifth powers have the same phase. The cycle is $L$-invariant. The permutation is even and $\sum_i Q_{ie}=0$ for every $e$. Both operations preserve the coefficient and orientation.

Here are details of the equivariant lift. The support is a finite polyhedron up to homeomorphism. Use the orthants glued along the indicated faces, with the ends identified by simultaneous shift. There are no further identifications, since any nonzero entry determines $t$ modulo $2\pi/5$. By [Alexander duality with supports](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=264) the relative groups $H^q(S^9,S^9\setminus J_0)$ vanish for $q<4$ and the degree-four group is $H_5(J_0)$. The sphere action preserves orientation. In the relative Borel spectral sequence the invariant cycle therefore lifts uniquely in degree four. Indeed the term of bidegree $(0,4)$ has no incoming differentials and all outgoing targets vanish. Map the lift into $H^4_L(S^9)=H^4(BL)$, using that the sphere has no positive cohomology below nine. This is $\Omega$. Its support gives the vanishing in (4).

At the $G$-fixed point $(1,\ldots,1)/\sqrt5$ the support is smooth with multiplicity one. Locally it is the positive real sphere patch times the common phase. Its normal representation is the imaginary copy of the real sum-zero five-tuples. The equivariant class there is the Thom class up to sign by the same relative calculation on a small invariant ball. At the point it restricts to the Euler class of that normal representation. The real representation is the sum of the two rotation planes of weights one and two, so this Euler class is $\pm2u^2\ne0$ for the generator $u\in H^2(BG,\mathbb Z)$, with $H^*(BG,\mathbb Z)=\mathbb Z[u]/(5u)$. This proves (4).

If all the necessary fifth roots already exist downstairs on $M$, this alone finishes the proof. The map would be $G$-equivariant, while $H^4(BG)\to H^4_G(S^5)$ is injective by the sphere spectral sequence. To treat the fourfold windings we need that the obstruction survives the extra covers.

## 5. Why the transfer cannot remove the obstruction

We spell out the low-degree argument, including the potential torsion term. Use singular cohomology. Let $EK$ be the product of five contractible free $C_5$ spaces, permuted by $G$, and form
$$
             Y=EK\times_K X,\qquad B=BK=(BC_5)^5 .
$$
Both have $G$ actions. The equivariant map $Y\to B$ induces $Y_{hG}\to B_{hG}$, where the subscript denotes a Borel construction. These are models for $X_{hL}\to BL$, since $EG\times EK$ is free and contractible for $L$. The space $Y$ is path connected. Paths downstairs lift in each completed cover by lifting on the open intervals off the branch set and using the unique points over it. Continuity at all remaining times follows from the neighborhood definition. The fibers of $Y\to M$ are path connected since they are quotients of $EK$.

Call a $G$-module induced here if it is a direct sum of five copies of an abelian group with the cyclic permutation action. For such a module $A$ the invariants are the norms, the kernel of the norm is $(1-\sigma)A$ for a generator $\sigma$, and $H^i(G,A)=0$ for $i>0$. These follow by the sum of coordinates and the successive-difference formula, using the periodic resolution with maps $1-\sigma$ and the norm. No division by five is involved.

**Low-degree observation.** For a path-connected $G$-space $T$ with $H^i(T)$ induced for $1\le i\le3$, the map
$$
                      H^4(BG)\longrightarrow H^4_G(T)
$$
is injective and its image is the kernel of restriction to $H^4(T)$. Indeed in the spectral sequence $H^p(G,H^q(T))$ the three mixed terms of total degree four vanish. The only remaining possible differential into $(4,0)$ is from $(0,3)$. All invariants there are norms, hence lift by [transfer](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=329) along $EG\times T\to T_{hG}$. The differential is zero. We use that restriction after transfer is the sum of translates and that transfer kills differences of translates. Both follow by summing over the five lifts of each simplex.

**For $B$.** The groups $H^i(B)$ for $1\le i\le4$ are induced. Split the cohomology by the commuting idempotents that replace a coordinate by its basepoint. A summand with support on all five factors is zero below degree five, as seen on the product cellular cochains with one vertex in each factor. The empty support contributes only in degree zero. Every other subset of factors has a free orbit. These positive-degree groups are torsion, for instance by transfer from $EK$.

**For $Y$.** The groups $H^i(Y)$ for $1\le i\le3$ are induced, as is the torsion subgroup of $H^4(Y)$. To see this, for an open $V\subset M$ take the cochain mapping cone of
$$
          C^*(V)\longrightarrow C^*(Y|_V),\qquad
                  Y|_V=(Y\to M)^{-1}(V),
$$
with the convention that the resulting cohomology $D^i(V)$ fits into
$$
          H^i(V)\to H^i(Y|_V)\to D^i(V)\to H^{i+1}(V).
$$
The cone satisfies Mayer–Vietoris for open covers by applying it to the two cochain complexes and their map. Equivalently use cochains on small simplices for both covers, for which the two short exact sequences give a short exact sequence of cones.

Off the $D_e$ the projection is a locally trivial bundle with contractible fiber $EK$, so the cone there is acyclic. Cover $M$ by this open complement and the union of disjoint open neighborhoods of the $D_e$, permuted freely. The intersection also has acyclic cone. Consequently $D^i(M)$ is the direct sum of the five neighborhood groups and is induced. As $M=S^5$, in degrees one through three these are exactly $H^i(Y)$. In degree four $H^4(Y)$ injects into $D^4(M)$ with torsion-free cokernel, a subgroup of $H^5(S^5)=\mathbb Z$. Its torsion subgroup is therefore the entire torsion subgroup of $D^4(M)$, still induced. This step does not assume that a branch locus has torsion-free cohomology.

**Conclusion.** Regard $\Omega$ as a class on $B_{hG}$. Its restriction to $B$ is an invariant in the induced module $H^4(B)$, so is the norm of some $a\in H^4(B)$. By the low-degree observation,
$$
                       \Omega=\operatorname{tr}(a)+\operatorname{inf}(\lambda)
                       \quad\text{for }\lambda\in H^4(BG).
$$
Here inflation means pullback from $BG$. The restriction to the section given by the diagonal basepoint in $B$ kills the transfer term, by naturality and $H^4(\mathrm{pt})=0$. That basepoint lifts to a $G$-fixed point of $EK$, so the section gives the subgroup $G\subset L$. Thus $\lambda=\pm2u^2$ by (4).

If (3) existed, $\Omega$ would pull back to zero on $Y_{hG}$. Restricting to $Y$ would imply that the image $a_Y$ of $a$ has norm zero. It is torsion, and $H^4(Y)_{\rm tors}$ is induced. Thus $a_Y$ is a difference of translates and has zero transfer. By naturality the entire transfer term in the last display pulls back to zero. The remaining term is the nonzero inflation of $\lambda$ by the low-degree observation for $Y$. This contradiction proves the theorem.

## 6. Scope and checks

The dimension change is essential. The [three-sphere countermodel](zero-winding.md) meets the other conditions, including the full flux class, but has zero exterior reading. Conversely full coincidence is not excluded by a general demand for more parameters. Over the free nine-sphere there must be such a coincidence for **any** five positions in a fixed disk cycled this way. Subtract the mean. A nowhere-zero centered configuration would give an equivariant map to the unit sphere of the reduced complex regular representation, whose real dimension as a vector space is eight. Its Euler class $24u^4$ is nonzero on $S^9/G$ by the sphere spectral sequence. At dimension seven the two unit spheres have equal dimension. Indeed a map exists in that dimension by mapping the four complex coordinates to their respective powers one through four in the four character spaces, then normalizing. This last map concerns positions alone.

The [script](checks/fermat_link.py) checks the row restrictions, the coefficients at collisions, the 1,250 signed cycle pieces with all 3,125 side-face sums, and the cyclic orbit and norm calculations. The topological arguments, including the mapping-cone and transfer steps, are proofs in the text. Applying this to W17 still requires actual physical defects, an appropriate family and control of the passing electric sites.
