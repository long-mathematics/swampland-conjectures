# Elliptic degrees in the Gross–Popescu pencil

**29 December 2026.** A uniform two-variable theta calculation supplies the elliptic curves needed to test larger translation quotients. For a very general member of the family and **every** subgroup of its projective translation group, the first positive base degree in the two-chamber dual cone admits connected curves and stable pure sheaves at all allowed integral degrees. For the quotients of orders 16, 32 and 64 we also find a nonzero summand in the cohomological sheaf calculation there. This tests the electric hypothesis behind W17. It gives no classification of physical magnetic endpoints.

## 1. The degrees

Use the marked resolution $X$ of [the preceding calculation](scroll.md), $G=(\mathbb Z/8)^2$, and $Y=X/K$ for any subgroup $K\subseteq G$, $s=|K|$. Put
$$
               d=\max(1,s/8),\qquad p^*D=d H,\quad p^*F=A
$$
for the quotient map $p$. In particular $d=1,2,4,8$. The order of the restriction of the Heisenberg commutator to $K$ is $d$. This follows by taking Smith form in the preimage of $K$ in $\mathbb Z^2$, of index $64/s$, or by [direct enumeration](checks/elliptic_degrees.py). Thus $D$ descends as before. There is an exceptional section of degree $(0,1)$ in the $D,F$ coordinates. In a singular fiber the image of a ruling has degree $(d,0)$, since no nontrivial translation can preserve a projective line and act freely there. The singular elliptic curve has degree $(8d/s,0)$. One of those two degrees is one. In particular these are integral dual coordinates modulo torsion.

The nef rays of the two chambers are pulled back to $A,H,2H-A$ up to scale. The group preserves these rays and the flop of the whole orbit collection. Equivalently compute the cubic in the first chamber by substituting $u d H+v A$ upstairs and dividing by $s$. Its first to second gradient ratio ranges from $d$ to infinity. In the second chamber take $F'=(2/d)D-F$ and use the same cubic in the new variables, by the change of $-64v^3/s$ in the original variables. The two closed ranges together give
$$
                m\ge (d/2)n,\qquad n\ge0,                         \tag{1}
$$
where $(m,n)$ are the degrees. Our primary target here is $n=1$.

If $s\le8$, use a chain of $m$ successive rulings through a point of an exceptional section on a scroll, starting with the ruling containing that point. Upstairs the successive endpoints on the elliptic curve differ by the translation parameter $\rho$. We may take $\rho$ of infinite order for a very general parameter by applying [the conic argument](scroll-index.md#1-the-possible-supports) to each torsion order. Consequently the chain downstairs has no repeated ruling or additional node, even modulo the finite translation group. Successive lines meet with distinct tangents, and the exceptional section meets the first one transversally at a smooth point of the fiber and misses the rest. This gives a connected nodal tree of degree $(m,1)$. Its structure sheaf is stable with $\chi=1$. Indeed every proper subsheaf has no global sections since the only sections of the whole sheaf are the constants. In particular the same argument handles the trivial quotient.


## 2. Two elliptic periods in a polarized surface

Suppose $s\ge16$. Up to a level change, every such $K$ has a real translation of order $a$ and an imaginary translation of order $b$ as its two generators in the coordinates below, with
$$
                 (a,b)=(8,2),(4,4),(8,4),(8,8).
$$
The order-sixteen orbits were checked [here](scroll.md#2-two-equations-at-a-section). The order-32 subgroups are the three index-two kernels, interchanged by the same shear and quarter-turn. We can work at a very general parameter for all their transforms.

Take relatively prime positive integers $P,k$ with $k\mid b$, $2P\ge k$. For two periods $t,u$ in the upper half-plane put
$$
 v=(0,1)^t,\qquad w=(P,k)^t,\qquad
 \Omega=t vv^t+u ww^t,\qquad B=\mathrm{diag}(1,8).
$$
Use the abelian surface
$$
             S=\mathbb C^2/(B\mathbb Z^2+\Omega\mathbb Z^2).
$$
The polarization pairs a real lattice vector $l$ with $\Omega h$ by $l^t h$, so is of type $(1,8)$. The real kernel generator is $v$ and the imaginary one $\Omega v/8$. The quotient extends the two lattices to real generators $e_1,(8/a)v$ and period indices $e_1,v/b$. The polarization upstairs multiplied by $d$ induces the indicated $D$ on the quotient.

On $S$ the direction $\mathbb C v$ has periods $8v$ and $\Omega(-k,P)^t=Pt v$. The real line of $w$ has primitive real period $(8/k)w$ and its complex line has second period $\Omega e_1=Pu w$. These statements follow by taking imaginary parts along the two independent real directions and using coprimality. The elliptic degrees upstairs are therefore $8P$ and $8P/k$. In the quotient the $v$-periods become $(8/a)v$ and $\Omega(-1,P/k)^t$. In particular the degree of that elliptic curve downstairs is
$$
                        \frac{8d}{a}\frac Pk=b\,\frac Pk .          \tag{2}
$$
The last equality uses $ab=s=8d$.

For any integer $m\ge b/2$, use $P=m/\gcd(m,b)$ and $k=b/\gcd(m,b)$. This realizes $m$ in (2), subject to showing that the required abelian surface occurs in the given pencil. The only degree in (1) with $n=1$ missed by this rule is $m=1$ for $(a,b)=(4,4)$, already handled by [the section and tangent argument](scroll-index.md).

## 3. Why a general pencil contains such a surface

First the polarization $L$ on $S$ is very ample for general periods here. Choose nonisogenous elliptic factors, possible by independence of $t,u$. These are the only elliptic directions, since an elliptic subgroup mapping nontrivially to both factors of an isogenous product would give an isogeny between them. Both degrees are at least four. The very ampleness assertion is a case of [Reider's criterion](https://annals.math.princeton.edu/1988/127-2/p04). We give the short argument for this numerical range.

If sections fail to separate a subscheme of length two or have a base point, take a minimal failure $Z$ of length $r\le2$. There is a rank-two bundle
$$
                 0\to\mathcal O_S\to V\to I_Z L\to0 .
$$
Indeed by duality the extension class is the nonzero functional on $H^0(L|_Z)$ annihilating the restriction image, using $H^1(L)=0$ and the trivial canonical line. It is nonzero on the local socle at each point by minimality. The extensions into $\mathcal O$ are locally generated by the Koszul extension for the complete intersection $Z$. The socle test makes the local coefficient a unit, giving local freeness. The section vanishes precisely on $Z$.

Riemann–Roch gives $\chi(\mathrm{End}\,V)=16-4r\ge8$, so by duality $V$ has a nonscalar endomorphism. With distinct eigenvalues take the larger-slope eigenline. Otherwise subtract the eigenvalue and take the kernel of the resulting nonzero nilpotent. This is a saturated line bundle, and its torsion-free rank-one quotient maps to it. Thus in both cases there is a quotient $I_W M$ with $x=L\cdot M\le8$ and $W$ zero dimensional or empty. The original section maps nontrivially to this quotient since a section of the positive-slope kernel line could not vanish only on $Z$. Hence $M$ is effective and $x>0$. A trivial $M$ would force $W$ empty and the projection nowhere vanishing. Now
$$
              2\ge r=x-M^2+|W|\ \ge x-x^2/16.
$$
It follows that $x\le2$. By nefness and the index theorem $M^2=0$, giving an elliptic component of degree at most two, a contradiction.

Use the eight sections, indexed by $j\bmod 8$,
$$
 x_j(z)=\sum_{l\in\mathbb Z^2+(0,j/8)}
                  \exp(\pi i l^t\Omega l+2\pi i l^tz).
$$
They have the multipliers of $L$ by reindexing, and are independent by their disjoint Fourier supports. The real and imaginary kernel generators give a clock and a cyclic shift up to scalar and sign convention. Inversion interchanges $j,-j$. This is the marked embedding used in [Gross and Popescu §§1, 6](https://arxiv.org/pdf/math/0001089v1). Evaluate at $(e_1+\Omega e_1)/2$. After removing a common factor, completing the square gives the coordinates
$$
 X_j=\sum_{h,l\in\mathbb Z}(-1)^h
      q^{(8l+j)^2}\,r^{[P(8h+4)+k(8l+j)]^2},
 \qquad q=e^{\pi i t/64},\quad r=e^{\pi i u/64}.                  \tag{3}
$$
In particular $X_{-j}=-X_j$, giving a point of $\mathbb P^2_-$ with coordinates $(X_1:X_2:X_3)$.

Form the matrix whose row $j$ for $j=1,2,3$ is $(X_j,q\partial_qX_j,r\partial_r X_j)$. Order powers first by the $q$-exponent and then the $r$-exponent. The unique least pair in (3) comes from $l=0,h=-1$, since $0<kj<8P$. The leading scalar is $-1$. The coefficient at the sum of the three least pairs in the determinant is therefore
$$
             -\det\begin{pmatrix}
                  1&1&(4P-k)^2\\
                  1&4&(4P-2k)^2\\
                  1&9&(4P-3k)^2
                  \end{pmatrix}
                    =-16Pk.
$$
Thus the projective map has full rank somewhere. Normal convergence and differentiation on smaller bidisks follow from positive definiteness of the sum of the two exponent squares. This is a dominance test by a **single coefficient** for each pair of integers.

The image with its marked elliptic direction contains a Zariski open set of parameters. Here is the algebraic step in this claim. The embedded abelian surface with a level marking, the odd point, and the marked elliptic subgroup of fixed degree can be parameterized by algebraic incidence spaces using polarized moduli with finite level, or relative Hilbert schemes of the embedded surfaces and curves. The translation identifications can be imposed using a chosen origin, the finite polarization kernel and its action on the embedding. The curve Hilbert polynomial and the kernel intersection orders are fixed. We can use constructible conditions, including very ampleness and the absence of infinitesimal variation along the pencil as detailed below. Hence a dense image contains a nonempty open set by constructibility. The full rank calculation gives the required density. For general $y$ any such embedded surface through $y$ is a fiber by [Gross and Pavanelli, Theorem 1.1(5)](https://arxiv.org/pdf/math/0512182v1). The countably many choices of $m$ can be made in a single **very general** pencil by excluding the union of the resulting proper closed subsets.

## 4. Isolated supports and stable sheaves

We spell out transversality, since mere dominance in the unmarked moduli space would leave a possible first-order deformation of the resulting curve.

Work locally with a symplectic marking and normalized periods $(B,\Omega)$ at a point of full rank in §3 with very ample $L$. In a deformation preserving the indicated elliptic direction, the columns $8v$ and $\Omega(-k,P)^t$ must remain complex dependent to first order. Indeed on an elliptic curve the two periods of the restrictions of the invariant holomorphic one-forms are proportional. The same holds over the dual numbers since the relative space of holomorphic one-forms of a smooth elliptic curve has rank one. Equivalently, subtract a lifted point and use the subgroup argument of [the diagonal calculation](scroll-index.md#2-why-the-union-cannot-move-to-first-order). Passing between the two isogenous surfaces changes the two columns only by fixed rational factors. Thus the only possible variations have
$$
                  -k\,\delta\Omega_{11}+P\,\delta\Omega_{12}=0.
$$
This plane of symmetric matrices is exactly the span of $vv^t,ww^t$. But on that plane (3) has injective projective differential at the chosen point. The pencil has fixed odd point $y$, so any such variation in it would have $\delta\Omega=0$.

The pencil variation itself is nonzero in marked periods. To verify this, if the polarized abelian variety were constant to first order, one could also fix the line by translation since the polarization homomorphism is étale over $\mathbb C$. The remaining variation of the complete embedding is projective linear. The marked order-eight translations act by the same projective matrices throughout, and the projective centralizer has zero tangent space by the shift and clock computation in [the support test](scroll-index.md#1-the-possible-supports). The embedding would be constant to first order. This is impossible away from the exceptional sections since the morphism onto the projective threefold there is an isomorphism and the fibers vary with the base coordinate. This argument is local on the family of smooth fibers, with level lifts chosen consistently. It uses neither global injectivity nor an assumption that the pencil is unramified in coarse moduli.

Consequently each choice made at such a rank-two point has an elliptic direction whose only normal sections in the threefold are translations in the fiber. This last condition is algebraically open on the marked incidence, by upper semicontinuity of the space of normal sections on smooth embedded curves and the ever-present translation direction. It gives the constructible refinement used in §3.

Translate the elliptic curve to meet an exceptional section $R$ over that base point, and call it $E$. The union has degree $(m,1)$. The no-smoothing and tangent argument in [§2 of the diagonal case](scroll-index.md#2-why-the-union-cannot-move-to-first-order) applies verbatim. A smoothing would give a single pole on an elliptic curve in the base coordinate, and the remaining translation is killed by incidence with the rigid section. The multidegree $(0,1)$ line bundles on $R\cup E$ then form a smooth elliptic component of the stable sheaf moduli. The calculation in [§3 there](scroll-index.md#3-moduli-and-orientation) gives a summand with dimensions $(1,2,1)$ in the three perverse degrees over this Chow point with the stated Calabi–Yau orientation. We assert a summand, since other supports of this degree need not have been classified.

More generally, the [rank gluing construction](scroll.md#5-stable-sheaves-throughout-the-two-chamber-cone) gives a stable sheaf of degree $(jm,n)$ for any $j\ge n>0$. This includes an infinite set of higher base degrees, but leaves gaps. For example, on the order-64 quotient this particular rank construction misses $(9,2)$ since $9$ has no factorization $jm$ with $j\ge2$ and $m\ge4$. Even at $n=1$, a mathematical summand by itself does not prove the physical one-particle test.

The [checks](checks/elliptic_degrees.py) cover the determinant, periods, sample minimal exponents and the translation subgroup arithmetic.
