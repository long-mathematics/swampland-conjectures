# W17 · Free string thresholds and magnetic characters

**27 December 2026 · Partial** · [Research note](papers/w17-thresholds.pdf) · [TeX](papers/w17-thresholds.tex) · [Reproduction archive](papers/w17-thresholds-source.zip) · [Earlier CHL audit](W17-CHL-AUDIT.md)

The proposed inclusion asks whether every electric site pairing integrally with every physically admitted confined magnetic charge has a qualifying state. The following tests fix the full electric charge, including spectators. They use the free CHL spectrum and the tree-level extremality prescription on page 2. The magnetic group and the interacting spectrum in a common vacuum remain undetermined.

## The strongest objection to the original example

At the unmixed enhancement, two massless gauge bosons carry charge $2r$. Their combined mass is zero even though the one-string minimum of $\alpha'M^2/4$ is $1$ against $4/7$ at order seven. A one-string obstruction by itself therefore says nothing decisive about the free multiparticle test. The new calculation minimizes the **sum of masses** over decompositions and then squares the result.

## Separate vacua and conventions

| Vacuum in the order-seven model | What follows | Limit of the inference |
| --- | --- | --- |
| Abelian point, pp. 4–5 | For $X=(2,2,0,1,0,0)$ in units $\mu^2=7\alpha'M^2/4$, the free threshold squared is $3-2\sqrt5/5>2$. The one-string minimum squared is $7$. The split $e+(X-e)$ attains the free minimum. | The strict inequality persists locally. Higher positive multiples on this ray pass the free test. An order-two character can detect the only positive failure on this ray. |
| Unmixed enhancement, pp. 6–8 | At every $\lambda=R_{\rm cover}/\sqrt{7\alpha'}\ge12$, 49 charges of winding two and one of winding 28 fail even the free test. Their projections cover all 50 isotropic lines in the perpendicular space to $[r]$. | If $\Gamma^\vee\subseteq C\subseteq\Gamma$ is closed under root reflection and $[r]\notin B=C/\Gamma^\vee$, avoiding these failures requires $\dim B\ge2$. With unrestricted denominators a residue need not lift to the specified charge. |
| Mixed point with order-five symmetry, p. 11 | Assume a finite character group closed under the displayed symmetry and root reflection. The one-string inclusion is equivalent to both character images on $t_0,u_1$ having orders divisible by seven. | A measured phase $(n+\nu k)/7$ suffices with its orbit for $\nu\not\equiv\pm1\pmod7$. The two exceptional orbits miss a direction or a summand. The existence of the junction is an extra physical input. |
| Double enhancement, p. 12 | Massless gauge bosons reduce both left coordinates, so the free multiparticle test passes at every charge. | The conditional full-rank requirement on magnetic characters here uses the one-string convention. |

The two holonomy products on page 9 require admissible fusion in both orientations. The level-matching exclusion on pages 10 and 13 concerns the specified cyclic cone and its stated symmetry hypotheses. Neither argument bounds every magnetic charge that a dynamical tube could carry.

## Reproduce the finite checks

Run with Python 3.10 or later and assertions enabled. The [first script](check_w17_thresholds.py) uses SymPy. The [independent winding check](audit_w17_thresholds.py) needs only the standard library. The archive includes both transcripts.

```sh
python3 check_w17_thresholds.py
python3 audit_w17_thresholds.py
```

- The two rational enumerations use different bounding boxes and expressions for the quadratic form. For $Y_*=(11,-10,14,7,11,28)$ the winding-dependent bound from $\lambda=12$ leaves 32 candidates, all with deficit at least $1/12$. The separate uniform estimate from $\lambda=512$ leaves 30, with the same minimum.
- The first script also checks the 50 directions, the algebraic threshold calculation, reflection products, cone congruences and orbit ranks $5,1,5,5,5,5,4$ for $\nu=0,\ldots,6$. The arguments for arbitrary multiplicities and continuous radii are in the note.
- The earlier [electric checks](check_w17_chl.py), [independent CHL calculation](audit_w17_chl.py) and [catalog checks](check.py) were rerun. This is an AI-generated project note with computational and adversarial review. External review and priority remain unverified.

## What would change the verdict

At the mixed point, measure the phases on $t_0$ and $u_1$ for an actual finite circle junction, including induced tensor and winding charges. For the proposed phase the numerators are $1+\nu$ and $\nu-1$ modulo seven. An exceptional value would require another magnetic direction. Failure of this construction alone would leave other junctions possible.

A physical counterexample also needs a failing site in the interacting spectrum, an extremality comparison and control of all magnetic characters at that site in the same vacuum. A free gap at one point cannot be combined with a magnetic restriction at another. Pages 14–15 give a sufficient spectral estimate and the unresolved dynamical conditions.
