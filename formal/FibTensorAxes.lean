import Init
namespace Fibfinity
def replaceAxis {ι : Type} [DecidableEq ι] (x : ι → Bool) (i : ι) (v : Bool) :=
  fun j => if j = i then v else x j

theorem replace_distinct {ι : Type} [DecidableEq ι] (x : ι → Bool) (i j : ι)
    (h : i ≠ j) (v w : Bool) :
    replaceAxis (replaceAxis x i v) j w = replaceAxis (replaceAxis x j w) i v := by
  funext k
  by_cases hi : k = i
  · subst k
    simp [replaceAxis, h]
  · by_cases hj : k = j
    · subst k
      simp [replaceAxis, hi]
    · simp [replaceAxis, hi, hj]

def tensorAxis {ι : Type} [DecidableEq ι] (i : ι) (m : Bool → Bool → Int)
    (x : (ι → Bool) → Int) (c : ι → Bool) : Int :=
  m (c i) false * x (replaceAxis c i false) + m (c i) true * x (replaceAxis c i true)

theorem F06 {ι : Type} [DecidableEq ι] (i j : ι) (h : i ≠ j)
    (a b : Bool → Bool → Int) (x : (ι → Bool) → Int) :
    tensorAxis i a (tensorAxis j b x) = tensorAxis j b (tensorAxis i a x) := by
  funext c
  simp only [tensorAxis, replaceAxis, if_neg h, if_neg (Ne.symm h)]
  simp only [Int.mul_add]
  change
    a (c i) false * (b (c j) false * x (replaceAxis (replaceAxis c i false) j false)) +
    a (c i) false * (b (c j) true * x (replaceAxis (replaceAxis c i false) j true)) +
    (a (c i) true * (b (c j) false * x (replaceAxis (replaceAxis c i true) j false)) +
     a (c i) true * (b (c j) true * x (replaceAxis (replaceAxis c i true) j true))) =
    b (c j) false * (a (c i) false * x (replaceAxis (replaceAxis c j false) i false)) +
    b (c j) false * (a (c i) true * x (replaceAxis (replaceAxis c j false) i true)) +
    (b (c j) true * (a (c i) false * x (replaceAxis (replaceAxis c j true) i false)) +
     b (c j) true * (a (c i) true * x (replaceAxis (replaceAxis c j true) i true)))
  simp only [replace_distinct c i j h]
  ac_rfl
def fibonacciAxis {ι : Type} [DecidableEq ι] (i : ι) (x : (ι → Bool) → Int)
    (e : ι → Bool) : Int :=
  if e i then x (replaceAxis e i false) else
    x (replaceAxis e i false) + x (replaceAxis e i true)

theorem F06_fibonacci {ι : Type} [DecidableEq ι] (i j : ι) (h : i ≠ j)
    (x : (ι → Bool) → Int) : fibonacciAxis i (fibonacciAxis j x) =
    fibonacciAxis j (fibonacciAxis i x) := by
  let Q : Bool → Bool → Int := fun row col => if row && col then 0 else 1
  have eqAxis (k : ι) (z : (ι → Bool) → Int) : fibonacciAxis k z = tensorAxis k Q z := by
    funext e
    cases he : e k <;> simp [Q, fibonacciAxis, tensorAxis, he]
  rw [eqAxis j x,eqAxis i x,eqAxis i _,eqAxis j _]
  exact F06 i j h Q Q x

#print axioms F06
#print axioms F06_fibonacci
end Fibfinity
