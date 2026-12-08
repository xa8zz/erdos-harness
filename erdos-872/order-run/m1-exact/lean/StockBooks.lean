import Mathlib.Tactic

open scoped BigOperators
open Finset

namespace Erdos872.StockBooks

noncomputable section

variable {I : Type*} [Fintype I] [DecidableEq I]

def cash (w x : I → ℝ) : ℝ := ∑ j, w j * x j

theorem exhaustion_step (w p x y c : I → ℝ) (i : I)
    (bal : ∀ j, x j = y j + c j + if j = i then 1 else 0)
    (cover : cash w c - cash p c ≤ p i) : cash w c + cash p y ≤ cash p x := by
  have h : cash p x = cash p y + cash p c + p i := by
    unfold cash
    calc
      ∑ j, p j * x j =
          ∑ j, (p j * y j + p j * c j + if j = i then p i else 0) := by
            apply sum_congr rfl
            intro j _
            rw [bal j]
            by_cases e : j = i <;> simp [e] <;> ring
      _ = _ := by simp [sum_add_distrib]
  linarith

theorem phase_upper (reserve reward : ℕ → ℝ)
    (step : ∀ k, reward k + reserve (k + 1) ≤ reserve k) (n : ℕ) :
    (∑ k ∈ range n, reward k) + reserve n ≤ reserve 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ]
    linarith [step n]

theorem repair_cover {p h d b t : ℝ} (hd : 0 ≤ d) (hb : 0 ≤ b)
    (ht : t ≤ b) (gap : h ≤ p - d) :
    h + d / (b + 1) * t ≤ p - d / (b + 1) := by
  have hp : 0 < b + 1 := by linarith
  have e := div_mul_cancel₀ d (ne_of_gt hp)
  have q := mul_le_mul_of_nonneg_left ht (div_nonneg hd (le_of_lt hp))
  nlinarith

theorem repair_margin {v gross d b y : ℝ} (hd : 0 ≤ d) (hb : 0 ≤ b)
    (large : b + 1 ≤ y) (repair : v ≤ gross - d / (b + 1) * y) :
    d ≤ gross - v := by
  have hp : 0 < b + 1 := by linarith
  have e := div_mul_cancel₀ d (ne_of_gt hp)
  have q := mul_le_mul_of_nonneg_left large (div_nonneg hd (le_of_lt hp))
  nlinarith

omit [DecidableEq I] in
theorem centered_bounds (v : I → ℝ) (lower : ∀ i, -1 ≤ v i)
    (center : ∑ i, v i = 0) (i : I) : v i ≤ Fintype.card I - 1 := by
  have h := single_le_sum (s := (univ : Finset I)) (f := fun j => v j + 1)
    (fun j _ => (by linarith [lower j] : 0 ≤ v j + 1)) (mem_univ i)
  simp [sum_add_distrib, center] at h
  linarith

def nextDeficit (v μ : I → ℝ) (k j : I) := v j + μ j - (if j = k then 1 else 0)

theorem deficit_round (v μ : I → ℝ) (k : I) (lower : ∀ j, -1 ≤ v j)
    (center : ∑ j, v j = 0) (pos : ∀ j, 0 ≤ μ j) (mass : ∑ j, μ j = 1)
    (largest : ∀ j, v j + μ j ≤ v k + μ k) :
    (∑ j, nextDeficit v μ k j = 0) ∧
    (∀ j, -1 ≤ nextDeficit v μ k j ∧ nextDeficit v μ k j ≤ Fintype.card I - 1) := by
  have hk : 0 ≤ v k + μ k := by
    by_contra! bad
    have h : ∑ j, (v j + μ j) ≤ 0 :=
      sum_nonpos (fun j _ => le_trans (largest j) (le_of_lt bad))
    simp [sum_add_distrib, center, mass] at h
    linarith
  have sum : ∑ j, nextDeficit v μ k j = 0 := by
    simp [nextDeficit, sum_sub_distrib, sum_add_distrib, center, mass]
  have lows (j : I) : -1 ≤ nextDeficit v μ k j := by
    by_cases e : j = k
    · subst j
      simpa [nextDeficit] using (show -1 ≤ v k + μ k - 1 by linarith)
    · simp [nextDeficit, e]
      linarith [lower j, pos j]
  exact ⟨sum, fun j => ⟨lows j, centered_bounds _ lows sum j⟩⟩

#print axioms exhaustion_step
#print axioms phase_upper
#print axioms repair_cover
#print axioms repair_margin
#print axioms centered_bounds
#print axioms deficit_round

end

end Erdos872.StockBooks
