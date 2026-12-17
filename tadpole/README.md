# Charge and stabilization on Calabi–Yau fourfolds

See [the paper](../papers/physical-tadpole.pdf), [source](../papers/physical-tadpole.tex) and [audit](../PHYSICAL-TADPOLE-AUDIT.md). The physical conjecture remains open.

Run from this directory on a little-endian machine with Python 3.11 or later, NumPy, SciPy, SymPy and a C++17 compiler with 32-bit int. Keep Python assertions enabled. The suite creates local executables and a 60 MB matrix. Allow about 1 GB of memory. A normal run needs no network access.

```sh
sh run.sh > actual.txt
diff -u verified.txt actual.txt
```

| File | Check |
| --- | --- |
| sextic.py | Exact charge and signed plane count. Each nonzero modular minor gives a lower bound on rank. Indices in D are one-based. |
| jacobian.py | Reconstruct each cycle from its defining equations at a separate prime. |
| exact_rank.py and upper.cpp | Prove the rank upper bound by reducing every embedding at enough split primes for the norm argument. |
| neighbors.py | Check all corrections in Lemma 2 using the complete plane and specified type-three lists. |
| nonlinear.py and kernel.txt | Verify an exact null vector and cubic vanishing, then check the fourth derivative after eliminating the other fields. |
| packing.py and cut10 through cut15 | Certify the Poisson inequalities over the rationals. The first decimal is the scaling and the rest are Laguerre coefficients. |
| binary.py | Enumerate reduced positive binary forms for five nodes in the pure tensor sector. |
| weighted.py and wrank.cpp | Verify a nonzero determinant polynomial by a repeatable specialization. These coefficients have no claimed integral period interpretation. |
| surfaces.py and surface_rank.cpp | Check actual integral plane sums on the elliptic model. Indices here start at zero. |
| transcription.py | Compare the five printed lists to the code. This expects the paper source at its repository location or in this directory. |

An optional `python3 jet_probe.py` tests the eleven remaining sextic directions at one finite prime. See the audit for its limitations. The proof suite checks the final certificates without having to repeat any heuristic search.
