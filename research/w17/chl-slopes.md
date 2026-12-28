# Odd slopes and the two different CHL cores

**Classical conclusion.** For either prime $p=5,7$ the [separate ends](chl-pair.md) admit a variant for every positive odd integer $J$. The original case is $J=p$. In the charge convention of [the period test](chl-periods.md), the meridian at slope $J$ has reading
$$
   \chi_{J,b}(x,n,k)=
      \frac{n-p(x,b)-pk(b,b)/2}{J}+k\delta_J\pmod1,\qquad b\in I^\vee .
 \tag{1}
$$
Here $\delta_J=0$ for $p\mid J$. For $p\nmid J$ the [separate filling of the free link](chl-free.md) allows a common classical correction in $\frac18\mathbb Z/\mathbb Z$ when imposing the elementary spin flux shift. All metrics and fields are smooth in the full dimension. The vacuum scales can be chosen uniformly for a prescribed **finite** set of slopes and shifts. We do not assume a microscopic sector at unbounded slope in a fixed compactification.

## 1. The angle map

On the cover write $\alpha,\beta$ for two polar angles of period $2\pi$, with $\alpha$ collapsing at the north and $\beta$ at the south. Use the action
$$
             (h,e^{2\pi i/p},e^{-2\pi iJ/p})
$$
on $X$ and the two complex planes. Put
$$
           y=p\alpha,\qquad \phi=J\alpha+\beta .
 \tag{2}
$$
On a torus with neither polar coordinate zero these are exactly the exterior identifications $B_y\times S^1_\phi$. Indeed adding $2\pi$ to $\alpha$ adds $2\pi p$ to $y$ and $2\pi J$ to $\phi$, the deck generator advances $y$ by $2\pi$ and acts by $h$, and the $\beta$ circle advances $\phi$ by $2\pi$. The exterior unit KK connection at the north is replaced by
$$
          dy-(p/J)d\phi=-(p/J)d\beta .
$$
Translation by $2\pi p/J$ is $1/J$ of the full circle. The spin sign on a full covering $y$ circle at fixed $\phi$ is $(-1)^{1+J}$ in the polar frame, from winding once in the first plane and $-J$ times in the second. For odd $J$ it is periodic. The order-$p$ lift of the diagonal action exists since $p$ is odd. Relative to the order-$p$ lift on K3 the sign for one quotient turn is also positive by taking the $p$th power. The $\phi$ sign is bounding. Even $J$ fails this spin test for these two polar disks and the prescribed periodic compactification.

There are two cases. If $p\mid J$, the $\beta$ coordinate is fixed by the group and the north core involves the [K3 disk filling](chl-filling.md). If $p\nmid J$, the group acts freely on the three-sphere in the two planes. The entire middle then has a smooth covering description including the north axis. Only the separated endpoints require replacements. These cases have different evolution estimates.

## 2. The relative phase on the exterior

Write $t=\widehat{d\phi}$ and $e=\widehat{dy}$. Take the dimensionless potential
$$
        c_b=((p/J)A_C t-e)\wedge b,\qquad
        F_b=(p/J)dA_C\wedge t\wedge b .
$$
The large gauge value at infinity is $-e\wedge b$ as before. The north value is $(p/J)\widehat{d\beta}\wedge b$ and the membrane period is $-(p/J)(x,b)$. The exterior primitive of $-c_b\wedge F_b/2$ is $(p/(2J))A_C t\wedge e\wedge b\wedge b$. Thus the winding contribution of this term is $-p(b,b)/(2J)$. Together with the KK term $n/J$ and a possible common dual period this gives (1). The same probe assumptions as in [the original case](chl-periods.md#3-the-secondary-period) apply.

**The finite test.** Let $b_i$ be an integral basis of $I^\vee$ in the dual coordinates of the displayed Gram matrices in [the lattice calculation](chl-periods.md#1-integral-three-forms-on-the-mapping-torus). Use $0$, the $b_i$, and $b_i+b_j$ for a pair from $U(p)$ with $p(b_i,b_j)=-1$. Simultaneous invisibility implies
$$
      J\mid k,\qquad p x\in J I,\qquad J\mid n .
 \tag{3}
$$
In fact the mixed difference gives $k/J=0\bmod1$. The first differences use $p(b,b)/2\in\mathbb Z$ and give $p(x,b_i)\in J\mathbb Z$. The $b=0$ relation separates $n/J$ and $k\delta_J$ because their orders divide coprime $J$ and $8$. The exact kernel is (3) with the further condition $k\delta_J=0\bmod1$.

If $p\mid J$ the kernel is exactly $(J/p)\Gamma^\vee$, where $\Gamma^\vee$ requires $x\in I$ and $p\mid n,k$. If $p\nmid J$ it is contained in $J\Gamma$, with equality when $\delta_J=0$. Indeed $px=Jv$ for $v\in I$ implies $x/J=v/p$, and pairing with $I$ shows that $x/J$ is integral on $I$ since $x\in I^\vee$ and $J$ is coprime to $p$. The converse follows by $p I^\vee\subset I$.

There is a real distinction here. For **any finite** choice of slopes coprime to $p$ with eighth-integral offsets, there are still failing free-string sites invisible to every listed reading even if all $b$ are used. Let $M$ be their least common multiple. Take $x=0$, $n=M$, $k=8M t_0$ with a positive integer $t_0$ chosen so $8M^2t_0=2\bmod p$. Then all phases vanish but $pd=2\bmod p$ with $d>0$. Conversely an unbounded set of such slopes would have trivial common kernel, by (3) on a fixed charge. An arbitrary collection of finite-scale constructions in different vacua cannot be used to infer this last property for one quantum theory.

## 3. Construction when the prime divides the slope

Put $j=J/p$ odd, $u=p\alpha=y$ and $v=\beta$. Then $\phi=ju+v$. Use the [equivariant six-dimensional filling](chl-end.md#1-an-equivariant-version-of-the-six-dimensional-filling) with outer slope $aj$ in place of $a$, choosing $0<a<1/J$. Use the same polar coordinate $q$ on the added disk. Deform by the generator $K-j\partial_v$ and an auxiliary circle of length $2\pi p Y$. The metric is
$$
 g_W+dq^2+q^2dv^2-\frac{(\kappa-jq^2dv)^2}{Y^2+|K|^2+j^2q^2}.
$$
In the [submersion computation](chl-end.md#2-circle-deformation-of-the-end) the denominator becomes $D=Y^2+|K|^2+j^2q^2$, and the squared horizontal derivative norm on the radial region is
$$
     4\big[(f')^2(1-f^2/D)+j^2(1-j^2q^2/D)\big]\ge4(aj)^2 .
$$
All other positivity arguments are unchanged. In $(y,\phi)$ coordinates the angular block is
$$
   \frac{f^2q^2}{f^2+j^2q^2}d\phi^2+
   Y^2\frac{f^2+j^2q^2}{Y^2+f^2+j^2q^2}
           \left(dy-\frac{j q^2}{f^2+j^2q^2}d\phi\right)^2 .
$$
At $f=aj R$ this has the identical three-dimensional base profile $F=a\sin\theta\cos\theta/\sqrt\Lambda$ of [the pair](chl-pair.md), with circle coefficient $\mu^2=Y^2 j^2\rho^2\Lambda/(Y^2+j^2\rho^2\Lambda)$.

For clarity, the extension of the pair proof requires only the following substitutions. On the exterior use KK profile $A_C/j$ and transition to $(\cos^2\theta/\Lambda)/j$. Replace $u_{\rm conf}^4\Lambda$ by $j^2u_{\rm conf}^4\Lambda$ in the interpolation for $\mu^2$, where $u_{\rm conf}$ denotes the conformal factor. On the collar replace every $f^2+q^2$ in (2) of that proof by $f^2+j^2q^2$ and the coefficient $1-\chi f^2/(f^2+q^2)$ by $(1-\chi f^2/(f^2+j^2q^2))/j$. The limiting metric on that collar is then
$$
      d\tau^2+g_X+dR^2+f^2(du+dv/j)^2+Y^2dv^2/j^2 .
$$
Again the scalar difference from the linear profile has leading term $-2f''/f$. The two-jet error is bounded as in [the uniform seam estimate](chl-pair.md#2-a-uniform-seam-along-the-full-tube) with constants depending on $j$. In the interior use the new deformed metric with $(1-\dot\lambda^2)d\tau^2$ added as before. Its limiting twist is by the flow of $K$ for time $v/j$ and the remaining circle radius is $Y/j$. This is locally a product, as required for the inner positive margin.

The extension (5) of [the separate cap](chl-end.md) uses the angular cutoff, denoted here by $A_{\rm end}$, in
$$
       c_b=\frac{A_{\rm end}}{j}\widehat{dv}\wedge\widetilde b
                                 +(A_{\rm end}-1)\alpha_b .
$$
The same calculation gives $G_{7,b}=-c_b\wedge dc_b/2$ with global Page form zero. The topology and cohomological spin shift are unchanged. The end matching, constant overall rescaling, trace-free extrinsic curvature and mass calculation of the pair now apply with these substitutions. The strict margins can be chosen uniformly for a finite set by taking the largest necessary $Y$, then the needed fixed end scales and finally a common overall scale. At infinity the angular construction affects only decaying fields, so this does give a common vacuum metric.

The [checks](checks/chl_slopes.py) test the covering map, the weighted deformation, both kernel cases and explicit invisible failures. The argument at a prime multiple does not give a locally flat interior. For the case coprime to the prime see [the free link](chl-free.md).
