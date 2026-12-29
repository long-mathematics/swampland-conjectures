# Smooth gravitating cylinders at fixed particle charge and mass

**29 December 2026.** Consider the following adversarial test of magnetic detection. Can ordinary circulating matter give a genuinely stationary long middle with a nonintegral meridian reading, even in the nonlinear gravitational equations? In a classical matter model the answer is yes. In fact a smooth neutral pair of charged dust streams suffices, for **any fixed nonzero specific charge** and any prescribed magnetic flux. The current and magnetic field can be supported in a cylinder of bounded proper radius. Only the gravitational field persists outside.

This is related to [Žofka and Langer, (12)–(23)](https://arxiv.org/pdf/gr-qc/0502112v1), who use a thin shell between Bonnor–Melvin and Levi-Civita geometries, and to [Davidson and Karasik](https://arxiv.org/pdf/gr-qc/9901002v1) on a superconducting shell. We construct a volume distribution without a surface layer. The infinite solution is auxiliary, since the exterior of the cylinder is not asymptotically flat. There is no magnetic matter in the construction.

## 1. Equations

In spacetime dimension $d=n+3$ with $n\ge1$, set Newton's constant to one, with Einstein equation $G=8\pi T$, electromagnetic energy density $B^2/(8\pi)$, $dF=0$, $\nabla_\mu F^{\mu\nu}=-4\pi j^\nu$ and Lorentz force per mass $e F^\mu{}_\nu u^\nu$. Take
$$
 ds^2=-e^{2U}dt^2+dr^2+e^{2V}\sum_{a=1}^n dz_a^2+C^2d\phi^2,
                 \qquad F=B C\,dr\wedge d\phi .
$$
All coefficients are radial. At the regular axis fix $U=V=0$, $C=0$, $C'=1$. Let $\rho$ denote the combined dust **energy** density in the stationary orthonormal frame. With $0\le v<1$ the two velocities are
$$
       u_\pm=(e^{-U}\partial_t\pm v C^{-1}\partial_\phi)/\sqrt{1-v^2}.
$$
Give the streams rest densities $\rho(1-v^2)/2$ each and specific charges $\pm e$ with $e>0$ fixed. Their summed frame stresses are $\rho$ in time and $\rho v^2$ in azimuth, with zero momentum density. Their electric current has only the azimuthal frame component $e\rho v\sqrt{1-v^2}$. Charge and mass conservation are automatic.

Write $a=U'$, $b=V'$, $s=a+nb$ and $\Theta=s+C'/C$. The radial Lorentz equation and Maxwell equation are
$$
          a-\frac{C'}C v^2=e B v\sqrt{1-v^2},\qquad
          B'+sB=-4\pi e\rho v\sqrt{1-v^2}.                            \tag{1}
$$
For instance a positive charge moving in the positive azimuthal direction has outward magnetic acceleration with this convention. The trace-reversed Einstein equations in the time, translation and azimuth directions are
$$
\begin{aligned}
 a'+\Theta a&=\frac{8\pi\rho(n+v^2)+2B^2}{n+1},\\
 b'+\Theta b&=\frac{-8\pi\rho(1-v^2)+2B^2}{n+1},\\
 C''+sC'&=-C\,\frac{8\pi\rho(1+n v^2)+2nB^2}{n+1}.                  \tag{2}
\end{aligned}
$$
The mixed diagonal Ricci entries are $-(p'+\Theta p)$ for the corresponding logarithmic slopes $p=a,b,C'/C$. The radial constraint is
$$
             s C'/C+(s^2-a^2-nb^2)/2=B^2.                          \tag{3}
$$
It follows for a regular bounded solution at the axis. By (1) the total stress is conserved. With the other trace-reversed equations imposed the mixed Einstein residual has entries $E$ radially and $-E$ otherwise. The contracted Bianchi identity gives $E'+2\Theta E=0$ and $C e^{U+nV}$ vanishes linearly at the axis, so boundedness forces $E=0$.

## 2. Regular axis and zero exterior current

Fix a smooth function $R(t)>0$ on $0\le t<1$ extending smoothly by zero for $t\ge1$. In this section only put $t=r^2$. Prescribe $\rho=\delta^2 R(t)$ with $\delta>0$ small, using core radius one before the final scaling. Seek
$$
 a=\delta^2 r A,\qquad s=\delta^4 r S,\qquad
 C'=D,\qquad C=rP,\qquad v=\delta r y,\qquad B=\delta^3 F_0 ,
$$
with the new functions depending on $t$. Then $P(t)=\int_0^1 D(t x^2)\,dx$. Let $\mathcal I f(t)=\int_0^1 f(tx)\,dx$ and put
$$
\begin{aligned}
 f_a&=\frac{8\pi R(n+\delta^2 t y^2)+2\delta^4 F_0^2}{n+1},\\
 f_s&=8\pi R t y^2+2\delta^2 F_0^2,\qquad
 f_c=\frac{8\pi R(1+n\delta^2 t y^2)+2n\delta^4 F_0^2}{n+1}.
\end{aligned}
$$
Integration of (1)–(2) gives the following system on the unit interval,
$$
\begin{aligned}
  D(t)&=1-\tfrac12\int_0^t(\delta^4 S D+\delta^2 P f_c)\,dx,\\
  A&=\mathcal I\big(P(f_a-\delta^4 t S A)\big)/(2P),\\
  A&=(D/P)y^2+e\delta^2 F_0 y\sqrt{1-\delta^2t y^2},\\
  S&=\mathcal I\big(P(f_s-\delta^4 t S^2)\big)/(2P),\\
 F_0(t)&=\tfrac12\int_t^1
       \big(\delta^4 S F_0+4\pi eR y\sqrt{1-\delta^2 x y^2}\big)\,dx . \tag{4}
\end{aligned}
$$
Products under ordinary integrals are evaluated at $x$. The equation for $S$ uses $s'+\Theta s=8\pi\rho v^2+2B^2$. In particular $B(1)=0$ imposes the desired exterior field, without selecting a special $e$.

At $\delta=0$ the system is triangular in the displayed order with $D=P=1$,
$$
      A_*=\frac{4\pi n}{n+1}\mathcal I R,\qquad
      y_*=\sqrt{A_*},\qquad
      F_*(t)=2\pi e\int_t^1 R(x)y_*(x)\,dx .
$$
In particular $y_*$ is bounded below by a positive constant on the closed interval. In the Banach space of continuous functions the equations moved to one side have invertible derivative in the five unknowns, by triangularity with diagonal identity factors except the multiplication by $-2y_*$ in the algebraic equation. All operations are smooth near the stated solution. The implicit function theorem gives the desired nearby solution with errors $O_e(\delta^2)$ for fixed $n,R,e$.

For regularity, $D$ and $F_0$ gain a derivative by their integral equations. In the $A,S$ equations use the common integrating factor
$$
            Q(t)=\exp\left(\tfrac12\delta^4\int_0^t S(x)\,dx\right).
$$
This gives $A=\mathcal I(P Q f_a)/(2P Q)$ and $S=\mathcal I(P Q f_s)/(2P Q)$, also verifying positivity. At positive $t$ the ODE and the algebraic equation give smoothness. At zero one must also control the dependence on $y$ under $\mathcal I$. Here is a direct bootstrap avoiding any implicit gain from averaging alone. The defining relation for $P$ and the equations for $S$ and $A$ give
$$
 \begin{aligned}
 2t P'&=D-P,\qquad
 2t S'=f_s-(1+D/P)S-\delta^4t S^2 ,\\
 2t A'&=f_a-(1+D/P)A-\delta^4 t S A .
 \end{aligned}
$$
The $A,S$ right sides involve $y$ only in terms divisible by $t$. Indeed $f_a$ without its $y$ term and $f_s$ without its $y$ term are smooth functions of $R,F_0$. If all unknowns are $C^k$, then $D,F_0,P,Q$ are $C^{k+1}$ by integration. In the formulas with $P Q$, the remaining terms to average have the form $t h(t)$ for $h\in C^k$. Now $\mathcal I(t h(t))=t\int_0^1 x h(tx)\,dx$ has derivative $h(t)-\int_0^1 x h(tx)\,dx$, continuous with $k$ derivatives even at zero. This proves $A,S\in C^{k+1}$ and then the same for $y$ by its algebraic equation. This yields smooth radial data including the axis. Cartesian smoothness of the velocities follows from $v/C=\delta y/P$.

By the last equation of (1) and its integrating factor, $B$ is strictly positive for $r<1$ and extends smoothly by zero. The axis is regular, $C/r$ is smooth in $r^2$ with value one at zero, and the velocity is subluminal. In vacuum the velocity field can be extended smoothly and timelike for specifying Cauchy data. Near the edge one can first continue the circular Lorentz law and use a cutoff farther out.

## 3. Exterior, scaling and particle kinematics

For sufficiently small $\delta$ we have $a>0$, $b<0$, $s>0$ for $0<r\le1$ and $C'>0$ throughout the core. Moreover $C''<0$ at $r>0$ there by (2). On $r\ge1$ put $X=1+(r-1)\Theta(1)$ and
$$
           (p_t,p_z,p_\phi)=\frac1{\Theta(1)}(a,b,C'/C)|_{r=1}.
$$
The metric factors $e^U,e^V,C$ are their edge values times $X^{p_t},X^{p_z},X^{p_\phi}$ respectively. This follows by summing the vacuum equations to obtain $\Theta'=-\Theta^2$. The constraint gives
$$
      p_t+n p_z+p_\phi=p_t^2+n p_z^2+p_\phi^2=1 .
$$
In particular $0<p_t<1$, $p_z<0$, $0<p_\phi<1$ and $p_\phi+p_z>0$ on this weak branch. The circumference grows without bound, $C''<0$ and $0<C'<1$ off the axis. In four spacetime dimensions the lateral cylinders have positive outward mean curvature $C'/C+b$. This holds inside too by smallness. Light has finite propagation in the optical metric $e^{-2U}$ times the spatial metric, which is complete because $p_t<1$, and the radial travel time to infinity diverges.

The magnetic flux of the core is
$$
              \Phi=2\pi\int_0^1 BC\,dr
                    =\pi\delta^3\int_0^1 P F_0\,dt>0 .
$$
A smooth axis gauge is $A_\phi=\int_0^r BC\,dr$. Any exterior meridian has holonomy $q\Phi$ in radians on a particle of charge $q$ in the coupling $\exp(iq\int A)$. Reverse both flows to reverse the sign of the flux. To choose its magnitude, replace the radial profiles by those evaluated at $r/\lambda$ and multiply $C$ by $\lambda$, $B$ by $\lambda^{-1}$ and $\rho$ by $\lambda^{-2}$. The equations and specific charge are preserved while $\Phi$ is multiplied by $\lambda$. Zero reading can be realized by a multiple of the phase period, or zero field in the vacuum. Thus one may prescribe any nonzero real flux once and keep a fixed core for all subsequent length tests.

At fixed $\delta,e$ and increasing $\lambda$ the curvature scales as $\lambda^{-2}$, the proper material energy per coordinate longitudinal volume in the core is unchanged, and the magnetic energy scales in the same way as the material energy. The latter energies use the local static frame on a time slice. This continuum construction has neither integral occupation numbers for the counter-rotating matter nor a derivation of noninteracting streams from an arbitrary charged spectrum. Pressureless streams on the same support must be treated as different species with distinct velocities.

The [checks](checks/dust_cylinder.py) test the trace reversal, radial constraint propagation, normalized integral equations, field scale and weak branch.
