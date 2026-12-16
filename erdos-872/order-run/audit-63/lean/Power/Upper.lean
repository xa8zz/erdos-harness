import Power.Game
import Power.Mertens

/-! A power-log bound for both starts of the primitive-set game on `[2,n]`. -/

noncomputable section
open Real Filter OrderAudit

namespace OrderAudit.Elementary

lemma loss_fifteen : LossEstimate 15 := by
  intro X A hA h
  have hsum := mertensPSeries (by norm_num : (-(3 / 2) : ℝ) < -1)
  apply (log_loss X A hA h).trans
  apply mul_le_mul_of_nonneg_right _ (scale_pos A).le
  apply mul_le_mul_of_nonneg_right _ (Nat.cast_nonneg _)
  linarith

lemma elementary_cover : CoverEstimate 44 := by
  have hm : ReciprocalEstimate 9 := band_reciprocal
  have he : exp (3/10 * 9) ≤ 27 := by
    calc
      _ ≤ exp ((3:ℕ) * 1) := exp_le_exp.mpr (by norm_num)
      _ = (exp 1) ^ 3 := exp_nat_mul _ _
      _ ≤ (3:ℝ) ^ 3 := pow_le_pow_left₀ (exp_pos _).le exp_one_lt_three.le _
      _ = _ := by norm_num
  intro N A hA h
  exact (cover hm loss_fifteen N A hA h).trans
    (mul_le_mul_of_nonneg_right (by linarith) (Nat.cast_nonneg _))

end OrderAudit.Elementary

namespace Erdos872

theorem both_log_bound :
    ∃ C : ℝ, ∀ n : ℕ, max (L n : ℝ) (OrderAudit.shortFirst n : ℝ) ≤
      C * n / (1 + Real.log n) ^ (1/5000 : ℝ) := by
  obtain ⟨C, h⟩ := Elementary.game_rate Elementary.elementary_cover
  exact ⟨C, fun n => by rw [mul_div_assoc]; exact h n⟩

theorem both_log_power :
    ∀ᶠ n : ℕ in atTop, max (L n : ℝ) (OrderAudit.shortFirst n : ℝ) ≤
      (n : ℝ) / (Real.log n) ^ (1/10000 : ℝ) :=
  Elementary.power_of_cover Elementary.elementary_cover

theorem L_log_power :
    ∀ᶠ n : ℕ in atTop, (L n : ℝ) ≤ (n : ℝ) / (Real.log n) ^ (1/10000 : ℝ) :=
  both_log_power.mono fun _ h => (le_max_left _ _).trans h

#check both_log_bound
#print axioms both_log_bound
#check both_log_power
#print axioms both_log_power
#check L_log_power
#print axioms L_log_power

end Erdos872
