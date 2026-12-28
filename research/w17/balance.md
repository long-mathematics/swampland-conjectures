# What fixes the phase of a balanced magnetic array?

The [five-charge array](rotating.md) admits regular static deformations that keep **all its individual magnetic charges fixed** and vary its limiting meridian reading in four independent directions. In contrast, equality of the five surface gravities locally selects the symmetric solution at fixed total rod length. So does equality of the horizon areas. Both qualifications matter. This is local uniqueness among nearby Weyl solutions in the indicated branch.

Two more general conclusions follow in the same classical system.

* Given any finite-rank torus of phases, one can choose a fixed list of integral magnetic charges and vary the parameters of a balanced array with those charges to cover the **entire torus**, including the trivial reading. The individual areas may change.
* Equal surface gravity still allows a dense set of phases if one varies the number of rods, the integral charges and the overall length scale. For every fixed nonzero electric charge there is a smooth balanced array with equal surface gravities and a nonintegral reading on that charge.

These results test the force balance and uniform-temperature requirements separately. They do not assert a dynamical path between the equilibria, or that a periodic array counts as a confined monopole in W17.

## 1. Parameters and the two force matrices

Use the four-dimensional reduction in [the order-five calculation](rotating.md#2-six-dimensional-equations), with any finite number $r$ of equal-coupling Maxwell fields. One can orthonormalize a common constant positive gauge metric and retain the transformed lattice. The same proof works in Einstein–Maxwell theory without a scalar, using the unreduced $V,k_1$ as $U,k$ and dropping the $1/\sqrt2$ in $F_4$.

Use period one. Label the $N\ge3$ rods cyclically by $j=0,\ldots,N-1$, with centers $x_j$ initially $(j+1/2)/N$ and half-lengths $\tau u_j$ initially $\tau$. Fix the centroid of the lifts and $\sum u_j=N$. The gap immediately **before** rod $j$ has angular gauge coefficient $a=\epsilon b_j$ with fixed $b_j\in\Lambda$. Its length is
$$
 \ell_j=x_j-x_{j-1}-\tau(u_j+u_{j-1}),\qquad x_{-1}=x_{N-1}-1 .
$$
The magnetic jumps in physical turns are $p_j=b_{j+1}-b_j$ after scaling as in the static construction. Denote the jump of $k$ across rod $j$ by $B_j$. These $N$ numbers add to zero. Once they vanish, the common gap constant can be set to zero. Normalize $k$ to be zero on one specified gap also before imposing balance.

For neutral data $\epsilon=0$ the force map $\mathcal B=-B/(4\tau^2)$ extends smoothly to $\tau=0$ for separated centers. Indeed the interaction with a rod of half-length $\tau v$ at positive distance $d$ to the right of a rod of half-length $\tau u$ is the [vacuum jump](periodic.md#5-simultaneous-balance-and-phase-prescription)
$$
 \log \frac{d^2-\tau^2(u+v)^2}{d^2-\tau^2(u-v)^2}
 =-4\tau^2 uv/d^2+O(\tau^4/d^4).
$$
The left sign is reversed. The expansion and parameter derivatives converge after summing periodic images. Thus at zero size
$$
 \mathcal B_j=u_j\sum_{i\ne j}u_i P(x_i-x_j),\qquad
 P(x)=\sum_{n\in\mathbb Z}\frac{\operatorname{sgn}(x+n)}{(x+n)^2}.
$$
Here the limiting map is used only at neutral data. No regularity uniform in $\tau$ of the *magnetically deformed* family at rod collapse will be needed.

At equal spacing and unit $u_j$, the force vanishes by antisymmetry, also at every positive admissible neutral size. Its limiting derivatives on sum-zero variations are
$$
 (D_x\mathcal B\,v)_j=\sum_{\ell=1}^{N-1}P'(\ell/N)(v_{j+\ell}-v_j),\qquad
 (D_u\mathcal B\,w)_j=\sum_{\ell=1}^{N-1}P(\ell/N)w_{j+\ell}.             \tag{1}
$$
The first is positive definite since $P'(x)=-2\sum |x+n|^{-3}<0$. For the second, at frequency $\theta=2\pi k/N$ the eigenvalue is
$$
 \sum_{\ell=1}^{N-1}P(\ell/N)e^{i\ell\theta}
 =2iN^2\sum_{d\ge1}\frac{\sin(d\theta)}{d^2}
 =2iN^2\int_0^1\frac{-\log t\,\sin\theta}{1-2t\cos\theta+t^2}\,dt .
$$
The omitted multiples of $N$ have zero sine. The integral follows from $\int_0^1(-\log t)t^{d-1}dt=d^{-2}$ by absolute summability after integration. Hence **the size derivative is invertible for odd $N$** on this subspace. For even $N$ it has exactly one extra zero mode, the alternating vector.

## 2. Varying the phase at fixed charges

At fixed small $\tau>0$ the ratio $A=a_\infty/\epsilon$ is smooth down to zero magnetic data by the elliptic argument. Its value at $\epsilon=0$ is the vector of gap averages
$$
 A=\frac{\sum_j b_j\ell_j}{1-2N\tau}.
$$
This follows componentwise by linearizing the [Wronskian identity](periodic.md#1-equations-and-boundary-conditions). It needs no balance assumption. Thus at $\epsilon=0$ and in the subsequent limit $\tau\to0$, its derivative has zero size block and position block
$$
 v\ \longmapsto\ \sum_j b_j(v_j-v_{j-1}).                            \tag{2}
$$
Cyclic differences map the sum-zero subspace onto itself. If the $b_j$ affinely span the charge space, (2) is onto.

For odd $N$ and affinely spanning $b_j$, equations (1) and (2) give a surjective derivative of $(\mathcal B,A)$, using the size derivative for the forces. Fix any invertible minor, first take sufficiently small **positive** $\tau$ in the neutral maps, and then apply the implicit function theorem at that fixed $\tau$. It gives, for every sufficiently small $\epsilon$, balanced solutions for every real target in a fixed open neighborhood of $\bar b=N^{-1}\sum b_j$. A parameter point inside the neighborhood can be chosen smoothly as a function of the target and $\epsilon$. The normalization of the magnetic lattice fixes the overall length for a given $\epsilon$. That length is unchanged throughout each such family. For $N=5$ and the data in the [rotating array](rotating.md), $\bar b=m$ and the four successive differences are a basis. There is a local diffeomorphism. In particular arbitrarily small symmetry-breaking deformations change the phase even though the equilibrium equations and all five integer charges persist.
To see the global consequence, choose an odd $N\ge\max(3,r+1)$ with an affinely spanning list of lattice points. The preceding neighborhood contains a Euclidean ball of radius $\delta>0$ in the real covering space. Keep the same unscaled solutions but increase the length normalization by an integer factor $M$. The new list of magnetic charges is $M p_j$ and the physical readings include the ball of radius $M\delta$ centered at $M\bar b$. Once this radius exceeds the covering radius of $\Lambda$, its image in the torus is the whole torus. One can use $M=1\bmod 5$ for the five-charge example, keeping the symmetric reading unchanged modulo $\Lambda$. This enlargement is unnecessary for the local result about the original primitive charges.

## 3. Fixing temperatures or areas

Let $T_j$ denote the surface gravity in the common Killing normalization, with the conventional temperature factor $1/(2\pi)$ omitted. In the vacuum family write $W_j$ for the potential from the other rods, including the regular image and normalization terms, near rod $j$. Denote the value of $k$ on its left gap by $k_j^-$. For the isolated self potential the surface gravity is $1/(4\tau u_j)$. The self coefficients on the interior of the rod have $H_{\rm self}=\log r+O(1)$ and $k_{\rm self}=\log r+O(1)$ with $r$ here denoting the Weyl radius. The cross term of the $k$ equation adds $2[W_j(z)-W_j(x_j-\tau u_j)]$ along the rod starting at its left endpoint. The regular term has no tangential derivative there. Thus
$$
 T_j=\frac{\exp[2W_j(x_j-\tau u_j)-k_j^-]}{4\tau u_j}.                \tag{3}
$$
The image expansion gives $W_j=O(\tau)$ with first parameter derivatives on separated configurations. For this estimate the normalization constant can be compared at fixed positive Weyl radius using the mean log and the convergent nonzero Fourier modes of the rods. Also $k_j^-=O(\tau^2)$ with derivatives by the jump formula. Therefore the neutral map $\log(4\tau T_j)$ tends with derivatives in $x,u$ to $-\log u_j$.

At positive rod size the surface gravities, including their magnetic deformations, are smooth functions of the data. They can be read on rod interiors by $T_j=\lim_{r\to0} e^{2U-k}/r$. The spectator multiplier cancels from this formula. The area density per coordinate spectator area is
$$
 \mathcal A_j= 4\pi\tau u_j/T_j ,
$$
since the factors of $e^\phi$ cancel between the horizon sphere and the two spectators and the sphere measure is $T_j^{-1}\,dz\,d\varphi$. In four dimensions this is simply the area. The neutral normalized map $\log(\mathcal A_j/(16\pi\tau^2))$ thus tends to $2\log u_j$.

Take differences from the mean of the $N$ normalized log temperatures, or instead of the $N$ normalized log areas. Their limiting position derivative is zero and their size derivative is respectively $-I$ or $2I$ on the sum-zero space. The joint derivative with the forces is now invertible by the **position** block of (1), for **every** $N\ge3$. First fix a small positive neutral size, then turn on small magnetic data. There is a unique nearby balanced array with equal temperatures for any given list of jumps and fixed centroid and total rod length. The same holds, separately, for equal areas. The additive angular gauge is fixed as before. These two parameter choices can differ. For the order-five solution translation gives both equalities, so each requirement alone locally recovers that solution and hence its prescribed phase. If all individual areas are prescribed instead, the extra size equation can also be used by freeing $\sum u_j$ near $N$. The limiting size derivative for the $N$ individual log areas is $2I$ on the full space, and the same proof applies.

Equality of surface gravities permits a single period for the local Euclidean time circles on every rod. This is a geometric regularity condition. It does not prove that a quantum thermal ensemble exists, let alone that such a configuration is stable.

## 4. Readings under the uniform-temperature condition

With arbitrary integral gap values the equal-temperature solution in §3 has
$$
 \lim_{\epsilon\to0} A=\bar b
$$
at fixed sufficiently small $\tau$, since the neutral solution has equal gaps. For example choose $b_0=\lambda\in\Lambda$ and the others zero. The two nonzero jumps are opposite and the limiting reading is $\lambda/N$. Given any nonzero $q\in\Gamma$, choose $\lambda$ with $q\cdot\lambda\ne0$ and $N>|q\cdot\lambda|$ with $N\ge3$. At sufficiently small positive $\epsilon$ the actual reading is nonintegral on $q$. As $N,\lambda$ vary the limits are dense in the torus. This proves the density statement about actual readings, without asserting equality to a rational limit.

One could obtain a formal common annihilator of zero by counting **all** these equilibrium phases. Such a result would also hold in theories without any known electrical failure. The inference requires a physical principle counting these arrays as endable tubes and assigning a charge to their ends. The continuous family in §2 makes that requirement especially significant.

## Checks

The [balance calculation](checks/balance.py) tests the two derivative formulas by independent image sums and polylogarithms for $3\le N\le21$, including the extra even zero mode. It checks the determinants of the three five-rod blocks exactly. The analytic proof uses the sign of the integral for all $N$. It does not exchange the small-charge and small-size limits.
