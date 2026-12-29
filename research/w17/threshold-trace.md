# A finite trace test at a gapless supersymmetry threshold

**29 December 2026.** The [reflection on the order-five island](odd-normalizer.md) gives a nonzero trace at the first charge whose usual reduced spin count vanishes. Can it survive massless radiation? We prove a criterion that does not require an energy gap, a trace on a continuous spectrum, or conservation of the number of one-particle poles along a path.

At the charge $\lambda$ the conclusion under the hypotheses of §§2–3 is **256 normalizable half-BPS polarizations**. In particular a loss to soft radiation despite the exact symmetries would require the uniform estimate below to fail or a mismatch of the specified free core with the interacting charges. We give a sufficient condition on emission into arbitrarily many soft modes in §4. Establishing the conditions for the actual compactification remains open.

The issue with identifying twisted traces with normalizable-state counts on noncompact spaces is discussed, for instance, by [Lee and Yi, §1](https://arxiv.org/pdf/1602.03530v2). Here all traces will be on finite-dimensional subspaces, even before a limiting argument.

## 1. A graph at zero energy

Let $Q$ be a self-adjoint operator on a complex Hilbert space. Take an orthogonal projection $P$ onto a finite-dimensional subspace $V\subset\operatorname{Dom}Q$, with $d=\dim V$. Suppose that for $0<\epsilon\le1$,
$$
   \|(1-P)x\|\le a\|x\|\quad\text{if }(Q+i\epsilon)x\in V,
                                                                     \tag{1}
$$
where $a<1$ is independent of $\epsilon$. For identifying the whole kernel also use (1) when $Qx=0$. Put $b=a/\sqrt{1-a^2}$. It suffices to use any sequence $\epsilon\downarrow0$ in (1).

There is a linear map $X:V\to\operatorname{Dom}Q$ with
$$
       P X=1,\qquad \|X-I\|\le b,\qquad QX=A:V\to V,\qquad A=A^*     \tag{2}
$$
where $I$ denotes inclusion. To prove it, the $d$-dimensional subspace $(Q+i\epsilon)^{-1} V$ projects injectively to $V$ by (1), hence bijectively. Its inverse projection $X_\epsilon$ has the first two properties of (2). Pass to a weakly converging subsequence on a basis. The images $QX_\epsilon$ are bounded, since
$$
   P Q X_\epsilon=(Q I)^* X_\epsilon,\qquad
                   (1-P)Q X_\epsilon=-i\epsilon(1-P)X_\epsilon .
$$
The graph of a closed linear operator is weakly closed. Thus the limit satisfies $QX\in V$ as a range condition, with the same norm bound. Hermiticity follows from $X^* Q X=A$. This argument does not invert $Q$ on a whole continuum.
For any $y\in\operatorname{Dom}Q$ with $Qy\in V$ one has
$$
                    Qy=X^*Qy=(QX)^*y=A P y .
$$
Consequently $y-XPy\in\ker Q\cap V^\perp$, which vanishes by the kernel bound. Thus $X$ is unique with the stated projection and range properties, $\ker Q=X\ker A$ and $\dim\ker Q\le d$. The resulting graph estimate holds for **all** such $y$. Conversely it is enough to construct (2) and rule out a kernel in $V^\perp$ if the regularized estimate is inconvenient.

Let $B$ be any bounded unitary preserving the domain with $BQ=-QB$. It preserves $\ker Q$. If $B$ preserves $V$, uniqueness gives $BX=X B|_V$ and $A B|_V=-B|_V A$. In particular
$$
                     \operatorname{tr}_{\ker Q} B=\operatorname{tr}_V B             \tag{3}
$$
by pairing the nonzero eigenvalues of $A$. The right trace denotes compression if $V$ is not invariant. In that more general case, for $b\le1$ we have
$$
    \left|\operatorname{tr}_{\ker Q} B-\operatorname{tr}_V B\right|\le3db.          \tag{4}
$$
Indeed take a normalized eigenvector $u$ of $A$ of eigenvalue $\sigma\ne0$. The two terms of
$$
            \langle QXu,BXu\rangle+\langle Xu,BQXu\rangle=0
$$
give $|\langle u,Bu\rangle|\le b$ after division by $2\sigma$ and use of (2). On the kernel of $A$ write $Y=X|_{\ker A}$. The isometry $Y(Y^*Y)^{-1/2}$ onto $\ker Q$ differs from inclusion by at most $b+b^2/2$, since $1\le Y^*Y\le1+b^2$. Each diagonal entry changes by at most $2b+b^2$. Summing proves (4), independently of small nonzero eigenvalues. The same proof of (4) works for a contraction anticommuting with $Q$.

## 2. The reflection and a finite core

Use the fixed charge $\lambda$ in a rest-frame Hilbert space at small positive coupling $g$. Let $H$ denote the Hamiltonian **above** the BPS bound. Make the following assumptions.

* The massive supersymmetry algebra acts unitarily, with the central charge at $\lambda$ and $H\ge0$. The reflection $J_{\rm sp}$ of [the spin calculation](odd-normalizer.md#3-a-spin-trace-vanishing-on-every-long-multiplet) is an actual symmetry acting as specified on the supercharges. Choose one of its fixed real small supercharges $Q$ with $Q^2=H$.
* A $d=256$ dimensional subspace $V$ represents the free core at $\lambda$, with its grading and external spins. It lies in $\operatorname{Dom}Q$, and (1) and the kernel bound hold with $a=o(1)$ as $g\to0$. We require the compression of $(-1)^F J_{\rm sp}$ to have trace approaching the nonzero free value up to a phase, equivalently convergence of its absolute value to $48-32\sqrt2$.
* Normalizable zero-energy states in this sector correspond to qualifying particles. This is a rest-frame assumption, with any center-of-mass normalization already removed. The [gap to charged breakup](aligned.md#1-where-the-threshold-can-occur) at $\lambda$ helps identify the appropriate sector. A massless continuum above zero is allowed.

By (4), $B=(-1)^F J_{\rm sp}$ has nonzero trace on $\ker Q$ for small enough coupling, so there is a normalizable half-BPS state. With exact invariance of $V$ and nonzero core trace even a fixed $a<1$ suffices by (3). This first conclusion does not require the argument of §3.

## 3. Removing the active factor without changing the estimate

Here is a strengthening using the same $Q$. Normalize the eight real active supercharges by the square root of their strictly positive common square, a function of $H$ bounded below by a positive constant before taking the square root. Denote the resulting bounded Clifford generators by $\gamma_i$, so
$$
       \{\gamma_i,\gamma_j\}=2\delta_{ij},\qquad
                  \{\gamma_i,Q\}=0 .
$$
The relations are meant in the unitary representation, including domain preservation and commutation with the spectral projections of $H$. Let $C$ be their volume element, with the sign giving the usual grading of the right polarization factor. It is a Hermitian involution. External rotations $\operatorname{Spin}(5)$ act on the eight generators and have a canonical implementation $R(h)$ in the even Clifford algebra. Indeed the action on the generators lifts to $\operatorname{Spin}(8)$ by simple connectivity. The actual external spin action is denoted by $U(h)$.

Take the circle of external rotations with angles $(t,-t)$ in the two external planes where the reflection used $(\pi/4,\pi/4)$. Every fixed spin weight in (3) of the reflection calculation has matching last two signs, including if the spin lift has to be negated. Hence the circle fixes the chosen real $Q$. In terms of the two transverse doublet characters it holds one doublet equal to 2 and leaves the other arbitrary in $[-2,2]$. We may label them $X=2$, $Y=2\cos t$ with the two factors exchanged if necessary.

The bounded operator
$$
              B(t)=(-1)^F C R(h)^{-1} U(h)                            \tag{5}
$$
anticommutes with $Q$ since $C$ and $R(h)$ are even. On $\ker Q$ the active Clifford algebra is a full matrix algebra of size 16. The factor $R(h)^{-1}U(h)$ acts on its multiplicity space, and $(-1)^F C$ is precisely the grading on that multiplicity space. Thus $1/16$ of the trace of (5) is the **reduced** graded spin character on this circle. There is no division by a vanishing short character.

Assume in addition that the compressions to $V$ of (5) have traces tending uniformly to their free values. For example it suffices that external rotations and grading agree with their free actions on $V$ and the normalized active generators on $V$ approach the free ones in norm, including leakage. Products then converge on $V$, uniformly on the compact circle by the fixed finite Clifford expansion. In the free core the remaining factor is the left [short character](electric.md#exactly-what-the-spin-test-loses) $D=(2-X)(2-Y)$, zero on this circle. Thus by (4) the reduced character of $\ker Q$ tends uniformly to zero. Each Fourier coefficient is an integer, so for sufficiently small coupling the restricted reduced character is identically zero.
By the representation ring test the full reduced character is then a multiple of $D$ over the integers. In detail, in spinor and vector variables $a_4=X+Y$, $a_5=1+XY$ the representation ring is $\mathbb Z[a_4,a_5]$ and the circle sets $a_5=2a_4-3$. The relation is exactly $D=3+a_5-2a_4$. At the spin center the graded character counts all states by spin-statistics. Since there $D=16$ and the active factor has dimension 16, the nonzero kernel dimension is divisible by 256. It is bounded above by 256 from §1. This proves the stated dimension. In particular all of $V$ lifts in (2) to normalizable kernel vectors when the hypotheses hold.

## 4. A soft-mode estimate sufficient for (1)

We give a criterion in terms of the Hamiltonian and **only the source vectors** $Q V$, without a bound on the full interacting supercharge at soft momenta. Use a Fock decomposition with finitely many bosonic or fermionic species of neutral modes $k$, positive energies $h(k)$ and annihilation maps $a_j(k)$. Begin with vacuum sector exactly $V$. We only require the inequality
$$
               \|(1-P)x\|^2\le\sum_j\int\|a_j(k)x\|^2\,dk             \tag{6}
$$
from counting quanta, with $+\infty$ allowed. The right hand side is not assumed bounded on the low-energy subspace.

For $x$ in (1) with $v=(Q+i\epsilon)x\in V$, we have $x\in\operatorname{Dom}H$ since $V\subset\operatorname{Dom}Q$. Then
$$
   (H+\epsilon^2)x=(Q-i\epsilon)v,\qquad
                \|v\|\le(\|Q I\|+1)\|x\| .                           \tag{7}
$$
The second inequality follows by projection onto $V$. Include $Qx=0$ by using $\epsilon=0$, $v=0$. Assume $\|QI\|$ uniformly bounded. Suppose removal of a neutral quantum gives
$$
   (H_{j,k}+\epsilon^2)a_j(k)x=a_j(k)Qv-L_j(k)x,\qquad
                   H_{j,k}\ge c\min(1,h(k)),                         \tag{8}
$$
as almost-everywhere Hilbert-space equations with a self-adjoint operator on the remaining modes. These are the usual fixed-spectator kinetic operator and the commutator term left over after removing a quantum. We have used $a_j(k)V=0$. Suppose
$$
 \sum_j\int\frac{\|L_j(k)x\|^2+\|a_j(k)Qv\|^2}{\min(1,h(k))^2}\,dk
                \le \tau(g)^2\big(\|x\|^2+\|v\|^2\big),\qquad
                                   \tau(g)\to0 .                     \tag{9}
$$
Then (6)–(9) prove (1) and its kernel version with
$$
          a\le \sqrt{2}\,\tau(g)c^{-1}\sqrt{1+(\|Q I\|+1)^2}.
$$
These conditions apply to the source space and its lifted vectors. There is no restriction on how many quanta occur. In (9) for the commutator one can also use a form-norm estimate bounded on (7), since $\|Qx\|\le\|v\|$ by self-adjointness.
For example, bounds of size $C g\,|k|^{-1/2}$ times the relevant norms for the two sources, with $h=|k|$ in five spatial dimensions and a fixed ultraviolet cutoff, give (9) since the radial integral near zero is $\int_0^1 r\,dr$. In [the light-front model](soft-cloud.md#1-operator-and-assumptions), (2) there gives the same test for a coefficient $g/\sqrt{x_{\rm frac}}$ where $x_{\rm frac}$ is the momentum fraction. The fixed-spectator lower bound and commutator in that model are verified in its §§2–3 for its particular Hamiltonian after subtraction of the bottom. An exact supersymmetry and the extra estimate on $a_j(k)Qv$ are additional inputs. A norm bound on $Qv$ by itself would not imply the weighted estimate.

One may include a sector of hard states with no soft spectators by adding its orthogonal projection norm squared to (6). Its norm must then be independently $o(1)\|x\|$ on (7). For instance this follows from a block equation for $H+\epsilon^2$ with a uniform positive lower bound on the hard diagonal, $o(1)$ coupling to the complement there, and $o(1)$ hard component of $Q I$. This extension does not identify all hard sectors of the island.

## 5. A direct supercharge version

Instead of (8)–(9), group the annihilation maps into columns $a(k)$ and assume
$$
       a(k)Qx=\mathcal Q_k a(k)x+G(k)x,\qquad
       \mathcal Q_k=\mathcal Q_k^*,\qquad
                  \mathcal Q_k^2\ge c\min(1,h(k)).                  \tag{10}
$$
This form pairs bosonic and fermionic spectator channels. If
$$
                \int\frac{\|G(k)x\|^2}{\min(1,h(k))}\,dk
                                                \le o(1)\|x\|^2 ,
$$
then $a(k)v=0$ gives (1) by inversion of $\mathcal Q_k+i\epsilon$, using (6). This needs one fewer inverse power of soft energy. We give an explicit interacting example next.
Take a bosonic and a fermionic copy of $L^2(\mathbb R^5)$, $h(k)=|k|$, and an ungraded finite-dimensional core. Write $a(k)$ now for the bosonic annihilator, $d(k)$ for the fermionic one. Use fermion parity as grading. The free odd self-adjoint charge and its bounded perturbation are
$$
 \begin{aligned}
 Q_0&=\int \sqrt h\,(d^\dagger(k)a(k)+a^\dagger(k)d(k))\,dk,\\
 Q&=Q_0+g\sum_j M_j\big(d^\dagger(f_j)+d(f_j)\big),
 \end{aligned}
$$
with finitely many Hermitian core matrices $M_j$, allowed to be noncommuting, and $f_j,h^{-1/2}f_j\in L^2$. On each fixed total particle number, $Q_0$ acts by the sum of the individual odd interchanges, with the usual fermion signs. Each summand squares to that particle's energy and distinct summands anticommute. Thus the direct sum is self-adjoint with $Q_0^2$ the free total energy operator and domain of $Q_0$ the free form domain. The perturbation is bounded by the canonical anticommutation relations. Its square in the full Hamiltonian gives a bounded matrix-valued fermionic interaction, while the mixed term has a bosonic linear coupling with form factors $\sqrt h f_j$ (take also $\sqrt h f_j\in L^2$ for the latter operator formula on finite smooth states). The following estimate uses just the two initial integrability conditions.

For the column $(a(k),d(k))^t$ the operator and source in (10) are
$$
 \mathcal Q_k=
     \begin{pmatrix} Q&\sqrt h\\ \sqrt h&-Q\end{pmatrix},\qquad
             G(k)x=g\binom{0}{\sum_j f_j(k)M_j x} .
$$
These identities use a commutator for $a$ and an anticommutator for $d$. The spectator square is $(Q^2+h)I$, so the full $h$ lower bound holds including high energies. For the states in (1), including the kernel, $Qx\in\operatorname{Dom}Q$ because $Qx=v-i\epsilon x$ and the vacuum belongs to the domain. Both annihilated columns are locally square integrable off $k=0$ for $x,Qx$ by the form domain. To justify (10), test against smooth $k$ functions away from zero and finite-particle vectors with smooth compact momentum support. Moving the annihilators to the tests gives the two weak identities by the canonical relations. These vectors form a graph core for $Q$ by the free form norm and bounded perturbation. Using a countable core and self-adjointness gives the operator identity for almost every $k$.

It follows for the vacuum projection that one may take
$$
       a=|g|\left(\int h^{-1}\left\|\sum_j f_j(k)M_j\right\|^2dk\right)^{1/2}
$$
in (1). In particular $a<1$ at small coupling. The graph argument with $B$ equal to fermion parity now gives $\dim\ker Q=d_{\rm core}$, all even, since the vacuum trace is $d_{\rm core}$ and the total dimension is at most that. This works for example for two Pauli matrices $\sigma_x,\sigma_z$ with independent cutoff form factors of order $|k|^{-1}$ near zero. Simultaneous diagonalization of the sources was unnecessary. This example realizes the estimate for one supercharge and a gapless bath. It is not a model of the full sixteen-charge spacetime algebra.

## 6. A failure mode at arbitrarily small coupling

Take even space $\mathbb C\oplus L^2(0,1)$, odd space $L^2(0,1)$, and
$$
   D_g(u,y)(s)=g f(s)u+s y(s),\qquad
        Q_g=\begin{pmatrix}0&D_g^*\\D_g&0\end{pmatrix}.
$$
Use the first scalar as $V$. At zero coupling it is the entire kernel. The perturbation is finite rank of norm $|g|\|f\|$. For $g\ne0$ the kernel is one-dimensional if $f/s\in L^2$, and vanishes otherwise. Indeed $D_g^*$ is injective, and an even zero requires $y=-g f u/s$. The regularized lift with unit projection to $V$ has the remaining two entries
$$
         y(s)=-g s f(s)/(s^2+\epsilon^2),\qquad
         z(s)=i g\epsilon f(s)/(s^2+\epsilon^2).
$$
Its squared norm outside $V$ is $g^2\int |f|^2/(s^2+\epsilon^2)$. Thus (1) is sharp for this family, with the borderline $f(s)=\sqrt{s}$ giving a logarithmic loss. Supersymmetry, an unchanged action of fermion parity on the core and norm continuity cannot by themselves prove pole survival.

The [checks](checks/threshold_trace.py) test the projection estimate with a noninvariant subspace, the reduced-circle and spin-center tests, the spectator block and the borderline integral.

## 7. Shorter route when the entire bottom is controlled

For **existence** at $\lambda$ one can dispense even with an estimate on $Q V$ if one can control the lowest mass. Suppose in the full representation at this charge that the bottom $E_*$ of $H\ge0$ is attained, and projection to $V$ is injective on the entire bottom space $W_*$. Assume $V$ is invariant under $(-1)^F$ and $J_{\rm sp}$ with the core trace of §2. Then $E_*=0$.

Indeed $0<\dim W_*\le256$. If $E_*>0$ all sixteen real supercharges act nondegenerately in the rest frame. Their complex Clifford modules have dimension a multiple of $2^8=256$. Thus the projection would be bijective, intertwining the reflection and grading. This contradicts (4) of [the reflection calculation](odd-normalizer.md#3-a-spin-trace-vanishing-on-every-long-multiplet). The proof also works if the compression trace tends to the free value and $\|(1-P)|_{W_*}\|=o(1)$, since in the putative equal-dimensional case the subspaces are then close and their finite traces differ by $o(1)$.

Here are sufficient Hamiltonian conditions for that conclusion. They apply to estimates of the type proved in [the radiation model, §3](soft-cloud.md#3-existence-at-the-bottom-without-a-gap). They do not require any supersymmetry of the infrared regulator.

1. Use (6), with $H$ and its genuine form compressions $H_\epsilon$ removing modes $h<\epsilon$. Suppose the compressed infima $E_\epsilon$ tend to $E_*$ and the number operator is bounded in forms on these spaces by $C\epsilon^{-1}(H_\epsilon-E_\epsilon+1)$.
2. Use (8) in the following version on normalized spectral packets $x$ in $[E_\epsilon,E_\epsilon+\epsilon^3]$ with $v=(H_\epsilon-E_\epsilon)x$. The operator on the remaining modes after subtraction of $E_\epsilon$ has lower bound $c\min(1,h)$, and its application to $a_j(k)x$ gives $a_j(k)v-L_j(k)x$. Assume the $L$ term alone in (9) has integral bounded by $\tau(g)^2$ with $\tau(g)\to0$. Require the same on any normalized unregulated ground state, with zero residual after subtraction of $E_*$.
3. Then the number norm of the packet is bounded by $C'(\epsilon^{3/2}+\tau(g))$, since the contribution of $v$ is at most $C\epsilon^{-1}\|\mathscr N^{1/2}v\|$. Thus the finite projection is bounded away from zero at weak coupling. Taking a weak limit along a subsequence produces a nonzero bottom eigenvector, since the expectation of $H-E_*$ tends to zero. On every unregulated ground state the same calculation gives norm outside $V$ at most $C'\tau(g)$. This proves the hypotheses of the shorter route.

The conclusion of this route is a nonempty supersymmetric bottom, without a count of 256 BPS polarizations. In particular it does not require the graviton matching hypothesis of the earlier size test. Identification of the bottom in a rest-frame description of the physical compactification is still essential.
