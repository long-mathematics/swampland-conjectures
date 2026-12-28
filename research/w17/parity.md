# What left Ramond parity protects at order five

**Scope.** The [free spin counts](characters.md) permit complete long-multiplet recombination on two classes of charges. An additional perturbative symmetry forbids that recombination for an isolated cluster of states. The same symmetry constrains the magnetic response of an ideal straight brane. Its action on the discrete Ramond–Ramond background prevents either argument from settling physical W17.

## Electric states

Write $L=(-1)^{F_L}$ for left spacetime fermion parity. It is positive in the left Neveu–Schwarz sector and negative in the left Ramond sector. It commutes with the surviving right supercharges. In ordinary closed perturbation theory the number of left Ramond punctures on a compact worldsheet is even. For the spin bundle the square has degree $2-2g-n_R$, hence $n_R$ must be even. See [Witten, §4.2](https://arxiv.org/pdf/1209.2459). The internal fifth-order twists leave the external fermions untwisted. Their Ramond spin fields have half-integral external weights, whereas picture changing and the Neveu–Schwarz insertions supply integral weights. Thus the parity selection rule applies also with internal twists.

At fixed nonzero perturbative charge, remove the universal right short factor $D=3+\mathbf5-2\mathbf4$ as in the [electric test](electric.md). The grading on the remaining left space is $L$. Inserting $L$ in its graded trace therefore gives the unsigned dimension, up to a possible common sector phase. In a long multiplet the extra Clifford factor carries one value of $L$ on all descendants because $L$ commutes with the supercharges. That factor has signed dimension $3+5-8=0$ even with the insertion.

Consequently no subset of an isolated finite cluster of these short states can recombine in a deformation preserving this parity and the supercharges. Every reduced state contributes with the same sign in the trace with insertion. At $5q^2/2=2$ the ordinary reduced signed counts of the two parity sectors are $8$ and $-8$. They sum to zero, but the trace with the insertion is $16$.

This argument assumes that the cluster persists as a finite set of poles. Soft neutral radiation or a collinear charged continuum requires separate control. An order-by-order worldsheet selection rule also leaves nonperturbative mixing open.

## Magnetic response of a uniform sheet

Take the [regular orbit](rr-link.md) of a D6 along external directions $0123$ with purely internal position and Wilson data. Work with an infinite straight sheet, no endpoints, no boundary-changing operators, only external NS–NS probes and no additional RR background insertions. Rotate the external $34$ plane by $\pi$. This preserves the gluing conditions and reverses the external orientation of each brane. The RR boundary component changes sign, whereas the NS–NS component is unchanged. Applying $L$ reverses that RR sign again. See [Sen, pp. 6–7](https://arxiv.org/pdf/hep-th/9904207).

In the ordinary oriented sewing prescription, cut a collar at each empty boundary. Nonidentity twists around such a collar give zero by the trace of the free permutation on the five brane labels. The remaining closed amplitude has an even number of left Ramond punctures. Thus the boundary sign changes cancel. For a rotationally symmetric transverse state and a symmetry-preserving prescription for local sources, the NS magnetic component $F_{45}$ changes sign under this operation. Its radial one-point profile must vanish. This statement about a symmetric expansion gives no convergence through a tachyon instability and does not determine the holonomy of a separate branch cut.

## Obstruction at the specified theta angle

In the [parent vector conventions](rr-link.md), let $D_R$ act as the identity on the NS block and minus the identity on the RR block. The linear orbifold action is $G_\theta=T_\theta(R\oplus S_+)T_{-\theta}$. Then
$$
 D_R G_\theta D_R=G_{-\theta},\qquad
 D_R G_\theta D_R G_\theta^{-1}=T_{-2k},\qquad
 k=(1-S_-)\theta=dy^3-dy^4.
$$
The shear on the right is integral and nonidentity. The real compensation $T_\theta D_R T_{-\theta}=T_{2\theta}D_R$ commutes with $G_\theta$ but fails integrality. In particular $2\theta$ is not a period. This is the sign reversal of the RR background by $L$ in the chosen lift.

There is a second check on the unfluxed normal $b=-dy^1-dy^2+2dy^3-dy^4$. In the Mukai pairing $\langle 5\theta,S_-^i b\rangle\equiv-1\bmod5$ for every image. An integral isometry preserving $5\theta$ modulo five cannot send $b$ to $-S_-^i b$, since the pairing would change sign. This rules out that particular compensation. A different symmetry would have to act on the same vacuum and on the relevant states or sources.

[The exact checks](checks/parity.py) verify the shear, the failed compensation and all five pairings. They do not test a microscopic junction or interacting particle pole.

