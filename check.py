"""Run data validation, arithmetic examples and consistency checks."""
from fractions import Fraction
from build import counts, root, rows, md
from check_dwork import check as check_dwork, check_hessian
from check_l04 import check as check_l04
from check_w17_paper import main as check_w17_paper
from audit_w17_paper_independent import main as audit_w17_paper
from check_w17_ii import run as check_w17_ii
from audit_w17_ii import run as audit_w17_ii
from verify_hodge import check_six_planes, check_residues, check_planes, check_norms

check_dwork()
check_l04()
check_w17_paper()
audit_w17_paper()
check_w17_ii()
audit_w17_ii()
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
