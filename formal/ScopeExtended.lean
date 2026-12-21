import FibTensorAxes
import FibSeedRational
import MathlibKernel
import Mathlib.Logic.ExistsUnique

namespace IndependentAxes
def setBit {I : Type} [DecidableEq I] (e : I → Bool) (i : I) (b : Bool) :=
  fun j => if j = i then b else e j

def apply2 {I : Type} [DecidableEq I] (i : I)
    (weight : Bool → Bool → Int) (data : (I → Bool) → Int) (e : I → Bool) :=
  weight (e i) false * data (setBit e i false) +
  weight (e i) true * data (setBit e i true)

theorem axisScope (d : Nat) (i j : Fin d) (different : i ≠ j)
    (a b : Bool → Bool → Int) (data : (Fin d → Bool) → Int) (e : Fin d → Bool) :
    apply2 i a (apply2 j b data) e = apply2 j b (apply2 i a data) e :=
  congrFun (Fibfinity.F06 i j different a b data) e

def Q (r c : Bool) : Int := if r && c then 0 else 1
def R (r c : Bool) : Int := if !r && !c then 0 else 1
def base (e : Fin 1 → Bool) : Int := if e 0 then 0 else 1

example : apply2 (0 : Fin 1) Q (apply2 0 R base) (fun _ => true) ≠
    apply2 (0 : Fin 1) R (apply2 0 Q base) (fun _ => true) := by decide

#print axioms axisScope
end IndependentAxes

namespace IndependentRationalKernel
variable {V J : Type} {W : J → Type}
variable [AddCommGroup V] [Module ℚ V]
variable [∀ j, AddCommGroup (W j)] [∀ j, Module ℚ (W j)]

def readings (f : (j : J) → V →ₗ[ℚ] W j) (x : V) : ∀ j, W j := fun j => f j x

theorem exactFibers (L : (j : J) → V →ₗ[ℚ] W j) (x y : V) :
    readings L x = readings L y ↔ (∀ j, L j (x-y) = 0) := by
  constructor
  · intro h
    exact (FibfinityMathlib.F08_difference L x y).mp (congrFun h)
  · intro h
    exact funext ((FibfinityMathlib.F08_difference L x y).mpr h)

theorem uniqueReadings (L : (j : J) → V →ₗ[ℚ] W j) :
    (∀ x y, readings L x = readings L y → x=y) ↔
    (∀ x, (∀ j, L j x = 0) → x=0) := by
  have h := FibfinityMathlib.F08_injective L
  constructor
  · intro inj
    exact h.mp (fun x y e => inj x y e)
  · intro k x y e
    exact h.mpr k e

theorem hasLeftInverse (L : (j : J) → V →ₗ[ℚ] W j) :
    (∃ decoder : (∀ j, W j) → V, Function.LeftInverse decoder (readings L)) ↔
    (∀ x, (∀ j, L j x = 0) → x=0) :=
  FibfinityMathlib.F08_recovery L

#print axioms exactFibers
#print axioms uniqueReadings
#print axioms hasLeftInverse
end IndependentRationalKernel

namespace IndependentSeed
open Fibfinity Fibfinity.Rationalizable

def Seed (d : Nat) := Tensor Bool d
def Point (d : Nat) := Tensor Int d

def embed : (d : Nat) → Seed d → Point d
  | 0, _ => ()
  | _+1, (b, t) => (if b then 1 else 0, embed _ t)

theorem embed_eq (d : Nat) (e : Seed d) : embed d e = seedPoint d e := by
  induction d with
  | zero => rfl
  | succ d ih =>
    rcases e with ⟨b,t⟩
    change (if b then (1:Int) else 0, embed d t) =
      (if b then (1:Int) else 0, seedPoint d t)
    rw [ih t]

def recurrence : (d : Nat) → (Point d → ℚ) → Prop
  | 0, _ => True
  | d+1, f =>
      (∀ t : Point d, ∀ n : Int, f (n+2,t) = f (n+1,t) + f (n,t)) ∧
      (∀ n : Int, recurrence d (fun t => f (n,t)))

theorem recurrence_eq (d : Nat) (f : Point d → ℚ) :
    recurrence d f ↔ EveryAxis d f := by
  induction d with
  | zero => rfl
  | succ d ih =>
    change ((∀ t : Point d, ∀ n : Int, f (n+2,t) = f (n+1,t) + f (n,t)) ∧
      (∀ n : Int, recurrence d (fun t => f (n,t)))) ↔
      ((∀ t : Point d, OneRec (fun n => f (n,t))) ∧
      (∀ n : Int, EveryAxis d (fun t => f (n,t))))
    constructor
    · intro h
      exact ⟨h.1, fun n => (ih _).mp (h.2 n)⟩
    · intro h
      exact ⟨h.1, fun n => (ih _).mpr (h.2 n)⟩

theorem allRationalSeeds (d : Nat) (c : Seed d → ℚ) :
    ∃! f : Point d → ℚ, recurrence d f ∧ (∀ e, f (embed d e) = c e) := by
  obtain ⟨_, rec, seeds, unique⟩ := F09_rational d c
  refine ⟨reconstruct d c, ⟨(recurrence_eq d _).mpr rec, ?_⟩, ?_⟩
  · intro e
    rw [embed_eq]
    exact seeds e
  · intro f h
    exact unique f ((recurrence_eq d f).mp h.1) (fun e => by simpa only [embed_eq] using h.2 e)

theorem coefficientFormula (d : Nat) (c : Seed d → ℚ) (p : Point d) :
    reconstruct d c p = ((seedVertices d).map
      (fun e => (basisProduct d e p : ℚ) * c e)).sum :=
  (F09_rational d c).1 p

theorem squareFour (c : Seed 2 → ℚ) :
    ∃! f : Point 2 → ℚ, recurrence 2 f ∧ (∀ e, f (embed 2 e) = c e) :=
  allRationalSeeds 2 c

-- One seed cannot determine a line: two valid extensions both vanish at zero.
example : ∃ f g : Int → Int, Recurs f ∧ Recurs g ∧ f 0 = g 0 ∧ f 1 ≠ g 1 := by
  exact ⟨signed 0 1, signed 0 2, signedRecurs _ _, signedRecurs _ _, rfl, by decide⟩

#print axioms allRationalSeeds
#print axioms coefficientFormula
#print axioms squareFour
end IndependentSeed
