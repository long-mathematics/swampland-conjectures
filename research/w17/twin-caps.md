# Finite ends for two charge-changing strands

**Classical result, 29 December 2026.** The cylinder of [the half-turn test](twins.md) admits a finite completion in the two-derivative constraint equations on its double cover. The two fixed strands join smoothly at each end. The quotient has a single asymptotically flat transverse end. A disk in the regular exterior at either tip reads the whole abelian phase, with opposite signs. The middle on the cover remains exactly flat for experiments lasting a fixed fraction of the length, even at fixed cylinder radius. The data can be chosen with ADM mass proportional to length and have no enclosing weakly outer trapped surface on the initial slice.

There are limitations to that statement. The quotient is an orbifold along a closed curve. A quantum completion of the fixed sets and physical availability of the geometry are additional questions. The exterior mass is adjustable, the slice contains past trapped surfaces and the construction does not prove escape to future infinity. The holonomy is a continuous parameter of a family of field configurations. This last freedom also gives a direct test against inferring a discrete charge from a signal alone.

## 1. A long sphere and its double cover

Use the [six-dimensional action](rotating.md#2-six-dimensional-equations) with constant initial dilaton at its asymptotic value, zero scalar velocity, zero two-form data and purely magnetic vector fields. Use two flat spatial spectators $\xi_1,\xi_2$ and quote masses per unit spectator area. The transverse double cover is $\mathbb R_x\times S^2$. On the central interval $|x|<4L$ put
$$
 g_3=dx^2+q_0,\qquad q_0=dz^2+r_0(z)^2 d\varphi^2,\quad
                      \varphi\in\mathbb R/2\pi\mathbb Z .
$$
Here $r_0=R$ on $[-L,L]$, with $L/R\to\infty$ and $R$ fixed large or growing. Attach two identical smooth concave caps of length $O(R)$, with $r_0$ vanishing linearly with unit slope at the poles. For example on each cap at unit scale let the negative derivative increase smoothly from zero to one, constant near both ends. Rescale its argument so its integral is one, then scale the whole cap by $R$. Thus $K_0=-r_0''/r_0\ge0$. The full spatial metric is $g_3+d\xi_1^2+d\xi_2^2$.

Use the involution
$$
                       (x,z,\varphi)\mapsto(-x,z,-\varphi)
$$
combined with the internal action of [the two local lifts](twins.md#2-the-two-local-lifts). On the base the fixed set is the meridian circle in the sphere $x=0$. Its two long sides are at $\varphi=0,\pi$. They run smoothly into one another at the poles, with no change of the order-two isotropy group. In particular neither individual charge-changing line has an isolated end. The two asymptotic ends of the cover are exchanged. The unique spin structure of the transverse cover restricts to the bounding one on the latitude circles in product framing. The spatial rotation has opposite spin signs at the two fixed sides in this framing. For instance lift the angle to the real line with antiperiodic spinors. The reflection fixing $\pi$ uses one extra period compared with the reflection fixing zero. The internal lift squares to the compensating spin sign on spacetime fermions.

## 2. End flux in a regular chart

Fix $t$ in the negative eigenspace of the internal involution $D$, with $t=\alpha,y$ of the half-turn test as examples. For a rotated experiment rotate the action and parameter together. In turns the gauge potential on the cover is
$$
               \mathcal A=t f\,d\varphi/(2\pi),\qquad
               F=\lambda t\,df\wedge d\varphi ,
$$
where $\lambda>0$ is a fixed conversion to canonical fields. Define $b$ by $4\pi b^2=\operatorname{area}(q_0)$, so $b^2=RL+O(R^2)$. Choose an expansion parameter $\kappa>0$ with $\kappa b\to\infty$. For a constant $C$ sufficiently large take
$$
 \begin{aligned}
 a&=R+C\lambda |t|/(\kappa R),& w(x)&=\sqrt{a^2+x^2},\\
 f&=\chi((L-z)/w)\chi((L+z)/w),
 \end{aligned}                                                       \tag{1}
$$
where the smooth increasing cutoff is zero up to $1/4$ and one from $1/2$ onward. Take $a=o(L)$, which holds for the parameter choices below. The potential vanishes near both poles and for $|x|\ge4L$. It extends by zero. Its pullback by the spatial involution equals its transform by $D$. Thus it defines a smooth field on the cover and is compatible with the quotient local system. All ordinary closed periods upstairs vanish. The magnetic Bianchi and electric constraints hold. In particular all products $F^i\wedge F^j$ vanish.

On $x>0$ there is a single vacuum chart. Choose $a\ll X\ll L$ and $0<x_0\ll X$. At $z=L-X$ take the annulus from $x_0$ to $X$, and at $x=X$ go from $z=L-X$ to the north pole using all azimuths. This is a disk after smoothing the corner in the plateau. Its boundary is a loop enclosing both strands. The annulus contributes zero. The polar part gives exactly $-t$ in turns with the orientation of increasing $z$ then $\varphi$. The south disk with consistent sphere orientations gives $+t$. On the north polar part the flux is concentrated at
$$
                          w(X)/4<L-z<w(X)/2 .
$$
In particular the signal is present in the regular exterior at growing distance, with no local abelian magnetic source. A disk trying to fill the same loop through the fixed sets cannot use the same single-valued charge frame.

For the norm convention $|F|^2=F_{ij}\cdot F^{ij}/2$, the derivative bound on (1) gives $|F|\le C_0\lambda |t|/(Rw)$ everywhere. Choose $C$ so $|F|\le\kappa/2$. Integrating over $x>0$ gives
$$
 \int |F|^2\,dV_3=
 \frac{4\pi\lambda^2 |t|^2}{R}
   \left[\int_{1/4}^{1/2}(1+s^2)\chi'(s)^2\,ds\ \log(L/a)+O(1)\right]. \tag{2}
$$
Indeed for $0<x<L$ the two transitions are disjoint. Each uses $s=(L\mp z)/w$, $|ds|^2=(1+s^2x^2/w^2)/w^2$ on its support. Replacing $x^2/w^2$ by one costs only a bounded error after integrating with $dx/w$. The remaining slab has $w\ge L$ and thickness at most $3L$. The logarithmic coefficient per transition is at least $1/(\arctan(1/2)-\arctan(1/4))$ by Cauchy–Schwarz. This is the magnetic energy integral, distinct from the total gravitational mass.

## 3. Solving the constraints with no added material source

Use the sign convention in which the second fundamental form $K$ of the spatial slice is half the future normal derivative of its metric. The constraints in the normalization of §1 are
$$
 \mathcal R+(\operatorname{tr} K)^2-|K|^2=\tfrac12 |F|^2,\qquad
            \operatorname{div}K-d\operatorname{tr}K=0 .
$$
We continue the metric as $dx^2+q(x)$ times the spectators, keeping the area form of $q$ independent of $x$ until it is round. Write $B=q^{-1}q_x/2$ and $K_q$ for Gaussian curvature. Thus $\operatorname{tr}B=0$ and $\mathcal R=2K_q-|B|^2$.

Use the following eigenvalues for $K$ in the $x$, sphere and spectator blocks, respectively,
$$
           A,\qquad h,h,\qquad \kappa/2-h+d,\quad\kappa/2-h-d .
$$
Here $A,h$ depend only on $x$, while $d$ may also vary on the sphere. The trace on each compact transverse leaf including the spectators is exactly $\kappa$. In the normal momentum constraint the shape contribution vanishes since $B$ is trace free and the sphere block is scalar. In the tangential equations spectator derivatives vanish and the sum of the two spectator entries is independent of position on each sphere. This proves the momentum constraint. The Hamiltonian constraint becomes just
$$
         d^2=K_q-\tfrac12 |B|^2+\kappa A+
              \kappa^2/2-h^2-(\kappa/2-h)^2-\tfrac14 |F|^2.           \tag{3}
$$
Initially take $A=h=0$ and the positive square root. The right side is strictly positive by §2. In the flat central plateau $d=\kappa/2$, so just **one** spectator direction is expanding.

To pass to a round sphere use the area coordinate $\mu$ increasing from $-1$ to $1$ with $d\mu=r_0\,dz/b^2$. The sphere metrics have the form
$$
 q=b^2(d\mu^2/p+p\,d\varphi^2),\qquad
 p_0=r_0^2/b^2,\quad p_1=1-\mu^2,\qquad
 K_q=-p_{\mu\mu}/(2b^2),\quad |B|^2=p_x^2/(2p^2).
$$
Interpolate $p$ linearly between $p_0$ and $p_1$ with a smooth parameter $j$ increasing from zero to one over $4L<x<5L$. Both functions have simple zeros with identical slopes at the poles and are concave, so smoothness and $K_q\ge0$ persist. One has $c\le p_1/p_0\le C_1 L/R$. In the caps the ratio is bounded above and below by positive constants from the fixed scaled profile, using the area from the nearer pole. In the cylindrical part $p_0=R^2/b^2$ and $p_1$ is smallest at the two cap joins. Choose $|j'|\le C_2\sqrt{j(1-j)}/L$, for example by squaring the sine of a smooth angle cutoff. For $l=p_1/p_0$,
$$
 \frac{|p_x|}{p}
  \le \frac{C_2}{L}\frac{\sqrt{j(1-j)}|l-1|}{1-j+jl}
  \le\frac{C_2}{2L}\frac{|l-1|}{\sqrt l}=O(1/b).
$$
Consequently (3) stays positive with $A=0$, as $\kappa b\to\infty$. One may change $h$ from zero to $\kappa/2$ in this interval, since the two subtracted squares then sum to at most $\kappa^2/4$.

On the round cylinder let $d$ decrease smoothly from $(1/b^2+\kappa^2/4)^{1/2}$ to zero, using (3) to determine $A$. This gives a constant final collar with
$$
 h=\kappa/2,\qquad A=-\frac{1/b^2+\kappa^2/4}{\kappa},\qquad
 M=\frac b2(1+\kappa^2 b^2/4).                                      \tag{4}
$$
The last quantity will be the Schwarzschild mass parameter.

## 4. The complete vacuum end

Continue with $dx^2+r(x)^2d\Omega^2$ times the two spectators, with spectator entries of $K$ zero and sphere entries $U/r$. Use
$$
             U=\sqrt{2M/r-1+r'^2},\qquad A=(r''-M/r^2)/U .
$$
The expressions agree with (4) on the constant $r=b$ cylinder. Differentiation gives $U'=A r'$ even along the constant piece. This is the momentum equation, and the Hamiltonian equation is the identity $2M=r(1-r'^2+U^2)$ together with the stated $A$. Increase $r'$ smoothly from zero to one over a short enough interval to stay inside $r<2M$. Continue at slope one to $r=3M$. Then choose $U=\sqrt{2M/r}$ times a nonnegative smooth cutoff decreasing to zero by $r=4M$, with $r'=(1-2M/r+U^2)^{1/2}$ and $A=dU/dr$. The end is now exactly the spatial Schwarzschild exterior with zero extrinsic curvature. Reflect to the second end of the cover. The fields and data obey the combined involution throughout.

For example $M=L/2$ is obtained at $\kappa=2\sqrt{L/b-1}/b$ for large $L/R$. Then $\kappa b\to\infty$ and $a=o(L)$. More generally any fixed positive multiple of $L$ works. The freedom to choose $M$ precludes interpreting the coefficient as a derived energy per length of an isolated object.

The outgoing null expansion of the $x$ levels toward either end on its own half is $\kappa>0$ on the area-preserving part and $2(r'+U)/r>0$ on the round extension in outward distance. Compactify the spectators for this test, or take translation invariant surfaces. A smooth compact hypersurface enclosing the middle, lifted to the cover, touches an enclosing level at a largest $|x|$. The spatial mean curvature there with outward normal is at least that of the level, by the local graph comparison. The tangential trace of $K$ agrees. This contradicts weakly nonpositive outward expansion. The argument applies to smooth lifts and in particular to barriers in the regular exterior. Conversely the two future expansions of the early levels on the cover are both positive. The construction uses a past trapped region.

## 5. A signal and a deformation test

On $|x|,|z|<L/2$ the initial data have a flat local development on the cover given by
$$
 -d\tau^2+dx^2+dz^2+R^2d\varphi^2+(1+\kappa\tau)^2d\xi_1^2+d\xi_2^2,
 \qquad \mathcal A=t\,d\varphi/(2\pi).
$$
This follows directly by the Milne change of coordinates in the first spectator and time. The extrinsic curvature at zero is the one in §3. Causal speeds in $x,z$ are bounded by one. Local uniqueness and finite propagation on the smooth double cover give the indicated solution where $|x|+\tau,|z|+\tau<L/2$ for $\tau\ge0$. In particular this statement uses only the source-free bulk equations. In taking the quotient one assumes the orbifold evolution of the cover, with no independent excitation from the fixed sets.

At $x=L/4$, $z=\xi_1=\xi_2=0$ let two ideal massive probes go from $\varphi=0$ to the opposite point with changes $\pm\pi$ in a time $L/8$. For $L>8\pi R$ they follow timelike geodesics, have equal proper times and experience zero Lorentz force. The experiment is in the regular domain even without using propagation across a fixed set. The relative phase of a scalar of charge $q$ is $L_t(q)$ up to orientation. Its dependence on the continuous scale is absent.

There is also a negative result. Replace $t$ by $s t$ with $0\le s\le1$, **keeping the cutoff, the metric, $\kappa$ and $M$ fixed**. Use (3) to change the spectator shear. The square root stays strictly positive wherever the field is changing. This is a smooth path of exact constraint data. It keeps the same two strands and asymptotics, and the measured phase moves continuously to one. There is no topological quantization of this end flux in the cover model. A dynamical selection rule would require further input. The deformation compares initial data. It gives no time evolution or quantum decay rate.

The [checks](checks/twin_caps.py) compute the scalar curvature from the connection and verify the constraints, joins and flux factors. For a complementary source-free control without duality monodromy see [the Maxwell pulse](pulse.md).
