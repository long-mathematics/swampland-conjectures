# G03 · Proof checks, comparison models and limits

30 December 2026 · [Main claim](README.md) · [Free string](string.md) · [Tower formula](towers.md)

## Two kernel checks

Run both files in a Lean 4.36.0 project with mathlib at revision
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, with the repository as the working directory and
mathlib on `LEAN_PATH`, or use `lake env lean` with absolute file
paths from a compatible mathlib project.

```
lean research/g03/FixedShape.lean
lean research/g03/ClosedString.lean
```

* [FixedShape.lean](FixedShape.lean) proves divergence relative to
  any linear function of $L$ for the flat area of the
  $m\ge e^{-L/2}$ region. The hypothesis is the explicit lower
  bound $c(a)e^{-9s/7}$ for sufficiently large $s$ at each shape
  of a set of infinite length. The starting size can also depend
  on shape. Here is a proof different from the Fatou argument.
  Take the nested sets of shapes for which $m\ge e^{-2s}$ and
  the chosen domain has been entered for all $s\ge n$. Their
  measures are unbounded by continuity from below. Fix such a set
  of measure $>8C$. For all sufficiently large $L$, its product
  with $[L/8,L/4]$ is admitted and has area $>CL$. Lean uses
  product Lebesgue outer measure. For measurable regions this
  is the ordinary area before the constant metric factor.
* [ClosedString.lean](ClosedString.lean) puts all squared masses
  in an enlarged set using only absolute charge sizes. It proves
  the minimum for every sub-spectrum containing the two indicated
  levels, for all $r>1/\sqrt2$. The inclusion and presence of the
  levels are inputs from the physical spectrum. No charge cutoff
  is used in this proof.

Both compiled locally. The axiom lists for `G03.fixed_shape` and
`G03.closed_gap` were `propext`, `Classical.choice` and `Quot.sound`.
These checks do not verify the physical hypotheses.

## Exact and numerical checks

Run `python research/g03/verify.py` with SymPy and mpmath.
[The script](verify.py) checks the metric and slope transformations,
the derivative of the interval profile, the areas by line
intersections and the spectrum formula on 15,606 triples across
six rational radii. Direct quadrature at 60 decimal digits with
all additive constants set to zero gives the following absolute
differences between the integrated area deficit and its predicted
limit. These are numerical comparisons, without interval error
certification.

| $T$ | Free string | Tower model |
|---|---|---|
| 12 | $8.13\cdot10^{-6}$ | $7.50\cdot10^{-8}$ |
| 24 | $4.99\cdot10^{-11}$ | $3.79\cdot10^{-15}$ |
| 48 | $1.89\cdot10^{-21}$ | $9.70\cdot10^{-30}$ |

As another check, keep $x,y\ge c$ in the supergravity model for
a fixed large $c$. At threshold $e^{-T}$ the momentum levels impose
$8x+y\le7T+O(1)$ and $x+8y\le7T+O(1)$ with fixed additive constants.
The leading polygon in coordinates divided by $T$ has vertices
$(0,0),(7/8,0),(7/9,7/9),(0,7/8)$. Its area times $3/\sqrt7$
is $7\sqrt7/24$. This calculation uses the explicit spectrum
over an expanding corner. [The main implication](README.md) uses
only fixed shapes.

## Stress tests

1. **A tower gives the wrong inequality for a lower volume bound.**
   In the flat half-plane append a hypothetical level with
   $-\log m=1+X^2+Y^2$ to the tower model. The regulated region
   is then inside a half-disk of radius $\sqrt{T-1}$ and has
   volume $O(T)$ despite the unchanged towers and metric balls.
   This is a logical test, with no claim that such a level exists.
2. **Fixed shapes need not determine a quadratic coefficient.**
   In $s\ge1+|a|$ take a formal gap
   $m=\exp(-9s/7-|a|-\exp(|a|))$. It obeys the fixed-shape bound
   at every shape. The cutoff $m\ge e^{-T}$ forces
   $|a|\le\log T$ and $s\le7T/9$. Conversely
   $|a|\le(\log T)/2$ and $1+|a|\le s\le T/2$ are admitted for
   all large $T$. The area has order $T\log T$.
3. **Positive tests at zero matter.** Adding one particle with
   rescaled mass $e^{-s^2}$ would be invisible to all compactly
   supported spectral tests away from zero. A boson and a fermion
   with this mass can cancel in a signed test. The positive count
   used in the main note detects both.
4. **The quotient matters.** An additional identification making
   log aspect have finite length could invalidate the argument.
   Use the component and duality wall stated in the sources.
   An arithmetic modular quotient for a general two-torus would
   be a different parameter space. Likewise freezing any
   additional scalar in a theory with more multiplets would
   require a separate measure argument.

The main outstanding check is the all-excitation premise at fixed
shape or fixed worldsheet radius. The calculation does not supply
independent adversarial review, nor has it identified an exact
positive spectral count in the interacting theory.
