# A singlet test for the five cuts

**Affine audit.** In the translated [27-coordinate model](circle-frame.md#2-the-27-coordinate-check) the extra singlet distinguishes two D4 representatives with the same relative RR class. The representative $\chi=dy^{23}+dy^{24}+dy^{34}$ gives a pure four-vector reading modulo periods in all 120 raw orders. The coordinate brane $\chi_0=-dy^{13}$ leaves a nonintegral singlet in every order. For either representative an arbitrary seed translation with zero **summed NS displacement** leaves the first 26 coordinates unchanged in the forward order. A nonzero summed displacement can still screen the product.

Use $G_5$, $e,f$, $D_h$, $S$ and $\iota$ from the circle calculation. Take $g$ with linear part $G_5$ and translation $(e,0,0)/5$. Put $h=f\wedge q$ for an even four-torus form $q$. Set $H_j=g^jD_hg^{-j}$ as affine maps, $0\le j<5$, and $q_j=S^j q$. Write $(a,b)$ for the four-torus Mukai pairing. The linear part of $H_j$ is $D_{f\wedge q_j}$ and its translation is
$$
         -\frac j5\left(0,q_j,\tfrac12(q_j,q_j)\right).
$$
Indeed $G_5$ fixes $(e,0,0)$, $c(e)(f\wedge q_j)=q_j$ and $B(q_j,f\wedge q_i)=(q_j,q_i)$.

## 1. The forward product

In every order the linear part cancels. The product $H_0H_1H_2H_3H_4$ on columns, with the rightmost factor applied first, has translation
$$
 \left(0,Zq,
      -\tfrac15\sum_{j=0}^4j\left(\tfrac12(q_j,q_j)+
                                      \sum_{i<j}(q_i,q_j)\right)\right)
              =\big(0,Zq,(Zq,Zq)\big).                              \tag{1}
$$
To see this, $\sum_j q_j=0$ and $\sum_j j q_j=-5Zq$. Write $a_i=(q,S^i q)$. Then $a_0+2a_1+2a_2=0$ and the singlet on the left is $-(4a_1+6a_2)/5$. On the other hand the adjoint of $S$ is $S^{-1}$ and
$$
 Z^\dagger Z=(2-S-S^{-1})^{-1}=(3+S+S^{-1})/5
$$
by the cyclotomic identity. This proves the formula, also for non-null charges. The value modulo one can change on adding $(1-S)u$ to $q$, because the cross term $2(Zq,u)$ need not be integral.

The two decomposable D4 charges have $Zq=c(x)\theta-r_0$ with integral $r_0$. It is the form from [the jump equality](circle-frame.md#3-a-primitive-jump) for $\chi$, and $dy^{14}$ for $\chi_0$. Thus their first 26 coordinates both agree with $\iota(x)$ modulo periods. Their singlets are as follows.

| $q$ | $(a_0,a_1,a_2)$ | Forward singlet | Singlet numerators modulo five over all orders |
|---|---|---|---|
| $\chi$ | $(0,-5,5)$ | $-2$ | 0 in all 120 orders |
| $\chi_0$ | $(0,-1,1)$ | $-2/5$ | 1, 2, 3 and 4 each in 30 orders |

For the first row every interchange changes the answer by an integer because each pair product is divisible by five. The [checks](checks/circle_product.py) multiply the 28-by-28 homogeneous affine matrices in all orders and compare to the sum over preceding factors, also for the second row. These are algebraic permutations. They do not imply that a braid can change a physical reading.

## 2. A continuous translation at the seed

Give the seed an arbitrary extra translation $(z,u,s)$ after its linear action. Write $R_5$ for the NS rotation on the five-torus and let $Y=\sum_{j=0}^4 R_5^j z$. In the forward product the change in the first 26 coordinates is the projection of
$$
                 \iota(Y)+(0,c(Y)(f\wedge Zq),0).                    \tag{2}
$$
The rotated translations sum there to the projection of $\iota(Y)$ since $S$ has zero norm sum. The additional cross term is
$$
              \sum_{i<j}c(R_5^j z)(f\wedge q_i).
$$
For $z=Y/5$ use the weighted sum in §1. For $z=(1-R_5)v$ sum first on $j>i$. The resulting $\sum_i c(R_5^{i+1}v-v)(f\wedge q_i)$ vanishes by Clifford covariance and the zero norm sums. These subspaces span the real NS space, proving (2).

In particular translations confined to RR and singlet coordinates cannot hide the four-vector reading. A translation $-e/5$ in the NS part with no other component **can** hide it. In that case the seed followed in composition by $g$ fixes the origin, and the linear fifth power is the identity. This translation is one full displacement between neighboring images on the covering circle. Whether it can decorate a brane localized at a single fiber without adding another source is a question about the defect theory. In the [localized magnetic model](circle-link.md) the joint flux is fixed by conservation and the meridian away from the source bounds a disk. A flat shift of that disk cannot implement this alternative.

The singlet calculation should not be interpreted as a complete prediction for physical holonomies of the dual two-form. Such a prediction would require the bulk and worldvolume topological couplings and the correct global lift of the seed.
