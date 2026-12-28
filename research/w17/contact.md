# A quartic threshold bound for regular aligned amplitudes

**Ward theorem.** In six-dimensional $(1,1)$ supersymmetry, consider any process with $N\ge4$ massive half-BPS external legs, all physical central charges on one oriented ray and at least one incoming and one outgoing leg. Work in the common center of mass near zero relative momenta. If the amplitude is a holomorphic germ on the complex mass shell in smooth analytic spin frames and satisfies the supersymmetry equations, it vanishes to at least **fourth order** in the relative momenta. This order is sharp for the linear Ward equations. Extra selection rules or statistics can increase the order. The statement allows arbitrary external superspins.

For three massive legs the corresponding bound is linear, as in [the relative vector test](aligned.md#2-the-relative-vector-for-a-two-body-splitting). For an amplitude with poles or cuts, holomorphy at the common threshold is a real restriction. In particular the result cannot be applied to a contact term that satisfies the Ward equations only after adding exchange diagrams.

## 1. Exact relative coordinates

Let $K(p)$ be the upper right block of the [spatial Clifford matrix](quadrupole.md#2-the-massless-matrix-element) for a five-momentum $p$. A half-BPS leg of mass $m>0$, energy $E=\sqrt{m^2+p^2}$ and central charge $+m$ has supercharges
$$
 Q(\epsilon)=\gamma\left(\sqrt{E+m}\,\epsilon_+
                          +K(p)\epsilon_-/\sqrt{E+m}\right) .
$$
The squared Clifford form has diagonal blocks $E\pm m$ and off-diagonal block $K(p)$ since $K(p)^tK(p)=p^2 I$. Take the positive branch of the square root near rest.

On each side of the process combine the Clifford copies by the orthogonal changes in the leg index that take the unit vector proportional to $(\sqrt{E_i+m_i})_i$ to the first coordinate. These changes and their spin lifts can be chosen analytic locally, by completing a frame near its value at rest. The five-vectors $p_i/\sqrt{E_i+m_i}$ have zero first coordinate after this change, by conservation of spatial momentum on each side. The remaining five-vectors are local coordinates on the momentum-zero slice. Indeed their differential at rest sends $p_i$ to $p_i/\sqrt{2m_i}$ followed by the fixed orthogonal change and deletion of the identically zero component. This is an isomorphism on the slice.

Write $X_\ell$ for the resulting relative momenta on the outgoing side and **$i$ times** the relative momenta on the incoming side, indexing both by $1\le\ell\le d=N-2$. Here the factor $i=\sqrt{-1}$ gives a complex coordinate choice. Charge conservation gives equality of the two sums of masses. Since $p_i^2/(E_i+m_i)=E_i-m_i$, the entire energy condition in these variables is the single quadric
$$
                        X^2=\sum_{\ell=1}^d X_\ell^2=0 .                \tag{1}
$$
This includes one leg at rest on one side and any multiplicity on the other.

The eight large charges act on the two first Clifford copies with common normalization. Their Ward identities identify these factors, leaving an ordinary graded space of relative matrices. The eight remaining Ward operators on it are
$$
 D_j(X)=\sum_{\ell=1}^d\gamma_\ell(K(X_\ell)e_j),\qquad
             \{D_i(X),D_j(Y)\}=2 B_{ij}(X,Y) I,
 \qquad B(X,Y)=\sum_\ell K(X_\ell)^t K(Y_\ell).                        \tag{2}
$$
Here $e_j$ runs over an eight-dimensional parameter basis, and $\gamma_\ell$ are anticommuting standard Clifford copies. For the sign, on a homogeneous matrix $A$ the incoming odd action $A\mapsto-(-1)^{|A|} A\gamma$ squares to $-I$. Dividing this action by $i$ gives a standard Clifford copy paired with the incoming coordinate $i p/\sqrt{E+m}$. The relative operators anticommute with the large Ward operators and hence act on their common kernel. Extra spin labels contribute multiplicities. In particular $D_i(X)D_j(X)+D_j(X)D_i(X)=2\delta_{ij}X^2$.

## 2. A line on the null quadric

The Ward equations are $D_j(X)A(X)=0$. On (1) the leading nonzero homogeneous term of a holomorphic germ is a homogeneous polynomial $P$ modulo $X^2$, with the same equations. One can take terms in order and remove multiples of the quadratic relation. The grading works exactly since (1) is homogeneous and (2) is linear.

Choose null $X,Y$ with $X\cdot Y=0$ and $B(X,Y)$ invertible. Then $B$ is skew by Clifford polarization. Such pairs exist for $d\ge2$. In the octonion basis of the [checks](checks/contact.py) take
$$
 X=(e_1,i e_1,0,\ldots),\qquad Y=(e_2,i e_3,0,\ldots)
$$
with $e_i$ now spatial coordinate vectors. Here $K(e_1)=I$ and $B=K(e_2)-K(e_3)$ has square $-2I$.

Set $P_j=D_j(X)$ and $R_j=D_j(Y)$. Each family anticommutes within itself and the mixed anticommutator is $2B$. On this nondegenerate sixteen-dimensional Clifford subspace use the exterior model
$$
                R_j=L_j,\qquad P_i=2\sum_j B_{ij}I_j ,
$$
where $L$ denotes wedge and $I$ contraction in eight variables. Every representation is a sum of such modules. Put $\Omega_{ij}=-(2B)^{-1}_{ij}$ and $\omega=\sum_{i<j}\Omega_{ij}e_i\wedge e_j$. On the line $X+tY$ the joint kernel is
$$
                        \exp(t\omega)\otimes V_0 ,
$$
with $V_0$ the vacuum multiplicity space. Indeed conjugating $P_i+tR_i$ by multiplication with this exponential removes the wedge term, since $2B\Omega=-I$. The joint contraction kernel consists just of degree zero. Invertibility makes $\omega^4$ nonzero. Thus every polynomial solution on the line has exterior degree-zero component $a(t)$ and degree-eight component $t^4\omega^4 a(t)/4!$. If its polynomial degree is below four it vanishes.

The admissible $X$ contain an open piece of the null quadric. For example transport the displayed pair by small complex orthogonal transformations of the full $5d$ coordinate space. The null cone is smooth away from zero and those transformations move the first vector over a neighborhood in the cone. Explicitly for any tangent $v\perp X$ choose $b$ with $b\cdot X=1$. The skew map $v b^t-b v^t$ takes $X$ to $v$. Invertibility of $B$ persists by continuity. The argument transports only the **pair of points**, without postulating this orthogonal group as a physical symmetry. A polynomial zero on this open piece vanishes on the irreducible complex quadric. Hence the leading degree is at least four, including at exceptional kinematics.

## 3. A quartic solution independent of the line proof

In the same real Clifford convention take $J=K(e_6)K(e_7)$, using two of the extra Clifford directions. It is skew, squares to $-I$ and commutes with all $K(e_i)$, $1\le i\le5$. Write $E$ for its $+i$ eigenspace of dimension four. It and $\bar E$ are complementary isotropic subspaces for the bilinear form. Use them in all relative Clifford copies, with $E$ acting by creation on a common vacuum $v$. For a basis $b_1,\ldots,b_4$ of $E$ the polynomial
$$
      D(b_1;X) D(b_2;X) D(b_3;X) D(b_4;X) v,\qquad
                  D(b;X)=\sum_j b_j D_j(X)
$$
solves the equations. A fifth parameter in $E$ gives zero by antisymmetry. Parameters in $\bar E$ act by contraction, anticommute through on (1) and kill the vacuum. At the explicit $X$ in §2 the four creators are independent already in the first copy. Thus the degree is attained. This constructs a solution of the linear equations. It supplies neither a local completion with prescribed external statistics nor an interacting string vertex.

The [independent calculation](checks/contact.py) verifies the boost, all polynomial coefficients of the exterior solution on the line and the primitive quartic minors in the second polarization. In particular the latter have no common factor on the line.

## 4. Scope for charged thresholds

A useful variant handles meromorphic terms. Multiplying by scalar denominators preserves the linear Ward equations. If a single such factor makes an amplitude regular and vanishes quadratically on the common scaling to rest, the amplitude is $O(|X|^2)$ along generic fixed directions where that leading denominator does not vanish. With two quadratic denominators the degree count allows a nonzero constant. Multichannel factorization, cuts and angular behavior near the pole loci still matter. The [explicit massless exchange sum](aligned.md#3-crossing-a-complete-massless-multiplet) tests a simple pole directly. Regularity of amputated vertices and persistence of the massive poles are separate physical questions.
