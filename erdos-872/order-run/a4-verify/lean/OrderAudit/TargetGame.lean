import OrderAudit.Nested
import OrderAudit.GameBridge

/-! The nested selector on the actual `Erdos872.gameValueAux` game tree. -/

namespace OrderAudit.TargetGame

open Erdos872

noncomputable section

def slots {n : ℕ} (p : GamePos n) (t : ℕ) : Finset ℕ :=
  (legalMoves p).filter fun x => x ≠ t ∧ (x ∣ t ∨ t ∣ x)

def bank {n : ℕ} (R : ℕ) (p : GamePos n) (t : ℕ) : ℕ := 2 ^ (R - (slots p t).card)

def Incomparable (E : Finset ℕ) : Prop := ∀ a ∈ E, ∀ b ∈ E, a ≠ b → ¬ a ∣ b

private theorem legal_after {n x t : ℕ} {p : GamePos n} (h : x ∈ legalMoves p) :
    t ∈ legalMoves (applyMove p x) ↔ t ∈ legalMoves p ∧ ¬t ∣ x ∧ ¬x ∣ t := by
  rw [PartsIDisproof.legalMoves_applyMove_eq_afterMove h, PartsIDisproof.afterMove,
    Finset.mem_filter]

private theorem slots_after {n x t : ℕ} {p : GamePos n} (h : x ∈ legalMoves p) :
    slots (applyMove p x) t ⊆ slots p t \ slots p x := by
  intro y hy
  obtain ⟨hy', ht'⟩ := Finset.mem_filter.mp hy
  obtain ⟨hy0, hyx, hxy⟩ := (legal_after h).mp hy'
  exact Finset.mem_sdiff.mpr ⟨Finset.mem_filter.mpr ⟨hy0, ht'⟩, fun h =>
    (Finset.mem_filter.mp h).2.2.elim hyx hxy⟩

private theorem played {n : ℕ} {p : GamePos n} {x : ℕ}
    (disj : Disjoint p.claimed p.pool) (hx : x ∈ legalMoves p) :
    Disjoint (applyMove p x).claimed (applyMove p x).pool ∧
      (applyMove p x).claimed.card = p.claimed.card + 1 := by
  have hxc := Finset.disjoint_right.mp disj (mem_legalMoves.mp hx).1
  refine ⟨?_, by simp [applyMove, Finset.card_insert_of_notMem hxc]⟩
  simp only [applyMove, Finset.disjoint_left, Finset.mem_insert, Finset.mem_erase]
  rintro a (rfl | ha) ⟨hne, hp⟩
  · exact hne rfl
  · exact Finset.disjoint_left.mp disj ha hp

private theorem grow {n R t : ℕ} {p q : GamePos n} {S : Finset ℕ}
    (rank : (slots p t).card ≤ R) (sub : slots q t ⊆ slots p t \ S) :
    bank R p t * 2 ^ (slots p t ∩ S).card ≤ bank R q t := by
  unfold bank
  rw [← pow_add]
  apply Nat.pow_le_pow_right (by decide)
  have h1 := Finset.card_le_card sub
  have h2 := Finset.card_sdiff_add_card_inter (slots p t) S
  omega

private theorem bounded {n R t : ℕ} {p : GamePos n} (S : Finset ℕ)
    (rank : (slots p t).card ≤ R) :
    bank R p t * 2 ^ (slots p t ∩ S).card ≤ 2^R := by
  unfold bank
  rw [← pow_add]
  apply Nat.pow_le_pow_right (by decide)
  have h := Finset.card_le_card (Finset.inter_subset_left (s₁ := slots p t) (s₂ := S))
  omega

private theorem erase_cost (E : Finset ℕ) (w : ℕ → ℕ) (x b : ℕ)
    (cap : ∀ t ∈ E, w t ≤ b) :
    ∑ t ∈ E, w t ≤ b + ∑ t ∈ E.erase x, w t := by
  by_cases hx : x ∈ E
  · have h := Finset.sum_erase_add E w hx
    have h' := cap x hx
    omega
  · simp [Finset.erase_eq_of_notMem hx]

private def Ready {n : ℕ} (R K : ℕ) (p : GamePos n) : Prop :=
  Disjoint p.claimed p.pool ∧ ∃ E : Finset ℕ, E ⊆ legalMoves p ∧ Incomparable E ∧
    (∀ t ∈ E, (slots p t).card ≤ R) ∧ K ≤ 2^R*p.claimed.card + ∑ t ∈ E, bank R p t

private theorem ready_of_paid {n R K : ℕ} {p : GamePos n}
    (h : Disjoint p.claimed p.pool) (hk : K ≤ 2^R*p.claimed.card) : Ready R K p :=
  ⟨h, ∅, by simp, by simp [Incomparable], by simp, by simpa using hk⟩

private theorem stop_ready {n R K : ℕ} {p : GamePos n} (h : Ready R K p)
    (hempty : legalMoves p = ∅) : K ≤ 2^R*p.claimed.card := by
  obtain ⟨_, E, sub, _, _, h⟩ := h
  have he : E = ∅ := Finset.subset_empty.mp (hempty ▸ sub)
  simpa [he] using h

private theorem step_ready {n R K : ℕ} {p : GamePos n} (h : Ready R K p)
    (moves : (legalMoves p).Nonempty) :
    ∃ f ∈ legalMoves p,
      (legalMoves (applyMove p f) = ∅ → K ≤ 2^R*(applyMove p f).claimed.card) ∧
      ∀ x ∈ legalMoves (applyMove p f), Ready R K (applyMove (applyMove p f) x) := by
  classical
  obtain ⟨disj, E, legal, anti, rank, hk⟩ := h
  by_cases hne : E.Nonempty
  · obtain ⟨f, hf, select⟩ := Nested.select R E (slots p) (bank R p) hne rank
    have hfL := legal hf
    obtain ⟨dp, cp⟩ := played disj hfL
    have e1 : E.erase f ⊆ legalMoves (applyMove p f) := by
      intro t ht
      obtain ⟨hneq, he⟩ := Finset.mem_erase.mp ht
      exact (legal_after hfL).mpr ⟨legal he, anti t he f hf hneq, anti f hf t he hneq.symm⟩
    refine ⟨f, hfL, ?_, ?_⟩
    · intro he
      have hz : E.erase f = ∅ := Finset.subset_empty.mp (he ▸ e1)
      have h0 := erase_cost E (bank R p) f (2^R)
        (fun t _ => Nat.pow_le_pow_right (by decide) (Nat.sub_le _ _))
      simp only [hz, Finset.sum_empty, Nat.add_zero] at h0
      rw [cp, Nat.mul_add, Nat.mul_one]
      omega
    · intro x hx
      let q := applyMove (applyMove p f) x
      obtain ⟨dq, cq⟩ := played dp hx
      obtain ⟨hx0, hxf, hfx⟩ := (legal_after hfL).mp hx
      have hxslot : x ∉ slots p f := fun hm => (Finset.mem_filter.mp hm).2.2.elim hxf hfx
      let z := Nested.surviving (slots p) (bank R p) f x
      let G := (E.erase f).erase x
      let F := G.filter (x ∉ slots p ·)
      have gsub : G ⊆ E := (Finset.erase_subset _ _).trans (Finset.erase_subset _ _)
      have sub : F ⊆ E := (Finset.filter_subset _ _).trans gsub
      have legalF : F ⊆ legalMoves q := by
        intro t ht
        obtain ⟨hg, hxs⟩ := Finset.mem_filter.mp ht
        obtain ⟨htx, ht1⟩ := Finset.mem_erase.mp hg
        refine (legal_after hx).mpr ⟨e1 ht1, ?_, ?_⟩
        · exact fun h => hxs (Finset.mem_filter.mpr ⟨hx0, htx.symm, Or.inr h⟩)
        · exact fun h => hxs (Finset.mem_filter.mpr ⟨hx0, htx.symm, Or.inl h⟩)
      have subslots (t : ℕ) : slots q t ⊆ slots p t \ slots p f :=
        (slots_after hx).trans (Finset.sdiff_subset.trans (slots_after hfL))
      have qrank : ∀ t ∈ F, (slots q t).card ≤ R := fun t ht =>
        (Finset.card_le_card ((subslots t).trans Finset.sdiff_subset)).trans (rank t (sub ht))
      have zcap : ∀ t ∈ E, z t ≤ 2^R := by
        intro t ht
        unfold z Nested.surviving
        split_ifs
        · exact Nat.zero_le _
        · exact bounded _ (rank t ht)
      have sum0 := select x hxslot
      change (∑ t ∈ E, bank R p t) ≤ ∑ t ∈ E, z t at sum0
      have sum1 := erase_cost E z f (2^R) zcap
      have sum2 := erase_cost (E.erase f) z x (2^R)
        (fun t ht => zcap t (Finset.mem_erase.mp ht).2)
      change (∑ t ∈ E.erase f, z t) ≤ 2^R + ∑ t ∈ G, z t at sum2
      have sum3 : (∑ t ∈ G, z t) ≤ ∑ t ∈ F, bank R q t := by
        simp only [F, Finset.sum_filter]
        apply Finset.sum_le_sum
        intro t ht
        by_cases hs : x ∈ slots p t
        · simp [z, Nested.surviving, hs]
        · simpa [z, Nested.surviving, hs] using grow (rank t (gsub ht)) (subslots t)
      refine ⟨dq, F, legalF, fun a ha b hb => anti a (sub ha) b (sub hb), qrank, ?_⟩
      change K ≤ 2^R*(applyMove (applyMove p f) x).claimed.card + ∑ t ∈ F, bank R q t
      rw [cq, cp, Nat.mul_add, Nat.mul_add, Nat.mul_one]
      omega
  · have hk' : K ≤ 2^R*p.claimed.card := by simpa [Finset.not_nonempty_iff_eq_empty.mp hne] using hk
    obtain ⟨f, hf⟩ := moves
    obtain ⟨dp, cp⟩ := played disj hf
    refine ⟨f, hf, fun _ => ?_, fun x hx => ?_⟩
    · exact hk'.trans (Nat.mul_le_mul_left _ (by omega))
    · obtain ⟨dq, cq⟩ := played dp hx
      apply ready_of_paid dq
      exact hk'.trans (Nat.mul_le_mul_left _ (by omega))

/-- Denominator-free minimax theorem for any incomparable family of initially
legal targets, using all genuine blockers rather than a prescribed heuristic. -/
theorem lower_from {n R : ℕ} (s : GamePos n) (disj : Disjoint s.claimed s.pool)
    (F : Finset ℕ) (hf : F ⊆ legalMoves s)
    (anti : Incomparable F) (rank : ∀ t ∈ F, (slots s t).card ≤ R) :
    2^R * s.claimed.card + ∑ t ∈ F, bank R s t ≤ 2^R * gameLength s := by
  let K := 2^R * s.claimed.card + ∑ t ∈ F, bank R s t
  let I := fun (b : Bool) (p : GamePos n) => if b then Ready R K p else
    (legalMoves p = ∅ → K ≤ 2^R*p.claimed.card) ∧ ∀ x ∈ legalMoves p, Ready R K (applyMove p x)
  apply lower_of_certificate_from s I
  · exact ⟨disj, F, hf, anti, rank, le_rfl⟩
  · intro turn p h he
    cases turn
    · exact h.1 he
    · exact stop_ready h he
  · exact fun _ h hl => step_ready h hl
  · exact fun _ h => h.2

theorem lower {n R : ℕ} (F : Finset ℕ) (hf : F ⊆ legalMoves (startPos n))
    (anti : Incomparable F) (rank : ∀ t ∈ F, (slots (startPos n) t).card ≤ R) :
    ∑ t ∈ F, bank R (startPos n) t ≤ 2^R * L n :=
  (Nat.le_add_left _ _).trans (lower_from (startPos n) (by simp [startPos]) F hf anti rank)

end

end OrderAudit.TargetGame
