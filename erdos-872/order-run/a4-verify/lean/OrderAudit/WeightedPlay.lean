import OrderAudit.WeightedLocal

/-! The default sweep uses the full quotient boards as its sources. `restart_sifted`
instead retains any holes in the individual projections at the start. -/

noncomputable section
namespace OrderAudit.Weighted
open Erdos872 Erdos872.PartsIDisproof

theorem sweep_post_opening {N b : ℕ} (hb : 1 ≤ b) {R : Finset ℕ}
    (hRpos : ∀ r ∈ R, 1 ≤ r)
    (hRlcm : ∀ r₁ ∈ R, ∀ r₂ ∈ R, r₁ ≠ r₂ → N < Nat.lcm r₁ r₂)
    {W : ℕ → ℕ} {M : ℝ} (hM : 0 ≤ M)
    (hM_bound : ∀ r ∈ R, (V (b+1) (N/r) : ℝ) ≤ M * (W r : ℝ)) :
    let E := (Finset.Icc 1 N).filter (fun x => ∀ r ∈ R, ¬ r ∣ x)
    ∀ n : ℕ, ∀ L Act U : Finset ℕ, ∀ lbud : ℕ → ℕ,
      L.card ≤ n → PostInv N b R L Act U lbud →
      SWin L .shortener (Nat.floor (potShort W E M L Act U lbud)) ∧
      SWin L .prolonger (Nat.floor (potProl W E M L Act U lbud)) := by
  intro E n L Act U lbud hn inv
  let G := fun r => Finset.Icc 1 (N/r)
  have lift : LocalInv G N b R L Act U lbud :=
    ⟨inv.hL_sub, inv.hAct_sub, inv.hU_sub, inv.hdisj, inv.hact, inv.hU_down, inv.hU_dead, inv.hcleared⟩
  apply sweep_from_sources hRpos hRlcm hM (J := fun r => V (b+1) (N/r)) _ hM_bound _ _ _ _ _ hn lift
  intro r _
  exact (SWin_V (isSubDownset_refl (G r))).openP_of_le (by omega)

theorem restart_sifted {N : ℕ} (L R : Finset ℕ)
    (hL : L ⊆ Finset.Icc 1 N) (hpos : ∀ r ∈ R, 1 ≤ r)
    (sep : ∀ r ∈ R, ∀ s ∈ R, r ≠ s → N < Nat.lcm r s)
    (dead : ∀ r ∈ R, r ∉ L → proj r L = ∅) :
    (robustVal L .shortener : ℝ) ≤
      ((L ∩ (Finset.Icc 1 N).filter (fun x => ∀ r ∈ R, ¬r ∣ x)).card : ℝ) + R.card +
        (1/2 : ℝ) * (∑ r ∈ R, robustVal (proj r L) (.openP 2) : ℕ) := by
  let E := (Finset.Icc 1 N).filter (fun x => ∀ r ∈ R, ¬r ∣ x)
  let G := fun r => proj r L
  let J := fun r => robustVal (G r) (.openP 2)
  have inv : LocalInv G N 1 R L ∅ R (fun _ => 0) :=
    ⟨hL, Finset.empty_subset R, fun _ hx => hx, Finset.disjoint_empty_left R,
      fun _ h => absurd h (Finset.notMem_empty _), fun r _ => isSubDownset_refl (G r), dead,
      fun r hr _ hnu => absurd hr hnu⟩
  have sw := (sweep_from_sources hpos sep (W := J) (M := 1) (by norm_num)
    (J := J) (fun r _ => SWin_robustVal (G r) _) (fun r _ => by simp)
    L.card L ∅ R (fun _ => 0) le_rfl inv).1
  have hreal : (robustVal L .shortener : ℝ) ≤ potShort J E 1 L ∅ R (fun _ => 0) :=
    (Nat.cast_le.mpr (robustVal_le_of_SWin sw)).trans (Nat.floor_le (potShort_nonneg (by norm_num) ..))
  simpa [potShort, E, J, G] using hreal

end OrderAudit.Weighted
end
