import Mathlib

namespace OrderAudit

/-- The exact floor inequality in the Schinzel--Szekeres cutoff dilation. -/
theorem dilation {N A X H : ℕ} (R : Finset ℕ) (hr : ∀ r ∈ R, 0 < r)
    (hx : A*X ≤ N) (partition : H + ∑ r ∈ R, X/r = X) :
    N - ∑ r ∈ R, N/r ≤ N-A*X + A*H := by
  have h : A * (∑ r ∈ R, X/r) ≤ ∑ r ∈ R, N/r := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro r hR
    apply (Nat.le_div_iff_mul_le (hr r hR)).mpr
    rw [Nat.mul_assoc]
    exact (Nat.mul_le_mul_left A (Nat.div_mul_le_self X r)).trans hx
  have hp := congrArg (A * ·) partition
  simp only [Nat.mul_add] at hp
  omega

end OrderAudit
