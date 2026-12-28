# Can a flat magnetic exterior survive a massless charged current?

**Conditional result in four dimensions.** Consider a straight, static codimension-two defect. Outside it use a flat cone of opening $2\pi b$, with $0<b\leq 1$, and a flat Cartan connection. Take one massless $\mathcal N=4$ vector multiplet for each Lie algebra generator. Use the spin structure extending over a smooth disk and no other monodromy, scalar profile or new light field. Work at one loop in background Feynman gauge, on the infinite punctured cone with the domains specified below.

* Suppose $b=1/n$ for odd $n$, each root phase is an $n$-th root of unity and the fields lift regularly to the plane. For simply laced factors of rank at most four, vanishing of the exterior current forces **each root phase to have order 1, 3 or 5**. The result includes arbitrarily large odd multiples of seven.
* For phases of order dividing seven, vanishing forces triviality on the roots throughout $0<b\leq1/7$ under the derivative prescription in §3. This version uses a small exact enumeration.
* There are cancellations outside these hypotheses. At opening $2\pi/14$ a balanced choice of spinor modes permits zero total current for an $A_3$ phase of order fourteen. More generally a choice of singular matter modes can give zero even for a single pair of roots.

The statements concern an exterior saddle to first order. A running flux, a finite string, extra fields or different dynamics at its center can evade this test. It gives no upper bound on **all** the magnetic charges in W17.

## 1. Why consider a root of order seven?

Use the [order-seven CHL conventions](../../papers/w17-thresholds.tex) and compactify further on a spectator two-torus. Take no mixing and generic spectator radii. At the unmixed enhancement with irrational $\lambda^2$, a charge with zero right projection must have $a=b$ in the lattice coordinates of that calculation, and $c=t=n_{\rm KK}=k=0$. Indeed the positive form $F$ there must vanish and $n_{\rm KK}=\lambda^2 k$. All spectator coordinates vanish by the same irrationality test. The purely left sites are multiples of the short root $r$. The zero-winding lift at $r$ supplies a gauge boson. At $2r$ the free one-string minimum in $\alpha'M^2/4$ units is $1$, above the comparison value $4/7$. Two massless gauge bosons pass in a multiparticle convention. Only the one-particle question motivates this root-line test.

More generally the free comparison fails along $ar$ whenever $a\equiv 2\pmod7$. If the image of all admitted readings on $r$ is finite of order prime to seven, some such $a$ is invisible by the Chinese remainder theorem. If each reading has order dividing 15 on $r$, one can take $a=30$. The free test extends to zero spectator charge since that fixes both added momenta and windings. Inferring an interacting exclusion would require additional input.

The rank bound also has a simple origin. At perturbative enhancements of this four-dimensional model the left Cartan rank is $2+2=4$. The neutral weight-one algebra has just the four oscillator currents. The shift excludes nontrivial twists at zero winding and the unprojected neutral coinvariant lattice has minimum at least four. At a purely left nonzero charge the possible gauge roots have squared length $2$ or $2/7$ in the free threshold formula. In the dual coset the half-norm is integral and outside it the half-norm is in $\frac17\mathbb Z$. The right-moving superpartners complete vector multiplets. In a compact crystallographic root system the ratio seven cannot occur within an irreducible component. Thus the free gauge algebra gives precisely the type of factors considered here, with abelian factors contributing no charged adjoint fields. Additional nonperturbative massless fields would require repeating the calculation.

## 2. Current of a root pair

Write $R$ for proper radius, $\theta$ for angle of period $2\pi b$, and $e^{2\pi i f}$ for the phase of a positive root. Take $D=\partial+iA$ and normalize the probe by the charge of that root. The coefficient $j$ below measures the derivative of the Euclidean one-loop action in a unit angular frame,

$$
 J_{\hat\theta}(R)=\frac{j}{2\pi^2 b^3 R^3}.
$$

A physical electric current can be defined with the opposite sign. We only need the zeros. In a parallel frame a normal spin $s$ has angular phase $x_s=\{f+s(b-1)\}$. The weights in the log determinant, per pair of opposite roots, are

$$
\begin{array}{c|rrrrr}
s&-1&-1/2&0&1/2&1\\ \hline
w_s&1&-4&6&-4&1 .
\end{array}
$$

The longitudinal components along the defect cancel the two ghosts. Six scalars remain. The fermions give four charged Dirac determinants with two spin components of multiplicity two before the factor $-1/2$ from squaring. At an exterior field variation of normal curvature $B$, both spin operators include $-2sB$. For a vector this follows from $-2i F_{ij}$ on the two normal components. For the Dirac square it follows from $-i\gamma_1\gamma_2 B$ and rotation generator $-\gamma_1\gamma_2/2$.

First use the regular Bessel solution component by component. This is a reference calculation for general $b$. Put $x=x_s$, $\xi=m+x$, $m\in\mathbb Z$. For parallel separation $z$ and angular separation $\delta$ the Green function is

$$
 G_x=\frac{1}{8\pi^2 bRR'\sinh T}
 \sum_m e^{-|\xi|T/b} e^{i\xi\delta/b},\qquad
 \cosh T=\frac{R^2+R'^2+|z|^2}{2RR'} .
$$

For example, integrate the radial heat kernel $e^{-(R^2+R'^2)/(4t)} I_{|\xi|/b}(RR'/(2t))/(2t)$ against the two parallel directions and the normalized angular wave. The transform of $I_\nu(y)$ at $\cosh T$ is $e^{-\nu T}/\sinh T$, also for $-1<\nu<0$ by its convergent series. The subtraction at zero angular separation is the smooth-plane kernel. Write $B_2(x)=x^2-x+1/6$ and $B_3(x)=x(x-1/2)(x-1)$. Expanding $e^{-xv}/(1-e^{-v})$ at $v=T/b$ gives

$$
 G_{x,\rm ren}(R,R)=\frac{B_2(x)/b^2-B_2(0)}{8\pi^2R^2},
 \qquad
 \sum_m\xi e^{-|\xi|v}=\frac23 B_3(x)v+O(v^3).
$$

The orbital derivative gives $-2i\partial_\delta G/R$ and the spin coupling gives $2s\partial_R G_{x,\rm ren}(R,R)$ after integrating the compactly supported variation of $B=\partial_R(R A_{\hat\theta})/R$ by parts. The $B_2(0)$ terms cancel. Consequently

$$
 j_{\rm reg}=\sum_s w_s\left(\frac{B_3(x_s)}3-s b B_2(x_s)\right).
$$

For $0<f<1/2$, let $u=1-2f$ and $P(t)=\max(t^2-b^2,0)$. Then

$$
 j_{\rm reg}=P(1-f)-P(u)-P(f).
$$

Indeed the fourth difference annihilates the cubic before taking fractional parts. The three wrap corrections follow from $B_d(x+1)-B_d(x)=d x^{d-1}$ for $d=2,3$. The result is positive for $f<1-b$ and zero for $f\geq1-b$. In the positive range, if both subtractions occur it reduces to $u-u^2+b^2$, and if only one occurs it is a difference of unequal positive terms. The reference answer is odd under $f\mapsto 1-f$.

With classical kinetic term $B^2/(2g^2)$, the radial field equation gives $\partial_R B=g^2 J_{\hat\theta}$ to this order in the unit-charge example. With no uniform applied field this yields $B=-g^2 j/(4\pi^2 b^3R^2)$. The flux in units of $2\pi$ between two radii therefore changes by $-g^2j\log(R_2/R_1)/(4\pi^2 b^2)$. At large logarithms a fixed-order expansion ceases to control the result. For related vacuum polarization from a thin flux line see [Goldhaber, Li and Parwani, (1)–(3)](https://arxiv.org/abs/hep-th/9305007v2). The logarithm is specific to this dimension.

## 3. Which radial branches enter?

A branch change $J_\nu\to J_{-\nu}$ is square integrable at the origin in the transverse measure when $0<\nu=|\xi|/b<1$. In the heat kernel calculation its numerator changes by $2\sinh(\nu T)$. The change in $j$ per unit positive weight is

$$
 \Delta j=|\xi|(\xi-2sb).
$$

A logarithmic solution at order zero is excluded here. The two powers for a scalar and the paired powers for a Dirac field have flat-space precedents in [Bianchi et al., §§3–4 and appendix B](https://arxiv.org/abs/2104.01220v2). A sign detail matters. In the normalization of their equations (2.23) and (3.40), differentiation of $(1-\alpha)^3$ gives a minus sign for the last term of (3.39), where v2 prints a plus. We use the angular momentum directly. The opposite angular scalar modes give opposite signs. At $b=1$ a single Dirac field gives $f(1-f)(1+f)/(3\pi^2 R^3)$ or $-f(1-f)(2-f)/(3\pi^2 R^3)$, agreeing with the two extremes of (4.28) after accounting for the charge convention.

Here is a choice of domains that pairs the normal gauge modes with the ghost modes in the flat exterior. Take the regular ghost basis, and for the vector use normalized gradients and their transverse Hodge duals. The exterior connection is flat. On a scalar angular mode with signed label $t=m+f$, the two complex derivatives shift the labels to $t\pm b$. Bessel recurrences give orders $|t|/b+1$ and $|t|/b-1$, the latter for the shift towards zero. Thus the derivative basis requires the following changes relative to §2.

| Condition | Spin | Signed label | Added term |
|---|---|---|---|
| $f<b$ | $-1$ | $f-b$ | $b^2-f^2$ |
| $1-f<b$ | $1$ | $f-1+b$ | $(1-f)^2-b^2$ |

These replace the two truncated vector terms by their untruncated differences. With the fermions still at the reference value the sum becomes $u-P(u)$. At $f=0$ there is no shift to a singular order from a constant angular mode since $J_{-1}=-J_1$. Take the charge-symmetric zero-current prescription there.

When $0\leq u<b$ a Dirac operator has a pair of critical labels $(b-u)/2$ and $-(b+u)/2$ of spins $+1/2$ and $-1/2$ respectively. Set $\nu=(b-u)/(2b)$. The two first-order radial solutions pair the orders $(-\nu,1-\nu)$ and $(\nu,\nu-1)$ up to component phases, as follows by applying $\partial_R\pm\nu/R$ to the first component. Either pure solution excludes the singular coefficient in one component. The radial boundary form pairs the two singular coefficients, so either such condition kills the boundary flux. A Dirac field contributes an extra $+(b^2-u^2)/4$ or $-(b^2-u^2)/4$, respectively. When $u\geq b$ one partner of the alternative solution is no longer locally square integrable, and no correction is required.

With all scalars regular and the first fermion choice for all four when available, the result is $u-u^2+b^2>0$ for $0<f<1/2$. A split of two and two leaves $u-P(u)>0$. In contrast, if $b>1-f$, choose the split and change one scalar mode of label $f$ and one of label $f-1$. The total becomes

$$
 u+f^2-(1-f)^2=0 .
$$

This example is a Gaussian domain choice. It establishes neither a nonlinear gauge-invariant defect nor an infrared stable one. In particular, even a zero exterior current would leave the core and the end of a tube to construct. At odd quotient angle with order dividing $n$, all $n\xi$ are integral. No strictly fractional radial order occurs. For $b\leq1/7$ with $f=k/7$, $k=1,2,3$, neither of the vector corrections, the alternate scalar modes nor the critical Dirac choices occur. In the latter range a change of the vector prescription would be a separate issue.

## 4. Finite images and the root current

Let $n\geq3$ be odd, $b=1/n$ and $f=k/n$, $1\leq k\leq(n-1)/2$. The result from §2 is

$$
 \frac{j}{b^3}=n K(k),\qquad K(k)=2k(n-2k)+1 .
$$

Extend $K$ oddly modulo $n$, with $K(0)=0$. For a second calculation label the nonidentity images by $v=2\pi l/n$, $1\leq l<n$. The spatial rotations are $2v$ and the lift acts by $e^{2isv}$. This enumerates the smooth-disk lift since doubling permutes the residues for odd $n$. The root phase is $e^{2ikv}$. Each scalar image at coincidence contributes $1/(16\pi^2 R^2\sin^2 v)$. Its angular derivative multiplies it by $\cot v$. The weighted spin trace is $C(v)=4(1-\cos v)^2$. Including the spin term gives $2i(C'-C\cot v)/R$ times the scalar image and phase. The real sum for $j/b^3$ is therefore

$$
 -\sum_{l=1}^{n-1}
 \frac{2-3\cos v+\cos^3 v}{\sin^3 v}\sin(2kv).
$$

The [check](checks/current.py) takes the exact trace of this rational function of $z=e^{iv}$ in the algebra with modulus $(z^n-1)/(z-1)$. Through odd order 17 the two calculations agree, including $77,91,49$ at seven.

Vary the Cartan connection in all directions. The resulting covector is proportional to $\sum_{\alpha>0} \alpha K(k_\alpha)$, where the holonomy along $\alpha$ has label $k_\alpha$. Each simple factor must have zero sum separately. For $A_{m-1}$ write the labels as $x_i-x_j$ modulo $n$. For $D_4$ use $x_i\pm x_j$. Every assignment on the root lattice occurs this way. In type A fix $x_1=0$ and in type D use that two is invertible modulo odd $n$ and the root lattice has index two in $\mathbb Z^4$.

## 5. All odd orders

For $A_{m-1}$, $2\leq m\leq5$, the equations are

$$
 \sum_{j\ne i} K(x_i-x_j)=0 .
$$

The sum of the left sides vanishes identically, so vanishing as a covector on the trace-free Cartan is equivalent to these equations. Each occupied position has multiplicity congruent to $m$ modulo two, since every nonzero term is odd. Two positions alone cannot balance. This settles $m=2,4$. For $m=3$ the only nontrivial possibility has all positions distinct. Every cyclic gap must be below $n/2$ or the forces at an endpoint have the same sign. The three short gaps have equal $K$. On the integer short range $K$ is injective since

$$
 K(x)-K(y)=2(x-y)(n-2x-2y)
$$

and $n$ is odd. Thus all three gaps are equal.

For $m=5$ first suppose there are three positions with multiplicities $3,1,1$. The two gaps incident on the triple must agree, say $a$. The remaining gap $n-2a$ would have to satisfy $K(n-2a)=3K(a)$. The difference is $2(n-2a)(a-n)-2<0$.

Now take five distinct positions. Fix their cyclic order, translate the first to zero, and specify which forward pair distances exceed $n/2$. There is **at most one integral solution** with this information. Indeed write each centered distance as $t_{ij}=x_i-x_j+q_{ij}n$ in $(-n/2,n/2)$. Its sign $\epsilon_{ij}$ and $q_{ij}$ are fixed. Subtract two solutions with differences $\Delta_i=x_i-x'_i$. Since $K(t)=2nt-4\epsilon t^2+\epsilon$, division by two gives

$$
 n\left(5\Delta_i-\sum_j\Delta_j\right)
 =2\sum_{j\ne i}\epsilon_{ij}(t_{ij}+t'_{ij})(\Delta_i-\Delta_j).
$$

If the differences are not all zero, divide by the largest power of two common to them. Reduction modulo two makes the resulting coordinates equal in parity, yet the first is zero and at least one is odd.

All five gaps are short. The sums of two consecutive gaps that exceed $n/2$ must share a gap pairwise, so there are at most two such sums. These comparisons determine all the pair distances needed above.

1. With no such sum, rotating the gap list preserves the comparisons, so uniqueness gives the regular pentagon.
2. With one such sum, reflection in its middle vertex preserves the comparisons. Uniqueness gives the cyclic gaps $(a,a,c,d,c)$ with $2a>n/2$. At the first and fourth vertices, numbering from the vertex before the first $a$, the equations give
   $$
   K(a)=K(2c+d)+K(c)+K(c+d),\qquad K(d)+K(c+d)=K(c)+K(a+c).
   $$
   Substituting $2a=n-2c-d$ in the second gives $3n=8c+7d$. The first then requires $c(2c-d)=1$. Yet $2c+d<n/2$ gives $d>4c$.
3. With two such sums, reflection in the shared gap gives $(a,h,a,d,d)$ with $a+h>n/2$. The first vertex requires $K(a)=K(a+2d)+K(2d)+K(d)$. Here $a+2d=n-a-h<n/2$. Expansion gives $d(8a+18d-5n)=1$. Thus $d=1$, $8a=5n-17$ and $h=(9-n)/4>0$. Of the possible odd $n=5,7$, the first fails the strict comparison and the second has nonintegral $a$.

In $D_4$ change individual signs to arrange $0\leq x_i<n/2$. These sign changes preserve the root set. For a nonzero position $x$ of multiplicity $m$, the equation contains $m-1$ copies of $K(2x)$ and the pairs $K(x-y)+K(x+y)$ for the remaining entries. For $0<t<n$ the signed periodic function satisfies $K(t)\equiv 1+2t\pmod4$, using the oddness of $n$ on the upper half. For a negative argument $x-y$ this formula acquires a shift of two upon reducing modulo $n$. Apply it first at the **largest** position, so no such negative differences occur. There the sum is $m-1+2(4-m)=7-m$ modulo four. Thus $m=3$. A remaining positive smaller entry would see three pairs each congruent to zero modulo four. To decide this case one must still use the equations themselves.

Indeed a smaller positive entry $y$ would require $K(x+y)=K(x-y)>0$. Hence $x+y<n/2$, contradicting injectivity on the short range. With the remaining entry zero the largest-position equation becomes $K(2x)+K(x)=0$, forcing $n-2x=x$. This gives order three. Each configuration listed as a possibility, including the regular pentagon when $5\mid n$, balances by substitution. This finishes the classification.

## 6. Narrow cones and two checks on the scope

For $0<b\leq1/7$ and seventh-root phases, §3 gives the same root equations with the short positive entries replaced, up to a common factor, by

$$
 (10+A,12+A,6+A),\qquad A=49b^2\in(0,1].
$$

The [finite check](checks/current.py) enumerates each nonzero label assignment, with one coordinate fixed in type A. The respective counts in $A_1,A_2,A_3,A_4,D_4$ are $6,48,342,2400,2400$. For each affine vector $U+A(V-U)$ it rules out a simultaneous positive zero using rational arithmetic. An example $(0,0,2,4,4)$ in $A_4$ balances at the excluded value $A=0$, so replacing the opening by its limit would lose an obstruction.

For an even order, the spin lift of the punctured cone need not descend from an ordinary cyclic action of that order on the plane spin bundle. Consider the punctured problem at $b=1/14$ with the derivative gauge prescription and balanced Dirac choices. Then $j(1/2)=0$ and for $k=1,\ldots,6$ the same polynomial formula holds, since $u\geq2/14$. It satisfies $K(k)=K(7-k)$. Thus the $A_3$ positions $(0,2,7,9)$ give zero current, although a simple root has a primitive seventh-root phase, nontrivial on its double. Another difference of five units has order fourteen. This is a cancellation example for the current equations only.

Finally, even in a one-root system, an exterior that is flat to leading classical order can acquire a one-loop field. Without control of the infrared limit, the microscopic defect and its endpoints, the calculation leaves their W17 readings undetermined. The choice of regular cover is particularly restrictive. Its relation to other possible cores must be justified in the vacuum being tested.

## Reproduction

Run `python3 research/w17/checks/current.py` with SymPy. It checks the two formulas for the regular kernel on a rational grid, the changes of radial modes, the image traces, the two reflection reductions, the complete odd-order classifications for $3\leq n\leq25$, the order-fourteen control and the continuous narrow-angle test. The all-order result uses the argument in §5.
