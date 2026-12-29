import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.RingTheory.AlgebraicIndependent.Defs
import Mathlib.Data.Finsupp.Multiset

/-!
The final field-theoretic step of the rank-one calculation.
The existence of derivations is a hypothesis of the lemma.
-/

namespace AttractorPeriod
open MvPolynomial

variable {ι k L : Type*} [Field k] [CharZero k] [Field L] [Algebra k L]

omit [CharZero k] in
private theorem chain [DecidableEq ι] (x : ι → L) (i : ι) (D : Derivation k L L)
    (h : ∀ j, D (x j) = (Pi.single i 1 : ι → L) j) (p : MvPolynomial ι k) :
    D (aeval x p) = aeval x (pderiv i p) := by
  induction p using MvPolynomial.induction_on with
  | C a => simp
  | add p q hp hq => simp only [map_add, hp, hq]
  | mul_X p j hp =>
    simp only [map_add, map_mul, aeval_X, Derivation.leibniz, smul_eq_mul, hp, h,
      pderiv_X]
    by_cases he : j = i
    · subst j
      simp
    · simp [he, Pi.single_eq_of_ne, mul_comm]

omit [CharZero k] in
private theorem smaller (p : MvPolynomial ι k) (i : ι) (hp : 0 < p.totalDegree) :
    (pderiv i p).totalDegree < p.totalDegree := by
  apply (Finset.sup_lt_iff hp).mpr
  intro m hm
  have hm' := mem_support_iff.mp hm
  rw [coeff_pderiv] at hm'
  have hterm : m + Finsupp.single i 1 ∈ p.support :=
    mem_support_iff.mpr (left_ne_zero_of_mul hm')
  have he := le_totalDegree hterm
  rw [Finsupp.sum_add_index' (fun _ => rfl) (fun _ _ _ => rfl),
      Finsupp.sum_single_index rfl] at he
  exact he

private theorem constant (p : MvPolynomial ι k) (h : ∀ i, pderiv i p = 0) :
    p = C (p.coeff 0) := by
  classical
  apply MvPolynomial.ext
  intro m
  by_cases hm : m = 0
  · simp [hm]
  obtain ⟨i, hi⟩ := Finsupp.ne_iff.mp hm
  have hi' : m i ≠ 0 := hi
  have hh := coeff_pderiv (i := i) p (m - Finsupp.single i 1)
  rw [h i, AddMonoidAlgebra.coeff_zero, Finsupp.sub_add_single_one_cancel hi'] at hh
  have nz : (((m - Finsupp.single i 1 : ι →₀ ℕ) i : ℕ) : k) + 1 ≠ 0 := by
    rw [← Nat.cast_succ]
    exact Nat.cast_ne_zero.mpr (Nat.succ_ne_zero _)
  have hc : p.coeff m = 0 := (mul_eq_zero.mp hh.symm).resolve_right nz
  simp [hc, coeff_C, Ne.symm hm]

/-- A tuple whose derivatives realize all directions has no polynomial
relation over the base field. The tuple need not be finite. -/
theorem independent (x : ι → L)
    (h : ∀ u : ι → L, ∃ D : Derivation k L L, ∀ j, D (x j) = u j) :
    AlgebraicIndependent k x := by
  classical
  apply algebraicIndependent_iff.mpr
  intro p
  generalize hd : p.totalDegree = d
  induction d using Nat.strong_induction_on generalizing p with
  | ind d ih =>
    intro he
    have hc : p = C (p.coeff 0) := by
      by_cases hz : p.totalDegree = 0
      · exact totalDegree_eq_zero_iff_eq_C.mp hz
      apply constant
      intro i
      obtain ⟨D, hi⟩ := h (Pi.single i 1)
      have hlt := smaller p i (Nat.pos_of_ne_zero hz)
      rw [hd] at hlt
      apply ih _ hlt _ rfl
      rw [← chain x i D hi, he, map_zero]
    rw [hc, aeval_C] at he
    have ha : p.coeff 0 = 0 := (algebraMap k L).injective (he.trans (map_zero _).symm)
    rw [hc, ha, map_zero]

#print axioms independent

end AttractorPeriod
