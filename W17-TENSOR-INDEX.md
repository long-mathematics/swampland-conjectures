# W17 · Evaluating the mixed tensor phase by a half index

27 December 2026 · [Link and detection theorem](W17-TENSOR-LINK.md) · [Transport](W17-TRANSPORT.md) · [Audit](W17-TRANSFER-AUDIT.md)

**Result.** The spin quadratic refinement of Hsieh, Tachikawa and Yonekura (HTY), evaluated by the invariant Dirac index on the rotation filling, gives **phase one** at zero effective background. The fixed contribution vanishes already as a density for a natural lift of the shifted vacuum. A unit added three-primary source gives a primitive cube root on the same probe. We compute both cases and check the dependence on the auxiliary bundle.

This evaluates a specific prescription. The extra input is to use the invariant-index extension for the tensor, matching the ordinary bulk density in the shifted variables, with no further field or invertible theory at the fixed set. In particular this calculation cannot rule out an additional mixed phase carried by the actual intersection with the seven-plane.

## 1. Which class enters the index?

Use [HTY (4.18)–(4.24), (6.61)–(6.64), (7.5)](https://arxiv.org/pdf/2003.11550). Denote by $S$ the **unshifted** degree-four class obtained from the auxiliary $E_7$ connection. In the sign convention for the quadratic refinement $Q$ its eight-form is

$$
 \tfrac12 S^2-\tfrac14 p_1(T)S+28\widehat A_8(T)
    =\tfrac12 G^2+\text{pure gravitational terms},\qquad
 G=S-p_1(T)/4 .
 \tag{1}
$$

The chiral tensor in the convention of their (7.5) has anomaly $-Q$. We give phases for $Q$ and choose the sign of the normal factor below. Reversing the convention conjugates the phases. Their smooth M5 application in §7 takes trivial normal bundle. Here the index models **only the intrinsic self-dual field**, with the effective background after normal-bundle reduction supplied separately as in [Monnier (2.10)–(2.12)](https://arxiv.org/pdf/1310.2250). We do not replace $p_1(T)$ in (1) by the ambient Pontryagin class. All shift comparisons below are at the prime three.

The mixed test in [the link note, §2](W17-TENSOR-LINK.md) is the response to an integral change $c$ in the effective background in the presence of rotation, with pure phases removed. The smooth mixed bordism group for an independent rotation bundle and degree-four change is $\mathbb Z/3$ at three. To evaluate a candidate extension use the quotient disk

$$
 \mathcal W=[D(E_d)/\mu_3],\quad
 Z=S^2\times S^4,\quad c_1(E_d)=d u,\quad
 \int_{S^2}u=\int_{S^4}c=1 .
$$

Here $d=2$ suffices. More generally take $d$ even and prime to three. The fibre weight is $-1$. The extra normal data are the dual line with the opposite weight and three trivial real directions. The free boundary is a lens three-manifold times $S^4$. Let $y$ be the weight-one integral class on $B\mu_3$. Over the fixed set the tangent rotation plane has equivariant Chern class $du-y$. Its spin root has class

$$
 \lambda=(d/2)u+y,\qquad 2\lambda=du-y,\qquad
 p_1(T\mathcal W)/4=\lambda^2=y^2+d\,u y .
 \tag{2}
$$

Indeed $p_1(TZ)=0$ and the disk equivariantly retracts to $Z$ with its stabilizer. The spin lift has order three. The spin root of the tangent rotation has weight **one**, since $2=-1$ modulo three. The test for the shifted vacuum must therefore use $S=\lambda^2$ and $S=\lambda^2+c$. Taking a trivial auxiliary bundle for the vacuum would be a different comparison.

## 2. A lift that cancels the fixed contribution pointwise

Use the subgroup with Lie algebra $\mathfrak{su}(2)\oplus\mathfrak{so}(12)$ in $E_7$. Under its covering groups

$$
 \mathbf{56}=(\mathbf 2,\mathbf{12})\oplus(\mathbf1,\mathbf{32}),\qquad
 S=c+\tfrac12\sum_{j=1}^6 z_j^2 ,
 \tag{3}
$$

where the real vector has complex weights $\pm z_j$ and $c$ is the basic class of the $SU(2)$ probe in HTY conventions. This follows either from the two index-one embeddings or by taking degree four of the character. The doublet has $\mathrm{ch}_2=c$. The vector contributes $\sum z_j^2$ and the chiral spinor contributes $4\sum z_j^2$. Thus $\mathrm{ch}_2(\mathbf{56})=12c+6\sum z_j^2=12S$ as required. The probe switches the instanton number on $S^4$ from zero to one. The spinor term in the **difference** of indices drops out. The $E_7$ here is an auxiliary construction of a quadratic refinement and has no identification with either physical wall gauge group.

Choose $z_1=z_2=\lambda$ and $z_3=\cdots=z_6=0$. The vector bundle is spin, including equivariantly, and (3) realizes exactly (2). In the Atiyah–Patodi–Singer (APS) formula project onto invariant fields by averaging the three group elements. Use the half index as in (1). The eight-dimensional chiral spinors have a real structure and the $\mathbf{56}$ is pseudoreal. The APS problem including the invariant subspace is quaternionic, so the half index is integral. For the fixed-set version see [Goette, Theorems 2.2 and 2.7](https://home.mathematik.uni-freiburg.de/goette/preprints/specinv.pdf). The kernel term is included in the reduced boundary invariant.

The identity element produces the ordinary bulk term with quotient volume. We compare the fixed remainder **after that term is matched**, including connection transgressions. At a nonidentity element write $\zeta=\exp(\pm 2\pi i/3)$ for the spin-root character, $w=(d/2)u$. In the variation by $c$ the only available degree-four factor is the probe class. The spin Dirac fixed normal factor is the reciprocal of the spinor difference. The resulting fixed integral is

$$
 \int_Z c\,
 \frac{8+2(\zeta e^w+\zeta^{-1}e^{-w})}
      {\zeta e^w-\zeta^{-1}e^{-w}} .
 \tag{4}
$$

There is no two-form in $\widehat A(TZ)$ and no independent normal rotation on the probe doublet. Only the term linear in $w$ contributes. At zero the numerator and denominator have values $6,D$ and derivatives $2D,-1$, respectively, where $D=\zeta-\zeta^{-1}$ and $D^2=-3$. The derivative of the ratio is

$$
 2+6/D^2=0 .
$$

Thus each nonidentity sector gives zero separately. In particular the order-three phase of the residual mixed tensor response is one. This computation does not divide an ordinary integer index by three without the two fixed contributions.

## 3. Varying the lift and the physical class

Use six vector planes $z_j=v_j u+q_j y$ with $v_j$ integers of even total sum and $q_j=0,1,-1$. The order-three spin lift exists for every such rotation, since the double cover has kernel of order two. Put

$$
 t=\#\{j:q_j\ne0\},\qquad T=\sum_j q_jv_j,\qquad
 S-c-\lambda^2=(t/2-1)y^2+(T-d)u y .
 \tag{5}
$$

Fractions in torsion coefficients use inversion modulo three. At either nonidentity element the numerator replacing the one in (4) is $12-3t+TDu$. The denominator is $D-(d/2)u$. The coefficient of $u$ is

$$
 T-\frac{(12-3t)d}{6}=T-2d+td/2 .
$$

Multiplying the two equal contributions by the averaging and half-index factor $1/6$, the logarithm of the residual phase in turns is

$$
 \boxed{\quad \Delta Q_{\mathrm{fix}}=
       \frac{(T-d)+d(t/2-1)}3\pmod1 .\quad}
 \tag{6}
$$

Here $d$ is even, so the ordinary numerator is integral. The result factors through the two coefficients in (5). If $G-c=x y^2+b u y$, the answer is $(b+dx)/3$ modulo one. This also follows by the ordinary differential product on the free boundary, with orientation fixed by (4). A flat representative for $x y^2+b u y$ is the product of the covering character in $H^1(-;\mathbb R/\mathbb Z)$ with $x y+b u$. On the boundary $du-y=0$ by the nonvanishing tautological vector, and the character has fibre period $\pm1/3$. This independently checks the relative sign of the two terms. The mixed continuation $b$ matters. The point residue alone does not specify the extension on a twisted test.

Examples for $d=2$ are as follows.

| $t$ | $T$ | $(x,b)$ modulo three | $\Delta Q_{\mathrm{fix}}$ modulo one |
|---:|---:|---|---:|
| 2 | 2 | $(0,0)$ | $0$ |
| 5 | 2 | $(0,0)$ | $0$ |
| 1 | 2 | $(1,0)$ | $2/3$ |
| 0 | 0 | $(2,1)$ | $2/3$ |

The second lift has different stabilizer trace and the same phase as the first. The last lift is the unshifted zero test. Its nontrivial result would be spurious if used for $G=0$.

**Why the fixed phase is independent of more general auxiliary presentations in this test.** Suppose two equivariant auxiliary bundles realize the same integral class on the entire filling, for each value of the probe. Their degree-four differential characters differ by a global invariant three-form modulo integral periods, by the ordinary differential-character exact sequence on this finite quotient. Equivalently use an equivariant integral coboundary for the characteristic classes, the de Rham complex of invariant forms for real coefficients and $H^3(\mathcal W;\mathbb R)=0$. Match their differential fields with the three-form correction in HTY (4.24). On the free boundary the same smooth $Q$ results. The change of the identity contribution is exactly the boundary transgression of (1) by Stokes on the quotient, so cancels the three-form correction. The even indices now imply that the remaining fixed terms agree modulo one. This is an argument on this filling with free boundary and matched differential data. The classification of $E_7$ bundles by degree four on a smooth low-dimensional space should not be applied directly to the Borel space of an orbifold.

## 4. Implications for the intrinsic obstruction

In the invariant-index prescription the mixed phase for zero effective background is trivial. Its added intrinsic coefficient in the [link criterion (4)](W17-TENSOR-LINK.md) is $k=0$. An independently added flat linear shift $k y^2$ with the pure continuation would instead change (6) by $dk/3$, detected because $d=2$. Under minimal background transport, an identified endpoint line and this prescription the entire three-primary source on the wrapped torus vanishes, since the three point restrictions jointly detect it. The conclusion holds for either charge orientation.

There are two logically separate issues. The computation tests the invariant extension of a single smooth tensor. A microscopic defect could include a separate anomalous sector, or modify the descent of the background or the tensor state. Such a contribution need not be the invariant projection of the auxiliary Dirac system. In particular the calculation does not infer the absence of additional fields from the auxiliary character identity. Conversely the test of an alternative microscopic extension is now quantitative. It must explain a difference from the half-index phase on the free-boundary comparison, or explain why this rotation probe is inadmissible. No perturbative wall tensor polynomial alone measures that difference.

AI-generated research note. Internal checks only.
