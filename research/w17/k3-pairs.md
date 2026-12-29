# Two rigid instantons and the diagonal gauge group on smooth K3

**Classical heterotic gauge backgrounds, 29 December 2026.** Fix a marked smooth hyperkähler K3 surface with its metric. Let $G$ be the semispin group of the $D_{16}^+$ heterotic string. We count anti-self-dual (ASD) $G$-connections of instanton number 24 whose parallel gauge algebra is exactly the diagonal $\mathfrak{so}(8)$ of the [torus calculation](k3-weights.md), up to conjugacy. The diagonal acts on eight-dimensional vectors with a real multiplicity space of dimension four. The question concerns a fixed embedding type.

**Result.** Write $L=H^2(X,\mathbb Z)$, $P=H^2_+(X,\mathbb R)$, $V=L/2L$ and $Q(\bar x)=x^2/2\bmod2$. For each nonzero obstruction $t\in V$ to vector structure, the gauge classes correspond to unordered pairs
$$
 \{a,b\}\subset V,\qquad Q(a)=Q(b)=1,\quad a+b=t,\qquad
 a,b\notin B_P:=\{\bar x:x\in L\cap P^\perp,\ x^2=-6\}.             \tag{1}
$$
For $t=0$ there are none. Generically there are **523,776** choices for each $t\ne0$, and on every smooth metric there are **at least 260,608**. No diffeomorphisms or dualities are divided out. Each factor of the reduction is rigid and the full bundle has charged zero modes giving nine adjoint hypers in the usual six-dimensional counting. The connected group inside $G$ is $\operatorname{PSO}(8)$ at level four. These claims concern the gauge background and its linearized spectrum, without assuming the existence or distinctness of exact string vacua.

## 1. A minimal projective connection

For an $SO(3)$ bundle use $k=-\langle p_1,[X]\rangle/4$. In a $U(2)$ lift $E$,
$$
 k=c_2(E)-c_1(E)^2/4,\qquad w_2=\overline{c_1(E)}.
$$
We identify degree-four classes with their integrals. Such a lift exists with any chosen integral lift of $w_2$ since the determinant obstruction has zero Bockstein and tensoring by a line bundle changes the determinant by twice its class. The odd flux sector and its first instanton number $3/2$ are classical. See [Vafa and Witten §4, especially (4.2) and the discussion of $Z_{\rm odd}$](https://arxiv.org/pdf/hep-th/9408074v2#page=56). A minimum given only for integral $k$ could miss this sector.

For an irreducible ASD connection the complex adjoint bundle $A$ has rank three, $c_1=0$, $c_2=4k$. For any induced complex structure it is Hermitian–Yang–Mills of slope zero. All holomorphic sections are parallel by the Bochner identity. Thus $h^0=h^2=0$ by irreducibility and Serre duality, and K3 Riemann–Roch gives
$$
                          h^1(A)=4k-6.                              \tag{2}
$$
In particular $k\ge3/2$. At equality $Q(w_2)=1$ and the connection is infinitesimally rigid.

We detail existence and uniqueness, including changes of metric. We use the [K3 period description recalled by Degen, p. 3](https://arxiv.org/pdf/2011.13298v1#page=3), the [Uhlenbeck–Yau correspondence](https://doi.org/10.1002/cpa.3160390714) in the form of [Verbitsky, Theorem 3.6](https://arxiv.org/pdf/math/0107182v11), and ASD compactness.

**A lift of square two.** Let $Q(a)=1$. In $L=U^3\oplus E_8(-1)^2$, if a hyperbolic coordinate is odd, take it to be one. Changing its partner by even steps then gives square two. Otherwise in the two $E_8(-1)$ summands choose a representative $y$ of the nonzero residue. By unimodularity there is a $z$ with $y\cdot z$ odd. Replacing $y$ by $y+2z$ if necessary makes its square two modulo eight. A hyperbolic pair $(2,2s)$ corrects by $8s$. Denote the resulting primitive class of square two by $h$.

**Existence on a dense set.** For a generic positive period three-plane $P$, the projection of $h$ is nonzero and no integral class independent of $h$ has projection collinear with it. Each excluded condition is a proper real algebraic condition on planes, with only countably many classes. Indeed the projection of two independent vectors can have rank two on an open set of planes. This open rank condition meets the positive planes. Rotate the complex structure within the given metric so that the Kähler direction is the projection of $h$, with positive pairing. The Picard lattice is then $\mathbb Zh$ and $h$ is ample. Write $H=\mathcal O(h)$.

For completeness $|H|$ is a base-point-free net. Riemann–Roch and Kodaira vanishing give three sections. Every divisor in the system is integral by primitivity and Picard rank one. In particular there is no fixed divisor. After resolving possible base points, the map cannot have a curve as image, since a nondegenerate plane curve has degree at least two and a general line would give distinct fibers, contradicting integrality. Hence the moving self-intersection $2-\sum m_i^2$ is positive. If there is a base point this is one and the K3 would be rational. The net gives a finite double plane since $H$ is ample.

Use the evaluation quotient
$$
              0\longrightarrow H^{-1}\longrightarrow
              \mathcal O_X^3\longrightarrow E\longrightarrow0 .
$$
It has $c_1=h$, $c_2=2$. It is slope stable. Indeed a destabilizing saturated line would have class $nh$ with $n\ge1$. The torsion-free quotient is globally generated with determinant $(1-n)h$, forcing $n=1$. Its map to its double dual would give a nonzero map $E\to\mathcal O_X$, impossible by independence of the three sections. The trace-free part of the Hermitian–Yang–Mills connection is ASD because primitive real $(1,1)$ forms on a Kähler surface are anti-self-dual. The use of **different** complex structures for two choices of $a$ does not change the metric or the ASD equation.

**Every smooth metric.** Approximate the given metric by these generic marked hyperkähler metrics, with smooth convergence after choosing representatives. Take an Uhlenbeck subsequence. We use the usual local compactness and removal of point singularities for bounded-energy ASD connections with smoothly converging metrics, as in [Feehan §4.1, especially the discussion at Proposition 4.3](https://arxiv.org/pdf/1504.05741v1#page=38). The bundle is unchanged off finitely many points, so $w_2$ is unchanged on $X$. Each bubble on $S^4$ lifts to $SU(2)$ and loses at least one integral unit. Equivalently the difference of the two values of $k$ is integral by the lift formula for fixed $w_2$.

A loss would leave $k=1/2$, impossible in the irreducible case by (2). A reducible on a simply connected base splits into a trivial axis and an oriented plane with integral Euler class $x\perp P$ and $x^2=-4k$. For $k=1/2$ this is a root perpendicular to $P$, excluded for every smooth hyperkähler K3 metric. Thus the limit has $k=3/2$.

**Uniqueness.** Rotate using the same positive lift $h$ but now allow arbitrary Picard rank. Give two lifts of the projective connections the same harmonic determinant connection of class $h$. They are polystable with the same slope, since the determinant is of type $(1,1)$ and has constant contraction with the Kähler form. Both have rank two, first class $h$ and second class two. Riemann–Roch gives $\chi(E_1,E_2)=2$. Serre duality forces a nonzero map in some direction. Such a map is parallel by the Hermitian–Yang–Mills equations on the Hom bundle. A rank-two map identifies them and a rank-one map also identifies their complementary lines via the common determinant. The projective connections are gauge equivalent. In particular the class is reducible exactly at $a\in B_P$, since the harmonic plane connection of Euler class $x$ gives the converse there.

## 2. Holonomy and instanton number

Set $W=\mathbb R^4$, $D=\mathbb R^8$. The column group $SO(W)$ acting on $W\otimes D$ lifts through $\operatorname{Spin}(32)$ and $-I_W$ dies in $G$, as in [the four-dimensional construction §1](centerless.md). Thus the structure group available in the connected centralizer of the diagonal algebra is
$$
                  PSO(W)=SO(3)_1\times SO(3)_2 .
$$
The Lie centralizer is exactly $\mathfrak{so}(W)$ by the real vector representation. The connected group centralizing $PSO(W)$ is the diagonal $PSO(D)$ by the same argument. In this direction there are four copies, so the lift exists and $-I_D$ is represented by the all-half shift in $D_{16}^+$. The index of the diagonal algebra is four by trace.

The full holonomy is connected by simple connectivity of $X$. If a projection is a proper connected subgroup of $SO(3)$, it fixes an axis and leaves an additional parallel gauge generator. If both projections are onto, the only proper connected possibility is a graph by simplicity. All automorphisms of $SO(3)$ are inner. The diagonal graph preserves a line and its complement in $W$ up to common sign, by the action on quaternions. The two orthogonal projectors tensored with skew endomorphisms of $D$ give more currents than the diagonal ones. Hence the required holonomy is the whole product. Conversely two distinct irreducible minimal factors have this holonomy. A graph reduction would identify the two projective bundles and connections, excluded by their distinct $w_2$. Identical minimal classes give a graph by uniqueness.

The relevant gauge algebra decomposition over $\mathbb C$ is
$$
 \mathfrak{so}(32)_{\mathbb C}
   =(A_1\oplus A_2)\otimes({\bf1}\oplus{\bf35}_v)
       \ \oplus\ ({\bf1}\oplus A_1\otimes A_2)\otimes{\bf28}.         \tag{3}
$$
Here $A_i$ denotes the complex three-dimensional adjoint of the corresponding $SO(3)$ or the associated bundle. This follows from the exterior square of the tensor product, with $\operatorname{Sym}^2_0 W_{\mathbb C}=({\bf3},{\bf3})$. For the ASD-positive normalization use the invariant polynomial of half the vector trace, or $1/60$ of the adjoint trace. This fixes the sign by taking the Chern number positive on an ASD $SU(2)$ instanton, compare [Kaidi, Tachikawa and Yonekura (2.4)](https://arxiv.org/pdf/2411.04344v1). No global 32-vector bundle is required. Equation (3) gives
$$
       c_2(\operatorname{ad}_{\mathbb C})=(36+28\cdot3)4(k_1+k_2),
       \qquad k_G=8(k_1+k_2).
$$
Thus $k_G=24$ forces equality in both lower bounds (2).

The obstruction to vector structure is $w_2^{(1)}+w_2^{(2)}$. On either factor the nontrivial fundamental loop lifts from $SO(3)$ to a path ending at $-1$ in its quaternion group, acting by $-I$ on $W$ and hence on the 32-vector. The signs multiply for the two factors. This is the $\widetilde w_2$ convention of [Berkooz et al. §5.2](https://arxiv.org/pdf/hep-th/9605184v1). The result applies to both possible squares of the nonzero total class. Conjugation of full holonomy can only change its factors by inner automorphisms and exchange. Exchange is realized by reflecting $W$ on eight copies and lifting the resulting proper orthogonal map. Thus (1) counts gauge classes for the specified embedding.

## 3. Counting

For $V$ with its nondegenerate mod-two pairing $(\ ,\ )$ the sign sum is
$$
                 \sum_{w\in V}(-1)^{Q(w)}=2^{11}.
$$
Each hyperbolic plane contributes two, and the two identical rank-eight terms contribute the square of a sign sum of absolute value $2^4$ by character orthogonality. For $t\ne0$, expansion of the odd indicators uses
$$
  \sum_w(-1)^{Q(w)+Q(w+t)}
          =(-1)^{Q(t)}\sum_w(-1)^{(w,t)}=0 .
$$
This gives $2^{20}-2^{10}$ ordered pairs and $2^{19}-2^9=523776$ unordered ones. Generically $B_P$ is empty.

On any metric, $B_P$ is contained in the odd part of the mod-two image $S$ of the negative lattice $L\cap P^\perp$. Its dimension $r$ is at most 19. Let $d=\dim(S\cap S^\perp)\le22-r$. Squaring the sign sum on $S$ gives
$$
      \left(\sum_{w\in S}(-1)^{Q(w)}\right)^2
       =2^r \sum_{u\in S\cap S^\perp}(-1)^{Q(u)}\le 2^{22}.
$$
Thus there are at most $2^{18}+2^{10}=263168$ bad classes. Each can remove at most one pair for fixed $t$. This proves the uniform lower bound. The exact subtraction from the generic number is
$$
      |\{w\in B_P:Q(w+t)=1\}|-\tfrac12|B_P\cap(t+B_P)|.
$$

## 4. Zero modes and limits of the inference

At $k_i=3/2$ the bundles $A_i$ have $c_2=6$ and no zero modes in $H^1$. The tensor product has rank nine, $c_2=36$ and no parallel section by full holonomy, hence $h^1=18$. In (3) this gives nine adjoint hypermultiplets in the real representation, with no charged $\mathbf{35}_v$ zero modes and no bundle singlet deformations in the linearized count. With the usual twenty geometric and antisymmetric tensor hypers this reproduces the [geometric orbifold count](k3-weights.md). The cohomology count does not assert unobstructed nonlinear deformations in charged directions.

There is a distinction relevant to W17. The weight $(1,1,1,1)$ occurs in neither $\mathbf{28}$ nor $\mathbf{35}_v$. Even **all** linear internal Kaluza–Klein harmonics of the ten-dimensional gauge field use only (3), so none carries that weight. The light twisted states of the orbifold are outside this argument, as are string oscillator states, bound states and nonperturbative sectors. Two gauge quanta already suffice if disconnected multiparticle states are allowed. A counterexample would need a bound in the full single-particle spectrum and a restriction on all magnetic readings at the same coupling. Matching the integrated instanton number is also weaker than solving the corrected heterotic equations.

The [finite check](checks/k3_pairs.py) uses the two $E_8$ Cartan matrices and three hyperbolic planes, checks the square-two lift correction and counts the odd classes directly over all $2^{22}$ residues. It also verifies sample autocorrelations of both types, the dimension bound and the indices in (3). The deformation, compactness and holonomy arguments require mathematical review.
