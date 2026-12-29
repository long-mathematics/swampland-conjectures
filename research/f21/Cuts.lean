import Mathlib.Topology.MetricSpace.HausdorffDistance
import Mathlib.Tactic.Linarith

/-!
Relaxed closed inequalities for varying compacta.
The two-sided predicate also distinguishes the empty compact set.
This file does not use an o-minimality hypothesis.
-/

noncomputable section
open Metric Set

namespace SharpCuts

variable {X : Type*} [MetricSpace X]

def near (r : ℝ) (A B : Set X) : Prop :=
  ∀ x ∈ A, ∃ y ∈ B, dist x y < r

def close (r : ℝ) (A B : Set X) : Prop :=
  near r A B ∧ near r B A

def level (A : Set X) (f : X → ℝ) (c : ℝ) : Set X :=
  {x | x ∈ A ∧ c ≤ f x}

theorem compact_level {K : Set X} (hk : IsCompact K) {f : X → ℝ}
    (hf : Continuous f) (c : ℝ) : IsCompact (level K f c) :=
  hk.inter_right (isClosed_le continuous_const hf)

theorem margin {K : Set X} (hk : IsCompact K) {f : X → ℝ}
    (hf : Continuous f) (c : ℝ) {ε : ℝ} (he : 0 < ε) :
    ∃ η : ℝ, 0 < η ∧ near ε (level K f (c-η)) (level K f c) := by
  let W := ⋃ y ∈ level K f c, ball y ε
  have ho : IsOpen W := isOpen_biUnion fun _ _ => isOpen_ball
  have hb := hk.inter_right ho.isClosed_compl
  have gap : ∃ η : ℝ, 0 < η ∧ ∀ x ∈ K ∩ Wᶜ, f x < c-η := by
    by_cases hne : (K ∩ Wᶜ).Nonempty
    · obtain ⟨x, hx, hm⟩ := hb.exists_isMaxOn hne hf.continuousOn
      have hlt : f x < c := by
        by_contra! hh
        apply hx.2
        exact mem_iUnion₂.mpr ⟨x, ⟨hx.1, hh⟩, mem_ball_self he⟩
      refine ⟨(c-f x)/2, by linarith, ?_⟩
      intro y hy
      exact lt_of_le_of_lt (hm hy) (by linarith)
    · exact ⟨1, zero_lt_one, fun x hx => (hne ⟨x, hx⟩).elim⟩
  obtain ⟨η, hp, hg⟩ := gap
  refine ⟨η, hp, ?_⟩
  rintro x ⟨hx, hfx⟩
  have hw : x ∈ W := by
    by_contra hn
    exact (not_lt.mpr hfx) (hg x ⟨hx, hn⟩)
  obtain ⟨y, hy, hxy⟩ := mem_iUnion₂.mp hw
  exact ⟨y, hy, mem_ball.mp hxy⟩

/-- If f and g differ by at most 2δ on matched points, relax the
approximant inequality by 2δ. Neither level set need be nonempty. -/
theorem relaxed {K : Set X} (hk : IsCompact K) {f : X → ℝ}
    (hf : Continuous f) (c : ℝ) {ε : ℝ} (he : 0 < ε) :
    ∃ d : ℝ, 0 < d ∧ ∀ δ : ℝ, 0 < δ → δ < d → ∀ (A : Set X) (g : X → ℝ),
      close δ K A →
      (∀ x y, dist x y < δ → |f x - g y| ≤ 2*δ) →
      close ε (level K f c) (level A g (c-2*δ)) := by
  obtain ⟨η, hp, hn⟩ := margin hk hf c (half_pos he)
  refine ⟨min (ε/2) (η/4), lt_min (half_pos he) (by linarith), ?_⟩
  intro δ _ hd A g hclose hfg
  obtain ⟨hε, hη⟩ := lt_min_iff.mp hd
  constructor
  · rintro x ⟨hx, hfx⟩
    obtain ⟨y, hy, hxy⟩ := hclose.1 x hx
    exact ⟨y, ⟨hy, by linarith [(abs_le.mp (hfg x y hxy)).2]⟩, by linarith⟩
  · rintro y ⟨hy, hgy⟩
    obtain ⟨x, hx, hyx⟩ := hclose.2 y hy
    have hxy : dist x y < δ := by rwa [dist_comm]
    have hfx : c-η ≤ f x := by linarith [(abs_le.mp (hfg x y hxy)).1]
    obtain ⟨z, hz, hxz⟩ := hn x ⟨hx, hfx⟩
    exact ⟨z, hz, lt_of_le_of_lt (dist_triangle y x z) (by linarith)⟩

private theorem lower {A B : Set X} {δ : ℝ} (h : near δ B A)
    (hb : B.Nonempty) {x y : X} (hxy : dist x y < δ) :
    infDist x A - 2*δ ≤ infDist y B := by
  apply (le_infDist hb).mpr
  intro b hmem
  obtain ⟨a, ha, hba⟩ := h b hmem
  linarith [dist_triangle4 x y b a, infDist_le_dist_of_mem (x := x) ha]

theorem distance_control {A B : Set X} {δ : ℝ} (h : close δ A B)
    (ha : A.Nonempty) (hb : B.Nonempty) {x y : X} (hxy : dist x y < δ) :
    |infDist x A - infDist y B| ≤ 2*δ := by
  have hyx : dist y x < δ := by rwa [dist_comm]
  exact abs_le.mpr ⟨by linarith [lower h.1 ha hyx], by linarith [lower h.2 hb hxy]⟩

/-- True intersection is the zero superlevel set of negative distance. -/
theorem zero_level {K L : Set X} (hl : IsClosed L) (hne : L.Nonempty) :
    level K (fun x => -infDist x L) 0 = K ∩ L := by
  ext x
  change x ∈ K ∧ 0 ≤ -infDist x L ↔ x ∈ K ∧ x ∈ L
  constructor
  · rintro ⟨hk, h⟩
    refine ⟨hk, ?_⟩
    by_contra hh
    have ht : x ∉ closure L := by rwa [hl.closure_eq]
    linarith [(infDist_pos_iff_notMem_closure hne).mp ht]
  · rintro ⟨hk, h⟩
    exact ⟨hk, by rw [infDist_zero_of_mem h, neg_zero]⟩

end SharpCuts
