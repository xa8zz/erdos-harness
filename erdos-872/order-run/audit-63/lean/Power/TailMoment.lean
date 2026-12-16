import Power.PrimeMoment

/-! From a uniform tail to a `6/5` moment by dyadic summation and Bernoulli's inequality. -/

noncomputable section

namespace OrderAudit.Elementary

open Finset Real

private lemma dyadic_layer (y : ℝ) (K : ℕ) :
    min y ((2 : ℝ) ^ K) ≤
      1 + ∑ j ∈ range K, if (2 : ℝ) ^ j ≤ y then (2 : ℝ) ^ j else 0 := by
  induction K with
  | zero => simp
  | succ K ih =>
    rw [sum_range_succ, ← add_assoc]
    by_cases h : (2 : ℝ) ^ K ≤ y
    · rw [if_pos h]
      rw [min_eq_right h] at ih
      have ht := min_le_right y ((2 : ℝ) ^ (K + 1))
      rw [pow_succ]
      rw [pow_succ] at ht
      linarith
    · rw [if_neg h, add_zero]
      rw [min_eq_left (le_of_not_ge h)] at ih
      exact (min_le_left _ _).trans ih

private lemma half_moment {δ C : ℝ} (hd : 0 < δ) (hC : 0 ≤ C)
    (s : Finset ℕ) (w x : ℕ → ℝ) (M : ℝ)
    (hM : 0 ≤ M) (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 1 ≤ x i)
    (hmass : (∑ i ∈ s, w i) ≤ M)
    (htail : ∀ t : ℝ, 1 ≤ t →
      (∑ i ∈ s with t ≤ x i, w i) * t ^ δ ≤ C * M) :
    (∑ i ∈ s, w i * x i ^ (δ / 2)) ≤ (1 + 2 * C) * M := by
  let b := δ / 2
  let y := fun i => x i ^ b
  have hb : 0 < b := by dsimp [b]; positivity
  have hy (i : ℕ) (hi : i ∈ s) : 0 ≤ y i :=
    rpow_nonneg (zero_le_one.trans (hx i hi)) _
  obtain ⟨K, hK⟩ := pow_unbounded_of_one_lt (∑ i ∈ s, y i) (by norm_num : (1 : ℝ) < 2)
  have hbound (i : ℕ) (hi : i ∈ s) : y i ≤ (2 : ℝ) ^ K :=
    (single_le_sum (f := y) (fun j hj => hy j hj) hi).trans hK.le
  have hdy (j : ℕ) :
      (∑ i ∈ s, w i * (if (2 : ℝ) ^ j ≤ y i then (2 : ℝ) ^ j else 0)) ≤
        C * M * (1 / (2 : ℝ)) ^ j := by
    let t := ((2 : ℝ) ^ j) ^ b⁻¹
    have ht : 1 ≤ t := one_le_rpow (one_le_pow₀ (by norm_num)) (inv_nonneg.mpr hb.le)
    have ht0 := zero_le_one.trans ht
    have htb : t ^ b = (2 : ℝ) ^ j := by
      dsimp [t]
      rw [← rpow_mul (by positivity), inv_mul_cancel₀ hb.ne', rpow_one]
    have htd : t ^ δ = ((2 : ℝ) ^ j) ^ 2 := by
      rw [← htb, ← rpow_mul_natCast ht0]
      congr 1
      dsimp [b]
      ring
    have hf : s.filter (fun i => (2 : ℝ) ^ j ≤ y i) =
        s.filter (fun i => t ≤ x i) := by
      ext i
      simp only [mem_filter]
      apply and_congr_right
      intro hi
      rw [← htb]
      exact rpow_le_rpow_iff ht0 (zero_le_one.trans (hx i hi)) hb
    calc
      _ = (∑ i ∈ s with (2 : ℝ) ^ j ≤ y i, w i) * (2 : ℝ) ^ j := by
        rw [sum_filter, sum_mul]
        apply sum_congr rfl
        intro i hi
        split_ifs <;> simp
      _ = (∑ i ∈ s with t ≤ x i, w i) * (2 : ℝ) ^ j := by rw [hf]
      _ ≤ _ := by
        rw [div_pow, one_pow, one_div, ← div_eq_mul_inv, le_div_iff₀ (by positivity), mul_assoc, ← pow_two,
          ← htd]
        exact htail t ht
  calc
    (∑ i ∈ s, w i * x i ^ (δ / 2)) ≤
        ∑ i ∈ s, w i * (1 + ∑ j ∈ range K, if (2 : ℝ) ^ j ≤ y i then (2 : ℝ) ^ j else 0) := by
      apply sum_le_sum
      intro i hi
      apply mul_le_mul_of_nonneg_left _ (hw i hi)
      simpa only [min_eq_left (hbound i hi)] using dyadic_layer (y i) K
    _ = (∑ i ∈ s, w i) +
        ∑ j ∈ range K, ∑ i ∈ s, w i * (if (2 : ℝ) ^ j ≤ y i then (2 : ℝ) ^ j else 0) := by
      simp only [mul_add, mul_one, mul_sum, sum_add_distrib]
      rw [sum_comm]
    _ ≤ M + ∑ j ∈ range K, C * M * (1 / (2 : ℝ)) ^ j :=
      add_le_add hmass (sum_le_sum fun j _ => hdy j)
    _ ≤ _ := by
      rw [← mul_sum]
      linarith [mul_le_mul_of_nonneg_left (sum_geometric_two_le K) (mul_nonneg hC hM)]

theorem small_moment {c : ℝ} (hc : c ≤ 1 / 2500)
    (s : Finset ℕ) (w x : ℕ → ℝ) (M : ℝ)
    (hM : 0 ≤ M) (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 1 ≤ x i)
    (hmass : (∑ i ∈ s, w i) ≤ M)
    (htail : ∀ t : ℝ, 1 ≤ t → (∑ i ∈ s with t ≤ x i, w i) * t ^ delta ≤ 94 * M) :
    (∑ i ∈ s, w i * x i ^ c) ≤ (6 / 5 : ℝ) * M := by
  have hbnd := half_moment delta_pos (by norm_num : (0 : ℝ) ≤ 94) s w x M hM hw hx hmass htail
  have hpoint (i : ℕ) (hi : i ∈ s) :
      x i ^ c ≤ 29/25 + x i ^ (delta/2) / 5000 := by
    have hi0 := zero_le_one.trans (hx i hi)
    have hz : (0:ℝ) ≤ x i ^ c := rpow_nonneg hi0 _
    have hbern := one_add_mul_sub_le_pow (by linarith : (-1 : ℝ) ≤ x i ^ c / (6/5)) 30
    rw [div_pow, ← rpow_mul_natCast hi0] at hbern
    have hp := rpow_le_rpow_of_exponent_le (hx i hi)
      (show c * ((30:ℕ):ℝ) ≤ delta/2 by norm_num [delta]; linarith)
    norm_num at hbern hp
    linarith [rpow_nonneg hi0 (delta/2)]
  calc
    _ ≤ ∑ i ∈ s, w i * (29/25 + x i ^ (delta/2) / 5000) :=
      sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hpoint i hi) (hw i hi)
    _ = (∑ i ∈ s, w i) * (29/25) + (∑ i ∈ s, w i * x i ^ (delta/2)) / 5000 := by
      simp only [mul_add, mul_div_assoc, sum_add_distrib, sum_div, sum_mul]
    _ ≤ _ := by linarith

end OrderAudit.Elementary
