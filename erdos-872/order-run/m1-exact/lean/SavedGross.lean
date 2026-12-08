import Mathlib.Tactic

open scoped BigOperators
open Finset

namespace Erdos872.SavedGross

noncomputable section

theorem signed_splice {d s R r L : ℝ} (hL : 1 ≤ L) (hr : r ≤ R)
    (old : L * R < |d|) (tail : |s| ≤ R - r) : L * r < |d + s| := by
  have tri : |d| ≤ |d + s| + |s| := by
    simpa using abs_add_le (d + s) (-s)
  nlinarith [mul_nonneg (sub_nonneg.mpr hL) (sub_nonneg.mpr hr)]

theorem small_stake_defect {η ρ a d w : ℝ} (hη : η < 1)
    (probe : (1 - η) * (a - d) ≤ w) (small : w < (1 - η) * (1 - ρ) * a) :
    ρ * a < d := by
  have h : (1 - η) * (a - d) < (1 - η) * (a - ρ * a) := by
    calc
      (1 - η) * (a - d) ≤ w := probe
      _ < (1 - η) * (1 - ρ) * a := small
      _ = _ := by ring
  by_contra! h'
  have hh := mul_le_mul_of_nonneg_left (by linarith : a - ρ * a ≤ a - d)
    (by linarith : 0 ≤ 1 - η)
  linarith

variable {E V J : Type*} [Fintype E] [Fintype V] [Fintype J]

theorem weighted_cube_loss (z loss gross : J → ℝ) {δ : ℝ}
    (hz : ∀ j, 0 ≤ z j) (cube : ∀ j, loss j ≤ δ * gross j) :
    ∑ j, z j * loss j ≤ δ * ∑ j, z j * gross j := by
  rw [mul_sum]
  apply sum_le_sum
  intro j _
  calc
    z j * loss j ≤ z j * (δ * gross j) := mul_le_mul_of_nonneg_left (cube j) (hz j)
    _ = _ := by ring

theorem incident_cover (edge : E → V → Prop) (bad : V → Prop)
    [DecidableRel edge] [DecidablePred bad]
    [DecidablePred (fun e => ∃ v, edge e v ∧ bad v)]
    (p : E → ℝ) (hp : ∀ e, 0 ≤ p e) :
    (∑ e, if ∃ v, edge e v ∧ bad v then p e else 0) ≤
      ∑ v, if bad v then ∑ e, if edge e v then p e else 0 else 0 := by
  classical
  calc
    _ ≤ ∑ e, ∑ v, if edge e v ∧ bad v then p e else 0 := by
      apply sum_le_sum
      intro e _
      have nonneg (v : V) : 0 ≤ if edge e v ∧ bad v then p e else 0 := by
        split <;> simp_all
      by_cases h : ∃ v, edge e v ∧ bad v
      · rw [if_pos h]
        obtain ⟨v, hv⟩ := h
        exact (if_pos hv).ge.trans <| single_le_sum (s := univ) (fun i _ => nonneg i) (mem_univ v)
      · rw [if_neg h]
        exact sum_nonneg fun v _ => nonneg v
    _ = _ := by
      rw [sum_comm]
      apply sum_congr rfl
      intro v _
      by_cases hv : bad v <;> simp [hv]

theorem kept_gross (edge : E → V → Prop) (bad : V → Prop)
    [DecidableRel edge] [DecidablePred bad]
    [DecidablePred (fun e => ∃ v, edge e v ∧ bad v)]
    (p : E → ℝ) (a d : V → ℝ) {ρ C : ℝ}
    (hp : ∀ e, 0 ≤ p e) (hρ : 0 ≤ ρ) (hC : 0 ≤ C) (hd : ∀ v, 0 ≤ d v)
    (degree : ∀ v, (∑ e, if edge e v then p e else 0) ≤ C * a v)
    (debit : ∀ v, bad v → ρ * a v ≤ d v) :
    ρ * (∑ e, p e) - C * (∑ v, d v) ≤
      ρ * ∑ e, if ∃ v, edge e v ∧ bad v then 0 else p e := by
  classical
  have hc := mul_le_mul_of_nonneg_left (incident_cover edge bad p hp) hρ
  have hsum : ρ * (∑ v, if bad v then ∑ e, if edge e v then p e else 0 else 0) ≤
      C * (∑ v, d v) := by
    rw [mul_sum, mul_sum]
    apply sum_le_sum
    intro v _
    by_cases hv : bad v
    · rw [if_pos hv]
      calc
        _ ≤ ρ * (C * a v) := mul_le_mul_of_nonneg_left (degree v) hρ
        _ = C * (ρ * a v) := by ring
        _ ≤ C * d v := mul_le_mul_of_nonneg_left (debit v hv) hC
    · rw [if_neg hv, mul_zero]
      exact mul_nonneg hC (hd v)
  have htot : (∑ e, p e) =
      (∑ e, if ∃ v, edge e v ∧ bad v then p e else 0) +
      (∑ e, if ∃ v, edge e v ∧ bad v then 0 else p e) := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro e _
    split <;> simp_all
  rw [htot, mul_add]
  linarith [hc.trans hsum]

end

end Erdos872.SavedGross
