# Two finite poles and an exterior with fixed linear holonomy

**29 December 2026.** Use the [order-five affine torus conventions](braided-orbits.md). Consider a two-sphere **rotated** about its two poles by $C_5$, with one free orbit of punctures. On the quotient there are two points with isotropy of order five and one puncture. We put affine torus transitions on this space, flat except for a prescribed return flux. The rotation acts on the linking sphere itself. A [separate test](collision-test.md) keeps the external disk fixed.

With the local shear and NS translation additive in the rank $r$, the readings at any two distinct ranks modulo five among $1,2,3,4$ yield a nonzero fifth-order character. In particular the difference of the rank-four reading and four times the rank-one reading detects $Q=m/5$. The result is independent of the continuous local displacement. It holds for every fixed-point-free inner action of the specified linear type. We also give an exactly screened control if that displacement is chosen separately.

## 1. The two poles

Fix the outer frame at one pole with generator $g=(\iota(w/5),G)$ and $g^5=1$ on the parent torus. The puncture holonomy in this frame convention is $H_r$ with linear part $T_{rb}$, NS translation $rz$ and arbitrary RR translation. Here $b=-dy^1-dy^2+2dy^3-dy^4$. Put $N=\sum_{j=0}^4 R^j$, $Nz=Jy$. The inner pole has generator $h_r$ of order five acting without a fixed point on that torus. Choose the based boundary order for which the exterior quotient loop has holonomy $H_r h_r$. Requiring its linear part to be $G$ fixes the inner linear part to
$$
          G_r=T_{-rb}G
             =T_{\theta_r}(R\oplus S_+)T_{-\theta_r},\qquad
          \theta_r=\theta-r Z b.                                    \tag{1}
$$
This uses $(1-S_-)Zb=b$. Such flat data on the punctured inner cap exist for any indicated $h_r,H_r$. Its orbifold fundamental group is the free product of the order-five group and the infinite cyclic group of the puncture.

Write $J a_r$ for $N$ applied to the NS translation of $h_r$ in a lift to real vectors. On raising $h_r$ to the fifth power the sum of translates of the displacement is
$$
                           T_{\theta_r}(J a_r,0) .
$$
This follows from (1) and the absence of an invariant RR direction before the shear. Therefore $a_r\in A$ and $c(Ja_r)(t-r u_b)=0\bmod5$, where $u_b=5Zb$ and $t=5\theta$.

The ambiguity of $a_r$ is $5A^*$. Indeed
$$
             N\mathbb Z^8=J(5A^*)
$$
by multiplying its top four rows by the Cartan matrix and dividing by five. The result is integral with right block $-I$. Moreover $h_r$ has a fixed point on the torus exactly when $a_r\in5A^*$. A fixed point means that the displacement is an integral vector plus an element in the real image of $1-G_r$. That image is the kernel of $\sum G_r^j$ on real vectors. The displayed equality proves both directions. In particular fixed-point-freeness is a condition on the **affine** action. It holds for $g$ since $\rho\notin5A^*$.

## 2. Four distinct lines

Use $\pi(a)=(\rho\cdot a,m\cdot a)^t\bmod5$ for the coordinates on $A/\Lambda$ and denote $\pi(a_r)=(d_r,f_r)^t$. From the two matrices in [the rank test](braided-orbits.md#3-the-rank-one-and-rank-two-test) the inner power condition is exactly
$$
                 \pi(a_r)=rD a_r,\qquad
                 (1+r)d_r=2r f_r\pmod5 .                           \tag{2}
$$
The second equation is the first coordinate of the first. If $\pi(a_r)=0$ and $r\ne0\bmod5$, then $a_r$ is in the common kernel of $\pi$ and $D$. This is the span modulo five of $(1,2,3,4)^t$, precisely $5A^*/5A$. Thus the four nonzero ranks give nonzero vectors on the four lines of slopes $1,2,4,0$ in order. The [check](checks/rotating_link.py) enumerates the 625 shifts modulo five at each rank. Of 25 solutions to the power equation, five have a fixed point and the other twenty realize each nonzero vector on the corresponding line five times.

## 3. Reading on the fivefold cover

On the sphere before taking the rotational quotient the lifted loop goes five times around the quotient boundary, with holonomy
$$
                  (H_r h_r)^5=\iota(J(a_r+r y)) .
$$
The linear part after one turn is $G$, and the translation has NS part equal to the sum of the two NS translations. This gives the formula by taking the sum of translates as in §1. In the original graph the reading is consequently
$$
                               P_r=[a_r+r y] .                        \tag{3}
$$
The outer cap can be filled with the original isotropy $g$. To see this, conjugate $H_r h_r$ by a translation to remove the displacement in $\operatorname{im}(1-G)$, leaving just its invariant average $\iota(J(a_r+r y))/5$. The discrepancy from the displacement of $g$ is now the fixed vector $\iota(J(a_r+r y-\rho))/5$. Use a translation connection in this direction, with coefficient going smoothly from zero near the pole to one near the boundary, times the quotient angular differential divided by $2\pi$. Use the collar orientation of the inner boundary word. It pulls back smoothly through the rotational cover since it vanishes near the pole. The pole action is $g$, and the boundary holonomy agrees after the stated conjugation. The integrated flux on the covering cap agrees with (3) up to orientation since $\rho\in\Lambda$.

For distinct ranks $i,j\in\{1,2,3,4\}$, the combination $iP_j-jP_i$ lies on the finite plane and has coordinates
$$
                        i\pi(a_j)-j\pi(a_i).
$$
The two nonzero vectors lie on distinct lines and hence this is nonzero. For $i=1,j=4$ the second coordinate is $-4f_1\ne0$. This gives the direct test of $Q$. As before, the [right rotation](symmetry.md#2-no-bounded-denominator-hypothesis) would give the entire required order-five line if it preserved the group of physical readings.

## 4. Conjugate examples and the freedom in the puncture

In [the integral frame construction](braided-orbits.md#4-screening-at-all-ranks-with-a-different-product) take $h_r=B_{-r}gB_{-r}^{-1}$, using the formula for $B_l$ also for negative $l$. Its linear part is $G_r$, and conjugation gives order five and fixed-point-freeness. Here $Ja_r=V^{-r}w$, giving
$$
                      (3,3),\ (2,4),\ (2,3),\ (3,0)
$$
in order on the finite plane. For example $P_2-2P_1$ has coordinates $(1,3)$ for any common $z$.

In contrast, take $H_r=g h_r^{-1}$ separately for each rank. The required integral shear is unchanged, $H_r h_r=g$, and every outer reading vanishes. The NS translations can no longer be $rz$ for a common $z$, by the difference test. This is an exact cancellation with conjugate poles.

The order-five action on the external sphere is important. A generic point on it has trivial stabilizer. In the original internal orbifold the generator fixes external positions. This construction gives neither a physical identification of the two problems nor a dynamical prescription for the puncture. The test using [a fixed disk](collision-test.md) places different conditions on the five images.
