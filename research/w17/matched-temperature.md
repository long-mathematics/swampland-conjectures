# Reversal at a local thermal cutoff

The [global minimum at fixed volume](round-cuts.md) does not imply a minimum at fixed local thermal control. The difference persists at arbitrarily large charge and small curvature.

Take the same two-ended model, pure tension joining condition and mirror dust pair as in [the shell calculation](thermal-probe.md). Impose a lower bound $\chi_0$ on

$$
\chi=\frac{b^D}{G R_n^2},\qquad b=\beta e^{U_n}.
$$

This compares a local thermal energy density of order $b^{-D}$ to an Einstein curvature scale at the neck. It is motivated by [Di Ubaldo, Iliesiu and Maskalaniec, (5.35)–(5.37)](https://arxiv.org/pdf/2611.33415v1). We choose the actual radius $R_n$ of each solution. A cutoff defined instead as a prescribed minimum $\zeta_c(Q_t)$ common to all solutions at each boundary charge preserves the fixed-volume ordering by monotonicity. The correct cutoff with matter, a dilaton and all fluctuations is a separate question.

**Result.** Suppose $\sigma=\alpha d(d+1)/2-1>0$. At fixed total flux, temperature and sufficiently small rescaled cutoff specified below, a nonempty interval of strictly heavy dust species admits stationary shells with lower action than **every** empty pure-tension solution satisfying the cut. At $D=6$, $a^2=2/d$ one may even take $\mu=1.031$, above the [universal empty pure-tension probe threshold](thermal-probe.md#2-sharp-threshold-for-the-sign-test). For some enhancing chemical potentials a single wrapped probe then has positive cost everywhere on the best admissible empty solution.

## 1. Matching the cut

Let $Q_t$ be the fixed boundary charge, $Q$ the central flux magnitude, $\epsilon=q/Q$ the added fraction and $L=1+\epsilon=Q_t/Q$. Use $\lambda_t=L\lambda$, $n=d(d+1)/2=pD/2+1$ and

$$
 \tau=(1-\alpha)n,\qquad T(h)=Z^{-1/2}e^{-\tau h v(h)},
 \qquad Z=\alpha+(d^2-1)h^2.
$$

The junction formulas for $N_n$ and $R_n$ in [the neck calculation](dilaton-neck.md#5-uniqueness-at-fixed-constraint-volume) apply with the central $\lambda$ and the actual $z=H_n^{-1}$. Hence

$$
 \frac{\lambda_t}{p}\left(\frac{\chi G}{\beta^D}\right)^{p/2}
 = L\, T(h)\,z^\sigma .
$$

Write $t=[(\lambda_t/p)(\chi_0 G/\beta^D)^{p/2}]^{1/\sigma}$. Small $t$ is compatible with any fixed large $\chi_0$ by increasing $\beta$. The empty solution passes the cut precisely when $z_0(h) T(h)^{1/\sigma}\ge t$, where $z_0$ is its empty value. This product increases strictly just above $h_c$, with positive right derivative at $h_c$. Thus for small $t>0$ the first admissible $h$ is the near-$h_c$ equality solution. Since the empty action increases strictly with $h$, this solution minimizes it over the entire admissible empty class.

## 2. The shell derivative at fixed total charge

Take $1<\mu<1/h_c$. For $h$ near $h_c$ and $\epsilon$ small write, as in [the exact matching equations](thermal-probe.md#4-a-branch-that-lowers-the-grand-action),

$$
 z=z_0(h)-\mu\epsilon S_l(v-y_s),\qquad
 -g'(y_s)=\frac{1-(\mu^2-1)\epsilon/2}{\mu}.
$$

Here $0<y_s<v$ is smooth near $(h_c,0)$, since $h_c<1/\mu<1$ and the root is simple. Match the thermal cut by

$$
 z_0(h)-\mu\epsilon S_l(v-y_s)
 = t [L T(h)]^{-1/\sigma}.
$$

The implicit function theorem gives a smooth $h=h(t,\epsilon)$ near $(0,0)$, since $z'_0(h_c)>0$. The zero-$t$ values are only an analytic continuation for the calculation. At positive small $t$ the resulting $z$ is strictly positive and the whole shell solution is regular in the two bulk regions. At $(0,0)$,

$$
 h_\epsilon=
 \frac{\sqrt{\mu^2-1}}{\sqrt{1-h_c^2}\,z'_0(h_c)} .
$$

Indeed $v(h_c)=\arccos(h_c)/\sqrt{1-h_c^2}$ and $v(h_c)-y_s=\arccos(1/\mu)/\sqrt{1-h_c^2}$ there.

The action per $2\beta E_e(Q_t)$ is

$$
 A_t=\sqrt{1-(1-h^2)(z/L)^2}+K h z/L,\qquad
 K=(d-\alpha)/\alpha .
$$

Consequently $(A_t-1)/t$ extends smoothly to a positive value near the origin. Its logarithmic derivative in $\epsilon$ at $(0,0)$ is

$$
 -1-\frac1\sigma+
 \frac{\sqrt{\mu^2-1}}{\sqrt{1-h_c^2}\,z'_0(h_c)}
 \left[\frac1{h_c}-\frac{(\log T)'(h_c)}{\sigma}\right].
$$

The bracket $B_c$ is strictly positive because $Z$ and $hv$ increase. The derivative is negative for

$$
 1<\mu<\min\left\{\frac1{h_c},\
 \mu_{\rm cut}\right\},\qquad
 \mu_{\rm cut}=\sqrt{1+(1-h_c^2)
 \left(\frac{(1+1/\sigma) z'_0(h_c)}{B_c}\right)^2}.
$$

This is a nonempty interval. With strict inequality the derivative remains negative in a neighborhood. Every sufficiently small positive $\epsilon,t$ gives a stationary dust solution at the cut with lower action than the minimizing empty solution. At fixed $Q_t$ the chemical terms cancel. For a fixed small rational $\epsilon$ one can scale both charges through integer multiples and choose $\beta$ to keep $t$ fixed. Then the radii and thermal circumferences diverge, with fixed dimensionless profiles in rescaled bulk coordinates. This scaling refers to bulk curvature away from the ideal thin sources. It also leaves the continuum description of a shell as an additional assumption.

## 3. The six-dimensional interval

At $d=4,\alpha=3/4$, rational interval arithmetic gives

$$
1.03222<\mu_{\rm cut}<1.03224 .
$$

For reproduction one can use $z'_0(h_c)=v'_0(h_c)-v'(h_c)$, since $g(v_0)=0$ and $g'(v_0)=-1$, and

$$
 v'=\frac{d\alpha/Z-hv}{h^2-\alpha},\qquad
 v'_0=\frac{1-hv_0}{h^2-1}.
$$

The example $\mu=1.031$ consequently lies strictly between the two thresholds. At sufficiently small $t$ the minimizing empty solution has $M(h)<\mu$, so the [sign test](thermal-probe.md#2-sharp-threshold-for-the-sign-test) gives $\min V>\mathcal A$. Choose $\mathcal A<\Phi/\Phi_e<\min V$. There is no negative static probe at that empty geometry, yet the exact stack just constructed has lower action at the same total charge and thermal ratio. The construction changes the joining volume. Its action is still higher than the empty action at that changed volume, which must lie outside the chosen thermal cut.

This example distinguishes a local wrapped-particle test, a constrained variational problem and a comparison after a particular cutoff. It gives no proof of instability of the dominant saddle of an integral over all geometries and charges.

[Interval certificate and direct matched comparisons](checks/matched_temperature.py)
