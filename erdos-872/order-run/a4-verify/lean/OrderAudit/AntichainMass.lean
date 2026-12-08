import Mathlib

/-! Weighted prefix-cylinder inequality for majority-prime subproducts.
The proof removes the first atom rather than invoking a probability model. -/

namespace OrderAudit.AntichainMass

variable {P : Type*} [DecidableEq P]

def cylinder (w : P → ℝ) (s : Finset P) : ℝ := (s.card.factorial : ℝ) * ∏ p ∈ s, w p

def incomparable (A : Finset (Finset P)) := ∀ S ∈ A, ∀ T ∈ A, S ⊆ T → S=T

private theorem split_first {w : P → ℝ} {S : Finset P} (hne : S.Nonempty) :
    cylinder w S = ∑ p ∈ S, w p * cylinder w (S.erase p) := by
  have per (p : P) (hp : p ∈ S) : w p * cylinder w (S.erase p) =
      ((S.card-1).factorial : ℝ) * ∏ i ∈ S, w i := by
    simp only [cylinder, Finset.card_erase_of_mem hp]
    rw [mul_left_comm, Finset.mul_prod_erase _ _ hp]
  rw [Finset.sum_congr rfl per]
  have hcard : 0 < S.card := Finset.card_pos.mpr hne
  have hf : S.card.factorial = S.card * (S.card-1).factorial := by
    rcases hc : S.card with _ | k
    · omega
    · simp [Nat.factorial_succ]
  simp [cylinder, hf, Nat.cast_mul, mul_assoc]

private theorem decompose {w : P → ℝ} {A : Finset (Finset P)} {U : Finset P}
    (sub : ∀ S ∈ A, S ⊆ U) (ne : ∅ ∉ A) :
    ∑ S ∈ A, cylinder w S =
      ∑ p ∈ U, w p * ∑ S ∈ A.filter (p ∈ ·), cylinder w (S.erase p) := by
  calc
    _ = ∑ S ∈ A, ∑ p ∈ U, if p ∈ S then w p * cylinder w (S.erase p) else 0 := by
      apply Finset.sum_congr rfl
      intro S hS
      have hn : S.Nonempty := Finset.nonempty_iff_ne_empty.mpr (fun h => ne (h ▸ hS))
      rw [split_first hn, ← Finset.sum_filter]
      congr 1
      ext p
      simp only [Finset.mem_filter]
      exact ⟨fun h => ⟨sub S hS h, h⟩, And.right⟩
    _ = _ := by
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro p _
      simp only [Finset.mul_sum, Finset.sum_filter]
      exact Finset.sum_congr rfl (fun S _ => by by_cases h : p ∈ S <;> simp [h])

private theorem local_bound {w : P → ℝ} (hw : ∀ p, 0 ≤ w p) (U : Finset P)
    (mass : ∑ p ∈ U, w p ≤ 1) (A : Finset (Finset P)) (sub : ∀ S ∈ A, S ⊆ U)
    (anti : incomparable A) : ∑ S ∈ A, cylinder w S ≤ 1 := by
  classical
  induction U using Finset.strongInductionOn generalizing A with
  | _ U ih =>
    by_cases empty : ∅ ∈ A
    · have eq : A = {∅} := by
        ext S
        simp only [Finset.mem_singleton]
        exact ⟨fun h => (anti ∅ empty S h (Finset.empty_subset _)).symm, fun h => h ▸ empty⟩
      simp [eq, cylinder]
    · rw [decompose sub empty]
      refine (le_trans (Finset.sum_le_sum (g := fun p => w p) fun p hp => ?_) mass)
      let F := A.filter (p ∈ ·)
      let B := F.image (·.erase p)
      have ir : ∀ S ∈ B, S ⊆ U.erase p := by
        intro S hS
        obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hS
        exact Finset.erase_subset_erase _ (sub T (Finset.mem_filter.mp hT).1)
      have ia : incomparable B := by
        intro S hS T hT hST
        obtain ⟨s, hs, rfl⟩ := Finset.mem_image.mp hS
        obtain ⟨t, ht, rfl⟩ := Finset.mem_image.mp hT
        have hst := Finset.insert_subset_insert p hST
        rw [Finset.insert_erase (Finset.mem_filter.mp hs).2,
          Finset.insert_erase (Finset.mem_filter.mp ht).2] at hst
        exact congrArg (·.erase p) (anti s (Finset.mem_filter.mp hs).1 t (Finset.mem_filter.mp ht).1 hst)
      have hm := (Finset.sum_le_sum_of_subset_of_nonneg (Finset.erase_subset p U)
        (fun i _ _ => hw i)).trans mass
      have hb := ih (U.erase p) (Finset.erase_ssubset hp) hm B ir ia
      have hi : Set.InjOn (fun s : Finset P => s.erase p) (F : Set (Finset P)) :=
        fun s hs t ht h => Finset.erase_injOn' p (Finset.mem_filter.mp hs).2 (Finset.mem_filter.mp ht).2 h
      rw [show (∑ S ∈ B, cylinder w S) = ∑ S ∈ F, cylinder w (S.erase p) from Finset.sum_image hi] at hb
      simpa using mul_le_mul_of_nonneg_left hb (hw p)

/-- Antichains of *nonempty* allowed small-factor subsets spend at most the
available small-prime mass, including when subset cardinalities differ. -/
theorem weighted_antichain {w : P → ℝ} (hw : ∀ p, 0 ≤ w p) (U : Finset P)
    (mass : ∑ p ∈ U, w p ≤ 1) (A : Finset (Finset P)) (sub : ∀ S ∈ A, S ⊆ U)
    (anti : incomparable A) (h0 : ∅ ∉ A) :
    ∑ S ∈ A, cylinder w S ≤ ∑ p ∈ U, w p := by
  classical
  by_cases hU : (∑ p ∈ U, w p) = 0
  · have hzero : ∀ p ∈ U, w p = 0 := (Finset.sum_eq_zero_iff_of_nonneg fun p _ => hw p).mp hU
    rw [decompose sub h0]
    apply Finset.sum_le_sum
    intro p hp
    simp [hzero p hp]
  · let M := ∑ p ∈ U, w p
    have hpos : 0 < M := lt_of_le_of_ne (Finset.sum_nonneg (fun p _ => hw p)) (Ne.symm hU)
    let z := fun p => w p/M
    have hnorm : ∑ p ∈ U, z p = 1 := by simp [z, ← Finset.sum_div, M, hU]
    have hb := local_bound (w := z) (fun p => div_nonneg (hw p) hpos.le) U hnorm.le A sub anti
    refine le_trans ?_ (show M * (∑ S ∈ A, cylinder z S) ≤ M by
      simpa using mul_le_mul_of_nonneg_left hb hpos.le)
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro S hS
    have hc : S.card ≠ 0 := fun h => h0 (Finset.card_eq_zero.mp h ▸ hS)
    have hp : M ^ S.card ≤ M := pow_le_of_le_one hpos.le mass hc
    have hz : 0 ≤ cylinder z S := mul_nonneg (Nat.cast_nonneg _) (Finset.prod_nonneg fun _ _ =>
      div_nonneg (hw _) hpos.le)
    have he : cylinder w S = M^S.card * cylinder z S := by
      simp only [cylinder, z, Finset.prod_div_distrib, Finset.prod_const]
      field_simp [hpos.ne']
    exact he ▸ mul_le_mul_of_nonneg_right hp hz

end OrderAudit.AntichainMass
