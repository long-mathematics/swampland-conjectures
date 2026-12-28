# A probe convention for the stationary family

For the [two-flux stationary solution](bolt-flux.md), reduction on the free part of the orbits gives a collection of ordinary abelian connections. In a specified two-derivative charge convention their meridian periods give
$$
 \chi_J(x,n_y,w_y)=
        \frac{n_y-(x,\lambda)_I-w_y(\lambda,\lambda)_I/2}{J}\pmod1 .
 \tag{1}
$$
The omitted second momentum, second winding and wrapped-torus singlet have zero coefficient. This is a statement about a **classical gauge sector and a charge convention**. It does not establish the spectrum of permitted probes on a defect or that W17 counts this configuration as an end. All periods below are in turns.

## 1. Reduction of the dual field

Use the covering coordinates with $e_y=dy/(2\pi)$. Write the KK connection along $y$ in the form $e_y-\mathcal B$ with $\mathcal B$ pulled back from the lower space. We allow a time component. Let $a+e_y\sigma$ be the K3 two-form component of $c_3=C_3/q_0$, with $a$ a one-form and $\sigma$ a scalar on the lower space, both valued in the invariant K3 space. Define the horizontal vector potential
$$
                                A_x=a+\mathcal B\sigma .
$$
In these expressions a K3 vector means its parallel representative for the fields of the solution. Set $F=dc_3$, $H=*_{11}G_4/q_0^2$ and choose a local Page primitive
$$
                 dc_6=H+\tfrac12 c_3\wedge F .
$$
Compare [Gabella et al. (3.11)–(3.12)](https://arxiv.org/pdf/1207.3082v2#page=22) and [the six-dimensional relative computation](chl-periods.md). In $\int_X c_6$ use $D\wedge e_y$ for the component with one $y$ leg, external one-form first. Let $\mathcal H$ be the coefficient with $e_y$ last in $\int_X H$. Only the K3 components displayed above contribute to $\int_X c_3\wedge F$. There are no $z$ legs in $\int_X H$ or these components. Write $(\, ,\,)_X$ for K3 integration with wedge products in the indicated order. Then
$$
 \begin{aligned}
 dD&=\mathcal H+\tfrac12\big[(a,d\sigma)_X+(\sigma,da)_X\big],\\
 A_w&=D+\tfrac12(\sigma,A_x)_X,\\
 dA_w&=\mathcal H+(\sigma,dA_x)_X-\tfrac12(\sigma,\sigma)_X\,d\mathcal B .
 \end{aligned} \tag{2}
$$
For example, under an ordinary change $a\mapsto a+d\epsilon$, take $\delta c_6=-d\epsilon\wedge c_3/2$ with its K3 legs understood. Then $\delta D=-(d\epsilon,\sigma)_X/2$ and $A_w$ is unchanged. A change $e_y\mapsto e_y+d\zeta$ of section gives $\mathcal B\mapsto\mathcal B+d\zeta$ and $a\mapsto a-\sigma\,d\zeta$, leaving $A_x,A_w$ unchanged. Equations (2) give a connection with an ordinary gauge-invariant curvature. The Page primitive $D$ alone would miss a scalar term.

For a constant shift $c_3\mapsto c_3+e_y\wedge\Lambda$ take
$$
                  c_6\mapsto c_6-\tfrac12 e_y\wedge\Lambda\wedge c_3 .
$$
This has the required exterior derivative and shifts $D$ by $(\Lambda,a)_X/2$. Consequently
$$
 \begin{split}
 \mathcal B&\mapsto\mathcal B,\qquad
 A_x\mapsto A_x+\Lambda\mathcal B,\\
 A_w&\mapsto A_w+(\Lambda,A_x)_X+
                        \tfrac12(\Lambda,\Lambda)_X\mathcal B .
 \end{split} \tag{3}
$$
These transformations compose by addition and preserve the curvature relations. For coupling
$$
               n_y\mathcal B+(x,A_x)_X+w_y A_w
 \tag{4}
$$
the same potential in the former gauge has labels
$$
    T_\Lambda(x,n_y,w_y)=
       \left(x+w_y\Lambda,\ n_y-(x,\Lambda)_I-w_y(\Lambda,\Lambda)_I/2,\ w_y\right).
 \tag{5}
$$
This preserves $(x,x)_I/2+n_yw_y$. It also fixes the convention for the sign of a Narain plane parameter. In these charge labels gauge shifting the physical Wilson value by $+\Lambda$ changes the plane by $T_{-\Lambda}$.

## 2. Fixing the primitive at an end

Choose the north chart, including the northern corner, a portion of the bolt and an ordinary polar axis out to infinity. The base chart has the topology of the product of two open disks, using $\beta=\phi-Jy$ in the second disk. The cover also includes K3, a $z$ circle and two noncompact directions. The local three-form of [the global flux calculation](bolt-flux.md#3-a-choice-of-global-flux) is smooth here. The closed Page seven-form is exact here by the degree-seven cohomology and has an invariant primitive by averaging over the compact rotations and the free quotient. Equivalently, the K3 integral can be treated on the polar chart alone with time included. Its three-form is independent of $z$ and has no $z$ leg, so an invariant primitive without that leg exists. The ordinary magnetic character used there can be taken with these north potentials. For the transferred part the covering unit connection is trivialized in this chart, so transferring its product with the K3 character gives the indicated smooth form, by summing over lifts.

Let a meridian be the $\phi$ circle at fixed $t,\xi$ and fixed base radial and polar variables. On the outer axis it shrinks, and $\mathcal B,A_x,D$ all have zero limiting period there. Approaching the open bolt from the free locus, $\oint\mathcal B\to1/J$. In contrast, $A_x$ is obtained by evaluating a regular one-form on the horizontal lift, which tends to
$$
                   \partial_\phi+J^{-1}\partial_y|_\phi=0
                        \qquad\text{on the bolt}.
$$
The coefficient $D$ is obtained by evaluating a smooth two-form on the meridian and $y$ directions, which become dependent. Thus $\oint A_x,\oint D,\oint A_w$ all tend to zero **in the regular gauge**. The scalar $\sigma$ has a finite limit on the open bolt. These arguments take limits on a compact subinterval away from either endpoint. They do not use a lower-dimensional smooth extension through the stabilizer.

The gauge at infinity requires $\Lambda=Jm_X+\lambda$ as in [equation (4) of the flux calculation](bolt-flux.md#3-a-choice-of-global-flux). Equation (3) now gives (1). Indeed the difference of the two expressions for the phase with $\Lambda$ and with $\lambda$ is
$$
              -(x,m_X)_I-w_y(\lambda,m_X)_I-Jw_y(m_X,m_X)_I/2 .
$$
This is integral for $x\in I^\vee$, $Nw_y\in\mathbb Z$ and $m_X\in NI$, by evenness. The opposite patch gives the same test with the other orientation. The magnetic surface integral agrees with the change of period by Stokes on the swept annulus, taking the ordinary axis limit before the bolt limit. Thus the representative has been fixed by a disk, without choosing an arbitrary flat period on a punctured cylinder.

The spectator KK connection is zero. Its K3 scalar is zero, and its dual potential as just chosen has zero holonomy. The wrapped-torus vector from $c_3$ vanishes because the latter has no component with both circle legs. In particular the smooth gauge for the term $-\gamma\xi Z M\wedge dz$ gives no such component. Its curvature can have a $d\xi$ leg, which does not contribute on the swept surface at fixed $\xi$.

## 3. Scope and failure tests

The assumption is that the asymptotic particle is labeled by (4), with the analogous spectator couplings, and that these abelian curvatures measure the physical end. For example $w_y$ counts a five-brane on $X$ times the $y$ circle in the covering normalization. The local equations alone do not derive the global chiral five-brane partition function, its lift under large gauge changes, quantum corrections or any spin or rotation response. See [Moore §§4–5](https://arxiv.org/pdf/hep-th/0409158v2#page=7). The calculation isolates the ordinary gauge character. An extra intrinsic phase depending on the state rather than on its charge would not in general be a magnetic character in W17.

There is some tolerance for additional phases. If a putative invisible charge obeys (1) plus phases in a subgroup of fixed finite order $d$ for unbounded $J$ with the same $\lambda$, then $d$ times its numerator divided by $J$ must be integral. This forces the numerator to vanish. Thus the precise finite spin sign alone cannot remove the unbounded-denominator test. A correction also scaling like $1/J$, or a selection rule truncating the allowed $J$, can change it. A finite number of rational characters always kills a multiple of every charge. Even the infinite classical family requires a physical reason why geometries with different additional ordinary magnetic charges count as ends. The KK orbit in the middle is large and the construction has no established limit of a thin defect at fixed endpoint species.
