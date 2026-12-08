import Mathlib

/-! A nonnegative upper matrix contracts every fixed-depth type product
once its positive integer witness satisfies the row inequalities. -/

namespace OrderAudit.Transfer

variable {I : Type*} [Fintype I]

def step (B : I → I → ℝ) (f : I → ℝ) (i : I) : ℝ := ∑ j, B i j * f j

theorem iterate_bound (B : I → I → ℝ) (hB : ∀ i j, 0 ≤ B i j)
    (v x : I → ℝ) (q C : ℝ) (hq : 0 ≤ q) (hC : 0 ≤ C)
    (rows : ∀ i, step B v i ≤ q*v i) (init : ∀ i, x i ≤ C*v i)
    (d : ℕ) (i : I) : (step B)^[d] x i ≤ C*q^d * v i := by
  induction d generalizing i with
  | zero => simpa using init i
  | succ d ih =>
    rw [Function.iterate_succ_apply']
    calc
      step B ((step B)^[d] x) i ≤ ∑ j, B i j * (C*q^d * v j) :=
        Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (ih j) (hB i j)
      _ = C*q^d * step B v i := by
        rw [step, Finset.mul_sum]
        exact Finset.sum_congr rfl fun _ _ => by ring
      _ ≤ C*q^d * (q*v i) := mul_le_mul_of_nonneg_left (rows i) (mul_nonneg hC (pow_nonneg hq _))
      _ = _ := by rw [pow_succ]; ring

def witnessCheck (scale : ℕ) (B : List (List ℕ)) (v : List ℕ) : Bool :=
  B.length == v.length && v.all (0 < ·) && (B.zip v).all fun pair =>
    pair.1.length == v.length && (pair.1.zipWith (· * ·) v).sum < 2*scale*pair.2

end OrderAudit.Transfer
