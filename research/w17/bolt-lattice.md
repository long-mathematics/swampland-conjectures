# The common kernel at a smooth order-seven period

**A conditional magnetic test in five dimensions.** In one order-seven CHL charge model, two choices of circle and one change of Narain frame suffice for the [stationary characters](bolt-reading.md) to detect every nonzero perturbative electric vector. In particular this implication uses no estimate of an interaction correction to an electric mass. A five-dimensional singlet remains. Its free dual string states are described in §5.

The arithmetic statement is unconditional for the displayed lattice, planes and characters. Its physical use requires the CHL duality dictionary, transport of admissible magnetic sectors between frames, and interpretation of these stationary solutions as physical fractional ends. None of those conclusions follows from a lattice isometry by itself. This smooth period differs from the enhanced example in [the six-dimensional electric calculation](../../papers/w17-chl.tex).

## 1. The vacuum

Use the [Chaudhuri–Lowe construction, §2.6](https://arxiv.org/pdf/hep-th/9508144v2) with a second, unshifted circle. Write $v,w$ for the two covering cycles, with the order-$p$ action $g$ accompanied by $v/p$, $p=7$. Take the standard lift trivial on the invariant lattice, no further shifts, and initially zero Wilson values. In the sign convention of the electric calculation write
$$
 \begin{gathered}
 L=H^2(X;\mathbb Z)(-1),\qquad I=L^g,\qquad
 -I= U(7)\oplus\begin{pmatrix}4&1\\1&2\end{pmatrix},\\
 \Gamma_{\rm vec}=\{(x,n_v,n_w,k_v,k_w):
 x\in I^\vee,\quad n_v,n_w,k_w\in\mathbb Z,\quad pk_v\in\mathbb Z\},\\
 d(q)=(x,x)_I/2+n_vk_v+n_wk_w .
 \end{gathered}
$$
Here $n$ and $k$ are momenta and windings. The invariant lattice is from [Garbagnati and Sarti, Theorem 4.1](https://arxiv.org/pdf/math/0603742v2#page=8). The lattice projection and twist argument is the one in [the electric calculation, §3](../../papers/w17-chl.tex) with an orthogonal spectator hyperbolic plane. Compare [Persson and Volpato §4.1](https://arxiv.org/pdf/1504.07260v3).

In the displayed basis $e,f,u_1,u_2$ put
$$
   l=e-f+u_1,\qquad t=-u_2,\qquad
    l^2=2m=10,\quad (l,t)_I=1,\quad t^2=-2,\qquad
                   P_X=l^\perp\subset I_{\mathbb R}.
$$
This is a rational negative three-plane in $I$ and a positive three-plane for the K3 intersection pairing. It is perpendicular to no K3 root. Indeed the projection of such a root onto $I_{\mathbb R}$ would belong to $\mathbb Rl\cap I^\vee=\mathbb Zl$ by pairing with $t$. Its square in the $I$ convention could not exceed two because the coinvariant space is positive definite. Thus the projection would vanish. The coinvariant lattice contains no roots, since the original finite symplectic action fixes a smooth K3 period, obtained for instance by averaging a Kähler class and using the invariant holomorphic two-form. Now [Farb and Looijenga, Proposition 2.1 and Corollary 2.2](https://arxiv.org/pdf/2104.08187v2#page=10) give a smooth metric with the required period and an isometric realization of $g$. Scaling its volume is free.

Take a square covering torus with $R_v^2=R_w^2=m$ in heterotic string units and zero antisymmetric field. Our convention for an unshifted right-moving circle line is $(n,k)=(-R^2,1)$. The full right plane is the direct sum of $P_X$ and these two lines. In M-theory units we use the tension of the five-brane wrapped on K3 for the heterotic string, $1/(2\pi\alpha'_{\rm eff})=V_X/((2\pi)^5\ell_{\rm P}^6)$, so a physical covering radius $Y$ has $R^2=Y^2/\alpha'_{\rm eff}$. See [Cherkis and Schwarz §3, (48)](https://arxiv.org/pdf/hep-th/9703062v2) for the reduction. The calculation needs only the ability to prescribe the two positive radii at a fixed volume in each frame. This use of the duality dictionary does not assert simultaneous large radii and large K3 in Planck units.

## 2. Two circle directions at the same infinity

Take the quotient parameters of [the free action](bolt-flux.md#2-no-orbifold-points). A cycle name in the following table denotes a full covering turn. The pair $y,z$ may generate a finite cover of the original square torus.

| $y$ | $z$ | K3 generator | $(N,s)$ | $n_y$ | $k_y$ |
|---|---|---|---|---|---|
| $w$ | $-v$ | $g^{-1}$ | $(p,0)$ | $n_w$ | $k_w$ |
| $v-w$ | $v+w$ | $g$ | $(2p,1)$ | $n_v-n_w$ | $(k_v-k_w)/2$ |

The first row reverses the quotient generator. In the second row both covering radii are $\sqrt 2$ times the side radius. The quotient shifts by $(y+z)/(2p)=v/p$. Its $p$-th power supplies the missing original period $v$, recovering the original torus and action at infinity. Periodic spin lifts agree. The momentum covector evaluates on the first new cycle and the winding vector is expanded in the new basis, explaining the factor two. In both rows $Nk_y$ is integral.

For either row, use every odd $J\ge3$ and a fixed $\lambda\in NI\cap P_X$. The [parameter choice](bolt-flux.md#4-one-vacuum-many-slopes) implements this at $b_\infty=0$. The numerator
$$
      n_y-(x,\lambda)_I-k_y(\lambda,\lambda)_I/2 \tag{1}
$$
is fixed. If every reading is integral this real number is zero, since its quotient by $J$ tends to zero. Taking $\lambda=0$ forces $n_y=0$. Taking both signs of a nonzero allowed vector forces $k_y=0$ by addition. Taking differences for a spanning set forces $x\perp P_X$. One may use a basis of any full rank sublattice of $NI\cap P_X$. Applying both rows leaves exactly
$$
                     q=(a l,0,0,0,0),\qquad a\in\mathbb Z .
 \tag{2}
$$
There is no assumption of a bound on the denominator of physical readings. A finite list of slopes would give a different result.

## 3. A frame with a Wilson value in the permitted plane

In the parent lattice $L\oplus U_v\oplus U_w$ fix $U_v$ pointwise. On the remaining coordinates use the pairing $(\, ,\,)_I$ extended to $L$ and set
$$
 \begin{aligned}
 T_b(x,n,k)&=(x+kb,\ n-(x,b)_I-k b^2/2,\ k),\\
 S(x,n,k)&=(x,-k,-n),\qquad F=T_{-t}\,S\,T_l .
 \end{aligned} \tag{3}
$$
Here $n=n_w,k=k_w$. These are integral isometries for the indicated $l,t$ by evenness. $S$ fixes the negative line at unit radius and reflects the positive vector $(0,1,1)$. Thus the orientation of a maximal negative plane is preserved. The transvections are continuously connected to the identity over the reals. All three maps commute with $g$, fix the shift, and act on the indicated projected electric lattice.

Let $s_0=l/(2m)-t\in P_X$. For $x\in P_X$,
$$
       F(x,0,0)=(x,-(x,s_0)_I,0).
$$
The vector $(0,-m,1)$ becomes $(l,-2m,1)$ and then $(l,-1,2m)$ before the last transvection. Dividing by $2m$ and applying $T_{-t}$ gives
$$
                      (s_0,-1/(4m)-s_0^2/2,1).
$$
Thus the new plane in these coordinates is precisely
$$
            T_{s_0}\left(P_X\oplus\mathbb R(0,-1/(4m),1)\right) .
$$
The $v$ line is unchanged. The K3 plane is the same, the new squared $w$ radius is $1/(4m)$, and the physical Wilson value is $b_\infty=-s_0$ in the [gauge convention](bolt-reading.md#1-reduction-of-the-dual-field). The opposite Wilson sign convention would be harmless since either sign in $P_X$ is available. The spectator torus remains rectangular. As usual the lower-dimensional dilaton is held fixed under a perturbative T-duality, so the relation to the K3 volume can change. The new volume need only be positive.

Use the first row of the table in the new frame. With $\lambda=0$ the required $e_X$ is $s_0$. This is rational in $P_X$, hence the orthogonal magnetic ray and (5) of [the parameter choice](bolt-flux.md#4-one-vacuum-many-slopes) apply. But
$$
             F(l,0,0)=(l-2m t,\ 1-m t^2,\ 2m)
                          =(l-10t,11,10).
$$
Now invisibility for unbounded $J$ requires $11a=0$. This proves **zero common kernel on $\Gamma_{\rm vec}$**.

The argument works even with an extra phase killed by a fixed integer for each fixed charge and choice of row, frame and $\lambda$ across that sequence of slopes. Multiply by that integer before taking the limit. A new term varying as $1/J$ is not covered.

## 4. What has to lift

In the toroidal lattice operator algebra the following check removes one possible phase obstruction. Lift the parent isometry between the two marked Narain theories, with the standard action on oscillators. On lattice operators a lift exists because the ratio of the two pulled-back cocycles has trivial commutator and a symmetric cocycle on a free lattice with values in $U(1)$ splits. The conjugated and target lifts of $g$ differ by a character trivial on the fixed lattice, since $F$ preserves that lattice and the prescribed lift is trivial there. Any such character has the form $\eta\circ(1-g)$, by first defining $\eta$ on $(1-g)L_{\rm parent}$ and extending to the free ambient lattice using roots in $U(1)$. Rephase the lift by $\eta$ or its inverse to remove the discrepancy. This does not change the diagonal shift character. The orientation choice in (3) permits the right-moving orthogonal transformation to lift to spinors. Compare [Persson and Volpato §2](https://arxiv.org/pdf/1704.00501v1) for the CHL construction and the role of dualities of the parent.

This is a compatibility check for the perturbative identification. To apply the result physically one needs duality of the full vacua, including their allowed sectors. There is no prescription here to apply local circle duality to a degenerating orbit of the stationary spacetime. The construction chooses a new smooth solution with the prescribed dual infinity and compares asymptotic charge labels. In particular it would be incorrect to infer from (3) alone that its magnetic end belongs to the original physical theory.

## 5. A remaining five-dimensional singlet

Already on the geometric side there is an electric charge from an M2 on the internal two-torus. Topologically, write the compactification as $B\times S^1_w$ with $B$ the K3 mapping torus along the short $v$ circle. The homology sequence and the [coinvariant calculation](chl-periods.md#1-integral-three-forms-on-the-mapping-torus) give $H_2(B;\mathbb Z)=I^\vee$ as groups and $H_1(B;\mathbb Z)=\mathbb Z$. Hence
$$
      H_2(B\times S^1_w;\mathbb Z)=I^\vee\oplus\mathbb Z.
$$
A $g$-fixed point on $X$ represents the short circle by a section. Its product with $w$ has $1/p$ of the full covering torus area. In the standard direct-sum charge model use $k_0/p$ for this singlet in covering units, $k_0\in\mathbb Z$. The [stationary reading](bolt-reading.md#2-fixing-the-primitive-at-an-end) has no coefficient on it, and we assume it remains a singlet under (3). Then the common kernel is the **pure singlet line**, including on mixed charges. A different integral gluing of charge labels or mixing of this field would need an independent check.

There is a free-string test for that line. Reduce along $w$ to type IIA on the mapping torus. The M2 becomes a string winding $k_0/p$ with zero momentum. In the $g^{k_0}$ sector of the K3 model use invariant left and right Ramond ground states. These exist for every residue. For example the order-seven frame shape is $1^3 7^3$ on the 24 ground states. It follows from the four invariant and eighteen moving directions in degree two plus the two fixed degrees zero and four. The balanced case of [Persson and Volpato (3.1)–(3.6), (3.21)–(3.24)](https://arxiv.org/pdf/1504.07260v3#page=16) gives the same frame shape for the quantum symmetry of the K3 orbifold. Each nonzero residue has multiplicity three, and zero has multiplicity six. By the definition of the quantum symmetry these are the projected ground states in the required sectors. The spectator circle used in the two-circle presentation of that reference is unnecessary for this internal count.

With zero momentum and these ground states the two level conditions coincide, giving a one-string state at the winding BPS mass for every multiple. Equivalently a dual circle exchanges this winding and momentum with the quantum symmetry acting on the new K3 theory. These are good candidates for the pure singlet test. For nonprimitive charges there is also an aligned threshold. Counting free one-string states does not prove survival of a one-particle state at that threshold at the same coupling as a magnetic construction, or derive the comparison with the large-charge extremal mass from first principles.

The [exact checks](checks/bolt_lattice.py) verify the frame and plane equalities, the two covering changes of basis, the rank and kernel of the numerator matrix and the free multiplicities. Physical W17 remains open.
