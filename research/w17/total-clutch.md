# Comparing the full magnetic flux to the exterior character

**29 December 2026.** A zero exterior holonomy need not represent the magnetic charge required at a sheet end. We test both on the **same** Neveu–Schwarz (NS) bundle. One cyclic braid suffices. The argument allows arbitrary integral representatives of the Ramond–Ramond (RR) shear and imposes no restriction on coincidences outside that braid.

Use the [order-five conventions](rr-link.md#2-a-parent-flux-and-one-unfluxed-sheet). Write $A=A_4$, $E=A^*+\mathbb Z\rho/5$, $\Gamma=E^*/5$ and $\Lambda=5E$, so that
$$
                \Lambda\subset E^*\subset A,\qquad
                E^*/\Lambda=\langle[m]\rangle\simeq\mathbb Z/5 .
$$
A total flux in $E^*$ pairs integrally with the perturbative charges. A total flux in $\Lambda$ pairs integrally with **all** electric charges. The exterior character on $\Gamma$ is a separate measurement.

**Claim.** Use the assumptions of §§1–2. Suppose the induced RR sheet label is nonzero and the full magnetic flux $c$ belongs to $E^*\setminus\Lambda$. Then the exterior character $P$ has finite order divisible by five. If $P$ also annihilates $E$, it is exactly $[c]$ in the orientation below. Otherwise invariance of the group of physical readings under the [right rotation](symmetry.md#2-no-bounded-denominator-hypothesis) would suffice to give $[m]$.

The [relative RR calculation](rr-link.md#4-the-physical-sphere) predicts precisely a nonordinary $c$ for a nonzero induced current in its charge model. The new point here is the implication for **the exterior**, allowing arbitrary continuous NS translation on a meridian and any choice of the extended bundle. One must still identify the microscopic current and the bundle to which the relative calculation applies. A flat affine representation alone does not supply that identification.

## 1. Real periods around the strands

Take the disk with five punctures moving over a circle and cycled by one circuit. At a regular fiber the based meridians in boundary order have values
$$
     H_i=g^i H g^{-i},\qquad H=(z,u;T_h),\qquad P=H_0H_1H_2H_3H_4 ,
$$
where $h\in L^1$ is any integral odd form. The linear part $T_h$ sends $(v,a)$ to $(v,a+c(v)h)$, where $c(v)$ denotes Clifford action, distinguished from the flux $c$ by its argument. The boundary longitude has value $g$, with NS linear action $R$ and displacement $w/5=J\rho/5$. Assume flat transport on the punctured family with these values. The cyclic braid in [the mapping torus test](braided-orbits.md#1-a-closed-configuration-without-a-raw-interchange) gives the example used throughout. Its closing condition is $[P,g]=1$, necessary for any such motion by the boundary torus.

Extend the underlying affine NS torus bundle across the punctures, keeping its linear local system, with the identification on the complement as part of the extension. Use this same extension to measure the full flux. We need no extension of the singular flat **connection** across a meridian with nontrivial holonomy. Replace it inside a neighborhood of the braid by a smooth connection, leaving a collar of the outer circle fixed.

Cut open the parameter circle and trivialize the extended bundle over the disk times an interval with its linear frame fixed there. The flat NS connection on the complement is now a closed real vector-valued one-form. Its integrals on the meridians lift their torus translations. These integrals are preserved along a strand by closedness. Basing paths or conjugations do not affect an abelian period. On regluing the ends of the interval there is linear action $R$ and a translation gauge transformation defined on the **whole** disk. The latter contributes no period to any meridian. Thus, with the cyclic convention above, the real periods are $R^i\widehat z$ for a single lift $\widehat z$ of $z$.

Write $N=\sum_{i=0}^4R^i$ and $N\widehat z=Jy$. By Stokes on a filled disk the real integral of the smooth NS curvature in this frame is $Jy$. Another extension changes it by a vector in
$$
                      N\mathbb Z^8=J(5A^*)\subset J\Lambda .
$$
This equality follows from the [norm calculation](rotating-link.md#1-the-two-poles). In particular an independent integer offset at just one of the five strands need not be an allowed change of extension.

Conversely this NS extension condition is consistent for all lifts in the cyclic model. On the cut family use the one-forms
$$
 \frac{1}{2\pi}\,\mathrm d\arg\frac{\xi-p_i(t)}{\xi_0-p_i(t)}
$$
weighted by $R^i\widehat z$, with $\xi$ a disk coordinate, $\xi_0$ the fixed boundary basepoint and $p_i(t)$ the smooth positions. They have the stated periods and vanish along the basepoint path. Glue using the prescribed affine NS longitude. The sum transforms by the linear change of frame on gluing with the same convention for the cyclic permutation. This gives the required flat NS connection by its based holonomy, and the bundle itself extends. An invariant cutoff to zero near the strands gives a smooth filled connection with the same outer collar.

## 2. The relative class of the two disks

Set $Z=(1-S_-)^{-1}$ on odd forms and $\iota(v)=(v,c(v)\theta)$. The [product identity](symmetry.md#3-what-a-pair-of-ordered-readings-would-imply) is linear in the odd shear and gives
$$
                 P=\iota(Jy)+(0,c(J(\rho+y))Zh) .                  \tag{1}
$$
The second term is fixed modulo periods by $S_+$ because $P$ commutes with $g$. Equivalently $c(Jy)h$ is integral, since $c(Jy)$ intertwines the spin actions. For $h\ne0$ this forces $y$ to be rational. Indeed the integer matrix $y\mapsto c(Jy)h$ has full column rank because $c(Jy)^2=-y^2/2$ for the positive $A_4$ metric.

Pure RR fixed translations form the group $A/\Lambda$ of order 25 by [the graph calculation](braided-orbits.md#2-a-return-flux-in-the-original-outer-frame). Choose the southern return flux $v$ in the original frame with $P=\iota(Jv)$ modulo periods. Use that southern connection or another one with the same graph lift up to periods. Its flux uses the same loop orientation as on the northern disk. The oriented total flux, taking the southern disk positive, is therefore
$$
          c=v-y\in A,\qquad
          [c]=(0,c(J(\rho+y))Zh)\quad\text{in the parent torus}.       \tag{2}
$$
The integrality in $A$ follows by comparing the NS coordinates of the two presentations of $P$. Both choices of real lift in (2) change $c$ only by $\Lambda$. The sign of $c$ is fixed so that the undressed $h=b$ gives $[c]=[m]$.

Write $k=(1-S_-)\theta$. Every odd form can be written
$$
                   h=r b+n k+(1-S_-)l,\qquad l\in L^1 .             \tag{3}
$$
The residues $r,n$ are unique modulo five. Indeed the determinant of $1-S_-$ is 25 and adjoining $b,k$ to its image generates the full lattice. By the [regular transfer formula](rr-link.md#3-regular-transfer-and-the-assumptions-behind-it), the induced RR label in that model is nonzero precisely when $r\ne0\bmod5$. In fact $c(w)Zb$ is nonintegral and $c(w)Zk=c(w)\theta$ is integral. We assume $r\ne0\bmod5$ throughout the claim.

## 3. The obstruction

In the graph coordinates
$$
 \pi(a)=(\rho\cdot a,m\cdot a)^t\bmod5,\qquad
 D=\begin{pmatrix}1&4&1&2\\1&1&0&3\end{pmatrix}\pmod5
$$
the class of $(0,c(Ja)Zb)$ is $Da$ for $a\in A$, and the analogous map for $k$ is $\pi(a)$. These follow by multiplying the RR representatives by five and comparing with $c(Ja')t\bmod5$ for $t=5\theta$. In particular $D\rho=\pi(m)=(0,4)^t$ and $\pi(\rho)=0$.

Take any positive integer $d$ with $s=dy\in A$. Multiply (2) by $d$ **before** discarding the integral term from $l$ in (3). Then
$$
          d\pi(c)=d r\pi(m)+(rD+n\pi)s,\qquad
          dP\ \longleftrightarrow\ p=\pi(s)+d\pi(c).               \tag{4}
$$
Write $(a,f)^t=\pi(s)$. Since $c\in E^*$, the first coordinate of $d\pi(c)$ vanishes. Using $(Ds)_1=-a+2f$ gives
$$
           (n-r)a+2rf=0,\qquad
           p_2-\frac{r-n}{2r}p_1=d\,m\cdot c\bmod5.               \tag{5}
$$

If $P$ had order prime to five, take that order as $d$. Then $dv\in\Lambda$, so $dy=d(v-c)\in A$ and $p=0$. The right side of (5) is nonzero since $c\notin\Lambda$. This proves the order claim. It uses no a priori bound on denominators. If $P$ annihilates $E$, then $v\in E^*$ and we can take $d=1$. Now $p_1=0$, so $p=\pi(c)$ as claimed. For the initial label $(r,n)=(1,0)$, the left side of (5) divided by five gives the phase of $dP$ at $Q-3\rho/5$ in turns.

Here is a sharper denominator check. Let $d$ now be the least positive denominator of $y$ in $A$. For $5\nmid d$ the five-primary reading is on the affine line given by (5) after division by $d$ in the field. For $5\mid d$ it has order exactly $5^{1+\operatorname{ord}_5(d)}$. Indeed $s$ is nonzero modulo five and $c(Js)h=0\bmod5$ by closure. If $\pi(s)=0$, then $Ds=0$ by (4). The common kernel is the line of $\delta=(1,2,3,4)^t$. But
$$
             \ker(c(J\delta):L^1/5\to L^0/5)
                       \ \subset\ \operatorname{im}(1-S_-)\bmod5 .
$$
The kernel has dimension four and adjoining it to the image leaves rank six, by the [finite calculation](checks/total_clutch.py). This would contradict (3) with $r\ne0\bmod5$. Hence $dP$ has order five, proving the sharper statement since every annihilator of $P$ is a multiple of $d$.

## 4. Three controls

* The [fivefold example](collision-test.md#4-a-five-way-collision-that-evades-the-argument) uses $h=b$, $y=-\rho$ and $P=0$. With $v=0$ the total class is $[\rho]=0$.
* The [change of frame](braided-orbits.md#4-screening-at-all-ranks-with-a-different-product) at rank one gives $h=b$, $y=(-4,-6,-4,-8)^t$ and $P=0$. Now $\pi(c)=(2,0)^t$, so the flux is **not** integral on the perturbative lattice.
* Take $h=-k$ and $\widehat z=-Jm/5$. Then $y=-m$, $P=0$ and $[c]=[m]$. Here $r=0$. A meridian with nontrivial local shear can have zero induced RR label.

The [script](checks/total_clutch.py) checks (1) on affine bases, the two quotient generators, the norm and radical tests, all three controls, and 15,625 residue combinations for $d=1$. Of the 2,000 with $r\ne0$ and $\pi(c)$ a nonzero multiple of $\pi(m)$, none screens. The examples delimit the assumptions. In particular undetected additions at the core, or the absence of a resolved cyclic orbit in the first place, are physical issues outside the proof.
