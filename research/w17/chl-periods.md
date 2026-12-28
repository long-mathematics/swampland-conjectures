# Varying the CHL three-form on one spin core

**Relative calculation.** In the classical Page convention a single [spin filling](chl-filling.md) admits a finite family of exterior readings. With the probe dictionary in §3 their differences detect every nonzero K3 discriminant class and every winding nonzero modulo $p$. This conclusion tolerates a common unknown phase per unit winding. It also tolerates a linear winding correction of order dividing $p$. The free heterotic test passes on the entire annihilator. Physical admissibility of the sectors, the quantum probe dictionary and the interacting spectrum in a common vacuum remain open.

## 1. Integral three-forms on the mapping torus

Let $L=H^2(X;\mathbb Z)(-1)$ and $I=L^h$. Write $(\, ,\,)$ for the lattice pairing, so $\int_X b\wedge b'=-(b,b')$ for invariant harmonic representatives. Use [Garbagnati and Sarti, Theorem 4.1](https://arxiv.org/pdf/math/0603742v2#page=8) and the conventions of [the electric calculation, §3](../../papers/w17-chl.tex). For $p=5,7$ respectively we have
$$
 -I=U\oplus U(5)^2,\qquad
 -I=U(7)\oplus\begin{pmatrix}4&1\\1&2\end{pmatrix}.
$$
Here the minus denotes reversal of the pairing. The discriminant group $D=I^\vee/I$ has dimension $d_p=24/(p+1)$ over $\mathbb F_p$. Its pairing with values in $\frac1p\mathbb Z/\mathbb Z$ is perfect.

On $B=B_y$ the following two integral lattices in real cohomology differ.
$$
            H^2(B;\mathbb Z)=I,\qquad
            H^3(B;\mathbb Z)=\widehat{dy}\wedge I^\vee .
 \tag{1}
$$
We identify $I$ with its underlying group here. The mapping torus sequence gives the first equality by restriction to $X$. In degree three the group is the coinvariant quotient $L/(1-h^*)L$, since $H^3(X)=0$. In real cohomology closed forms $\widehat{dy}\wedge b$ for invariant $b$ give every class. Pairing with degree two and using unimodularity of the free Poincaré pairing gives the indicated free lattice. In particular there is **no extra factor $p$** in the allowed three-form shift.

For completeness there is no torsion in this quotient. Put $K=I^\perp\cap L$. Both $I$ and $K$ are primitive. The projection of $L$ onto the rational span of $K$ is $K^\vee$ by unimodularity. The $h^*$ action there consists of $d_p$ rational cyclotomic summands, by its dimension and the absence of invariants. Thus $|\det(1-h^*)|_K=p^{d_p}=[K^\vee:K]$, and $(1-h^*)L=(1-h^*)K^\vee=K$. This also gives the projection description of (1).

## 2. A large gauge transformation at infinity

Take the closed seven-manifold
$$
 Z=(B_y\times D^2_{\rm south})\ \cup\ (W\times S^1_v),
 \qquad y=u,\quad \phi=u+v
$$
using the spin structure of the filling. The southern disk has polar angle $\phi$ and a radial coordinate $\theta$ increasing **toward** its center. In the exterior take the metric circle form $dy-A(\theta)d\phi$ with $A=1$ on the gluing collar and $A=0$ near the south pole. Use the orientation $d\theta\wedge d\phi\wedge dy\wedge{\rm vol}_X$ on the exterior. Rotation of the disk by $-y$ changes its angular coordinate to $v$ and exhibits $Z$ as the smoothed boundary of $W\times D^2$ up to orientation. This rotation depends on $y$ and changes the periodicity in a product frame as in [the spin check](chl-filling.md#2-change-the-filling-slope).

Write $e=\widehat{dy}$, $t=\widehat{d\phi}$, $v_1=\widehat{dv}$. For each $b\in I^\vee$, extend the real representative to a closed form $\widetilde b$ on $W$ as in [§5 of the filling](chl-filling.md#5-classes-at-the-boundary). No integral extension of $b$ itself is used. Define on $Z$
$$
 c_b=\begin{cases}
       (A t-e)\wedge b &\text{on the exterior},\\
       v_1\wedge\widetilde b &\text{on the core},
     \end{cases}
 \qquad
 F_b=dc_b=dA\wedge t\wedge b
 \tag{2}
$$
with $F_b=0$ on the core. All these forms are smooth, $F_b$ is exact and $F_b\wedge F_b=0$. At the south pole $c_b=-e\wedge b$ is an integral large gauge shift by (1). In the exterior gauge with zero vacuum value the potential is $c'_b=A t\wedge b$. A nonzero shift $e\wedge b$ cannot be extended as a closed real three-form across the core, by restriction to a fixed $v$ and the degree-three result of the filling. Consequently exterior gauge equivalence at infinity need not identify the different relative fluxes.

The elementary spin shift poses no cohomological obstruction to an exact four-form here. In [Witten (1.2)](https://arxiv.org/pdf/hep-th/9609122v2) the shift is $\lambda/2$ with $\lambda=p_1/2$. On a closed spin seven-manifold the degree-four Wu class is $w_4$ and pairs trivially with every degree-three class by instability of $\operatorname{Sq}^4$. Thus $w_4=0$, $\lambda\bmod 2=w_4$ and $\lambda$ is twice an integral class. The statement pulls back to open submanifolds of products of $Z$ with parallelizable factors. This checks the ordinary shifted period condition only. A choice of differential refinement and of quantum state is additional information.

## 3. The secondary period

Use dimensionless units in which a period of one is integral. For the two-derivative Page prescription take
$$
         G_{7,b}=-\tfrac12 c_b\wedge F_b,\qquad
         P_b=G_{7,b}+\tfrac12 c_b\wedge F_b=0 .
$$
Here $G_{7,b}$ is the spatial restriction of the dual field strength in compatible units. See [Gabella et al. (3.11)–(3.12)](https://arxiv.org/pdf/1207.3082v2#page=22) for the normalization and [Moore §§4–5](https://arxiv.org/pdf/hep-th/0409158v2#page=7) for the more general quantum problem. The Gauss constraint holds since $F_b^2=0$. Although the global Page form vanishes, the exterior Page form in the zero-vacuum gauge is
$$
 P'_b=G_{7,b}+\tfrac12 c'_b\wedge F_b
     =\tfrac12 dA\wedge t\wedge e\wedge b\wedge b
     =d\left(\tfrac12 A t\wedge e\wedge b\wedge b\right).
$$
The displayed primitive is smooth on the southern disk, fixing the holonomy of a loop at $A=1$ that bounds in the exterior. The $+\phi$ orientation is **opposite** to the boundary orientation of that disk. Its period times the internal $B_y$ is $\tfrac12\int_X b\wedge b=-(b,b)/2$. Equivalently the mixed integral $\int_Z c_b\wedge dc_{b'}$ equals $\int_X b\wedge b'$. This follows directly from $\int dA\wedge t=-1$. Only the fixed exterior profiles enter the mixed integral. It is unchanged by globally defined closed shifts of either potential.

For the electric labels of the heterotic model put
$$
 \Gamma=\{(x,n,k/p):x\in I^\vee,\ n,k\in\mathbb Z\},\qquad
 d(Q)=(x,x)/2+nk/p.
$$
Assume that translation measures $n/p$, that the membrane reading of $b$ is $\int_X x\wedge b$ and that the pure winding unit measures the exterior six-form just computed. This gives the additive character
$$
 \chi_b(Q)=n/p-(x,b)-k(b,b)/2\pmod1 . \tag{3}
$$
Reversing the entire orientation negates the character. These assumptions include the identification of the wrapped five-brane unit, the choice of charge labels at infinity and the absence of an extra nonlinear response of its chiral degrees of freedom. A period calculation alone cannot establish those physical identifications.

There is an independent lattice check on the relative signs and normalization. The transformation
$$
        (x,n,k)\longmapsto
         (x+kb,\ n-p(x,b)-pk(b,b)/2,\ k)
$$
preserves $d$ and the lattice, has inverse labeled by $-b$ and composes by addition of $b$. Indeed $p(x,b)$ is integral and $p(b,b)$ is even since it is integral and $p^2(b,b)$ is even with $p$ odd. Its transformed momentum divided by $p$ is (3). This is a consistency check of the dictionary. An isometry of abstract charge labels need not be a physical symmetry at a fixed modulus.

## 4. Only a few relative phases are needed

Let $b_i$ lift a basis of $D$ and choose indices $i,j$ such that $(b_i,b_j)\ne0\bmod1$. Take $b$ in the finite set
$$
            0,\quad b_1,\ldots,b_{d_p},\quad b_i+b_j .
$$
Indices may coincide. Allow an additional term $k(\delta+\ell(b))$ in (3), with $\delta\in\mathbb R/\mathbb Z$ arbitrary and $\ell$ any additive function on the shifts. For simultaneous invisibility one must have
$$
 0=\chi_{b_i+b_j}-\chi_{b_i}-\chi_{b_j}+\chi_0
     =-k(b_i,b_j)\pmod1 .
$$
Thus $p\mid k$. With $\ell=0$, or more generally if $p\ell(b_i)=0$, the first differences now give $(x,b_i)=0\bmod1$ for all $i$. Hence $x\in I$. In fact the K3 conclusion only needs that no $\ell(b_i)$ has finite order divisible by $p^2$. Indeed the differences force $k\ell(b_i)$ to be $p$-torsion. For nonzero $k$ this forces $\ell(b_i)$ to have finite order, and multiplication by $k$ has already killed its $p$-part under the weaker hypothesis. For $k=0$ the correction vanishes.

This restriction has content. Take $x$ in a nonisotropic discriminant class, $n=0$, $k=p$ and $\delta=0$. The correction $\ell(b)=(x,b)/p$ using the rational pairing on $I^\vee$ makes this site invisible for every $b$. Its $d$ can be made arbitrarily positive without changing the readings by adding a sufficiently large integral multiple of a positive vector in $I$ to the charge $x$, keeping $\ell$ fixed. A residue $pd=2\bmod p$ is possible in the scaled hyperbolic plane and then fails the free test.

For the common offset alone the exact annihilator is
$$
      x\in I,\qquad p\mid k,\qquad n/p+k\delta=0\bmod1 .
$$
It is contained in the integral-$d$ sites regardless of $\delta$. For $\delta=0$ it is precisely $\Gamma^\vee$ and the characters span the full finite dual of $\Gamma/\Gamma^\vee$. For a rational offset with order prime to $p$, invisibility still forces $p\mid n$. In every case with the $p$-torsion bound above, the [free one-string formula](../../papers/w17-chl.tex) gives right excess at most $\max(0,d)$ on every invisible site. Equality can occur. The argument gives no uniform interaction margin.

The mixed difference also works for any quadratic response whose polarization on at least one pair is a nonzero multiple of $1/p$ mod one, provided its values after subtracting the common offset are $p$-torsion for the first-difference test. If the entire quadratic contribution is canceled, taking $x=n=0$, $k=1$, $\delta=\ell=0$ makes winding invisible. In that special case the free test still passes because $x\in I$ and $p\mid n$ suffice. With offset $-2/p$ instead, $x=0$, $n=2$, $k=1$ is invisible and fails. This last comparison explains why control of the quadratic response matters when the offset is unknown.

The [checks](checks/chl_periods.py) test the lattices, exterior orientation, finite kernel and a linear-correction failure mode. Even complete realization of these characters would address only the magnetic side in these vacua. A physical implication for W17 would also require a single-particle bound at the same couplings.
