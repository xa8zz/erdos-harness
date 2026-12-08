import OrderAudit.Quantitative

/-! A subcritical cone moment implies a uniform bound on the actual minimax
game. The inputs are finite inequalities on the number-theoretic root family.
Nothing about the game is postulated. -/

noncomputable section
namespace OrderAudit.Weighted
open Erdos872

theorem L_le_of_moment {C d e m : ℝ} {N₀ : ℕ} (w : ℕ → ℝ) (roots : ℕ → Finset ℕ)
    (hC : 1 ≤ C) (hd : 1 ≤ d) (he : 0 ≤ e)
    (margin : e + d/2 * (m+e) ≤ 1) (hw : ∀ N, 0 ≤ w N)
    (base : ∀ N < N₀, (N : ℝ) ≤ C*w N)
    (geometry : ∀ N ≥ N₀, (roots N ⊆ Finset.Icc 1 N) ∧
      (∀ r ∈ roots N, ∀ s ∈ roots N, r ≠ s → N < Nat.lcm r s) ∧
      (∀ r ∈ roots N, N/r < N))
    (overhead : ∀ N ≥ N₀, (outside N (roots N) : ℝ) + (roots N).card ≤ e*w N)
    (moment : ∀ N ≥ N₀, (∑ r ∈ roots N, w (N/r)) ≤ m*w N)
    (opening : ∀ (N b : ℕ), N₀ ≤ N → 1 ≤ b → d^b * w N < N →
      ∃ H : ℝ, 0 ≤ H ∧ (∀ r ∈ roots N, w (N/r) ≤ H) ∧ b*H ≤ e*w N) (N : ℕ) :
    (L N : ℝ) ≤ C*d*w N := by
  let rate := fun (b N : ℕ) => C*d^b*w N
  suffices hb : Budget rate by simpa [rate] using L_le_of_budget hb N
  intro n b hb
  have hdb : 1 ≤ d^b := one_le_pow₀ hd
  let K := C*d^b
  have hk : 1 ≤ K := one_le_mul_of_one_le_of_one_le hC hdb
  have hkp : 0 ≤ K := by linarith
  have hdp : 0 ≤ d := by linarith
  have hkd : 0 ≤ K*d := mul_nonneg hkp hdp
  by_cases hn : n < N₀
  · left
    change (n : ℝ) ≤ K*w n
    have hck : C ≤ K := by
      dsimp [K]
      simpa using (mul_le_mul_of_nonneg_left hdb (show 0 ≤ C by linarith))
    exact (base n hn).trans (mul_le_mul_of_nonneg_right hck (hw n))
  · have hN₀ : N₀ ≤ n := Nat.le_of_not_gt hn
    by_cases trivial : (n : ℝ) ≤ K*w n
    · exact Or.inl trivial
    · right
      have hsmall : d^b*w n < n := by
        have hk' : d^b ≤ K := by
          simpa [K] using mul_le_mul_of_nonneg_right hC (show 0 ≤ d^b by linarith)
        exact lt_of_le_of_lt (mul_le_mul_of_nonneg_right hk' (hw n)) (lt_of_not_ge trivial)
      obtain ⟨H, hH, hq, hopening⟩ := opening n b hN₀ hb hsmall
      obtain ⟨hR, hsep, hless⟩ := geometry n hN₀
      have hrate (q : ℕ) : rate (b+1) q = K*d*w q := by simp [rate, K, pow_succ, mul_assoc]
      refine ⟨roots n, K*d*H, hR, hsep, fun r hr => ⟨hless r hr, ?_⟩, mul_nonneg hkd hH, ?_⟩
      · rw [hrate]
        exact mul_le_mul_of_nonneg_left (hq r hr) hkd
      · have hmass := add_le_add (moment n hN₀) hopening
        have hmass' := mul_le_mul_of_nonneg_left hmass (mul_nonneg (show (0:ℝ) ≤ 1/2 by norm_num) hkd)
        have hew : 0 ≤ e*w n := mul_nonneg he (hw n)
        have hfixed := (overhead n hN₀).trans (show e*w n ≤ K*(e*w n) by
          simpa using mul_le_mul_of_nonneg_right hk hew)
        have hmargin := mul_le_mul_of_nonneg_right margin (mul_nonneg hkp (hw n))
        simp_rw [hrate]
        rw [← Finset.mul_sum]
        change _ ≤ K*w n
        linarith

end OrderAudit.Weighted
end
