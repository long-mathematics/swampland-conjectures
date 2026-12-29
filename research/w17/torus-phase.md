# A D0 loop around the order-five sheet

**29 December 2026.** A calculation of ordinary magnetic fluxes in the parent torus gives a nontrivial phase for the [order-five sheet](rr-link.md). The four contributing images have different integral normals. The normals sum to zero, so there is no massless net D6 charge. Nevertheless a large loop in the external plane reads $4/5$ of a turn. The phase agrees with the abelian character of $m$ on the charge of the point probe. A second calculation expresses the same answer by signed towers of levels.

This is a linear parent calculation with specified orbit and source rules. It supplies the reading of an **undressed** sheet under those rules. The lift of arbitrary interactions, the fate of the unstable branes and a dynamical end with this same exterior are open. In particular an extra singular dressing could change a physical reading.

## 1. What the point measures

Use the [Clifford frame](rr-link.md#2-a-parent-flux-and-one-unfluxed-sheet), with $H(a,b)=\int\operatorname{rev}(a)\wedge b$, $c$ the Clifford action, $R,S$ the vector and spin rotations and $w=J\rho$. Write $\omega=dy^{1234}$ for a point charge on the internal four-torus, with **unit** electric coupling to the parent RR one-form. The seed $b$ of the magnetic sheet is the degree-one form with coefficients $(-1,-1,2,-1)$. The external sheet fills time and three space directions. We use the point against all five images of the sheet, equivalently a projected pair of regular orbits with the common order-five multiplicity divided out. A simultaneous rotation of both members must preserve the relative amplitude for this prescription.

In the ordinary parent description take the degree-one part $n_j$ of $S^j b$. The sign of the normal records orientation. The induced higher form charges do not source the one-form Bianchi identity in this linear model with flat NS background. Each nonzero $n_j$ is primitive and describes a wrapped codimension-one subtorus with its single D6 unit, possibly with internal flux. The remaining image has zero D6 charge. These are the data for a D0 coupling to the magnetic field of D6 branes. For the corresponding uncompactified odd-spin interaction see [Billò et al., (2.20)–(2.24)](https://arxiv.org/pdf/hep-th/9805091v2).

| $j$ | $n_j$ | $n_j\cdot\rho$ | $j n_j\cdot\rho$ |
|---:|---|---:|---:|
| 0 | $(-1,-1,2,-1)$ | $-6$ | $0$ |
| 1 | $(-2,3,-2,0)$ | $-4$ | $-4$ |
| 2 | $(2,0,-1,2)$ | $12$ | $24$ |
| 3 | $(1,-2,1,-1)$ | $-2$ | $-6$ |
| 4 | $(0,0,0,0)$ | $0$ | $0$ |

Here $\rho=(2,0,0,4)^t$ and dots on the covectors of the table mean ordinary evaluation. The sum of the last column is 14. Positions, flat Wilson data and lift phases still have to be included.

## 2. A disk flux with no normal zero mode

First allow arbitrary intercepts $c_j$ for the four nonzero normals. Each source in $\mathbb R^2_X\times T^4$ has $X=0$, $n_j\cdot y=c_j\bmod1$. In units in which the linking flux is one, take a periodic array of unit monopoles in the two external and one normal directions for each image. There is no independent homogeneous flux. An oriented disk of external radius $r$ at fixed $y$ has signed normal distances $\ell_j(l+d_j)$ to the array, where
$$
           d_j=n_j\cdot y-c_j,\quad l\in\mathbb Z,\qquad
           \ell_j=1/|n_j|_{G^{-1}}
$$
for the flat torus metric $G$. For $d\notin\mathbb Z$, define
$$
 P(s,d)=\frac12\sum_{l\in\mathbb Z}
       \left(\operatorname{sgn}(l+d)-
       \frac{l+d}{\sqrt{(l+d)^2+s^2}}\right).
$$
The flux is $\sum_{j=0}^3P(r/\ell_j,d_j)$. Indeed the unit monopole field is the radial inverse-square field divided by $4\pi$. Its normal component integrated on the disk is the signed solid angle divided by $4\pi$, giving each term of this absolutely convergent sum. Individual infinite arrays can have a nonzero average in the normal variable in their field components along the external plane. In the total Bianchi current the zero mode cancels since $\sum_j n_j=0$.

The large disk reading is
$$
                         P(s,d)=\tfrac12-\{d\}+o(1).                \tag{1}
$$
To see this integrate its derivative from $d=1/2$, where the sum vanishes. Between integers the derivative is minus the periodization of $s^2/[2(z^2+s^2)^{3/2}]$. Its integral on the line is one. Its difference as a Riemann sum from that integral is uniformly $O(1/s)$ by the integrated absolute derivative. This also bounds the error of (1) uniformly away from and up to each side of a jump. The two limiting values at an integer agree in turns modulo one. A disk meeting a source requires a displacement or a patch choice. Only the boundary loop is used for the phase.

There is a related spectral interpretation. For the diagonal operator with eigenvalues $l+d$, $1/2-\{d\}$ is its reduced eta invariant modulo one, including the half-kernel term at an integer. For $0<d<1$ the eta function is $\zeta(z,d)-\zeta(z,1-d)$ at $z=0$, using $\zeta(0,a)=1/2-a$. Equivalently each flux summand is the oriented half-solid-angle phase in turns for a two-level Hamiltonian with coefficient vector $(s\cos\varphi,s\sin\varphi,l+d)$ and the corresponding eigenline. For the use of reduced eta in brane Aharonov–Bohm pairings compare [Warren §3](https://arxiv.org/abs/1211.5839v1). We need no interpolation of probes as in [the family index test](five-probe.md) to compute (1). Identifying a signed level model with a full interacting open-string amplitude is a separate step.

## 3. Position, Wilson data and signs

Let $L$ denote the split pairing on the parent vector lattice. For the moment keep $a=\omega$. Define $V_j$ and $W_j$ by
$$
            L(V_j,z)=H(a,c(z)S^j b),\qquad W_j=R^{-j}V_j .           \tag{2}
$$
Thus $V_j=(0,n_j)$, $W_j$ is its preimage in the seed zero-mode lattice, and
$$
                 \sum_j V_j=\sum_j W_j=0.                           \tag{3}
$$
The first sum uses $\sum S^j b=0$. For the second, pair with $z$, conjugate $c(R^jz)$ by $S^j$ and use $\sum S^{-j}a=0$. Both $c(V_j)a$ and $c(W_j)b$ vanish. These are the common closed-string momenta for toroidal gluing. For $j=4$ the common real zero-mode plane has dimension three and (2) vanishes.

Use the ordinary linear torus boundary rule in which the zero-mode coefficients are a character times a sign trivializing the lattice cocycle on the null plane. For definiteness take the sign cocycle $(-1)^{v^t C z}$ with
$$
   C=\sum_{i=0}^4 (R^i)^t
        \begin{pmatrix}0&0\\1&0\end{pmatrix}R^i\bmod 2
$$
in four-by-four blocks. It is invariant under $R$ and gives the required commutator since five is odd. A sign refinement on a null lattice satisfies $Q(v+z)=Q(v)+Q(z)+v^t C z\bmod2$. The restriction is alternating modulo two, so such a refinement exists by choosing it on a basis and using the displayed rule. All other multiplicative choices can be included in the character.

For a point position with character parameter $A$ and a sheet seed with parameter $B$, use the relative intercept convention
$$
 d_j=L(V_j,A)-L(W_j,B)-jL(V_j,w)/5
            +\big(Q_a(V_j)-Q_b(W_j)\big)/2\bmod1 .                 \tag{4}
$$
This follows by evaluating the two zero-mode coefficients on the common generator. The translated image has character parameter $R^jB+jw/5$ and its zero-mode sign is transported by $R^j$. With geometric, unshifted branes the first two terms give the ordinary position difference. The split pairing retains positions and Wilson data after the chiral rotation. We have fixed the lift to have exactly the stated shift. This prescription does not insert an independent phase for a singular sheet dressing.

By (3) the continuous character terms in the sum vanish. The sign sums are determined by
$$
           \sum_j Q_a(V_j)=\sum_{i<j} V_i^t C V_j \pmod2
$$
and the analogous expression for $W$. Both right sides are zero for the table. The four half-integers from (1) sum to an integer. The final phase in turns is therefore
$$
        \Phi(\omega,b)=\frac15\sum_j j L(V_j,w)=\frac{14}{5}
                            \equiv\boxed{\frac45}\pmod1 .            \tag{5}
$$
This calculation explains why the vanishing sum of normals does not suffice to infer screening. The locations of the four arrays are correlated by the affine transformation.

## 4. Generalization in the linear brane model

In addition to the point example one can test all pure integral charges using the following intersection rule. Let $a,b$ be primitive null spinors in opposite parities with $a$ even. Form (2) and let $d_j^{\rm mult}$ be the content of $V_j$, the nonnegative gcd of its eight entries, zero for the zero vector. For $V_j\ne0$ use that many towers (1) on the primitive oriented generator $V_j/d_j^{\rm mult}$, with preimage $W_j/d_j^{\rm mult}$. Assign no phase for the vanishing moment. This is the ordinary point and wrapped-brane rule transported to other linear branes. To understand the prescription, in a point frame a degree-one component with content $d>0$ gives the rank $d$ on the primitive three-torus, and a pure degree-three source has no D6 magnetic coupling to a D0. More generally one must assume transport of amplitudes and orientations to a point frame. The derivation of (5) used only primitive nonzero normals and needed no general multiplicity postulate.

For clarity, the vector in (2) is in both null planes. Clifford multiplication is self-adjoint for $H$ in these conventions. Hence $L(V_j,z)$ vanishes if either $c(z)a=0$ or $c(z)S^jb=0$. Each of these maximal isotropic planes equals its own orthogonal complement. If their intersection has dimension at least two, the moment vanishes. Indeed in an exterior basis in which $a$ is the top form, the common annihilators act by wedging with linearly independent covectors. An odd form annihilated by both has no degree-one component. This last calculation only uses a split frame over the reals.

Since $C$ restricts to an alternating form on each null plane, $Q(dv)=d Q(v)$ modulo two. Thus all formulas on summing the towers use the full $V_j,W_j$ and the total half-period correction is half the residue
$$
           \sum_j d_j^{\rm mult}+
            \sum_{i<j}( V_i^t C V_j+W_i^t C W_j )\pmod2 .           \tag{6}
$$
This residue vanishes identically. Here is a finite proof. Reduce $a,b$ modulo two, retaining precisely the null condition $H(a,a)/2=0\bmod 2$ and similarly for $b$. This quadratic reduction is well defined on residues by evenness. In each parity there are 135 nonzero such vectors by testing the 255 nonzero binary words. A zero vector gives zero trivially. Compute (2) over the binary field. The content contributes one exactly when the resulting vector is nonzero. The [check](checks/torus_phase.py) evaluates (6) on all $135^2$ pairs in each order of parities, finding no nonzero value. This use of binary residues also covers the reduction of any integral lifts.

Put $Z=(1-S)^{-1}$. Equations (2)–(6) and $\sum_{j=0}^4 jS^j=-5 Z$ now give
$$
                  \Phi(a,b)=-H(a,c(w)Z b)\pmod1 .                 \tag{7}
$$
In particular the result is bilinear, allowing additive stacks. The fifth denominator follows also from $5Z$ being integral. For the specified sheet, the [link identities](rr-link.md#5-why-a-link-measurement-still-needs-a-physical-rule) give
$$
 c(w)Z b\equiv c(x)\theta\pmod{L^0},\qquad
             \Phi(a,b)=-H(a,c(Jm)\theta)\pmod1 .
$$
In the theta shear convention the induced electric charge of the seed, modulo perturbative charges, satisfies $q_a\cdot y=H(a,c(Jy)\theta)$ modulo integral periods for $y\in E^*$. Thus the phase agrees with $L_m(q_a)=\exp(-2\pi i m\cdot q_a)$, trivial on $E$ and nontrivial on **every** other coset. For the point itself the bare shear gives, in simple coordinates,
$$
                  q_\omega=(0,1,0,-1)^t/5=-\sigma^2 Q ,
                  \qquad q_\omega\cdot m=1/5 .
$$
The equality uses the [right rotation](symmetry.md) and $Q=m/5$. A physical brane can also carry ordinary perturbative charge. The bare shear need not be its complete momentum or its mass label.

## 5. Physical scope

There are three logically separate inputs here. The array calculation uses the parent linear RR field of each wrapped source. The orbit identification uses the pair prescription, including the absence of extra dressing. Finally, identifying the answer with an abelian reading on the full electric lattice uses the theta-on charge dictionary. For example setting the RR background to zero would remove the argument from the last paragraph of §4, even though the table of images would be unchanged. A discrete RR measurement need not be a continuous gauge charge measurement in a different vacuum.

The calculation gives no suppression of the [open-string instability](instability.md) of a straight regular orbit and no obstruction to other screening prescriptions. Nor does moving a test particle about an infinite sheet produce an endpoint. The class of charges allowed at an end in the link model and the phase of this particular prescribed source now agree by different computations. Deducing the actual magnetic group still requires physical states in the same vacuum.
