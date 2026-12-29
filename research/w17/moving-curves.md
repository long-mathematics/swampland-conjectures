# A five-brane following a loop of holomorphic curves

**29 December 2026.** Work in the bosonic single M5 probe theory on a fixed flux-free product of five-dimensional Minkowski space with a Kähler Calabi–Yau threefold $X$. We use the nonlinear self-duality equation on the brane. A loop of embedded holomorphic curves in $X$ can support a stationary membrane with **two** dissolved M2 charges. The normal speed in $X$ can depend on the point of the curve. A circle in the transverse external plane permits that speed to vanish, even at fixed base points of a pencil.

Two such parallel arms can carry exactly opposite M2 charges per external area in both sectors. The common compact flux can be any positive integral multiple of its unit. The arms need not have the same internal profile. The [joined construction](moving-caps.md) uses this freedom to produce continuously variable harmonic magnetic readings, including on the doubled ruling. No statement about the quantum spectrum of charge operators follows just from this calculation.

## 1. Local equations and energy comparison

Take unit five-brane tension in the formulas, static external time $t$, spatial worldvolume metric $g$, spatial three-form $B$ and electric two-form $E$ so the worldvolume field is $B+dt\wedge E$. Use the time gauge of [Bergshoeff, Sorokin and Townsend, (8)–(13), (18)–(22)](https://arxiv.org/pdf/hep-th/9805065v1), with zero local background potentials. On a static embedding the positive determinant term is
$$
         {\cal E}(g,B)=\sqrt{\det(g+{*}_g B)}\,d^5\sigma .
$$
In the determinant the two-form has both indices down. The first-order kinetic term is $\tfrac12 E\wedge B$ with the chosen orientation. In this convention a sufficient static system is
$$
    dB=dE=0,\qquad \delta_B{\cal E}=E\wedge\delta B,\qquad
    \delta_{\rm emb}\int {\cal E}=0                                  \tag{1}
$$
with the spatial form held fixed in the last variation. All exterior derivatives in (1) are spatial. To see sufficiency, vary the two-form potential in the kinetic term, using $B=d_{\rm sp}A$ locally and $E=\partial_t A-d_{\rm sp}A_t$. The two halves yield the full time derivative of $B$, equal to $d_{\rm sp}E$ by the Bianchi identity. The constitutive equation in (1) then solves the potential equation. In the embedding variation the lapse has zero first variation from the time velocity at rest. The term linear in the shift in the cited (18) yields a time derivative of a time-independent momentum and no spatial force at zero shift. Equivalently, vary by spatial normal fields of compact spacetime support in the fixed product. The static kinetic term is metric independent and the velocity contributions integrate out in time. The time and spatial tangential equations follow by reparametrization. We impose the constitutive equation itself, including its closed part.

Write $z,u$ for the common straight directions and let $J$ be the internal Kähler form. Set
$$
               \Theta=\epsilon\,dz\wedge du+\delta\,J,\qquad
                        \epsilon,\delta\in\{-1,1\}.
$$
This is a closed two-form of comass one. Its skew operator is block diagonal on orthogonal factors, with operator norm one. For every spatial five-plane and any $B$ one has
$$
                            {\cal E}\ \ge\ \Theta\wedge B.            \tag{2}
$$
Indeed in an oriented orthonormal frame write $*B=p\,e^{12}+q\,e^{34}$. The right side divided by volume is at most $|p|+|q|$, while the left side divided by volume is
$$
              \sqrt{(1+p^2)(1+q^2)}
                    =\sqrt{(|p|+|q|)^2+(1-|pq|)^2}.
$$
At equality the derivative with respect to $B$ is the restriction of $\Theta$ by smoothness and the two-sided variation of (2). The embedding equation also follows. The integral of the right side has zero first variation at fixed closed $B$ by closedness of $\Theta$ and compact support. Thus equality gives (1) for $E=\Theta|_{\rm brane}$. It also gives an energy minimum against compactly supported static variations with an exact compactly supported change in $B$ and the same asymptotics.

This uses the mechanism of two-charge M-theory supertubes. For comparison see [Bak, Kim and Ohta, §§1–2, 5](https://arxiv.org/pdf/hep-th/0511051v3). Here the complex curve itself varies along the loop. We will verify the Bianchi identity for the resulting point-dependent flux.

## 2. A profile with variable normal speed

Use a smooth family of compact smooth connected holomorphic curves $C_w\subset X$ over a disk $U$. Assume the family is a proper smooth bundle there and write $C$ for the abstract fiber. Choose $w=w(s)$ for $s\in\mathbb R/2\pi\mathbb Z$. The transverse position in the remaining two external spatial coordinates is a circle $y(s)$ of radius $R>0$. The embedding at fixed time is the product of the $z,u$ plane and
$$
                 P=\{(y(s),x):x\in C_{w(s)}\}.
$$
This is embedded even when some curves meet in $X$. Use a smooth trivialization over the disk. Orthogonally project the internal velocity of a point of $C_{w(s)}$ to its normal bundle, giving $V(s,x)$. Its tangential piece depends on the trivialization and drops out. Put
$$
                           h^2=R^2+|V|^2 .
$$
The one-form $h\,ds$ is the unit conormal to the fibers on $P$. The restricted $J$ is their area form and vanishes on the horizontal vector. Indeed the real normal space is complex orthogonal to the complex tangent line. Thus $\operatorname{vol}_P=J\wedge h\,ds$ in the positive orientation.

Use a longitudinal coordinate $\ell$ of unit speed, possibly pointing in the negative $u$ direction. Orient the spatial brane by $dz\wedge d\ell\wedge J\wedge ds$. For any positive function $c=c(s)$ and independent signs $a,b$, set
$$
 \begin{split}
 B &= a\frac{h^2}{c}\,J\wedge ds
                             + b c\,dz\wedge d\ell\wedge ds,\\
 E &= a\,dz\wedge d\ell+bJ .
 \end{split}                                                       \tag{3}
$$
The first summand of $B$ is pulled back from a top form on the three-manifold $P$ and the second is closed because $c$ depends only on $s$. Also $E$ is closed, with the **full** pullback of $J$ including any mixed coordinate terms. In the orthonormal planes $z,\ell$ and $TC_w$, the two skew entries of $*B$ are $a h/c$ and $b c/h$. Their absolute product is one. This is equality in (2) for the signs with $a\,d\ell=\epsilon\,du$ and $b=\delta$. Hence these are stationary solutions of (1). No constant-speed assumption on $C_w$ was made.

## 3. Charges, tension and opposite arms

Use units in which a compact magnetic period has step $\mu>0$ in ordinary unshifted flux quantization. In these conventions the dissolved spatial two-cycle current is measured by $B$, meaning it acts on a test two-form $\Psi$ by integrating $\Psi\wedge B$. The two terms in (3) select the external plane and the curve respectively. This is also the linear charge functional on the right of (2). On a straight infinite arm the sole compact three-period is
$$
         \int_P B=a\int_0^{2\pi}\!\!\int_{C_{w(s)}} h^2J\,ds/c(s).
$$
The area $A_C=\int_{C_w}J$ is constant by closedness. For constant $c=c_0>0$ define
$$
            I(w)=\int_0^{2\pi}\!\!\int_{C_{w(s)}} |V|^2 J\,ds.
$$
Given two loops $w_1,w_2$ and an integer $N>0$, take $a=1$ on both, and a common $c_0$ large enough that
$$
            R_i^2=\frac{c_0 N\mu-I(w_i)}{2\pi A_C}>0
                 \qquad(i=1,2).                                     \tag{4}
$$
Each period in its own $P$ orientation is $N\mu$. Take $d\ell=du$ on the first arm and $d\ell=-du$ on the second, and opposite signs of $b$. The external M2 currents measured against $dz\wedge du$ are opposite. The internal M2 currents tested on any closed internal two-form are $2\pi b c_0[C]$ per unit positive external area, again opposite. This last sign uses the orientation by $d\ell$ on each arm, also present in $B$. The energy per unit area of either is
$$
                          N\mu+2\pi c_0 A_C .                        \tag{5}
$$
This is the static energy density, with no assertion of a Lorentz-invariant pure tension stress tensor. The individual calibrating forms have opposite signs in the common external frame. The comparison in (2) therefore does not give a minimizing property for the combined object.

The compact flux rule above is an explicit hypothesis. A choice of ordinary flat background difference evaluates trivially on $P$, since the map to $X$ factors through the total family over $U$, homotopy equivalent to $C$. This is useful in particular for the [torsion shifts](ruling-phase.md) of the ruling spectrum. It does not by itself determine the absolute quantization rule or the quantum anomaly of a self-dual field. The [checks](checks/moving_curves.py) cover the determinant variation, moving frame and charge matching.
