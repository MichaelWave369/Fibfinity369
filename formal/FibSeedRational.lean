import Mathlib.Algebra.Ring.Rat
import FibSeedInterpolation

namespace Fibfinity
namespace Rationalizable

instance rationalModuleLaws : ModuleLaws ℚ where
  scale n q := (n : ℚ) * q
  addAssociates := add_assoc
  addCommutes := add_comm
  leftCancel := fun _ _ _ h => add_left_cancel h
  rightZero := add_zero
  zeroScalar := by intro x; simp
  oneScalar := by intro x; simp
  zeroValue := by intro n; simp
  addScalars := by intro n m x; simp [add_mul]
  addValues := by intro n x y; simp [mul_add]
  mulScalars := by intro n m x; simp [mul_assoc]

/-- Exact rational finite-cube formula, all integer-index axis recurrences,
seed interpolation, and unique reconstruction. A dimension uses the
equivalent ordered product representation. -/
theorem F09_rational (d : Nat) (c : Tensor Bool d → ℚ) :
    (∀ x, reconstruct d c x = ((seedVertices d).map
      (fun e => (basisProduct d e x : ℚ) * c e)).sum) ∧
    EveryAxis d (reconstruct d c) ∧
    (∀ e, reconstruct d c (seedPoint d e) = c e) ∧
    ∀ f : Tensor Int d → ℚ, EveryAxis d f →
      (∀ e, f (seedPoint d e) = c e) → f = reconstruct d c :=
  ⟨moduleFormula d c, genericF09 d c⟩

theorem F09_rational_two (c : Tensor Bool 2 → ℚ) :
    (∀ x, reconstruct 2 c x = ((seedVertices 2).map
      (fun e => (basisProduct 2 e x : ℚ) * c e)).sum) ∧
    EveryAxis 2 (reconstruct 2 c) ∧
    (∀ e, reconstruct 2 c (seedPoint 2 e) = c e) ∧
    ∀ f : Tensor Int 2 → ℚ, EveryAxis 2 f →
      (∀ e, f (seedPoint 2 e) = c e) → f = reconstruct 2 c :=
  F09_rational 2 c

#print axioms F09_rational
#print axioms F09_rational_two
end Rationalizable
end Fibfinity
