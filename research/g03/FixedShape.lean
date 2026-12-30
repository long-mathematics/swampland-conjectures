import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
A second proof of the fixed-shape implication by nested rectangles.
The first coordinate is log shape a, the second is log size s.
The gap bound is an explicit hypothesis of the measure theorem.
-/

open Set MeasureTheory Filter
open scoped ENNReal

namespace G03

/-- The part of the physical cutoff we need, at Λ = exp (-L).
The factor exp (L/2) between the threshold and Λ tends to infinity. -/
def admitted (m : ℝ → ℝ → ℝ) (start : ℝ → ℝ) (L : ℝ) : Set (ℝ × ℝ) :=
  {z | start z.1 ≤ z.2 ∧ Real.exp (-L / 2) ≤ m z.1 z.2}

/-- At each fixed shape in a set of infinite length, the gap is eventually at least
a shape-dependent positive multiple of exp (-9s/7). There is no uniformity in shape. -/
theorem fixed_shape (m : ℝ → ℝ → ℝ) (start : ℝ → ℝ) (E : Set ℝ)
    (hE : volume E = ∞)
    (gap : ∀ a ∈ E, ∃ c : ℝ, 0 < c ∧
      ∀ᶠ s : ℝ in atTop, c * Real.exp (-9*s/7) ≤ m a s)
    (C : ℝ) :
    ∀ᶠ L : ℝ in atTop,
      ENNReal.ofReal (C * L) < (volume.prod volume) (admitted m start L) := by
  let good : ℕ → Set ℝ := fun n =>
    {a | start a ≤ n ∧ ∀ s : ℝ, (n : ℝ) ≤ s → Real.exp (-2*s) ≤ m a s}
  have mono : Monotone good := by
    intro i j h a ha
    have h' : (i : ℝ) ≤ (j : ℝ) := Nat.cast_le.mpr h
    exact ⟨ha.1.trans h', fun s hs => ha.2 s (h'.trans hs)⟩
  have cover : E ⊆ ⋃ n, good n := by
    intro a ha
    obtain ⟨c, hc, h⟩ := gap a ha
    obtain ⟨u, hu⟩ := eventually_atTop.1 h
    obtain ⟨n, hn⟩ := exists_nat_ge (max (start a) (max u (-7 * Real.log c / 5)))
    obtain ⟨h0, hu'⟩ := max_le_iff.mp hn
    obtain ⟨h1, h2⟩ := max_le_iff.mp hu'
    refine mem_iUnion.mpr ⟨n, h0, ?_⟩
    intro s hs
    refine le_trans ?_ (hu s (h1.trans hs))
    calc
      Real.exp (-2*s) ≤ Real.exp (Real.log c + -9*s/7) := Real.exp_le_exp.mpr (by linarith)
      _ = c * Real.exp (-9*s/7) := by rw [Real.exp_add, Real.exp_log hc]
  have bound : ENNReal.ofReal (8*C) < ⨆ n, volume (good n) := by
    rw [← mono.measure_iUnion]
    exact lt_of_lt_of_le (by rw [hE]; exact ENNReal.ofReal_lt_top) (measure_mono cover)
  obtain ⟨n, hn⟩ := lt_iSup_iff.mp bound
  filter_upwards [eventually_ge_atTop (8*(n : ℝ) + 1)] with L hL
  have hL0 : 0 < L / 4 - L / 8 := by linarith [Nat.cast_nonneg (α := ℝ) n]
  have rect : good n ×ˢ Icc (L/8) (L/4) ⊆ admitted m start L := by
    rintro ⟨a, s⟩ ⟨ha, hs⟩
    change L/8 ≤ s ∧ s ≤ L/4 at hs
    have ns : (n : ℝ) ≤ s := by linarith [hs.1]
    exact ⟨ha.1.trans ns, le_trans (Real.exp_le_exp.mpr (by linarith [hs.2])) (ha.2 s ns)⟩
  refine lt_of_lt_of_le ?_ (measure_mono rect)
  rw [Measure.prod_prod, Real.volume_Icc]
  have aux : C * L = (L/4 - L/8) * (8*C) := by ring
  rw [aux, ENNReal.ofReal_mul hL0.le, mul_comm]
  exact ENNReal.mul_lt_mul_left (ENNReal.ofReal_pos.mpr hL0).ne'
    ENNReal.ofReal_ne_top hn

#print axioms fixed_shape

end G03
