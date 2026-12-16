import OrderAudit.BothStarts

/-! Starting the target strategy after an arbitrary first attack.
Remove an opening prime from each smaller target and refill it with a
prime or twice a prime, counting the multiplicity of the refilled target. -/

namespace OrderAudit

open Finset Erdos872

private theorem refill {p x : ℕ} (hp : p.Prime) (hx : 4 ≤ x) :
    ∃ q ∈ Ioc (x / 2) x, ¬p ∣ q ∧ q.divisors.card ≤ 4 := by
  obtain ⟨q, hq, hq1, hq2⟩ := Nat.exists_prime_lt_and_le_two_mul (x / 2) (by omega)
  by_cases h : p ∣ q
  · have he := (Nat.prime_dvd_prime_iff_eq hp hq).mp h
    obtain ⟨s, hs, hs1, hs2⟩ := Nat.exists_prime_lt_and_le_two_mul (x / 4) (by omega)
    refine ⟨2 * s, mem_Ioc.mpr ⟨by omega, by omega⟩, ?_, ?_⟩
    · intro hps
      rcases hp.dvd_mul.mp hps with h2 | h3
      · have := Nat.le_of_dvd (by decide : 0 < 2) h2
        omega
      · have := Nat.le_of_dvd hs.pos h3
        omega
    · rw [Nat.divisors_mul, hs.divisors]
      exact card_mul_le.trans (Nat.mul_le_mul (Nat.card_divisors_le_self _) card_le_two)
  · refine ⟨q, mem_Ioc.mpr ⟨hq1, by omega⟩, h, ?_⟩
    rw [hq.divisors]
    exact card_le_two.trans (by decide)

private def avoid (n r p : ℕ) : Finset ℕ :=
  (Ioc (n / 2) n).filter fun z => ¬p ∣ z ∧ z.divisors.card ≤ r

private theorem replacement {n r p t : ℕ} (hp : p.Prime)
    (ht : t ∈ Ioc (n / 4 / 2) (n / 4)) (hr : t.divisors.card ≤ r) :
    ∃ z ∈ avoid n (4 * r) p, ordCompl[p] t ∈ z.divisors := by
  rw [mem_Ioc] at ht
  let u := ordCompl[p] t
  have ht0 : t ≠ 0 := by omega
  have hu : 0 < u := Nat.ordCompl_pos _ ht0
  have hu4 : 4 ≤ n / u := by
    have : u ≤ n / 4 := (Nat.ordCompl_le _ _).trans ht.2
    rw [Nat.le_div_iff_mul_le hu, mul_comm]
    exact (Nat.le_div_iff_mul_le (by decide : 0 < 4)).mp this
  obtain ⟨q, hq, hnq, hrq⟩ := refill hp hu4
  obtain ⟨hql, hqu⟩ := mem_Ioc.mp hq
  have hbig := (Nat.div_lt_iff_lt_mul hu).mp (show n / u < 2 * q by omega)
  rw [mul_assoc] at hbig
  refine ⟨q * u, mem_filter.mpr ⟨mem_Ioc.mpr ⟨by omega,
    (Nat.le_div_iff_mul_le hu).mp hqu⟩, ?_, ?_⟩, ?_⟩
  · exact fun h => (hp.dvd_mul.mp h).elim hnq (Nat.not_dvd_ordCompl hp ht0)
  · rw [Nat.divisors_mul]
    have hs : u.divisors ⊆ t.divisors :=
      Nat.divisors_subset_of_dvd ht0 (Nat.ordCompl_dvd _ _)
    exact card_mul_le.trans (Nat.mul_le_mul hrq ((card_le_card hs).trans hr))
  · exact Nat.mem_divisors.mpr ⟨dvd_mul_left _ _, by omega⟩

private theorem same_complement {m p x y : ℕ} (hx : x ∈ Ioc (m / 2) m)
    (hy : y ∈ Ioc (m / 2) m) (he : ordCompl[p] x = ordCompl[p] y)
    (hle : x.factorization p ≤ y.factorization p) : x = y := by
  have h : x ∣ y := by
    have hd := Nat.mul_dvd_mul (pow_dvd_pow p hle)
      (show ordCompl[p] x ∣ ordCompl[p] y from he ▸ dvd_refl _)
    rwa [Nat.ordProj_mul_ordCompl_eq_self, Nat.ordProj_mul_ordCompl_eq_self] at hd
  rw [mem_Ioc] at hx hy
  exact (upper_dvd_eq (n := m) (by omega) hy.2 (by omega) h).symm

private theorem count_avoid {n r p : ℕ} (hp : p.Prime) (F : Finset ℕ)
    (hf : ∀ t ∈ F, t ∈ Ioc (n / 4 / 2) (n / 4) ∧ t.divisors.card ≤ r) :
    F.card ≤ (avoid n (4 * r) p).card * (4 * r) := by
  classical
  let G := avoid n (4 * r) p
  have h (t : ℕ) (ht : t ∈ F) := replacement hp (hf t ht).1 (hf t ht).2
  choose! z hz hd using h
  let f : ℕ → (Σ _ : ℕ, ℕ) := fun t => ⟨z t, ordCompl[p] t⟩
  have hcard : F.card ≤ (G.sigma Nat.divisors).card := by
    apply card_le_card_of_injOn f
    · exact fun t ht => mem_sigma.mpr ⟨hz t ht, hd t ht⟩
    · intro x hx y hy he
      have hc : ordCompl[p] x = ordCompl[p] y := congrArg Sigma.snd he
      rcases le_total (x.factorization p) (y.factorization p) with hxy | hyx
      · exact same_complement (hf x hx).1 (hf y hy).1 hc hxy
      · exact (same_complement (hf y hy).1 (hf x hx).1 hc.symm hyx).symm
  rw [card_sigma] at hcard
  refine hcard.trans ?_
  rw [← Nat.nsmul_eq_mul G.card, ← sum_const]
  exact sum_le_sum fun z hz => (mem_filter.mp hz).2.2

private theorem first_minimizer {n : ℕ} (hn : 2 ≤ n) :
    ∃ x ∈ legalMoves (startPos n), shortFirst n = gameLength (applyMove (startPos n) x) := by
  let s := startPos n
  have hn' : (legalMoves s).Nonempty := by
    rw [show legalMoves s = Icc 2 n from legal_start n]
    exact ⟨2, mem_Icc.mpr ⟨le_rfl, hn⟩⟩
  have hf : s.pool.card ≠ 0 := by
    obtain ⟨x, hx⟩ := hn'
    exact (card_pos.mpr ⟨x, (mem_legalMoves.mp hx).1⟩).ne'
  obtain ⟨k, hk⟩ := Nat.exists_eq_succ_of_ne_zero hf
  let f := fun x => gameValueAux k true (applyMove s x)
  obtain ⟨x, hx, he⟩ := mem_image.mp (min'_mem ((legalMoves s).image f) (hn'.image f))
  refine ⟨x, hx, ?_⟩
  have hc : (applyMove s x).pool.card = k := by
    rw [applyMove, card_erase_of_mem (mem_legalMoves.mp hx).1, hk]
    rfl
  change gameValueAux s.pool.card false s = gameValueAux (applyMove s x).pool.card true _
  rw [hc, hk]
  simpa [gameValueAux, hn', f] using he.symm

theorem shortFirst_sum {n : ℕ} (hn : 2 ≤ n) :
    ∃ p : ℕ, p.Prime ∧ p ≤ n ∧
      1 + ∑ t ∈ (Ioc (n / 2) n).filter (fun t => ¬p ∣ t),
        (1/2 : ℚ) ^ (t.divisors.card - 2) ≤ (shortFirst n : ℚ) := by
  obtain ⟨x, hx, he⟩ := first_minimizer hn
  have hxn := mem_Icc.mp (show x ∈ Icc 2 n by rwa [← legal_start])
  obtain ⟨p, hp, hd⟩ := Nat.exists_prime_and_dvd (show x ≠ 1 by omega)
  refine ⟨p, hp, (Nat.le_of_dvd (by omega) hd).trans hxn.2, ?_⟩
  let s := applyMove (startPos n) x
  let G := (Ioc (n / 2) n).filter (fun t => ¬p ∣ t)
  have hG (t : ℕ) (ht : t ∈ G) : 2 ≤ t ∧ t ≤ n ∧ n < 2 * t := by
    have h := (mem_filter.mp ht).1
    rw [mem_Ioc] at h
    omega
  have hleg : G ⊆ legalMoves s := by
    rw [show legalMoves s = _ from PartsIDisproof.legalMoves_applyMove_eq_afterMove hx,
      PartsIDisproof.afterMove, legal_start]
    intro t ht
    obtain ⟨ht2, htn, hbig⟩ := hG t ht
    have hnot := (mem_filter.mp ht).2
    refine mem_filter.mpr ⟨mem_Icc.mpr ⟨ht2, htn⟩, ?_, fun h => hnot (hd.trans h)⟩
    intro h
    exact hnot ((upper_dvd_eq hbig hxn.2 (by omega) h) ▸ hd)
  have disj : Disjoint s.claimed s.pool := by simp [s, applyMove, startPos]
  rw [he]
  simpa [s, applyMove, startPos] using upper_half_target_sum_from s disj G hleg hG

theorem shortFirst_lower {n r : ℕ} (hn : 2 ≤ n) (F : Finset ℕ)
    (hf : ∀ t ∈ F, t ∈ Ioc (n / 4 / 2) (n / 4) ∧ t.divisors.card ≤ r) :
    F.card ≤ 2 ^ (4 * r) * shortFirst n * (4 * r) := by
  obtain ⟨p, hp, _, h⟩ := shortFirst_sum hn
  refine (count_avoid hp F hf).trans (Nat.mul_le_mul_right _ ?_)
  let G := avoid n (4 * r) p
  have hle : (G.card : ℚ) * (1/2) ^ (4 * r) ≤ (shortFirst n : ℚ) := by
    rw [← nsmul_eq_mul, ← sum_const]
    refine le_trans ?_ ((le_add_of_nonneg_left zero_le_one).trans h)
    refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg (s := G) ?_ (by intros; positivity))
    · exact sum_le_sum fun t ht => pow_le_pow_of_le_one (by norm_num) (by norm_num)
        ((Nat.sub_le _ _).trans (mem_filter.mp ht).2.2)
    · intro t ht
      exact mem_filter.mpr ⟨(mem_filter.mp ht).1, (mem_filter.mp ht).2.1⟩
  rw [one_div, inv_pow, ← div_eq_mul_inv, div_le_iff₀ (by positivity), mul_comm] at hle
  exact_mod_cast hle

end OrderAudit
