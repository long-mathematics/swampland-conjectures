import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
The weighted word inequality in elliptic.md.
A finite family is encoded by a bit function, with the antichain condition
implied by injectivity and constant Hamming weight. The excess estimate is
required for every set of positions that distinguishes a given word.
We prove the exponential lower bound by branching directly on a lightest
position. The arithmetic input and equality classification are separate.
-/
noncomputable section
open Finset Real
namespace HodgeWords

variable {α ι : Type*}
variable {S T : Finset α} {K : Finset ι} {bit : α → ι → Bool}
variable {w : ι → ℝ} {d : α → ℝ} {i : ι}

def Anti (S : Finset α) (K : Finset ι) (bit : α → ι → Bool) : Prop :=
  ∀ x ∈ S, ∀ y ∈ S, (∀ j ∈ K, bit x j = true → bit y j = true) → y = x

def Test (S : Finset α) (bit : α → ι → Bool) (x : α) (I : Finset ι) : Prop :=
  ∀ y ∈ S, (∀ j ∈ I, bit y j = bit x j) → y = x

def Bounds (S : Finset α) (K : Finset ι) (bit : α → ι → Bool)
    (w : ι → ℝ) (d : α → ℝ) : Prop :=
  ∀ x ∈ S, ∀ I ⊆ K, Test S bit x I →
    (∑ j ∈ K, w j) - 2 * (∑ j ∈ I, w j) ≤ d x

theorem anti_of_weight (distinct : ∀ x ∈ S, ∀ y ∈ S,
    (∀ j ∈ K, bit x j = bit y j) → x = y)
    (wt : ∀ x ∈ S, ∀ y ∈ S,
      (K.filter fun j => bit x j = true).card =
      (K.filter fun j => bit y j = true).card) : Anti S K bit := by
  intro x hx y hy h
  have inc : (K.filter fun j => bit x j = true) ⊆ K.filter fun j => bit y j = true := by
    intro j hj
    obtain ⟨hj, ht⟩ := mem_filter.mp hj
    exact mem_filter.mpr ⟨hj, h j hj ht⟩
  have eqs := eq_of_subset_of_card_le inc (wt y hy x hx).le
  apply distinct y hy x hx
  intro j hj
  have eq : bit x j = true ↔ bit y j = true := by
    simpa only [mem_filter, hj, true_and] using
      (show j ∈ (K.filter fun k => bit x k = true) ↔
        j ∈ (K.filter fun k => bit y k = true) from by rw [eqs])
  cases h₁ : bit x j <;> cases h₂ : bit y j <;> simp_all

theorem nonnegative (ant : Anti S K bit) (bd : Bounds S K bit w d)
    (x : α) (hx : x ∈ S) : 0 ≤ d x := by
  have pos : Test S bit x (K.filter fun j => bit x j = true) := by
    intro y hy h
    apply ant x hx y hy
    intro j hj ht
    exact (h j (mem_filter.mpr ⟨hj, ht⟩)).trans ht
  have neg : Test S bit x (K.filter fun j => ¬ bit x j = true) := by
    intro y hy h
    symm
    apply ant y hy x hx
    intro j hj ht
    by_contra hn
    exact hn ((h j (mem_filter.mpr ⟨hj, hn⟩)).symm.trans ht)
  have h₁ := bd x hx _ (filter_subset _ _) pos
  have h₂ := bd x hx _ (filter_subset _ _) neg
  have h₃ := sum_filter_add_sum_filter_not K (fun j => bit x j = true) w
  linarith

variable [DecidableEq ι]

theorem sub_anti (ant : Anti S K bit) (sub : T ⊆ S)
    (same : ∀ x ∈ T, ∀ y ∈ T, bit x i = bit y i) :
    Anti T (K.erase i) bit := by
  intro x hx y hy h
  apply ant x (sub hx) y (sub hy)
  intro j hj ht
  by_cases he : j = i
  · subst j
    exact (same y hy x hx).trans ht
  exact h j (mem_erase.mpr ⟨he, hj⟩) ht

theorem skip (bd : Bounds S K bit w d) (hi : i ∈ K) :
    Bounds S (K.erase i) bit w (fun x => d x - w i) := by
  intro x hx I sub test
  have h := bd x hx I (sub.trans (erase_subset _ _)) test
  linarith [sum_erase_add K w hi]

theorem query (bd : Bounds S K bit w d) (hi : i ∈ K)
    (sub : T ⊆ S) (full : ∀ x ∈ T, ∀ y ∈ S, bit y i = bit x i → y ∈ T) :
    Bounds T (K.erase i) bit w (fun x => d x + w i) := by
  intro x hx I hI test
  have ins : insert i I ⊆ K := insert_subset hi (hI.trans (erase_subset _ _))
  have cert : Test S bit x (insert i I) := by
    intro y hy eq
    apply test y (full x hx y hy (eq i (mem_insert_self _ _)))
    exact fun j hj => eq j (mem_insert_of_mem hj)
  have h := bd x (sub hx) _ ins cert
  have no : i ∉ I := fun hmem => notMem_erase _ _ (hI hmem)
  rw [sum_insert no] at h
  linarith [sum_erase_add K w hi]

def step : ℝ := log 2 / 2

theorem step_pos : 0 < step := half_pos (log_pos (by norm_num))

theorem step_sq : exp step ^ 2 = 2 := by
  rw [sq, ← Real.exp_add]
  convert Real.exp_log (show (0 : ℝ) < 2 by norm_num) using 2
  unfold step
  ring

theorem scaled (hs : S.Nonempty) (ant : Anti S K bit) (bd : Bounds S K bit w d)
    (pos : ∀ j ∈ K, 0 < w j) (a : ℝ) (ha : 0 < a)
    (hw : ∀ j ∈ K, step ≤ a * w j) :
    exp step ^ K.card ≤ ∑ x ∈ S, exp (a * d x) := by
  classical
  induction K using Finset.strongInductionOn generalizing S d a
  rename_i K ih
  by_cases hk : K.Nonempty
  · obtain ⟨j, hj, hjmin⟩ := exists_min_image K w hk
    have pj := pos j hj
    let r := step / w j
    have rp : 0 < r := div_pos step_pos pj
    have ra : r ≤ a := (div_le_iff₀ pj).mpr (hw j hj)
    have rwj : r * w j = step := div_mul_cancel₀ _ pj.ne'
    have pos' : ∀ l ∈ K.erase j, 0 < w l := fun l hl => pos l (mem_erase.mp hl).2
    have hw' : ∀ l ∈ K.erase j, step ≤ r * w l := by
      intro l hl
      exact rwj.ge.trans (mul_le_mul_of_nonneg_left (hjmin l (mem_erase.mp hl).2) rp.le)
    let f := fun x => exp (r * d x)
    apply le_trans (b := ∑ x ∈ S, f x)
    swap
    ·
      apply sum_le_sum
      intro x hx
      exact exp_le_exp.mpr (mul_le_mul_of_nonneg_right ra (nonnegative ant bd x hx))
    rw [← card_erase_add_one hj, pow_succ]
    by_cases hc : ∀ x ∈ S, ∀ y ∈ S, bit x j = bit y j
    · have hrec := ih _ (erase_ssubset hj) hs (sub_anti ant Subset.rfl hc) (skip bd hj) pos' r rp hw'
      apply le_trans (mul_le_mul_of_nonneg_right hrec (exp_pos step).le)
      rw [Finset.sum_mul]
      apply le_of_eq
      apply sum_congr rfl
      intro x _
      unfold f
      rw [← Real.exp_add, mul_sub, rwj, sub_add_cancel]
    have child (T : Finset α) (ne : T.Nonempty) (sub : T ⊆ S)
        (same : ∀ x ∈ T, ∀ y ∈ T, bit x j = bit y j)
        (full : ∀ x ∈ T, ∀ y ∈ S, bit y j = bit x j → y ∈ T) :
        exp step ^ (K.erase j).card ≤ (∑ x ∈ T, f x) * exp step := by
      have hrec := ih _ (erase_ssubset hj) ne (sub_anti ant sub same) (query bd hj sub full) pos' r rp hw'
      apply le_trans hrec
      rw [Finset.sum_mul]
      apply le_of_eq
      apply sum_congr rfl
      intro x _
      unfold f
      rw [← Real.exp_add, mul_add, rwj]
    have ht : (S.filter fun x => bit x j = true).Nonempty := by
      by_contra hn
      apply hc
      intro x hx y hy
      have ne (z) (hz : z ∈ S) : bit z j = false :=
        Bool.eq_false_iff.mpr (fun e => hn ⟨z, mem_filter.mpr ⟨hz, e⟩⟩)
      exact (ne x hx).trans (ne y hy).symm
    have hf : (S.filter fun x => ¬bit x j = true).Nonempty := by
      by_contra hn
      apply hc
      intro x hx y hy
      have e (z) (hz : z ∈ S) : bit z j = true := by
        by_contra h
        exact hn ⟨z, mem_filter.mpr ⟨hz, h⟩⟩
      exact (e x hx).trans (e y hy).symm
    have h₁ := child _ ht (filter_subset _ _)
      (fun _ hx _ hy => (mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm)
      (fun _ hx _ hy e => mem_filter.mpr ⟨hy, e.trans (mem_filter.mp hx).2⟩)
    have h₂ := child _ hf (filter_subset _ _)
      (fun _ hx _ hy => (Bool.eq_false_iff.mpr (mem_filter.mp hx).2).trans
        (Bool.eq_false_iff.mpr (mem_filter.mp hy).2).symm)
      (fun _ hx _ hy e => mem_filter.mpr ⟨hy, fun et => (mem_filter.mp hx).2 (e.symm.trans et)⟩)
    apply (mul_le_mul_iff_left₀ (exp_pos step)).mp
    rw [mul_assoc, ← sq, step_sq, mul_two]
    have both := add_le_add h₁ h₂
    rw [← add_mul, sum_filter_add_sum_filter_not] at both
    exact both
  · obtain ⟨x, hx⟩ := hs
    rw [not_nonempty_iff_eq_empty.mp hk, card_empty, pow_zero]
    apply le_trans _ (single_le_sum (f := fun y => exp (a * d y))
      (fun _ _ => (exp_pos _).le) hx)
    exact Real.one_le_exp_iff.mpr (mul_nonneg ha.le (nonnegative ant bd x hx))

theorem weighted (hs : S.Nonempty) (ant : Anti S K bit) (bd : Bounds S K bit w d)
    (hw : ∀ j ∈ K, log 2 / 2 ≤ w j) (s : ℕ) (size : K.card = 2*s) :
    (2 : ℝ)^s ≤ ∑ x ∈ S, exp (d x) := by
  have h := scaled hs ant bd (fun j hj => step_pos.trans_le (hw j hj))
    1 one_pos (fun j hj => by rw [one_mul]; exact hw j hj)
  rw [size, pow_mul, step_sq] at h
  simpa only [one_mul] using h

omit [DecidableEq ι] in
theorem mean_exp {γ : Type*} {G : Finset γ} (L : γ → ℝ) (d : ℝ)
    (hd : (G.card : ℝ) * d = ∑ g ∈ G, L g) :
    (G.card : ℝ) * exp d ≤ ∑ g ∈ G, exp (L g) := by
  have hlo (g) (hg : g ∈ G) : (L g - d + 1) * exp d ≤ exp (L g) := by
    apply le_trans (mul_le_mul_of_nonneg_right (Real.add_one_le_exp (L g - d))
      (Real.exp_pos d).le)
    rw [← Real.exp_add, sub_add_cancel]
  have h := sum_le_sum hlo
  rw [← Finset.sum_mul, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← hd] at h
  simpa using h

/-- The average-log inequalities are the input from multiaffine interpolation
and the norm of a fractional ideal. One common total is used at all embeddings. -/
theorem norm_bound {γ : Type*} {G : Finset γ} (gs : G.Nonempty)
    (hs : S.Nonempty) (ant : Anti S K bit) (s : ℕ) (size : K.card = 2*s)
    (hw : ∀ j ∈ K, log 2 / 2 ≤ w j)
    (L : α → γ → ℝ) (Q : ℝ) (total : ∀ g ∈ G, (∑ x ∈ S, exp (L x g)) = Q)
    (arith : ∀ x ∈ S, ∀ I ⊆ K, Test S bit x I →
      (G.card : ℝ) * ((∑ j ∈ K, w j) - 2 * (∑ j ∈ I, w j)) ≤ ∑ g ∈ G, L x g) :
    (2 : ℝ)^s ≤ Q := by
  let avg := fun x => (∑ g ∈ G, L x g) / (G.card : ℝ)
  have cp : (0 : ℝ) < G.card := by exact_mod_cast Finset.card_pos.mpr gs
  have bd : Bounds S K bit w avg := by
    intro x hx I hi ht
    apply (le_div_iff₀ cp).mpr
    rw [mul_comm]
    exact arith x hx I hi ht
  apply le_trans (weighted hs ant bd hw s size)
  apply (mul_le_mul_iff_right₀ cp).mp
  rw [Finset.mul_sum]
  apply le_trans (sum_le_sum (s := S) (fun x _ => mean_exp (G := G) (L x) (avg x)
    (mul_div_cancel₀ _ cp.ne')))
  rw [Finset.sum_comm, sum_congr rfl total]
  simp

theorem triple_le (s : ℕ) (hs : 1 ≤ s) : 3*s ≤ 2^s+2 := by
  by_cases h : s = 1
  · subst s
    decide
  have hs' : 2 ≤ s := by omega
  clear hs h
  induction s, hs' using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    rw [pow_succ]
    omega

theorem rank_budget (s q r : ℕ) (hs : 1 ≤ s) (hq : 2^s ≤ q) (even : Even q)
    (rk : r ≤ 2*s) (eqcase : q = 2^s → r ≤ s) : 3*r ≤ 2*q := by
  have hlo := triple_le s hs
  have he : Even (2^s : ℕ) := Even.pow_of_ne_zero (even_two) (by omega)
  have hp : 0 < 2^s := by positivity
  obtain ⟨k,hk⟩ := even
  obtain ⟨l,hl⟩ := he
  omega

end HodgeWords
