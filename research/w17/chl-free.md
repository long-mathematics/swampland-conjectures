# A regular central tube and separate resolved ends

**Case $p\nmid J$ of [the slope construction](chl-slopes.md).** Let $J\ge3$ be odd and coprime to $p=5,7$. The link is the smooth free quotient
$$
           Z_J=(X\times S^3)/\mu_p,\qquad
              (x,z_1,z_2)\mapsto(hx,\zeta z_1,\zeta^{-J}z_2),
                   \qquad \zeta=e^{2\pi i/p}.
$$
The central spacetime admits a smooth local covering description **including the axis** for times proportional to the segment scale. At each end one must still fill isolated singularities. For the specific recursive fillings, the [integral spin calculation](bolt-spin.md) allows zero added flux. The more general construction below satisfies the elementary spin shift with an additional localized flux. Its classical effect on the winding reading has order dividing eight.

## 1. A link without a singular core

Write $z_1=\sin\theta\,e^{i\alpha}$ and $z_2=\cos\theta\,e^{i\beta}$ on the unit sphere. Use (2) of [the slope calculation](chl-slopes.md#1-the-angle-map) and set the exterior opening slope to $a=1/J$. Use §1 of [the pair construction](chl-pair.md) with the same base $F,\Lambda,G,u,S,T$ and with the KK potential coefficient $A_K$ multiplied by $p/J$. In the transition formula for the radius use $(J/p)^2u^4\Lambda$ in place of $u^4\Lambda$. Keep the original vacuum radius $Y$. Use the three-form and four-form of the slope calculation, keeping their profile $A_C$ fixed.

At the north pole the coordinate change yields
$$
      F^2 d\phi^2 = J^2F^2(d\alpha+d\beta/J)^2,\qquad
                      JF=\theta+O(\theta^3).
$$
The circle covector is $-(p/J)d\beta$ there, plus a smooth angular term proportional to $\sin^2\theta\,d\alpha$ and smooth terms in $d\beta$ in the transition. The even expansion of its coefficients makes it smooth in Cartesian coordinates of $z_1$. The conformal factor is even and the polar radial coefficient matches the unit slope $JF$. At the other axis $F$ has unit absolute slope and the $d\beta$ coefficient of the internal covector vanishes quadratically. The form $c_b$ is $(p/J)\widehat{d\beta}\wedge b$ near the north and $-p\widehat{d\alpha}\wedge b$ near the south. Thus the metric and fields are smooth at both axes on the cover. The cyclic action on the sphere is free by the coprimality condition. The spin signs are those of the slope calculation.

No longitudinal core surgery is required. The positive scalar margin of [the exterior estimate](chl-pair.md#1-a-positive-exterior-margin) applies all the way to the axes by smoothness for large fixed $T$. The untwisted local metric circle coordinate near the middle north axis is $y-(p/J)\phi=-(p/J)\beta$. There is a physical short circle here. Increasing $J$ with other scales fixed can leave a regime of controlled geometry in microscopic units, even though the cover is regular.

## 2. Separate caps before resolution

On $X\times D^4$ with polar coordinates $(r,\alpha)$ and $(q,\beta)$ in the two planes, use the circle deformation by $\partial_\alpha-J\partial_\beta$, with auxiliary radius $pY$. It gives the metric
$$
      g_X+dr^2+dq^2+r^2d\alpha^2+q^2d\beta^2
         -\frac{(r^2d\alpha-Jq^2d\beta)^2}{p^2Y^2+r^2+J^2q^2}.
$$
The scalar curvature is strictly positive by the projected bracket calculation of [the separate cap](chl-end.md#2-circle-deformation-of-the-end), with $f=r$ and flat radial planes. The same angular-block algebra as in [the slope calculation](chl-slopes.md#3-construction-when-the-prime-divides-the-slope), now with $y=p\alpha$, gives precisely the metric of §1 at $\rho^2=r^2+q^2$ near $T^2$. In the exterior cone $r=\rho\sin\theta$, $q=\rho\cos\theta$ and $r^2+J^2q^2=J^2\rho^2\Lambda$.

Take the diagonal $\mu_p$ quotient. Its only singularities are at the disk origin above fixed points on K3, with links
$$
                L^7(p;d,-d,1,-J)
$$
for units $d$ modulo $p$. We will replace all of them in §3. On the cap extend $c_b$ by multiplying the form pulled back from $Z_J$ radially by a cutoff from zero near the origin to one near $T$. This is smooth at both polar axes by §1, vanishes on neighborhoods of all surgery regions, and extends by zero across the replacements. Denote this extension again by $c_b$. The two copies used at the opposite ends have the same smooth structure with opposite orientations.

## 3. Spin fillings of the seven-dimensional lenses

Normalize the link weights by permutation, conjugation and changing the generator to $(1,1,r_0,s_0)$ with the last two entries units modulo $m=p$. The general step, needed also for smaller orders, uses
$$
          (S^7\times D^2)/S^1,\qquad
                    (1,1,r,s,-m)
$$
where $r,s$ are signed representatives of the two unit residues with $0<|r|,|s|<m$, $\gcd(r,s)=1$ and $r+s-m$ even. There are at most two singular orbits, at the separate $r$ and $s$ axes with disk coordinate zero. Their slice links have weights $(1,1,s,-m)$ modulo $|r|$ and $(1,1,r,-m)$ modulo $|s|$, respectively. Omit order one. Each step therefore strictly decreases the order without losing the first two unit entries.

Here are choices for every $2\le m\le7$. When normalizing absolute residues by conjugation the boundary orientation can be corrected by reversing the orientation of the whole filling. For odd $m=3,5,7$ first take both absolute residues in $[1,(m-1)/2]$. If they have opposite parity they are coprime in this range. Otherwise replace one residue $t$ by $t-m$. One can choose which to replace to obtain a coprime pair. For instance for $(1,3)$ at order seven replace $3$ by $-4$. Equal residues give coprime entries since they are units. The spin structure is unique at odd order.

At even $m=2,4,6$ both units can be normalized to one by conjugation. Take $(r,s)=(1,1)$ or $(1,1-m)$. These give both spin structures. Indeed on the sphere boundary at the chosen disk angle the order-$m$ rotation is the lift for the four weighted complex coordinates multiplied by $-1$ from a full negative disk turn. This is seen by stabilizing by the sphere normal and the vertical action direction, as in [the five-dimensional link construction](chl-filling.md#3-round-lens-boundaries-with-spin-fillings). Changing the last weight by $-m$ changes this lift by $-1$ on the same lens action. The two choices exhaust the spin structures since $H^1(L;\mathbb Z/2)=\mathbb Z/2$.

The total weights sum to an even integer, giving spin on the free quotient in every step. The disk metric, round boundary interpolation and quotient curvature argument of the five-dimensional construction apply now with at least six pure sphere horizontal directions. The local cut estimate is even stronger in dimension eight. Replace $20/r^2$ by $42/r^2$ and $5/r$ by $7/r$ in the leading terms of [the neck estimate](chl-filling.md#4-turning-the-local-metric-into-a-product-near-a-cut). The main contribution is $28\delta^2/r^4$ and the flattened part still has strict margin. Glue each smaller filling with matching spin structure. This proves existence of smooth compact spin caps with strict positive scalar curvature. The replacements are simply connected by the same free-quotient and van Kampen argument as in [the six-dimensional case](chl-end.md#1-an-equivariant-version-of-the-six-dimensional-filling). In the original quotient removing the fixed points upstairs leaves a simply connected space, and a lens link surjects onto the deck group. Thus each resolved cap and the transverse double with the asymptotic locus removed are simply connected as well.

## 4. The spin shift can be handled locally

The new caps are eight-dimensional. The low-dimensional Wu argument for the earlier caps does not suffice. Let $\lambda=p_1/2$ and work on the transverse double, initially including the locus later removed for infinity. Outside the interiors of the new fillings there is an odd-degree cover with tangent bundle stably pulled back from $X$. Indeed it is a product with the punctured double of the four-ball on the cover, removing small balls around the original fixed points in the full product. The doubled four-ball is a sphere with stably trivial tangent bundle. Since $w_4(X)=0$, transfer modulo two implies $w_4=0$ on this complement. Thus $\lambda=2u_0$ there for some integral class $u_0$.

Each original lens interface has $H^4(L;\mathbb Z)=\mathbb Z/p$. On a replacement choose $u_1=l\lambda$ with $2l=1\bmod p$. On the interface this gives precisely $u_0$ by invertibility of two. Mayer–Vietoris yields an integral class $u$ on the double agreeing on these pieces. Hence $\lambda-2u$ lifts to an integral relative class on the replacements by the sequence of the pair and excision. Equivalently, choose those relative lifts first on one set of replacements, with absolute images $(1-2l)\lambda$, and repeat them on the second set. Their total absolute image is $\lambda-2u$ since $H^3(L;\mathbb Z)=0$ on all the original interfaces and thus restriction in degree four is injective.

Represent these relative classes in real cohomology by smooth compactly supported four-forms $P$ in the replacement interiors. Set $F_*=P/2$. This gives
$$
        [F_*]-\lambda/2=-u
$$
in real cohomology, as required by [the shifted period condition](https://arxiv.org/pdf/hep-th/9609122v2). We use the same $F_*$ for every $b$. The full dimensionless field strength is $F_4=F_*+dc_b$. The supports of $F_*$ and $c_b$ are disjoint. This addresses only the cohomological condition. With nontrivial four-form class there need not be a global Page potential for the background or mutually commuting quantum Page operators. See [Moore §5](https://arxiv.org/pdf/hep-th/0409158v2#page=7).

Let $V$ denote the first resolved cap, oriented by its measuring link. Then
$$
       \delta_J=\tfrac12\int_V F_*^2=\tfrac18\int_V P^2
                       \in\tfrac18\mathbb Z .
$$
The last integral is a relative integral cup product. This sign convention fixes the reading on the first end. On the whole cylinder prescribe
$$
        G_{7,*}=\delta_J\,dA_C\wedge t\wedge e\wedge\Omega
$$
with $\Omega$ the unit-integral invariant volume form of $X$. It vanishes near both axes and has integral $-\delta_J$ on the oriented link. Extend to a collar of $V$, cut off in the interior and correct the resulting form by a compactly supported seven-form to get $dG_{7,*}=-F_*^2/2$. The required correction exists because the discrepancy is a smooth compactly supported top form with zero integral on the connected cap interior. Use the same construction on the other cap, where both oriented integrals reverse. The full dual field
$$
             G_7=G_{7,*}-\tfrac12 c_b\wedge dc_b
$$
satisfies Gauss' law since the cross term vanishes. It gives the common offset and relative part of (1) of [the slope calculation](chl-slopes.md). In particular the background flux can be localized even if $\lambda$ is not even on the whole filling.

All field strengths live in the eight transverse dimensions. The [two-spectator constraint argument](chl-pair.md#3-topology-charges-and-constraints) applies. On the exterior the field norms squared are $O(u^{-8})$ and at the caps they are bounded on fixed compact sets. A sufficiently large fixed rescaling gives the common scalar margin, hence smooth source-free data. The mass proof of [§4 of the pair](chl-pair.md#4-length-and-mass) applies unchanged with $a=1/J$. The axial length is now the length of the fixed north locus in the longitudinal direction, evaluated at fixed $X,\beta$ on the cover.

## 5. Local evolution through the axis

In the middle band $|s|<s_0$, $0\le\theta<\theta_0$ the polar profiles are one, both field strengths are zero, and the circle metric is the square of $-(pY/J)d\beta$. The developed angle $\psi=\phi/J$ is $\alpha+\beta/J$. Locally this rotates the normal disk as $\beta$ varies. The normal disk itself is smooth, since $\alpha$ has period $2\pi$. For the effective six-dimensional external data one therefore has exactly the smooth auxiliary-axis data of [the probe argument](chl-probe.md#1-the-initial-data-have-a-common-local-vacuum-development). On the cover with $\beta$ unwrapped, evolve the regular vacuum data and take their product with the fixed internal metric. The identifications by $\beta\mapsto\beta+2\pi$ with the corresponding developed rotation, and by the deck action, act freely and isometrically on this domain. For example the deck generator leaves $\psi$ fixed, translates $\beta$ by $-2\pi J/p$ and acts by $h$. Its nonidentity powers modulo the ordinary $\beta$ period cannot fix the disk center.

Thus a fixed smaller central band has a smooth development for times at least $c H L$ in both time directions for some $c>0$. The identifications across its disk are preserved throughout that domain, and the locally flat gauge fields continue by the same periods. This result does not require a causal exclusion of the initial core. At fixed distances and times near the axis the external curvature tends to zero with increasing $L$. The compact K3 curvature is unchanged. The result concerns a finite domain in a possibly much more complicated maximal development.

For comparison, a freely acting rotation with translation also occurs in [Russo and Tseytlin's solvable magnetic models](https://arxiv.org/pdf/hep-th/9508068v3) and [the twisted-circle instability analysis](https://arxiv.org/pdf/hep-th/0207131v2). Their stability results depend on the background and spin parameters. No stability or decay rate of the present compactification is inferred from that comparison.

The [checks](checks/chl_free.py) exhaust the local weights, both spin lifts when needed and the algebraic signs of the common correction. A proof that quantum supergravity admits the resulting backgrounds and probes, and control of communication with infinity, remain absent.
