import Mathlib.Topology.MetricSpace.HausdorffDistance
import Mathlib.Tactic.Linarith

/-!
Projection of a compact difference, as used in limits.md.
The metric part works for any continuous map on a compact set.
The final induction takes the dimension drop as a hypothesis.
It does not formalize o-minimal dimension or the sharp filtration.
-/

noncomputable section
open Set Metric

namespace SharpLimits

variable {X Y : Type*} [MetricSpace X] [MetricSpace Y]
variable {f : X → Y} {K L : Set X}

def cut (K L : Set X) (r : ℝ) : Set X :=
  {x | x ∈ K ∧ r ≤ infDist x L}

def support (f : X → Y) (K L : Set X) : Set Y :=
  closure (f '' (K \ L))

def residual (f : X → Y) (K L : Set X) : Set Y :=
  ⋂ r : ℝ, ⋂ _ : 0 < r, closure (support f K L \ f '' cut K L r)

def rest (f : X → Y) (K L : Set X) : Set X :=
  K ∩ f ⁻¹' residual f K L

theorem residual_closed : IsClosed (residual f K L) :=
  isClosed_iInter fun _ => isClosed_iInter fun _ => isClosed_closure

theorem residual_sub : residual f K L ⊆ support f K L := by
  intro y hy
  have h := mem_iInter.mp (mem_iInter.mp hy 1) zero_lt_one
  exact closure_minimal sdiff_subset isClosed_closure h

theorem compact_rest (hf : Continuous f) (hk : IsCompact K) :
    IsCompact (rest f K L) :=
  hk.inter_right (residual_closed.preimage hf)

theorem next_support : support f (rest f K L) L ⊆ residual f K L := by
  apply closure_minimal _ residual_closed
  rintro _ ⟨x, hx, rfl⟩
  exact hx.1.2

theorem projection_split :
    f '' (K \ L) =
    (support f K L \ residual f K L) ∪ f '' (rest f K L \ L) := by
  ext y
  constructor
  · rintro ⟨x, ⟨hx, hL⟩, rfl⟩
    by_cases h : f x ∈ residual f K L
    · exact Or.inr ⟨x, ⟨⟨hx, h⟩, hL⟩, rfl⟩
    · exact Or.inl ⟨subset_closure ⟨x, ⟨hx, hL⟩, rfl⟩, h⟩
  · rintro (⟨hc, hz⟩ | ⟨x, ⟨⟨hx, _⟩, hL⟩, rfl⟩)
    · by_contra h
      apply hz
      refine mem_iInter.mpr fun r => mem_iInter.mpr fun hr =>
        subset_closure ⟨hc, ?_⟩
      rintro ⟨x, ⟨hx, ht⟩, rfl⟩
      apply h
      refine ⟨x, ⟨hx, fun hL => ?_⟩, rfl⟩
      have : infDist x L = 0 := infDist_zero_of_mem hL
      exact (not_le.mpr hr) (this ▸ ht)
    · exact ⟨x, ⟨hx, hL⟩, rfl⟩

/-- At each point of the closure, a maximum is attained over the whole fibre.
The nonempty hypothesis is the nontrivial case for L. -/
theorem fibre_profile (hf : Continuous f) (hk : IsCompact K)
    (hl : IsClosed L) (hn : L.Nonempty) :
    ∃ b : Y → ℝ, ∀ y ∈ support f K L,
      (y ∈ f '' (K \ L) ↔ 0 < b y) ∧
      (∀ r : ℝ, y ∈ f '' cut K L r ↔ r ≤ b y) := by
  classical
  have hsub : support f K L ⊆ f '' K :=
    closure_minimal (image_mono sdiff_subset) (hk.image hf).isClosed
  have mx (y : support f K L) :
      ∃ x ∈ K ∩ f ⁻¹' {(y : Y)}, IsMaxOn (fun u => infDist u L)
        (K ∩ f ⁻¹' {(y : Y)}) x := by
    obtain ⟨x, hx, hxy⟩ := hsub y.property
    exact (hk.inter_right (isClosed_singleton.preimage hf)).exists_isMaxOn
      ⟨x, hx, hxy⟩ (continuous_infDist_pt L).continuousOn
  choose x hx hmax using mx
  refine ⟨fun y => if hy : y ∈ support f K L then infDist (x ⟨y, hy⟩) L else 0, ?_⟩
  intro y hy
  simp only [dite_eq_left hy]
  let z : support f K L := ⟨y, hy⟩
  have hfx : f (x z) = y := (hx z).2
  have pos (u : X) : u ∉ L ↔ 0 < infDist u L := by
    rw [← infDist_pos_iff_notMem_closure hn, hl.closure_eq]
  constructor
  · constructor
    · rintro ⟨u, ⟨hu, hv⟩, he⟩
      exact lt_of_lt_of_le ((pos u).mp hv) (hmax z (show u ∈ K ∩ f ⁻¹' {y} from ⟨hu, he⟩))
    · intro h
      exact ⟨x z, ⟨(hx z).1, (pos _).mpr h⟩, hfx⟩
  · intro r
    constructor
    · rintro ⟨u, ⟨hu, hv⟩, he⟩
      exact le_trans hv (hmax z (show u ∈ K ∩ f ⁻¹' {y} from ⟨hu, he⟩))
    · intro h
      exact ⟨x z, ⟨(hx z).1, h⟩, hfx⟩

/-- The relative discontinuity set and the missing points cover the residual. -/
theorem residual_exception (b : Y → ℝ)
    (hb : ∀ y ∈ support f K L, (y ∈ f '' (K \ L) ↔ 0 < b y) ∧
      (∀ r : ℝ, y ∈ f '' cut K L r ↔ r ≤ b y)) :
    residual f K L ⊆ (support f K L \ f '' (K \ L)) ∪
      {y | y ∈ support f K L ∧ ¬ContinuousWithinAt b (support f K L) y} := by
  intro y hy
  have hc := residual_sub hy
  by_cases hm : y ∈ f '' (K \ L)
  · right
    refine ⟨hc, fun h => ?_⟩
    have hp := (hb y hc).1.mp hm
    obtain ⟨d, hd, hw⟩ := continuousWithinAt_iff.mp h (b y / 2) (half_pos hp)
    have hcl := mem_iInter.mp (mem_iInter.mp hy (b y / 2)) (half_pos hp)
    obtain ⟨u, ⟨hu, hn⟩, hdist⟩ := mem_closure_iff.mp hcl d hd
    have hnear := hw hu (by rw [dist_comm]; exact hdist)
    rw [Real.dist_eq] at hnear
    apply hn
    apply ((hb u hu).2 _).mpr
    linarith [(abs_lt.mp hnear).1]
  · exact Or.inl ⟨hc, hm⟩

/-- The length bound only uses a decreasing nonnegative integer rank.
In the application rank is one plus the dimension of the support, with
the empty support assigned rank zero. -/
def pieces : List (Set Y × Set Y) → Set Y
  | [] => ∅
  | (A, B) :: ps => (A \ B) ∪ pieces ps

theorem finite_expansion (P : Set X → Prop) (Q : Set Y → Prop)
    (rank : Set X → ℕ)
    (dec : ∀ A, P A → (support f A L).Nonempty →
      rank (rest f A L) < rank A)
    (stable : ∀ A, P A → P (rest f A L))
    (admissible : ∀ A, P A → Q (support f A L) ∧ Q (residual f A L))
    (hk : P K) :
    ∃ ps : List (Set Y × Set Y), ps.length ≤ rank K ∧
      (∀ p ∈ ps, Q p.1 ∧ Q p.2) ∧ f '' (K \ L) = pieces ps := by
  classical
  suffices aux : ∀ n A, P A → rank A ≤ n →
      ∃ ps : List (Set Y × Set Y), ps.length ≤ rank A ∧
        (∀ p ∈ ps, Q p.1 ∧ Q p.2) ∧ f '' (A \ L) = pieces ps by
    exact aux (rank K) K hk le_rfl
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    intro A hA hle
    by_cases hs : (support f A L).Nonempty
    · have hd := dec A hA hs
      obtain ⟨ps, hps, hp, he⟩ :=
        ih _ (lt_of_lt_of_le hd hle) _ (stable A hA) le_rfl
      refine ⟨(support f A L, residual f A L) :: ps, ?_, ?_, ?_⟩
      · simp only [List.length_cons]
        exact Nat.succ_le_of_lt (lt_of_le_of_lt hps hd)
      · intro p hmem
        rcases List.mem_cons.mp hmem with rfl | htail
        · exact admissible A hA
        · exact hp p htail
      · rw [projection_split (f := f) (K := A) (L := L), he]
        rfl
    · refine ⟨[], Nat.zero_le _, by simp, ?_⟩
      apply Set.eq_empty_of_forall_notMem
      intro y hy
      exact hs ⟨y, subset_closure hy⟩

end SharpLimits
