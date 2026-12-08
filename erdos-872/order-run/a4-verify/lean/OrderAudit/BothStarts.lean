import OrderAudit.DivisorBound
import OrderAudit.Quantitative

/-! The Shortener-first move order directly on the upstream `gameValueAux`. -/

namespace OrderAudit
open Erdos872 Erdos872.PartsIDisproof

noncomputable def shortFirst (n : ℕ) :=
  gameValueAux (startPos n).pool.card false (startPos n)

/-- A first Shortener choice plus the following ordinary Prolonger choice
fit in two hypothetical opening selections of the robust Prolonger. -/
theorem shortFirst_le_V_two (n : ℕ) : shortFirst n ≤ V 2 n := by
  classical
  let p := startPos n
  suffices fuel_bound : ∀ fuel : ℕ, gameValueAux fuel false p ≤ V 2 n by
    exact fuel_bound _
  intro fuel
  cases fuel with
  | zero => simp [gameValueAux, p, startPos]
  | succ f =>
    by_cases hl : (legalMoves p).Nonempty
    · obtain ⟨x, hx⟩ := hl
      have hx2 := Finset.mem_Icc.mp (legal_start n ▸ hx)
      have hwin := SWin_V (b := 2) (isSubDownset_refl (Finset.Icc 1 n))
      obtain ⟨k, hk, hnext⟩ := hwin.elim_openP_succ
        (x := x) (Finset.mem_Icc.mpr ⟨by omega, hx2.2⟩)
      have he : legalMoves (applyMove p x) = afterMove (Finset.Icc 1 n) x := by
        rw [legalMoves_applyMove_eq_afterMove hx, show legalMoves p = Finset.Icc 2 n from legal_start n]
        ext y
        simp only [afterMove, Finset.mem_filter, Finset.mem_Icc]
        constructor
        · rintro ⟨⟨hy, hy'⟩, ha, hb⟩
          exact ⟨⟨by omega, hy'⟩, ha, hb⟩
        · rintro ⟨⟨hy, hy'⟩, ha, hb⟩
          have hn : y ≠ 1 := by rintro rfl; exact ha (one_dvd _)
          exact ⟨⟨by omega, hy'⟩, ha, hb⟩
      have hd : Disjoint (applyMove p x).claimed (applyMove p x).pool := by simp [p, applyMove, startPos]
      have hrec := gameValueAux_le_of_SWin f true (applyMove p x) k hd
        (by simpa [he] using hnext.to_prolonger_of_openP_one)
      have hc : (applyMove p x).claimed.card = 1 := by simp [p, applyMove, startPos]
      have hv : gameValueAux f true (applyMove p x) ≤ V 2 n := by omega
      let fallback := fun y => gameValueAux f true (applyMove p y)
      have hmin := Finset.min'_le ((legalMoves p).image fallback) (fallback x) (Finset.mem_image_of_mem _ hx)
      simpa [gameValueAux, show (legalMoves p).Nonempty from ⟨x,hx⟩, fallback] using (hmin.trans hv)
    · simp only [gameValueAux, dif_neg hl]
      exact Nat.zero_le _

end OrderAudit
