import Mathlib

/-! The exact divisibility moment of the count of distinct primes in a finite band. -/

noncomputable section
namespace OrderAudit.Elementary
open Finset Real

def scale (n : ℕ) : ℝ := 1 + log n

lemma scale_one (n : ℕ) : 1 ≤ scale n := by
  cases n with
  | zero => simp [scale]
  | succ n =>
    exact le_add_of_nonneg_right (log_nonneg (by exact_mod_cast Nat.succ_pos n))

lemma scale_pos (n : ℕ) : 0 < scale n := zero_lt_one.trans_le (scale_one n)

lemma scale_mono {m n : ℕ} (hm : 1 ≤ m) (h : m ≤ n) : scale m ≤ scale n :=
  add_le_add_right (log_le_log (by positivity) (by exact_mod_cast h)) _

def band (X A : ℕ) := (Ioc A X).filter Nat.Prime

def factors (P : Finset ℕ) (n : ℕ) := P.filter (· ∣ n)

def rank (P : Finset ℕ) (n : ℕ) : ℝ := (13/10 : ℝ) ^ (factors P n).card

lemma rank_nonneg (P : Finset ℕ) (n : ℕ) : 0 ≤ rank P n := by
  unfold rank
  positivity

private lemma rank_multiples {p : ℕ} (hp : p.Prime) (P : Finset ℕ) (hout : p ∉ P)
    (hP : ∀ q ∈ P, q.Prime) (X : ℕ) :
    ∑ n ∈ Icc 1 X with p ∣ n, rank P n = ∑ n ∈ Icc 1 (X/p), rank P n := by
  refine sum_bij' (fun n _ => n / p) (fun m _ => p * m) ?_ ?_ ?_ ?_ ?_
  · intro n hn
    obtain ⟨hn, hd⟩ := mem_filter.mp hn
    obtain ⟨hn1, hnX⟩ := mem_Icc.mp hn
    exact mem_Icc.mpr ⟨Nat.div_pos (Nat.le_of_dvd hn1 hd) hp.pos, Nat.div_le_div_right hnX⟩
  · intro m hm
    obtain ⟨hm1, hmX⟩ := mem_Icc.mp hm
    exact mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.mul_pos hp.pos hm1,
      by simpa only [mul_comm] using (Nat.le_div_iff_mul_le hp.pos).mp hmX⟩, dvd_mul_right p m⟩
  · intro n hn
    exact Nat.mul_div_cancel' (mem_filter.mp hn).2
  · intro m _
    simp [Nat.mul_div_cancel_left _ hp.pos]
  · intro n hn
    have hd := Nat.mul_div_cancel' (mem_filter.mp hn).2
    have he : factors P n = factors P (n/p) := by
      apply filter_congr
      intro q hq
      have hc := (Nat.coprime_primes (hP q hq) hp).2 (ne_of_mem_of_not_mem hq hout)
      simpa only [hd] using (hc.dvd_mul_left (n := n / p))
    rw [rank, rank, he]

lemma rank_moment (P : Finset ℕ) (hP : ∀ p ∈ P, p.Prime) (X : ℕ) :
    ∑ n ∈ Icc 1 X, rank P n ≤ X * exp ((3/10 : ℝ) * ∑ p ∈ P, (1:ℝ)/p) := by
  induction P using Finset.induction_on generalizing X with
  | empty => simp [rank, factors]
  | @insert p P hp ih =>
    have hp' := hP p (mem_insert_self _ _)
    have hP' : ∀ q ∈ P, q.Prime := fun q hq => hP q (mem_insert_of_mem hq)
    let B := exp ((3/10 : ℝ) * ∑ q ∈ P, (1:ℝ)/q)
    have hB : 0 ≤ B := (exp_pos _).le
    have he (n : ℕ) : rank (insert p P) n = rank P n +
        (3/10 : ℝ) * (if p ∣ n then rank P n else 0) := by
      by_cases hd : p ∣ n
      · simp only [rank, factors, filter_insert, hd, ↓reduceIte,
          card_insert_of_notMem (show p ∉ P.filter (· ∣ n) by simp [hp]), pow_succ]
        ring
      · simp [rank, factors, filter_insert, hd]
    simp_rw [he]
    rw [sum_add_distrib, ← mul_sum, ← sum_filter, rank_multiples hp' P hp hP',
      sum_insert hp, mul_add, exp_add]
    calc
      _ ≤ (X : ℝ) * B + 3/10 * ((X : ℝ) / p * B) :=
        add_le_add (ih hP' X) (mul_le_mul_of_nonneg_left
          ((ih hP' (X / p)).trans (mul_le_mul_of_nonneg_right Nat.cast_div_le hB)) (by norm_num))
      _ = (X : ℝ) * ((3/10 * (1/p : ℝ) + 1) * B) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_right (add_one_le_exp _) hB) (by positivity)

def delta : ℝ := 3/125

lemma delta_pos : 0 < delta := by norm_num [delta]

lemma rank_or_loss {R u : ℝ} (hR : 1 ≤ R) (hu : 0 ≤ u) (k : ℕ)
    (h : R ≤ u * 2 ^ k) :
    R ^ delta ≤ u + (13 / 10 : ℝ) ^ k / R ^ (3 / 10 : ℝ) := by
  have hR0 : 0 < R := zero_lt_one.trans_le hR
  by_cases hl : R ^ delta ≤ u
  · exact hl.trans (le_add_of_nonneg_right (by positivity))
  apply le_add_of_nonneg_of_le hu
  apply (le_div_iff₀ (by positivity : 0 < R ^ (3/10 : ℝ))).mpr
  apply le_of_not_gt
  intro hlt
  have hp : 2 ^ k ≤ ((13 / 10 : ℝ) ^ k) ^ 3 := by
    rw [← pow_mul, Nat.mul_comm, pow_mul]
    exact pow_le_pow_left₀ (by norm_num) (by norm_num) _
  have hq := hp.trans (pow_le_pow_left₀ (by positivity) hlt.le 3)
  have hs : u * 2 ^ k < R ^ delta * (R ^ delta * R ^ (3 / 10 : ℝ)) ^ 3 :=
    mul_lt_mul_of_lt_of_le_of_nonneg_of_pos (not_le.mp hl) hq (by positivity) (by positivity)
  rw [← rpow_add hR0, ← rpow_mul_natCast hR0.le, ← rpow_add hR0] at hs
  have hr := rpow_le_rpow_of_exponent_le hR
    (show delta + (delta + 3/10) * (↑(3:ℕ) : ℝ) ≤ 1 by norm_num [delta])
  rw [rpow_one] at hr
  exact (h.trans_lt hs).not_ge hr

end OrderAudit.Elementary
