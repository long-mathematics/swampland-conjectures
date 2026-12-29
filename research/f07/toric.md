# A weighted factorization used for the two extra parameters

This is the algebraic certificate for [the dimension calculation](ten.md).
The auxiliary variable $H$ has weight two. Keeping it independent is
important. Setting $H=0$ would miss a necessary term of weight six.

## 1. Identity

Let $w$ be a primitive cube root of unity. Put
$$
\begin{aligned}
 \mathcal B(x,y,z)&=\frac{2+w}{9}\big[
   (x+y+z)(3U^2+H)+3wU(xy+yz+zx)\\
   &\qquad+w^2(x^2y+y^2z+z^2x)-3xyz
               -3(2w+1)U^3-3wUH\big].
\end{aligned}
$$
This notation suppresses $U,H$. Use independent linear variables
$P,Q,R,U$ and parameters $k,l,d,h$ near zero, **local to this note**.
With $z_0=1+d,\ \nu=1/2+h$, set
$$
\begin{aligned}
 S&=U^3+UH-3PQR,\qquad a=3k,\qquad b=-3wlz_0^2,\\
 A&=a\,\mathcal B(P/k,(1-w)kQ,(2+w)R),\\
 B&=b\,\mathcal B(Q/(lz_0),-(1+2w)lP,(1+2w)z_0R).
\end{aligned}
$$
Both cubics extend polynomially, as is clear term by term. Write
$$
 \mathcal D=(S+\nu(aB+bA))^2-4\nu(1+\nu ab)AB+
                      \frac4{27}(1+\nu ab)H^3 .
$$

The [table](toric.txt.gz) gives a scalar $D$, a weighted cubic $J$,
and an ordinary cubic $C$ in eleven formal coordinates. For
$$
 M=(U^2,RU,R^2,QU,QR,Q^2,PU,PR,PQ,P^2,H)
$$
the identity is
$$
 D\mathcal D=J^2-2C(M).
$$
Moreover $D(0)=1$, $J|_0=S-2(U-R)^3$ and $C(M)$ is a product of
three weighted quadrics, holomorphic in the parameters. The factors
at zero, indexed by $t=1,w,w^2$, are
$$
 PQ+U(R-U)-tR(U-R)+t^2(U-R)^2-\frac{1+t^2}{3}H .
$$
Here and below the subscript zero sets only the parameters to zero.

## 2. How to check it

Run the following command from the root with Python 3, NumPy and SymPy.

~~~sh
python3 research/f07/toric.py
~~~

A line of the compressed text file is seven decimal integers
$i,a_1,a_2,a_3,a_4,x,y$. The coefficient is
$(x+yw)k^{a_1}l^{a_2}d^{a_3}h^{a_4}$. Index zero gives $9D$.
Indices 1 through 24 give $6J$ with exponent tuples in $P,Q,R,U,H$
ordered by increasing $H$ exponent, then increasing $P,Q,R$ exponents
in lexicographic order. The $U$ exponent follows by weight. Indices
25 through 310 give $243C$ in the order of lexicographic nondecreasing
triples of indices from 0 through 10. Absent entries are zero.

The program computes $972\mathcal D$ over the integers using $3A,3B$
and $1+2h$, and compares **all coefficients** of
$$
 (9D)(972\mathcal D)-243(6J)^2+72(243C(M))
$$
after reduction modulo $w^2+w+1$. It checks the central values over the
same ring, keeping the eleven formal coordinates independent for $C$.

## 3. Splitting

In the eleven formal coordinates take the third derivative tensor of
$243C$. Flatten it with rows indexed by a single coordinate and columns
by unordered pairs with repetition. Use axes $(8,1,10)$ in that order,
representing $PQ,RU,H$. The pivot uses these rows and the columns pairing
8 with each of the same axes. The checker proves the following facts.

* The pivot and the value at $o$ are nonzero at the center, where $o$
  is the unit vector on axis 8.
* Every four-rowed minor bordering that pivot vanishes.
* For the restriction $c$ to the three axes and its Hessian determinant
  $K$, one has $c(o)K(x)=K(o)c(x)$.

As in [the three-conic argument, §3](conics.md), the rank-three
flattening makes the cubic a pullback of $c$ by a linear projection,
defined analytically by that pivot. The Hessian identity forces $c$
to split over the complex numbers. In detail, a repeated factor would
make it binary, contradicting $K(o)\ne0$. At a smooth point of the
reduced plane cubic use coordinates with point $(0,0,1)$ and tangent
$y=0$. Euler's identity gives the last Hessian row $(0,2c_y,0)$ there.
Thus $c_{xx}=0$ and the map to the tangent line has zero differential.
It is constant on each component in characteristic zero, so every
component is a line. One can label the three lines holomorphically by
intersecting with a fixed general line and using the three tangents.
Lifting and absorbing a scalar into one factor gives the assertion.

## 4. Exactness of the split tests

Under $(P,Q,k,l)\mapsto(tP,Q/t,tk,l/t)$ each term has weight zero,
including when each of the eleven coordinates is transformed by the
weight of the corresponding monomial. The row check in the program
verifies this separately for every entry. The three pivot axes have
weight zero. It suffices to verify the split tests at $k=1$ since
all $k\ne0$ follow by invertible diagonal changes and the resulting
polynomial identities extend to $k=0$.

At $k=1$ the degree bounds in $(l,d,h)$ are $(9,9,3)$ for $243C$ and
$(36,36,12)$ for the quartic tests on its coefficients. The checker
uses the full grid of consecutive integers starting at zero of sizes
$37,37,13$. It computes the bordered minors using the adjugate, with
no division. The ten points $(1,s,t)$ with $s,t\ge0$ integral and
$s+t\le3$ determine the ternary cubic identity by successive univariate
interpolation. The program evaluates $6c$ there by contracting its
Hessian with the sample vector twice.

The sum of absolute integer entries for $243C$ is below $2^{39}$,
which bounds the coefficient norm in the complex embedding with
$|w|=1$. The bound is submultiplicative. A third derivative has norm
at most $6\cdot2^{39}$ and each entry of the ternary Hessian at most
$18\cdot2^{39}$. Thus the minors and Hessian identities have norms below
$2^{180}$, using 24 products for a minor and at most
$2\cdot 6\cdot18^3(2^{39})^4$ for the unscaled Hessian test.
The checker verifies primality and distinctness of the seven primes,
each above $2^{27}$, and tests both distinct third roots other than one
at each prime. Both integer coordinates of a coefficient must therefore
be divisible by a product above $2^{189}$. Every nonzero Eisenstein
integer has absolute value at least one. The bounds prove exact vanishing.

The modular calculations use signed 64-bit arithmetic. Each prime is
below $2^{28}$. The initial table entries are smaller than $2^{30}$ in
absolute value, and the largest evaluation dot product has ten reduced
terms. Third derivatives are smaller than $6p$. The three-term dot
products use at most one unreduced derivative per term. Adjugate
entries reduce after a difference of two products, each bounded by
$36p^2$. All these estimates fit. The coefficient comparison uses
arbitrary-precision integers.

## 5. Derivation of the table

The proof needs only the checks above. To find the table, start with
the central factors in §1 and fix the $PQ$ coefficients of two of them
to one. Write $\mathcal D$ as a square minus twice a product of three
quadrics. Linearization has 55 unknowns, consisting of the 24 cubic
coefficients and $3\cdot11-2$ quadratic coefficients. The central
system has full column rank. Along lines in the four parameters solve
successively for their power series coefficients by this same matrix.
A common recurrence for the pair products of the cubic coefficients
suggests the denominator $D$. Multiplication of the cubic by $\sqrt D$
and of the product in eleven **independent** coordinates by $D$ then
gives polynomial data. The weight symmetry allows interpolation using
$k=l$ along parameter lines, since total degree and weight recover the
two exponents separately. Lifting finite field coefficients and
clearing the three indicated denominators gave the table.
