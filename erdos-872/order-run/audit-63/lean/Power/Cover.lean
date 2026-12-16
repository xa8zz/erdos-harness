import Power.Dense

/-! An elementary, uniform power saving for the uncovered set on the dilated board. -/

noncomputable section
namespace OrderAudit.Elementary
open Finset Real Roots

def ReciprocalEstimate (C : ℝ) : Prop :=
  ∀ X A : ℕ, 1 ≤ A → A ≤ X →
    (∑ p ∈ band X A, (1:ℝ)/p) ≤ log (scale X / scale A) + C

def LossEstimate (C : ℝ) : Prop :=
  ∀ X A : ℕ, 1 ≤ A → A ≤ X →
    (∑ n ∈ Icc 1 X, (log X - ∑ p ∈ factors (band X A) n, log p)) ≤ C * X * scale A

def CoverEstimate (C : ℝ) : Prop :=
  ∀ N A : ℕ, 1 ≤ A → A ≤ N/A →
    ((missing N (N/A)).card : ℝ) * (scale N / scale A) ^ delta ≤ C * (N/A : ℕ)

lemma scale_compare {N A : ℕ} (hA : 1 ≤ A) (h : A ≤ N/A) :
    scale N ≤ log (N/A : ℕ) + 2 * scale A := by
  let X := N / A
  have hX : 1 ≤ X := hA.trans h
  have hXN : X ≤ N := Nat.div_le_self _ _
  have hN : 1 ≤ N := hX.trans hXN
  have hineq : N ≤ 2 * X * A :=
    (Nat.lt_mul_div_succ N hA).le.trans (by
      rw [mul_comm A]
      exact Nat.mul_le_mul_right A (by dsimp [X]; omega))
  have hl := log_le_log (Nat.cast_pos.mpr hN)
    (Nat.cast_le.mpr hineq : (N : ℝ) ≤ ↑(2 * X * A))
  push_cast at hl
  rw [log_mul (by positivity) (by positivity), log_mul (by positivity) (by positivity)] at hl
  have ha' := log_nonneg (show (1:ℝ) ≤ A by exact_mod_cast hA)
  have ht := log_le_sub_one_of_pos (show (0:ℝ) < 2 by norm_num)
  change scale N ≤ log (X : ℝ) + 2 * scale A
  unfold scale
  linarith

theorem cover {C D : ℝ} (hC : ReciprocalEstimate C) (hD : LossEstimate D) :
    CoverEstimate (D + 2 + exp (3/10 * C)) := by
  intro N A hA h
  let X := N/A
  let R := scale N / scale A
  let P := band X A
  have hX : 1 ≤ X := hA.trans h
  have hXN : X ≤ N := Nat.div_le_self _ _
  have hP : ∀ p ∈ P, p.Prime := fun _ hp => (mem_filter.mp hp).2
  have ha := scale_pos A
  have hR : 1 ≤ R := (one_le_div ha).mpr (scale_mono hA (h.trans hXN))
  have hR0 : 0 < R := zero_lt_one.trans_le hR
  have hl (n : ℕ) (hn : n ∈ Icc 1 X) : 0 ≤ loss N P n :=
    loss_nonneg (mem_Icc.mp hn).1 ((mem_Icc.mp hn).2.trans hXN) hP
  have hsum :
      (∑ n ∈ Icc 1 X, loss N P n / scale A) ≤ (D + 2) * X := by
    rw [← sum_div, div_le_iff₀ ha]
    have step (n : ℕ) (_ : n ∈ Icc 1 X) :
        loss N P n ≤ (log X - ∑ p ∈ factors P n, log p) + 2 * scale A := by
      unfold loss
      linarith [show scale N ≤ log X + 2 * scale A from scale_compare hA h]
    refine (sum_le_sum step).trans ?_
    rw [sum_add_distrib, sum_const, Nat.card_Icc, nsmul_eq_mul]
    simp only [Nat.add_sub_cancel]
    have he : (∑ n ∈ Icc 1 X, (log X - ∑ p ∈ factors P n, log p)) ≤ D * X * scale A :=
      hD X A hA h
    linarith
  have hm :
      (∑ n ∈ Icc 1 X, rank P n / R ^ (3/10 : ℝ)) ≤ exp (3/10 * C) * X := by
    rw [← sum_div, div_le_iff₀ (by positivity : 0 < R ^ (3/10 : ℝ))]
    have he : (∑ p ∈ P, (1:ℝ)/p) ≤ log R + C := by
      refine (hC X A hA h).trans (add_le_add_left ?_ _)
      exact log_le_log (div_pos (scale_pos X) ha)
        (div_le_div_of_nonneg_right (scale_mono hX hXN) ha.le)
    refine (rank_moment P hP X).trans ?_
    rw [rpow_def_of_pos hR0, mul_right_comm, ← exp_add, mul_comm _ (X : ℝ)]
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    exact exp_le_exp.mpr (by linarith)
  have hstep (n : ℕ) (hn : n ∈ missing N X) :
      R ^ delta ≤ loss N P n / scale A + rank P n / R ^ (3/10 : ℝ) := by
    have hx := (mem_filter.mp hn).1
    apply rank_or_loss hR (div_nonneg (hl n hx) ha.le)
    have he := doubling hXN hn (factors P n) (fun _ hp =>
      ⟨hP _ (mem_filter.mp hp).1, (mem_filter.mp hp).2⟩)
    rw [div_mul_eq_mul_div]
    exact div_le_div_of_nonneg_right he ha.le
  calc
    _ = ∑ _n ∈ missing N X, R ^ delta := by simp [R, X]
    _ ≤ ∑ n ∈ Icc 1 X, (loss N P n / scale A + rank P n / R ^ (3/10 : ℝ)) :=
      (sum_le_sum hstep).trans (sum_le_sum_of_subset_of_nonneg (filter_subset _ _)
        (fun n hn _ => add_nonneg (div_nonneg (hl n hn) ha.le)
          (div_nonneg (rank_nonneg P n) (by positivity))))
    _ ≤ _ := by
      rw [sum_add_distrib, add_mul]
      exact add_le_add hsum hm

end OrderAudit.Elementary
