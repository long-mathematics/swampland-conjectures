# Projected branes and RR flux at the cone

**28 December 2026.** The [two quantum representatives](triangles.md#4-consequences-for-w17) permit a more explicit test of the [required RR class](cones.md#3-the-rr-test-at-the-cap). The free branes studied here have **no open-string tachyon**. In a quadratic RR model, each of the 24 nonzero boundary labels has exactly five minimum-energy lifts, and consecutive lifts differ by the jump of an elementary projected membrane. A probe calculation also identifies a qualification to an earlier assumption. The brane pairing has determinant 25. A standalone unimodular photon theory would require extra line charges.

These results concern walls **within** a proposed tube. A jump from one lift to another at fixed boundary data does not end the tube. No interacting cone or endpoint is asserted.

## 1. Two orbifold descriptions

Use $y=e_1-e_2$ or $e_1-e_3$ in one-based ambient coordinates, $a=-\rho\cdot y\bmod 5$, $r=a^{-1}\bmod 5$ and $\zeta=\exp(2\pi i/5)$. On the original island the translation part of $h$ is the $a$th power of the quantum symmetry of $g$. In a presentation on the parent torus times the normal plane, take $g$ to act on the torus and $h$ by the order-five lift of the external rotation. Give the pair of spatial and temporal twists $(g^k h^l,g^i h^j)$ the phase
$$
 \zeta^{a(kj-li)} .
$$
The temporal $h$ insertion gives exactly the specified phase on the island strings and exchange of cycles fixes the other term. See [Robbins, Sharpe and Vandermeulen §2.1](https://arxiv.org/pdf/2107.12386v1). In the island description no extra phase is added. The discrete torsion in the parent presentation implements that same choice of lift.

For the charge calculation assume projective equivariant descent of parent branes with this commutator and the usual integral torus RR group. The projective prescription is motivated by [Douglas §2](https://arxiv.org/pdf/hep-th/9807235v1) and [Gaberdiel](https://arxiv.org/pdf/hep-th/0008230v2). Use the [polyform conventions](rr-link.md#2-a-parent-flux-and-one-unfluxed-sheet). Denote the even-charge lattice by $L$, its symmetric unimodular Mukai pairing by $H$ and the action there by $S=S_+$. The parity used here describes both a particle with even-dimensional internal wrapping and a membrane with two additional large spatial directions. The odd case enters the boundary map.

On the fixed locus $h$ acts trivially on the parent internal theory. In a projective object with $g h=\zeta^a h g$ decompose into $h$ eigensummands. The generator $g$ takes the eigensummand of weight $-aj$ to that of weight $-a(j+1)$. The object is determined by its weight-zero part, and conversely the sum of the five images of any seed supplies the object. Morphisms are determined by their weight-zero restriction too. This argument assumes an additive category with split projectors and the chosen coherent order-five action. On the resulting charge group, tensoring by the character $h\mapsto\zeta$ acts by
$$
 R=S^r .
$$
Indeed the new weight-zero part was previously at $j=r$. Forgetting $h$ gives ordinary induction. The normal Euler map is $\Delta=1-R$ up to a unit arising from orientation and the Thom convention. It follows that a membrane of seed $b$ changes the cap label $f\in L$ by $\Delta b$ in this convention. All such jumps leave
$$
 [f]\in L/\Delta L=L/(1-S)L\simeq(\mathbb Z/5)^2
$$
fixed. This derives a model of the rank-eight cap in the quantum cases. Its identification with the full, possibly nongeometric, RR theory remains conditional.

The [link computation](rr-link.md#3-regular-transfer-and-the-assumptions-behind-it) detects the vacuum label of $f$ by $[c(w) f]$ in the odd coinvariants. For the second coordinate one can additionally impose that the boundary trivialization by the path of $y$ transports the induced object by inducing the swept seed. In the parent $y$ is a period, so this prescription gives the winding coordinate $[c(w)c(Jy) f]$ in the even coinvariants, up to orientation. The extra assumption concerns the identification of the trivialization, and is unnecessary for the minimum result below, which covers **every** nonzero residue. In this prescription the two coordinates are independent in both examples. Taking $[k]$ and $[c(x)k]$ of the link note as units, the following even-coordinate vectors give vacuum one and winding zero.

| $y$ | One minimum lift |
|---|---|
| $e_1-e_2$ | $(-1,0,1,0,0,0,0,0)$ |
| $e_1-e_3$ | $(-1,1,0,1,0,0,0,0)$ |

## 2. Membranes and probes

Take a single elementary linear torus brane, with Dirichlet conditions on the external normal plane, and its five images at the origin. Use Chan–Paton matrices
$$
 U_g|j\rangle=|j+1\rangle,\qquad U_h|j\rangle=\zeta^{-aj}|j\rangle .
$$
An open string from $j$ to $j+t$ has to satisfy $6J\equiv at\bmod5$, with $J$ its normal spin. The generator $g$ identifies the five pairs at fixed $t$.

For $t=0$ the parent brane has the ordinary supersymmetric self projection. For $t\ne0$ the relative gluing matrix is conjugate to a nontrivial power of the left rotation. There are no common internal real zero directions and the two fractional magnitudes are $1/5,2/5$. The unprojected NS vacuum energy is $-1/2+(1/5+2/5)/2=-1/5$. For the angle quantization see [Epple and Lüst §2](https://arxiv.org/pdf/hep-th/0311182). The normal plane has equal boundary conditions and the NS vacuum has $J=0$. Every normal excitation carrying spin costs at least $1/2$. Consequently **all** negative and zero NS levels at nonzero $t$ fail the $h$ projection. This works independently of which internal parity is retained. The R vacuum energy is zero. A normal spin $\pm1/2$ survives at $t=\pm3r$. This projection is absent on the [unstable orbit in flat space](instability.md). It gives no protection against loop effects or other open sectors in a stack.

For a particle probe, write the internal open index between $b$ and the $j$th image of $b'$ as $H(b,S^j b')$. The two normal R zero-mode spins have opposite signs in the index. Projecting them as above gives the alternating pairing, up to overall orientation,
$$
 \Omega=H(R^3-R^{-3}).
$$
The formula uses the ordinary torus intersection index for the internal branes. The five images at each allowed separation count once. The elementary branes below span $L$, including its coordinate basis. One has
$$
 \det\Omega=25,\qquad
 L^\sharp/L\simeq(\mathbb Z/5)^2,\qquad
 L^\sharp=\Omega^{-1}L .
$$
Indeed $R^3-R^{-3}=R^{-3}(R-1)$ and the Smith factors of $1-S$ are six ones and two fives. The action of $R$ on the discriminant is trivial. Its nonsingular alternating form has six isotropic lines. Each gives an $R$-invariant integral unimodular enlargement of index five. No one of these is selected by this calculation. The [standalone duality cancellation](lens.md) assumes a unimodular completion. The probe result allows a relative theory coupled to bulk fields as well.

## 3. The candidate flux and its quadratic energy

At zero external momentum the covariant RR spin fields give a useful count. At $l\ne0$ in the parent presentation the localized RR ground at zero internal momentum has $k=0$, with one left internal spin eigenstate selected by $g$ and two right internal states of each chirality. The opposite normal spin shifts cancel. Before imposing the four-dimensional momentum constraints the parallel bispinor has the form
$$
 S_\epsilon\otimes(2S_\epsilon+2S_{-\epsilon})
    =2(\mathbf1+\operatorname{Sym}^2 S_\epsilon+V)
$$
for Weyl spinors $S_\epsilon$ and the vector $V$. At nonzero null momentum the two Dirac conditions leave the helicities of [the localized table](localized.md#1-charge-table). In particular the singlet is absent from the propagating same-chirality bispinor, which has both indices on the same null spinor. The zero-momentum counting allows two singlet components per twist, eight real after conjugation. Interpreting them as four-form field strengths on the four-dimensional locus is a further input. This count alone is not a BRST proof of a quantized background.

Here is the quadratic model and its normalization dependence. Define
$$
 P=-H(1+2S+2S^{-1}),\qquad M=P/\sqrt5,\qquad D=2-R-R^{-1}.
$$
In the torus conventions $M$ is the positive spinor metric. The product of the four positive Clifford directions, antisymmetrized and divided by their volume, is $-(1+2S+2S^{-1})/\sqrt5$. Multiplication by $H$ gives $M$. The [check](checks/walls.py) evaluates the volume from the four columns of $K$ directly. The matrices $S,R$ preserve $M$ and $D$ is positive self-adjoint for it.

Assume the relative RR cylinder normalization of the projected membranes is the same as for the particle probes after removing the common external factors, and that it measures the kinetic form for the four-form jump. This step is motivated by the twisted cylinder calculation of [Bergman, Gimon and Kol §4](https://arxiv.org/pdf/hep-th/0102095v2) in a different orbifold. Keep only the tree quadratic term at zero RR field. On the $R=\zeta^l$ eigenspace the positive normal factor is $|1-\zeta^l|$. It can be seen two ways.

* The internal pairing has $H=-\operatorname{Legendre}_5(al)M$ there, and the normal factor in $\Omega$ has magnitude $2|\sin(6\pi l/5)|=|1-\zeta^l|$. The sign after passing to $i\Omega$ agrees with the helicity assignment up to simultaneous orientation. The resulting positive form on the probes is $M D^{1/2}$.
* The complex Dirichlet normal oscillator factor in the open NS trace with fermion parity and temporal rotation $u=l/5$, $0<u<1$, is proportional to $2\sin(\pi u)\,\vartheta_4(u|it)/\vartheta_1(u|it)$. This follows by canceling the common powers in the boson and fermion products. Under the modular exchange the ratio becomes a phase times $\vartheta_2(-iu/t|i/t)/\vartheta_1(-iu/t|i/t)$. Its magnitude tends to one as $t\downarrow0$, since the same half-integer term dominates both. In the internal RR overlap the image sum projects onto the $S=\zeta^{al}$ eigenspace. This gives the same relative factors for a membrane with two more external Neumann directions.

Thus the proposed energy of the localized flux, up to a positive common scale and a flux-independent term, is
$$
 \mathcal E(f)= f^t M D^{-1/2} f .                                   \tag{1}
$$
Pulling this quadratic form back by the jump $\Delta$ gives exactly $M D^{1/2}$ since $\Delta^\dagger\Delta=D$. Conversely $\Delta$ is rationally invertible. There is no invariant linear term under $R$ in the symmetric zero-flux model. Higher powers, loop vacuum energy and the backreaction of a prescribed RR background are not calculated here.

## 4. Minimum in a fixed residue

**Proposition.** Every nonzero class of $L/(1-S)L$ has exactly five minima of (1), forming one $R$-orbit. They are the vectors with $f^t P f=4$ in that class. The same result holds for any positive rescaling of $P+\lambda H$ for $|\lambda|<1$.

On the $S$ eigenspaces the two values of $D$ are $(5\pm\sqrt5)/2$, interchanged when $r$ changes quadratic character. Hence (1) is a positive rescaling of
$$
 P-\operatorname{Legendre}_5(r)(5-2\sqrt5) H .
$$
Write $p=f^t P f$ and $h_0=f^t H f$. These are even integers with $|h_0|\le p/\sqrt5$ by the positive metric and its sign decomposition. For $p=4$ this forces $h_0=0$. At $p=6$ one has $|h_0|\le2$, giving a value strictly above four for $|\lambda|<1$. At $p\ge8$ the lower bound $p(1-1/\sqrt5)$ is already greater than four.

It remains a small finite calculation. Every diagonal entry of $P^{-1}$ is $4/5$, so $p\le4$ implies $|f_i|^2\le16/5$ by Cauchy–Schwarz. Enumerate the $3^8$ vectors with entries $-1,0,1$. Besides zero there are exactly 120 with $p\le4$, all with $p=4$. Reduction by $5(1-S)^{-1}\bmod5$ places five in each nonzero class. The orbit has length five since $R$ has no fixed vector. This proves the proposition.

Every minimum is a primitive null torus charge admitting an elementary linear brane. Write it as $n+F+s\,\mathrm{vol}$. For $n=\pm1$, nullity gives $\pm\exp(F/n)$ with sign $n$, the line-bundle case. For $n=0$ and $F\ne0$, $F$ is primitive and decomposable since $F^2=0$ and the entries have magnitude at most one. It is the integral dual of a primitive two-torus, on which one can choose a line bundle of degree $s$ with the indicated orientation. The last possibility is a signed point. This accounts for all 120 elementary charges.

For neighboring lifts $f,Rf$ the jump is $\Delta(-f)$. Thus the finite test constructs tachyon-free starting boundary conditions for the corresponding walls. The other five pairs in a given orbit have jump seed of $P$ norm six and $H$ norm $-2\operatorname{Legendre}_5(r)$. They can be connected by two neighboring steps. This is an algebraic adjacency statement. It implies neither dynamical decay nor motion between physically distinct vacua if the symmetry identifies some labels.

## 5. What is still missing?

One needs a microscopic interpretation of the four-form sector at the specified theta angle, the coupled RR and NS equations near a finite conical core, and a source or horizon on which that core can end. In particular each elementary wall in §4 has the **same** exterior boundary label on both sides. It cannot by itself implement the change to an ordinary smooth axis. A physical exclusion would also have to cover other tubes. The integer, projection and minimization checks are in [walls.py](checks/walls.py).
