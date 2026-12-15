import OrderAudit.DivisorBound

/-! The actual minimax value dominates the upper-half divisor sum, and hence
every fixed multiple of `n (log log n)^k / log n`. The prime incidence
argument uses Chebyshev's bounds, not an assumed prime number theorem. -/

open Filter Finset Real Erdos872 Erdos872.PartsIArith

namespace OrderAudit

private theorem target_sum_real {n : ℕ} (F : Finset ℕ)
    (hu : ∀ t ∈ F, 2 ≤ t ∧ t ≤ n ∧ n < 2 * t) :
    (∑ t ∈ F, (1 / 2 : ℝ) ^ (t.divisors.card - 2)) ≤ (L n : ℝ) := by
  have h := (Rat.cast_le (K := ℝ)).mpr (upper_half_target_sum F hu)
  push_cast at h
  exact h

theorem upper_half_real (n : ℕ) (hn : 2 ≤ n) :
    (∑ t ∈ Ioc (n / 2) n, (2 : ℝ) ^ (-((t.divisors.card : ℤ) - 2))) ≤ (L n : ℝ) := by
  have hu (t : ℕ) (ht : t ∈ Ioc (n / 2) n) : 2 ≤ t ∧ t ≤ n ∧ n < 2 * t := by
    rw [mem_Ioc] at ht
    omega
  refine le_trans (le_of_eq (sum_congr rfl fun t ht => ?_)) (target_sum_real _ hu)
  have ht2 := (hu t ht).1
  have hcard : 2 ≤ t.divisors.card := by
    have hs : ({1, t} : Finset ℕ) ⊆ t.divisors := by
      intro x hx
      rw [mem_insert, mem_singleton] at hx
      refine Nat.mem_divisors.mpr ⟨?_, by omega⟩
      rcases hx with rfl | rfl <;> simp
    simpa [show 1 ≠ t by omega] using card_le_card hs
  rw [← Nat.cast_ofNat (n := 2) (R := ℤ), ← Nat.cast_sub hcard, zpow_neg, zpow_natCast,
    one_div, inv_pow]

namespace Lower

def shell (n r : ℕ) : Finset ℕ :=
  (Ioc (n / 2) n).filter fun t => t.divisors.card ≤ r

theorem shell_le (n r : ℕ) (hn : 2 ≤ n) :
    ((shell n r).card : ℝ) * (1 / 2 : ℝ) ^ r ≤ (L n : ℝ) := by
  have hu (t : ℕ) (ht : t ∈ shell n r) : 2 ≤ t ∧ t ≤ n ∧ n < 2 * t := by
    have := mem_Ioc.mp (mem_filter.mp ht).1
    omega
  refine le_trans ?_ (target_sum_real _ hu)
  rw [← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun t ht => pow_le_pow_of_le_one (by norm_num) (by norm_num) ?_
  exact (Nat.sub_le _ _).trans (mem_filter.mp ht).2

private theorem extend {p t n r : ℕ} (hp : p.Prime) (ht : t ∈ shell (n / p) r) :
    t * p ∈ shell n (2 * r) := by
  obtain ⟨ht, hr⟩ := mem_filter.mp ht
  obtain ⟨hl, hu⟩ := mem_Ioc.mp ht
  refine mem_filter.mpr ⟨mem_Ioc.mpr ⟨?_, (Nat.le_div_iff_mul_le hp.pos).mp hu⟩, ?_⟩
  · have h := (Nat.div_lt_iff_lt_mul hp.pos).mp (show n / p < 2 * t by omega)
    rw [mul_assoc] at h
    omega
  · rw [Nat.divisors_mul, hp.divisors]
    refine card_mul_le.trans ?_
    rw [card_pair (Ne.symm hp.ne_one), mul_comm]
    exact Nat.mul_le_mul_left 2 hr

theorem incidence (n r : ℕ) (P : Finset ℕ) (hP : ∀ p ∈ P, p.Prime) :
    (∑ p ∈ P, (shell (n / p) r).card) ≤ (shell n (2 * r)).card * (2 * r) := by
  let f : (Σ _ : ℕ, ℕ) → (Σ _ : ℕ, ℕ) := fun ⟨p, t⟩ => ⟨t * p, p⟩
  let A := P.sigma fun p => shell (n / p) r
  let B := (shell n (2 * r)).sigma Nat.divisors
  have h : A.card ≤ B.card := by
    apply card_le_card_of_injOn f
    · rintro ⟨p, t⟩ hx
      obtain ⟨hp, ht⟩ := mem_sigma.mp hx
      have he := extend (hP p hp) ht
      have hpos := (mem_Ioc.mp (mem_filter.mp he).1).1
      exact mem_sigma.mpr ⟨he, Nat.mem_divisors.mpr ⟨dvd_mul_left _ _,
        ne_of_gt (lt_of_le_of_lt (Nat.zero_le _) hpos)⟩⟩
    · rintro ⟨p, t⟩ hx ⟨q, s⟩ _ he
      have hp := (hP p (mem_sigma.mp hx).1).pos
      have hpq : p = q := congrArg Sigma.snd he
      subst q
      have heq : t * p = s * p := congrArg Sigma.fst he
      rw [Nat.eq_of_mul_eq_mul_right hp heq]
  dsimp only [A, B] at h
  rw [card_sigma, card_sigma] at h
  refine h.trans ?_
  rw [← Nat.nsmul_eq_mul (shell n (2 * r)).card, ← sum_const]
  exact sum_le_sum fun t ht => (mem_filter.mp ht).2

private theorem seed (n : ℕ) :
    (primesUpTo n \ primesUpTo (n / 128)).card ≤ (shell n 256).card * 256 := by
  let P := primesUpTo n \ primesUpTo (n / 128)
  refine le_trans ?_ (incidence n 128 P fun _ hp => (mem_filter.mp (Finset.mem_sdiff.mp hp).1).2)
  change P.card ≤ _
  rw [← mul_one P.card, ← Nat.nsmul_eq_mul P.card, ← sum_const]
  refine sum_le_sum fun p hp => card_pos.mpr ⟨n / p, ?_⟩
  obtain ⟨h, h'⟩ := Finset.mem_sdiff.mp hp
  obtain ⟨hp', hpr⟩ := mem_filter.mp h
  obtain ⟨hpos, hpn⟩ := mem_Icc.mp hp'
  have hl : n / 128 < p := lt_of_not_ge fun he =>
    h' (mem_filter.mpr ⟨mem_Icc.mpr ⟨hpos, he⟩, hpr⟩)
  have hu : n / p < 128 := by
    rw [Nat.div_lt_iff_lt_mul hpr.pos, mul_comm]
    exact (Nat.div_lt_iff_lt_mul (by norm_num : 0 < 128)).mp hl
  have h1 : 1 ≤ n / p := (Nat.le_div_iff_mul_le hpr.pos).mpr (by simpa using hpn)
  exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨by omega, le_rfl⟩, (Nat.card_divisors_le_self _).trans hu.le⟩

private theorem count (n : ℕ) : (primesUpTo n).card = n.primeCounting := by
  rw [primesUpTo_eq_range, Nat.primeCounting, Nat.primeCounting', Nat.count_eq_card_filter_range]

private theorem many_primes :
    ∀ᶠ n : ℕ in atTop,
      (n : ℝ) / 8 ≤ ((primesUpTo n \ primesUpTo (n / 128)).card : ℝ) * log n := by
  have hπ : ∀ᶠ m : ℕ in atTop,
      (m.primeCounting : ℝ) ≤ (log 4 + 1) * m / log m := by
    simpa using (tendsto_natCast_atTop_atTop (R := ℝ)).eventually
      (Chebyshev.eventually_primeCounting_le zero_lt_one)
  obtain ⟨M, hM⟩ := eventually_atTop.1 hπ
  filter_upwards [eventually_ge_atTop (128 * M), eventually_ge_atTop 32768] with n hn hn'
  let m := n / 128
  have hmn : 128 * m ≤ n := by dsimp [m]; omega
  have hm : 256 ≤ m := by dsimp [m]; omega
  have hn2 : n ≤ m ^ 2 := by
    have h : n < 128 * (m + 1) := by dsimp [m]; omega
    nlinarith
  have hpos : 0 < log (m : ℝ) := log_pos (by exact_mod_cast (by omega : 1 < m))
  have hln : log (n : ℝ) ≤ 2 * log (m : ℝ) := by
    have h := log_le_log (x := (n : ℝ)) (by positivity) (show (n : ℝ) ≤ (m : ℝ) ^ 2 by
      exact_mod_cast hn2)
    simpa [log_pow] using h
  have hsmall : (m.primeCounting : ℝ) * log n ≤ (n : ℝ) / 8 := by
    have h1 := (le_div_iff₀ hpos).mp (hM m (by dsimp [m]; omega))
    have h2 : (128 : ℝ) * m ≤ n := by exact_mod_cast hmn
    have h3 := mul_le_mul_of_nonneg_right log_four_le_two (Nat.cast_nonneg (α := ℝ) m)
    linarith [mul_le_mul_of_nonneg_left hln (Nat.cast_nonneg (α := ℝ) m.primeCounting)]
  have hlarge : (n : ℝ) / 4 ≤ (n.primeCounting : ℝ) * log n := by
    have h1 := (Chebyshev.psi_ge n).trans (Chebyshev.psi_le_primeCounting_mul_log n)
    have h2 := log_le_sub_one_of_pos (show 0 < ((n : ℝ) + 1) / 8 by positivity)
    rw [log_div (by positivity) (by norm_num)] at h2
    have hnR : (32768 : ℝ) ≤ n := by exact_mod_cast hn'
    have h3 := mul_le_mul_of_nonneg_left log_two_gt_d9.le (Nat.cast_nonneg (α := ℝ) n)
    linarith [log_le_sub_one_of_pos (show (0 : ℝ) < 8 by norm_num)]
  have hsub : primesUpTo m ⊆ primesUpTo n := by
    intro p hp
    obtain ⟨hp', hp''⟩ := mem_filter.mp hp
    exact mem_filter.mpr ⟨mem_Icc.mpr ⟨(mem_Icc.mp hp').1,
      (mem_Icc.mp hp').2.trans (by omega)⟩, hp''⟩
  have heq := card_sdiff_add_card_eq_card hsub
  rw [count, count] at heq
  have heq' := congrArg (fun x : ℕ => (x : ℝ) * log n) heq
  push_cast at heq'
  change (n : ℝ) / 8 ≤ ((primesUpTo n \ primesUpTo m).card : ℝ) * log n
  linarith

private theorem reciprocals (m : ℕ) (hm : 2 ≤ m) :
    log (log m) ≤ 2 * ∑ p ∈ primesUpTo m, 1 / (p : ℝ) := by
  have h2 (p : ℕ) (hp : p ∈ primesUpTo m) : (2 : ℝ) ≤ p := by
    exact_mod_cast (mem_filter.mp hp).2.two_le
  have hp (p : ℕ) (h : p ∈ primesUpTo m) : 0 < 1 - 1 / (p : ℝ) := by
    have ho := h2 p h
    rw [sub_pos, div_lt_one (by linarith : (0 : ℝ) < p)]
    linarith
  have h := log_le_log (prod_pos hp) (prod_one_sub_inv_le_inv_log m hm)
  rw [log_prod (fun p h => (hp p h).ne'), one_div, log_inv] at h
  have h' := neg_le_neg h
  rw [neg_neg] at h'
  refine h'.trans ?_
  rw [← sum_neg_distrib, mul_sum]
  refine sum_le_sum fun p h => ?_
  rw [← log_inv]
  refine (log_le_sub_one_of_pos (inv_pos.mpr (hp p h))).trans ?_
  have ho := h2 p h
  have hpos : (0 : ℝ) < p := by linarith
  rw [sub_le_iff_le_add, inv_le_iff_one_le_mul₀ (hp p h)]
  field_simp
  nlinarith

private theorem half_loglog {n m : ℕ} (hn : 4 ≤ n) (hH : 4 ≤ log (log n))
    (hm : n.sqrt ≤ m) : log (log n) / 2 ≤ log (log m) := by
  have hs : 2 ≤ n.sqrt := Nat.le_sqrt.mpr hn
  have h4 : n ≤ m ^ 4 := by
    have h := (Nat.sqrt_lt'.mp (lt_add_one n.sqrt)).le
    rw [show 4 = 2 * 2 by rfl, pow_mul]
    exact h.trans (Nat.pow_le_pow_left (by nlinarith : n.sqrt + 1 ≤ m ^ 2) 2)
  have hm' : 0 < log (m : ℝ) := log_pos (by exact_mod_cast (by omega : 1 < m))
  have hlog : log (n : ℝ) ≤ 4 * log (m : ℝ) := by
    have h := log_le_log (x := (n : ℝ)) (by positivity)
      (show (n : ℝ) ≤ (m : ℝ) ^ 4 by exact_mod_cast h4)
    simpa [log_pow] using h
  have h := log_le_log (log_pos (by exact_mod_cast (by omega : 1 < n))) hlog
  rw [log_mul (by norm_num) hm'.ne'] at h
  linarith [log_four_le_two]

private theorem each_prime {k n r M : ℕ} {c : ℝ} (hc : 0 < c)
    (hi : ∀ m : ℕ, M ≤ m → c * m * log (log m) ^ k ≤ (shell m r).card * log m)
    (hn : 4 ≤ n) (hH : 4 ≤ log (log n)) (hM : M ≤ n.sqrt)
    (p : ℕ) (hp : p ∈ primesUpTo n.sqrt) :
    c * (n / 2 : ℝ) * (log (log n) / 2) ^ k * (1 / (p : ℝ)) ≤
      (shell (n / p) r).card * log n := by
  let m := n / p
  obtain ⟨hp', hp''⟩ := mem_filter.mp hp
  have hpos := hp''.pos
  have hpm : n.sqrt ≤ m := by
    apply (Nat.le_div_iff_mul_le hpos).mpr
    exact (Nat.mul_le_mul_left n.sqrt (mem_Icc.mp hp').2).trans (Nat.sqrt_le n)
  have hm : 2 ≤ m := (Nat.le_sqrt.mpr hn).trans hpm
  have hmp : (n / 2 : ℝ) * (1 / (p : ℝ)) ≤ m := by
    have h := (Nat.div_lt_iff_lt_mul hpos).mp (show n / p < m + 1 by exact Nat.lt_succ_self _)
    have h1 : n ≤ 2 * m * p := h.le.trans (Nat.mul_le_mul_right p (by omega))
    have h2 : (n : ℝ) ≤ 2 * m * p := by exact_mod_cast h1
    rw [← mul_div_assoc, mul_one, div_le_iff₀ (by positivity : (0 : ℝ) < p)]
    linarith
  have hh := half_loglog hn hH hpm
  have h0 : 0 ≤ log (log n) / 2 := by linarith
  calc
    _ = c * ((n / 2 : ℝ) * (1 / (p : ℝ))) * (log (log n) / 2) ^ k := by ring
    _ ≤ c * m * log (log m) ^ k := by gcongr
    _ ≤ (shell m r).card * log m := hi m (hM.trans hpm)
    _ ≤ _ := mul_le_mul_of_nonneg_left (log_le_log (by positivity)
      (by exact_mod_cast (Nat.div_le_self n p))) (by positivity)

theorem loglog_tendsto : Tendsto (fun n : ℕ => log (log n)) atTop atTop :=
  tendsto_log_atTop.comp (tendsto_log_atTop.comp tendsto_natCast_atTop_atTop)

theorem shell_growth (k : ℕ) :
    ∃ r : ℕ, 0 < r ∧ ∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in atTop,
      c * n * log (log n) ^ k ≤ (shell n r).card * log n := by
  induction k with
  | zero =>
    refine ⟨256, by norm_num, 1 / 2048, by norm_num, ?_⟩
    filter_upwards [many_primes, eventually_ge_atTop 2] with n hn hn'
    have h : ((primesUpTo n \ primesUpTo (n / 128)).card : ℝ) ≤ (shell n 256).card * 256 := by
      exact_mod_cast seed n
    rw [pow_zero]
    linarith [mul_le_mul_of_nonneg_right h (log_natCast_nonneg n)]
  | succ k ih =>
    obtain ⟨r, hr, c, hc, hi⟩ := ih
    obtain ⟨M, hM⟩ := eventually_atTop.1 hi
    refine ⟨2 * r, by omega, c / (16 * r * 2 ^ k), by positivity, ?_⟩
    filter_upwards [eventually_ge_atTop (M * M), eventually_ge_atTop 4,
      loglog_tendsto.eventually (eventually_ge_atTop 4)] with n hn hn' hH
    have hs : 2 ≤ n.sqrt := Nat.le_sqrt.mpr hn'
    have hsum := sum_le_sum (s := primesUpTo n.sqrt)
      (each_prime hc hM hn' hH (Nat.le_sqrt.mpr hn))
    rw [← mul_sum, ← sum_mul] at hsum
    have hrec : log (log n) / 4 ≤ ∑ p ∈ primesUpTo n.sqrt, 1 / (p : ℝ) := by
      linarith [half_loglog hn' hH le_rfl, reciprocals n.sqrt hs]
    have hbound : (∑ p ∈ primesUpTo n.sqrt, ((shell (n / p) r).card : ℝ)) ≤
        (shell n (2 * r)).card * (2 * (r : ℝ)) := by
      exact_mod_cast incidence n r (primesUpTo n.sqrt) fun p hp => (mem_filter.mp hp).2
    have hr' : 0 < 2 * (r : ℝ) := by positivity
    have h0 : 0 ≤ log (log n) := by linarith
    apply (mul_le_mul_iff_left₀ hr').mp
    calc
      _ = c * (n / 2 : ℝ) * (log (log n) / 2) ^ k * (log (log n) / 4) := by
        rw [pow_succ, div_pow]
        field_simp
        ring
      _ ≤ _ := mul_le_mul_of_nonneg_left hrec (by positivity)
      _ ≤ _ := hsum
      _ ≤ _ := by
        have h := mul_le_mul_of_nonneg_right hbound (log_natCast_nonneg n)
        linarith

end Lower

theorem dominates_loglog (k : ℕ) (A : ℝ) :
    ∀ᶠ n : ℕ in atTop, A * n * log (log n) ^ k / log n ≤ (L n : ℝ) := by
  obtain ⟨r, _, c, hc, h⟩ := Lower.shell_growth (k + 1)
  let b : ℝ := (1 / 2 : ℝ) ^ r
  have hb : 0 < b := by unfold b; positivity
  filter_upwards [h, eventually_ge_atTop 2, Lower.loglog_tendsto.eventually
    (eventually_ge_atTop (A / (c * b))), Lower.loglog_tendsto.eventually
    (eventually_ge_atTop 0)] with n hn hn' hA hH
  have hlog := log_pos (show (1 : ℝ) < n by exact_mod_cast (by omega : 1 < n))
  have hA' := (div_le_iff₀ (mul_pos hc hb)).mp hA
  rw [div_le_iff₀ hlog]
  calc
    _ ≤ log (log n) * (c * b) * n * log (log n) ^ k := by gcongr
    _ = c * n * log (log n) ^ (k + 1) * b := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right hn hb.le
    _ = (Lower.shell n r).card * b * log n := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (Lower.shell_le n r hn') hlog.le

end OrderAudit

#print axioms OrderAudit.upper_half_real
#print axioms OrderAudit.dominates_loglog
