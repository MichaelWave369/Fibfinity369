import Init
namespace CoreEvidence
abbrev Pair := Int × Int
def q (p : Pair) : Pair := (p.1 + p.2, p.1)
def qi (p : Pair) : Pair := (p.2, p.1 - p.2)
theorem F01 (p : Pair) : qi (q p) = p ∧ q (qi p) = p := by
  rcases p with ⟨a,b⟩
  apply And.intro <;> apply Prod.ext <;> simp [q,qi] <;> omega
def obsEq (observe : α → β) (x y : α) : Prop := observe x = observe y
theorem F07 (observe : α → β) : Equivalence (obsEq observe) :=
  ⟨fun _ => rfl, fun h => Eq.symm h, fun h g => Eq.trans h g⟩
def r (p : Pair) : Pair := (p.2, p.1 + p.2)
def ri (p : Pair) : Pair := (p.2-p.1, p.1)
theorem F10_noncommute : q ∘ r ≠ r ∘ q := by
  intro h
  have he := congrFun h ((1,0) : Pair)
  have hs := congrArg Prod.snd he
  change (0 : Int) = 2 at hs
  omega
inductive Move where | Q | Qi | R | Ri
def applyMove : Move → Pair → Pair
  | .Q => q | .Qi => qi | .R => r | .Ri => ri
def inverse : Move → Move
  | .Q => .Qi | .Qi => .Q | .R => .Ri | .Ri => .R
theorem inverse_move (a : Move) (x : Pair) : applyMove (inverse a) (applyMove a x) = x := by
  rcases x with ⟨i,j⟩
  cases a <;> apply Prod.ext <;> simp [applyMove,inverse,q,qi,r,ri] <;> omega
def runWord : List Move → Pair → Pair
  | [], x => x
  | a::s, x => runWord s (applyMove a x)
theorem run_append (w v : List Move) (x : Pair) :
    runWord (w++v) x = runWord v (runWord w x) := by
  induction w generalizing x with
  | nil => rfl
  | cons a s ih => simpa [runWord] using ih (applyMove a x)
theorem F10_reverse (w : List Move) (x : Pair) :
    runWord (w.reverse.map inverse) (runWord w x) = x := by
  induction w generalizing x with
  | nil => rfl
  | cons a s ih =>
      rw [List.reverse_cons, List.map_append, run_append]
      change applyMove (inverse a) (runWord (s.reverse.map inverse) (runWord s (applyMove a x))) = x
      rw [ih]
      exact inverse_move a x
#print axioms F10_noncommute
#print axioms F10_reverse
#print axioms F01
#print axioms F07
end CoreEvidence
