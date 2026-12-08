import Mathlib

namespace OrderAudit.T2Bank

/- All variables are integers in eighths of a move. `a` is the chosen edge's
old coefficient, `H` the maximum uncaptured star, and `K` the largest edge. -/

theorem activation_uncaptured (H K u a : ℕ) (hK : K ≤ H) (hu : u ≤ H) (ha : a ≤ u) :
    H+a+u ≤ H+u+5*a ∧ 2*a ≤ H+u+5*a ∧ 2*u ≤ H+u+5*a ∧ K ≤ H+u+5*a := by
  omega

theorem activation_one_captured (H K a : ℕ) (hK : K ≤ H) :
    H+a ≤ H+2*a ∧ 2*a ≤ H+2*a ∧ K ≤ H+2*a := by omega

theorem activation_both_captured (H K : ℕ) (h : H < K) : max H K ≤ K :=
  max_le h.le le_rfl

theorem residual_two_uncaptured (H u : ℕ) (hu : 2 ≤ u) :
    H+4 ≤ H+u+2 := by omega

theorem residual_new_fiber (m du dv : ℕ) (hm : 0 < m) (hv : 0 < dv) :
    m ≤ m+2*(du+dv)+2 ∧ 2*du+4 ≤ m+2*(du+dv)+2 := by omega

theorem exact_target_reply (c score rest : ℕ) (hc : c ≤ 8) :
    8*score+rest+c ≤ 8*(score+1)+rest := by omega

end OrderAudit.T2Bank
