import OrderAudit.WeightedBound

/-! The finite analytic price changes in the shared-prime phase, and the
exact restart on a Shortener turn with two local openings. -/

noncomputable section
namespace OrderAudit.PrimePhase
open Erdos872 Erdos872.PartsIDisproof

theorem partial_preemption {a s : ℝ} (hs : 0 ≤ s) (ha : s ≤ a) :
    1/(1+a-s) ≤ (1+s)/(1+a) := by
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith [mul_nonneg hs (sub_nonneg.mpr ha)]

theorem first_preemption {S m s : ℝ} (hm : 0 ≤ m) (h1 : m ≤ s) (h2 : s ≤ S-m) :
    1/(1+S-s) ≤ (1+s)/((1+m)*(1+S-m)) := by
  rw [div_le_div_iff₀ (by linarith) (mul_pos (by linarith) (by linarith))]
  nlinarith [mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr h2)]

theorem aggregate {T P : Type*} [DecidableEq P]
    (E : Finset T) (D : Finset P) (slots : T → Finset P)
    (cost : P → ℝ) (old new : T → ℝ) (M : ℝ) (pos : 0 ≤ M)
    (hc : ∀ p ∈ D, 0 ≤ cost p) (budget : ∑ p ∈ D, cost p ≤ 1)
    (stars : ∀ p ∈ D, (∑ t ∈ E, if p ∈ slots t then old t else 0) ≤ M)
    (localChange : ∀ t ∈ E, new t ≤ old t + ∑ p ∈ D, cost p * (if p ∈ slots t then old t else 0)) :
    (∑ t ∈ E, new t) ≤ (∑ t ∈ E, old t) + M := by
  calc
    _ ≤ ∑ t ∈ E, (old t + ∑ p ∈ D, cost p * (if p ∈ slots t then old t else 0)) :=
      Finset.sum_le_sum localChange
    _ = (∑ t ∈ E, old t) + ∑ p ∈ D, cost p * ∑ t ∈ E, (if p ∈ slots t then old t else 0) := by
      rw [Finset.sum_add_distrib]
      congr 1
      rw [Finset.sum_comm]
      simp only [Finset.mul_sum]
    _ ≤ (∑ t ∈ E, old t) + ∑ p ∈ D, cost p * M :=
      add_le_add_right (Finset.sum_le_sum fun p hp => mul_le_mul_of_nonneg_left (stars p hp) (hc p hp)) _
    _ ≤ _ := by rw [← Finset.sum_mul]; simpa using mul_le_mul_of_nonneg_right budget pos

theorem V_mono_openings {N a b : ℕ} (hab : a ≤ b) : V a N ≤ V b N := by
  classical
  unfold V
  refine Finset.sup_le fun D hD => ?_
  exact robustVal_le_of_SWin ((SWin_V (b := b) (Finset.mem_filter.mp hD).2).openP_of_le hab)

/-- Restart from the actual current board `L`, not from a fictitious full
global downset. Only each retained cone must still be a downset. -/
theorem restart {N : ℕ} (L R : Finset ℕ) (W : ℕ → ℕ)
    (hL : L ⊆ Finset.Icc 1 N) (hpos : ∀ r ∈ R, 1 ≤ r)
    (sep : ∀ r ∈ R, ∀ s ∈ R, r ≠ s → N < Nat.lcm r s)
    (untouched : ∀ r ∈ R, IsSubDownset (proj r L) (Finset.Icc 1 (N/r)))
    (dead : ∀ r ∈ R, r ∉ L → proj r L = ∅)
    (localBudget : ∀ r ∈ R, V 2 (N/r) ≤ W r) :
    (robustVal L .shortener : ℝ) ≤
      ((L ∩ (Finset.Icc 1 N).filter (fun x => ∀ r ∈ R, ¬r ∣ x)).card : ℝ) + R.card +
        (1/2 : ℝ) * (∑ r ∈ R, W r : ℕ) := by
  let E := (Finset.Icc 1 N).filter (fun x => ∀ r ∈ R, ¬r ∣ x)
  have inv : PostInv N 1 R L ∅ R (fun _ => 0) :=
    ⟨hL, Finset.empty_subset R, fun _ hx => hx, Finset.disjoint_empty_left R,
      fun _ h => absurd h (Finset.notMem_empty _), untouched, dead, fun r hr _ hnu => absurd hr hnu⟩
  have sw := (Weighted.sweep_post_opening (b := 1) (W := W) (by decide) hpos sep
    (M := 1) (by norm_num) (fun r hr => by simpa using (Nat.cast_le (α := ℝ)).mpr (localBudget r hr))
    L.card L ∅ R (fun _ => 0) le_rfl inv).1
  have hreal : (robustVal L .shortener : ℝ) ≤ Weighted.potShort W E 1 L ∅ R (fun _ => 0) :=
    (Nat.cast_le.mpr (robustVal_le_of_SWin sw)).trans (Nat.floor_le (Weighted.potShort_nonneg (by norm_num) ..))
  simpa [Weighted.potShort, E] using hreal

end OrderAudit.PrimePhase
end
