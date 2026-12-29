# The ruling ray from regular black holes

**29 December 2026.** The [degree-one test](ruling-phase.md) lies on an edge of the dual cone. There is a direct check of the relevant mass comparison using regular horizons. In the two-derivative five-dimensional theory a sequence of smooth nonextremal black holes of charges $(N,0)$ approaches the supersymmetry bound in mass per unit charge, with arbitrarily large horizon radius. The singular endpoint at fixed $N$ does not have to be counted as a regular black hole.

Use the normalization and radial variable of [Alim et al., (2.1)–(2.4) and (3.1)–(3.5)](https://arxiv.org/pdf/2108.08309v1). Let $(u,v)$ be the positive coordinates in $H,A$ of the [chamber with the sections](scroll.md). Put $w=u+3v$. The cubic is
$$
               \mathcal F=\tfrac{16}{6}u^2 w=1 .
$$
This change of variables is for the local equations only. The integral charge $(N,0)$ still evaluates to $Nu$. In $u,w$ coordinates the gauge matrix $-\partial_I\partial_J\log\mathcal F$ is diagonal with entries $2/u^2,1/w^2$. Write $y=\log(u/u_\infty)$, so $w=w_\infty e^{-2y}$. The scalar metric is $6\,dy^2$ and the squared electric norm $Q^2=M^2 e^{2y}/2$, with $M=N u_\infty$ and $N>0$.

## 1. Solution and mass

Use the metric and electric field ansatz of the cited (3.1). Let $z=\sqrt2\kappa_5 g_5/(4\pi^2 r^2)$, $c=1/z_h>0$ and $f=1-cz$. Put
$$
   k=\frac{\sqrt{M^2+c^2}-c}{2},\qquad
   L=1+kz,\qquad \psi=-\tfrac23\log L,\qquad y=-\tfrac13\log L .
$$
The three radial equations, primes denoting $z$ derivatives, become
$$
\begin{aligned}
 (f\psi')'&=Q^2 e^{2\psi}/3,\\
 (fy')'&=Q^2 e^{2\psi}/6,\\
 3\psi'(f\psi'+f')+6f(y')^2&=Q^2 e^{2\psi}.
\end{aligned}
$$
All follow by $4k(k+c)=M^2$. Throughout $0\le z\le1/c$ the scalar remains in this chamber since $w/u=(w_\infty/u_\infty)L>1$. At the horizon the warp factors and scalar are smooth and finite, $f$ has a simple zero, and ingoing coordinates remove the radial coordinate singularity. The pure electric field also extends there, as $dt\wedge dr$ is unchanged by the shift of time by a function of $r$.

Equation (3.3) gives the ADM mass
$$
      M_{\rm BH}=\frac{g_5}{\sqrt2\kappa_5}
               (2k+\tfrac32 c)
           =\frac{g_5}{\sqrt2\kappa_5}
               \left(\sqrt{M^2+c^2}+\tfrac12 c\right).
$$
The BPS bound is $g_5 M/(\sqrt2\kappa_5)$ at infinity. In the same conventions $W=Nu$ solves (3.5) since $W^2/6+W^2/3=Q^2$.

## 2. Two limits

Choose any $\epsilon>0$ and set $c=\epsilon N$. The scalar excursion is then bounded independently of $N$. The mass per unit charge, divided by $g_5/(\sqrt2\kappa_5)$, and the squared areal radius are
$$
   \sqrt{u_\infty^2+\epsilon^2}+\tfrac12\epsilon,\qquad
   R_h^2=\frac{\sqrt2\kappa_5g_5}{4\pi^2}\,
                 c(1+k/c)^{2/3}.
$$
At fixed $\epsilon$ the second expression grows linearly in $N$, with unchanged dimensionless exterior profile in $r/\sqrt N$. The classical curvature scales as $N^{-1}$. For each desired positive mass tolerance first choose a fixed positive $\epsilon$ sufficiently small, then take $N$ arbitrarily large at that value. The infimum of the limiting masses per charge thus equals the BPS value, which bounds them below. This uses regular horizons even though taking $c$ to zero at fixed charge would shrink the horizon.

To transfer the comparison to a full compactification one needs the same two-derivative couplings and supersymmetry bound in the chosen background, and a large-charge limit reproducing the regular solutions at each fixed positive $\epsilon$. No uniform error estimate at an infinite-distance endpoint is required by this argument. Under these assumptions a qualifying particle on the ray must saturate the bound. Determining which such particles exist remains a separate issue.

The [symbolic check](checks/ruling_bound.py) tests the three equations, mass and scalings.
