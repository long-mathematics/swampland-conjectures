# The alternating group on the order-five island

**28 December 2026.** A free-field description of the six-dimensional perturbative theory gives a larger group of charge permutations than the [single rotation](symmetry.md). The useful group on charges is the alternating group $\mathfrak A_5$. Its action puts all 120 [fifth-turn candidates](cones.md) into **two orbits**, each containing a power of the original orbifold quantum symmetry. Under an extension hypothesis on physical defects, any one of the 120 readings generates enough magnetic tests to leave only $5\Gamma$ to be tested electrically.

The construction concerns symmetries of the string conformal field theory. It does not require gauging the alternating group. Lifts of its elements may compose with phases or fermion parity. The action on nonperturbative defects at a fixed RR background is a further question.

## 1. Two lattices of the perturbative theory

Use $A=A_4$ for the root lattice and $E=A^*+\mathbb Z\rho/5$ in the [ambient convention](electric.md). The ingredients are the left Coxeter rotation and shift of [Baykara, Parra De Freitas and Tarazi (2.21)–(2.22)](https://arxiv.org/pdf/2502.19468v2). Their Figure 1 connects the island after further compactification to 24 free real fermions with $\widehat A_{4,5}$ current. For the cubic supercurrents and inverse orbifolds see [Harrison, Paquette, Persson and Volpato §§2–3](https://arxiv.org/pdf/2009.14710v2). We keep the six-dimensional right charge visible throughout.

First diagonalize the Coxeter action by an inner conjugation in the left **bosonic** $SU(5)_1$ algebra. This also transforms the supercurrent. The five permutation eigenvalues are the distinct fifth roots, so take the logarithm $(2,1,0,-1,-2)/5$. Bosonize the two internal complex left fermions in the NS sector. Put
$$
 W=(2,1,0,-1,-2,2,4),\qquad
 \rho=(2,-2,0,4,-4),\qquad w=(W;\rho)/5 .
$$
The final right block enters with negative sign. The odd unimodular parent lattice is
$$
 N_0=\{(P_L,f;P_R): P_L,P_R\in A^*,\ P_L-P_R\in A,\ f\in\mathbb Z^2\}.
$$
Here $w^2/2=-1/5$. The projected NS lattice before the spacetime GSO condition is
$$
 N=\{z+kw:z\in N_0,\ k\in\mathbb Z,\ z\cdot w-k/5\in\mathbb Z\}.       \tag{1}
$$
This is the shift construction. The insertion acts on the midpoint of the shifted momentum, so multiplying the projection phase in turns by $k$ gives the conformal spin change. One can equivalently take the invariant index-five lattice and adjoin a generator in the first twisted sector. The new lattice is integral, has the same norm parity as the unshifted label, and is again unimodular by the two indices. The charge fields have the lattice products since the inner conjugation reduces the bosonic twist to a shift. A possible character in lifting the Coxeter element can be absorbed by conjugating with a left translation, since its original linear part has no invariant direction there.

A purely left vector requires $k=0$ modulo five since $k\rho/5$ must be in $A^*$. A purely right vector has the same requirement from the fractional fermion coordinates. The two sublattices are therefore
$$
 K=\{x\in A\oplus\mathbb Z^2: W\cdot x=0\bmod5\},\qquad
 E^*=\{P\in A:\rho\cdot P=0\bmod5\}.
$$
They both have determinant 125. Projection on the right gives all of $E$ since one can solve the phase condition with one fermion charge.

## 2. A cycle realization of $K$ and its supercurrent

Number five vertices from 0 to 4. Give the ten oriented edges $\lambda_{ij}$, $i<j$, an orthonormal metric and put $\lambda_{ji}=-\lambda_{ij}$. Let $\partial\lambda_{ij}=e_i-e_j$. Its integral kernel is the cycle lattice, also $\bigwedge^2 A$ inside $\bigwedge^2\mathbb Z^5$. The oriented triangles
$$
 T_{ijk}=\lambda_{ij}+\lambda_{jk}+\lambda_{ki}
$$
through vertex 0 form a basis. Indeed subtract the prescribed coefficients on all edges disjoint from 0. A cycle supported on the remaining star must vanish.

For a direct isometry put $u_{ij}=(e_i-e_j,f_{j-i})$, with $f_1=(0,1)$, $f_2=(-1,0)$ and $f_{-j}=-f_j$. Map the increasing triples in lexicographic order to the following $u_{ij}$, reading each pair as $ij$,
$$
 01,\ 02,\ 41,\ 13,\ 43,\ 21,\ 23,\ 03,\ 04,\ 24 .
$$
The vectors satisfy the congruence defining $K$, the two ten-by-ten Gram matrices coincide and the first six vectors have Gram determinant 125. This proves the isometry. The only vectors of norm squared at most three besides zero are the twenty signed triangles. This follows also by inspecting the root and fermion components in $A\oplus\mathbb Z^2$.

Use ten auxiliary complex fermions $\psi_{ij}$ with $\psi_{ji}=\psi_{ij}^\dagger$ for the edge lattice. In the cycle lattice algebra take the six bosonic oscillator directions along the kernel of $\partial$ and the vertex operators of cycle momentum. Then the left supercurrent can be written
$$
 G=\frac1{\sqrt5}\sum_{(i,j,k)\ {\rm mod\ cyclic}}
           :\psi_{ij}\psi_{jk}\psi_{ki}:                                      \tag{2}
$$
where the labels are distinct and both orientations occur. This uses a choice of edge phases.

Here are checks of the phases and the normalization. Before diagonalization the internal supercurrent pairs the four real free fermions with the four orthonormal Cartan currents. A normalized eigenvector of the cyclic action on the traceless diagonal matrices has entries $5^{-1/2}\exp(2\pi i r j/5)$ for fixed $r\ne0$. The Fourier change of basis takes this diagonal matrix to a cyclic off-diagonal shift divided by $\sqrt5$. Thus its five matrix entries give root vertices with equal absolute coefficient. Pairing with the corresponding fermion gives precisely the twenty $u_{ij}$. There is no zero eigenphase. This gives magnitude $1/\sqrt5$, also consistent with the leading coefficient $20/5=2c/3$ at $c=6$.

Write the remaining unit coefficients as $a_{ijk}$, cyclic and inverted under reversal by hermiticity. The simple pole of $G G$ has no nonzero four-cycle momentum because the stress tensor has zero momentum. For the directed cycle $ij,jk,km,mi$ the two diagonals give opposite Wick signs. Contracting the last and first fermion of the two triangles on the first diagonal leaves the displayed order. The other diagonal leaves its one-step cyclic shift. Thus
$$
 a_{ijk} a_{ikm}=a_{jkm} a_{jmi}.
$$
This is the tetrahedron identity. Choosing the phases on the edges incident to 0 to be one, one can use all the other edge phases to set $a_{0ij}=1$. The identity then sets every coefficient to one. Equation (2) follows. In particular all vertex permutations preserve $G$ with this lift on the auxiliary fermions. The auxiliary unconstrained fermion system is only used to realize the cycle subalgebra.

## 3. Gluing to the right and preserving the spin projection

Identify the scaled right lattice with $A$ of form divided by five. In this identification send its four successive simple roots to the rows of
$$
 b=\frac15\begin{pmatrix}
  1&-2&2&0&-1\\
 -2& 2&0&1&-1\\
  2&-1&-2&1&0\\
 -2&-1&1&0&2
 \end{pmatrix}.
$$
The Gram matrix and determinant give $E$ exactly. For row coordinates let $U$ be the six images of the cycle basis in §2 and $D=UU^t$. A glue matrix giving the left coordinates for the four rows of $b$ is
$$
 X=\frac15\begin{pmatrix}
 8&-7&-2&5&5&-5\\
 18&-20&0&12&7&-20\\
 7&-5&-2&3&6&-7\\
 5&-7&2&3&2&-6
 \end{pmatrix}\pmod{\mathbb Z}.
$$
To obtain it at $q=b_i$, choose $k$ with $P=q-k\rho/5\in A^*$. Take $P_L=P_R=P$ and solve (1) with the last fermion coordinate. Project the shifted left vector onto the basis by multiplying by $U^tD^{-1}$. This also gives a direct test at the level of the original shift.

For any permutation $\pi$ of the triangle labels let $V$ be its matrix on cycles. On the scaled right $A$ use $R$ induced by $\tau\pi\tau^{-1}$ with $\tau=(01)(34)$. Then
$$
 XV-RX\in M_{4,6}(\mathbb Z).
$$
This finite identity suffices on the adjacent transpositions and is [checked](checks/triangles.py) on all 120 elements. Hence the paired transformations act on $N$. The right fermions rotate with the right bosons.

For the left Ramond sector take the characteristic vector
$$
 \gamma=(0,0,0,0,0,1,-3;0),\qquad \gamma_K=(-1,1,-1,-1,1,1).
$$
Its edge coordinates are all $\pm1$. The shift $\gamma/2$ differs from the usual two internal spin shifts by an even fermion charge and has integral pairing with $w$. It gives the Ramond labels with the same projected lattice. The additional fermion parity under the lift is the parity of $\delta=(\gamma_K V-\gamma_K)/2$ measured by $\delta D\delta^t$. This is integral data since the difference of the two signed orientations is even on every edge. For $(01)$ the difference after halving in the original coordinates is $(1,-1,0,0,0,0,1)$, of odd norm. The parity adds under composition, hence agrees with permutation parity. The right determinant has the same sign. In particular **all even permutations preserve both GSO choices**.

For clarity, the phase lifts can be made on the spin fields too. Include the two extra bosonized complex transverse left fermions, giving $N'=N\oplus\mathbb Z^2$. Write $r=(\gamma,1,1)/2$, so $(2r)^2=12$. On the free abelian lattice generated by $N'$ and $r$ one may use the alternating cocycle commutator
$$
 c(x,y)=(-1)^{x\cdot y+x^2y^2},\qquad
 c(x,r)=\exp(i\pi x\cdot r),\qquad c(r,r)=1
$$
for $x,y\in N'$. These rules agree on $2r$ by the characteristic property and its norm. Even permutations preserve the commutator since $r$ shifts by a vector of even norm. Pullback of the cocycle then differs by a coboundary, as a multiplier on a free abelian group is classified by its commutator. Any character needed to match the lift on $K$ extends to the full group by divisibility of $U(1)$. This proves the individual phase lifts, with the ordinary spin lift on the right. The argument does not choose a simultaneous splitting of all central extensions.

## 4. Consequences for W17

The magnetic fifth-torsion characters $E/5E$ now have coordinates
$$
 U_5=\{z\in\mathbb F_5^5:\textstyle\sum z_i=0\},
$$
permuted by $\mathfrak A_5$. The fixed line of constants corresponds to $E^*/5E$, generated by the [reading $m$](rr-link.md). The norm residue $5y^2/2$ is $\sum z_i^2/2$ modulo five. Its zeros are the five constants and all 120 permutations of $(0,1,2,3,4)$. For example, direct enumeration in four coordinates gives 125 zeros, already accounted for by these two sets.

Every nonconstant vector generates $U_5$ under the group. For a proof let a submodule contain such a vector and apply a three-cycle difference selecting unequal entries. The result is nonzero, supported on at most three entries. A second such difference using one nonzero entry and two zeros gives a nonzero scalar multiple of a root. Even permutations carry it to every root, and these span $U_5$.

The two nonconstant isotropic orbits each have size 60. They contain the following representatives in the original ambient coordinates.

| $y$ | Coordinates in $U_5$ | $\chi$ in the free cone |
|---|---|---:|
| $(1,0,-1,0,0)$ | $(4,0,2,3,1)$ | $+1$ |
| $(1,-1,0,0,0)$ | $(1,3,2,4,0)$ | $-1$ |

On every perturbative string of $g$ twist $k$ these two translations act by $\exp(-2\pi i k \rho\cdot y/5)$. The unshifted right momentum pairs integrally with each root. Thus both actions are pure nontrivial powers of the quantum generator. The permutation with images $(3,4,1,2,0)$ sends the first representative to the [cone example](cones.md#2-a-magnetic-choice), whose coordinates are $(1,2,3,4,0)$. The cone quotients with transported lifts agree at the free conformal field theory level. The comparison does not identify possible extra RR data at their cores.

**Conditional magnetic criterion.** Let $T$ be the group of physical abelian readings on $\Gamma$ in a single vacuum, invariant under the alternating charge permutations. If $T$ is infinite or $25$ divides its finite order, then
$$
 C^\vee\subseteq E^*=5\Gamma .
$$
For an infinite group use the [irreducible five-cycle argument](symmetry.md#2-no-bounded-denominator-hypothesis). For a finite group whose order is divisible by 25, the Sylow five-subgroup cannot be cyclic. Otherwise the perfect alternating group acts trivially on that subgroup, while the fixed points of a single five-cycle on the character torus have order only five. Thus $T[5]$ has dimension at least two. The submodule calculation implies $T[5]=E/5E$ and taking its annihilator proves the inclusion. Conversely $C^\vee\subseteq 5\Gamma$ for finite $T$ requires all of $T[5]$ to be the full fifth-torsion group, by finite duality. In particular the powers of five dividing the order jump from at most five to at least 625.

Any one physical reading from the two rows suffices under this symmetry hypothesis. The charges left over then have nonzero [free reduced counts](characters.md). Two logically distinct gaps persist. The action must transport actual defects at fixed theta, and nonzero free counts must give qualifying particles at the required coupling. If a group of physical lifts acts on a single cyclic order-five theta group by automorphisms and surjects onto $\mathfrak A_5$, its commutator subgroup already fixes every theta and still surjects, by perfectness. This last observation does not show that the postulated lifts exist.

**Electric cross-check.** For any $q\in E\setminus E^*$, some even permutation sends $q$ to a nontrivial original twisted sector. Otherwise the orbit modulo $5E$ would span a subspace of $A^*/5E$, contrary to the submodule argument. So the [twisted spectrum](characters.md) computes the answer also on the four nontrivial weight cosets and on $A\setminus E^*$. In particular the unsigned and signed polarization counts there depend only on $n=5q^2/2$. On $E^*$ the signed count at positive $n$ is $-4$ times the twisted one. Indeed the untwisted projector on $A$ changes the factor from $-1$ to $4$ at the same oscillator level, and a fixed nonzero class of $A/E^*$ can be rotated to a twisted class without changing that level. This argument compares the left characters in the glued modules at the indicated levels regardless of the choice of right representative.

[The spin check](checks/spin_glue.py) enumerates NS and Ramond lattice momenta in all 125 right classes through $n=30$ and compares to the oscillator formula. The right labels are the twist $k$, the weight class $j$ of $P_R$ and $z=\rho\cdot P_R\bmod5$. The allowed residues are $j(5-j)/2+kz+4k^2$ modulo five. Including the external fermions, the left momentum squared in hundredths plus 200 times the integral oscillator level must equal $40n+100$. The twelve integer oscillators are eight bosons and four bosonized fermions.

[The finite check](checks/triangles.py) includes gluing, spin shifts and every orbit on $U_5$. The OPE argument and the interpretation of the lifts are separate from the finite checks.
