# The right rotation and magnetic detection at order five

Fix the six-dimensional theta-on island and [lattice embedding and Clifford conventions](rr-link.md). The following result applies to all abelian magnetic groups preserved by one explicitly constructed symmetry. We check its action on the toroidal data and the perturbative level-matching test. Its extension to every nonperturbative defect remains a physical hypothesis.

## 1. Constructing the symmetry

Let $A=A_4$, $E=A^*+\mathbb Z\rho/5$, $\Gamma=E^*/5$ and $\Lambda=\Gamma^*=5E$. Put $m=(1,2,2,1)^t$ and $\rho=(2,0,0,4)^t$ in simple-root coordinates. In the ambient zero-sum description these are $(1,1,0,-1,-1)$ and $(2,-2,0,4,-4)$. The required character $[m]$ on $\Gamma$ has kernel precisely $E$ and reading $4/5$ at $Q=m/5$.

Let $\sigma$ permute the ambient coordinate basis cyclically in the order $3,5,1,2,4$ using one-based indices. It advances the coordinate label of each basis vector by one when labels are its $\rho$ component modulo five. Then
$$
 \sigma=\begin{pmatrix}0&0&0&-1\\1&0&0&-1\\1&0&-1&0\\0&1&-1&0\end{pmatrix},
 \qquad
 \sigma\rho-\rho\in 5A^*,\qquad
 \sigma m-m-2\rho\in 5A^* .
$$
This preserves $E,\Gamma,\Lambda$. In the coordinates $\pi(y)=(\rho\cdot y,m\cdot y)^t\bmod5$ on $A/\Lambda$, with the Cartan pairing indicated by dots, the induced matrix is
$$
 \begin{pmatrix}1&0\\3&1\end{pmatrix}.
$$
A character on this plane detecting the twisted generator in its first coordinate therefore produces $[m]$ by subtracting its transform and multiplying by a unit. For example, a reading with coordinates $(2,0)$ is blind to $Q$ individually, but its orbit detects it. On electric charges $\sigma Q=Q+2\rho/5\bmod A^*$.

Use $U,J,K,R,S,\theta=t/5$ and the shear $T_\theta$ of [the link calculation](rr-link.md). Write $S_\pm$ for the even and odd restrictions, $\iota(y)=(y,c(y)\theta)$ and $G=T_\theta(R\oplus S_+)T_{-\theta}$. The right rotation $V$ is the product of reflections in the negative roots $J(e_3-e_i)$ for $i=4,2,1,5$ in this order, taking simple coordinates of each ambient difference. It fixes the $K$ plane and acts by $\sigma$ on $J$. The spin lift $U_\sigma$ is the product of the four Clifford matrices with sign giving order five. It commutes with $S$ and
$$
        (t-U_\sigma t)/5=(0,0,0,0,0,-1,0,0)^t
$$
in odd bit-mask order. Thus $V'=T_\theta(V\oplus U_{\sigma,+})T_{-\theta}$ is integral, commutes with $G$ and preserves the theta background modulo an RR gauge transformation.

Write $g=(d,G)$ with $d=\iota(J\rho)/5$, $N=1+G+\cdots+G^4$, $D$ the Cartan matrix and $\delta=(\sigma\rho-\rho)/5$. Put $e=(0,-D\delta,0)$ in the split NS and RR basis. Then $N((V'-1)d-e)=0$ by projection onto the fixed graph. Set
$$
 h=\frac15\sum_{i=0}^3(4-i)G^i((V'-1)d-e).
$$
It follows that $(1-G)h=(V'-1)d-e$. The affine map $W=(-h,V')$ commutes with $g$ modulo integral translations. Its fifth power is also an integral translation. In NS coordinates $-h_{\rm NS}=K(4,4,0,2)^t/5$. Thus the compensation uses precisely a left shift. Both shifts have squared length $40/25$ in their respective positive chiral metrics. Compatible sign cocycles for the rotation group can be chosen by multiplying all 25 transforms of a lattice sign cocycle. The commutator is unchanged since 25 is odd. On a free abelian lattice that determines the cohomology class.

An integral torus commutator should not simply be imposed on twisted states. There is a more stringent check. Consider the worldsheet group $F=C_5\times C_5$ before the first gauging. For an ordinary finite symmetry its bosonic associator anomaly is in $H^3(F,U(1))\simeq H^4(BF,\mathbb Z)$, detected here by restrictions to the two axes and the diagonal. Indeed Künneth gives the basis $u^2,uv,v^2$ with coefficients modulo five, so restriction to $(a,b)$ is evaluation of this binary quadratic form at $(a,b)$. Spin refinements do not supply a new five-primary class in this degree. In the spin bordism spectral sequence the positive-degree spin coefficients up through degree three are two-primary or zero. For the cyclic modular phase test see [Robbins, Sharpe and Vandermeulen, §3, (3.9) ff.](https://arxiv.org/pdf/2106.00693).

* The first axis is the original island of [Baykara, Parra De Freitas and Tarazi, (2.21)–(2.22)](https://arxiv.org/pdf/2502.19468). The other has the left and right oscillator data exchanged and the same invariant shift norm, with a Weyl-permuted shift. The invariant zero-mode lattices are isometric. In particular $5\cdot40/(2\cdot25)=4$ and the oscillator fractions agree up to the overall interchange. Thus both pass the same cyclic level-matching test.
* Every mixed generator $g^iW^j$ with $ij\ne0\bmod5$ rotates both sides by nontrivial powers of a Coxeter element. There are no fixed real directions. Any NS translation is then removed by conjugation by a real torus translation. The two oscillator angle multisets coincide up to signs and permutation, with the order-five spin lift. No left-right mismatch remains. The check covers all 16 mixed elements.

This test leaves the action on the complete nonperturbative defect spectrum open.

## 2. No bounded denominator hypothesis

Let $\mathbb T=A_\mathbb R/\Lambda=\operatorname{Hom}(\Gamma,\mathbb R/\mathbb Z)$. Suppose the subgroup $T$ generated by all physically realized abelian confined characters is invariant under $\sigma$. Write $C^\vee$ for their common kernel on $\Gamma$. Then
$$
 \boxed{ C^\vee\subseteq E\quad\Longleftrightarrow\quad
          T\text{ is infinite or }5\mid |T|. }
$$
If $T$ is infinite then in fact $C^\vee=\{0\}$. The group need not be closed. A single infinite-order reading or a single reading of order divisible by five suffices, and so does a collection of finite readings with unbounded denominators.

**Proof.** The fixed subgroup $\mathbb T^\sigma$ has precisely five elements since $1-\sigma$ has determinant five and no real kernel. It is generated by $[m]$ from the lattice identities. If $T$ is finite of order divisible by five, take an element of order five. On the five-torsion $\sigma-1$ is nilpotent by $(\sigma-1)^5=\sigma^5-1=0$ there. Its last nonzero iterate on the element generates the fixed subgroup. Consequently $[m]\in T$. The [symmetry script](checks/symmetry.py) tests all 625 elements. The dimensions of the successive kernels grow by one until dimension four.

If $T$ is infinite, any nonzero charge $q$ annihilating $T$ would have all its $\sigma$-translates annihilating it. The rational characteristic polynomial on $\Gamma$ is the irreducible $\Phi_5$. Hence those translates span a finite-index lattice. Its annihilator is finite, an impossibility. This also proves density via Pontryagin duality. Finally if $T$ has finite order $N$ prime to five, $NQ$ annihilates $T$ and has $[m]$-reading $4N/5\ne0$. For a formulation requiring a discrete magnetic superlattice the infinite case establishes only the inclusion.

For W17 itself, let $\mathcal S$ be the set of sites passing the electric test. The equivalence is exact if $\mathcal S=E$ in the chosen particle convention. If $E\subseteq\mathcal S$ it is sufficient. To use the finite prime-to-five alternative against W17 one must verify an invisible failure, for example $NQ$ in this same physical vacuum. A failure at $Q$ alone need not suffice.

## 3. What a pair of ordered readings would imply

Take the unfluxed D6 normal $b$ of [the link calculation, (1)](rr-link.md) and allow a real translation $(z,u)$ in the parent vector torus. Let $H$ be the affine map with that translation and linear part $T_b$. Define $H_j=g^j H g^{-j}$, $P=H_0 H_1 H_2 H_3 H_4$ and $P'=H_1 H_0 H_2 H_3 H_4$. Products act on columns from the rightmost factor first. Write $Y=\sum_{j=0}^4R^jz$ and $Z=(1-S_-)^{-1}$. As translations modulo the parent periods,
$$
 \begin{aligned}
 P&=\iota(Y)+(0,c(w+Y)Zb),\\
 P-P'&=(0,U_b z),\qquad U_b z=c(Rz)b-c(z)S_- b .
 \end{aligned}
$$
Indeed the linear parts $T_{S_-^j b}$ cancel. The translations before the ordered cross terms are $G^j(z,u)-(0,j c(w)S_-^j b/5)$. Use the zero norm sums on both spin parities and $\sum j S_-^j=-5Z$. The remaining cross term is
$$
 \sum_{i<j}c(R^jz)S_-^i b=c(Y)Zb .
$$
For the component $z=Y/5$ this follows by the weighted sum. For $z=(1-R)d$ the sum telescopes to $\sum_i c(R^{i+1}d-d)S_-^i b=0$ by Clifford covariance and the two zero norm sums. The swap changes just one cross term.

The graph map $y\mapsto\iota(Jy)$ from $\mathbb T$ into the parent torus is injective. Its kernel before quotienting consists of integral $y$ with $c(Jy)t\equiv0\bmod5$, exactly $5E$ by the residue calculation. The undressed $P$ represents $[m]$. In contrast, $z=-w/5$ gives $Y=-w$ and $P=-\iota(w)$, which is integral. Thus the forward formula by itself permits complete screening.

**Conditional test.** Suppose $P$ and $P'$ with the same dressing are both readings in the graph of the physical subgroup $T$ of §2. Suppose also that $T$ is invariant under $\sigma$. Then $C^\vee\subseteq E$. Otherwise §2 gives a finite order $N=|T|$ coprime to five. Thus $NU_b z$ is integral. In the stated Clifford bases $\det U_b=256$ by [direct integer calculation](checks/link.py), so $256Nz$ is integral. The dressing contribution to $P$ is additive in $z$, independent of $u$ and integral for integral $z$, as is also immediate from the integral conjugation formula for the difference from the undressed word. Therefore $256NP$ represents $256N[m]\ne0$, a contradiction.

The raw interchange is a substantive assumption. Moving cuts by a braid can replace $(H_0,H_1)$ by $(H_1,H_1^{-1}H_0H_1)$, preserving the product exactly. Permuting Chan–Paton labels also need not realize two distinct ordered readings. This is why neither the normalizer calculation nor the two products alone certify a physical confined charge.

