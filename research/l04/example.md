# A two-block discriminant with no nonminimal point

This construction attains the [ruled-surface bound](README.md). It gives a Weierstrass equation and the required divisor on a smooth base. The [integer and polynomial check](example.py) uses only the Python standard library.

The vertical graph is known. It is **N1, catalog id 11196**, row id 15 in [Hamada–Jeon–Kim's $T^H=21$ data](https://github.com/SungminJeon/SCFT-LST-SUGRA-bases/blob/6e42fe88fb9e6801e64cdb7c50b164e86fa44cb4/LST/data/TH021.tsv#L16), in the [authors' notation](https://github.com/SungminJeon/SCFT-LST-SUGRA-bases/blob/6e42fe88fb9e6801e64cdb7c50b164e86fa44cb4/LST/README.md). We give a direct global equation and center sequence. We make no priority claim for the graph or model.

## Starting section

Use $\mathbb F_{12}$ with negative section $H$ at infinity. In its complement write $t$ for an affine coordinate on the base and $z$ for the fiber coordinate of $\mathcal O(12)$. Let $O=(t=0)$ and $Z=(z=0)$. Take $f=0$ and
$$
g=z(z^3-t^{16})^2-t^{22}z^3+t^{84}
$$
in $Y^2=X^3+g$. This polynomial is a section of $7(H+12O)$, since every term $t^i z^j$ has $i+12j\le84$. Adding $5H$ gives the divisor class $-6K$. The leading coefficient in $z$ is constant, so the rest is disjoint from $H$. The discriminant is a nonzero constant times $g^2$.

The residual curve is smooth away from $t=0$. At $t=\infty$ its restriction in coordinate $z/t^{12}$ has polynomial $Z_{\infty}^7+1$. For finite nonzero $t$, a zero has $z\ne0$. Set
$$
u=z^3/t^{16},\qquad v=z^2/t^{10},\qquad w=t^{52}/z.
$$
After division by $zt^{32}$ the equation is $(u-1)^2-v+w=0$. At a singular point the two logarithmic derivatives would give $6u(u-1)-2v-w=0$ and $-32u(u-1)+10v+52w=0$. This forces $u=-47/91$, $v=140u(u-1)/47$, $w=2u(u-1)/47$. But $w^2=(u^2/v^3)^{47}/v$ fails, since $v>2$, $|u|<1$ and $w>1/47$.

## Twenty toric blowups and one further point

After every blowup replace $g$ by its pullback divided by the sixth power of the exceptional equation. For a toric ray $(a,b)$ with orders $a,b$ on $t,z$, the resulting coefficient is
$$
\min_{t^i z^j\text{ in }g}(ai+bj)-6(a+b-1).
$$
This follows inductively by adding the adjacent primitive rays, starting with $(1,0),(0,1)$. The order is taken at the generic point, so distinct initial monomials on the minimizing face do not cancel identically.

Write $(P,Q)\to R$ for the blowup of a node, using strict transforms throughout. The third column gives the new coefficients in $g$.

| Step | Centers and names in order | Coefficients |
|---|---|---|
| 1–6 | $(O,Z)\to B$, then blow up the latest component against $Z$ five times to make $A_1,G_1,F_1,E,A_4$ | $1,2,3,4,5,2$ |
| 7–8 | $(F_1,E)\to G_2$, $(G_2,E)\to A_2$ | $3,2$ |
| 9–12 | $(E,A_4)\to G_4$, $(E,G_4)\to F_2$, $(E,F_2)\to G_3$, $(E,G_3)\to A_3$ | $3,4,3,2$ |
| 13–18 | Insert $U_1,\ldots,U_6$ on $(G_1,F_1),(F_1,G_2),(A_2,E),(E,A_3),(G_3,F_2),(F_2,G_4)$ | all $1$ |
| 19–20 | $(U_3,E)\to U_7$, $(E,U_4)\to U_8$ | $0,0$ |

For the residual horizontal curve, the only non-monomial face polynomials on the exceptional rays occur at $(1,6)$ and $(3,16)$. On $A_4$ in the chart $z=t^6a$, dividing out $t^{38}$ gives $a(t^2a^3-1)^2-t^2a^3+t^{46}$, with a simple zero at $a=t=0$. On the open part of $F_2$, set $y=z/t^5$, $c=t/y^3$. Dividing by $t^{35}y^7$ gives
$$
(1-c)^2-c^2y^2+c^{49}y^{140}.
$$
There is an ordinary node at $c=1,y=0$ with two distinct tangent lines, both transverse to $F_2$. The point is away from the toric corners. These are all contacts over $t=0$, also checked in every adjacent chart by [example.py](example.py).

**Step 21.** Blow up that node. The new curve $V$ has coefficient $4+2-6=0$. The strict horizontal part is smooth and meets $V$ in two distinct points away from $F_2$.

## Final check

The fiber is a chain with one extra leaf $V$ on $F_2$. Reading from the section, the chain has the following names and self-intersection magnitudes.

~~~text
 O  B A1 G1 U1 F1 U2 G2 A2 U3 U7  E U8 U4 A3 G3 U5 F2 U6 G4 A4
 1  2  2  3  1  5  1  3  2  2  1 12  1  2  2  3  1  5  1  3  2
~~~

The remaining selected curve is $H$, unchanged at square $-12$. Marked pairs $G_i,A_i$ meet once and all other selected intersections vanish. Each curve is smooth rational. Each component of $g$ has order at most five, and orders at all intersections sum to at most five. Thus even with $f=0$ there is no $(4,6)$ point. In particular $D=\mathrm{div}(\Delta_{\rm W})$ has order exactly ten on $H,E$.

For clarity, the codimension-one checks use the monodromy covers in [Morrison–Taylor, §3.4](https://arxiv.org/abs/1201.1943v3). The residual orders in the third column are the multiplicities of zeros after removing the component's own power from $g$ and restricting to it.

| Curves | $g$ order | Residual orders | Generic type and algebra |
|---|---:|---|---|
| $H,E$ | 5 | none | $II^*$, $\mathfrak e_8$ |
| $F_i$ | 4 | $1,1$ | nonsplit $IV^*$, $\mathfrak f_4$ |
| $G_i$ | 3 | $1,2$ | nonsplit $I_0^*$, $\mathfrak g_2$ |
| $A_i$ | 2 | $1,3$ | nonsplit $IV$, $\mathfrak{su}(2)$ |

The quadratic covers cannot split because of the simple zeros. For $I_0^*$ the cubic is $\psi^3+g_3$, irreducible over the curve function field because the residual coefficient is not a cube. All other divisorial zeros of $g$ have order one. These checks establish attainment in the theorem's geometric problem. They do not verify a complete resolved threefold, its Mordell–Weil group, massless spectrum or physical BPS cone.
