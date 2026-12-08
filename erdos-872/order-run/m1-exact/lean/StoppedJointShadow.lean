import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic

open scoped BigOperators
open Finset Set

namespace Erdos872.JointShadow

noncomputable section

private def gap (x : ℝ) := Real.log (1 + x) - x + x ^ 2

private lemma gap_derivative {x : ℝ} (hx : -1 < x) :
    HasDerivAt gap (x * (1 + 2 * x) / (1 + x)) x := by
  have hn : 1 + x ≠ 0 := by linarith
  have hi := ((hasDerivAt_const x (1 : ℝ)).add (hasDerivAt_id x)).log hn
  have hh := (hi.sub (hasDerivAt_id x)).add ((hasDerivAt_id x).pow 2)
  convert hh using 1
  simp [id]
  field_simp
  ring

lemma exp_compensated {x : ℝ} (hx : -(1 / 2 : ℝ) ≤ x) :
    Real.exp (x - x ^ 2) ≤ 1 + x := by
  have hd : ∀ y ∈ Icc (-(1 / 2 : ℝ)) (max x 0),
      HasDerivAt gap (y * (1 + 2 * y) / (1 + y)) y := by
    intro y hy
    exact gap_derivative (by linarith [hy.1])
  have hz : 0 ≤ gap x := by
    by_cases hs : 0 ≤ x
    · have hm : MonotoneOn gap (Icc 0 x) :=
        monotoneOn_of_hasDerivWithinAt_nonneg (convex_Icc ..)
          (fun y hy => (hd y ⟨by linarith [hy.1], hy.2.trans (le_max_left ..)⟩).continuousAt.continuousWithinAt)
          (fun y hy => (hd y ⟨by linarith [(interior_subset hy).1], (interior_subset hy).2.trans (le_max_left ..)⟩).hasDerivWithinAt)
          (by intro y hy; have z := (interior_subset hy).1; positivity)
      simpa [gap] using hm (show (0 : ℝ) ∈ Icc 0 x from ⟨le_rfl, hs⟩) ⟨hs, le_rfl⟩ hs
    · have hn : x ≤ 0 := le_of_not_ge hs
      have hm : AntitoneOn gap (Icc x 0) :=
        antitoneOn_of_hasDerivWithinAt_nonpos (convex_Icc ..)
          (fun y hy => (hd y ⟨hx.trans hy.1, hy.2.trans (le_max_right ..)⟩).continuousAt.continuousWithinAt)
          (fun y hy => (hd y ⟨hx.trans (interior_subset hy).1, (interior_subset hy).2.trans (le_max_right ..)⟩).hasDerivWithinAt)
          (by intro y hy
              have yy : y ∈ Icc x 0 := interior_subset hy
              exact div_nonpos_of_nonpos_of_nonneg
                (mul_nonpos_of_nonpos_of_nonneg yy.2 (by linarith [yy.1])) (by linarith [yy.1]))
      simpa [gap] using hm (show x ∈ Icc x 0 from ⟨le_rfl, hn⟩) ⟨hn, le_rfl⟩ hn
  have hp : 0 < 1 + x := by linarith
  calc
    Real.exp (x - x^2) ≤ Real.exp (Real.log (1+x)) :=
      Real.exp_le_exp.mpr (by unfold gap at hz; linarith)
    _ = 1+x := Real.exp_log hp

variable {I V E : Type*} [Fintype I]

theorem pair_edge_identity [Fintype E] [DecidableEq V] (edge : E → Finset V)
    (weight : E → ℝ) (u v : V) :
    (∑ e, if v ∈ edge e then 0 else (if u ∈ edge e then 2 else 1) * weight e) =
    (∑ e, weight e) + (∑ e, if u ∈ edge e then weight e else 0) -
    (∑ e, if v ∈ edge e then weight e else 0) -
    (∑ e, if u ∈ edge e ∧ v ∈ edge e then weight e else 0) := by
  calc
    _ = ∑ e, (((weight e + (if u ∈ edge e then weight e else 0)) -
        (if v ∈ edge e then weight e else 0)) -
        (if u ∈ edge e ∧ v ∈ edge e then weight e else 0)) := by
      apply sum_congr rfl
      intro e _
      by_cases hu : u ∈ edge e <;> by_cases hv : v ∈ edge e <;> simp [hu, hv]
      ring
    _ = _ := by simp only [sum_sub_distrib, sum_add_distrib]

theorem weighted_codegree_le_count [Fintype E] [DecidableEq V]
    (edge : E → Finset V) (weight : E → ℝ) (h : ∀ e, weight e ≤ 1) (u v : V) :
    (∑ e, if u ∈ edge e ∧ v ∈ edge e then weight e else 0) ≤
    (∑ e, if u ∈ edge e ∧ v ∈ edge e then (1 : ℝ) else 0) := by
  apply sum_le_sum
  intro e _
  by_cases p : u ∈ edge e ∧ v ∈ edge e <;> simp [p, h]

theorem exponential_price_update
    {prior rate initial before after beforeFee afterFee gain loss code fee : ℝ}
    (hp : 0 ≤ prior) (hr : 0 ≤ rate)
    (hedge : before - after ≤ loss - gain + code) (hpaid : beforeFee + fee ≤ afterFee) :
    prior * Real.exp (rate * (initial - after) - afterFee) ≤
       (prior * Real.exp (rate * (initial - before) - beforeFee)) *
       Real.exp (rate * (loss - gain + code) - fee) := by
  rw [mul_assoc, ← Real.exp_add]
  apply mul_le_mul_of_nonneg_left _ hp
  exact Real.exp_le_exp.2 (by nlinarith [mul_le_mul_of_nonneg_left hedge hr])

theorem deleted_step (p next z : I → ℝ) (live : I → Prop)
    (hp : ∀ i, 0 ≤ p i) (hz : ∀ i, -(1/2 : ℝ) ≤ z i)
    (hkeep : ∀ i, live i → next i ≤ p i * Real.exp (z i - z i ^ 2))
    (hdrop : ∀ i, ¬live i → next i = 0)
    (greedy : ∑ i, p i * z i ≤ 0) :
    ∑ i, next i ≤ ∑ i, p i := by
  classical
  calc
    ∑ i, next i ≤ ∑ i, p i * (1 + z i) := by
      apply sum_le_sum
      intro i _
      by_cases h : live i
      · exact (hkeep i h).trans (mul_le_mul_of_nonneg_left (exp_compensated (hz i)) (hp i))
      · rw [hdrop i h]
        exact mul_nonneg (hp i) (by linarith [hz i])
    _ = (∑ i, p i) + ∑ i, p i * z i := by simp [mul_add, sum_add_distrib]
    _ ≤ ∑ i, p i := by linarith

theorem priced_pair (p next l gu gv du dv code fee : I → ℝ) (live : I → Prop)
    (hp : ∀ i, 0 ≤ p i) (hu : ∀ i, 0 ≤ gu i ∧ gu i ≤ du i)
    (hv : ∀ i, 0 ≤ gv i ∧ gv i ≤ dv i)
    (hsmall : ∀ i, -(1/2 : ℝ) ≤ l i * (gv i - gu i))
    (hfee : ∀ i, l i * code i ≤ fee i)
    (hpair : ∀ i, live i → next i ≤ p i * Real.exp
      (l i * (gv i - gu i + code i) - fee i - 2 * (l i)^2 * ((du i)^2 + (dv i)^2)))
    (hdrop : ∀ i, ¬ live i → next i = 0)
    (greedy : ∑ i, p i * l i * gv i ≤ ∑ i, p i * l i * gu i) :
    ∑ i, next i ≤ ∑ i, p i := by
  refine deleted_step p next (fun i => l i * (gv i - gu i)) live hp hsmall ?_ hdrop ?_
  · intro i hl
    have h1 := mul_self_le_mul_self (hu i).1 (hu i).2
    have h2 := mul_self_le_mul_self (hv i).1 (hv i).2
    have h3 : (gv i - gu i)^2 ≤ 2 * ((du i)^2 + (dv i)^2) := by
      nlinarith [mul_nonneg (hu i).1 (hv i).1, sq_nonneg (du i), sq_nonneg (dv i)]
    have h4 := mul_le_mul_of_nonneg_left h3 (sq_nonneg (l i))
    exact (hpair i hl).trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (by nlinarith [hfee i])) (hp i))
  · rw [show (∑ i, p i * (l i * (gv i - gu i))) =
        (∑ i, p i * l i * gv i) - (∑ i, p i * l i * gu i) by
        rw [← sum_sub_distrib]; apply sum_congr rfl; intro i _; ring]
    linarith

theorem stopped_total (p : ℕ → I → ℝ) (T : ℕ)
    (step : ∀ n, n < T → ∑ i, p (n+1) i ≤ ∑ i, p n i) :
    ∀ n, n ≤ T → ∑ i, p n i ≤ ∑ i, p 0 i := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    intro hn
    exact (step n (by omega)).trans (ih (by omega))

theorem stopped_loss (p : ℕ → I → ℝ) {T n : ℕ} (hn : n ≤ T)
    (step : ∀ k, k < T → ∑ i, p (k+1) i ≤ ∑ i, p k i)
    (nonneg : ∀ i, 0 ≤ p n i) (start : ∑ i, p 0 i ≤ 1)
    (j : I) {prior rate loss compensation : ℝ}
    (hprior : 0 < prior) (hrate : 0 < rate)
    (keep : p n j = prior * Real.exp (rate * loss - compensation)) :
    loss ≤ (compensation - Real.log prior) / rate := by
  classical
  have h := (single_le_sum (s := univ) (f := p n) (fun i _ => nonneg i) (mem_univ j)).trans
    ((stopped_total p T step n hn).trans start)
  rw [keep] at h
  have he : Real.exp (rate * loss - compensation) ≤ 1 / prior := by
    apply (le_div_iff₀ hprior).2
    simpa [mul_comm] using h
  have hl := Real.log_le_log (Real.exp_pos _) he
  rw [Real.log_exp, Real.log_div one_ne_zero (ne_of_gt hprior), Real.log_one] at hl
  apply (le_div_iff₀ hrate).2
  linarith

end

end Erdos872.JointShadow
