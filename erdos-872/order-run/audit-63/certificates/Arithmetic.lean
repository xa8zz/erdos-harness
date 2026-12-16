import Mathlib

/-! The cleared-denominator Hölder sign, assuming the separate moment and matrix bounds. -/

namespace OrderAudit.Arithmetic

theorem holder_sign :
    21 ^ 7 * (13457427570007428899886731596721 : ℕ) ^ 23993 <
      2 ^ 24000 * 6733334164840202402000000000000 ^ 23993 := by
  decide +kernel

theorem interpolated_exponent :
    (1 - (7 / 24000 : ℚ)) * (3 / 5) + (7 / 24000) * (9 / 10) = 48007 / 80000 := by
  norm_num

theorem moment_comparison :
    (110257506950554620172238676456031765909759688210013943 : ℕ) * 250 <
      5243 * 5257506950554620172238676456031765909759688210013943 := by
  decide +kernel

theorem sharper_sign :
    5243 * (13457427570007428899886731596721 : ℕ) ^ 3424 <
      250 * 2 ^ 3425 * 6733334164840202402000000000000 ^ 3424 := by
  decide +kernel

theorem sharper_exponent :
    (1 - (1 / 3425 : ℚ)) * (3 / 5) + (1 / 3425) * (9 / 10) = 20553 / 34250 ∧
      (48007 / 80000 : ℚ) < 20553 / 34250 := by
  norm_num

#print axioms holder_sign
#print axioms interpolated_exponent
#print axioms moment_comparison
#print axioms sharper_sign
#print axioms sharper_exponent

end OrderAudit.Arithmetic
