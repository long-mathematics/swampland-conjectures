# Compactness of bounded internal boundary data

**29 December 2026.** In the positive sewing model below the [order-five annulus estimate](boundary.md) has two consequences for W17.

* At fixed genus, a compact region of moduli space gives a uniform bound on a particle vacuum diagram. The bound has the same dependence on the boundary coupling as a stack of coincident branes.
* A sequence of boundary conditions of bounded disk mass in units of $1/g_s$ has a subsequence with convergent spectra at finite weights and convergent interaction tensors on positive collars. One can take the limit through the sewing equations on those collars. We allow a limit of elementary boundaries to split.

The second result can also be used in searching for a stable magnetic sheet. To obtain a minimum in a **nonzero charge sector** one needs closedness of that sector under the limit. In particular a torsion label unmeasured by the amplitudes cannot simply be carried along as proof of physical charge.

## 1. What is assumed

Fix a compact, unitary internal theory. Use the following portion of a Hilbert space sewing description. For background on open and closed sewing see [Hu and Kriz, §§1–2](https://arxiv.org/pdf/hep-th/0401061v1). The argument by reflection is related to the bulk pair of pants estimate in [Kusuki, (11)–(13)](https://arxiv.org/pdf/2612.21074v1). Here the open sectors vary while the bulk theory is fixed.

1. Work with parametrized smooth surfaces with **positive collars** at the open intervals and closed circles used as state slots. Sewing to the adjoint along all the slots gives the squared Hilbert norm of the tensor of matrix elements, including the sum over bases. Allow mixed overlaps between tensors with the same slots and oriented labels. For spin theories choose the reflected gluing giving the ordinary norm, with no fermion parity insertion in that sum. Fixed anomaly factors are included in compatible local trivializations.
2. On a surface without open slots a physical boundary circle with label $B$ can be cut off on the inside using a closed-string collar. The cap prepares the corresponding boundary state propagated for positive length. The remaining fixed bulk tensors are Hilbert–Schmidt and norm continuous on compact families with positive collars. The reflected surfaces used below admit these cuts. Smooth conformal changes of coordinates and fixed anomaly factors in compact cut charts are bounded and continuous. This includes only the spin structures and projections for which these statements hold.
3. The diagonal internal annuli satisfy [the spin Cardy conditions](boundary.md#2-one-derivative-controls-a-whole-annulus), with vacuum coupling $g_B$. For the Ramond spin sectors used, require the same spin transformations and positivity as in [the one-loop estimate](boundary.md#3-a-uniform-one-loop-bound), also between different boundary labels for the open traces. We can instead work just with NS sewing and NS collars where they suffice. The unprojected thermal spectra in each open sector have discrete weights $h\ge0$ counted with finite integral multiplicity, with propagator $e^{-u(h-c/24)}$ over length $u$. In a closed slot the corresponding energy uses both chiral weights.
4. For the subsequence result, take a countable list of boundary labels in each theory, with a uniform finite upper bound on $g_B$ for each fixed label. The charts for each topology admit a countable compact exhaustion with the collar properties above. Bases in oppositely oriented spaces can be paired by adjunction. Fixed parity gradings can be kept separate.

These hypotheses describe regulated matter amplitudes. In particular the reflection argument is **not** applied to a ghost inner product, a sum over worldsheet topologies or a path integral over spacetime metrics. We keep the internal theory fixed also when moving among brane configurations.

## 2. The norm estimate

For each fixed positive length $u$ one has
$$
 \|e^{-uH_c}|B\rangle\|\le C_u g_B,\qquad
 \operatorname{Tr}_{AB} e^{-u h}\le C'_u g_A g_B .                  \tag{1}
$$
Here $H_c$ is the closed cylinder Hamiltonian in fixed length units, and $AB$ denotes open strings between $A$ and $B$. The constants can be taken uniform on compact intervals in $(0,\infty)$. For the first bound in NS use the same-sign diagonal overlap. To see explicitly that the [annulus bound](boundary.md#2-one-derivative-controls-a-whole-annulus) holds at any modulus $t$, for $t\ge t_0=3/5$ use the open lower bound on energy. For $t<t_0$ use the closed lower bound, giving
$$
                  Z(t)\le e^{\pi(1/t-1/t_0)/2}\,Z(t_0).
$$
RR diagonal norms use the open NS trace with parity, bounded by the unsigned trace. Mixed thermal traces are bounded by Cauchy–Schwarz on the closed side, using the two label norms at half the propagation length. Opposite signs and fixed finite linear combinations obey the same estimates. These arguments at a fixed modulus need no open stability assumption.

Let $T_X$ be the internal amplitude tensor on a surface $X$. Write $\mathcal C$ for the list of physical boundary circles with no state slots, and $\mathcal J$ for the list of physical arcs between open slots. Allow repeated labels. Then
$$
             \boxed{\ \|T_X\|_2 \le C_X
                    \prod_{B\in\mathcal C}g_B
                    \prod_{B\in\mathcal J}g_B^{1/2}\ } .              \tag{2}
$$
The norm squares and sums over **all** external states in orthonormal bases. Take the double along the slots. Each whole physical circle occurs twice and each arc joins its reflected copy to give one circle. Cut a collar off every one of these circles. The remaining amplitude is a tensor in fixed closed Hilbert spaces. Its contraction with the propagated boundaries is bounded by its Hilbert norm times the product of (1). Taking the square root gives (2). Compact neighborhoods with uniform collars have uniform constants, by a finite cover.

For example, a disk with three open slots cycling among $A,B,C$ has a squared sum of interaction coefficients bounded by $C_X^2 g_Ag_Bg_C$. The powers cannot be lowered for arbitrary multiplicities. Replace the three labels by stacks of sizes $a,b,c$. The matrix-unit trace on the disk has exactly $abc$ nonzero ordered triples with coefficient one, while each vacuum coupling scales by its stack size. This is a statement for fixed strip lengths, so high-weight states carry the appropriate exponential damping.

## 3. Convergence through the sewing operations

For the countable collection in §1, after unitary identifications on finite energy ranges there exists a subsequence on which the following limits hold.

* Each ordered open weight, repeated with its multiplicity, converges in $[0,\infty]$. Discard the entries tending to infinity. At any finite cutoff away from the limiting spectrum the count below the cutoff is eventually constant. All heat traces converge for positive lengths.
* The regulated tensors converge in Hilbert norm uniformly on compact families of positive-collar surfaces. This includes all temperatures bounded away from zero and infinity in the annulus modulus. All sewing identities with positive propagation lengths between slots pass to the limit.

Here the limiting count and tensor data concern the selected labels, sectors and sewings. This is a compactness statement for those data, with no assumption that a list of microscopic brane constructions is complete.

**Proof.** In each space order a basis by weight, keeping any required parity separately and padding a finite list with infinity. From (1) there is a uniform bound
$$
             \#\{h\le D\}\le C'_u g_Ag_B e^{uD}.
$$
Extract the weight limits by a diagonal subsequence. For a trace at length $u$ the tail above $D$ is at most $e^{-uD/2}$ times the trace at $u/2$. This proves local finiteness of the limiting weights and convergence of the heat traces. We can work in copies of a common $\ell^2$ with zero entries in unused positions.

For any fixed slot split off a short propagator of length $\epsilon>0$. On the projection to weights above $D$ its norm is at most a fixed constant times $e^{-\epsilon D}$. Use (2) on the remaining surface. This bounds the norm of the discarded part of the tensor uniformly, locally in moduli. Sum the error over the finite set of slots. A common finite set of coordinates captures all weights up to $D$ by the preceding count bound. Thus the tensors are pointwise precompact, and each coordinate whose weight tends to infinity disappears.

For equicontinuity, expand $\|T_X-T_Y\|_2^2$ into the two doubles and the two mixed gluings near the diagonal $X=Y$. With the same identifications of the physical arcs, cut the same length collars in all four resulting surfaces. The boundary vectors in the four contractions are the same for a fixed member of the sequence. The corresponding signed combination of bulk tensors tends to zero in norm as $X,Y$ approach the same chart point, by §1. The collar vector norms are uniformly bounded by (1). Constant factors or phases from the slots are incorporated in the corresponding bulk tensors. This proves local equicontinuity. Now use Arzelà–Ascoli and a diagonal extraction over the compact sets. The same procedure applies to a state with just a closed slot. Its vacuum component records the limit of $g_B$.

Finally, contractions between two Hilbert tensors along common slots are continuous when the spaces are identified as above. For a self-contraction the propagator has a tail whose Hilbert–Schmidt norm is bounded by the square root of a heat-trace tail at twice its length, up to a fixed shift. After cutting off high weights, convergence is finite dimensional in the sewn indices. Thus both contractions and partial traces with positive sewing length converge, including at degeneracies of the finite weights. Adjoints, positivity and any finite collection of continuous linear identities on these tensors pass as well. Where boundary identity vectors are specified one may include their normalized versions first among the weight-zero vectors. Further weight-zero vectors may appear in the limit.

One corollary is a finiteness criterion **within a single theory**. Among mutually compatible labels of bounded $g_B$, a set with a fixed $\epsilon>0$ gap $h_{AB}\ge\epsilon$ for every mixed NS sector $A\ne B$ is finite. Otherwise take a converging subsequence of the propagated NS boundary vectors at all rational closed lengths. Mixed and diagonal annuli tend to the same value at corresponding fixed moduli. But after stripping the common open vacuum exponential the diagonal trace is at least one, whereas every mixed trace is at most $C e^{-2\pi(t-1)\epsilon}$ for $t\ge1$, by (1) at $t=1$. Choose a sufficiently large fixed $t$. This contradiction does not apply to a continuous family with increasingly light boundary-changing states.

## 4. Disk mass, degenerations and magnetic labels

Consider a connected vacuum diagram of genus $p$ with $b\ge1$ physical boundary circles of the same label. Restrict to a compact moduli region where the remaining fixed factors, moduli measures and any fixed insertions give a bounded integrated norm on the bulk side of the cuts. For instance, insertions kept off the boundary collars can be included in the core tensor if it obeys the same bound. With the usual Euler-characteristic weight the contribution is at most a fixed constant times
$$
        g_s^{2p+b-2}g_B^b .
$$
Relative to the disk this has size at most $C_{p,b} g_s^{2p}(g_s g_B)^{b-1}$. Consequently no finite list of such compact regions beyond the disk can cancel the disk in the limit $g_s g_B\to0$. The annulus with the additional projection hypotheses admits [a bound including its ends](boundary.md#3-a-uniform-one-loop-bound). At higher topologies an estimate on each fixed compact set is weaker than an integrated bound. Even $\epsilon e^{-\epsilon u}$ on $0<u<\infty$ tends uniformly to zero on fixed intervals but has unit integral. Neither the behavior of propagators joining tadpoles nor summation over topologies is settled by (2).

On the magnetic side suppose a nonempty family carries a nonzero five-primary sheet charge from [the link test](rr-link.md). A minimum of $g_B$ among all nonzero charges follows **if** the family of admissible nonzero data is closed under the above limits. Indeed a minimizing sequence has bounded couplings, the lower bound of $1/6$ and a convergent subsequence. If decompositions are admitted, have additive charges and positive additive disk couplings, the minimum cannot split into two nonempty allowed summands, since one summand would have nonzero charge. A further assumption that any unstable boundary flows to an allowed boundary with the same charge and strictly smaller $g_B$ would imply stability of the minimum. These are distinct physical inputs. In particular, convergence of the displayed tensors alone does not identify a torsion label on the limit. An unregulated tachyon flow can also leave the space of internal conformal boundaries. The construction does not prove an endpoint or W17.

The [checks](checks/sewing.py) concern the stack exponents, collar estimates and the long-propagator countertest. The compactness argument is analytic.
