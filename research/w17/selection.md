# Which charge-fixing symmetries can obstruct recombination?

**Conditional result for the order-five island.** There is a free string symmetry insertion which detects states at the first charge with a vanishing [ordinary reduced character](characters.md). Its square acts by right Ramond parity up to a charge phase. This matters because a single Ramond sign reverses the order-five RR background. With the kernel assumption below, the protecting insertion is unavailable at nonzero theta. In fact every free spectrum in either vanishing residue admits complete recombination even after imposing all the remaining proper internal symmetries in this class.

The conclusion concerns representations at threshold. It does not assert that any mass actually moves. The test covers unitary, left-right preserving automorphisms of the free matter theory preserving the external fields, the two supercurrents, the GSO choices and the electric current space, with proper rotation on the four right charges. We work before restricting the operator products to physical mass shells. Antiunitary operations, spacetime reflections and symmetries with no such realization are outside the test.

**Kernel assumption for the physical inference.** A microscopic transformation acting on this free algebra as a charge phase times precisely one of the two spacetime Ramond parities cannot fix the nonzero theta vacuum. Both Ramond signs separately reverse RR fields in the parent description. The [parity calculation](parity.md) checks the failure of an integral compensation in a particular lift. Here the assumption excludes an additional compensation invisible to the entire free algebra. It does not assume that the full permutation group acts on nonperturbative states.

## 1. Classifying the rotations

Use the [cycle description](triangles.md) with $K$ the integral cycles of the complete graph on five vertices, $N$ the glued NS lattice, and $E$ the right projection, isometric to $A_4$ with form divided by five. All purely left weight-one internal fields are Heisenberg currents. Indeed $K$ has minimum three in squared norm. The rotations on the six currents must preserve their operator product and the momentum spectrum $K$. Right charges are permuted by an isometry of $E$. Once the two current rotations are fixed the right fermion rotation is fixed by the supercurrent. The NS lattice vertices have one-dimensional ground spaces. Two lifts of the same rotations differ there by a character, since the leading lattice products are nonzero. Fixing the left supercurrent imposes trivial character on all oriented triangles and hence on $K$. Since $N/K=E$, only charge phases remain. The two Ramond extensions can each have one additional sign by multiplication of a spin field by itself into the NS algebra.

The isometries of $K$ form $\{\pm1\}\times S_5$. To see this, its shortest vectors are the twenty oriented triangles. The ten pairs of opposite triangles have nonzero inner product exactly when their underlying triples share an edge. Taking complements gives the adjacency graph of edges of the complete graph on five vertices, with adjacency for intersecting edges. Its five cliques of size four are precisely the stars at the vertices. Indeed a collection of pairwise intersecting edges not in a star is contained in a triangle. Thus every graph automorphism is induced by a permutation. Once the pairs are fixed, neighboring signs must agree by nonzero inner product, giving only the common sign. The right lattice has isometry group $\{\pm1\}\times S_5$ as well, by its $A_4$ roots.

The paired permutations on both blocks are those of [the gluing computation](triangles.md#3-gluing-to-the-right-and-preserving-the-spin-projection), with the same optional overall minus sign. They give every compatible pair, since the 240 left actions on $K^*/K$ are distinct by the [exact check](checks/selection.py). The rows of the glue matrix generate this group of order 125, so distinctness can be tested on those rows. Proper right rotations require even permutations. The optional common minus sign acts on edge fermions by $\psi_{ij}\mapsto-\psi_{ji}$. The minus signs and the reversal of the three fermions cancel in the cubic supercurrent. The left characteristic vector $\gamma_K$ has even norm ten so the extra sign preserves the GSO test. The cocycle extension in the gluing calculation applies also with this sign.

In what follows label a rotation by its action on **scaled right** coordinates. For any even permutation the corresponding left permutation is its conjugate by $(01)(34)$ in zero-based labels. This conjugation is essential when taking traces.

## 2. The charge stabilizers

For $q\in E$ write $z\in\mathbb Z^5$, $\sum z_i=0$, for its scaled right coordinates. Then $n=5q^2/2=\sum z_i^2/2$. For $n=2,3\bmod5$, even permutations put the residue into the form
$$
 z\equiv k t+c\mathbf1 \pmod5,\qquad
 t=(1,-1,-1,1,0),\qquad k\in\{1,2\},\quad c\in\mathbb F_5 .             \tag{1}
$$
For example, enumerate the 625 zero-sum vectors modulo five. Exactly 300 have these two norm residues, and the ten disjoint orbits on the right of (1) have 30 elements each. The stabilizer of a representative in the even permutations is generated by $D=(03)(12)$. The actual stabilizer may be smaller since equality is needed over the integers.

Any additional signed permutation fixing $z$ must have the form minus a double transposition. In fact negation has to preserve the residue multiplicities. The singleton then has value zero, and the two pairs have opposite nonzero values. An even permutation exchanging the two pairs and fixing the singleton is a product of two transpositions. All these negative rotations are conjugate in the free group.

The chosen $t$ is the charge
$$
 \lambda=e_3-\tfrac15(1,1,1,1,1)
$$
in the **original** ambient coordinates with one-based labels. The constant residue $-\mathbf1$ is the [magnetic numerator $m$](electric.md) regarded as a vector of $E$. Since $5E\subset A_4$, every charge put in form (1) is in $k\lambda+A_4$ in those original coordinates. In particular it belongs to the untwisted sector with nonzero weight coset. In that frame $D$ acts by the original right permutation $(12)(45)$, which reverses $\rho=(2,-2,0,4,-4)$.
## 3. A free insertion that detects the shortest ambiguous charge

At $q=\lambda$, take the negative rotation with scaled right action $-(01)(23)$ and left action $V$ given by minus the permutation $(01)(24)$ on cycles. It fixes $q$. Use $X,Y$ for the transverse doublet characters of the [free spin test](characters.md). The right internal rotation on vectors has eigenvalues $1,1,-1,-1$. On each internal spin doublet its eigenvalues are $i,-i$ up to common sign. Hence the right short factor with the insertion is $XY$. The four external transverse polarizations give $XY$, and the internal vector and fermion traces vanish. Equivalently the graded short character for internal doublet trace $t'$ is $(X-t')(Y-t')$, with $t'=0$ here. This follows from the vector, triplet and two spinor terms of the massive short multiplet. The second Clifford factor supplied at long-multiplet shortening has the same inserted character since the two internal spin doublets restrict identically to the stabilizer of $q$.

Compute the left trace using the triangle basis through vertex zero in lexicographic order. The NS level has a unique internal momentum of squared norm $4/5$ with a transverse fermion, and four momenta of squared norm $9/5$ without it. There is no room for a positive integral oscillator. These counts follow by enumerating the glued coset with the Gram matrix of [the cycle basis](triangles.md#2-a-cycle-realization-of-k-and-its-supercurrent), or by the original free orbit at $\lambda$. The fixed momenta are
$$
 v=(1,-2,0,2,-1,2)/5,\qquad
 v+(0,1,0,0,0,0),\qquad v+(0,0,0,-1,1,-1).
$$
The first is the transverse one. Both differences are fixed oriented triangles, hence have lift phase one by invariance of the cubic supercurrent. The leading vertex products show that the three phases are equal. Normalize by the common phase. The left NS trace is then $XY+2$. The remaining two internal momenta are exchanged. The left Ramond character is a multiple of $X+Y$ by the free $\operatorname{Spin}(5)$ spinor content and commutation with spacetime rotations.

After removing the right short factor, evaluation at $X=Y=0$ therefore gives **two**. A long character after removing one short factor still has a factor $XY$ and gives zero. One can perform the cancellation as a polynomial identity before evaluation. Thus this particular symmetry, *if unbroken*, obstructs complete recombination at $\lambda$. The ordinary trace there permits it.

## 4. Squaring the insertion

The same rotation has a different effect on the two Ramond parities. To see it directly on the left, its edge lift is
$$
 \psi_{ij}\longmapsto-\psi_{\pi(j)\pi(i)},\qquad \pi=(01)(24).
$$
It squares to one on the edge NS fields. The row
$$
 d=(-1,1,-1,-1,1,-1)
$$
is fixed in the cycle basis, differs from $\gamma_K$ by twice a lattice vector, and has all ten edge entries equal to $\pm1$. With the two external bosonized fermions adjoined, the vector $(d,1,1)/2$ is an allowed fixed left Ramond shift in the spin algebra before the physical projection. Its doubled vertex has phase $+1$. The ten occupied oriented edge fermions are permuted with two fixed edges and four transposed pairs. Both this permutation and ten minus signs give positive sign. The external factors are unchanged. The square of the phase on the fixed spin vertex is the phase of the doubled vertex, by the leading product. Thus the square acts with **no** extra left Ramond sign. This test is independent of the choice of sign of the spin lift.

On the right a rotation by $\pi$ in one real two-plane squares to the central spin sign. By §1 any lift of this negative rotation therefore squares to $(-1)^{F_R}$ times a charge phase. This statement holds for every negative double transposition. Indeed they are conjugate in the free algebra, and conjugating the parity and torus action preserves its type. It holds without assuming their conjugators act at fixed theta in the interacting theory.

Under the kernel assumption, a symmetry at nonzero theta cannot have this square. In particular **none** of the extra stabilizers of §2 can be used there. The physical assumption enters this inference about the square, separately from the free insertion calculation.
## 5. Parent check on the background

There is a separate test using the full integral torus lattice. Use $K,J$ here for the positive and negative **embeddings** in the [parent Clifford conventions](rr-link.md), and put
$$
 a=K(1,1,1,1)^t,\quad b=K(0,1,1,0)^t,\quad x=J e_1,\quad y=J e_4 .
$$
Here $e_i$ are simple-coordinate unit columns. Denote the product of the reflections in $a,b$ by $P$ and that for $x,y$ by $Q$. On the left ambient $A_4$ the first is the reversal $(15)(24)$, and $Q$ gives the original right action of $D$. Let $\mathcal P$ be form-degree parity on the full exterior algebra. Two pairs of vector and spin actions are
$$
 (-P,\ c(a)c(b)\mathcal P),\qquad
 (PQ,\ -c(a)c(b)c(x)c(y)).
$$
The first acts by central minus on the right. The second acts by $D$. Both conjugate the orbifold linear action to its inverse and reverse $w=J\rho$. The first spin action squares to $-1$ and the second to $+1$. On the odd RR vector $t_{\rm RR}=5\theta$ their values in mask order are respectively
$$
 (3,-1,0,-1,-4,1,0,3)^t,\qquad (4,-3,0,-3,3,-2,0,-1)^t .
$$
These are $2t_{\rm RR}$ and $t_{\rm RR}$ modulo five. More precisely for either pair $V,U$ with multiplier $a_0=2,1$, the matrix
$$
 T_{a_0\theta}(V\oplus U_+)T_{-\theta}
$$
is integral and intertwines the affine generator at $\theta$ with the inverse at $a_0\theta$. The [check](checks/selection.py) verifies these equalities, including the shift. Changing the spin sign changes the multiplier's sign. In particular neither lift of the central minus in this test fixes nonzero theta. This parent example does not require the action of a nongeometric signed permutation to be identified with an individual parent isometry.

## 6. The remaining stabilizer permits full recombination

After the square test the only possible proper charge rotations in the stabilizer of (1) are the identity and $D$. Charge phases act uniformly at fixed charge. The kernel assumption also rules out inserting an individual Ramond sign at fixed charge. Their product is the total fermion sign already present in the spacetime character.

In the untwisted frame of §2 the allowed left momenta belong to a nonzero weight coset. All have free length-five Coxeter orbits. The projection identifies the polarization space at one momentum with the invariant subspace of its orbit, transporting the oscillator states along the orbit. On that space the left ground is the graded short factor and the left positive modes give a genuine multiplicity space as in [the free calculation](characters.md#1-the-free-spectrum-and-the-trace). The right ground gives the other short factor.

Use the $PQ$ action from §5 for $D$. The following argument is in the free theory, where conjugating to the frame (1) is allowed. To cover matters of lift, the square and kernel condition in the original frame exclude two admitted lifts differing by a lone Ramond sign. For this rotation the conclusion below even survives changing a spin lift sign.

* When $D$ exchanges two Coxeter orbits, take the two copies of the threshold long decomposition exchanged by this symmetry. On the first choose any such decomposition respecting the spin content, then transport it to the other by the symmetry. This is consistent on return since the square acts by charge phase and total spin sign. The right rotation is implemented on the two Clifford factors, and any remaining common phase can be assigned to the exchanging multiplicities.
* On a preserved orbit $D$ acts on its five labels as a reflection because it conjugates the Coxeter generator to its inverse. There is a unique fixed label. Evaluate the projected space there. The left action on the internal oscillators and ground at this label is a reflection of the pentagon with two transpositions, hence a proper rotation with two negative real eigenvalues. Its action on each spin doublet has eigenvalues $i,-i$, exactly as for the right rotation. This gives a genuine identification of the ground with the second Clifford factor as a representation of the lifted cyclic symmetry and the little group. Indeed the vector has two positive and two negative internal directions and the spin doublets are isomorphic for either sign of the lift. The remaining positive modes carry their ordinary graded representation, and a momentum phase acts on the multiplicity space.

For the two-orbit case one may equivalently induce from the subgroup preserving a single orbit, where the square is already a spacetime and charge sign. The construction uses positive spaces throughout. Since all other possible proper symmetries at fixed charge belong to the kernel or differ by such a kernel action, imposing them together introduces no further obstruction. The same argument with the trivial rotation covers a trivial stabilizer. At other charges in a common group orbit one transports the decomposition, as usual for a charge-preserving semidirect product.

The precise unresolved alternative is an action on the microscopic theory that compensates a single Ramond sign while being invisible beyond the charge phase on this free algebra. An independent interacting index or a dynamical calculation could also give protection. Excluding the symmetry argument alone supplies no electric counterexample.
