import Mathlib

namespace OrderAudit.BoundedSlots

variable {T V : Type*} [DecidableEq V]

def mass (E : Finset T) (w : T → ℕ) : ℕ := ∑ t ∈ E, w t

def missing (E : Finset T) (slots : T → Finset V) (w : T → ℕ) (x : V) : ℕ :=
  ∑ t ∈ E, if x ∉ slots t then w t else 0

def star (E : Finset T) (slots : T → Finset V) (w : T → ℕ) (x : V) : ℕ :=
  ∑ t ∈ E, if x ∈ slots t then w t else 0

theorem mass_le_sum_missing {E : Finset T} {B : Finset V}
    {slots : T → Finset V} {w : T → ℕ}
    (h : ∀ t ∈ E, ¬ B ⊆ slots t) :
    mass E w ≤ ∑ x ∈ B, missing E slots w x := by
  unfold mass missing
  rw [Finset.sum_comm]
  apply Finset.sum_le_sum
  intro t ht
  obtain ⟨x, hxB, hxt⟩ := Finset.not_subset.mp (h t ht)
  calc
    w t = (if x ∉ slots t then w t else 0) := by simp [hxt]
    _ ≤ ∑ y ∈ B, if y ∉ slots t then w t else 0 :=
      Finset.single_le_sum (f := fun y => if y ∉ slots t then w t else 0)
        (fun _ _ => Nat.zero_le _) hxB

private theorem heavy_subset_covered {r : ℕ} {E : Finset T} {B : Finset V}
    {slots : T → Finset V} {w : T → ℕ}
    (hpos : 0 < mass E w) (hcard : B.card ≤ r+1)
    (hheavy : ∀ x ∈ B, (r+1) * missing E slots w x < mass E w) :
    ∃ t ∈ E, B ⊆ slots t := by
  by_contra! h
  have hcover := mass_le_sum_missing (w := w) h
  have hn : B.Nonempty := by
    by_contra! he
    simp [he] at hcover
    omega
  have hstrict : (r+1) * (∑ x ∈ B, missing E slots w x) < B.card * mass E w := by
    rw [Finset.mul_sum]
    calc
      _ < ∑ _x ∈ B, mass E w := Finset.sum_lt_sum_of_nonempty hn hheavy
      _ = _ := by simp
  exact (Nat.not_lt_of_ge (Nat.mul_le_mul_right _ hcard))
    (lt_of_le_of_lt (Nat.mul_le_mul_left (r+1) hcover) hstrict)

/-- Any rank-r weighted family contains an edge avoiding every rare complement:
each slot outside the chosen edge misses at least `1/(r+1)` of the family. -/
theorem exists_select {r : ℕ} (E : Finset T) (slots : T → Finset V) (w : T → ℕ)
    (rank : ∀ t ∈ E, (slots t).card ≤ r) (pos : 0 < mass E w) :
    ∃ f ∈ E, ∀ x ∉ slots f, mass E w ≤ (r+1) * missing E slots w x := by
  let U := E.biUnion slots
  let B := U.filter fun x => (r+1) * missing E slots w x < mass E w
  have hh : ∀ x ∈ B, (r+1) * missing E slots w x < mass E w :=
    fun _ hx => (Finset.mem_filter.mp hx).2
  have hsmall : B.card ≤ r := by
    by_contra! hbig
    obtain ⟨B', hsub, hcard⟩ := Finset.exists_subset_card_eq (s := B) hbig
    obtain ⟨t, ht, hBt⟩ := heavy_subset_covered (r := r) pos (le_of_eq hcard)
      (fun x hx => hh x (hsub hx))
    have hab := Finset.card_le_card hBt
    have htr := rank t ht
    omega
  obtain ⟨f, hf, hBf⟩ := heavy_subset_covered pos (Nat.le_succ_of_le hsmall) hh
  refine ⟨f, hf, fun x hxf => ?_⟩
  by_cases hx : x ∈ U
  · by_contra! h
    exact hxf (hBf (Finset.mem_filter.mpr ⟨hx, h⟩))
  · have hnone : ∀ t ∈ E, x ∉ slots t :=
      fun t ht hxt => hx (Finset.mem_biUnion.mpr ⟨t, ht, hxt⟩)
    have hm : missing E slots w x = mass E w := by
      apply Finset.sum_congr rfl
      intro t ht
      simp [hnone t ht]
    rw [hm, Nat.add_mul]
    omega

/-- In a maximum live star `v`, the edge from `exists_select` pays for every
unmarked reply star `x` outside that edge, using only old mass surviving `x`. -/
theorem select_reply_dominator {r : ℕ} (E : Finset T) (slots : T → Finset V)
    (w : T → ℕ) (U : Finset V) (v : V)
    (rank : ∀ t ∈ E, (slots t).card ≤ r) (pos : 0 < star E slots w v)
    (maxv : ∀ x ∈ U, star E slots w x ≤ star E slots w v) :
    ∃ f ∈ E, v ∈ slots f ∧ ∀ x ∈ U, x ∉ slots f →
      star E slots w x ≤ (r+1) * missing (E.filter (fun t => v ∈ slots t)) slots w x := by
  let A := E.filter fun t => v ∈ slots t
  have hm : mass A w = star E slots w v := by
    simp [mass, A, star, Finset.sum_filter]
  obtain ⟨f, hf, h⟩ := exists_select (r := r) A slots w
    (fun t ht => rank t (Finset.mem_filter.mp ht).1) (by omega)
  exact ⟨f, (Finset.mem_filter.mp hf).1, (Finset.mem_filter.mp hf).2,
    fun x hx hxf => (maxv x hx).trans (hm ▸ h x hxf)⟩

end OrderAudit.BoundedSlots
