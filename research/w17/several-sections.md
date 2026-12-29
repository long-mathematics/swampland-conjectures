# Gluing an elliptic curve to several sections

**29 December 2026.** Consider all 37 [translation subgroups](section-torsion.md) for a very general Gross–Popescu pencil. Write $s=|K|$, $d=\max(1,s/8)$, $e=\exp(G/K)$. In the free degree coordinates of the [two chambers](elliptic-degrees.md#1-the-degrees), consider the set
$$
              m>0,\qquad 0\le dn\le 2m,\qquad e\mid n.                \tag{1}
$$
This imposes the kernel of the [translated membrane readings](translated-pair.md). The magnetic interpretation of these readings is conditional. The following construction is geometric.

For **every nontrivial subgroup**, every site of (1) admits a pure stable one-dimensional sheaf with $\chi=1$, for every ample polarization. For the trivial subgroup this construction leaves only
$$
           (m,n)=(8j+4+i,16j+8),\qquad j\ge0,\quad 0\le i\le3.       \tag{2}
$$
The list records a limitation of the construction. No absence result is implied for (2). There is no claim here that nonempty sheaf moduli certify an unsigned physical spectrum, or that the cone in (1) accounts for all extremal black holes.

The [order-16](scroll.md), [order-32](two-points.md) and [order-64](multiple-point.md) arguments already give the sheaves at every nonzero lattice point of the cone, even without the divisibility condition. Thus assume $s\le8$, so $d=1$.

## 1. A degree-eight curve through sixteen exceptional sections

Choose the [two-period family](elliptic-degrees.md#2-two-elliptic-periods-in-a-polarized-surface) at $P=1,k=2$. In the notation there, $v=(0,1)^t$, $w=(1,2)^t$ and $\Omega=t vv^t+u ww^t$. The complex line of $v$ gives an elliptic subgroup of hyperplane degree eight. Its intersection with the polarization kernel is precisely
$$
              J=\langle v,\Omega v/2\rangle
                 \simeq\mathbb Z/8\oplus\mathbb Z/2 .
$$
Indeed every real kernel shift $iv$ belongs, and the imaginary shift $\Omega jv/8$ belongs precisely when its index can be altered by an integral vector to a multiple of $(-2,1)^t$. Taking imaginary parts gives this condition, equivalent to $j=0,4$ modulo eight. The theta determinant in the [dominance argument](elliptic-degrees.md#3-why-a-general-pencil-contains-such-a-surface) has leading coefficient $-32$, so a marked fiber with this incidence occurs in a very general pencil.

The level changes of the [normalizer](scroll.md#2-two-equations-at-a-section) give all six subgroups $J$ of this type. Every $K$ with $s\le8$ is contained in at least one of them. For instance in Smith coordinates the cyclic factors of $K$ have orders at most eight and two in decreasing order, and rescaling one coordinate by a unit allows determinant one. The [finite check](checks/several_sections.py) also tests containment directly.

Choose such a $J$ and translate the elliptic curve on the marked fiber of $X$ to pass through a chosen exceptional section point. The 64 section points form an orbit under the polarization kernel, so exactly sixteen lie on the translate. After quotient by $K$ we obtain a smooth elliptic curve $E$ of degree
$$
                B=8/s,\qquad \text{meeting precisely } 2B=16/s
                         \text{ distinct exceptional sections}.
$$
Indeed $K$ acts on the translate by free translations, and both degree and point count divide by $s$. All the intersections have length one because the curves meet with different tangent lines. The sections remain disjoint.

## 2. Ranks at the attachment points

For $n=0$ use a chain of $m$ distinct consecutive rulings on a translation scroll. The [very general translation condition](elliptic-degrees.md#1-the-degrees) makes it a nodal tree even in the quotient. Its structure sheaf has Euler characteristic one and every proper subsheaf has no global sections, since a nonzero constant generates the whole sheaf.

For $n>0$ set
$$
                      r=\left\lceil\frac{n}{2B}\right\rceil .
$$
Write $n=\sum n_i$ with $0\le n_i\le r$ at the $2B$ intersections $z_i=E\cap R_i$. On $E$ choose a stable rank-$r$ degree-one bundle $V$ as in [the one-point construction](scroll.md#5-stable-sheaves-throughout-the-two-chamber-cone). Every proper subsheaf of $V$ has Euler characteristic at most zero. Take fiber surjections $\alpha_i:V_{z_i}\to\mathbb C^{n_i}$, omitting zero entries. Form the kernel
$$
 U=\ker\!\left(V\oplus\bigoplus_i\mathcal O_{R_i}^{n_i}
      \longrightarrow\bigoplus_i\mathbb C_{z_i}^{n_i}\right),
 \qquad (v,(s_i))\longmapsto(\alpha_i(v(z_i))-s_i(z_i))_i .
$$
This is pure, has degree $(rB,n)$ and Euler characteristic one. If a proper subsheaf maps to a proper subsheaf of $V$, its Euler characteristic is at most zero since the kernel lies in $\bigoplus_i\mathcal O_{R_i}(-z_i)^{n_i}$, which has no sections. A subsheaf mapping onto $V$ has full generic rank on each attached section by surjectivity at each $z_i$. If proper it has quotient of positive finite length. This proves the same bound.

## 3. Adding any excess degree

Assume $m\ge rB$. Attach $m-rB$ successive rulings, starting at an occupied section on a singular fiber and continuing along the scroll. The first ruling meets no other section. Subsequent rulings miss all sections since their parameters differ from that of the first by nonzero multiples of the infinite-order scroll translation, whereas all section rulings differ by finite translations. The chain has no accidental intersections, as in the $n=0$ case. The chosen smooth elliptic fiber is separate from it.

Attach one ruling $T$ at a time. If $U'$ is the sheaf already constructed, choose a surjection $U'\to\mathbb C_z$ at the new intersection. Replace $U'$ by
$$
                    \ker(U'\oplus\mathcal O_T\to\mathbb C_z)
$$
using the difference with evaluation on $T$. The Euler characteristic stays one and the kernel of projection to $U'$ is $\mathcal O_T(-z)$. A subsheaf whose image in $U'$ is proper has Euler characteristic at most zero by induction. A subsheaf mapping onto $U'$ has nonzero projection at $z$ on $T$, so has full generic ranks everywhere. If proper it again loses positive finite length. The bound by zero proves strict stability for every ample polarization.

For $1<s\le8$ the table of subgroups gives $2B=16/s\mid e$. Thus $e\mid n$ implies $rB=n/2$ and the construction works on (1). For $s=1$ we have $B=e=8$. At $n\equiv0\bmod16$ again $rB=n/2$. At $n\equiv8\bmod16$ we need $m\ge n/2+4$, leaving exactly (2).
