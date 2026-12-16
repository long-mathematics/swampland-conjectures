"""Run data validation, arithmetic examples and consistency checks."""
from collections import Counter
from itertools import product
from fractions import Fraction
from build import counts, root, rows, md
for B in (4,8,16,32):
    shells=Counter(sum(a*a for a in x) for x in product(range(B,2*B),repeat=3))
    q,n=shells.most_common(1)[0]
    assert sum(shells.values())==B**3 and n*(9*B**2+1)>=B**3
    print(f'F20 identity lattice, B={B}, norm={q}, box multiplicity={n}')
assert sum(sum(a*a for a in x)==1 for x in product(range(-1,2),repeat=3))==6
assert Fraction(68,20)==Fraction(17,5)>Fraction(3,2)
assert 823580 < 4*454**2   # Wu v1, final estimate
assert (root/'swampland.html').read_text().count('<tr data-a=')==len(rows)
assert len([l for l in md if l.startswith('| **')])==len(rows)
assert sum(counts.values())==len(rows)
print('Catalog and arithmetic checks passed')
