import Mathlib

namespace OrderAudit.Nested

variable {T V : Type*} [DecidableEq V]

def surviving (D : T → Finset V) (w : T → ℕ) (f : T) (x : V) (t : T) : ℕ :=
  if x ∈ D t then 0 else w t * 2 ^ (D t ∩ D f).card

private theorem empty_family_slots (E : Finset T) (D : T → Finset V) (w : T → ℕ)
    (hne : E.Nonempty) (h : ∀ t ∈ E, D t = ∅) :
    ∃ f ∈ E, ∀ x ∉ D f, ∑ t ∈ E, w t ≤ ∑ t ∈ E, surviving D w f x t := by
  obtain ⟨f, hf⟩ := hne
  refine ⟨f, hf, fun x _ => Finset.sum_le_sum fun t ht => ?_⟩
  simp [surviving, h t ht]

/-- Nested maximum-star selection, in denominator-free form. Capture doubles
the coefficient once per newly protected slot. Any star outside the selected
target may be erased, yet the whole surviving bank pays for the original. -/
theorem select (r : ℕ) (E : Finset T) (D : T → Finset V) (w : T → ℕ)
    (hne : E.Nonempty) (rank : ∀ t ∈ E, (D t).card ≤ r) :
    ∃ f ∈ E, ∀ x ∉ D f, ∑ t ∈ E, w t ≤ ∑ t ∈ E, surviving D w f x t := by
  classical
  induction r generalizing E D with
  | zero =>
    exact empty_family_slots E D w hne
      (fun t ht => Finset.card_eq_zero.mp (Nat.le_zero.mp (rank t ht)))
  | succ r ih =>
    let U := E.biUnion D
    by_cases hu : U.Nonempty
    · let star := fun x => ∑ t ∈ E, if x ∈ D t then w t else 0
      obtain ⟨v, hv, hmax⟩ := Finset.exists_max_image U star hu
      obtain ⟨t, ht, hvt⟩ := Finset.mem_biUnion.mp hv
      let A := E.filter (v ∈ D ·)
      let B := E.filter (v ∉ D ·)
      let D' := fun t => (D t).erase v
      have hnA : A.Nonempty := ⟨t, Finset.mem_filter.mpr ⟨ht, hvt⟩⟩
      have rk : ∀ t ∈ A, (D' t).card ≤ r := by
        intro t ht
        obtain ⟨hte, htv⟩ := Finset.mem_filter.mp ht
        have hr := rank t hte
        simp only [D', Finset.card_erase_of_mem htv]
        omega
      obtain ⟨f, hfA, hind⟩ := ih A D' hnA rk
      obtain ⟨hf, hvf⟩ := Finset.mem_filter.mp hfA
      refine ⟨f, hf, fun x hxf => ?_⟩
      have hxv : x ≠ v := fun h => hxf (h ▸ hvf)
      have hrecur := hind x (fun h => hxf (Finset.mem_erase.mp h).2)
      have hA : (∑ t ∈ A, surviving D w f x t) =
          2 * (∑ t ∈ A, surviving D' w f x t) := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro t ht
        have hvt := (Finset.mem_filter.mp ht).2
        have he : D' t ∩ D' f = (D t ∩ D f).erase v := by ext i; simp [D']; tauto
        have hc := Finset.card_erase_add_one (Finset.mem_inter.mpr ⟨hvt, hvf⟩)
        rw [← he] at hc
        have hx' : x ∈ D' t ↔ x ∈ D t := by simp [D', hxv]
        simp only [surviving, hx']
        split_ifs
        · simp
        · rw [← hc, pow_succ]; ring
      have maxx : star x ≤ ∑ t ∈ A, w t := by
        have hsv : star v = ∑ t ∈ A, w t := by simp [star, A, Finset.sum_filter]
        rw [← hsv]
        by_cases hxU : x ∈ U
        · exact hmax x hxU
        · have hh : ∀ t ∈ E, x ∉ D t := fun t ht h => hxU (Finset.mem_biUnion.mpr ⟨t, ht, h⟩)
          have h0 : star x = 0 := Finset.sum_eq_zero fun t ht => by simp [hh t ht]
          simp [h0]
      have lostB : (∑ t ∈ B, if x ∈ D t then w t else 0) ≤ star x := by
        exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          (fun _ _ _ => Nat.zero_le _)
      have hB : (∑ t ∈ B, w t) ≤ (∑ t ∈ B, if x ∈ D t then w t else 0) +
          ∑ t ∈ B, surviving D w f x t := by
        rw [← Finset.sum_add_distrib]
        apply Finset.sum_le_sum
        intro t _
        by_cases h : x ∈ D t <;> simp [surviving, h, Nat.le_mul_of_pos_right]
      have partition (z : T → ℕ) : (∑ t ∈ A, z t) + (∑ t ∈ B, z t) = ∑ t ∈ E, z t := by
        exact Finset.sum_filter_add_sum_filter_not E (v ∈ D ·) z
      rw [← partition w, ← partition (surviving D w f x), hA]
      omega
    · apply empty_family_slots E D w hne
      intro t ht
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro x hx
      exact hu ⟨x, Finset.mem_biUnion.mpr ⟨t, ht, hx⟩⟩

end OrderAudit.Nested
