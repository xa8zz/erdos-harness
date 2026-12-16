import Power.PrimeMoment
import OrderAudit.Roots

/-! A pointwise obstruction to missing every minimal self-rough root. -/

noncomputable section
namespace OrderAudit.Elementary
open Finset Real Roots Erdos872.PartsIDisproof

def missing (N X : ℕ) :=
  (Icc 1 X).filter (fun n => ∀ r ∈ roots N, ¬ r ∣ n)

def loss (N : ℕ) (P : Finset ℕ) (n : ℕ) : ℝ :=
  scale N - ∑ p ∈ factors P n, log p

lemma subprod_dvd {P : Finset ℕ} {n : ℕ} (hP : ∀ p ∈ P, p.Prime ∧ p ∣ n) :
    ∏ p ∈ P, p ∣ n :=
  prod_primes_dvd _ (fun p hp => (hP p hp).1.prime) (fun p hp => (hP p hp).2)

lemma log_subprod {P : Finset ℕ} (hP : ∀ p ∈ P, p.Prime) :
    log ((∏ p ∈ P, p : ℕ) : ℝ) = ∑ p ∈ P, log p := by
  rw [Nat.cast_prod, log_prod (fun p hp => by exact_mod_cast (hP p hp).ne_zero)]

lemma loss_nonneg {N n : ℕ} (h1 : 1 ≤ n) (hn : n ≤ N) {P : Finset ℕ}
    (hP : ∀ p ∈ P, p.Prime) : 0 ≤ loss N P n := by
  have hS (p) (hp : p ∈ factors P n) : p.Prime ∧ p ∣ n :=
    ⟨hP p (mem_filter.mp hp).1, (mem_filter.mp hp).2⟩
  have hd := (Nat.le_of_dvd h1 (subprod_dvd hS)).trans hn
  have hpos : 0 < ∏ p ∈ factors P n, p := prod_pos (fun p hp => (hS p hp).1.pos)
  have he := log_le_log (Nat.cast_pos.mpr hpos) (Nat.cast_le.mpr hd : (↑_ : ℝ) ≤ ↑N)
  rw [log_subprod (fun p hp => (hS p hp).1)] at he
  unfold loss scale
  linarith

private lemma least_prime_bound {N X n : ℕ} (hX : X ≤ N) (hn : n ∈ missing N X)
    {P : Finset ℕ} (hP : ∀ p ∈ P, p.Prime ∧ p ∣ n) (hne : P.Nonempty) :
    log (P.min' hne) + ∑ p ∈ P, log p ≤ log N := by
  let p := P.min' hne
  let d := ∏ q ∈ P, q
  have hp := hP p (min'_mem _ _)
  obtain ⟨hnI, hmiss⟩ := mem_filter.mp hn
  obtain ⟨hn1, hnX⟩ := mem_Icc.mp hnI
  have hd : d ∣ n := subprod_dvd hP
  have hdpos : 0 < d := Nat.pos_of_dvd_of_pos hd hn1
  have hdN := (Nat.le_of_dvd hn1 hd).trans (hnX.trans hX)
  have hd2 : 2 ≤ d := hp.1.two_le.trans (Nat.le_of_dvd hdpos
    (dvd_prod_of_mem id (min'_mem P hne)))
  have hle : p * d ≤ N := by
    by_contra! h
    have ht : d ∈ tags N := by
      refine mem_filter.mpr ⟨mem_Icc.mpr ⟨hd2, hdN⟩, ?_⟩
      intro q hq
      obtain ⟨hqp, hqd, _⟩ := Nat.mem_primeFactors.mp hq
      obtain ⟨a, ha, hqa⟩ := (hqp.prime.dvd_finsetProd_iff id).mp hqd
      have he : q = a := (Nat.prime_dvd_prime_iff_eq hqp (hP a ha).1).mp hqa
      subst q
      exact ((Nat.div_lt_iff_lt_mul hdpos).mpr h).trans_le (min'_le _ _ ha)
    obtain ⟨r, hr, hrd⟩ := exists_minimalRoot_dvd
      (fun t ht => le_trans (by decide : 1 ≤ 2) (tag_facts ht).1) ht
    exact hmiss r hr (hrd.trans hd)
  have he := log_le_log (Nat.cast_pos.mpr (Nat.mul_pos hp.1.pos hdpos))
    (Nat.cast_le.mpr hle : (↑_ : ℝ) ≤ ↑N)
  rw [Nat.cast_mul, log_mul (by exact_mod_cast hp.1.ne_zero) (by positivity),
    log_subprod (fun q hq => (hP q hq).1)] at he
  exact he

theorem doubling {N X n : ℕ} (hX : X ≤ N) (hn : n ∈ missing N X)
    (P : Finset ℕ) (hP : ∀ p ∈ P, p.Prime ∧ p ∣ n) :
    scale N ≤ (scale N - ∑ p ∈ P, log p) * 2 ^ P.card := by
  induction P using Finset.strongInductionOn with
  | _ P ih =>
    by_cases hne : P.Nonempty
    · let p := P.min' hne
      have hp : p ∈ P := min'_mem _ _
      have h := ih (P.erase p) (erase_ssubset hp)
        (fun q hq => hP q (mem_of_mem_erase hq))
      have hl : log p + ∑ q ∈ P, log q ≤ log N := least_prime_bound hX hn hP hne
      have hs := add_sum_erase P (fun q : ℕ => log q) hp
      refine h.trans ?_
      conv_rhs =>
        rw [← card_erase_add_one hp, pow_succ, ← mul_assoc, mul_right_comm]
      apply mul_le_mul_of_nonneg_right _ (by positivity)
      unfold scale
      linarith
    · simp [not_nonempty_iff_eq_empty.mp hne]

end OrderAudit.Elementary
