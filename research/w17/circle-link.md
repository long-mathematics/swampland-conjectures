# A localized jump and an end pair in the circle description

**Theorem in a free abelian model with prescribed magnetic currents.** For the [integral jump](circle-frame.md#3-a-primitive-jump), the ends have opposite invariant Coulomb charges $\pm\iota(x)$. The localized transverse flux reads $-\iota(x)$ modulo parent periods on a meridian between them. For a fixed transverse regulator the minimum field energy has an explicit positive coefficient of length, a finite end term and an attractive Coulomb correction. The derivative tends to that same positive coefficient. The calculation does not require a five-cut multiplication rule.

Here the twist and the **parent sources** are inputs. The fields minimize energy with those sources fixed. This result does not give a free-energy minimum under a physical change of source, an allowed string junction, or control in the six-dimensional limit. For the general mechanism of fractional magnetic charges after circle reduction see [Etheredge et al. §3](https://arxiv.org/pdf/2502.14951v1) and [Reece and Rudelius §2.2](https://arxiv.org/pdf/2603.04494v1).

## 1. The integer network

Take the 16-dimensional parent lattice $\Lambda$ and $G$ of [the companion calculation](circle-frame.md). Use a positive kinetic inner product preserved by $G$, available by averaging. Set
$$
 P=\tfrac15\sum_{i=0}^4G^i,\qquad
 a=(G-1)p=(0,\chi),\qquad \bar p=Pp=\iota(x).
$$
The ordinary invariant periods are $\Lambda^G=\iota(J\,5E)$ in the [original conventions](rr-link.md#4-the-physical-sphere). In fact an invariant vector must be on the graph, with NS component $Jy$ integral, and the extra condition is $c(Jy)t=0\bmod 5$. Equivalently the restricted characters of the parent vector torus have lattice $\Gamma$ since the invariant sublattice is primitive. This statement concerns the four invariant directions of the parent. The compactification has other gauge fields as well.

Use a spectator direction along the magnetic ends, suppressed below, and the spatial product $\mathbb R^2_X\times\mathbb R_z\times S^1_y$ of transverse coordinates. Take circumference $Y$ with monodromy $G$. On the $5Y$ cover define $p(y)=G^i p$ on $iY<y<(i+1)Y$. Put $\mathbf 1_L=\mathbf 1_{(0,L)}(z)$ and let $h(X)$ be the transverse delta function. The magnetic current is
$$
 J_y=h(X)\,\partial_z\mathbf 1_L\,p(y),\qquad
 J_z=-h(X)\,\mathbf 1_L\,\partial_y p(y),\qquad J_X=0 .               \tag{1}
$$
Thus the two circular ends wrap with opposite charges. On the seam at $y=(i+1)Y$ the connecting leg carries the jump $G^i a$ up to orientation. The divergence vanishes distributionally. In particular this is integral conservation at each vertex. There is no continuous density of fractional magnetic sources on the cover.

One can see quantization on the complement without assuming that every period test descends from the cover. The spatial product retracts to the circle and has vanishing second and third cohomology with the local coefficients $\Lambda$. In the exact sequence for the complement of the graph the second cohomology of the complement is therefore the degree-three cohomology supported on the graph. A transverse linking sphere to each edge gives its integer label in the transported lattice. At a vertex the small three-sphere with the incident directions deleted imposes exactly the signed sum relation. Equivalently these are the one-cycles on the graph by duality with supports. This gives an integral class with the labels in (1). A flat addition cannot change a meridian bounding a disk disjoint from the graph.

## 2. A reading fixed by conservation

Normalize fluxes in turns. Use $dF=-*J$ with the orientation $(X_1,X_2,z,y)$, and minimize $\tfrac12\int|F|^2$ per spectator measure over one period. For the energy calculation replace $h$ by a fixed smooth compactly supported transverse density of integral one, with support radius $b$. This smears (1) only in the $X$ plane. The exterior label test still uses cycles enclosing the whole regulated source. The minimizer is
$$
                   F=d^\dagger\Delta^{-1}(-*J),
$$
where $\Delta$ is the nonnegative Hodge Laplacian. One can construct it by Fourier transform on the cover. Closedness of $-*J$ gives the prescribed differential, and the minimizer is orthogonal to every closed square-integrable perturbation. The norm estimate in §3 shows finite energy for the regulated data.

Projection by $P$ leaves just the two smeared point charges $\bar p,-\bar p$ in three transverse dimensions, with fields independent of $y$. In the point limit these are the ordinary Coulomb fields. To isolate the middle, first replace $\mathbf 1_L$ by one on the entire axis. The invariant field then vanishes. Integrate $dF$ over the transverse disk times $[y,y+Y]$ with $0<y<Y$. Increasing the radius to infinity gives
$$
             (G-1)\Phi=a,\qquad P\Phi=0,\qquad
             \Phi=\int_{\mathbb R^2_X}F_{12}\,d^2X=p-\bar p .
$$
The cylindrical side integral vanishes by the positive Fourier gap in the nonconstant modes. The disk at fixed $y$ misses the seam. Hence the meridian reads **$-\bar p$ modulo $\Lambda$**, using integrality of $p$. It is immaterial which integral solution of the jump was chosen, since they differ by an invariant period. A translation of the parent vector torus canceling this phase requires additional data, such as invariant flux or a further singularity. It cannot be an independently chosen flat holonomy on this disk.

For the finite segment the same phase is obtained in a limit with $Y,b$ fixed, $R\to\infty$ and $R/L\to0$, at $z=L/2$. Here $R$ denotes the radius of the meridian. An explicit estimate follows below.
## 3. Energy and force for fixed sources

Let $\omega_n=2\pi n/(5Y)$, $p_n$ the Fourier coefficients of $p(y)$ on the cover with the mean normalization, and $\hat h(k)$ the transform with phase $e^{-ik\cdot X}$. Write $K=|k|$, $s_n=\sqrt{K^2+\omega_n^2}$. With $l$ the momentum along $z$, the squared norm of the Fourier source has the factor
$$
                  (l^2+\omega_n^2)|\widehat{\mathbf 1_L}(l)|^2 .
$$
There is no cross term between the two perpendicular currents. The inverse Laplacian then yields the exact minimum energy
$$
 \mathcal E(L)=\frac Y2\sum_n |p_n|^2
    \int\frac{d^2k}{(2\pi)^2}|\hat h(k)|^2
    \left[\frac{\omega_n^2}{s_n^2}L+
          \frac{K^2}{s_n^3}(1-e^{-s_n L})\right] .                   \tag{2}
$$
Indeed the inverse $l$ transform of $1/(l^2+s_n^2)$ is $e^{-s_n|z|}/(2s_n)$. Integrating it over the square $(0,L)^2$ gives $L/s_n^2-(1-e^{-s_n L})/s_n^3$. Use $(l^2+\omega_n^2)/(l^2+s_n^2)=1-K^2/(l^2+s_n^2)$. The prefactor is $Y/2$ because only one fifth of the cover energy is counted.

Let $\mathcal T$ be the integrated coefficient of $L$ in (2) and $C$ the integrated second term with its exponential set to zero. The first integrand factor is bounded by one and the second by $1/K$, locally integrable in two dimensions. Both constants are finite by Parseval and the regulator, and $\mathcal T>0$ since $p(y)$ is nonconstant. It is also the energy per unit length of the infinite middle. Direct differentiation gives
$$
 \begin{aligned}
 \mathcal E(L)&=\mathcal T L+C-
       \frac{Y|\bar p|^2}{4\pi L}+O(L^{-3})+O(e^{-2\pi L/(5Y)}),\\
 \mathcal E'(L)&=\mathcal T+
       \frac{Y|\bar p|^2}{4\pi L^2}+O(L^{-4})+O(e^{-2\pi L/(5Y)}).
 \end{aligned}
$$
For the mean mode this uses $|\hat h(k)|^2=1+O(K^2)$ at zero, and for the rest the spectral gap. The derivative is strictly above $\mathcal T$ and decreases to it. The terms linear and constant in (2) depend on the shape of the regulated source. No gravitational term or bare brane tension has been included.

## 4. The middle of a finite pair

The $12$ component of $F$ has Fourier multiplier $(l^2+\omega_n^2)/(l^2+s_n^2)$ on $\hat h p_n\widehat{\mathbf 1_L}$, from the two derivatives in the current and the codifferential. At the midpoint its transverse transform is
$$
     \hat h(k)p_n
            \left(\frac{\omega_n^2}{s_n^2}
                 +\frac{K^2}{s_n^2}e^{-s_n L/2}\right).              \tag{3}
$$
For $n=0$ the bracket is $e^{-K L/2}$. Its disk integral is $O(R^2/L^2)$ using the absolute Fourier integral. The nonzero-mode exponential terms have disk integral bounded by $C R^2 e^{-\pi L/(5Y)}$ for $L\ge Y$, by summing the exponentials and using $\hat h\in L^1$.

The first term of (3) at $n\ne0$ is the infinite-middle solution. Inverting the transverse transform gives convolution with the positive kernel of $\omega_n^2/(-\Delta_X+\omega_n^2)$, of total mass one. Its mass beyond radius $d$ is
$$
 \int_0^\infty\omega_n^2 e^{-\omega_n^2 v-d^2/(4v)}\,dv
              \le 2 e^{-|\omega_n| d/\sqrt2}.
$$
This follows by the heat kernel representation and the arithmetic-geometric mean bound on half the mass term and the distance term. Applying the same representation with a spatial derivative gives exponential decay of the mixed components away from the source, justifying the side limit in §2. For example the derivative of the heat kernel is bounded by $C v^{-3/2}e^{-d^2/(8v)}$ at distances at least $d$, with a further multiplier $|\omega_n|$ in the mixed component.

For $d=R-b\gg Y$, summing the tails is absolutely convergent. The integral over the full plane uses $\sum_{n\ne0}p_n e^{i\omega_n y}=p(y)-\bar p$ at each point off the seam, with symmetric partial sums. This establishes the finite meridian limit and the uniform exponential tail away from the core. It does not exchange an absolutely divergent sum of step-function coefficients with a distribution at the seam.

The [checks](checks/circle_link.py) verify the signs of the flux kernel, a direct eigenmode summation, a compact-source tail test and the energy derivative. A separate [27-coordinate affine audit](circle-product.md) tests the additional translation that a four-vector reading would miss. The principal remaining question is the microscopic status of (1), including motion and possible decay of the sources. A prescribed magnetic network can pass these field tests whether or not the full theory admits its vertices.
