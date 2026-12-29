# A pair of half-turns in the order-five island

**29 December 2026.** A loop about one duality defect can permute the charges. A loop about two can restore the charge and leave a measurable abelian phase. For the [order-five island](https://arxiv.org/abs/2502.19468v2) we give a free cylindrical orbifold test in which the two local twists have order **two**. Their product, after removing the spin boundary condition, has order **five** on perturbative particles. The two orders play different roles in the Ramond–Ramond (RR) extension problem.

In this construction the full charge reading, if it exists as a character with the indicated reversal symmetry, is unique. Four choices would detect every charge outside $5\Gamma$. The free mass test passes at large radius and a flat five-primary RR vacuum passes a local transfer test. The pair has total transverse deficit $2\pi$. Existence as a finite, physically endable tube in the uncompactified vacuum does not follow from these tests.

For context on magnetic charges with charge-changing transport see [Benson and Imbo](https://arxiv.org/abs/hep-th/0304162v2). We compute a product of meridians and do not assume their monopole classification for an asymmetric orbifold.

## 1. Fixing the phase on the missing electric cosets

Use the [lattice assumptions](rr-link.md) for the nonzero theta background. In ambient coordinates of sum zero let
$$
 \rho=(2,-2,0,4,-4),\quad v=\rho/5,\quad
 m=(1,1,0,-1,-1),\quad Q=m/5,\quad \alpha=(1,-1,0,0,0).
$$
Then $E=A_4^*+\mathbb Z v$, $\Gamma=E^*/5$, and $\Lambda=5E$ is the period lattice of characters on $\Gamma$. Denote the character $q\mapsto\exp(-2\pi i t\cdot q)$ by $L_t$. The subgroup invisible on $E$ is $E^*/\Lambda=\langle[m]\rangle$ of order five.

Take $D=(12)(45)$ on the right. It fixes $m$ and reverses both candidates
$$
                         t=\alpha,\qquad t=y=v-\alpha .
$$
Let the two meridians be represented by involutions $H_0,H_1$ acting by $D$ on charges. Suppose their product $B=H_1H_0$ acts, after removing the known central spin sign, by a character on $\Gamma$, equal to $L_t$ on $E$. Then $H_0 B H_0^{-1}=B^{-1}$ forces the extension to be **exactly** $L_t$. Indeed every extension has parameter $t+j m\bmod\Lambda$, and reversal requires $2j m=0\bmod\Lambda$. This uses unitary internal actions and a central sign of order at most two. An unknown neutral action on multiplicities, an additional monodromy or a projective relation on the full probe space would need separate analysis.

Transport the entire pair by the [right rotation](symmetry.md) $\sigma=(3\,5\,1\,2\,4)$. It fixes $[m]$, so the same argument works with $\sigma^iD\sigma^{-i}$. For $0\le i<4$ the following entries give $5(\sigma^it)\cdot Q\bmod5$.

| Parameter | Entries | Rank in $E/5E$ |
|---|---|---:|
| $\alpha$ | $0,2,4,1$ | 2 |
| $y$ | $0,3,4,1$ | 4 |

For example the first row comes from pure quantum symmetry before transport, since $\alpha\cdot(P+kv)=4k/5\bmod1$ for $P\in A_4^*$. These four readings cut the kernel down to $A_4^*$. Indeed they are roots, have rank two and the root image $A_4/\Lambda$ has order 25. The second row gives the readings in [the cone calculation](cones.md#2-a-magnetic-choice), with common kernel $E^*=5\Gamma$. In particular $Q$ itself needs a rotated experiment. The extension argument does not make such experiments dynamical.

## 2. The two local lifts

Start on the product of the parent torus, a flat cylinder with coordinates $(x,u)$ of circumference $2\pi(10R)$ in $u$, and the remaining Minkowski directions. The intended quotient has generators
$$
 \begin{array}{ll}
 g & \text{left Coxeter element and right shift }v,\\
 s & u\mapsto u+2\pi R,\quad (-1)^{F_s}\text{ and right shift }t,\\
 h & (x,u)\mapsto(-x,-u),\quad P=(15)(24)\text{ on the left and }D\text{ on the right}.
 \end{array}
$$
Here $(-1)^{F_s}$ reverses spacetime fermions. The covering spin structure is periodic. Write $F=(C_5\times C_{10})\rtimes C_2$ where $h$ inverts both generators. In the shorter cylinder there are two fixed points at $x=0$ and $u=0,\pi R$, represented by $h,sh$. The large loop in the half-cylinder $x>0$ records $s$, up to orientation. We use the bounding spin structure in its product framing. This is relevant if the circle is to close smoothly elsewhere.

The lift matters. On the bosonic internal theory use the action of the constant groups $SU(5)_L\times SU(5)_R$ at the enhanced lattice, as in [Harvey and Moore, (2.12)–(2.15)](https://arxiv.org/pdf/1707.08888v4). Represent the three even permutations by actual determinant-one permutation matrices and the right shifts by diagonal matrices. These choices obey the relations since $P$ inverts the left cycle and $D$ negates both shifts. We have made **no** demand that every invariant momentum vertex have trivial lift phase. Such a demand can change the order of a Weyl lift. The Cartan currents transform by the specified orthogonal matrices. Act on their fermionic partners by the same matrices to preserve the supercurrents.

On each chiral spin system the half-turn on the cylinder and the internal half-turn square separately to the spin sign. Together they square to one. The odd-order spin lift of the left cycle is conjugated to its inverse by uniqueness of the lift of order five. Choose relative chiral signs for the RR action as in [the parent calculation, §5](selection.md#5-parent-check-on-the-background). The two local signs differ by spacetime fermion parity, which does not change the RR action. On the sixteen right supercharges surviving the island each sign retains eight, with complementary eigenspaces. There is no common supersymmetry implied by this choice.

On the affine parent vector lattice one can check the extra continuous holonomy as well. Let $W$ be the integral lift of $(P,D)$ in that calculation and use $\iota(a)=(a,c(a)\theta)$ of [the right rotation](symmetry.md). Translation by $\iota(Jt)$ commutes with the affine island generator. $W$ reverses it, and translating by $\iota(Jt/2)$ conjugates $W$ to the translated involution. Thus the second local action differs from the first by conjugation and the spin choice. If $U$ is the internal RR lift with $U^2=1$, the representative $3(1+U)t_{\rm RR}/5$ is strictly invariant and equals $\theta=t_{\rm RR}/5$ modulo integral RR shifts. In particular the involution need not exchange the two theta backgrounds.

## 3. Free-string checks

We specify the free-orbifold tests so that the choice of phase on the twisted strings is reproducible. These checks use the usual level and ordinary finite-group anomaly criteria, as discussed by [Robbins, Sharpe and Vandermeulen](https://arxiv.org/abs/2106.00693v1). They do not supply a nonperturbative gauging theorem.

* The subgroup at five is generated by $g,s^2$. The geometric translation is null for the level pairing. In addition to the original island test, the right shifts satisfy $5v,5t\in A_4$ and $5v\cdot t,5t^2/2\in\mathbb Z$. Thus every cyclic combination passes. The degree-four integral classes of $B(C_5\times C_5)$ are the two squares and the mixed product of the degree-two generators, detected on the two axes and diagonal.
* The subgroup at two is generated by $s^5,h$. The internal shift of $s^5$ is trivial on the parent. The bosonic permutations of $h$ on left and right are conjugate in $SU(5)$, with eigenvalues $1,1,1,-1,-1$. The fermion half-turns match as well. Either spin lift on the four flipped light-cone coordinates is conjugate to the other by reversing one flipped and one unflipped axis. The latter conjugation preserves chirality. Thus the traces have the symmetric reflection and half-shift level test, with the same spacetime fermion sign on both sides. Equivalently the cyclic tests of $h,s^5h$ are the four-reflection tests below, while $s^5$ is the half-period shift times spacetime fermion parity. Its half-integral winding times integral momentum and possible NS–R intercept difference both disappear on doubling. The same degree-four calculation detects the ordinary two-primary class.
* Restriction and transfer multiply by the subgroup index. This proves vanishing of an obstruction in $H^3(F,U(1))$ given these tests. The statement concerns this obstruction group. Extra spin, RR and tadpole consistency conditions would have to be checked in a physical realization.

For the shift factors alone use the [midpoint convention with the full island charge](cones.md#1-which-phases-pass-the-string-test). In the $g^k s^b$ spatial sector take exponent contributions in turns for $g,s$
$$
          -v\cdot(P_R+kv/2),\qquad
          -t\cdot(P_R+kv+bt/2).
$$
Here $P_R\in A_4^*$ denotes the unshifted momentum. The combined phase with powers $k,b$ gives precisely the conformal spin change of the two right translations. The mixed term can be assigned in this order by discrete torsion. Indeed, in coordinates $g^a s^b h^e$ a normalized two-cocycle is
$$
          c((a,b,e),(a',b',e'))=\exp(2\pi i a(-1)^e b'/5).
$$
It supplies all powers of the mixed fifth root by the spatial to temporal commutator ratio. The cocycle identity follows by distributing the second exponent and multiplying the two inversion signs. For $t=\alpha$ one can omit the trivial parent root translation and use this cocycle once. It gives precisely $\exp(2\pi i k/5)$ on the island twist $k$. For $t=y$ the mixed inner product is $4/5$ and $t^2/2=1$. The full-charge choice is periodic under relabeling the spatial sectors by 5 and 10 and invariant under simultaneous inversion of the shifts and action of $D$ on $P_R$. In particular the two involutions can have a product that acts nontrivially even when its internal action on the parent is trivial.

Here are all free mass tests, in $\alpha'=1$ units.

1. For $g^k s^b h$, conjugation by $g$ and $s$ changes $k,b$ by arbitrary even increments. There are exactly two classes, represented by $h,sh$. The internal translation is locally conjugate away. Each chirality flips four of the eight real bosons and their partners. In the NS sector each flipped pair raises the vacuum energy by $1/8$, leaving $-1/2+4/8=0$. In the R sector the shifts cancel. Reversing the chiral Ramond lift can change the projection, but leaves these energies unchanged. Unflipped zero modes have nonnegative cost.
2. For $g^k s^b$ with $b\ne0\bmod10$ the spatial winding length divided by $2\pi$ is $|10j+b|R$ with $j\in\mathbb Z$. The sum of the two ground intercepts is at least $-1$. The circle momentum and internal squared momenta are nonnegative. Thus the matched mass squared is at least $R^2-2$.
3. In the remaining sectors the island's right supersymmetric mass test applies before the extra projections.

There is therefore no negative perturbative mass squared for $R>\sqrt2$ in this test. The fixed sets are permitted to have massless modes. The bound is silent on forces generated by the choice of spin structure and on backreaction.

## 4. A local test at five

Assume the island has a flat RR class $\eta$ of order five, fixed by the internal part of the half-turn. Assume an equivariant flat theory on the disk with induction from its double cover in the orbifold sense, satisfying the usual restriction of an induced class. The cover here means the ordinary disk before taking the half-turn quotient, with the island theory already in place. Then
$$
                        3\,\operatorname{Ind}( \eta )
$$
on the quotient restricts to $3(\eta+h^*\eta)=6\eta=\eta$. It is still flat. Apply this also after conjugation by a translation acting by isotopy. This is an elementary prime-to-five transfer, and requires no rational localized RR mode. With these hypotheses one may also apply it to a whole double cover if an invariant flat class on that cover is available. It differs from prescribing a specific additional Wilson or localized class on the quotient. The latter boundary problem may have extra obstructions.

The [fifth-turn disk](cones.md#3-the-rr-test-at-the-cap) has index five, so the same division is impossible there. The pair avoids that particular local obstruction at a price. Its transverse end is cylindrical, the two half-turns break different supersymmetries and the separation is a modulus of the free test. Whether this pair is a physical tube carrying a persistent end charge is open.

The [finite checks](checks/twins.py) use the parent Clifford matrices, compare all five possible extensions for each reading, and enumerate the group and two-cocycle relations. They do not simulate the string dynamics.
