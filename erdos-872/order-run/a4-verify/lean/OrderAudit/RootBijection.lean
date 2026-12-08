import OrderAudit.Roots

/-! The exact largest-prime lifting identity in the signed correction to the
coupon moment. Composite cofactors include repeated prime factors. -/

namespace OrderAudit.Roots

open Erdos872.PartsIDisproof

private theorem mem_tag {N t : ℕ} :
    t ∈ tags N ↔ 2 ≤ t ∧ t ≤ N ∧ ∀ p : ℕ, p.Prime → p ∣ t → N < p*t := by
  constructor
  · intro h
    obtain ⟨ht, hn, hall⟩ := tag_facts h
    exact ⟨ht, hn, fun p hp hpt => (Nat.div_lt_iff_lt_mul (by omega)).mp (hall p hp hpt)⟩
  · rintro ⟨ht, hn, hall⟩
    refine Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨ht, hn⟩, fun p hp => ?_⟩
    obtain ⟨hprime, hd, _⟩ := Nat.mem_primeFactors.mp hp
    exact (Nat.div_lt_iff_lt_mul (by omega)).mpr (hall _ hprime hd)

theorem prime_sq_le_of_proper {N t p : ℕ} (ht : t ∈ roots N) (hp : p.Prime)
    (hd : p ∣ t) (hne : p ≠ t) : p*p ≤ N := by
  by_contra! h
  obtain ⟨ht2, htn, _⟩ := tag_facts (minimalRoots_subset _ ht)
  have htag : p ∈ tags N := mem_tag.mpr ⟨hp.two_le, (Nat.le_of_dvd (by omega) hd).trans htn,
    fun q hq hqp => (Nat.prime_dvd_prime_iff_eq hq hp).mp hqp ▸ h⟩
  exact hne ((Finset.mem_filter.mp ht).2 p htag hd)

private theorem lift_tag {N p t : ℕ} (hp : p.Prime) (ht : 2 ≤ t)
    (bounded : ∀ q : ℕ, q.Prime → q ∣ t → q ≤ p) :
    p*t ∈ tags N ↔ t ∈ tags (N/p) := by
  have hpos := hp.pos
  have he (q : ℕ) : N < q*(p*t) ↔ N/p < q*t := by
    rw [Nat.div_lt_iff_lt_mul hpos, show q*(p*t)=(q*t)*p by ring]
  rw [mem_tag, mem_tag]
  constructor
  · rintro ⟨_, hN, ht'⟩
    exact ⟨ht, (Nat.le_div_iff_mul_le hpos).mpr (Nat.mul_comm t p ▸ hN),
      fun q hq hqt => (he q).mp (ht' q hq (dvd_trans hqt (dvd_mul_left t p)))⟩
  · rintro ⟨_, hN, ht'⟩
    obtain ⟨q, hq, hqt⟩ := Nat.exists_prime_and_dvd (show t ≠ 1 by omega)
    refine ⟨by nlinarith, by simpa [Nat.mul_comm] using (Nat.le_div_iff_mul_le hpos).mp hN, ?_⟩
    intro v hv hd
    rcases hv.dvd_mul.mp hd with hvp | hvt
    · obtain rfl := (Nat.prime_dvd_prime_iff_eq hv hp).mp hvp
      exact (he v).mpr ((ht' q hq hqt).trans_le (Nat.mul_le_mul_right t (bounded q hq hqt)))
    · exact (he v).mpr (ht' v hv hvt)

/-- For an eligible large prime `p`, the composite roots of `N/p` correspond
under `s ↦ p*s` exactly to roots of `N` with at least three prime factors
counted with multiplicity and largest factor `p`. `s` is composite precisely
when `2 ≤ s ∧ ¬ s.Prime`. No asymptotic or squarefree assumption is used. -/
theorem large_prime_bijection {N p s : ℕ} (hp : p.Prime) (lo : N < p^3) (hi : p^2 ≤ N) :
    (s ∈ roots (N/p) ∧ ¬s.Prime) ↔
      (p*s ∈ roots N ∧ 2 ≤ s ∧ ¬s.Prime ∧ ∀ q : ℕ, q.Prime → q ∣ s → q ≤ p) := by
  have hp0 := hp.pos
  constructor
  · rintro ⟨hs, hc⟩
    have hsT := minimalRoots_subset _ hs
    obtain ⟨hs2, hsn, _⟩ := tag_facts hsT
    have bound (q : ℕ) (hq : q.Prime) (hd : q ∣ s) : q ≤ p := by
      have hq2 := prime_sq_le_of_proper hs hq hd (by rintro rfl; exact hc hq)
      have hnp : N/p < p*p := (Nat.div_lt_iff_lt_mul hp0).mpr (by simpa [pow_succ] using lo)
      nlinarith
    refine ⟨Finset.mem_filter.mpr ⟨(lift_tag hp hs2 bound).mpr hsT, ?_⟩, hs2, hc, bound⟩
    intro d hd hds
    obtain ⟨hd2, hdN, hdt⟩ := mem_tag.mp hd
    by_cases hpd : p ∣ d
    · obtain ⟨t, rfl⟩ := hpd
      have hts := (Nat.mul_dvd_mul_iff_left hp0).mp hds
      have ht2 : 2 ≤ t := by
        by_contra! h
        interval_cases t
        · simp at hd2
        · have hh := hdt p hp (by simp)
          simp only [mul_one] at hh
          exact (not_lt_of_ge (by simpa [pow_two] using hi)) hh
      have htT := (lift_tag hp ht2 (fun q hq hqt => bound q hq (dvd_trans hqt hts))).mp hd
      exact congrArg (p * ·) ((Finset.mem_filter.mp hs).2 t htT hts)
    · have hdiv : d ∣ s := ((hp.coprime_iff_not_dvd.mpr hpd).symm.dvd_mul_left).mp hds
      obtain ⟨q, hq, hqd⟩ := Nat.exists_prime_and_dvd (show d ≠ 1 by omega)
      have hqle := bound q hq (dvd_trans hqd hdiv)
      have hdle := Nat.le_of_dvd (show 0 < s by omega) hdiv
      have hn1 := hdt q hq hqd
      have hn2 := Nat.mul_le_mul hqle hdle
      have hn3 : p*s ≤ N := by simpa [Nat.mul_comm] using (Nat.le_div_iff_mul_le hp0).mp hsn
      omega
  · rintro ⟨hps, hs2, hc, bound⟩
    refine ⟨Finset.mem_filter.mpr ⟨(lift_tag hp hs2 bound).mp (minimalRoots_subset _ hps), ?_⟩, hc⟩
    intro d hd hds
    have hd2 := (tag_facts hd).1
    have hdN := (lift_tag hp hd2 (fun q hq hqd => bound q hq (dvd_trans hqd hds))).mpr hd
    have hh := (Finset.mem_filter.mp hps).2 (p*d) hdN (Nat.mul_dvd_mul_left p hds)
    exact Nat.eq_of_mul_eq_mul_left hp0 hh

end OrderAudit.Roots
