# Exact and approximate breakup on a null charge plane

**29 December 2026.** In a marked four-dimensional theory with sixteen supercharges, choose a rational split torus factor of signature $(2,2)$ in the charge form. Take as targets the electric-magnetic pairs whose two columns lie in one of its totally null two-planes. This includes the perturbative type IIA momentum and winding charges in the heterotic description of the [helicity calculation](shift-helicity.md). We compare to **arbitrary** constituents in the full electric-magnetic lattice.

There are explicit algebraic moduli at which equality in the supersymmetric mass triangle requires every nonzero constituent of any such target to be a positive multiple of it. Thus a primitive target cannot break up at equality into two or more charged particles. For constituents on the same charge plane we give a power lower bound on the gap. For general constituents a different phenomenon occurs. At precisely the same moduli there are two-body lattice decompositions with zero Dirac pairing and central mass sums converging to the bound. Their charge Gram matrices can both be made very negative. The distinction is important for transporting the spin calculation to an interacting theory.

These are statements about the supersymmetry bound. No assertion that every lattice vector supports a BPS state, or even a particle near its bound, is used.

## 1. A normalization and a charge plane

Use the projections and the mass in [Sen, (2)–(6)](https://arxiv.org/pdf/0707.1563v2). For a pair $\gamma=(Q,P)$ of charge vectors in a real space of signature $(6,n)$ and a positive six-plane, write $\pi$ for positive projection in an orthonormal frame. For the upper half-plane parameter $\tau=\tau_1+i\tau_2$ use
$$
 C=\frac1{\sqrt{\tau_2}}
      \begin{pmatrix}1&0\\-\tau_1&\tau_2\end{pmatrix},
 \qquad Z_\gamma=(\pi Q,\pi P)C,\qquad f(\gamma)=\|Z_\gamma\|_* .      \tag{1}
$$
The norm is the sum of singular values. Its square is the sum of the squared column lengths plus twice the area of their parallelogram, exactly the cited formula up to a common mass factor. In particular $f$ is subadditive.

Take the rational space to be
$$
        (U\oplus U^\vee)\ \perp\ K,\qquad
        U=\mathbb Q^2,\quad
        ((x,d),(x',d'))=x^td'+d^tx',\qquad {\rm sig}\,K=(4,n-2).
$$
Write the torus components of a pair as two real $2$ by $2$ matrices $(X,D)$, giving the $U,U^\vee$ coordinates of the columns respectively. The lattice need only be commensurable with the coordinate lattice. In particular all statements about rational dependence are unaffected by finite-index changes. Use the full integral lattice when testing primitivity. The targets have $D=0$ and zero $K$ part.

In the geometric CHL marking the shift circle and the spectator give the two null pairs. Take the momentum directions as $U$. In [Persson–Volpato, §4, particularly (4.17)–(4.20)](https://arxiv.org/pdf/1504.07260v3#page=27) the first two electric coordinates have steps $1,1$ and the first two magnetic ones $N,1$. In six-dimensional string-string duality type IIA winding gives heterotic fivebranes on the complementary internal directions, as in [Dabholkar–Gomes, §2](https://arxiv.org/pdf/0911.0586v1#page=4). With orientation of the two torus cycles fixed, the relevant lattice identification is
$$
             X=\begin{pmatrix}-h&-N b\\-a&w\end{pmatrix},
             \qquad \det X=-hw-Nab=-NM .                             \tag{2}
$$
Here one winding on the quotient short cycle is $1/N$ of a covering winding and gives one unit on the second magnetic axis. A spectator winding has the orbit of $N$ branes localized around the shift circle and gives $N$ units on the first. The signs encode the antisymmetric interchange of the two cycles. Changing the common fivebrane orientation reverses the determinant and interchanges the two choices of larger spin block below. In this dictionary primitivity is $\gcd(h,a,b,w)=1$, **without** an $N$ on $b$. This application takes the duality dictionary as an input. The following comparison works for any rational torus pair with zero $K,D$ components.

## 2. Algebraic moduli

For a real invertible matrix $A$ take
$$
                  \pi_{\rm tor}(x,d)=Ax+\tfrac12 A^{-t}d .
$$
This is a positive projection since its rows have Gram matrix $I$ for the dual split form. Complete the positive plane using a positive four-plane in $K_\mathbb R$. First impose
$$
                   K\cap\ker\pi_K=0                                  \tag{3}
$$
where $K$ on the left denotes rational vectors. Such planes exist in every open set of positive four-planes. For an algebraic choice take a rational positive basis of a nearby four-plane, completed to a rational basis $e_1,\dots,e_r$ of $K$, $r\le24$ for the models above. Replace $e_1$ by $v=\sum_{j=1}^r t_0^{j-1}e_j$ with $t_0=2^{1/r}/m_0$ and large integer $m_0$. Its pairing with any nonzero rational vector is nonzero by irreducibility of $x^r-2$. Positivity is open. In particular this prescription can be used in a K3 moduli patch where the fixed symmetry is retained. We work on the product subspace without mixing with $K$.

Now choose
$$
 \begin{gathered}
 t=2^{1/13},\qquad U_c=t+i,\qquad V=t^3+i t^9=-\bar\tau,\qquad
 A=\lambda A_0,\quad A_0=\begin{pmatrix}1&t\\0&1\end{pmatrix},\\
            \mu=\frac1{2\lambda^2}=s\sqrt 2,\qquad s\in\mathbb Q_{>0}.
 \end{gathered}                                                       \tag{4}
$$
Use the positive $\lambda$. The scale can vary through this set without changing the following argument. Put $J_0=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, and let
$$
       z_\pm(X)=(1,U_c)X(1,V_\pm)^t,\qquad V_+=V,\quad V_-=\bar V .
$$
For a target the mass is
$$
              f(\gamma)=\frac{\lambda}{\sqrt{\tau_2}}
                                 \max(|z_+(X)|,|z_-(X)|).            \tag{5}
$$
Indeed for a real two by two matrix with columns identified with complex numbers $a',b'$, its nuclear norm is $\max|a'\pm i b'|$. The difference of the two squared entries inside (5) is $-4t^9\det X$. For a general torus projection replace the complex forms in (5) by
$$
                        z_\pm(X)-i\mu z_\pm(J_0 D) .                  \tag{6}
$$
This follows from $A_0^{-t}=-J_0 A_0 J_0$ and complex multiplication by $i$. The $K$ projection can only increase the bound. In fact if $Z$ is obtained by stacking a two-row block $Z_1$ and another block $Z_2$, then
$$
                    \|Z\|_*^2\ge\|Z_1\|_*^2+\|Z_2\|_F^2 ,             \tag{7}
$$
using monotonicity of the determinant of the positive semidefinite column Gram matrix. Here $\|\cdot\|_F$ is the Frobenius norm.

## 3. Simultaneous exclusion of equality

Fix either sign and omit it from $z$. Let $L=\mathbb Q(t)$, of prime degree 13 by Eisenstein. Two simple linear independence properties hold for $\mathcal B=(1,U_c,V_\pm,U_cV_\pm)$.

* The six imaginary parts $\operatorname{Im}(\bar b_i b_j)$, $i<j$, are independent over $\mathbb Q$. Up to signs and rational changes of basis they are $1,t^9,t^{10},t^3,t^{11}+t^9,t^6+2t^5$.
* The ten real parts for $i\le j$ are independent. They span $1,t,\dots,t^9$. In particular the two crossed terms separate $t^4$ and $t^9$, and the terms with $|V|^2=t^6+2t^5$ supply the three successive leading powers 6, 7 and 8.

It follows that for nonzero rational $X$,
$$
 \begin{aligned}
       \operatorname{Im}(\overline{z(X)} z(X'))=0
                          &\iff X'\in\mathbb Q X,\\
       \operatorname{Re}(\overline{z(X)} z(D'))=0
                          &\iff D'=0 .
 \end{aligned}                                                       \tag{8}
$$
Indeed the coefficient arrays are the exterior and symmetric products of the corresponding four-vectors, respectively. In particular $z(X)$ is nonzero. Since $L$ has odd degree, $\mu\notin L$. Thus the imaginary part of $\overline{z(X)}$ times (6) for a putative constituent vanishes if and only if both of (8) apply, with $D'=J_0 D$.

Take an arbitrary finite decomposition into charged constituents and choose a maximizing sign in (5) for the total. Bound each constituent by (7), then by the absolute value in that same sign, then by its real projection onto the direction of $z(X)$. These last projections sum to $f(\gamma)$ by linearity. Equality of the sum of masses to $f(\gamma)$ requires equality at every step. The $K$ parts vanish by (3) and (7). The torus dual parts vanish and all $X'$ are rational multiples by (8). Finally the projection onto the direction forces the multiples to be positive for nonzero charges. This proves the claim even for targets of rank one.

If the target is primitive, each multiple belonging to the lattice must be integral, so no split into two or more nonzero charges is possible at equality. The same exclusion holds at generic moduli in the product family. For each fixed nonproportional split, the nonalignment or nonzero projection established at (4) gives a nontrivial real analytic test. There are only countably many rational pairs. Proportional splits with a wrong sign always fail. This argument concerns generic points and does not exclude special decay loci.

## 4. A quantitative gap and a sufficient support condition

Fix Euclidean norms on the rational coordinate spaces and let $R=1+\|\gamma\|$ for the target. Suppose first that all constituents are on the same four-coordinate plane as the target, with $D=0$ and no $K$ part. Then the total central mass of a split of a primitive target exceeds $f(\gamma)$ by at least
$$
                              c R^{-51},                             \tag{9}
$$
with $c>0$ independent of the target and number of constituents at fixed moduli (4). The same bound applies to a split having a nonproportional constituent in that plane.

For the proof assume the total mass is at most $2 f(\gamma)$, the other case being immediate from (5) and invertibility of the real map $X\mapsto AXC$. Every plane constituent then has $\|X'\|\lesssim R$. For a nonproportional one the nonzero imaginary part in (8) has absolute value at least $c' R^{-24}$. Indeed after clearing fixed denominators it is an algebraic integer, with the other twelve conjugates bounded by a constant times $R^2$. The norm is a nonzero integer. For complex numbers $v_1\ne0,v_2\ne0$ one has
$$
 |v_2|-\operatorname{Re}(\bar v_1 v_2)/|v_1|
 \ \ge\ \frac{\operatorname{Im}(\bar v_1 v_2)^2}{2|v_1|^2|v_2|}.      \tag{10}
$$
This gives (9) on that constituent alone. If all plane constituents in a plane split are proportional, a wrong sign is required by primitivity and gives a larger loss. All constants allow the fixed mass factors in (1) and (5).

More generally suppose that the height of each constituent in a split of total mass at most $2 f(\gamma)$ is at most $S\ge1$, meaning a bound on its full Euclidean norm. For a nonzero $K$ component the pairing with $v$ in (3) has size at least a constant times $S^{-(r-1)}$ by the same norm argument, and $C$ is fixed invertible. The loss in (7) after taking square roots is therefore at least $c S^{-2(r-1)}/R$. For a torus constituent with the nonzero imaginary part of §3, use the degree-26 field $L(\sqrt 2)$, where the conjugate bounds now cost $O(R S)$. The contribution in (10) is at least $c (R S)^{-50}R^{-3}$. Hence, decreasing the constant if needed, every such charged split of a primitive target has gap at least
$$
                            c R^{-53} S^{-50}.                       \tag{11}
$$
This bound is deliberately coarse. The wrong-sign case is again immediate.

A useful sufficient hypothesis for $S\lesssim R$ would be the following two inequalities for actual constituents of mass $m'$ in the vacuum, with **one** constant $C_0$,
$$
            Q'^2,\ P'^2\ \ge -C_0(1+m'^2) .                           \tag{12}
$$
Here the squares are for the indefinite charge form. Indeed (1) bounds the positive projections by $O(m')$. Equation (12) would then bound the negative projections, hence the full norms at fixed moduli. A weaker assumption, finiteness of the set of particle charges below each finite mass, already gives a strictly positive gap at each fixed primitive site by §3. Neither assumption is needed in the four-coordinate sector. We do not infer (12) for all interacting particles from perturbative oscillator positivity.

## 5. Arbitrarily close mutually local tests even at the algebraic point

Here is an obstruction to removing the support condition from the full-lattice argument. We use only the torus directions of the full electric-magnetic lattice, now allowing both $X'$ and $D'$. Write $G=A_0^t A_0$. Consider the real hyperplane $\mathcal H$ of matrices $D'$ for which $X^t D'$ is symmetric. This is precisely zero symplectic charge pairing with the target, since its two columns are in $U$. It is rational of dimension three for every nonzero $X$. The projected torus matrix before right multiplication by $C$ is
$$
                         A(X'+\mu G^{-1}D') .
$$
For the proof we can work with a common positive integral multiple $m_1$ of all integral coordinate pairs so that they belong to the charge lattice.

**Density.** The additive subgroup
$$
      M_2(\mathbb Z)+\mu G^{-1}(\mathcal H\cap M_2(\mathbb Z))
$$
is dense in $M_2(\mathbb R)$. Otherwise a nonzero integral matrix $E$ would give a character trivial on it modulo one, by the closed subgroup criterion on a torus. Then
$$
      \mu\langle E,G^{-1}D'\rangle\in\mathbb Z,\qquad
                 G^{-1}=\begin{pmatrix}1+t^2&-t\\-t&1\end{pmatrix}
$$
for every indicated $D'$, with Frobenius inner product. As $\mu\notin L$, the pairings vanish. Independence of $1,t,t^2$ makes $\langle E,S D'\rangle=0$ for every symmetric real $S$ and $D'\in\mathcal H$. This puts the whole image $S\mapsto S E$ in the line $\mathcal H^\perp$. A nonzero column of $E$ would give a two-dimensional image on that column alone. This proves density, also for the subgroup multiplied by $m_1$.

We can therefore approach $\alpha X$ for fixed $0<\alpha<1$ by the projected matrices $X'+\mu G^{-1}D'$ in the lattice with $D'\in\mathcal H$. The complementary constituent has matrix tending to $(1-\alpha)X$. We may choose both projected matrices off the line through $X$ by density. Continuity gives a mass sum strictly above but converging to $f(\gamma)$. The two constituents have zero mutual pairing because the first has zero pairing with the target.

We can further take the least singular value of $D'$ to infinity. Choose a fixed invertible $D_0$ in $\mathcal H$ with entries divisible by $m_1$. For rank two $X$ use a multiple of $X^{-t}$. For rank one $X=c d^t$ it suffices to map $c$ to $d$ by the transpose of an invertible rational matrix, taking rational factors and clearing denominators. Arbitrarily large integer multiples of $\mu G^{-1}D_0$ return arbitrarily close to zero modulo $m_1 M_2(\mathbb Z)$ by compact torus recurrence. Add such multiples to each approximation, compensating by integral multiples of $m_1$ in $X'$. The error can be kept arbitrarily small compared with the distance to the line, and the new multiple can dominate the previous norm of $D'$ by any desired factor. Now $X'=-\mu G^{-1}D'+O(1)$, whence the charge Gram matrix of the first constituent is
$$
               X'^tD'+D'^tX'=-2\mu D'^t G^{-1}D'+O(\|D'\|) .
$$
The leading form dominates in both directions by the construction using $D_0$, and the same is true for the complementary constituent. Both Gram matrices tend to negative infinity in the sense of quadratic forms.

This is a sequence of **lower bounds** on possible physical thresholds. It is not evidence that there are particles close to them. The argument rules out obtaining a uniform gap by minimizing the central mass alone over all mutually local charge decompositions. Even with a gap to charged breakup, neutral radiation and the proportional splits for nonprimitive charges require separate control. The [checks](checks/null_alignment.py) verify the coefficient ranks, polar comparison, mutual-locality algebra and gap exponents.
