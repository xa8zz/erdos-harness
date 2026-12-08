import Mathlib

/-! Two independent finite joints in the lower carrier strategy: divisibility
of the actual tagged integers, and retention of every viable old pivot. -/

namespace OrderAudit.TaggedBatches

def encode (ℓ a : ℕ) (S : Finset ℕ) := ℓ^a * ∏ p ∈ S, p

def OtherAtoms (ℓ : ℕ) (S : Finset ℕ) := ∀ p ∈ S, p.Prime ∧ p ≠ ℓ

theorem encode_dvd_iff {ℓ a b : ℕ} {S T : Finset ℕ} (hℓ : ℓ.Prime)
    (hs : OtherAtoms ℓ S) (ht : OtherAtoms ℓ T) :
    encode ℓ a S ∣ encode ℓ b T ↔ a ≤ b ∧ S ⊆ T := by
  constructor
  · intro h
    have h2 : ℓ^a ∣ encode ℓ b T := dvd_trans (dvd_mul_right _ _) h
    have cop : Nat.Coprime ℓ (∏ q ∈ T, q) := by
      apply Nat.coprime_prod_right_iff.mpr
      intro q hq
      exact hℓ.coprime_iff_not_dvd.mpr (fun hd =>
        (ht q hq).2 ((Nat.prime_dvd_prime_iff_eq hℓ (ht q hq).1).mp hd).symm)
    have hpow : ℓ^a ∣ ℓ^b := (cop.pow_left a).dvd_mul_right.mp h2
    refine ⟨(Nat.pow_dvd_pow_iff_le_right hℓ.one_lt).mp hpow, ?_⟩
    intro p hp
    have hpS := Finset.dvd_prod_of_mem (fun q : ℕ => q) hp
    have hpT : p ∣ encode ℓ b T := dvd_trans (dvd_trans hpS (dvd_mul_left _ _)) h
    rcases (hs p hp).1.dvd_mul.mp hpT with htwo | hprod
    · exact False.elim ((hs p hp).2 ((Nat.prime_dvd_prime_iff_eq (hs p hp).1 hℓ).mp
        ((hs p hp).1.dvd_of_dvd_pow htwo)))
    · obtain ⟨q, hq, hpq⟩ := ((hs p hp).1.prime.dvd_finsetProd_iff (fun q : ℕ => q)).mp hprod
      rwa [(Nat.prime_dvd_prime_iff_eq (hs p hp).1 (ht q hq).1).mp hpq]
  · rintro ⟨h, sub⟩
    exact Nat.mul_dvd_mul (pow_dvd_pow ℓ h) (Finset.prod_dvd_prod_of_subset S T id sub)

/-- A strict extension of the set of coordinate labels cannot divide or be
divided by an earlier tagged carrier. Repeated *coordinate* labels are
allowed; the odd primes themselves remain squarefree. -/
theorem strict_support_incomparable {k ℓ : ℕ} (part : ℕ → Fin k) (hℓ : ℓ.Prime)
    {S T : Finset ℕ} (hs : OtherAtoms ℓ S) (ht : OtherAtoms ℓ T)
    (hproper : S.image part ⊂ T.image part) :
    ¬encode ℓ (k-(S.image part).card) S ∣ encode ℓ (k-(T.image part).card) T ∧
    ¬encode ℓ (k-(T.image part).card) T ∣ encode ℓ (k-(S.image part).card) S := by
  have hc := Finset.card_lt_card hproper
  have htK : (T.image part).card ≤ k := by simpa using Finset.card_le_univ (T.image part)
  refine ⟨fun h => ?_, fun h => ?_⟩
  · have := ((encode_dvd_iff hℓ hs ht).mp h).1
    omega
  · have hd := ((encode_dvd_iff hℓ ht hs).mp h).2
    exact (not_le_of_gt hc) (Finset.card_le_card (Finset.image_subset_image hd))

theorem opener_incomparable {ℓ y k : ℕ} (hℓ : ℓ.Prime) (hy : 2 ≤ y) (hk : k ≠ 0) (h : ¬ℓ ∣ y) :
    ¬ ℓ^k ∣ y ∧ ¬ y ∣ ℓ^k := by
  refine ⟨fun hd => h (dvd_trans (dvd_pow_self ℓ hk) hd), fun hd => ?_⟩
  obtain ⟨p, hp, hpy⟩ := Nat.exists_prime_and_dvd (by omega : y ≠ 1)
  obtain rfl := (Nat.prime_dvd_prime_iff_eq hp hℓ).mp (hp.dvd_of_dvd_pow (dvd_trans hpy hd))
  exact h hpy

theorem spacing_survival (p P : ℕ → ℝ) {ρ : ℝ} (hr : 0 ≤ ρ) (hr' : ρ ≤ 1)
    (h0 : P 0 = 1) (h1 : P 1 = 1) (small : ∀ i, p i ≤ ρ*(1-ρ))
    (rec : ∀ i, P (i+2) = P (i+1) - p i * P i) : ∀ t, ρ^t ≤ P t := by
  have step : ∀ t, 0 ≤ P t ∧ ρ*P t ≤ P (t+1) := by
    intro t
    induction t with
    | zero => simp [h0, h1, hr']
    | succ i ih =>
      have hnext := le_trans (mul_nonneg hr ih.1) ih.2
      refine ⟨hnext, ?_⟩
      have ha := mul_le_mul_of_nonneg_right (small i) ih.1
      have hb := mul_le_mul_of_nonneg_left ih.2 (sub_nonneg.mpr hr')
      rw [rec i]
      linarith
  intro t
  induction t with
  | zero => simp [h0]
  | succ i ih =>
    rw [pow_succ']
    exact (mul_le_mul_of_nonneg_left ih hr).trans (step i).2

variable {α : Type*} [DecidableEq α]

def viable (targets bans : Finset (Finset α)) (skinny : Finset α) : Prop :=
  (∃ t ∈ targets, skinny ⊆ t) ∧ ∀ b ∈ bans, ¬b ⊆ skinny

omit [DecidableEq α] in
theorem viable_mono {targets oldBan newBan : Finset (Finset α)} {s t : Finset α}
    (hban : oldBan ⊆ newBan) (hst : s ⊆ t) (hv : viable targets newBan t) :
    viable targets oldBan s := by
  obtain ⟨⟨f, hf, htf⟩, h⟩ := hv
  exact ⟨⟨f, hf, hst.trans htf⟩, fun b hb hbs => h b (hban hb) (hbs.trans hst)⟩

noncomputable def retained (F B : Finset (Finset α)) (fixed batch : Finset α) : Finset α :=
  open scoped Classical in batch.filter fun a => viable F B (insert a fixed)

/-- If the same pivot is repeated downstream, its narrower batch retains
no value not retained upstream. If the downstream pivot differs, use the
single-skinny witness for each fixed value in `restores_every_attack_atom`. -/
theorem retained_monotone {F O N : Finset (Finset α)} {s t A B : Finset α}
    (hb : O ⊆ N) (hst : s ⊆ t) (hbatch : B ⊆ A) :
    retained F N t B ⊆ retained F O s A := by
  classical
  intro a ha
  obtain ⟨haB, h⟩ := Finset.mem_filter.mp ha
  exact Finset.mem_filter.mpr ⟨hbatch haB,
    viable_mono hb (Finset.insert_subset_insert _ hst) h⟩

/-- All pivots hit by the attacker sit in the *same* upstream fat carrier;
one can use different downstream skinny witnesses, not one common witness. -/
theorem restores_every_attack_atom {F old new : Finset (Finset α)} {fixed batch hits : Finset α}
    (hban : old ⊆ new) (hin : hits ⊆ batch)
    (alive : ∀ a ∈ hits, ∃ t, viable F new t ∧ insert a fixed ⊆ t) :
    fixed ∪ hits ⊆ fixed ∪ retained F old fixed batch := by
  classical
  apply Finset.union_subset_union_right
  intro a ha
  obtain ⟨t, ht, hst⟩ := alive a ha
  exact Finset.mem_filter.mpr ⟨hin ha, viable_mono hban hst ht⟩

/-- Recording just one skinny matching an attack excludes every later
viable skinny containing it, even if other attack-pivots remain. -/
theorem one_skinny_excludes {F bans : Finset (Finset α)} (fixed : Finset α) (p : α)
    {t : Finset α} (hv : viable F (insert (insert p fixed) bans) t) :
    ¬ insert p fixed ⊆ t :=
  hv.2 _ (Finset.mem_insert_self ..)

end OrderAudit.TaggedBatches
