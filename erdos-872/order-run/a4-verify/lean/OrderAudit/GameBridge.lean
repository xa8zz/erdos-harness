import FormalConjectures.ErdosProblems.«872»

/-! Strategy certificates for the imported official minimax definitions. -/

namespace OrderAudit

open Erdos872

/-- A Prolonger certificate. At a Prolonger node it suffices to select one
legal move; at a Shortener node *every* legal reply must preserve the
certificate. `goal` and `scale` allow denominator-free potential bounds. -/
theorem lower_of_certificate_from {n goal scale : ℕ} (s : GamePos n) (I : Bool → GamePos n → Prop)
    (init : I true s)
    (stop : ∀ turn p, I turn p → legalMoves p = ∅ → goal ≤ scale * p.claimed.card)
    (pick : ∀ p, I true p → (legalMoves p).Nonempty →
      ∃ f ∈ legalMoves p, I false (applyMove p f))
    (reply : ∀ p, I false p → ∀ x ∈ legalMoves p, I true (applyMove p x)) :
    goal ≤ scale * gameLength s := by
  classical
  suffices h : ∀ fuel turn (p : GamePos n), p.pool.card ≤ fuel → I turn p →
      goal ≤ scale * gameValueAux fuel turn p by
    exact h _ _ _ le_rfl init
  intro fuel
  induction fuel with
  | zero =>
    intro turn p hp hi
    apply stop turn p hi
    have hemp : p.pool = ∅ := Finset.card_eq_zero.mp (by omega)
    simp [legalMoves, hemp]
  | succ fuel ih =>
    intro turn p hp hi
    have fuel' : ∀ x ∈ legalMoves p, (applyMove p x).pool.card ≤ fuel := by
      intro x hx
      have hx' := (mem_legalMoves.mp hx).1
      have hpos := Finset.card_pos.mpr ⟨x, hx'⟩
      simp only [applyMove, Finset.card_erase_of_mem hx']
      omega
    by_cases hne : (legalMoves p).Nonempty
    · cases turn with
      | false =>
        let f := fun x => gameValueAux fuel true (applyMove p x)
        have hm := Finset.min'_mem ((legalMoves p).image f) (hne.image f)
        obtain ⟨x, hx, he⟩ := Finset.mem_image.mp hm
        have hrec := ih true _ (fuel' x hx) (reply p hi x hx)
        simpa [gameValueAux, hne, f, ← he] using hrec
      | true =>
        obtain ⟨x, hx, hnext⟩ := pick p hi hne
        let f := fun y => gameValueAux fuel false (applyMove p y)
        have hmem := Finset.mem_image_of_mem f hx
        have hmax := Finset.le_max' ((legalMoves p).image f) (f x) hmem
        have hrec := ih false _ (fuel' x hx) hnext
        simpa [gameValueAux, hne, f] using hrec.trans (Nat.mul_le_mul_left scale hmax)
    · simpa [gameValueAux, hne] using stop turn p hi (Finset.not_nonempty_iff_eq_empty.mp hne)

theorem lower_of_certificate {n goal scale : ℕ} (I : Bool → GamePos n → Prop)
    (init : I true (startPos n))
    (stop : ∀ turn p, I turn p → legalMoves p = ∅ → goal ≤ scale * p.claimed.card)
    (pick : ∀ p, I true p → (legalMoves p).Nonempty →
      ∃ f ∈ legalMoves p, I false (applyMove p f))
    (reply : ∀ p, I false p → ∀ x ∈ legalMoves p, I true (applyMove p x)) :
    goal ≤ scale * L n :=
  lower_of_certificate_from (startPos n) I init stop pick reply

/-- A quantitative bound on the robust envelope immediately bounds the
official Prolonger-first value; no redefinition of the game is needed. -/
theorem upper_of_robust {n k : ℕ} (h : PartsIDisproof.V 1 n ≤ k) : L n ≤ k :=
  (PartsIDisproof.erdos872_L_le_V_one n).trans h

end OrderAudit
