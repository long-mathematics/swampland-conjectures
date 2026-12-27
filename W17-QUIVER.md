# W17 · A principal three-block on the magnetic quiver

26 December 2026 · [Boundary application](W17-BOUNDARY.md) · [Exact checks](check_w17_boundary.py)

## Proposition

Take the classical complex Coulomb branch $X$ of the unitary quiver with ranks

$$
 (1,2,3,4,5,6,7,8,9,6,3)
$$

on a chain, with a rank-four leaf attached to the nine. Divide out the common scalar and take one bifundamental per edge, no masses. Use the Braverman–Finkelberg–Nakajima (BFN) construction of cotangent type. The balanced chain acts by $\mathfrak{sl}_{12}$. Write $M$ for its complex moment matrix and $N$ for the traceless moment of the first three coordinates. The final nine coordinates carry $SL_9$.

There is an $SL_3$-equivariant closed embedding of the nilpotent cone of $\mathfrak{sl}_3$ into $X^{SL_9}$ on which $M=N\oplus0$. The regular orbit maps into the smooth locus, and the two smaller orbits map into the singular locus of $X$. At a regular point the six complex directions of this orbit exhaust the fixed tangent space. Taking a principal Slodowy slice for the **three-block** leaves the symplectic representation

$$
 2(V\oplus V^*)\oplus\Lambda^2V\oplus\Lambda^2V^*,\qquad V=\mathbb C^9.
$$

Here is a derivation. Its inputs from Coulomb branch theory are the domain, dimension, torus grading, monopole Hilbert formula and minuscule localization formulas of [BFN II](https://arxiv.org/abs/1601.03586) and [BFN, quiver theories, Appendix A](https://arxiv.org/abs/1604.03625). See also [Cremonesi–Hanany–Zaffaroni](https://arxiv.org/abs/1309.2657). We do not require a quiver duality to preserve Poisson brackets, a presentation of the chiral ring, or a conjecture about generators at higher degrees.

### 1. The parent algebra

Use twice the monopole dimension. For integral charges at each node, unordered within nodes and modulo a common shift, the bare degree is the sum of absolute differences across edges minus twice the sum of absolute differences over unordered pairs at the same node. Each block of $j$ equal charges gives the dressing factor $1/(q;q)_j$, where $q=t^2$, $(x;q)_j=\prod_{i=0}^{j-1}(1-xq^i)$. Multiply the total by $1-q$ for the diagonal scalar. Write $m_i$ for the sum of charges at node $i$ and $m_*$ for that at the extra leaf. Our point-coordinate weight on a traceless diagonal $a$ is

$$
 \sum_{i=1}^{11}(a_i-a_{i+1})m_i - (a_1+\cdots+a_9)m_* . \tag{1}
$$

The negative of all weights gives the dual convention. We label components by their transformation on points, e.g. $M_{12}$ has weight $a_1-a_2$. An order-three scalar acts trivially. The complex dimension is $2(58-1)=114$.

Shift the smallest charge to zero. Decompose absolute differences by positive integer thresholds. At each level let $n_i$ count entries at least that large and $r_i$ be the ranks. Its contribution is

$$
 d(n)=2\sum_i n_i^2-2\sum_{i\sim j}n_i n_j+
 \sum_i n_i\left(\sum_{j\sim i}r_j-2r_i\right), \tag{2}
$$

with edges counted once. Empty and full levels are discarded. Complementing $n$ preserves the degree and negates the weight. Set $b=n_*$, $n_0=n_{12}=0$. Formula (2) becomes

$$
 \sum_{i=1}^{12}(n_i-n_{i-1}-b\,{\bf1}_{i\le9})^2-7b^2+b.
$$

For $b=0$ the minimum nonconstant level has degree two, on intervals of ones. For $b=1$ the twelve integers in parentheses sum to $-9$. The minimum is three, attained by nine entries $-1$ and three zeros. All choices satisfy the rank bounds by taking partial sums. For $b=2$ the minimum is at least $30-28+2=4$. Use complements for the rest. Thus in degree two we have all roots of type $A_{11}$ and eleven independent Cartan dressings. In degree three we have the weights of $\Lambda^3\mathbb C^{12}$ and its dual, once each.

**Brackets.** At a node of rank $r$, let $Q$ be its monic eigenvalue polynomial and $P$ the product of those of its neighbours. Up to overall sign the bracket of the two opposite unit monopole sums is

$$
 [z^{-1}]_\infty\,P(z)/Q(z)^2 . \tag{3}
$$

Indeed in the localization of BFN (A.3), (A.5), take the classical symbols. With $w_j$ the eigenvalues, the two sums have terms $u_j P_+(w_j)/Q'(w_j)$ and $u_j^{-1} P_-(w_j)/Q'(w_j)$ with $P_+P_-=P$ up to sign, according to edge orientation. The canonical shift brackets cancel between different indices by the two Vandermonde derivatives. At equal indices one obtains $\partial_{w_j}(P(w_j)/Q'(w_j)^2)$, the simple-pole coefficient at $w_j$. Sum the residues. One may use the full product group for this calculation and split off the ineffective scalar using the rank-one node. Opposite shifts in the scalar factor cancel and the displayed coefficients here are invariant under common translation.

At a balanced node (3) is twice the scalar trace there minus the neighbouring traces. The topological charges therefore give the Cartan brackets (1). Opposite simple generators can be normalized to Chevalley pairs. The other defining relations follow by the absence of the forbidden weights in degree two. The Poisson bracket has degree $-2$. Integration of the resulting action on each finite graded piece gives the stated $SL_{12}$ action and identifies the degree-three covariants as opposite exterior cubes $B,C$.

At the extra leaf the degrees of $P,Q$ are nine and four. Formula (3) is a nonzero quadratic, for example specialize formally to $Q=z^4$, $P=z^7(z^2+1)$ after taking the polynomial coefficient. The two unit monopoles are opposite weight components of $B,C$. This nonvanishing will matter below.

### 2. A first slice and its Hilbert series

Set $e=E_{12}, f=E_{21}, h=[e,f]$. First slice the full moment along $e+\ker\operatorname{ad} f$. With $W=\mathbb C^{10}$ the last ten coordinates, this gives a variety $Z$ with

$$
 M=\begin{pmatrix} a&1&0\\ b&a&x\\ y&0&D\end{pmatrix},
 \qquad 2a+\operatorname{tr}D=0. \tag{4}
$$

The Kazhdan grading is original degree minus $h$-weight. The entries $a,D$ have degree two, $x,y$ degree three and $b$ degree four.

Here the local product is elementary. On $M_{12}=1$ conjugate by the unipotent group with possible entries in $W1,2W,21$ off the diagonal. First clear $M_{W2},M_{1W}$, then equalize the first two diagonal entries. Each step is unique and polynomial. This is an affine-space factor of dimension 21, with twenty coordinates of degree one and one of degree two. Varying the pivot adds one more coordinate on the open chart, using a diagonal scaling (or an étale root). At (4) the constraint brackets pair $M_{12}$ with the diagonal difference and the ten rows with the ten columns by the nonzero pivot. All other cross terms between these pairs vanish there. Thus the transverse Poisson structure is given by the second-class constraint bracket, with weight $-2$. The centralizer moment action restricts unchanged. The slice is an irreducible reduced affine variety of dimension 92. For irreducibility one may vary the pivot by a diagonal torus with weight one on $M_{12}$, compensating the determinant in $W$.

To compute its character first set $M_{12}=1$. Fix a shift representative using a node other than node 1. Give the first chain charge $m_1$ fugacity $v$ and retain the torus $a_1=a_2$. The pivot has degree zero and $m_1$-charge one. The contribution involving $m_1$ to the regraded bare degree is

$$
 \sum_{j=1}^{2}|m_1-k_{2j}|-2m_1+m_2
 =2\sum_j(k_{2j}-m_1)_+ ,
$$

where $k_{2j}$ are the two entries at node 2. In each degree the large-$m_1$ coefficient thus stabilizes to the Hilbert series of the chain with node 1 deleted, times $1/(1-q)$ for its scalar. This is exactly specialization at pivot one by injective multiplication and the direct limit along that multiplication. Finiteness for the deleted quiver follows from the positive sum identity below, working backwards from §4. The extra scalar cancels the affine coordinate of degree two.

### 3. A local identity with arbitrary neighbouring charges

For fixed adjacent entries $n$ (a list of length $m=2r-1$), let $F_r(n,z)$ sum over one rank-$r$ node with trace fugacity $z$, its own dressing, all incident edges and its internal differences. Then

$$
 F_r(n,z)=\frac{z^{\sum n}}{(1-tz)(1-t/z)}F_{r-1}(n,z^{-1}). \tag{5}
$$

We give the identity including nonzero background charges because an isolated zero-background computation would not justify applying it along a chain.

Shift all adjacent entries to be nonnegative. The two sides have identical shift covariance. Scan integer thresholds from high to low. Write $l$ for the number of adjacent entries already reached, $p$ for the corresponding number at the node. Across a level the bare degree is $r l+(m-2r-2l)p+2p^2$. Introduce the upper triangular transition matrix

$$
 T_l(a,p)=\frac{\lambda_l(p)}{(q;q)_{p-a}},\qquad
 \lambda_l(p)=t^{rl}(z t^{m-2r+2-2l})^p q^{p(p-1)}
 \quad(a\le p).
$$

The denominator counts the new equal block. For nonpositive thresholds divide by $z^r$ to count signed trace. An eigenrow starting at $p$ has entry at $p+j$

$$
 L_j(x)=\frac{x^j q^{j(j-1)}}{(q;q)_j(x;q)_j},
 \quad x=z t^{m-2r+2-2l}q^{2p}.
$$

Indeed $L_j=x^j q^{j(j-1)}\sum_{i=0}^j L_i/(q;q)_{j-i}$. After clearing factors this is $\sum_i {j\brack i}_q x^i q^{i(i-1)}(xq^i;q)_{j-i}=1$, by expanding the last product and applying the finite $q$-binomial theorem to each nonconstant coefficient. When $l$ increases by one, the row splits into the new rows starting at $p$ and $p+1$ with coefficients $1,w(x)$, respectively, since

$$
 L_j(x)=L_j(x/q)+w(x)L_{j-1}(qx),\qquad
 w(x)=-x/((x-1)(x-q)).
$$

Set $L_{-1}=0$. Ties use consecutive changes with zero intervening levels. The upper empty tail gives the row starting at zero. The lower full tail retains only the row starting at $r$. This follows by taking long finite tails at generic $|z|=1$, $0<t<1$ small, since all other normalized eigenvalues have modulus less than one at the corresponding ends. Equivalently start at count zero, finish at count $r$, and send the truncations to infinity. The sum is over choices of $r$ of the $m$ crossings.

In the complementary choice on the right the counts are $l-p$. The bare degrees agree level by level and the trace weights agree after the displayed shift by $\sum n$. Its $x$ is $q^2/x$. Selecting a crossing multiplies the coefficient ratio by $w(x)$ and changes $x$ to $qx$. Skipping it gives $1/w(x/q)$ and changes $x$ to $x/q$. This telescopes from $zt$ to $qzt$, giving $w(zt)=1/((1-tz)(1-t/z))$. This proves (5), also as a character identity.

Apply (5) from left to right to the ten chain nodes remaining after deletion. Each has excess $-1$ when reached. The ranks change from $(2,3,4,5,6,7,8,9,6,3;4)$ to $(1,2,3,4,5,6,7,8,5,2;4)$. At each step negate the trace coefficient at the node and add its previous value to each neighbour. The factor removed has the pair of opposite weights $\pm(a_2-a_j)$ for $j=3,\ldots,12$ in order. These are precisely the twenty affine coordinates left in §2. At each step the common shift can be fixed at any other node, since the transformed weights annihilate the new rank vector. At trivial fugacities the identities sum nonnegative series, so convergence or coefficient finiteness follows backwards. We have obtained equality of the graded characters of $Z$ and the final quiver.

### 4. Bounds in every degree

Use orthonormal coordinates $\epsilon_i$ for $D_{10}$ with simple roots $\alpha_i=\epsilon_i-\epsilon_{i+1}$ for $i=1,\ldots,9$, $\alpha_{10}=\epsilon_9+\epsilon_{10}$, and $\omega_9=(1,\ldots,1,-1)/2$. In a layer of the final quiver let $u_1,\ldots,u_9$ be the first nine counts, $m$ the count at the final rank-two node, and $w$ the count at the rank-four leaf. Set

$$
 \beta=\sum_{i=1}^9 u_i\alpha_i+w\alpha_{10}-m\omega_9,\qquad
 d=\|\beta\|^2+m-\tfrac52m^2.
$$

This is (2). The full layer has $\beta=0$. The transported Cartan of $SL(W)$ pairs with the first nine simple roots, meaning its $i$th simple coroot evaluates to $\beta_i-\beta_{i+1}$. The centralizer $H_0=\operatorname{diag}(-5,-5,1^{10})$ evaluates to $-3\sum_i\beta_i/2$. In particular the rational diagonal $(-8,-8,7,1^9)/3$ evaluates to

$$
 \ell=\langle(1,-1,\ldots,-1),\beta\rangle=2u_1+3m-2w.
$$

These substitutions follow directly by the ten coefficient changes in §3.

For $m=0,2$ use complementation to take $m=0$. A nonconstant level gives a nonzero even-sum integral vector, with minimum squared length two. Degree two comprises all roots once. For example the positive differences use strings of ones, and $\epsilon_i+\epsilon_j$ uses ones from $i$ to $j-1$, twos from $j$ through 8, and both fork nodes when $j\le9$. For $j=10$ use ones from $i$ through 8 and the plus fork only. Complement for negatives. For $m=1$ the coordinates are half integral. The minimum degree is three and consists of the half-sign vectors with an odd number of plus signs. Indeed if $S$ indexes plus signs, take $u_i=|S\cap[1,i]|$ through 8, $w=(|S|-1)/2$, $u_9=w+{\bf1}_{10\notin S}$. All obey the rank bounds. Higher such levels have degree at least five.

For every monomial counted, including dressings,

$$
 5d-3\ell\ \ge\ 0. \tag{6}
$$

At the two minima use $|\ell|\le2,5$ respectively. Above them use $|\ell|\le\sqrt{10}\|\beta\|$ with $d\ge4$ in the integral case and $d\ge5$ in the half-integral case. Equality on a nonconstant level requires $\beta=(1,-1,\ldots,-1)/2$. Its counts are all ones except $w=0$. Repeating just this level is possible in every multiplicity. Thus the equality spaces have dimension one in degrees $3j$ and vanish otherwise. The constant term is one and there is no degree one. This also proves finiteness at each degree, since the number of nonconstant levels is bounded.

### 5. Why the enhanced Lie bracket is forced

The degree-two part of $Z$, including ten Cartan dressings, is

$$
 \mathfrak{gl}(W)_0\oplus(\Lambda^2W)_{-3}\oplus(\Lambda^2W^*)_3,
$$

in point convention, with subscripts for $H_0$. The first part is the restricted moment algebra. It acts faithfully, by the weights just computed. The other two parts commute internally by their charges. It is important to prove that they do not commute with each other.

Suppose they did. On the pivot chart, the degree-three parent components $B_{1ij},C^{2kl}$ with $i,j,k,l\in W$ have Kazhdan degree two and charges $-3,3$. They commute with the pivot by weight. On the level $M_{12}=1$ they are independent of the affine coordinates in §2. In fact the twenty linear coordinates have degree one and charges $\pm6$, the remaining one degree two and charge zero, and $Z$ has no degree one. Their restrictions therefore belong to the two charged summands, allowing zero. Their ordinary bracket along (4) equals their transverse bracket. To see this directly, the Hamiltonian fields of $M_{1W},M_{W2}$ move in the unipotent fibres, and the pivot commutes with both components, so every constraint correction vanishes. Also both functions on the pivot level are invariant along the unipotent fibres. The bracket descends through pivot reduction and is independent of those fibres: the unipotent group preserves the pivot and its action on the two restricted functions is trivial. Hence it vanishes throughout the pivot level, then by scaling on the open pivot chart, hence everywhere.

Permuting indices gives zero bracket for **every** two distinct triples, by choosing one label in each set difference. Equivariance then forces the bracket matrix to be scalar. For instance differentiating an off-diagonal entry by a root exchanging one label equates the two adjacent diagonal entries. A nonzero scalar over the function field would give rank 220 in the Poisson pairing on a 114-dimensional variety. The scalar must vanish, contradicting (3) at the rank-four node.

Consequently the Lie algebra is $\mathfrak{so}_{20}$. In detail the cross bracket has a nonzero traceless part, since a purely centralizer-valued nonzero pairing violates Jacobi with two independent vectors of charge $-3$. By $SL(W)$ equivariance the traceless part is unique up to scale (single contraction). After scaling to agree with the orthogonal block algebra on $W\oplus W^*$, the only possible difference is the scalar pairing just excluded by the same Jacobi argument. The action integrates to $\operatorname{Spin}(20)$ on the finite graded pieces. The degree-three weights from §4 now identify one half-spin representation, with branching $\bigoplus_{j\ {\rm odd}}\Lambda^j W$ and charges $3(5-j)/2$. This matches the prediction of [Hanany–Mekareeya, §2.2.1](https://arxiv.org/abs/1801.01129). We used no higher generator assertion.

### 6. The extremal line and the moment entries

Write $J$ for the degree-two orthogonal moment and $S$ for the degree-three covariant. Take a point at which the component of weight $\ell=5$ in $S$ is nonzero. Act with the one-parameter grading $5d-3\ell$ and take the limit at zero. By (6) the limit $p$ exists. The equality subalgebra is polynomial in this component, since $Z$ is integral and each equality space is one-dimensional. At $p$, $J=0$ and $S$ is a nonzero pure spinor represented by a basis vector in $\Lambda^1 W$ (index 3 in the parent). In particular $SL_9$ fixes $p$ by the equality-space description.

The spinor orbit has dimension $1+\binom{10}{2}=46$: projectively its points are the maximal isotropic annihilators in one component. The Hamiltonian orbit through $p$ is isotropic in its Poisson leaf since $J=0$, and maps onto that spinor orbit. The Poisson rank is therefore at least 92. This implies smoothness: the singular locus is preserved by local Hamiltonian flows and has dimension strictly below 92. The orbit is Lagrangian, with tangent mapping isomorphically to the spinor orbit tangent.

One still has to show that the component of $S$ actually appears in **$y$** in (4). An allowed weight alone is insufficient. If $y$ vanished identically, commuting $M$ with a matrix having blocks $K_{W2}=v$, $K_{W1}=(D-aI)v$, $K_{21}$ chosen to equalize the first two diagonal variations, and all others zero, gives a variation tangent to (4). Its $W1$ block is $(bI-(D-aI)^2)v$. This would force $(D-aI)^2=bI$ identically. Transposition gives the same implication for identically zero $x$.

Here is a differential test contradicting that equation. At a spin translate of $p$ the image of $dJ$ is the annihilator of the vector stabilizer, by symplectic nondegeneracy. For an isotropic annihilator $L$ it contains $\Lambda^2 L$ under the orthogonal trace pairing: the stabilizer is $\mathfrak{sl}(L)\ltimes\Lambda^2 L$. In a dual basis $e_i,f_i$ of $W,W^*$ take $L$ containing

$$
 e_1+f_2,\quad e_2-f_1,\quad e_3+f_4,\quad e_4-f_3
$$

and complete in the required component. The wedge of the first two minus that of the last two projects onto $\mathfrak{sl}(W)$ as a nonzero multiple of $\operatorname{diag}(1,1,-1,-1,0^6)$. This projection is the traceless variation of $D$ up to normalization. Since $a=D=0$ there, the quadratic identity would require its square after a scalar shift to be scalar, impossible for three distinct eigenvalues. Thus both $x,y$ are nonzero covariants. The unique $W$ of charge six in degree three maps isomorphically to $y$. At $p$ this gives, after normalization,

$$
 M(p)=E_{12}+E_{31}.
$$

All other entries except the pivot vanish by (6), including $b$ of degree four. Relabel the three-block to put this in standard Jordan form.

### 7. Fixed locus, singularities and tangent representation

The spinor orbit tangent at the vector in $\Lambda^1 W$ is $W$ together with the wedge of that vector with $\Lambda^2 V$, by the exterior-algebra spin action. Its restriction is $\mathbf1+V+\Lambda^2V$. By the Lagrangian property the tangent to $Z$ adds its dual. The pivot and affine factors add $W+W^*+2\mathbf1$. Thus the fixed tangent in the smooth parent is six-dimensional. The $SL_3$ orbit already has dimension at least six by its moment and lies in the fixed locus. The stabilizer equals the full regular centralizer: their Lie algebras agree and the component group is accounted for by the scalar cube roots, which act as inverse $SL_9$ scalars by (1). Hence the moment is an isomorphism of this orbit onto the regular nilpotent orbit.

Its inverse extends to the whole nilpotent cone. Indeed that cone is normal (the trace-square and trace-cube complete intersection, smooth off a subset of codimension two), and the target is affine. The inverse is homogeneous for cone dilation, because locally at $p$ the dilated point stays in the open fixed orbit and the moment scales quadratically. This equality extends by equivariance and density. The moment is still a left inverse by density, giving a closed embedding. The orbit closure is an irreducible component of the fixed locus by its dimension at $p$. The component is singular on both lower orbits, so the ambient variety must also be singular there, since a reductive fixed locus in the smooth part is smooth. The three-block principal slice is transverse by the orbit calculation. Removing the six trivial directions gives the claimed tangent.

For a refined check let $U=\operatorname{diag}(3,3,3,-1^9)$ and use the grading original degree minus twice the weight of $D_0=\operatorname{diag}(0,-1,1,0^9)$ before the relabelling. It fixes $p$. On $Z$ the correcting diagonal relative to the Kazhdan grading is $h-2D_0$. The two $V$ directions come from $M_{W2}$ and $y_W$ restricted to the last nine, of grades zero and two and $U$-charge $-4$. The $\Lambda^2 V$ direction is the action of the $\Lambda^2W$ root block on the spinor line. Restricting its $H_0$-charge $-3$ and its $SL(W)$ weights gives grade one and $U$-charge one. Dual directions have complementary grades summing to two. These are the characters used in the [independent anomaly calculation](W17-BOUNDARY.md).

**Scope.** This is an algebraic calculation for the specified magnetic quiver. It establishes no identification of the compact theory, real metric or localized defect spectrum at the singular point. The checks evaluate the finite-level inequalities, low characters, transfer identities, anomalies and moment equations. They do not mechanically verify the geometric proof.

AI-generated research note. Internal audit only.
