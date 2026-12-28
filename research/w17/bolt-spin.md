# Dividing the spin class across the lens fillings

**An integral improvement to the earlier flux test.** For the specific recursive seven-dimensional lens boundaries in [the free-link construction](chl-free.md#3-spin-fillings-of-the-seven-dimensional-lenses), the spin eight-manifolds can be glued so that $\lambda_{\rm grav}=p_1/2$ is twice an integral class. This includes the intermediate boundary components of even order. Hence the elementary shift of [Witten (1.2)](https://arxiv.org/pdf/hep-th/9609122v2) allows zero added curvature on the replacements. The eighth-integral correction in [the general sufficient construction](chl-free.md#4-the-spin-shift-can-be-handled-locally) can be taken zero here.

## 1. Each free piece

Use a piece of the form $(S^7\times D^2)/S^1$ with weights
$$
                  (1,1,r,s,-m),\qquad 2\le m\le7
$$
as in the recursive construction. Excise the small neighborhoods of any nonfree orbits. If $z$ is the first Chern class of the resulting principal circle bundle, the tangent bundle stabilized by two real lines is the sum of the realifications of the five weight lines. Indeed the two lines undo passing to the sphere and removing the vertical circle direction. On the free piece the even weight sum gives the spin structure induced by a lift of the circle representation. Thus
$$
         \lambda_{\rm grav}=\frac{2+r^2+s^2+m^2}{2}z^2 .
$$
This formula holds even in the presence of torsion. Compute first on $BS^1$ where $H^4$ has no torsion and $2\lambda_{\rm grav}=p_1$, then pull back the spin representation. There are precisely four odd weights. For odd $m$, just one of $r,s$ is odd. For even $m$ both are odd. Therefore
$$
                     D_m=(2+r^2+s^2+m^2)/4
$$
is integral. Take $D_m z^2$ as the candidate half of $\lambda_{\rm grav}$.

## 2. What matches on an even-order interface

At a child of order $n=|r|>1$ the four slice weights are $\alpha=(1,1,s,-m)$, all units modulo $n$. The case $n=|s|$ exchanges $r,s$. Choose an identification with the child's outer lens boundary using a signed permutation $E$ and a generator change by a unit $a$ modulo $n$. The child outer weights $\beta=(1,1,r',s')$ therefore obey
$$
                         \beta=a E\alpha+n\ell,\qquad \ell\in\mathbb Z^4 .
$$
The parent circle class restricts to the class of the character of the stabilizer on this slice, and the same description holds at the child outer boundary. Indeed on either link its principal bundle is induced from the sphere cover by inclusion of the cyclic subgroup in the circle. Thus the parent candidate, expressed in the child's generator, has coefficient $a^2D_m$ in $H^4(L^7(n);\mathbb Z)=\mathbb Z/n$. The child coefficient is $D_n'=(\sum_i\beta_i^2+n^2)/4$.

For odd $n$ they coincide because multiplication by two is invertible and the spin classes match. For even $n$ one must check the spin identification. On the parent the discarded complex orbit coordinate has weight $\pm n$ and hence contributes a **minus sign** in the spin representation of the generator. On the child the disk coordinate of weight $-n$ also contributes a minus sign. To see these reductions, use the stabilized tangent description above. At the parent orbit center, the orbit and sphere-normal directions are the real plane of the nonzero coordinate. This framing continues to a small link. At the child outer boundary the nonzero disk coordinate gives the radial and orbit directions after projecting the orbit off the sphere. This projection is a homotopy of frames since the disk component there never vanishes. After these trivial directions are split off, the remaining lifts are the products of the four plane rotations multiplied by the stated signs.

Since $a$ is odd, both signs agree after changing generator. Changing a plane rotation numerator by $n\ell_i$ inserts $(-1)^{\ell_i}$ in its spin lift. Signed permutations conjugate the rotations, with any orientation reversal accounted for by reversing the filling orientation. The spin matching condition is therefore
$$
                                  \sum_i\ell_i=0\bmod2 .
$$
At every even order reached here the two choices in [the recursive filling](chl-free.md#3-spin-fillings-of-the-seven-dimensional-lenses) allow either parity. For a spin match we have
$$
    4(D'_n-a^2D_m)
       =2na(E\alpha)\cdot\ell+n^2\big(\ell\cdot\ell+1-a^2\big) .
$$
The first term is divisible by $4n$ since every entry of $E\alpha$ is odd. The second is divisible by $4n$ since $n$ is even and $\ell\cdot\ell$ is even. The candidate halves agree. In particular agreement of the full classes alone, which would miss the possible $n/2$ difference, is not the argument here.

## 3. The exterior and the assembled class

For the rotating data with the original isolated singular points excised on the product, the exterior quotient has an odd covering of degree $p$. Its cover is an open submanifold of $X\times\mathbb R^2\times S^2$ up to trivial spectators. The fourth Stiefel–Whitney class is zero there by stable triviality of the base tangent bundle and $w_4(X)=0$. Transfer makes it zero on the quotient. Hence $\lambda_{\rm grav}$, which reduces to $w_4$ modulo two on a spin bundle, has an integral half by the coefficient sequence. On each original order-$p$ link this half necessarily agrees with the half on the first filling by the odd-order argument. The same reasoning works for the earlier free-link exterior with stably trivial covering base.

Each gluing link has $H^3(L^7(n);\mathbb Z)=0$. Mayer–Vietoris therefore identifies degree four on the assembled space with the subgroup of collections agreeing on the links. The matched halves give an integral class globally whose double is precisely $\lambda_{\rm grav}$. This is an integral statement on the spin tangent bundle. It does not prescribe a quantum differential refinement or cancel independent localized tadpoles.

The [finite checks](checks/bolt_spin.py) generate all original prime weights, recurse through the smaller orders, and compare the two candidates after spin matching including generator changes and conjugations.
