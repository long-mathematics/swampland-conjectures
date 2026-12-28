# Why a spectator circle cannot separate the unstable images

**Free open-string result.** Use the order-five island at a direct product with one or two spectator circles. Allow any metric and constant two-form within the spectator torus. In the linear gluing model below, every regular orbit has a tachyon. This includes tilted branes and internal torus fluxes. With one circle each nontrivial relative sector has a state with $\alpha'M^2\le-3/50$. With two circles at least one has $\alpha'M^2\le-1/150$. We do not impose a second orbifold projection such as the [cone projection](walls.md), a relative electric field, or any nonperturbative mass correction.

## 1. Boundary data and the common lattice

Take $\alpha'=1$. Denote the number of spectator directions by $l$. Use the Narain lattice $U\oplus II_{l,l}$ and the rotation and shift $(R,w/5)$ in [the four-torus conventions](rr-link.md#2-a-parent-flux-and-one-unfluxed-sheet). Use a single elementary linear toroidal boundary condition with compact gluing given by an orthogonal map from the right to the left space. Require a rational null plane $P$ of closed-string zero modes with full momentum support on its integral lattice and the standard oscillator overlap. Positions and Wilson lines may give characters. The large uncompactified directions have identical boundary conditions in all images and no mixing with internal directions. For the image construction and annulus structure see [Bianchi, (8)](https://arxiv.org/pdf/0902.0650v1#page=12).

For $j=1,2,3,4$, the common real zero-mode plane of the seed and image $j$ is
$$
             P\cap R^jP=P\cap\operatorname{Fix}(R).
$$
In fact writing $P$ as the graph of the gluing map, the right component is unchanged, so the left component must be fixed by $R^j$. All four powers have the same fixed space, of dimension $l$ on the left. Thus the common lattice $D$ has rank $l$ and lies in $J A_4\oplus II_{l,l}$. On $h\in D$ the seed and image boundary coefficients cancel in the overlap up to the shift character
$$
                \exp(2\pi i j\,w\cdot h/5).
$$
We use the marked shift with no additional character on the fixed lattice. A sign cocycle invariant under $R$ can be chosen by multiplying its five transforms. The same common lattice and phase apply to a general elementary linear brane in this class. There is no optimization over separate displacements of different images of that brane.

Write $\mathcal H$ for the positive Narain norm matrix, normalized so a momentum generator on a circle of radius $R_s$ has squared norm $R_s^{-2}$ and a winding generator has squared norm $R_s^2$. In a basis $h_i$ of $D$ set $G_{ik}=h_i^t\mathcal H h_k$ and $\alpha_i=w\cdot h_i/5$. The lattice part of the closed overlap at modulus $t$ is proportional to
$$
 \sum_{n\in\mathbb Z^l}e^{-\pi t n^tG n/2 +2\pi i j n^t\alpha}
   =\frac{(2/t)^{l/2}}{\sqrt{\det G}}
        \sum_{k\in\mathbb Z^l}e^{-2\pi(k-j\alpha)^t G^{-1}(k-j\alpha)/t}.
$$
The lowest open mass contribution is therefore
$$
             d_j^2=\min_k(k-j\alpha)^tG^{-1}(k-j\alpha).              \tag{1}
$$
For a transverse circle this gives exactly the squared separation in units of $2\pi$. The relative gluing has the two angle magnitudes $1/5,2/5$ for every such $j$. In the NS sector the vacuum has energy $-1/5$ and the lowest state of opposite parity has energy $-1/5+(1/2-2/5)=-1/10$. See [Epple and Lüst, (2.24)](https://arxiv.org/pdf/hep-th/0311182v4). We need only that one parity survives with the same zero-mode lattice. The five ordered pairs for each $j$ form a free orbit. Averaging any nonzero state in a single pair has a nonzero component there, so an order-five projection on the direct sum retains the level. This assumes ordinary toroidal spin structures and no extra projection.

## 2. The norm cost of a nontrivial character

Write $h=(Jy,a)$ on the fixed lattice. The null relation gives $a^2=y^t D_4 y$ with $D_4$ the positive Cartan matrix of $A_4$. The spectator positive norm dominates the absolute split norm by the left-right decomposition. The $J$ plane is purely right-moving. Consequently
$$
       h^t\mathcal H h\ge 2 y^t D_4 y\ge4
                \quad\text{if }w\cdot h\ne0\bmod5 .                 \tag{2}
$$
The direct product assumption is used here, even though the gluing may mix the factors.

For $l=1$ either the phase vanishes or the generator has squared norm at least four. Equation (1) gives $d_j^2\le (2/5)^2/4=1/25$, proving the first bound.

For $l=2$ take a Gauss-reduced basis in the positive metric. One may take a shortest primitive vector, complete it to a basis and subtract a nearest multiple of the first from the second. This gives angle cosine of absolute value at most $1/2$. Let $x,y$ be the absolute centered fractional parts of $j\alpha_1,j\alpha_2$. Each nonzero part has its corresponding basis length at least two by (2). Inverting the two-by-two Gram matrix gives
$$
              d_j^2\le \frac{x^2+xy+y^2}{3}.
$$
If one component vanishes, no lower bound on its basis length was used. Among $j=1,2$ we can make any chosen nonzero component $1/5$, and the other is at most $2/5$. Thus $d_j^2\le7/75$ for one of these sectors, leaving at least $1/150$ of negative squared mass for either parity.

## 3. The best possible translated circle

For $l=1$, take any integral change of variables carrying the rotation to a fiber rotation and the marked shift to a nonzero fifth-period translation along a base circle. Let $h$ be the inverse image of its primitive momentum generator $f$. Then $h$ is fixed, null and has $w\cdot h\ne0\bmod5$. These properties survive changing the shift by a lattice vector or conjugating the action by a translation. Write $h=Jy+p e+q f$ in the original frame. Nullity implies $2pq=y^tD_4y\ge2$. Therefore the new radius $R'$ in the direction orthogonal to the fibers satisfies
$$
 \frac1{R'^2}=h^t\mathcal H h
      =(|p|R_s+|q|/R_s)^2\ge (R_s+1/R_s)^2 .
$$
Equality is attained for the [explicit transformation](circle-frame.md#1-two-integral-transformations), with $h=f-z+e$. Consequently $R'\le1/2$ and $R'\to0$ when the original $R_s\to\infty$. For a brane localized along the translated circle the common generator is precisely $f$ there. This can also be checked from the pure-spinor annihilators of both D4 examples, as in the [script](checks/circle_open.py).

At a different point with a genuinely large translated circle and a localized brane, $R'>\sqrt5$ suffices to remove these interimage tachyons even with the more negative parity. There the minimum squared separation is at least $R'^2/25$. That argument gives no such protection on the direct product family. A dynamical application has to address condensation, or use a different source or mechanism. These bounds apply to the gluing and projection just specified, with no classification of all allowed boundary theories.
