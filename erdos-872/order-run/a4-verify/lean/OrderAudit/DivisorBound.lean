import OrderAudit.TargetGame

/-! A closed-form sum over the actual divisors of upper-half targets. -/

namespace OrderAudit

open Erdos872 TargetGame

theorem legal_start (n : ℕ) : legalMoves (startPos n) = Finset.Icc 2 n := by
  ext t
  simp [mem_legalMoves, IsPrimitive, startPos]

theorem upper_dvd_eq {n t y : ℕ} (ht : n < 2*t) (hyn : y ≤ n) (hy : 0 < y)
    (h : t ∣ y) : y = t := by
  obtain ⟨k, rfl⟩ := h
  cases k with
  | zero => simp at hy
  | succ k =>
    cases k with
    | zero => simp
    | succ k =>
      have hle := Nat.mul_le_mul_left t (show 2 ≤ k+1+1 by omega)
      omega

private theorem start_slots {n t : ℕ} (ht2 : 2 ≤ t) (htn : t ≤ n) (hbig : n < 2*t) :
    slots (startPos n) t = (t.divisors.erase 1).erase t := by
  ext x
  simp only [slots, legal_start, Finset.mem_filter, Finset.mem_Icc, Finset.mem_erase,
    Nat.mem_divisors]
  constructor
  · rintro ⟨⟨hx2, hxn⟩, hxt, h | h⟩
    · exact ⟨hxt, by omega, h, by omega⟩
    · exact (hxt (upper_dvd_eq hbig hxn (by omega) h)).elim
  · rintro ⟨hxt, hx1, h, _⟩
    have hxpos := Nat.pos_of_dvd_of_pos h (show 0 < t by omega)
    exact ⟨⟨by omega, (Nat.le_of_dvd (by omega) h).trans htn⟩, hxt, Or.inl h⟩

private theorem start_slot_card {n t : ℕ} (ht2 : 2 ≤ t) (htn : t ≤ n) (hbig : n < 2*t) :
    (slots (startPos n) t).card = t.divisors.card - 2 := by
  have ht0 : t ≠ 0 := by omega
  have h1 : 1 ∈ t.divisors := Nat.mem_divisors.mpr ⟨one_dvd _, ht0⟩
  have htt : t ∈ t.divisors.erase 1 :=
    Finset.mem_erase.mpr ⟨by omega, Nat.mem_divisors.mpr ⟨dvd_refl _, ht0⟩⟩
  rw [start_slots ht2 htn hbig, Finset.card_erase_of_mem htt, Finset.card_erase_of_mem h1]
  omega

theorem upper_half_target_sum_from {n : ℕ} (s : GamePos n) (disj : Disjoint s.claimed s.pool)
    (F : Finset ℕ) (legal : F ⊆ legalMoves s)
    (upper : ∀ t ∈ F, 2 ≤ t ∧ t ≤ n ∧ n < 2*t) :
    (s.claimed.card : ℚ) + ∑ t ∈ F, (1/2 : ℚ) ^ (t.divisors.card - 2) ≤ (gameLength s : ℚ) := by
  classical
  let R := (legalMoves (startPos n)).card
  have sub (t : ℕ) : slots s t ⊆ slots (startPos n) t := by
    intro x hx
    obtain ⟨hx, h⟩ := Finset.mem_filter.mp hx
    refine Finset.mem_filter.mpr ⟨?_, h⟩
    rw [legal_start]
    exact (mem_legalMoves.mp hx).2.1 (Finset.mem_insert_self _ _)
  have anti : Incomparable F := fun a ha b hb hab h =>
    hab (upper_dvd_eq (upper a ha).2.2 (upper b hb).2.1 (by have := (upper b hb).1; omega) h).symm
  have rank (t : ℕ) (_ : t ∈ F) : (slots (startPos n) t).card ≤ R :=
    Finset.card_le_card (Finset.filter_subset _ _)
  have natBound := TargetGame.lower_from s disj F legal anti
    (fun t ht => (Finset.card_le_card (sub t)).trans (rank t ht))
  have ratBound : (2:ℚ)^R * s.claimed.card + (∑ t ∈ F, (2:ℚ)^(R-(slots s t).card)) ≤
      (2:ℚ)^R * gameLength s := by
    unfold bank at natBound
    exact_mod_cast natBound
  apply (mul_le_mul_iff_right₀ (show (0:ℚ) < 2^R by positivity)).mp
  rw [mul_add, Finset.mul_sum]
  refine le_trans (add_le_add le_rfl (Finset.sum_le_sum fun t ht => ?_)) ratBound
  refine le_trans (le_of_eq ?_) (pow_le_pow_right₀ (by norm_num : (1:ℚ) ≤ 2)
    (Nat.sub_le_sub_left (Finset.card_le_card (sub t)) R))
  have h := upper t ht
  rw [← start_slot_card h.1 h.2.1 h.2.2]
  have hp : (2:ℚ)^R = 2^(R-(slots (startPos n) t).card) * 2^(slots (startPos n) t).card := by
    rw [← pow_add, Nat.sub_add_cancel (rank t ht)]
  rw [hp, div_pow, one_pow]
  field_simp

/-- For every upper-half target family, Prolonger can force this lower
bound on the official minimax length, against all legal Shortener replies. -/
theorem upper_half_target_sum {n : ℕ} (F : Finset ℕ)
    (upper : ∀ t ∈ F, 2 ≤ t ∧ t ≤ n ∧ n < 2*t) :
    ∑ t ∈ F, (1/2 : ℚ) ^ (t.divisors.card - 2) ≤ (L n : ℚ) := by
  have legal : F ⊆ legalMoves (startPos n) := by
    rw [legal_start]
    exact fun t ht => Finset.mem_Icc.mpr ⟨(upper t ht).1, (upper t ht).2.1⟩
  simpa [L, startPos] using upper_half_target_sum_from (startPos n) (by simp [startPos])
    F legal upper

end OrderAudit
