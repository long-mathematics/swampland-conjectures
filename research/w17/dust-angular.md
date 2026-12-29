# Angular momentum and flux in counter-rotating cylinders

**29 December 2026.** The [smooth charged-dust cylinder](dust-cylinder.md) has a genuine continuum in its one-particle angular momenta. We prove that the canonical angular momentum must vary across its core. A thin shell behaves differently. For the [Žofka–Langer solution](https://arxiv.org/pdf/gr-qc/0502112v1) we derive an exact flux fraction and show that **integer canonical angular momentum permits arbitrary real flux** at fixed particle mass and charge. This second statement concerns an infinite shell. Applying the smooth closure to a singular shell would require separate justification.

## 1. Smooth streams

Use the positive stream in the notation of [the cylinder equations](dust-cylinder.md#1-equations). Set $k=C'/C$, $\gamma=(1-v^2)^{-1/2}$ and $A_\phi'=CB$, in the regular axis gauge. The canonical angular momentum per unit rest mass is
$$
                        l=C\gamma v+eA_\phi .
$$
The opposite stream has the negative value. At fixed $l$ the radial equilibrium expression and the induced speed derivative at an equilibrium are
$$
   G=a-kv^2-eBv/\gamma=0,\qquad
   \left.\partial_r v\right|_l
            =-(kv+eB/\gamma)/\gamma^2=-a/(\gamma^2 v).
$$
Write $f_a,f_c$ for the first right hand side of (2) in the cylinder note and the positive coefficient of $-C$ in the last equation there, respectively, **without** scaling out any density parameter. At an equilibrium,
$$
  \left.\partial_r G\right|_l
    = f_a+v^2 f_c+4\pi e^2\rho v^2(1-v^2)
                              +k^2v^2+\frac{a^2(1-2v^2)}{v^2}.      \tag{1}
$$
Indeed $k'=-\Theta k-f_c$ and the derivative at fixed $v$ contributes a term $-k eBv/\gamma=-k(a-kv^2)$ after using Maxwell. For the speed derivative use
$$
                      G_v=-\frac{k v^2+a(1-2v^2)}{v(1-v^2)} .
$$
This yields (1). At $r>0$ inside the weak branch $a,k>0$ and $0<v^2<1/2$, so (1) is positive and $G_l=G_v/(C\gamma^3)<0$. Along the continuous family of circular orbits $l'=-G_r|_l/G_l>0$. In particular one cannot impose a discrete one-particle angular spectrum directly on this smooth monokinetic fluid occupying an interval. This test does not exclude states with a distribution of radial momenta.

## 2. A shell with integer momenta

Take units $G=c=\hbar=1$ and a particle of fixed rest mass $\mu>0$, charge $q=e\mu>0$ and its antiparticle. Use [Žofka and Langer, (1)–(4), (10)–(11) and (17)–(20)](https://arxiv.org/pdf/gr-qc/0502112v1) with zero axial pressure. Let $r$ denote the **interior coordinate** of the shell, $K>0$ the interior field parameter, $m$ the Levi-Civita parameter, and put
$$
 x=K^2r^2,\qquad \alpha=1-x,\qquad
 D=m^2-4x,\qquad W=m(1-m)+2x .
$$
The circumferential radius is $r\sqrt{\alpha}$ and $A_\phi=Kr^2$ on the shell. The exterior field is zero, with flux $\Phi=2\pi Kr^2$ through the core.

For clarity, read the speed and the charge ratio from the stresses and current rather than by inversion of a charge-ratio formula. The total surface energy is $\Sigma=\alpha^{3/2}m(2-m)/(8\pi r)$, pressure $\Sigma v^2=\alpha^{3/2}D/(8\pi r)$ and current $e\Sigma v\sqrt{1-v^2}=K\alpha^2/(2\pi)$. Thus
$$
            v^2=\frac{D}{m(2-m)},\qquad
            \gamma^2v^2=\frac{D}{2W},\qquad
                     e^2=\frac{8\alpha x}{D W}.                     \tag{2}
$$
We will stay at small positive $m$ with $0<x<m^2/4$, so all densities and both $D,W$ are positive and $v<1$.

Let $J$ be the magnitude of the canonical angular momentum of each particle. The two contributions have the same sign for the positive stream, with both reversed for the other stream,
$$
       J=\mu\gamma v\,r\sqrt{\alpha}+q K r^2,\qquad
       \frac{q K r^2}{\mu\gamma v\, r\sqrt{\alpha}}
            =e\sqrt{x/\alpha}\sqrt{2W/D}=\frac{4x}{D}.
$$
Consequently the fraction in the gauge term has a particularly simple expression,
$$
                    \frac{q\Phi}{2\pi J}=\frac{4x}{m^2}=s .          \tag{3}
$$
The gauge is fixed by smoothness on the axis. In particular it cannot be replaced by a constant shift on the exterior without checking extension through the core.

Fix any target $\eta=q\Phi/(2\pi)>0$ and take $J$ any sufficiently large positive integer. Set $s=\eta/J$. At fixed $e$, (2) with $x=s m^2/4$ is
$$
     e^2 m(1-s)(1-m+ms/2)=2s(1-sm^2/4).
$$
The implicit function theorem gives $m=2s/e^2+O_e(s^2)$ by the nonzero derivative $e^2$ at $(m,s)=(0,0)$. Now choose
$$
                     r=\eta/(q\sqrt x),\qquad K=\sqrt x/r .
$$
This satisfies the target flux and by (3) the prescribed integer momenta $\pm J$. The required exterior scale and conicity are then fixed by the axial pressure and circumference matches of the cited solution. Reversing the two velocities and the field reverses the flux. Both signs of any nonzero flux are thus possible. Along the positive sequence $r\asymp J^{3/2}$ and $v\asymp J^{-1/2}$ at fixed target, mass and charge.

This is a test of one angular quantization condition, with the two mechanical momenta distinguished from the two canonical momenta. There is no radial wave equation, microscopic stress calculation, or interacting quantum state in the thin-shell proof. Discreteness of the number of particles and the finite closure of such a shell are independent issues.

The [checks](checks/dust_angular.py) derive the fixed-momentum derivative and flux fraction and test exact shell equations and scaling at several fixed charge ratios.
