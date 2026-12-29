# How far behind an outgoing ray can a signal start?

**29 December 2026.** In a weak spherical Einstein-scalar comparison spacetime the error in a planar light-front test can be taken **quadratic** in the radius of the initial point near the origin. This refinement of [the angular comparison](spin-escape.md#3-a-bound-on-angular-catch-up) allows a curved region of disagreement. The estimate is uniform as the retarded gap of the outgoing ray goes to zero.

Use the comparison data and (2) of [the two-receiver test](spin-escape.md#2-the-exterior-triangle), including $\Psi_0=1+\lambda U(\rho)$ with small $\lambda>0$. All coordinates in this note use divided lengths. Orient the $Y$ axis toward the intended detector. On the initial slice $\rho$ denotes Euclidean radius and $R_i=\rho\Psi_0^{8/7}$ Einstein area radius. Put $u=-R_i$, $v=R_i$ there. Consider an outgoing radial geodesic at the positive $Y$ direction with $u=-a$, $a>0$.

**Bound.** If a future causal curve from an initial point reaches this geodesic, then
$$
                Y\ \ge\ (1-C\lambda)a-C\lambda\rho^2 .            \tag{1}
$$
The constant is independent of $a$, the observation radius and the choice of point. The same conclusion holds for the lifted spacetime. One may multiply the comparison metric by a fixed constant, using the same coordinates.

## 1. Uniform comparison at small radius

Write $l=r_v$, $\nu=r_u$, $m$ for the Hawking mass and $\Omega$ for the double-null lapse. The initial mass satisfies
$$
                   0\le m_i(v)\le C\lambda\min(v^3,1).
$$
Indeed $1-2m_i/r=(1+(8/7)\rho\partial_\rho\log\Psi_0)^2$ with $U=C_2-\rho^2$ near zero and a $1/\rho$ tail. On the whole open triangle $v\ge-u>0$,
$$
 |2l-1|+|-2\nu-1|+|\Omega-1|
      +\left|\frac{2r}{v-u}-1\right|
           \ \le C\lambda\min(v^2,1).                             \tag{2}
$$
To prove this, first truncate at $-u\ge b>0$ and bootstrap $r\ge v/3$, $l>0$, $\nu<0$, $1-2m/r>0$. Monotonicity gives $0\le m(u,v)\le m_i(v)$, so $2m/r\le C\lambda\min(v^2,1)$. The integral of the logarithmic equation for $l$ at fixed $v$ costs at most $C m_i(v)/v$. For $-\nu$ at fixed $u$ the integral costs at most
$$
        C\lambda\int_{-u}^v\frac{\min(y^3,1)}{y^2}\,dy
                          \le C'\lambda\min(v^2,1),
$$
using $l\le1/2$. Both rates have initial magnitude $1/2$. The rate bounds give (2) by the algebraic formula for $\Omega$ and integration of $l$. They improve the bootstrap strictly for a fixed smallness threshold on $\lambda$ independent of $b$. Continuation on finite truncated triangles is [as before](spin-escape.md#2-the-exterior-triangle). Taking all positive $b$ establishes the result. Each radial ray with $a>0$ has infinite affine length and the internal metric tends to its vacuum value by that same argument.

## 2. A corrected angular estimate

A curve from the initial slice to $u=-a$ has nondecreasing $u,v$ and stays in $v\ge-u\ge a$. Write $s=v+a$, $w=-u-a$, so $0\le w\le s$. At differentiability points the spherical distance element satisfies
$$
             |d\omega|\le\frac{\Omega}{r}\sqrt{du\,dv}.
$$
Consider
$$
       F=2\arctan\sqrt{w/s}
                        +E\frac{\sqrt{sw}}{1+s},\qquad E=K\lambda .
$$
This function vanishes at the ray. On $w>0$ its two null derivatives are negative for $E$ small. Direct multiplication gives
$$
 (s+w)^2 F_w(-F_s)=1+
       E\frac{s(s+w)}{(1+s)^2}
       +E^2\frac{(s-1)(s+w)^2}{4(1+s)^3}.
$$
The possible adverse term is at most $E/2$ times the linear gain, since $w\le s$. That gain is at least $(E/4)\min(v^2,1)$. First fix $K$ large, then take $\lambda$ small. Equation (2) implies
$$
                F_u F_v\ge\frac{\Omega^2}{4r^2}.
$$
It follows that $|d\omega|\le-dF$ along the curve. This integrates up to the boundary by continuity. Motion along $u=-a$ itself has no angular component.

At the initial point $s=R_i+a$, $w=R_i-a$. Hence the angle to the detector direction is at most
$$
    \arccos(a/R_i)+ K\lambda
                 \frac{\sqrt{R_i^2-a^2}}{1+R_i+a}.
$$
The cosine is 1-Lipschitz. Multiplying its resulting lower bound by $\rho$, and using $\rho/R_i=1+O(\lambda)$, proves (1). The correction to the old estimate is small at the **starting** point even though the ray goes through the entire exterior.

## 3. A bent cylinder that stays out of causal contact

In a Euclidean chart around the axis choose $k_0=K_0\lambda$ where $K_0$ is a sufficiently large fixed constant. Define
$$
 \begin{split}
      X_1 &= r_\perp\sin\phi,\\
      Y   &= (\cos(k_0 z)-1)/k_0+r_\perp\cos\phi\cos(k_0 z),\\
      Z   &= \sin(k_0 z)/k_0+r_\perp\cos\phi\sin(k_0 z).
 \end{split}                                                        \tag{3}
$$
The axis bends away from positive $Y$. Here $r_\perp$ is distance from this axis in its normal plane, distinct from the area radius. On $0\le r_\perp\le2$, $|z|\le3$ the map is a regular tubular coordinate system for small $k_0$, with the usual polar identification at zero. The Euclidean metric is
$$
       dr_\perp^2+r_\perp^2d\phi^2+(1+k_0 r_\perp\cos\phi)^2dz^2 .
$$
For $\rho^2=X_1^2+Y^2+Z^2$ we have $\rho^2\le 2(r_\perp^2+z^2)$ there. If $\cos\phi\le-1/2$, then
$$
         Y\le -k_0 z^2/3-r_\perp/3 .
$$
On $r_\perp\le e$ with arbitrary angle one has $Y\le -k_0z^2/3+e$. Choose $K_0>12(C+1)$ in terms of (1), then $\lambda$ sufficiently small. Both sets violate (1) if $e<a/8$ and $e<1$. In particular **a whole escape ray** is determined by common data if these sets contain the entire disagreement and there is a small buffer. A slightly wider angular sector or tube can be included by keeping strict margins.

[Checks](checks/bent_light.py) verify the derivative identity, normalization of the angular term, bent coordinates and the timing margin used in the [single-receiver experiment](bent-signal.md).
