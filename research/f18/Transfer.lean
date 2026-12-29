import Mathlib.Data.Matrix.Basic
import Mathlib.LinearAlgebra.Matrix.Defs
import Mathlib.Tactic.Ring
import Mathlib.RingTheory.Ideal.Span

/-!
Linear transfer and the integral pairing ideal for F18.
The geometric comparison hypotheses in README.md are inputs.
No number-theoretic comparison theorem is assumed as an axiom in this file.
-/

namespace ChargeTransport

section Matrices

variable {D I J G K L : Type*} [Fintype D]
  [Field K] [CharZero K] [Field L] [CharZero L]

/-- One-way transfer of rational homogeneous linear relations in the entries. -/
def Transfers (r : G → Matrix D D K) (s : G → Matrix D D L) : Prop :=
  ∀ c : D → D → ℚ,
    (∀ g, (∑ i, ∑ j, (c i j : K) * r g i j) = 0) →
    ∀ g, (∑ i, ∑ j, (c i j : L) * s g i j) = 0

private theorem entry (U V : Matrix J D ℚ) (A B : Matrix D I ℚ)
    (M : Matrix D D K) (a : J) (b : I) :
    ((U.map (Rat.castHom K) * M * A.map (Rat.castHom K)) a b -
     (V.map (Rat.castHom K) * M * B.map (Rat.castHom K)) a b) =
      ∑ j, ∑ i, ((U a i * A j b - V a i * B j b : ℚ) : K) * M i j := by
  simp only [Matrix.mul_apply, Matrix.map_apply, Finset.sum_mul, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
  have cast (q : ℚ) : Rat.castHom K q = (q : K) := rfl
  simp only [Rat.cast_sub, Rat.cast_mul, cast]
  ring

/-- Transfer equalities between two rational composites of a variable matrix. -/
theorem composites {r : G → Matrix D D K} {s : G → Matrix D D L}
    (h : Transfers r s) (U V : Matrix J D ℚ) (A B : Matrix D I ℚ)
    (he : ∀ g, U.map (Rat.castHom K) * r g * A.map (Rat.castHom K) =
      V.map (Rat.castHom K) * r g * B.map (Rat.castHom K)) :
    ∀ g, U.map (Rat.castHom L) * s g * A.map (Rat.castHom L) =
      V.map (Rat.castHom L) * s g * B.map (Rat.castHom L) := by
  intro g
  ext a b
  apply sub_eq_zero.mp
  rw [entry, Finset.sum_comm]
  apply h (fun i j => U a i * A j b - V a i * B j b) _ g
  intro t
  rw [Finset.sum_comm, ← entry, he t, sub_self]

/-- The columns of A include a chosen source embedding. The rows of B extract
a chosen target embedding. A nonmatching embedding gives the zero block. -/
theorem intertwine [Fintype I] [Fintype J]
    {r : G → Matrix D D K} {s : G → Matrix D D L} (h : Transfers r s)
    (A : Matrix D I ℚ) (B : Matrix J D ℚ) (P : Matrix I I ℚ) (Q : Matrix J J ℚ)
    (matchesEmbedding : G → Prop)
    (onBlock : ∀ g, matchesEmbedding g →
      (B.map (Rat.castHom K) * r g * A.map (Rat.castHom K)) * P.map (Rat.castHom K) =
      Q.map (Rat.castHom K) * (B.map (Rat.castHom K) * r g * A.map (Rat.castHom K)))
    (offBlock : ∀ g, ¬ matchesEmbedding g →
      B.map (Rat.castHom K) * r g * A.map (Rat.castHom K) = 0) :
    ∀ g, (B.map (Rat.castHom L) * s g * A.map (Rat.castHom L)) * P.map (Rat.castHom L) =
      Q.map (Rat.castHom L) * (B.map (Rat.castHom L) * s g * A.map (Rat.castHom L)) := by
  have eqK : ∀ g, B.map (Rat.castHom K) * r g * (A * P).map (Rat.castHom K) =
      (Q * B).map (Rat.castHom K) * r g * A.map (Rat.castHom K) := by
    intro g
    have rel : (B.map (Rat.castHom K) * r g * A.map (Rat.castHom K)) * P.map (Rat.castHom K) =
        Q.map (Rat.castHom K) * (B.map (Rat.castHom K) * r g * A.map (Rat.castHom K)) := by
      by_cases hmatch : matchesEmbedding g
      · exact onBlock g hmatch
      · rw [offBlock g hmatch, Matrix.zero_mul, Matrix.mul_zero]
    simpa only [Matrix.map_mul, Matrix.mul_assoc] using rel
  intro g
  simpa only [Matrix.map_mul, Matrix.mul_assoc] using composites h B (Q * B) (A * P) A eqK g

end Matrices

section Lattices

variable {H H' V V' R : Type*} [CommRing R]

/-- The plane is cut out in the ambient vector space. The two input
vectors belong to the integral lattice. No integral projector is needed. -/
def values (i : H → V) (p : V → V) (q : H → H → R) : Set R :=
  {r | ∃ x y, p (i x) = i x ∧ p (i y) = i y ∧ r = q x y}

/-- Local descent of the ideal of pairings, allowing a unit similitude. -/
theorem pairingIdeal (i : H → V) (j : H' → V') (p : V → V) (p' : V' → V')
    (q : H → H → R) (q' : H' → H' → R) (e : H ≃ H') (f : V ≃ V') (u : Rˣ)
    (extend : ∀ x, f (i x) = j (e x))
    (inter : ∀ v, f (p v) = p' (f v))
    (sim : ∀ x y, q' (e x) (e y) = (u : R) * q x y) :
    Ideal.span (values i p q) = Ideal.span (values j p' q') := by
  have fix (x : H) : p (i x) = i x ↔ p' (j (e x)) = j (e x) := by
    rw [← f.injective.eq_iff, inter, extend]
  apply le_antisymm
  · apply Ideal.span_le.mpr
    rintro r ⟨x, y, hx, hy, rfl⟩
    have hy' : q' (e x) (e y) ∈ Ideal.span (values j p' q') :=
      Ideal.subset_span ⟨e x, e y, (fix x).mp hx, (fix y).mp hy, rfl⟩
    have hu := Ideal.mul_mem_left _ (↑(u⁻¹) : R) hy'
    change q x y ∈ Ideal.span (values j p' q')
    simpa only [sim, ← mul_assoc, Units.inv_mul, one_mul] using hu
  · apply Ideal.span_le.mpr
    rintro r ⟨x', y', hx, hy, rfl⟩
    obtain ⟨x, rfl⟩ := e.surjective x'
    obtain ⟨y, rfl⟩ := e.surjective y'
    rw [sim]
    exact Ideal.mul_mem_left _ _ (Ideal.subset_span ⟨x, y, (fix x).mpr hx, (fix y).mpr hy, rfl⟩)

end Lattices

#print axioms intertwine
#print axioms pairingIdeal

end ChargeTransport
