/-
Copyright 2026 The Formal Conjectures Authors.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/
import FormalConjectures.ErdosProblems.«872»

/-! Weighted adaptation of the pinned formal-conjectures#8872 root sweep.
Regenerate with `python3 regen_weighted.py`. The actual local board
`N / r` in `V` and the imported game invariants are unchanged. -/

noncomputable section
namespace OrderAudit.Weighted
open Erdos872 Erdos872.PartsIDisproof Filter Finset
variable {N : ℕ} {M : ℝ} {W : ℕ → ℕ} {G : ℕ → Finset ℕ} {J : ℕ → ℕ}

/-- Maximum cone weight `W r` over `U`. -/
def maxW (W : ℕ → ℕ) (U : Finset ℕ) : ℕ :=
  U.sup (fun r => W r)

lemma div_le_maxW {U : Finset ℕ} {r : ℕ} (hr : r ∈ U) : W r ≤ maxW W U :=
  Finset.le_sup (f := fun r => W r) hr

lemma maxW_mono {U₁ U₂ : Finset ℕ} (h : U₁ ⊆ U₂) : maxW W U₁ ≤ maxW W U₂ :=
  Finset.sup_mono h

/-- Potential at a free Shortener turn (no pending active-cone immediate response). -/
noncomputable def potShort (W : ℕ → ℕ) (E : Finset ℕ) (M : ℝ)
    (L Act U : Finset ℕ) (lbud : ℕ → ℕ) : ℝ :=
  ((L ∩ E).card : ℝ) + (U.card : ℝ) + ((∑ r ∈ Act, lbud r : ℕ) : ℝ) +
    (M / 2) * ((∑ r ∈ U, W r : ℕ) : ℝ)

/-- Potential at a regular Prolonger turn. -/
noncomputable def potProl (W : ℕ → ℕ) (E : Finset ℕ) (M : ℝ)
    (L Act U : Finset ℕ) (lbud : ℕ → ℕ) : ℝ :=
  ((L ∩ E).card : ℝ) + (U.card : ℝ) + ((∑ r ∈ Act, lbud r : ℕ) : ℝ) +
    (M / 2) * (((∑ r ∈ U, W r : ℕ) : ℝ) + (maxW W U : ℝ))

/-- Potential during Prolonger's opening phase with `rem` opening selections left. -/
noncomputable def potOpen (W : ℕ → ℕ) (R E : Finset ℕ) (M : ℝ)
    (L Act U : Finset ℕ) (lbud : ℕ → ℕ) (rem : ℕ) : ℝ :=
  ((L ∩ E).card : ℝ) + (U.card : ℝ) + ((∑ r ∈ Act, lbud r : ℕ) : ℝ) +
    (M / 2) * (((∑ r ∈ U, W r : ℕ) : ℝ) + (rem : ℝ) * (maxW W R : ℝ))

lemma potShort_nonneg (hM : 0 ≤ M) (E L Act U : Finset ℕ) (lbud : ℕ → ℕ) :
    0 ≤ potShort W E M L Act U lbud := by
  unfold potShort
  positivity

lemma potProl_nonneg (hM : 0 ≤ M) (E L Act U : Finset ℕ) (lbud : ℕ → ℕ) :
    0 ≤ potProl W E M L Act U lbud := by
  unfold potProl
  positivity

lemma potOpen_nonneg (hM : 0 ≤ M) (R E L Act U : Finset ℕ) (lbud : ℕ → ℕ) (rem : ℕ) :
    0 ≤ potOpen W R E M L Act U lbud rem := by
  unfold potOpen
  positivity

lemma potShort_le_potProl (hM : 0 ≤ M) (E L Act U : Finset ℕ) (lbud : ℕ → ℕ) :
    potShort W E M L Act U lbud ≤ potProl W E M L Act U lbud := by
  unfold potShort potProl
  have h : 0 ≤ (M / 2) * (maxW W U : ℝ) := by positivity
  linarith

lemma potShort_mono_L (_ : 0 ≤ M) {E L' L Act U : Finset ℕ} {lbud : ℕ → ℕ} (hsub : L' ⊆ L) :
    potShort W E M L' Act U lbud ≤ potShort W E M L Act U lbud := by
  unfold potShort
  have hc : (L' ∩ E).card ≤ (L ∩ E).card :=
    Finset.card_le_card (Finset.inter_subset_inter_right hsub)
  have hcR : ((L' ∩ E).card : ℝ) ≤ ((L ∩ E).card : ℝ) := Nat.cast_le.mpr hc
  linarith

lemma potProl_mono_L (_ : 0 ≤ M) {E L' L Act U : Finset ℕ} {lbud : ℕ → ℕ} (hsub : L' ⊆ L) :
    potProl W E M L' Act U lbud ≤ potProl W E M L Act U lbud := by
  unfold potProl
  have hc : (L' ∩ E).card ≤ (L ∩ E).card :=
    Finset.card_le_card (Finset.inter_subset_inter_right hsub)
  have hcR : ((L' ∩ E).card : ℝ) ≤ ((L ∩ E).card : ℝ) := Nat.cast_le.mpr hc
  linarith

end OrderAudit.Weighted
end
