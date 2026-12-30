import Mathlib.Order.Bounds.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

/-!
Lowest positive squared mass, including all momentum-winding sizes.
Use b = 1/(2r) and r > b. The envelope forgets level matching
and parity restrictions. For the minus-two branch both charges
must be nonzero. Two actual levels attain the envelope bound.
-/

namespace G03

/-- n is twice the absolute momentum number, w absolute winding and k excitation. -/
def envelope (b r : ℝ) : Set ℝ :=
  {M | ∃ n w k : ℕ,
    M = (n * b + w * r)^2 + 4*k ∨
    (0 < n ∧ 0 < w ∧ M = (n * b + w * r)^2 - 2 + 4*k)}

theorem closed_gap {r : ℝ} (hr : 0 < r) (b : ℝ) (hb : b = 1 / (2*r))
    (hbr : b < r) (S : Set ℝ) (sub : S ⊆ envelope b r)
    (mom : b^2 ∈ S) (enh : (r-b)^2 ∈ S) :
    IsLeast {M : ℝ | M ∈ S ∧ 0 < M} (min (b^2) ((r-b)^2)) := by
  have pos : 0 < b := by rw [hb]; positivity
  have cross : 2*r*b = 1 := by rw [hb]; field_simp
  have pos' : 0 < r-b := sub_pos.mpr hbr
  constructor
  · constructor
    · rcases min_choice (b^2) ((r-b)^2) with h | h
      · rw [h]; exact mom
      · rw [h]; exact enh
    · exact lt_min (by positivity) (by positivity)
  · rintro M ⟨hM, hpos⟩
    obtain ⟨n, w, k, h | ⟨hn, hw, h⟩⟩ := sub hM
    · refine le_trans (min_le_left _ _) ?_
      by_cases hn : n = 0
      · by_cases hw : w = 0
        · have hk : 1 ≤ k := by
            cases k
            · simp [hn, hw] at h
              linarith
            · exact Nat.succ_pos _
          have hk' : (1 : ℝ) ≤ k := by exact_mod_cast hk
          nlinarith [mul_lt_mul_of_pos_left hbr pos, sq_nonneg (n * b + w * r)]
        · have hw' : (1 : ℝ) ≤ w := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr hw
          have low : b ≤ n*b + w*r := by
            nlinarith [mul_le_mul_of_nonneg_right hw' hr.le, Nat.cast_nonneg (α := ℝ) n]
          nlinarith [sq_le_sq' (by linarith : - (n*b + w*r) ≤ b) low,
                     Nat.cast_nonneg (α := ℝ) k]
      · have hn' : (1 : ℝ) ≤ n := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr hn
        have low : b ≤ n*b + w*r := by
          nlinarith [mul_le_mul_of_nonneg_right hn' pos.le, Nat.cast_nonneg (α := ℝ) w]
        nlinarith [sq_le_sq' (by linarith : -(n*b+w*r) ≤ b) low, Nat.cast_nonneg (α := ℝ) k]
    · refine le_trans (min_le_right _ _) ?_
      have hn' : (1 : ℝ) ≤ n := by exact_mod_cast Nat.succ_le_of_lt hn
      have hw' : (1 : ℝ) ≤ w := by exact_mod_cast Nat.succ_le_of_lt hw
      have low : b+r ≤ n*b + w*r := by
        linarith [mul_le_mul_of_nonneg_right hn' pos.le, mul_le_mul_of_nonneg_right hw' hr.le]
      nlinarith [sq_le_sq' (by linarith : -(n*b+w*r) ≤ b+r) low,
                 Nat.cast_nonneg (α := ℝ) k]

#print axioms closed_gap

end G03
