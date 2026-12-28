# The Coulomb field, end interaction and stress of five-charge cells

**Classical result.** The [magnetic energy minimizer](images.md) for a long row of the [five primitive charges](rotating.md) produces two effective Coulomb poles $\pm m$ in the dilute limit. The same $m$ follows independently from the meridian, the cell dipole and the long-range end interaction. Maxwell stress across a middle gap is tensile in the limit. No magnetic return field is prescribed. The limits concern a sequence of initial data. They do not show that separated ends are permanently bound to a particular collective state.

## 1. List and units

In a unit cell put five charges $p_j=g^j(1-g)m$, at $x_j=(j+1/2)h$ on the axis, $h=1/5$, $0\le j<5$. Use $N$ cells in $[0,N]$. Then
$$
 \sum p_j=0,\qquad \sum x_j p_j=-m,\qquad |m|^2=4,\qquad
 c_l=p_0\cdot p_l=(10,-5,0,0,-5)_{l\bmod5}.
$$
For the dipole sum use $p_j=b_{j+1}-b_j$, $b_0=b_5=0$, $\sum_{j=0}^4 b_j=5m$. Use the positive orientation on spheres about these sources. Reversing it changes the signs of the readings.

In the flat limit of [the image construction (2)](images.md#2-exact-periods-and-a-coulomb-limit), put $G(X,t)=|X-t\hat z|^{-1}$. The limiting field in turns is
$$
 V_N(X)=\tfrac12\sum_{k=0}^{N-1}\sum_{j=0}^4 p_jG(X,k+x_j),\qquad
 \mathbf B_N=-\nabla V_N,\qquad F_N=*_\delta\mathbf B_N^\flat .
$$
The flux of an individual source is $2\pi p_j$. For the flat energy and stress take $|\mathbf B|^2/(8\pi)$ as the energy density. These coefficients are in cell and flux units and can be converted by the common gauge and length normalizations. A field in turns is distinct from the small gravitationally normalized field in the constraint equations.

## 2. A pointwise end measurement

For smooth $f$ on $[0,1]$ the functional
$$
 \sum p_j f(x_j)-m[f(0)-f(1)]
$$
annihilates affine functions. Taylor's remainder bounds its norm by $C\sup|f''|$. Applying it on consecutive cells makes the end differences telescope. If $d$ is the distance to the segment and $d\ge1$, this gives
$$
 \left|\partial_X^l\left(V_N-\frac m2[G(X,0)-G(X,N)]\right)\right|
 \le C_l d^{-2-l}.                                                     \tag{1}
$$
Indeed the error from one cell is bounded by a constant times its distance to power $-3-l$. Their sum satisfies the bound by comparison with the integral along the axis, with the one or two closest terms bounded separately. The constants are independent of $N$.

There is a stronger form for $0\le z\le N$ away from the axis. Write $V_N$ as the infinite cell sum minus the omitted left and right tails. On each tail the same telescoping estimate has distance equal to distance from its nearest end, $R_0=|X|$ or $R_N=|X-N\hat z|$. The infinite potential is periodic, bounded for cylindrical radius $r\ge1$, and has zero $z$-average. Absolute convergence of its cell sum follows from cancellation of the monopoles in each cell. Its mean vanishes since translation by $h$ acts by $g$, with no fixed vector. Separating the bounded harmonic function into Fourier modes gives multiples of $K_0(2\pi |k|r)$ for $k\ne0$. Equivalently one can take the Fourier coefficients at $r=1$ and propagate outwards by the decaying radial solutions. Thus for any fixed $0<\delta<2\pi$ the error in (1) is bounded in this region by
$$
 C_l\left(R_0^{-2-l}+R_N^{-2-l}+e^{-\delta r}\right),\qquad r\ge1 .   \tag{2}
$$

On a sphere of radius $R$ about zero, $1\ll R\ll N$, remove only the cap pointing down the row where $r<(4/\delta)\log R$. On the outward hemisphere use (1) and on the inward one use (2). The remaining surface has
$$
 \mathbf B_N=\frac{m X}{2R^3}+O(R^{-3}+N^{-2}).
$$
The error is uniform even close to the cut circle. Integrating and bounding the removed solid angle yields
$$
 \frac{1}{2\pi}\int_{\rm punctured} F_N
       =m+O(R^{-1}+R^2/N^2).
$$
The other end gives $-m$. The whole sphere when it avoids the sources has integral flux in magnetic units. Its excluded disk matters.

## 3. The meridian

At $(r,z)$ take the angular potential $a_N d\varphi$ in the gauge with zero coefficient on the axis above all charges. In the sum for $V_N$ replace $G(X,t)$ by
$$
 f(t)=1-\frac{z-t}{\sqrt{r^2+(z-t)^2}} .
$$
This gives $a_N$. Direct differentiation gives $F_N=da_N\wedge d\varphi$ off the axis. The same cell estimate gives
$$
 a_N=\tfrac12 m[f(0)-f(N)]+O(1/r),\qquad r\ge1 ,
$$
since the sum of the suprema of $|f''|$ is bounded by $C/r$ by scaling the one-dimensional integral, or by splitting into cells inside and outside distance $r$ from $z$. Thus for $1\ll r\ll\min(z,N-z)$ the phase in turns tends to $-m$. The orientation here makes the left end positive and the meridian negative. Based at any other regular gap the coefficient can change by an integral period. In particular the nonintegral reading on $Q=m/5$ survives this change.
## 4. An energy check and a force check

For the flat point array subtract only the divergent individual self-energies, equivalently integrate outside shrinking balls with the individual $|p_j|^2/(8\,\text{radius})$ subtractions. Pair energies are $p_i\cdot p_j/(4\,\text{distance})$ by integration by parts. Let $W_0$ denote the within-cell pair sum and put
$$
 W_l=\frac14\sum_{i,j=0}^4\frac{p_i\cdot p_j}{l+x_j-x_i}
     =-\frac{|m|^2}{2l^3}+O(l^{-5}),\qquad l\ge1 .
$$
The constant term cancels by neutrality, odd powers of $x_j-x_i$ by exchange, and the quadratic moment is $-2|\sum x_jp_j|^2$. For $W_{\rm bulk}=W_0+\sum_{l\ge1}W_l$ and $W_{\rm ends}=-\sum_{l\ge1} l W_l$ one has
$$
 \begin{aligned}
 W(N)&=N W_0+\sum_{l=1}^{N-1}(N-l) W_l\\
 &=N W_{\rm bulk}+W_{\rm ends}+\sum_{l\ge N}(l-N)W_l\\
 &=N W_{\rm bulk}+W_{\rm ends}-\frac{|m|^2}{4N}+O(N^{-2}).
 \end{aligned}
$$
The last step uses $\sum_{l\ge N}(l-N)l^{-3}=1/(2N)+O(N^{-2})$. The $1/N$ term equals the interaction of the two effective opposite charges. The subtracted coefficient $W_{\rm bulk}$ need not be positive.

For an even number of cells take a gap at the midpoint with $J=5N/2$ charges on either side. The integrated flat Maxwell traction is
$$
 \mathcal T_J=\frac1{8\pi}\int_{\text{midplane}}
     (|\mathbf B_z|^2-|\mathbf B_{\rm tan}|^2)\,d^2x
   =-\frac1{4h^2}\sum_{l=1}^{2J-1}\frac{\min(l,2J-l)c_l}{l^2}.
$$
For the equality integrate the Maxwell stress tensor on the upper half-space with little source balls removed. The outer term vanishes and the sphere terms give the Coulomb forces. Pairs on the same side cancel. There are $\min(l,2J-l)$ crossing pairs at separation $lh$. This retains the tangential field term which need not vanish for the rotating charges. The right side tends to
$$
 \mathcal T_\infty
 =-\frac1{4h^2}\sum_{l\ge1}\frac{c_l}l
 =\frac5{4h^2}\sum_{n\ge0}\left(\frac1{5n+1}+\frac1{5n+4}
                                         -\frac2{5n+5}\right)>0.         \tag{3}
$$
Indeed the partial sums of $c_l$ are bounded, so the triangularly weighted tail with $l>J$ tends to zero by summation by parts. Each grouped term is positive. The [independent quadrature](checks/polarization.py) includes a direct integral of the two field components for 20 sources and checks the pair formula to 30 decimal places. The limiting value is about $31.872607$ in these flat units.

## 5. Passing to smooth data and accounting for hidden energy

For each fixed $N$ the punctured spheres, middle loop and any bounded part of the middle plane used above avoid all centers by a positive distance. The field convergence (2) of [the image calculation](images.md#2-exact-periods-and-a-coulomb-limit) thus applies there. For the loop one can use the exterior annulus to infinity closed by a distant cap. Equivalently use the disk in a gap. Only integer periods distinguish them. For the entire plane, convergence of the integrated field stress follows also on the tail by uniform multipole decay for fixed $N$ and small $a$. In the product data with $g=w^4H_+^4\delta$ the weighting of the squared field components times plane area differs from the flat expression by the factor $w^{-2} H_+^{-4}$ after dividing out $\epsilon^2$. This factor tends to one first as $\epsilon\to0$ and then $a\to0$ at fixed observation points, and is bounded by one. Hence the sphere, phase and normalized traction limits hold along a diagonal sequence of **smooth** data. Choose $N$ and observation radii first, then $a$, then $\epsilon$ so the errors at that stage tend to zero. A uniform fixed cell scale is not proved for this sequence.
There is a separate energy on the **entire** smooth slice. Use $M=5N$ mouths and let $L_M$ be the graph Laplacian on the list with weights $1/(h|i-j|)$. Inverses below act on the sum-zero space. Write $q$ for the full list of vector charges and $c_i^{\rm jump}$ for the potential jumps in the image solution, distinct from the $c_l$ in (3). With energy measured in the seed metric, or the final proper magnetic energy divided by the common squared field amplitude before length scaling, Green's formula gives
$$
 E_{\rm full}
 =\frac{1}{8\pi}\int |F_0|^2\,dV_{\bar g}
 =\frac14\sum_i c_i^{\rm jump}\cdot q_i,\qquad
 \lim_{a\to0} a^2 E_{\rm full}=\frac18\langle q,L_M^{-1}q\rangle .
$$
The visible boundary normals at the seams point into the deleted balls. Since $F_0=-\bar * df$, the visible contribution is the positive potential times the flux in the center-outward convention. The other sheet subtracts its potential and infinity contributes zero. The last equality uses the exact period response (1) of the image calculation.

Here the length dependence can also be obtained analytically. Set $b=2\log M/h$ and $w=(L_M-bI)q$. The off-diagonal part of $L_M q$ is uniformly bounded, by the bounded partial sums of the periodic zero-mean charges and summation by parts on either side. Its diagonal coefficient at $i=0,\ldots,M-1$ is $(H_i+H_{M-1-i})/h$ with $H_i$ the harmonic numbers. Subtracting $b$ leaves a quantity bounded by a constant times
$$
 1+|\log((i+1)/M)|+|\log((M-i)/M)| .
$$
Consequently $\|w\|^2=O(M)$ by integrability of the squared log. The graph weights are at least $1/(hM)$, giving $L_M\ge I/h$ on the sum-zero space. Thus
$$
 \langle q,L_M^{-1}q\rangle
 =\frac{\|q\|^2}{b}+\frac{\langle w,L_M^{-1}w\rangle-\langle q,w\rangle}{b^2}
 =\frac{10 M}{b}+O(M/b^2).
$$
It follows that
$$
 \lim_{M=5N\to\infty}\frac{\log M}{M}\lim_{a\to0}a^2 E_{\rm full}
 =\frac{10 h}{16}=\frac18 .
$$
For fixed $M$ the visible part has energy only $O_M(1/a)$. To check near a visible sphere with center distance $r_i\ge a$, the pole bounds give $H_+=O_M(1)$, $\nabla H_+=O_M(a^2/r_i^2)$, $P_+=O_M(1/r_i)$ and $\nabla P_+=O_M(1/r_i^2)$ in a fixed small neighborhood. Hence $|F_0|_\delta\le C_M/r_i^2$ there and the seed energy weight $H_+^{-2}$ is at most one. The exterior away from all such neighborhoods has bounded energy by the fixed-list decay. The leading $a^{-2}$ term therefore comes from the hidden region. It cannot be recovered by subtracting the self-energy of visible flat monopoles.

These limit orders distinguish three observables. The sharp Coulomb end and the tensile plane stress concern the exterior. The minimum of the magnetic energy concerns a fixed geometry and its entire topology. The energetic cost of moving fixed end states apart in a quantum theory is still open.
