# The five-sphere obstruction for all nonzero induced labels

**29 December 2026.** Consider the [free five-sphere problem](fermat-link.md#1-statement-and-hypotheses). Keep its hypotheses on the positions, flat transport, NS extension and total class. Replace the specified shear $b$ by **any** integral odd shear
$$
       [h]=r[b]+\ell[k],\qquad r\ne0\bmod5 .
$$

**Theorem.** The exterior reading $P$ has infinite order or order divisible by five.

This includes the exceptional fifth of the shear residues in the [single-circuit criterion](shear-criterion.md). The main difficulty is that some exceptional displacements allow pair winding concentrated on just three coincident positions. We use two triples sharing one index. Their full coincidence sets are disjoint. The angular classes supported there give an obstruction on a space of roots. We then compare that space with the ordinary quotient, taking account of the places where the root action has stabilizers.

The result allows arbitrary RR translations and geometric meridian paths compatible with flat transport. The physical existence of this parameter family, its endability and the electric spectrum are separate issues.

## 1. Reduction to weighted circulations

Let $M=S^5$ carry the free scalar action of $G=C_5$ by $\zeta=\exp(2\pi\mathrm i/5)$. The five positions in a fixed complex disk satisfy $p_i(\zeta s)=p_{i+1}(s)$, with no simultaneous coincidence of all five. The regular locus $M_0$ is connected and every parameter has arbitrarily small neighborhoods meeting $M_0$ in a nonempty connected set. We use the [real NS periods](total-clutch.md#1-real-periods-around-the-strands) on a path in $M_0$ to a translate. Use the orientation in which this circuit acts by the prescribed longitude $g$.

Suppose that $P$ has finite order $d$ prime to five. Use $s_0=dy\in A$, $\eta=dz$ and $S=S_+$ in the [circuit notation](circuit-flux.md#1-reduction-of-the-braid). Write $Y_0=1-S$ and work on the even-form torus. Set
$$
       u=U\eta,\qquad w=(U+V)\eta=c(Js_0)Z_-h .
$$
Here $w$ denotes a torus element, distinct from the integral shift in the frame. It satisfies $Y_0 w=0$. In the [pure fixed coordinates](total-clutch.md#3-the-obstruction), $\pi(s_0)=(0,f)^t$ with $f\ne0$, and the first coordinate of $w$ is $2rf\ne0$. In particular $w$ has order five and its span meets $\langle[m]\rangle$ only at zero. The circuit with fifth-power windings $n_1,n_2$ satisfies
$$
                (n_1-n_2)u+n_2 w\ \in\ \langle[m]\rangle              \tag{1}
$$
since the total class is in $E^*\setminus\Lambda$.

For every loop of $M_0$ the pair windings $l_{ij}=l_{ji}$ stabilize the meridian images by flatness, as in the [earlier argument](fermat-link.md#2-a-small-space-of-possible-winding-residues). In row $i$ take the four entries at cyclic distances $1,2,3,4$ and subtract the fourth, leaving $(a,b,c,0)$. The all-one row on $\eta$ is integral. The [row identity](circuit-flux.md#4-extension-of-the-five-sphere-proof) gives
$$
     F(S)u+(c-bS^2)w=0,\qquad F(Z)=-c-aZ+(b-a)Z^2 .                  \tag{2}
$$

We recall two ways to finish. If all rows are affine in the moving label modulo five, the [missing-label argument and Fermat link](fermat-link.md#3-separating-the-branch-regions) apply. If one cyclic distance has zero winding modulo five locally at every parameter, all five corresponding differences have continuous fifth roots on $M$, chosen by cyclic translation. Indeed each winding class on $M_0$ with zero germs extends to $H^1(M,\mathbb F_5)=0$ by the [low-degree argument](missing-label.md#4-the-same-circuit-computed-near-the-collisions). Extend a root by zero on zeros and by local choices elsewhere using the connected regular parts. The five differences sum to zero and cannot all vanish. Their roots give the impossible map to the [Fermat link](fermat-link.md#4-an-integral-cycle-away-from-the-fermat-link).

If all rows on all loops were constant modulo five, symmetry would make all ten windings equal and hence locally zero. We may therefore assume some loop has a row nonconstant modulo five. Equation (2) implies $Y_0F(S)u=0$. Since $F\bmod5$ is nonzero and $\deg F\le2$, this endomorphism is invertible on the rational vector space by the minimal polynomial $\Phi_5$. Hence $u$ is torsion. Replace $u$ by its five-primary part in (1) and (2). As in the [cyclotomic calculation](circuit-flux.md#4-extension-of-the-five-sphere-proof), $F(S)$ on five-primary torsion is a unit times $Y_0^j$ for the multiplicity $j\le2$ of the root one modulo five. Thus $Y_0^3u=0$ and $5u=0$.

* If $Y_0^2u\ne0$, applying $Y_0$ to (2) forces $F(1)=F'(1)=0$ modulo five on every row. These are the affine rows.
* If $Y_0^2u=0$ and $Y_0u\ne0$, we have $F(1)=0$ and $-F'(1)Y_0u+(c-b)w=0$. Independence of $Y_0u$ and $w$ again gives affine rows. Otherwise $w=\lambda Y_0u$ with $\lambda\ne0$. The two equations are $-c+b-2a=0$ and $3a-2b+\lambda(c-b)=0$. For each of the four nonzero $\lambda$ the symmetric ten-edge solution space has dimension two, with no nonzero vector supported inside the blocks of any proper partition. The [check](checks/triangle_flows.py) stacks these two rows at each index, then imposes zeros between blocks for each of the 51 partitions. Locally only edges inside coincident blocks can wind, so all germs vanish.
* Suppose $Y_0u=0$. If $u,w$ are independent then $F(1)=c-b=0$ and $a=0$. The two entries at opposite offsets in each row agree. By symmetry each distance has a constant winding along its five-cycle, hence locally zero. Otherwise $u=x w$ for $x\in\mathbb F_5$.

In this last case the four commutators on $\eta$, on taking five-primary parts, have coefficients
$$
         (\alpha,\beta,-\beta,-\alpha)
             =\left(-x,\frac{x-1}{2},-\frac{x-1}{2},x\right)
$$
on $w$. This follows from $C_1=-Su$, $C_4=u$ and $(1+S)C_2=S^2(u-w)$ in the torus, with $1+S$ unimodular. If one weight is zero, the other five-cycle has constant winding by the row equations and again gives the contradiction. Otherwise put $t=\beta/\alpha$. Since $\alpha+2\beta=-1$, the possibilities are $t=1,3,4$. By (1) and the independence of $w$ from $[m]$,
$$
                         n_1+2t n_2=0\bmod5 .                       \tag{3}
$$

For the rest of the proof coefficients are in $\mathbb F_5$. Define $g_{ij}$ by the list $1,t,-t,-1$ at offsets $j-i=1,2,3,4$. The pure winding vectors lie in
$$
     K=\left\{l\in\mathbb F_5^{10}:\sum_{j\ne i}g_{ij}l_{ij}=0
                                           \text{ for all }i\right\}. \tag{4}
$$
This is the space of circulations on the complete graph after scaling the edges. In $K^*$ write $e_i=l_{i,i+1}$, $f_i=l_{i,i+2}$ as coordinate functions. Equation (4) means that
$$
                      e_i=c_0-t(f_i+f_{i-1})                       \tag{5}
$$
with $c_0$ independent of $i$. Thus the five $f_i$ and $c_0$ form a basis. The all-one vector $\mathbf1$ belongs to $K$ and $c_0(\mathbf1)=1+2t\ne0$.

## 2. A universal space of ten roots

Subtract the mean of the five positions and normalize their total squared length to one. This gives a $G$-map to the sphere $S^7$ of centered complex five-tuples. Over this sphere let $X$ consist of all fifth roots $v_{ij}$ of the ten differences $p_i-p_j$, with $v_{ji}=-v_{ij}$. The full phase group $D=\mathbb F_5^{10}$ acts by multiplying the individual roots by fifth roots of unity. Let
$$
        T=X/K,\qquad Y=EK\times_K X .
$$
Use the cyclic action on these spaces coming from the permutation of indices. We take functorial free contractible spaces for the Borel constructions. The $G$ actions on $X,T,Y$ are free since the projected action on $S^7$ is free. We may therefore use ordinary quotients by $G$ as models for their Borel constructions.

**A lift to $T$.** Over the regular locus, winding in $K$ supplies a continuous lift to $T$. A choice of initial roots can be made so this lift is equivariant. In fact, compare continuation of the initial roots along the path to a translate with the permuted roots. Their phase difference $a\in D$ has sums $n_1,n_2$ on the two five-cycles of edges, up to an overall sign, by concatenating the five translates. The orbit sums of $K$ are exactly the pairs satisfying (3) by (5). Subtract an element of $K$ from $a$ to make the two sums zero. A vector with both sums zero is a cyclic difference in $D$, which can be absorbed by changing the initial roots. The lift is equivariant everywhere on the connected regular locus by uniqueness for coverings.

This lift extends uniquely over $M$. At a collision, separate the finitely many points in the fiber of $T\to S^7$ by disjoint open sets. Compactness shows that nearby fibers lie in their union. On sufficiently small connected regular parts the lift can use only one set. Thus two distinct cluster values at a point are impossible, and compactness and density give a continuous extension. This uses no stratification of the original parameter family.

We will prove two assertions for the canonical map $Y/G\to T/G$. Write $b_G$ for a generator of $H^2(BG)$ and use the same letter for its pullbacks.
$$
 b_G^2=0\quad\text{on }Y/G,                                      \tag{6}
$$
$$
 \ker\big(H^4(T/G)\to H^4(Y/G)\big)
                         \subseteq\operatorname{tr}_G H^4(T).      \tag{7}
$$
Here $\operatorname{tr}_G$ is transfer from the fivefold cover. It follows that $b_G^2$ on $T/G$ pulls back to zero on $M/G$ since $H^4(M)=0$ and transfer is natural. But $b_G^2\ne0$ there by the cohomology of the five-dimensional lens space. This contradiction will prove the theorem. We use the cohomology of cyclic groups and its Bockstein description as in [Hatcher, Example 3E.2](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=313), and [transfer by summing lifts](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=329).

## 3. Angular classes and two disjoint triples

We explain a mod-five variant of the [cycle in the complement of the Fermat link](fermat-link.md#4-an-integral-cycle-away-from-the-fermat-link). For $k=3,5$ let $D_k=(C_5)^k$ rotate the entries of the unit sphere in $\mathbb C^k$. The locus where the nonzero fifth powers all have the same phase carries a mod-five cycle of dimension $k$. Use every piece
$$
       v_i=e^{\mathrm i s}\zeta^{a_i}r_i,\qquad
       r_i\ge0,\quad \sum r_i^2=1,\quad
       0\le s\le 2\pi/5,\qquad a\in\mathbb F_5^k
$$
with coefficient **one** and the common orientation. Interval ends are paired by simultaneous shift and the five contributions on each side sum to zero. The cycle is invariant under $D_k$ and cyclic permutation. As in the integral case the relative cohomology with this support is zero in degrees below $k-1$ by Alexander duality. The invariant class therefore lifts uniquely in that degree in the relative Borel spectral sequence. Its absolute class belongs to the cohomology of the classifying space since $k-1<2k-1$.

For $D_k$ alone this absolute class is, up to a nonzero scalar,
$$
       \Xi(x_0,\ldots,x_{k-1})
            =\bigwedge_{i=0}^{k-2}(x_i-x_{k-1})
             \quad\in H^{k-1}(BD_k),                               \tag{8}
$$
where $x_i$ are the coordinate characters of degree one. To see this, restriction to any subgroup of at most $k-2$ coordinate factors vanishes. Choose a fixed point with two inactive coordinates having different fifth-power phases. Thus only monomials involving at least $k-1$ distinct factors survive in the product cohomology. They must be exterior monomials of degree $k-1$. Cyclic symmetry gives at most the one line in (8). To see that the coefficient is a unit, keep all radii positive and constant, the last angle fixed, and let the first $k-1$ phases vary. The resulting torus modulo the first $k-1$ rotations meets the cycle transversely in one point. The free quotient computes its Borel cohomology, and the pulled-back supported class there has local multiplicity one.

For $k=5$ include the cyclic permutation group $G$. On its fixed positive diagonal point the local normal representation is the real sum-zero permutation representation. Its Euler class is $\pm2 b_G^2$ by the two rotation weights. Consequently the absolute class in $H^4(B(D_5\rtimes G))$ is
$$
             \pm2 b_G^2 + c_1\operatorname{tr}_G(x_0x_1x_2x_3)
                  \qquad(c_1\ne0).                                 \tag{9}
$$
Indeed the norm of $x_0x_1x_2x_3$ is (8), and the kernel of restriction to $BD_5$ in this degree consists of the inflated classes from $BG$. This follows from the [low-degree observation](fermat-link.md#5-why-the-transfer-cannot-remove-the-obstruction), now over $\mathbb F_5$, since all positive-degree monomials up to degree four use a proper nonempty subset of the five factors. Transfer restricts to zero at the basepoint section.

Apply (9) to the five adjacent roots, normalized to length one. They do not vanish simultaneously and their fifth powers sum to zero. The supported class pulls back to zero. By the equivariant coordinate map $K\to D_5$ and naturality of transfer, the second term on $Y/G$ becomes $c_1\operatorname{tr}_G(e_0e_1e_2e_3)$.

For a triple $A=(i,j,k)$ let $\xi_A$ be (8) on the three characters $l_{ij},l_{jk},l_{ki}$ of $K$. Its image in $H^2(Y)$ vanishes off the coincidence of those three labels. Indeed use the three normalized roots in cyclic order there and again their fifth powers sum to zero. Whenever $A\cup A'$ contains all five labels, the two triple coincidences are disjoint. Thus $\xi_A\xi_{A'}$ vanishes on $Y$ by the relative cup product.

The needed identities in $\bigwedge^4 K^*$ modulo differences of translates are
$$
                   e_0 e_1 e_2 e_3=q'\xi_A\xi_{A'} .
$$

| $t$ | $A$ | $A'$ | $q'$ |
|---:|:---:|:---:|---:|
| 1 | 012 | 034 | 2 |
| 3 | 012 | 034 | 1 |
| 4 | 013 | 024 | 3 |

These follow by substituting (5) and taking the sum of cyclic shifts on each side. Equality of these sums suffices because in the basis $f_i,c_0$ the fifteen four-element subsets have three free orbits, with the reordering signs absorbed by translating one initial monomial. The [script](checks/triangle_flows.py) checks the signed exterior identities. Transfer kills differences, so the transfer in (9) vanishes on $Y/G$. This proves (6).

## 4. Where the ordinary quotient differs from the Borel construction

We now prove (7). For a subspace $V\subset T$ let $D^j(V)$ be the cohomology of the cochain cone of $C^*(V)\to C^*(Y|_V)$, with convention
$$
          H^j(V)\to H^j(Y|_V)\to D^j(V)\to H^{j+1}(V).
$$
Use $D^j_G(V)$ for the same construction on the two quotients by $G$ when $V$ is invariant. These groups admit Mayer–Vietoris and transfer, commuting with the boundary maps, by the same cochain constructions as for the [disjoint branches](fermat-link.md#5-why-the-transfer-cannot-remove-the-obstruction).

At a configuration the stabilizer of a root tuple under $K$ consists of flows on its zero edges. It is zero when each coincidence block has size at most two. On a triple $A$ it is the line $L_A$ of flows around the triangle, even in the presence of a separate pair. On a set $B$ of four coincident labels it is the three-dimensional cycle space $H_B$ of the four-label graph. There is no fivefold position on the centered sphere.

Let $Z\subset T$ be the locus of at least a triple. Restriction to $Z$ gives isomorphisms on both cone groups. One way to see this is to use the cells of $S^7$ given by the two weak orderings of the real and imaginary parts of the positions. These are the spherical faces of the fan obtained by comparing every pair in both coordinates. The cones are pointed on centered tuples. Each closed face lifts by finitely many choices of the roots, since every difference remains in a closed quadrant and roots extend by zero. On the open face the choices are sheets, and restrictions to lower faces merely forget roots of newly zero differences. This gives a finite cell structure on $X$ with the collision loci as subcomplexes, subdividing if needed. A nonidentity deck permutation fixes no base cell setwise, since invariant weak orders would each have to be constant. Off the triple subcomplex the cells are free for $K$, also for $K\rtimes G$. On these relative cells the Borel map to the ordinary quotient adds a contractible factor. The relative cohomology comparison is an isomorphism by cell filtration, proving the cone assertion.

We describe $Z$ and its overlap circles more explicitly. Over a given configuration, the phases modulo $K$ before forgetting zero edges are indexed by
$$
     D/K\simeq \{d\in\mathbb F_5^5:\sum_i d_i=0\},\qquad
     d_i=\sum_{j\ne i}g_{ij}l_{ij} .
$$
A zero edge lets us vary the two corresponding entries by opposite amounts. Thus we retain only the sum on each coincidence block. The phase indices form a torsor for this quotient. The following descriptions use a choice of initial roots to give coordinates.

* For a four-label set $B$, the outside label $a$ retains just $d_a$. The base circle rotates the one nonzero separation. It has no phase monodromy in that coordinate since $\sum_{j\in B}g_{aj}=0$. Thus the fourfold stratum consists of **five disjoint circles** per $B$.
* Fix a triple $A$ with outside labels $a,b$ and exclude the fourfold strata. Write $z_a,z_b$ for the two differences from the common triple position. Neither is zero. Their common angle and the ratio $z_a/z_b$ parametrize the base, with length fixed by normalization. At distinct outsiders the phase indices are $d_a,d_b$. The increments for a loop are
$$
   g_{ab}\big(\operatorname{wind}(z_a-z_b)-\operatorname{wind}(z_a),
       \ \operatorname{wind}(z_b)-\operatorname{wind}(z_a-z_b)\big).
$$
The two independent directions around ratio zero and one give a connected cover. At ratio one the separate pair coincides and the corresponding cyclic direction is filled with a single point per orbit. Equivalently the triple piece $V_A$ is a circle of common rotation times the curve of fifth roots of the ratio and of its difference from one, with ratio zero and infinity removed. This description follows by the two displayed monodromies, and filling at one agrees with forgetting the zero root. At zero and infinity there are five ends each, of normal degree five. Each end approaches a separate fourfold circle at that side. The surviving outside coordinate distinguishes those circles. In particular all ten ends are on the same connected triple piece.
* Near a fourfold circle the union of the incident pieces in $Z$ is a union of collars with their normal circles collapsed on that central circle. The same radial retraction works before quotienting by $K$. In each incident triple, shrink the separation tending to zero relative to the nonzero one, keeping the latter angle and renormalizing. Continue nonzero roots along this deformation and let shrinking roots tend to zero. This agrees on the central circle, where it is the identity. Choosing a sufficiently small ratio gives disjoint fourfold neighborhoods permuted by $G$.

Cover $Z$ by $V$, the union of the open $V_A$, and $W$, the union of those fourfold neighborhoods. Each component of $V\cap W$ retracts to a torus with one common rotation and one normal circle. Each of the three collections of pieces is permuted in free orbits by $G$.

## 5. Restrictions of classes on the collars

On a stratum $P$ with constant stabilizer $J$ the map from the Borel construction contributes a factor $BJ$. Indeed choose a splitting $K=J\oplus J'$. The group $J$ acts trivially and the $J'$ action is free. Hence
$$
               D^j(P)\simeq
               \bigoplus_{i=1}^j H^{j-i}(P)\otimes H^i(BJ).          \tag{10}
$$
This applies also to each piece of $W$ by the stated retraction. Make all the choices by translating one choice per free orbit of pieces. In using (10) choose the complementary space to contain $\mathbf1$, which is outside every such stabilizer. Thus a character of $J$ is extended to $K$ with value zero on $\mathbf1$.

In these coordinates the restriction from a fourfold circle to an incident collar uses **ordinary restriction** $H^*(BH_B)\to H^*(BL_A)$ and the common angle, with no extra normal term. Here are the details.

1. On the common rotation loop the monodromy of the nonzero roots in $K/J$ is $\mathbf1$ modulo $J$. Normalizing the positions uses only positive real rescaling.
2. On a small normal circle in the lifted triple piece, the small ratio winds five times. With the outside angle fixed, each nonzero difference winds zero or five times up to sign. Thus the monodromy in $K/L_A$ is zero.
3. Degree-one classes on $BJ$ can be computed by extending characters to $K$ and pulling back from $BK$. Changing the extension by a character vanishing on $J$ adds the character of the free covering on the stratum. When comparing extensions on the collar, the difference vanishes on $L_A$ and on $\mathbf1$, so both loop values just computed are zero. Cup products and the mod-five Bockstein $\mathfrak b$ therefore give the same restriction rule in all degrees, by the product cohomology of elementary abelian groups.
4. The common angle class $\theta$ on a fourfold circle pulls back to that on the collar. On the whole $V_A$ we can take the argument of either $z_a$ or $z_b$, since their ratio has a fifth root. Its restriction to any end has no normal term modulo five.

In particular a character $x$ on all of $K$ restricts on a fourfold circle in the Borel space to
$$
                  x|_{H_B}+x(\mathbf1)\theta .
$$
The sign of $\theta$ here uses the convention that increasing an argument by a turn adds one to a root phase.

## 6. Gluing and the one invariant left over

Consider the kernel
$$
       \mathcal P=\ker\left(D^3(V)\oplus D^3(W)\to D^3(V\cap W)\right).
$$
On taking the three quotients by $G$, the corresponding kernel identifies with $\mathcal P^G$. Indeed each collection consists of freely permuted pieces, so restriction from its quotient identifies the cone group with the invariant tuples of values.

On each $V_A$, (10) has terms
$$
 H^3(BL_A),\qquad H^1(V_A)\otimes H^2(BL_A),\qquad
 H^2(V_A)\otimes H^1(BL_A).
$$
On the side of a fourfold circle the only terms are
$$
                      H^3(BH_B),\qquad \theta H^2(BH_B).
$$
By §5, matching on the collars forces the last triple term to have zero restrictions there, and the middle term to have no normal contributions there. Its common-angle coefficient is the same at all ends because the rotation circles are homologous in $V_A$. The unrestricted first term is likewise common to all ends. Record the shared values as
$$
    a_A\in H^3(BL_A),\qquad
    \theta\,\mathfrak b d_A,\quad d_A\in L_A^* .
$$
Here $\mathfrak b:L_A^*\to H^2(BL_A)$ is an isomorphism.

For each $B$ the four lines $L_A$ in $H_B$ are the four triangle boundaries in a tetrahedron, in flow coordinates. Any three form a basis and there is a single relation with all coefficients nonzero. These facts give exactly the following rules.

* The $a_A$ are arbitrary. A degree-three class $x\,\mathfrak b y$ restricts to a quadratic function of a line generator times the standard degree-three generator on that line. Quadratics prescribe the four values independently. In a basis of three of the lines the three squares set their values, and a cross product adjusts the fourth.
* The $d_A$ must be restrictions of linear forms on each $H_B$. Exterior products in degree two restrict to zero on a line. Compatibility on all the $B$ is equivalent to coming from one element of $K^*$. Indeed the ten triangles span the six-dimensional cycle space and the tetrahedron relations span the four relations. To see this, take the six triangles through label zero as a basis, one per edge on the other four vertices. Use the tetrahedra through zero to express the four remaining triangles. Scaling the edge coordinates by $g_{ij}$ gives this ordinary cycle calculation.

Conversely these rules suffice for matching. Choose the indicated classes on the fourfold circles and the common values on the triple pieces, using the global $\theta$ there. The kernel of recording the shared values is a direct sum of separate pieces with zero restrictions, permuted freely. Thus we have a surjection of $G$-modules
$$
              \mathcal P\longrightarrow
                  \bigoplus_A H^3(BL_A)\ \oplus\ K^*
$$
with induced kernel. The first summand in the target is induced. In the second, the five $f_i$ form an induced summand and $c_0$ is invariant. Hence every invariant in $\mathcal P$ is a norm up to a single possible direction. In detail, first lift preimages of norms in the target and take their norms. After removing the $c_0$ direction, any remaining invariant is in the induced kernel and is again a norm.

The exceptional direction itself is supplied from $Y/G$. Since $c_0$ is invariant it extends to a character of $K\rtimes G$ taking value zero on the chosen generator of $G$. Use the class
$$
                     c_0\,\mathfrak b c_0\in H^3(B(K\rtimes G)).
$$
Pull it to $Y/G$. On each fourfold circle its mixed term is
$$
             c_0(\mathbf1)\theta\,\mathfrak b(c_0|_{H_B})
$$
by §5 and $\mathfrak b\theta=0$. This supplies the required $K^*$ component since $c_0(\mathbf1)=1+2t\ne0$.

To finish, take any class of $D^3_G(Z)$. By the preceding computation we can subtract a class coming from $H^3(Y/G)$ so that its matched values are a norm in $\mathcal P$. Lift a preimage of that norm by Mayer–Vietoris upstairs to $D^3(Z)$ and transfer. Subtract this transfer downstairs. The remainder has zero matched values and therefore comes from $D^2_G(V\cap W)$ by the Mayer–Vietoris connecting map. On this last group transfer from upstairs is surjective since the overlap pieces are freely permuted. The connecting map commutes with transfer. We have proved
$$
      D^3_G(T)=
        \operatorname{im}\big(H^3(Y/G)\to D^3_G(T)\big)
                    +\operatorname{tr}_G D^3(T)
$$
using the restriction isomorphisms of §4. The cone boundary into $H^4(T/G)$ kills the first term and maps the second to transfers. This proves (7) and finishes the theorem.

The [finite checks](checks/triangle_flows.py) cover the row restrictions, splitting of the circuit, angular products, phase monodromies, dimensions and restriction maps of the flow spaces. The comparison of cohomology and transfer is an argument in the text. The family hypothesis is substantive. A [three-sphere](zero-winding.md) allows a zero reading with the prescribed total class, and admitting a common coincidence removes the map to the centered unit sphere used here.
