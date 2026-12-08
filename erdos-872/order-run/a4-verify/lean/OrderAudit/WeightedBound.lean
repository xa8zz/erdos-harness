import OrderAudit.WeightedOpen

/-! Finite robust-envelope bound for arbitrary noninteracting root cones. -/

noncomputable section
namespace OrderAudit.Weighted
open Erdos872 Erdos872.PartsIDisproof

/-- Choose `W r = V (b+1) (N/r)` for an integer-valued exact sweep, then
dominate its sum and maximum by any real-valued analytic majorant. -/
theorem envelope {N b : ℕ} (hb : 1 ≤ b) (R : Finset ℕ) (W : ℕ → ℕ)
    (hRN : R ⊆ Finset.Icc 1 N)
    (hlcm : ∀ r ∈ R, ∀ s ∈ R, r ≠ s → N < Nat.lcm r s)
    (hW : ∀ r ∈ R, V (b+1) (N/r) ≤ W r) :
    (V b N : ℝ) ≤ ((Finset.Icc 1 N).filter (fun x => ∀ r ∈ R, ¬r ∣ x)).card + (R.card : ℝ) +
      (1/2 : ℝ) * ((∑ r ∈ R, W r : ℕ) + (b : ℝ) * maxW W R) := by
  classical
  let E := (Finset.Icc 1 N).filter (fun x => ∀ r ∈ R, ¬ r ∣ x)
  have hpos : ∀ r ∈ R, 1 ≤ r := fun _ hr => (Finset.mem_Icc.mp (hRN hr)).1
  unfold V
  obtain ⟨D, hD, hmax⟩ := Finset.exists_mem_eq_sup
    ((Finset.Icc 1 N).powerset.filter (fun D => IsSubDownset D (Finset.Icc 1 N)))
    (show _ by exact ⟨Finset.Icc 1 N, Finset.mem_filter.mpr
      ⟨Finset.mem_powerset_self _, isSubDownset_refl _⟩⟩) (fun D => robustVal D (.openP b))
  rw [hmax]
  have hdown := (Finset.mem_filter.mp hD).2
  have inv : OpenInv N b b R D ∅ R (fun _ => 0) := by
    refine ⟨hdown.1, Finset.empty_subset R, fun _ hx => hx, Finset.disjoint_empty_left R,
      fun _ h => absurd h (Finset.notMem_empty _),
      fun r hr => proj_isSubDownset_Icc (hpos r hr) hdown, ?_, fun r hr _ hnu => absurd hr hnu⟩
    intro r hr hrD
    rw [Finset.eq_empty_iff_forall_notMem]
    intro m hm
    rw [mem_proj_iff (hpos r hr)] at hm
    exact hrD (hdown.2 (r*m) hm r (hRN hr) (dvd_mul_right r m))
  have hsw := sweep_opening (W := W) hb hpos hlcm (M := 1) (by norm_num)
    (fun r hr => by simpa using (Nat.cast_le (α := ℝ)).mpr (hW r hr))
    b le_rfl D ∅ R (fun _ => 0) inv
  have hreal : (robustVal D (.openP b) : ℝ) ≤ potOpen W R E 1 D ∅ R (fun _ => 0) b :=
    (Nat.cast_le.mpr (robustVal_le_of_SWin hsw)).trans (Nat.floor_le (potOpen_nonneg (by norm_num) ..))
  have he : ((D ∩ E).card : ℝ) ≤ (E.card : ℝ) :=
    Nat.cast_le.mpr (Finset.card_le_card Finset.inter_subset_right)
  change (robustVal D (.openP b) : ℝ) ≤ (E.card : ℝ) + (R.card : ℝ) + _
  simp only [potOpen, Finset.sum_empty, Nat.cast_zero, add_zero] at hreal
  linarith

end OrderAudit.Weighted
end
