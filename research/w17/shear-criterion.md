# Exactly when a cyclic braid can hide its flux

**29 December 2026.** We give a criterion for the [single-circuit model](circuit-flux.md) with arbitrary integral shear and arbitrary braid inducing the prescribed cycle. A quotient over the fifth cyclotomic ring gives both directions, the exact number of readings for unequal windings, and a [five-sphere](fermat-link.md) consequence.

Retain the boundary longitude, oriented extended NS bundle and original graph return of those tests. Let $h$ be the odd shear at zero with
$$
        [h]=r[b]+\ell[k],\qquad r\ne0\bmod5
$$
in the [odd coinvariants](total-clutch.md#2-the-relative-class-of-the-two-disks). Write $S=S_+$ on even forms. Use the integral spin pairing $H$ of the [frame](checks/frame.py) on odd forms and set
$$
 q(h)=\tfrac12 h^t H h,\qquad
 \chi(h)= h^t H(S_--S_-^2)h,\qquad
 \Delta=n_1-n_2 ,
$$
where $n_1,n_2$ are the two windings of the **fifth power** of the braid. On a one-form $\beta(t)$ we have $q=0$ and $\chi=t^t C t$ for the Cartan matrix $C$.

**Theorem.** The following two possibilities are equivalent for fixed $h$ and braid, allowing the local translations to vary.

1. Some total flux $c\in E^*\setminus\Lambda$ gives an exterior reading $P$ of finite order prime to five.
2. The prescribed total class $[c]=r[m]$ admits $P=0$.

They occur precisely in the following cases.

| Windings | Necessary and sufficient condition |
|---|---|
| $n_1=n_2=n$ | $5\mid n$ |
| $n_1\ne n_2$ | $5\mid\Delta$ or $5\mid\chi(h)$ |

In the other cases the order is finite and divisible by five. In particular changing the second winding by five can change the answer when it breaks an exact equality.

## 1. The cyclotomic quotient

Use $J,K$ as in the [frame](checks/frame.py), where the matrix of $J$ is called $A$. Thus $N=\sum R^i=J N_0$, $N_0 J=5I$, and $K$ is an integral basis of $\ker N$. The columns of $K$ are the successive $R$-images of its first column. Write
$$
 B_i z=c(z)S_-^i h,\quad U=-S^{-1}(B_0 R-B_1),\quad
 W=U+V=(1-S)^{-1}B_0 N,\quad
 Q_S=2-S^2-S^{-2}.
$$
Here $c(z)$ denotes Clifford action. The extra term beyond the graph and the basic shift in the [circuit formula](circuit-flux.md#1-reduction-of-the-braid) is
$$
                  Tz=(\Delta U+n_2 W)z .
$$
At $[c]=r[m]$ the exact condition is $Tz\in L^0$, the integral even forms. It implies closure. Every such $z$ works, with a real lift of flux $y=N_0z$ and $v=y+rm$.

The following identities hold over the integers.
$$
 \begin{aligned}
 UK&=S U R K,& WK&=0,& WJ&=Q_S UJ,\\
 16\det U&=(\chi^2-5q^2)^2 .
 \end{aligned}                                                    \tag{1}
$$
The third identity also follows from $UJ=(1-S^{-1})B_0J$ and $Q_S(1-S)^2=-5S$. For reproducibility the [symbolic check](checks/shear_criterion.py) expands the first three identities on the eight coordinate variables of $h$. It builds the determinant by successively appending rows and comparing all coefficients, with 6,205 nonzero terms. The leading principal minors of twice the symmetric matrix of $\chi$ are $4,12,32,64,160,300,500,625$. Thus $\chi>0$ for $h\ne0$, and irrationality of $\sqrt5$ shows that $U$ is invertible over $\mathbb Q$.

Write $\mathcal O=\mathbb Z[\zeta]$, $\zeta=\exp(2\pi i/5)$, with $X=1-\zeta$. Identify $L^0$ with $\mathcal O^2$ by letting $\zeta$ act by $S$ and taking the scalar and the first degree-two coordinate as generators. Indeed their columns with successive powers $0,1,2,3$ of $1-S$ give a matrix of determinant one. Let
$$
   p=U K e_1\in\mathcal O^2,\qquad
   \phi(v)=p_1v_2-p_2v_1,\qquad
   I=\phi(L^0)\subseteq\mathcal O.
$$
By (1), $UK\mathbb Z^4=\mathcal O p$. The kernel of $\phi$ over the reals is exactly the real span of these four columns, by extension of scalars from the cyclotomic field. Define
$$
     D_h=\tfrac15\phi UJ,\qquad
     \gamma=\Delta+n_2(2-\zeta^2-\zeta^{-2}) .
$$
The map $D_h$ is an isomorphism over $\mathbb Q$ since $U$ is invertible and the columns of $J,K$ together span. By decomposing $z=Jy/5+Kx$ we get
$$
            \phi(Tz)=\gamma D_h y,\qquad
            \operatorname{Nm}(\gamma)=(n_1^2+3n_1n_2+n_2^2)^2 .      \tag{2}
$$
For the norm, $2-\zeta^2-\zeta^{-2}$ has its two conjugate values with sum and product both five, each repeated twice. In particular $\gamma\ne0$ unless both windings vanish. On the four columns involving $K$ the operator $T$ agrees with $\Delta U$. On the quotient (2) gives the remaining determinant factor. Thus
$$
             \det T=\Delta^4\,\operatorname{Nm}(\gamma)\det U .
$$
When $\Delta\ne0$, closure $(1-S)Tz\in L^0$ forces rational $z$. For common nonzero winding, closure forces rational $y$ by the Clifford argument in the [common winding test](circuit-flux.md#2-common-winding-and-a-local-complex-parameter). This proves the finiteness assertion where the table precludes screening.

## 2. The two small coefficients

Work modulo five, so $\mathcal O/5=\mathbb F_5[X]/X^4$. Put
$$
               t_h=rm+2(r-\ell)\rho .
$$
The constant coordinates of $p$ are $(\ell-r,-2\ell-2r)$. They cannot both vanish. Thus $I$ has index prime to five in $\mathcal O$, and $\ker(\phi\bmod5)$ is exactly the span of $UK$ modulo five. In this ring,
$$
 \begin{aligned}
     \phi UJ\rho&=-r^2 X+O(X^2),\\
     \phi UJt_h&=\chi(h)\big(r X^2+\lambda(h)X^3\big).
 \end{aligned}                                                     \tag{3}
$$
Here $O(X^2)$ means membership of the error in $(X^2)$. These are low-degree polynomial identities. In increasing bit-mask order of odd coordinates the three linear forms $r,\ell,\lambda$ are the rows of
$$
 \begin{pmatrix}
  1&0&2&3&2&0&2&1\\
  3&3&0&1&4&1&2&0\\
  1&4&1&0&4&2&3&0
 \end{pmatrix}.
$$
For an explicit way to verify (3), write both $p$ and $v=UJa$ in the $X$-basis above and number the coordinates $0,\ldots,7$. The coefficient of $X^i$ is
$$
             \sum_{j=0}^i(p_j v_{4+i-j}-p_{4+j} v_{i-j}),\qquad 0\le i\le3.
$$
Substitution of $\rho,t_h$ gives (3), checked coefficient by coefficient in the script. In the same coordinates adding $(1-S_-)e_2$ to $h$ changes $\chi$ by $r$ modulo five. On each nonzero induced class with fixed $r,\ell$, exactly one fifth of the $5^6$ residues of $h$ therefore have $\chi=0\bmod5$.

If $\pi(s)=(0,f)^t$ with $f\ne0$ as in [the total flux calculation](total-clutch.md#3-the-obstruction), write
$$
              s=a t_h+b'\rho+c'\delta\bmod5,\qquad
              \delta=(1,2,3,4)^t,\qquad a\ne0 .
$$
Indeed $m,\rho,\delta$ span the kernel of the first row of $\pi$, and only $m$ has nonzero second coordinate under $\pi$ among the three. Moreover $J\delta=K\delta\bmod5$. Consequently, for $5\nmid\chi(h)$ the order of vanishing of $\phi UJs$ in $X$ is **one or two**, according as $b'$ is nonzero or zero.

## 3. Proof of the criterion

For common winding prime to five the [common winding test](circuit-flux.md#2-common-winding-and-a-local-complex-parameter) works for every shear here. For common winding divisible by five take $z=-Jrm/5$. Then $Tz$ is integral and $v=y+rm=0$.

Suppose $\Delta\ne0$ and the exterior has finite order $d$ prime to five for some $c\in E^*\setminus\Lambda$. We have $dv\in\Lambda$ and
$$
                  s=dy\in A,\qquad \pi(s)=(0,f)^t,\quad f\ne0 .
$$
Closure and (2) give
$$
                 X\gamma\,\phi UJs=0\pmod{5\mathcal O}.
$$
If $5\nmid\Delta$, $\gamma$ is a unit modulo five. If also $5\nmid\chi(h)$ this contradicts the order of vanishing just found.

For sufficiency assume $5\mid\Delta$ or $5\mid\chi(h)$. Take $y=-t_h$. In the former case $\gamma$ is in $(X^2)$ modulo five, and in the latter case $\phi UJy$ vanishes modulo five. In either case $\phi TJy=\gamma\phi UJy$ vanishes modulo five. Thus there exists $b_0\in\mathbb Z^4$ with
$$
                 TJy+UK b_0=0\bmod5 .
$$
Set
$$
             z=\frac{Jy}{5}+\frac{K b_0}{5\Delta}.
$$
Now $N_0z=y$ and $Tz$ is integral, even for $\Delta$ a large multiple of five. Hence the return $v=y+rm\in\Lambda$ realizes $P=0$ and $c=rm$. This proves both implications.

## 4. Counting the readings when the windings differ

Fix $[c]=r[m]$ and $\Delta\ne0$. The complete set of readings in $A_{\mathbb R}/\Lambda$ is
$$
     [rm]+\mathcal H,\qquad
     \mathcal H=\{[y]:\gamma D_h y\in I\}.
$$
Here the set ranges over real $y$ satisfying the displayed condition before passing to classes. Necessity follows from (2). Conversely lift $\gamma D_h y$ to an integral even vector. Its difference from $TJy/5$ is in the real span of $UK$. As $\Delta\ne0$, one can adjust the $K$ component of $z$ to realize this lift.

Write $a_h$ for the index of $UK\mathbb Z^4$ in its saturation in $L^0$, computable as the gcd of the four-row minors. Then
$$
        |\mathcal H|=
       \frac{(n_1^2+3n_1 n_2+n_2^2)^2\det U}{e\,a_h},\qquad
       e=\begin{cases}5&5\mid n_1,\ 5\mid n_2,\\1&\text{otherwise.}\end{cases}       \tag{4}
$$
Indeed $N_0\mathbb Z^8=5A^*$, so $D_h(5A^*)=\phi(U\mathbb Z^8)$. Its index in $I$ is $\det U/a_h$ since $U\mathbb Z^8\cap\ker\phi=UK\mathbb Z^4$. Multiplication by $\gamma$ contributes the field norm. This counts the allowed $y$ modulo $5A^*$. To pass to $\Lambda$, divide by five just when $\gamma D_h\rho\in I$. Since $I$ has index prime to five and $\gamma\phi UJ\rho\in I$, we can check divisibility by five in $\mathcal O$. By (3), $\phi UJ\rho$ has order one in $X$. The order of $\gamma$ modulo five is zero for $5\nmid\Delta$, two for $5\mid\Delta$ and $5\nmid n_2$, and at least four otherwise. This gives (4).

**Cost of detecting all these readings.** Suppose $5\nmid\Delta\chi(h)$. There is one probe in $\Gamma$ of norm
$$
                    O\big((|n_1|+|n_2|)\,\|h\|^2\big)
$$
with phase $4/5$ in turns on every reading. Indeed $\gamma\phi UJ\rho$ and $\gamma\phi UJ(rm)$ are linearly independent over $\mathbb F_5$ by (3). Take a functional $l:\mathcal O\to\mathbb Z$ with entries in $\{0,1,2,3,4\}$ giving zero and four respectively modulo five. The functional $l\gamma D_h$ is integral on $5A^*$ and on $\rho$, hence on $\Lambda$. It kills $\mathcal H$ modulo one and has the required phase. Both $\phi$ and $U$ have entries linear in $h$.

For a **constant** nonzero phase this order of growth is sharp. Take
$$
    t_j=5j(1,1,1,0)^t-e_1,\qquad h_j=\beta(t_j),\qquad
    (n_1,n_2)=(n+1,n),\quad j,n\ge1 .
$$
These normals are primitive with $(r,\ell)=(1,0)$ and $t_j^2/2=25j^2-5j+1$. Here $p_1=-1$ in $\mathcal O$, so $I=\mathcal O$. The least singular value of $D_{h_j}$ is bounded below by a positive constant times $j^2$ for large $j$, since $j^{-2}D_{h_j}$ tends to the invertible map for $\beta(5,5,5,0)$ by (1). Similarly the least singular value of multiplication by $\gamma=1+n(2-\zeta^2-\zeta^{-2})$ grows linearly in $n$.

A constant nonzero phase forces the probe to annihilate $\mathcal H$. It is then a nonzero functional integral on $(\gamma D_{h_j})^{-1}\mathcal O$, so it is an integral functional on $\mathcal O$ composed with $\gamma D_{h_j}$. This proves the lower bound $\gg nj^2$ for large $n,j$.

If varying nonzero phases suffice, **one fixed probe** $m/5$ works for every unequal-winding case with $5\nmid\Delta\chi$. Indeed (1) and (4) imply $5\nmid|\mathcal H|$, whereas $m/5$ has a phase of order five on $[rm]$. These cannot cancel. Indeed the subgroup generated by any one such reading already contains $[m]$, by multiplying by $|\mathcal H|$ and taking a further integer multiple. This gives the magnetic inclusion for that reading without a rotation assumption. This statement uses the prescribed total class.

## 5. Consequence on a five-sphere

The [Fermat link theorem](fermat-link.md) holds for every shear here with $5\nmid\chi(h)$ under its other hypotheses. To see this, again suppose $P$ has order $d$ prime to five and let $s=dy$. On a pure loop use a row $(a_1,a_2,a_3,0)$ of pair windings after subtracting the last entry. The all-one row on $dz$ is integral because $s$ is integral. By the [row identity](circuit-flux.md#4-extension-of-the-five-sphere-proof),
$$
             F(S)Udz+(a_3-a_2S^2)Wdz\in L^0,\qquad
             F(Z)=-a_3-a_1Z+(a_2-a_1)Z^2 .
$$
Apply $\phi$ and multiply by five to obtain
$$
 \left(F(\zeta)+(a_3-a_2\zeta^2)(2-\zeta^2-\zeta^{-2})\right)
                   \phi UJs=0\bmod5 .
$$
By §2 the last factor has order at most two in $X$, so the parenthesis has order at least two. The term after $F(\zeta)$ is already divisible by $X^2$. Consequently $F(1)=F'(1)=0$ modulo five, which gives $(a_1,a_2,a_3)\in\langle(1,4,2)\rangle$. Every row is affine and the proof from [the missing labels onward](fermat-link.md#3-separating-the-branch-regions) applies. This avoids any five-adic denominator test for the displacement itself.

The argument leaves the family question open at $\chi=0\bmod5$. The [script](checks/shear_criterion.py) also checks (4) by direct Hermite reduction in 72 cases, including 44 explicit screening constructions. The conclusions concern affine transport. They neither produce a physical endable tube nor decide the interacting spectrum.
