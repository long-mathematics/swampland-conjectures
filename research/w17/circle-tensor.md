# Tensor gluing for a localized D4 on the twisted circle

**A relative extension in an integral model.** On a two-sphere times the translated circle, the [D4 jump](circle-frame.md#3-a-primitive-jump) can be localized in a single small ball. The total vector periods away from the ball are integral. The invariant field is spread over the sphere, the noninvariant field can be confined to a thin angular cap, and a loop just outside the cap has the required joint reading. In the ordered differential cup product model below the degree-four tensor source admits a trivialization with zero three-form and with the pure D4 prescription at the ball. There is no additional magnetic source at the ends in the [handle application](circle-geometry.md).

The model includes a specific choice of integral coefficients and of the tensor prescription at the core. The local supergravity equations do not by themselves specify these choices. For the vector-spinor coupling to the ten tensor components see [Bergshoeff, Samtleben and Sezgin (2.15)–(2.16)](https://arxiv.org/pdf/0712.4277v2#page=6). For differential cochains, cup products and the distinction between curvature and global data see [Monnier and Moore §3](https://arxiv.org/pdf/1808.01334v2#page=21). We use an ordinary unshifted abelian product with local coefficients. We make no identification with the complete quantum partition function of self-dual fields.

## 1. Which tensor components have to be tested?

Use the split vector lattice $\Lambda=U\oplus L^0$ of the four-torus, its rotation $G$ at nonzero theta and the charge $p=(x,r_0)$ in the [circle calculation](circle-frame.md). Put $a=(G-1)p=(0,\chi)$. On both parities let $H$ denote the four-torus reversal pairing and write $q(r)=H(r,r)/2$. For $u\in U$ let $N(u)=u^2/2$. Use the tensor lattice $\mathcal D=L^1\oplus\mathbb Z^2$ with norm $q(Y)-ns$ on triples $(Y,n,s)$. The integral quadratic map is
$$
          Q(u,r)=(c(u)r,N(u),q(r)).
$$
Clifford multiplication is **self-adjoint** between the two reversal pairings. Thus $q(c(u)r)=N(u)q(r)$, so the image is null. Under the vector shear $r\mapsto r+c(u)h$ it transforms by
$$
 B_h(Y,n,s)=(Y+nh,n,s+H(Y,h)+nq(h)).
$$
Consequently its integral monodromy is $D=B_k(S_-\oplus1\oplus1)$, with $k=(1-S)\theta$. In particular $Q(a)=0$ since $\chi$ is decomposable. The invariant projection can be taken to be
$$
              \pi(Y,n,s)=(n,5s-H(t,Y)+n),\qquad t=5\theta .
$$
Indeed its second component is five times the last component after applying $B_{-\theta}$, using $q(t)=5$. The two rows are primitive together since $H(t,\cdot)$ is primitive. The Smith factors of $1-D$ are eight ones and two zeros, and $\pi D=\pi$. Hence $\pi$ induces an isomorphism $\mathcal D/(1-D)\mathcal D\to\mathbb Z^2$ and the analogous isomorphism on the coinvariants of $\mathcal D_{\mathbb R}/\mathcal D$. This last fact also follows by right exactness of tensoring the cokernel with $\mathbb R/\mathbb Z$.

## 2. An integral ordered product

Polarization $Q(v+w)-Q(v)-Q(w)$ defines a symmetric bilinear map $P_Q$. We want an equivariant integral bilinear map $B$ with $B(v,v)=Q(v)$ and
$$
                   \pi B(p,a)=\pi B(a,p)=0.                          \tag{1}
$$
The sum vanishes automatically by applying $\pi$ to $Q(Gp)-Q(p)-Q(a)$. The individual equalities simplify the cochain gluing. Dividing a symmetric form by two could lose integral data.

Here is one explicit choice. Write $u=(u_{\rm v},u_{\rm c})$ in vector and covector components. In the increasing mask basis let $H_>$ be the strictly upper triangular part of the even pairing. Define
$$
 \begin{aligned}
 B_0((u,r),(v,b))=\big(&c(u)b,\ u_{\rm v}\cdot v_{\rm c},\\
               &r^tH_> b+4(r_{24} b_{34}-r_{34}b_{24})\big),\\
 B(v,w)&=\sum_{j=0}^4D^{-j}B_0(G^jv,G^jw)-2P_Q(v,w).
 \end{aligned}
$$
Here $r_{ij}$ labels the coefficient of $dy^{ij}$. The diagonal of the sum is $5Q$ and $2P_Q$ has diagonal $4Q$. Equivariance follows by cycling the sum. Before including the alternating correction the two entries of $\pi B(p,a)$ are $(0,-20)$. The sum of the five alternating minors on the rotated pair is one, hence the correction adds $(0,20)$. This gives (1), and $\pi B(p,p)=(-2,-5)$. The [integral checks](checks/circle_tensor.py) test the full bilinear map, tensor quotient and universal quadratic identity.

## 3. The connection on the punctured product

Use $0\le y\le Y$ for a circle interval with endpoints identified by $G$. Orient the circle so the jump lies at an interior point $y_0$. Let $\theta_s,\phi$ denote polar angle and azimuth on the sphere, and put $\alpha=d\phi/(2\pi)$. Choose smooth cumulative functions $A,V$ increasing from zero to one, constant near both poles. Take $dA$ supported in a fixed annulus away from both poles and $dV$ supported in a tiny northern cap. The two unit-period forms and global one-form
$$
            \omega=dA\wedge\alpha,\qquad v=dV\wedge\alpha,\qquad
            C=(V-A)\alpha
$$
satisfy $dC=v-\omega$. Let $b(y)$ step smoothly from zero to one near $y_0$, and $t_1(y)$ do the same strictly later. Choose a ball about $(N,y_0)$ containing the support of $b' dy\wedge v$ in its interior, small enough that $A=t_1=0$ near it. Delete the interior of this ball and denote the compact remainder by $\Sigma$.

A reference curvature on the interval is
$$
                   F_0=p\,\omega+a\big(b v-d(t_1 C)\big).             \tag{2}
$$
It goes from $p\omega$ to $(p+a)\omega=Gp\,\omega$. On the complement it can be represented by $p\check L+a\check M$ where $\check L$ is the pullback of a line bundle with curvature $\omega$, trivialized in the north, and $\check M$ has curvature $b v-d(t_1 C)$. Indeed after cutting the circle the complement has two generating spheres, a bottom sphere and a sphere linking the ball. The latter line has periods zero and one. At the bottom use the trivial line and at the top identify it with $\check L$. These identifications exist with connection since the curvatures agree there and the two-sphere has no flat ambiguity. The gluing gives a connection with lattice $\Lambda$ twisted by $G$. Near the ball only $a\check M$ is present.

## 4. The relative tensor class

For a degree-two differential cocycle $\check F$ use the tensor source $B(\check F\cup\check F)$, meaning the ordered cup product paired by $B$. Near the ball in (2) this is zero as a cochain in the pure $a$ presentation since $B(a,a)=0$. Use that zero as the chosen boundary trivialization. The source on $\Sigma$ is flat by dimension. Its relative class lies in
$$
 H^3(\Sigma,\partial\Sigma;\mathcal D_{\mathbb R}/\mathcal D)
      \simeq (\mathcal D_{\mathbb R}/\mathcal D)_{D}.
$$
The last group is the coinvariant torus by oriented duality with local coefficients. Therefore projection by $\pi$ suffices.

By (1) the projected cochain for (2) reduces to $\pi Q(p)\,\check L\cup\check L$. To see the gluing explicitly, use compatible representatives with $\check M$ zero in the lower collar and equal to $\check L$ in the upper one, using the specified identifications. The two expressions on the cut then agree under $G$ for the vector and under $D$ for its tensor product. No interchange of differential cochain factors is needed. The surviving product comes from the sphere relative to a trivialized northern disk. It represents zero since the relative curvature is zero and $H^3(S^2,\mathrm{disk};\mathbb R/\mathbb Z)=0$. This proves relative triviality. In the differential cochain convention a trivialization can be taken with vanishing three-form, extending the specified boundary one.

## 5. Moving the noninvariant flux into the cap

Write $\bar p=Pp$ for the invariant average. Let $U_*$ agree with $V$ on the angular part of the ball and a collar, then fall smoothly to zero inside a slightly larger cap. Take $\ell(y)=1$ near the ball and zero near the ends of the interval. Add to the connection in (2) the globally twisted one-form
$$
             \eta=(p-\bar p+a t_1)C-(p-\bar p)\ell U_*\alpha .
$$
It is zero on the collar, and the two interval-end values match by $G$. The new curvature is
$$
 F=\bar p\,\omega+(p-\bar p+a b)v
                     -(p-\bar p)d(\ell U_*\alpha).                    \tag{3}
$$
All terms have the common angular leg $\alpha$. Along the straight interpolation the transgression vanishes, since every product of $\eta$ with either curvature is zero. Equivalently, on $\Sigma$ times the interpolation interval the four-form curvature of the tensor product is identically zero and its boundary trivialization stays fixed. The same relative result holds for (3).

Off the regulated source the vector periods are integral in the twisted lattice. Across the ball $dF=a\,b' dy\wedge v$ in the regulated description. The noninvariant components in (3) are supported entirely in the larger cap, since $Pa=0$. On a loop encircling this cap but inside the fixed annulus, the exterior disk integral fixes the reading to $-\bar p$ in turns, modulo the parent lattice. The loop can be chosen even in the seam slice. The only relative prescription used for the **vector** connection is the ordinary integral D4 magnetic source at the small ball. In the [spatial application](circle-geometry.md) all the data pull back, including the tensor trivialization.

An additional discrete tensor term, different source trivialization, anomalous descent of the duality or a change of the regulator to a physical brane has not been excluded. The choice of $B$ demonstrates consistency in the stated model. It does not derive the microscopic differential operation from string theory.
