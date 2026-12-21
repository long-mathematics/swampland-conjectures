"""Run data validation, arithmetic examples and consistency checks."""
from fractions import Fraction
from build import counts, root, rows, md
from check_dwork import check as check_dwork, check_hessian
from check_l04 import check as check_l04
from verify_hodge import check_six_planes, check_residues, check_planes, check_norms

check_dwork()
check_l04()
check_hessian()
check_six_planes()
check_residues()
check_planes()
check_norms()
assert Fraction(68,20)==Fraction(17,5)>Fraction(3,2)  # Full enumeration in verify_tadpole.py
assert 823580 < 4*454**2   # Wu v1, final estimate
assert (root/'swampland.html').read_text().count('<tr data-a=')==len(rows)
assert len([l for l in md if l.startswith('| **')])==len(rows)
assert sum(counts.values())==len(rows)
print('Catalog and arithmetic checks passed')
