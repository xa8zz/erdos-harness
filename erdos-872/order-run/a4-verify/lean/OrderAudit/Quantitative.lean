import OrderAudit.WeightedBound

/-! Simultaneous induction in the board size for genuinely nonlinear rates. -/

noncomputable section
namespace OrderAudit.Weighted
open Erdos872 Erdos872.PartsIDisproof

def outside (N : ℕ) (R : Finset ℕ) : ℕ :=
  ((Finset.Icc 1 N).filter (fun x => ∀ r ∈ R, ¬ r ∣ x)).card

/-- Purely arithmetic input: no game value or strategy occurs here. A board
is trivial, or it has a smaller-quotient cover paying this exact recurrence. -/
def Budget (rate : ℕ → ℕ → ℝ) : Prop :=
  ∀ N b : ℕ, 1 ≤ b → (N : ℝ) ≤ rate b N ∨ ∃ (R : Finset ℕ) (m : ℝ),
    R ⊆ Finset.Icc 1 N ∧ (∀ r ∈ R, ∀ s ∈ R, r ≠ s → N < Nat.lcm r s) ∧
    (∀ r ∈ R, N/r < N ∧ rate (b+1) (N/r) ≤ m) ∧ 0 ≤ m ∧
    (outside N R : ℝ) + R.card +
      (1/2 : ℝ) * ((∑ r ∈ R, rate (b+1) (N/r)) + b*m) ≤ rate b N

theorem V_le_of_budget {rate : ℕ → ℕ → ℝ} (budget : Budget rate)
    (N b : ℕ) (hb : 1 ≤ b) : (V b N : ℝ) ≤ rate b N := by
  classical
  induction N using Nat.strong_induction_on generalizing b with
  | h N ih =>
    rcases budget N b hb with trivial | ⟨R, m, hRN, hsep, hsmall, hm, pay⟩
    · exact (Nat.cast_le.mpr (V_le_N b N)).trans trivial
    · let W := fun r => V (b+1) (N/r)
      have localBound (r : ℕ) (hr : r ∈ R) : (W r : ℝ) ≤ rate (b+1) (N/r) :=
        ih _ (hsmall r hr).1 _ (by omega)
      have hsum : ((∑ r ∈ R, W r : ℕ) : ℝ) ≤ ∑ r ∈ R, rate (b+1) (N/r) := by
        push_cast
        exact Finset.sum_le_sum localBound
      have hmax : (maxW W R : ℝ) ≤ m := by
        by_cases hn : R.Nonempty
        · obtain ⟨r, hr, he⟩ := Finset.exists_mem_eq_sup R hn W
          change ((R.sup W : ℕ) : ℝ) ≤ m
          rw [he]
          exact (localBound r hr).trans (hsmall r hr).2
        · simp [maxW, Finset.not_nonempty_iff_eq_empty.mp hn, hm]
      have hbmax := mul_le_mul_of_nonneg_left hmax (show (0 : ℝ) ≤ b by positivity)
      have henv := envelope hb R W hRN hsep (fun _ _ => le_rfl)
      change (V b N : ℝ) ≤ (outside N R : ℝ) + (R.card : ℝ) +
        (1/2 : ℝ) * (((∑ r ∈ R, W r : ℕ) : ℝ) + b*maxW W R) at henv
      linarith

theorem L_le_of_budget {rate : ℕ → ℕ → ℝ} (budget : Budget rate) (N : ℕ) :
    (L N : ℝ) ≤ rate 1 N :=
  (Nat.cast_le.mpr (erdos872_L_le_V_one N)).trans (V_le_of_budget budget N 1 le_rfl)

end OrderAudit.Weighted
end
