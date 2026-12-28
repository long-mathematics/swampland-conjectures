# A time scale for the unstable order-five brane

**Scope.** In a flat quadratic model, an initially narrow packet can stay near the unstable brane for a time of order $\log(1/g_s)$ in string units. Squeezing cannot extend this to an inverse power of $g_s$ while keeping the same local amplitude small at both ends of the interval. The estimate leaves the eventual fate of the magnetic charge open.

## Preparation and growth

Use $\sqrt{\alpha'}=1$, $g=g_s$ and $H=\log(1/g)$. For the [unfluxed regular orbit](rr-link.md) the relative oscillator twists have magnitudes $1/5,2/5$. The lowest two states of opposite fermion parity have squared masses $-1/5,-1/10$ before the parity projection. The five image pairs at fixed nonzero label difference form a free orbit. For a surviving tachyon write its squared mass as $-\mu^2$. The estimate works at either rate.

Consider one real component on the three large spatial directions of a flat sheet, with quadratic action
$$
 S_2=\frac{1}{2g}\int dt\,d^3z
 \left((\partial_t T)^2-|\nabla T|^2+\mu^2T^2\right).
$$
Take infinite spatial volume with a fixed ultraviolet cutoff. Smear in momentum with a smooth real even test $f$ with $f(0)=1$. Prepare a centered Gaussian with field and velocity variances $g/(2\Omega_k)$ and $g\Omega_k/2$, zero symmetrized cross covariance and $\Omega_k=\sqrt{1+|k|^2}$. For $|k|<\mu$ put $\lambda_k=\sqrt{\mu^2-|k|^2}$. The growing band contributes
$$
 \frac g2\int_{|k|<\mu}\frac{d^3 k}{(2\pi)^3}|f(k)|^2
 \left(\frac{\cosh^2(\lambda_k t)}{\Omega_k}
       +\Omega_k\frac{\sinh^2(\lambda_k t)}{\lambda_k^2}\right)
$$
to the variance. The remaining modes give $O(g(1+t)^2)$ by the sine bound. Expanding $\lambda_k=\mu-|k|^2/(2\mu)+O(|k|^4)$ and rescaling $k$ by $t^{-1/2}$ gives
$$
 \operatorname{Var} T_f(t)\sim
 \frac{1+\mu^{-2}}8\left(\frac{\mu}{4\pi}\right)^{3/2}
 g e^{2\mu t}t^{-3/2}.
$$
Outside any small ball about zero the exponential rate is strictly smaller, using $\sinh(\lambda t)/\lambda\le t e^{\lambda t}$ near the band edge. Thus a fixed small rms threshold is reached at
$$
 2\mu t=H+\tfrac32\log H+O(1).
$$

## A limit on squeezing

The canonical commutator of the two smeared fields is a scalar times the identity. Its magnitude has leading term
$$
 \left|[T_f(0),T_f(t)]\right|\sim
 \frac{1}{2\mu}\left(\frac{\mu}{2\pi}\right)^{3/2}
 g e^{\mu t}t^{-3/2}.
$$
Indeed the unstable integrand is $g|f(k)|^2\sinh(\lambda_k t)/\lambda_k$ with the same measure. The complementary band contributes at most $O(gt)$. If the rms values at times zero and $t$ are both at most $\delta$, the uncertainty inequality bounds the commutator by $2\delta^2$. Hence for any such state
$$
 \mu t\le H+\tfrac32\log H+O_\delta(1).
$$
[The numerical check](checks/instability.py) integrates both rescaled expressions at $\mu=1/\sqrt5$ with the indicator of the growing band, which agrees with a smooth unit test near the saddle. It tests the constants in these asymptotics.

## What can be measured in this model?

For a single brane with local tension proportional to $1/g$ and $G_6$ proportional to $g^2$, the [ideal cone](handle.md) has fractional deficit $\epsilon=4G_6\mu_D=O(g)$. Consider two freely propagating probes moving along symmetric straight chords on opposite sides of the cone. Their common endpoints have radius $R$ and each chord subtends angle $\pi(1-\epsilon)$ in the flat development. The minimum radius is $R\sin(\pi\epsilon/2)$ and the travel time is at least $2R\cos(\pi\epsilon/2)$. Avoiding a fixed core therefore requires a time at least of order $1/g$. That experiment cannot fit in the quadratic near-brane interval. The [two-source exchange experiment](pulse.md) avoids the delay. Its four shorter chords require time of order $R$ with minimum radius at least $R/\sqrt2$, assuming suitable coherent probes.

A local field measurement on an already prepared exterior has a different requirement. For example, a duration $H^{1/8}$, throat scale $H^{3/8}$, measurement radius $H^{5/8}$ and separation scale $H^{7/8}$ satisfy the scale inequalities for the [initial data](handle.md) and the Gaussian estimate. This comparison presumes simultaneous local observations with records collected later. It supplies no preparation mechanism or bound on the actual string dynamics.

The effective model omits nonlinear interactions, twisted sources, radiation, and changes of the brane after condensation. An order-one forcing term in the tachyon equation can invalidate the Gaussian estimate even at small coupling. Conversely, leaving the initial brane configuration need not erase a conserved charge. No microscopic lifetime or endability claim follows.

