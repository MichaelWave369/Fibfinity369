import Mathlib.Algebra.Module.LinearMap.Defs
import Mathlib.Algebra.Ring.Rat
import Kernel

namespace FibfinityMathlib
variable {V J : Type} {W : J → Type}
variable [AddCommGroup V] [Module ℚ V]
variable [∀ j, AddCommGroup (W j)] [∀ j, Module ℚ (W j)]

def observations (L : (j : J) → V →ₗ[ℚ] W j) : (j : J) → Kernel.Observation V (W j) :=
  fun j => ⟨L j, (L j).map_sub⟩

theorem F08_difference (L : (j : J) → V →ₗ[ℚ] W j) (x y : V) :
    (∀ j, L j x = L j y) ↔ ∀ j, L j (x-y) = 0 :=
  Kernel.F08_difference (observations L) (fun _ _ _ => sub_eq_zero) x y

theorem F08_injective (L : (j : J) → V →ₗ[ℚ] W j) :
    Function.Injective (fun (x : V) (j : J) => L j x) ↔
      (∀ x : V, (∀ j, L j x = 0) → x=0) :=
  Kernel.F08_injective (observations L) (fun _ _ _ => sub_eq_zero)
    (fun _ _ => sub_eq_zero) (fun _ => sub_zero _)

theorem F08_recovery (L : (j : J) → V →ₗ[ℚ] W j) :
    (∃ recover : (∀ j, W j) → V, ∀ x, recover (fun j => L j x) = x) ↔
      (∀ x : V, (∀ j, L j x = 0) → x=0) :=
  Kernel.F08_recovery (observations L) (fun _ _ _ => sub_eq_zero)
    (fun _ _ => sub_eq_zero) (fun _ => sub_zero _)

#print axioms F08_difference
#print axioms F08_injective
#print axioms F08_recovery
end FibfinityMathlib
