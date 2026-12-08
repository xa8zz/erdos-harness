import OrderAudit.PrimePhase
import OrderAudit.AntichainMass

/-! Resource algebra for the simultaneous prime/majority-product band. -/

namespace OrderAudit.MajorityCost

theorem quadratic_slack {s k : ℕ} (hk : k < s) {a : ℝ}
    (ha : 1/(s+1 : ℝ) ≤ a) (hrem : 0 ≤ 1-k*a) :
    (k:ℝ)/s + (1-k*a)^2 ≤ 1 := by
  have hs : 0 < (s:ℝ) := by exact_mod_cast (show 0 < s by omega)
  have hsi : 0 < (s:ℝ)+1 := by linarith
  have hkR : (k:ℝ)+1 ≤ s := by exact_mod_cast hk
  have hks : (0:ℝ) ≤ k := by positivity
  have hless := mul_le_mul_of_nonneg_left ha hks
  have hrem' : 1-k*a ≤ 1-k/(s+1) := by simpa [div_eq_mul_inv] using sub_le_sub_left hless 1
  have sq := sq_le_sq' (show -(1-(k:ℝ)/(s+1)) ≤ 1-k*a by linarith) hrem'
  refine (add_le_add_right sq _).trans ?_
  by_cases hk0 : k=0
  · simp [hk0]
  have hsk : 1 ≤ (s:ℝ)*((s:ℝ)-k) := by
    have hs1 : (1:ℝ) ≤ s := by exact_mod_cast (show 1 ≤ s by omega)
    calc (1:ℝ) = 1*1 := by norm_num
         _ ≤ s*((s:ℝ)-k) := mul_le_mul hs1 (by linarith) (by norm_num) (by positivity)
  have hz := mul_nonneg hks (sub_nonneg.mpr hsk)
  field_simp
  nlinarith

theorem joint_budget {s k : ℕ} (hk : k ≤ s) {a L S total : ℝ}
    (ha : 1/(s+1 : ℝ) ≤ a) (hL : 0 ≤ L) (hS : 0 ≤ S)
    (remain : L+S ≤ 1-k*a) (covered : total ≤ 4*L*S)
    (full : k=s → total ≤ 0) : (k:ℝ)/s + total ≤ 1 := by
  rcases eq_or_lt_of_le hk with rfl | hk
  · have h := full rfl
    by_cases h0 : k=0
    · simp [h0] at *; linarith
    · simpa [h0] using show (1:ℝ)+total ≤ 1 by linarith
  · have hrem : 0 ≤ 1-k*a := by linarith
    have hb := quadratic_slack hk ha hrem
    have hs := sq_le_sq' (show -(1-k*a) ≤ L+S by linarith) remain
    nlinarith [sq_nonneg (L-S)]

/-- Full prime/majority-composite resource bound. Differently-sized
small-prime subsets for each large prime may be offered simultaneously. -/
theorem majority_budget {P U : Type*} [DecidableEq U]
    (large : Finset P) (small : Finset U) (x : P → ℝ) (y : U → ℝ)
    (offer : P → Finset (Finset U)) {s k : ℕ} {a : ℝ}
    (hk : k ≤ s) (ha : 1/(s+1 : ℝ) ≤ a)
    (hx : ∀ p, 0 ≤ x p) (hy : ∀ q, 0 ≤ y q)
    (remain : (∑ p ∈ large, x p) + (∑ q ∈ small, y q) ≤ 1-k*a)
    (sub : ∀ p ∈ large, ∀ B ∈ offer p, B ⊆ small)
    (anti : ∀ p ∈ large, AntichainMass.incomparable (offer p))
    (ne : ∀ p ∈ large, ∅ ∉ offer p)
    (full : k=s → ∀ p ∈ large, offer p = ∅) :
    (k:ℝ)/s + (∑ p ∈ large, 4*x p * ∑ B ∈ offer p, AntichainMass.cylinder y B) ≤ 1 := by
  have hL : 0 ≤ ∑ p ∈ large, x p := Finset.sum_nonneg fun p _ => hx p
  have hS : 0 ≤ ∑ q ∈ small, y q := Finset.sum_nonneg fun q _ => hy q
  have ha0 : 0 ≤ a := le_trans (by positivity) ha
  have hka : 0 ≤ (k:ℝ)*a := mul_nonneg (Nat.cast_nonneg _) ha0
  have hS1 : ∑ q ∈ small, y q ≤ 1 := by linarith
  refine joint_budget hk ha hL hS remain ?_ ?_
  · calc
      _ ≤ ∑ p ∈ large, 4*x p*(∑ q ∈ small, y q) := by
        apply Finset.sum_le_sum
        intro p hp
        exact mul_le_mul_of_nonneg_left (AntichainMass.weighted_antichain hy small hS1
          (offer p) (sub p hp) (anti p hp) (ne p hp)) (mul_nonneg (by norm_num) (hx p))
      _ = _ := by rw [← Finset.sum_mul, ← Finset.mul_sum]
  · intro h
    exact le_of_eq (Finset.sum_eq_zero fun p hp => by simp [full h p hp])

end OrderAudit.MajorityCost
