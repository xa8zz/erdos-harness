import Mathlib

/-! A weighted one-band draft with arbitrary public erasures. Every tag in
the active band belongs to a single prime group; a move can preempt at most
`s` groups. Prices can include the coupons of all later bands. -/

namespace OrderAudit.BandDraft

variable {T P : Type*} [DecidableEq P]

def mass (w : T → ℝ) (E : Finset T) := ∑ t ∈ E, w t
def group (g : T → P) (w : T → ℝ) (E : Finset T) (p : P) :=
  mass w (E.filter (fun t => g t = p))

private theorem mono {w : T → ℝ} (hw : ∀ t, 0 ≤ w t) {A B : Finset T} (h : A ⊆ B) :
    mass w A ≤ mass w B :=
  Finset.sum_le_sum_of_subset_of_nonneg h (fun t _ _ => hw t)

/-- `Play` permits arbitrary discarded tags and every successful subset of
at most `s` opposing group preemptions, including zero. A terminal trace
has no further unprotected tag; any already-prehit mass is external. -/
inductive Play (s : ℕ) (g : T → P) (w : T → ℝ) : Finset T → ℝ → Prop
  | stop : Play s g w ∅ 0
  | discard {E E' : Finset T} {a : ℝ} : E' ⊆ E → Play s g w E' a → Play s g w E a
  | round {E C E' : Finset T} {a : ℝ} (q : P) (H : Finset P) :
      (∀ p, group g w E p ≤ group g w E q) → H.card ≤ s → q ∉ H →
      C ⊆ E.filter (g · ∈ H) → E' ⊆ E.filter (fun t => g t ≠ q ∧ g t ∉ H) →
      Play s g w E' a → Play s g w E (mass w C + a)

/-- Exact biased coupon for every allowed trace, not a simulation bound. -/
theorem coupon {s : ℕ} {g : T → P} {w : T → ℝ} (hw : ∀ t, 0 ≤ w t)
    {E : Finset T} {a : ℝ} (play : Play s g w E a) : (s+1 : ℝ)*a ≤ s * mass w E := by
  induction play with
  | stop => simp [mass]
  | discard sub _ ih => exact ih.trans (mul_le_mul_of_nonneg_left (mono hw sub) (by positivity))
  | @round E C E' a q H biggest size outside captured remain _ ih =>
    have gp : 0 ≤ group g w E q := Finset.sum_nonneg (fun t _ => hw t)
    have cmax : mass w C ≤ (s:ℝ) * group g w E q := by
      refine (mono hw captured).trans ?_
      calc
        mass w (E.filter (g · ∈ H)) = ∑ p ∈ H, group g w E p := by
          simp only [mass, group, Finset.sum_filter, Finset.sum_comm (s := H) (t := E)]
          apply Finset.sum_congr rfl
          intro t _
          simp
        _ ≤ ∑ _p ∈ H, group g w E q := Finset.sum_le_sum fun p _ => biggest p
        _ = (H.card : ℝ) * group g w E q := by simp
        _ ≤ _ := mul_le_mul_of_nonneg_right (Nat.cast_le.mpr size) gp
    have hsplit : group g w E q + mass w (E.filter (g · ∈ H)) +
        mass w (E.filter (fun t => g t ≠ q ∧ g t ∉ H)) = mass w E := by
      simp only [group, mass, Finset.sum_filter, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro t _
      by_cases ht : g t=q <;> by_cases hp : g t ∈ H <;> simp_all
    have hpart : group g w E q + mass w C + mass w E' ≤ mass w E := by
      rw [← hsplit]
      exact add_le_add (add_le_add_right (mono hw captured) _) (mono hw remain)
    have hpaid := mul_le_mul_of_nonneg_left hpart (show 0 ≤ (s:ℝ) by positivity)
    linarith

/-- Earlier-band hits contribute their *unpaired* price, once; they do not
allow all other groups to escape this band's coupon. -/
theorem coupon_prehit {s : ℕ} {g : T → P} {w : T → ℝ} (hw : ∀ t, 0 ≤ w t)
    {E : Finset T} {a : ℝ} (play : Play s g w E a) (pre : ℝ) :
    (s+1 : ℝ)*(pre+a) ≤ s*(mass w E+pre)+pre := by linarith [coupon hw play]

/-- Varying-cost biased groups. `w` is the unprotected discounted price;
preemption of a group unfreezes value `(1 + b p)*w`. -/
inductive VarPlay (g : T → P) (w : T → ℝ) (b : P → ℝ) : Finset T → ℝ → Prop
  | stop : VarPlay g w b ∅ 0
  | discard {E E' : Finset T} {a : ℝ} : E' ⊆ E → VarPlay g w b E' a → VarPlay g w b E a
  | round {E C E' : Finset T} {a : ℝ} (q : P) (H : Finset P) :
      (∀ p, group g w E p ≤ group g w E q) → (∑ p ∈ H, b p) ≤ 1 → q ∉ H →
      C ⊆ E.filter (g · ∈ H) → E' ⊆ E.filter (fun t => g t ≠ q ∧ g t ∉ H) →
      VarPlay g w b E' a → VarPlay g w b E (mass (fun t => (1+b (g t))*w t) C + a)

theorem variable_coupon {g : T → P} {w : T → ℝ} {b : P → ℝ} (hw : ∀ t, 0 ≤ w t)
    (hb : ∀ p, 0 ≤ b p) {E : Finset T} {a : ℝ} (play : VarPlay g w b E a) :
    a ≤ mass w E := by
  classical
  induction play with
  | stop => simp [mass]
  | discard sub _ ih => exact ih.trans (mono hw sub)
  | @round E C E' a q H biggest budget outside captured remain _ ih =>
    have gp : 0 ≤ group g w E q := Finset.sum_nonneg (fun t _ => hw t)
    have increase : mass (fun t => b (g t)*w t) C ≤ group g w E q := by
      refine (mono (fun t => mul_nonneg (hb (g t)) (hw t)) captured).trans ?_
      calc
        _ = ∑ p ∈ H, b p * group g w E p := by
          simp only [mass, group, Finset.sum_filter, Finset.mul_sum,
            Finset.sum_comm (s := H) (t := E)]
          apply Finset.sum_congr rfl
          intro t _
          simp [mul_ite]
        _ ≤ ∑ p ∈ H, b p * group g w E q := Finset.sum_le_sum fun p _ =>
          mul_le_mul_of_nonneg_left (biggest p) (hb p)
        _ ≤ _ := by rw [← Finset.sum_mul]; simpa using mul_le_mul_of_nonneg_right budget gp
    have hsplit : group g w E q + mass w (E.filter (g · ∈ H)) +
        mass w (E.filter (fun t => g t ≠ q ∧ g t ∉ H)) = mass w E := by
      simp only [group, mass, Finset.sum_filter, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl (fun t _ => by by_cases ht : g t=q <;> by_cases hp : g t ∈ H <;> simp_all)
    have hpart : group g w E q + mass w C + mass w E' ≤ mass w E := by
      rw [← hsplit]
      exact add_le_add (add_le_add_right (mono hw captured) _) (mono hw remain)
    have he : mass (fun t => (1+b (g t))*w t) C = mass w C + mass (fun t => b (g t)*w t) C := by
      simp [mass, add_mul, Finset.sum_add_distrib]
    linarith

end OrderAudit.BandDraft
