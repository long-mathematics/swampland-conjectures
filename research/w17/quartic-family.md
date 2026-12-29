# The elliptic quartics sweep out a fiber of the second pencil

**29 December 2026.** The infinitesimal direction of the [reflection quartic](reflection.md) integrates to a complete elliptic curve of smooth quartics. Their abstract family is a smooth abelian surface. Its map to the four-quadric model identifies two points over each of the 64 nodes, and is an embedding elsewhere. The small resolution $X^+$ opposite to the [one with the exceptional sections](scroll.md) separates every pair. On $X^+$ the surface is a smooth member of $|4H-2A|$. This gives a compact family for a [cohomological calculation on both resolutions](quartic-moduli.md).

We take a very general parameter. We use [Gross and Popescu, Remark 6.10 and Proposition 6.14](https://arxiv.org/pdf/math/0001089v1) for the two resolutions and the second pencil, and [Gross and Pavanelli, Theorems 1.1 and 1.4](https://arxiv.org/pdf/math/0512182v1) for the nodes and integral basis. The explicit family below does not require a classification of singular fibers of the second pencil.

## 1. A curve of three-planes

Keep the quadratic coefficients $u=ac,v=-b^2,w=a^2+c^2$ of [the reflection calculation](reflection.md#1-two-quadrics-in-the-fixed-plane). Write
$$
       D=2u+w,\qquad J=2u-w,\qquad h=2v/D,\qquad i^2=-1 .
$$
In particular $DJh\ne0$ and $h^4\ne1$. Introduce Fourier coordinates $r_j,s_j$ by
$$
 x_{2k}=\sum_{j=0}^3 i^{k d_j}r_j,\qquad
 x_{1-2k}=\sum_{j=0}^3 i^{k d_j}s_j,\qquad (d_0,d_1,d_2,d_3)=(0,2,1,3).
$$
Then $(f_0+f_2)/2,(f_0-f_2)/2$ are respectively
$$
\begin{aligned}
 U(r,s)&=D(r_0^2+r_1^2)+2v(s_0^2-s_1^2)+2J r_2r_3,\\
 V(r,s)&=D(r_2^2+r_3^2)+2iv(s_2^2-s_3^2)+2J r_0r_1 .
\end{aligned}
$$
The analogous odd-index combinations interchange $r,s$.

Fix four ratios $R_j=r_j/s_j$ in $\mathbb P^1$, meaning that each pair is constrained to a vector line, with $(0,0)$ allowed. This gives a projective three-plane. We want the two $U$ equations to be proportional there, and likewise the two $V$ equations. Put $l=R_0R_1$, $m=R_2R_3$. On the dense torus it suffices to impose
$$
 \begin{aligned}
 R_0^2&=(m-h)/(1-hm), & R_1^2&=(m+h)/(1+hm),\\
 R_2^2&=(l-ih)/(1-ihl), & R_3^2&=(l+ih)/(1+ihl).
 \end{aligned}                                                    \tag{1}
$$
Indeed $U(r,s)=m U(s,r)$ and $V(r,s)=l V(s,r)$ by substitution. Multiplying the two equations of either row gives the **same** base curve
$$
                  B_0:\qquad l^2(1-h^2m^2)=m^2-h^2
                   \qquad\text{in } \mathbb P^1\times\mathbb P^1.       \tag{2}
$$
It is smooth elliptic, as the double cover of the $m$-line has four simple branch values $\pm h,\pm1/h$.

Take $B$ to be the normalization obtained by adjoining $R_0,R_2$ from (1), setting $R_1=l/R_0,\ R_3=m/R_2$. This is a connected étale cover of degree four. In fact the divisors of the two radicands on $B_0$ are twice
$$
     [(0,h)]-[(\infty,1/h)],\qquad [(ih,0)]-[(1/(ih),\infty)]
$$
respectively. These differences have distinct nonzero classes in $\operatorname{Pic}^0(B_0)[2]$. The maps $(-1/l,1/m)$ and $(1/l,-1/m)$ preserve (2), have no fixed points, and send the first point of the respective differences to the second. A fixed-point-free involution of an elliptic curve is translation by a nonzero two-torsion point, and the two maps are distinct. This proves independence of the square classes. The even orders give étaleness also at the zeros and poles. Thus $B$ is elliptic. The maps $l,m$ on it have degree eight, and all $R_j$ have degree four by (1).

The formulas in homogeneous coordinates hold everywhere by continuation. In each pair of factors forming $l$ or $m$, a zero of one never coincides with a pole of the other. This follows from the four distinct special values in each row of (1). Knowing $l,m$ and the four ratios determines a unique point of $B$. Away from zeros and poles of the two adjoined roots the sign choices distinguish the four sheets. At a zero or pole of a root its partner is finite nonzero and distinguishes the choices, by the product identity and the simple zero or pole of the corresponding product. In particular one parameter has all $R_j=1$, giving the plus plane of the reflection.

## 2. All members are smooth

Let $P=\mathbb P_B(\mathcal U)$ in the convention of lines, where $\mathcal U$ is the direct sum of the four tautological lines of the ratios. Write $H$ also for the hyperplane class here. We have $\deg\mathcal U=-16$. The restricted quadrics give a map
$$
                  \mathcal Q=m^*\mathcal O(1)\oplus l^*\mathcal O(1)
                        \longrightarrow\operatorname{Sym}^2\mathcal U^\vee .
$$
Indeed the two $U$ forms are proportional in the ratio $[m:1]$ including the homogeneous interpretation at infinity. Thus their map from a trivial rank-two bundle factors through $m^*\mathcal O(1)$. Likewise for $V$. The degree of $\mathcal Q$ is sixteen.

The determinant of a linear combination is a binary quartic in $\operatorname{Sym}^4\mathcal Q^\vee\otimes(\det\mathcal U^\vee)^2$. Its discriminant has degree six in the coefficients and weight twelve in a change of two variables, as follows also by taking the product of the six squared brackets of the four linear factors. It is a section of
$$
                 (\det\mathcal Q^\vee)^{12}\otimes
                 (\det\mathcal U^\vee)^{12},
$$
of degree zero on $B$. It is nonzero at the [reflection plane](reflection.md#1-two-quadrics-in-the-fixed-plane). Hence it never vanishes. This proves that the family $S\subset P$ is smooth over $B$ with smooth elliptic quartics as fibers. Its degree with respect to $H$ is
$$
             \int_S H^2=\int_P H^2(4H^2-2H c_1(\mathcal Q))
                        =4\cdot16-2\cdot16=32,                      \tag{3}
$$
using the two equations of the family and the projective bundle formula.

## 3. Exactly 64 double points

The evaluation map $f:S\to\mathbb P^7$ lands in the nodal threefold. In coordinates $a_j$ on the four vector lines of a plane, the equations of its quartic have form
$$
   c_0a_0^2+c_1a_1^2+c_{23}a_2a_3=0,\qquad
   c_2a_2^2+c_3a_3^2+c_{01}a_0a_1=0 .
$$
Every displayed coefficient is nonzero. For a square term this uses invertibility of the two-by-two system on $r_j^2,s_j^2$ since $h^4\ne1$. For a cross term it uses $J\ne0$ and absence of a simultaneous zero and pole in its pair. Thus at least three slots $(r_j,s_j)$ of each image point are nonzero. In each plane the locus with one specific slot missing consists of four distinct points. For example if $a_0=0$, the second equation gives two distinct nonzero ratios of $a_2,a_3$, and the first gives two nonzero values of $a_1$ after scaling. These are simple points of the plane section.

The visible ratios determine $l,m$, even if one slot is missing. A single ratio from each row of (1) suffices by the invertible fractional linear transformations of the squares. Since $B\to B_0$ is étale this also detects every nonzero base tangent. The restriction to each fiber is an embedding, so $f$ is immersive everywhere. It is proper with finite fibers.

If slot zero is missing, the visible $R_1$ determines $R_0$ by the product except at $R_1=0,\infty$. In those cases $(l,m)$ equals $(0,-h)$ or $(\infty,-1/h)$ respectively. The missing ratio is finite nonzero and has two possible signs. The visible second pair has two choices of signs with prescribed product. For each such choice, both values of $R_0$ give exactly the same four points with slot zero missing, because the remaining plane coordinates and the original quadrics there are unchanged. The count is $2\cdot2\cdot4=16$ double points. The other missing slots give the identical count by interchanging the two entries of a row or exchanging rows with the corresponding constants in (1). The sets are disjoint. These are all the failures of injectivity, so $f$ is the normalization of its image $\Sigma$.

At each collision the two surface tangent planes have zero intersection in the ambient tangent space. For example with slot zero missing, a common first derivative must vanish in that slot since the two vector lines in it are different. It determines the same derivative on $B_0$ via the visible slots. In the case $R_1=0$ the two derivatives of $R_1=l/R_0$ have opposite coefficients of $dl$, which is a local parameter differential there. Hence the base derivative must vanish. Use reciprocals at infinity. A remaining fiber tangent with zero derivative in the missing slot vanishes by simplicity of the four points. This argument works for any missing slot. Both tangent planes fit in the tangent space of the threefold, so every collision is singular on the threefold. There are exactly 64 nodes by the cited theorem. Thus we have accounted for all of them. The map embeds away from the nodes, by properness and the local immersion property.

## 4. Which small resolution separates the branches?

Blow up the nodes. The exceptional quadric at a node contains two disjoint lines cut out by the two surface branches, given by the projectivized tangent planes. They are in one ruling. Locally the strict transform is the blowup of each smooth branch at the point, meeting the exceptional quadric transversely along its line. Contracting the ruling of those lines therefore recovers the two smooth branches at distinct points on the exceptional curve. In the opposite small resolution each branch contains that curve. For the first description, the map on the blown-up branch contracts its exceptional line and descends to the original smooth branch. Its composite into the projective space is the original immersion.

The strict transform divisor has intersection $+2$ with the exceptional curve in the separating resolution and $-2$ in the other. Indeed on the common blowup the strict transform cuts two lines of one ruling on the exceptional quadric, whose normal bundle is $\mathcal O(-1,-1)$. The pullback of the divisor to the blowup must have degree zero on the contracted ruling. Adding zero or twice the exceptional divisor gives this property, and the degrees on the opposite ruling are then $2,-2$ respectively.

On $X$ write the strict transform as $\alpha H+\beta A$. All 64 exceptional curves have degree $\beta$ against it, so the choice is uniform. By (3), $\alpha+\beta=2$. The separating choice $\beta=2$ would give a vertical surface since its intersection with $HA$ would be zero. But it contains the [horizontal reflection curve](reflection.md#2-its-base-degree-is-eight). Hence $\beta=-2,\ \alpha=4$.

On the flopped space $X^+$ the strict transform is therefore smooth, isomorphic to $S$ and in $|4H-2A|$. Here we use the divisor identification in codimension one and the integral Picard basis on $X$ from simple connectivity, $h^{1,0}=h^{2,0}=0$ and the cited lattice calculation. It is a smooth fiber of the second abelian surface pencil. In particular it is an abelian surface, also following from trivial canonical bundle by adjunction and its map to the elliptic curve $B$. Each quartic on $S$ is a translate of an elliptic subgroup. The family of quartics is the quotient by that subgroup since the fibers are connected.

The [checks](checks/quartic_family.py) verify the Fourier equations, the two involutions on the parameter curve, the degrees, and the 64 node coordinates in one split residue field. The incidence proof in §3 is over $\mathbb C$.
