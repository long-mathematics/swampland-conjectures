# A single circular cut for the relaxed monopole pair

**29 December 2026.** In the [fixed-core problem with mixing](higgs-flux.md) the surviving charge can be read with **one round hole**. The proof allows the unknown three-dimensional shape of the condensate. We exploit near equality in the [Newtonian capacity bound](higgs-energy.md#4-capacity-of-the-low-sets).

Let $L$ be the center separation, $\ell=\log L$, and choose any scale $D$ satisfying
$$
                D/\ell\longrightarrow\infty,\qquad D\le L/20.
$$
Write $T=\log(D/\ell)$. On a sphere of radius $r\in[L/4,L/3]$ about the first center there is a circular cap $H$ of chord radius between $D$ and $2D$ such that, for the fields of any minimizer,
$$
 \begin{split}
   \int_{S_r\setminus H} b(Z)&=O(1/T),\\
   \int_{S_r\setminus H}\sigma(q,Z)
       &=\sigma(q,Pp)+O_q\left(1/T+D^2/L^2+L^{-3/2}\right).
 \end{split}                                                         \tag{1}
$$
Here $q$ is any fixed test charge annihilating the condensed charges. The radii can be taken from any fixed positive fraction of the indicated interval, for sufficiently large $L$, with constants depending on that fraction. For example $D=L^{1/3}$ gives an error of order $1/\log L$. Even $D=(\log L)\log\log L$ gives convergence. The assertion is about measured signed flux. It does not require an upper bound on every small fluctuation of the fields outside the cap.

The missing cap carries $\sigma(q,p)-\sigma(q,Pp)$ up to the same error, since the full pairing on the sphere is $\sigma(q,p)$ by Gauss. Thus the spatial meridian phase in turns modulo one tends to $-\sigma(q,Pp)$ whenever $D/L\to0$. For purely electric test charges this is ordinary Stokes for a unitary connection on the cap. More generally it is the integrated flux of the surviving combination, closed because $q$ annihilates the scalar charges. We specify the cap integral as the observable.

## 1. Selecting shells and a threshold

Use the full energy (3) of [the mixed problem](higgs-flux.md#2-exterior-variational-problem). With $\epsilon=K_0/\ell$ as in the [lower bound](higgs-energy.md#5-sharp-lower-comparison), the scalar deficit $f_0$ there, the residual $e$ and the remainder $R_0$ of the free field satisfy
$$
 \begin{aligned}
    \int|\nabla f_0|^2 &\le \frac{2\pi v^2 L}{\ell-\log\ell}
                                    +O(L/\ell^2),\\
                 \int e&=O(L/\ell^2),\qquad \int |R_0|^2=O(L^{-4}).
 \end{aligned}                                                       \tag{2}
$$
Write $e_r=\int_{S_r}e$. For a fixed large $M$ keep the radii of interest with
$$
              e_r\le M/\ell^2,\qquad \int_{S_r}|R_0|^2\le M/L^5.
$$
By averaging one may discard an arbitrarily small fixed proportion at this step. The constants below may depend on $M$. Use the threshold
$$
                    s=\delta T/\ell ,
$$
with a sufficiently small **fixed** $\delta>0$ to be chosen in §3. In particular $s\gg 1/\ell$ as $T$ grows. Put $A_r=\{u\le2s\}$ on a retained sphere. Call the radius bad if there is no cap of chord radius $D$ with
$$
               \int_{A_r\setminus{\rm cap}} |b(Z)|\le1/T .            \tag{3}
$$
Here $|b(Z)|$ may be taken to be the full ambient norm, summed over the broken magnetic entries. Denote the measure of bad radii by $B_*$. We will show $B_*=O(L/T)$.

## 2. A measure witnessing separation

For every bad $r$ there is a probability measure $\nu_r$ on $A_r$ satisfying
$$
        \frac{d\nu_r}{dS}\le C T^2/\ell^2,\qquad
        \nu_r(B_{D/8}(y))\le \tfrac12
                     \quad\text{for every } y\in\mathbb R^3 .         \tag{4}
$$
Indeed, for every center on the sphere the portion of $A_r$ outside chord radius $D$ has area at least $c\ell^2/T^2$ by (3), Cauchy–Schwarz and the curvature term of $e_r$. If no cap of radius $D/4$ contains more than half the area of $A_r$, take uniform area probability. An ambient ball of radius $D/8$ intersects a subset of a cap of radius $D/4$ by the triangle inequality. Otherwise give half the probability uniformly to the portion in a cap of radius $D/4$ containing more than half, and half to the portion outside radius $D$ about its center. These portions are too far apart for either ambient ball in (4) to meet both. All choices can be made measurably by using a countable dense set of directions and the first strict area inequality, since moving the center changes cap integrals continuously. The bad set is measurable by compactness of the directions and the same continuity.

On **all other shells**, including those at the second center, retain the original probabilities from [the capacity proof](higgs-energy.md#4-capacity-of-the-low-sets). This uses radii $[2,L/2]$ at both centers. Integrate the probabilities against $dr$ as there to get $\nu$ of mass $L-4$. On a bad shell $u\le2s$ on its support, so
$$
                 \int f_0\,d\nu\ge vL-O(L/\ell)-2s B_* .             \tag{5}
$$
All constants implicit in this and the next capacity bound can be chosen independently of $\delta$.

## 3. A penalty in the capacity bound

Let $d_L=\log(L/\ell)$. We improve the upper bound for the Newtonian energy to
$$
           I(\nu)\le\frac L{2\pi}d_L+CL-c B_* T .                    \tag{6}
$$
To prove this, integrate the potential of each shell against **all** other shells. The cross term between different centers is still $O(L)$. For ordinary shells use the original bound with curvature energy $k_r$ on that shell. In estimating its logarithm one can use
$$
      \log(1+CL\sqrt{k_r})\le d_L+C+C\ell^2 k_r.
$$
The cost of the last term integrated over all radii is $O(L)$ by (2).

For a bad shell, before including the factor $1/(4\pi)$, the potential at any point on a shell at radial separation $h$ about the same center is at most
$$
                 \min\{C T/\ell,1/h\}
$$
by (4) and the sphere-area argument in the original bound. For
$$
                 \ell\le h\le D/16
$$
it is at most $3/(4h)$. At least half the mass is distance at least $D/8$ from the point, and the rest is distance at least $h$. The entire indicated range of $h$ is available to both sides since $r\in[L/4,L/3]$. Integrating on $0<h<\ell$ costs at most $C+2\log T$ for the two sides together, by separating at $\ell/T$. On $h\ge\ell$ the bound $1/h$ gives at most $2d_L$, with a saving of at least $\frac12\log(D/(16\ell))$ on the improved interval. For large $T$ the net saving is at least $cT$. This proves (6). The proof uses only density bounds on the source shell and needs no regularity of the neighboring probability measures.

By Newtonian duality,
$$
            \int f_0\,d\nu\le\|\nabla f_0\|_2\sqrt{I(\nu)}
                  \le v L+C L/\ell - c' B_* T/\ell .
$$
For the last inequality multiply (2) and (6) and use the tangent upper bound for the square root at $v^2 L^2$. The constants $c,c'>0$ are independent of $\delta$. The measures have finite energy by the same bounds, so the use of duality follows by regularization. More explicitly they have densities in $L^1$ with respect to volume by the shell construction. Truncate these densities, apply the potential inequality to the bounded measures and use monotone convergence. Comparing with (5) and choosing $2\delta<c'$ gives $B_*=O(L/T)$ as claimed.

## 4. From unsigned low flux to signed exterior charge

Choose a retained radius satisfying (3) and fix the cap center there. For each broken entry $a$ use the cutoffs and form
$$
                       \gamma_a=\chi(u)\psi_a j_a
$$
from [the sphere estimate](higgs-energy.md#3-detecting-low-values-on-a-sphere), where $\chi$ rises from zero to one on $[s,2s]$. On this sphere,
$$
      \|\gamma_a\|_2\le C/(\ell s)=O(1/T),\qquad
      d\gamma_a=-2\pi\chi B_a+H_a,\qquad
      \|H_a\|_1\le C e_r(1/s^2+1/(\epsilon s))=O(1/T).               \tag{7}
$$
The derivative, doublet orientation and moment map error estimates of that proof are absolute integral estimates and therefore apply on arbitrary subregions. The term with $1-\psi_a$ on $u\ge s$ is bounded using $V\ge c s^4$ there when $|n_a|\le 2b$ in the notation of the sphere estimate.

Choose the actual cap radius in $[D,2D]$ so that
$$
                    \sum_a\int_{\partial H}|\gamma_a|=O(1/T).
$$
Indeed the integral of this left side in chord radius is at most the integral over the band of the summed norms by coarea, since chord distance is 1-Lipschitz. The band has area $O(D^2)$, so (7) and Cauchy–Schwarz give the result by averaging. Stokes in (7) holds at almost every radius by approximation of the characteristic function by radial smooth cutoffs, or by smooth approximation of the sphere fields as in [the mixed calculation](higgs-flux.md#5-measuring-outside-the-low-higgs-region). We may choose such a radius. Then $\int_{S_r\setminus H}\chi b(Z)=O(1/T)$. The difference from the unweighted integral is bounded by (3), since $H$ contains the original cap, proving the first assertion of (1).

Finally the missing Coulomb integral is $O(D^2/L^2)$ and the $L^1$ error of the free field on the whole sphere is $O(L^{-3/2})$ by the retained radius condition. The [pairing identity](higgs-flux.md#1-coupling-and-projection) now proves the second assertion of (1).

This concentration estimate localizes the integrated broken flux at one crossing per selected sphere, without proving that the chosen centers trace a smooth curve as the sphere varies. It is compatible with wide tails of the scalar field, and does not imply that the entire tension lies inside the measuring circle. See the [checks](checks/higgs_circle.py) for the logarithmic penalty and scale comparisons.
