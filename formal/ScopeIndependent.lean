import CoreEvidence
import Signed

namespace IndependentScopeChallenge
open Function

-- State operations taken directly from the specification's integer matrices.
def Q (a : Int × Int) := (a.1 + a.2, a.1)
def Qinv (a : Int × Int) := (a.2, a.1 - a.2)
def R (a : Int × Int) := (a.2, a.1 + a.2)
def Rinv (a : Int × Int) := (a.2 - a.1, a.1)

theorem inverseBoth (x : Int × Int) :
    Qinv (Q x) = x ∧ Q (Qinv x) = x := CoreEvidence.F01 x

-- F02–F05: expand the arithmetic claim; no alias for addRhs or cassini.
theorem recurrence (n : Int) :
    Signed.fib (n + 2) = Signed.fib (n + 1) + Signed.fib n := Signed.F02 n

theorem cassini (n : Int) :
    Signed.fib (n+1) * Signed.fib (n-1) - Signed.fib n * Signed.fib n =
      (if n % 2 = 0 then 1 else -1) := Signed.F04 n

theorem addition (m n : Int) :
    Signed.fib (m+n) =
      Signed.fib m * Signed.fib (n+1) + Signed.fib (m-1) * Signed.fib n :=
  Signed.F05 m n

theorem intAction (m n : Int) (x : Int × Int) :
    Signed.qpow m (Signed.qpow n x) = Signed.qpow (m+n) x :=
  congrFun (Signed.F03 m n) x

theorem testedInverses (m : Int) (x : Int × Int) :
    Signed.qpow m (Signed.qpow (-m) x) = x ∧
    Signed.qpow (-m) (Signed.qpow m x) = x :=
  ⟨congrFun (Signed.qpow_inverses m).1 x, congrFun (Signed.qpow_inverses m).2 x⟩

example (x : Int × Int) : Signed.qpow (-2) x = Qinv (Qinv x) := rfl
example (x : Int × Int) : Signed.qpow 2 x = Q (Q x) := rfl
example : Signed.qpow (-3) (1,0) = (-1,2) := by decide

theorem observations (sensor : α → β) :
    Equivalence (fun (x y : α) => sensor x = sensor y) := CoreEvidence.F07 sensor

theorem matrixOrder : Q ∘ R ≠ R ∘ Q := CoreEvidence.F10_noncommute
example : Q (R (1,0)) = (1,0) := by decide
example : R (Q (1,0)) = (1,2) := by decide

-- Four fixed token operators, arbitrary word length. Tag encoding tests
-- execution order independently; invalid larger vocabulary has no encoding.
inductive Token where | q | qInv | r | rInv
def tag : Token → CoreEvidence.Move
  | .q => .Q | .qInv => .Qi | .r => .R | .rInv => .Ri
def inv : Token → Token
  | .q => .qInv | .qInv => .q | .r => .rInv | .rInv => .r
def act : Token → (Int × Int) → (Int × Int)
  | .q => Q | .qInv => Qinv | .r => R | .rInv => Rinv
def replay (w : List Token) (x : Int × Int) :=
  w.foldl (fun p t => act t p) x
theorem encodeReplay (w : List Token) (x : Int × Int) :
    replay w x = CoreEvidence.runWord (w.map tag) x := by
  induction w generalizing x with
  | nil => rfl
  | cons a w ih => cases a <;> exact ih _
theorem tagInv (w : List Token) :
    (w.map inv).map tag = (w.map tag).map CoreEvidence.inverse := by
  induction w with
  | nil => rfl
  | cons a w ih => cases a <;> simp [inv,tag,CoreEvidence.inverse,ih]
theorem reverseFixture (w : List Token) (x : Int × Int) :
    replay (w.reverse.map inv) (replay w x) = x := by
  simp only [encodeReplay,tagInv,List.map_reverse]
  simpa only [List.map_reverse] using CoreEvidence.F10_reverse (w.map tag) x
example : replay [.q,.r] (1,0) = (1,2) := by decide

-- Deliberately stronger scope must not be established by these results.
example : replay [.q,.r,.qInv,.rInv] (1,0) ≠ (1,0) := by decide
example : ¬ ∀ x y : Int × Int, (x.2 = y.2) → x = y := by
  intro h
  have witness := h (2,3) (9,3) rfl
  have bad := congrArg Prod.fst witness
  omega

#print axioms inverseBoth
#print axioms recurrence
#print axioms intAction
#print axioms testedInverses
#print axioms cassini
#print axioms addition
#print axioms observations
#print axioms matrixOrder
#print axioms reverseFixture
end IndependentScopeChallenge
