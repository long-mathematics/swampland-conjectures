import Std

/-!
The support calculation in research/d13/README.md. Positive coefficients only.
An entry (k,b) has KK label k and weight b/k. B/C is the species weight.
Everything here is integer arithmetic. No physical assumptions are verified.
-/
namespace D13

-- The allowed triples (degree, species weight, leading weight).
def answer (B C E peak : Nat) : Bool :=
  let D := 840*C*C
  (E == D   && B == C     && peak == 420)  ||
  (E == 2*D && B == C     && peak == 840)  ||
  (E == 3*D && B == C     && peak == 1260) ||
  (E == 3*D && 2*B == 3*C && peak == 840)  ||
  (E == 4*D && B == 2*C   && peak == 840)  ||
  (E == 4*D && 3*B == 5*C && peak == 1260) ||
  (E == 5*D && B == 2*C   && peak == 1260) ||
  (E == 6*D && B == 2*C   && peak == 1260) ||
  (E == 7*D && 3*B == 7*C && peak == 1260)

def walk (mix : Bool) (B C : Nat) : Nat → Nat → Nat → Nat → Nat → Bool
  | 0, _, _, _, _ => true
  | f+1, m, r, e, p =>
    if m == 0 then
      (if mix then r == 0 else r != 0) || e > 7*(840*C*C) ||
        e % (840*C*C) != 0 || answer B C e p
    else
      (List.range m).all fun i =>
        let k := i+1
        let lo := k*B/C
        let hi := min ((k*B+r)/C) (k*(k+2))
        (List.range (hi-lo)).all fun j =>
          let b := lo+j+1
          let q := C*b-k*B
          let t := e+420/k*q*q
          t > 7*(840*C*C) || walk mix B C f (m-k) (r-q) t (max p (420/k*b))

def run (mix : Bool) (m B : Nat) : Bool :=
  let C := if mix then 2 else m+2
  let p := if mix then 210*B else 0
  walk mix B C 8 m (2*B) (840*B*B) p

def allCases : Bool :=
  ((List.range 7).all fun m => (List.range 4).all fun j => run true m (j+1)) &&
  ((List.range 7).all fun i => (List.range 21).all fun j =>
    (j+1)*(j+1) > 7*(i+1)*(i+3) || run false (i+1) (j+1))

set_option maxHeartbeats 10000000 in
set_option maxRecDepth 100000 in
theorem checked : allCases = true := by decide +kernel


abbrev Support := List (Nat × Nat)

def dim : Support → Nat
  | [] => 0
  | (k,_)::xs => k+dim xs

def spend (B C : Nat) : Support → Nat
  | [] => 0
  | (k,b)::xs => (C*b-k*B)+spend B C xs

def energy (B C : Nat) : Support → Nat
  | [] => 0
  | (k,b)::xs => 420/k*(C*b-k*B)*(C*b-k*B)+energy B C xs

def best : Support → Nat
  | [] => 0
  | (k,b)::xs => max (420/k*b) (best xs)

def room (mix : Bool) (used left : Nat) : Prop :=
  if mix then used < left else used = left

def active (B C : Nat) (xs : Support) : Prop :=
  ∀ x ∈ xs, 0 < x.1 ∧ x.1*B < C*x.2 ∧ x.2 ≤ x.1*(x.1+2)

theorem complete {mix : Bool} {B C : Nat} (hc : 0 < C)
    (xs : Support) {f m r e p : Nat}
    (hf : m < f) (hd : dim xs = m) (ha : active B C xs)
    (hr : room mix (spend B C xs) r)
    (he : e + energy B C xs ≤ 7*(840*C*C))
    (hi : (e + energy B C xs) % (840*C*C) = 0)
    (hw : walk mix B C f m r e p = true) :
    answer B C (e + energy B C xs) (max p (best xs)) = true := by
  induction xs generalizing f m r e p with
  | nil =>
    simp only [dim] at hd
    subst m
    cases f with
    | zero => omega
    | succ f =>
      simp only [energy, Nat.add_zero] at he hi
      simp only [energy, best, Nat.add_zero, Nat.max_zero]
      cases mix <;> simp [room, spend] at hr <;>
        simp [walk, hr, Nat.not_lt.mpr he, hi, Nat.ne_of_gt] at hw
      · exact hw
      · exact hw
  | cons h xs ih =>
    obtain ⟨k,b⟩ := h
    simp only [dim] at hd
    simp only [active, List.forall_mem_cons] at ha
    obtain ⟨⟨hk,hpos,hcap⟩,ht⟩ := ha
    simp only [spend] at hr
    simp only [energy] at he hi
    have budget : C*b-k*B+spend B C xs ≤ r := by
      cases mix <;> simp only [room, ite_true, Bool.false_eq_true, ite_false] at hr <;> omega
    have tail : room mix (spend B C xs) (r-(C*b-k*B)) := by
      cases mix <;> simp [room] at hr ⊢ <;> omega
    have lo : k*B/C < b := (Nat.div_lt_iff_lt_mul hc).mpr (by rw [Nat.mul_comm b C]; exact hpos)
    have hi' : b ≤ min ((k*B+r)/C) (k*(k+2)) := by
      apply Nat.le_min.mpr
      refine ⟨(Nat.le_div_iff_mul_le hc).mpr ?_,hcap⟩
      rw [Nat.mul_comm b C]
      omega
    cases f with
    | zero => omega
    | succ f =>
      have hm : m ≠ 0 := by omega
      rw [walk, ite_eq_right (by simpa using hm : ¬ (m == 0) = true)] at hw
      have h₁ := List.all_eq_true.mp hw (k-1) (List.mem_range.mpr (by omega))
      simp only [Nat.sub_add_cancel hk] at h₁
      have h₂ := List.all_eq_true.mp h₁ (b-k*B/C-1) (List.mem_range.mpr (by omega))
      have idx : k*B/C+(b-k*B/C-1)+1 = b := by omega
      have small : ¬ 7*(840*C*C) < e+420/k*(C*b-k*B)*(C*b-k*B) := by omega
      simp only [idx, Bool.or_eq_true, decide_eq_true_eq, gt_iff_lt, small, false_or] at h₂
      rw [← Nat.add_assoc] at he hi
      simp only [energy, best, ← Nat.add_assoc, ← Nat.max_assoc]
      exact ih (by omega) (by omega) ht tail he hi h₂

theorem classify (mix : Bool) (B : Nat) (xs : Support)
    (hB : 0 < B)
    (caps : if mix then dim xs ≤ 6 ∧ B ≤ 4 else
      0 < dim xs ∧ dim xs ≤ 7 ∧ B*B ≤ 7*dim xs*(dim xs+2))
    (C : Nat) (hc : C = if mix then 2 else dim xs+2)
    (ha : active B C xs)
    (hr : room mix (spend B C xs) (2*B))
    (he : 840*B*B + energy B C xs ≤ 7*(840*C*C))
    (hi : (840*B*B + energy B C xs) % (840*C*C) = 0) :
    answer B C (840*B*B + energy B C xs)
      (max (if mix then 210*B else 0) (best xs)) = true := by
  have h := checked
  simp only [allCases, Bool.and_eq_true, List.all_eq_true, List.mem_range] at h
  have hrun : run mix (dim xs) B = true := by
    cases mix
    · simp at caps
      obtain ⟨hp,hu,hb⟩ := caps
      have htop : B ≤ 21 := by
        apply Nat.le_of_not_lt
        intro hn
        have a := Nat.mul_le_mul (show 22 ≤ B by omega) (show 22 ≤ B by omega)
        have d := Nat.mul_le_mul (Nat.mul_le_mul_left 7 hu) (Nat.add_le_add_right hu 2)
        omega
      have claim := h.2 (dim xs-1) (by omega) (B-1) (by omega)
      have t : dim xs-1+3 = dim xs+2 := by omega
      simp only [Nat.sub_add_cancel hp, Nat.sub_add_cancel hB, t,
        Bool.or_eq_true, decide_eq_true_eq, gt_iff_lt, Nat.not_lt.mpr hb, false_or] at claim
      exact claim
    · simp at caps
      have claim := h.1 (dim xs) (by omega) (B-1) (by omega)
      simpa only [Nat.sub_add_cancel hB] using claim
  subst C
  have hm : dim xs < 8 := by cases mix <;> simp at caps <;> omega
  exact complete (by cases mix <;> simp) xs hm rfl ha hr he hi hrun

#print axioms classify
end D13
