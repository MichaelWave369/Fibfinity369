import Init
namespace Fibfinity
def up : Int × Int → Int × Int := fun (x,y) => (y,x+y)
def down : Int × Int → Int × Int := fun (x,y) => (y-x,x)
def power (f : Int × Int → Int × Int) : Nat → Int × Int → Int × Int
  | 0, s => s
  | k+1, s => f (power f k s)
def signed (a b : Int) : Int → Int
  | .ofNat k => (power up k (a,b)).1
  | .negSucc k => (power down (k+1) (a,b)).1
def Recurs (f : Int → Int) : Prop :=
  ∀ n : Int, f (n+2) = f (n+1) + f n

theorem signedRecurs (a b : Int) : Recurs (signed a b) := by
  intro n
  cases n with
  | ofNat k =>
    have h1 : (Int.ofNat k)+1 = Int.ofNat (k+1) := by change (k:Int)+1 = ((k+1:Nat):Int); omega
    have h2 : (Int.ofNat k)+2 = Int.ofNat (k+2) := by change (k:Int)+2 = ((k+2:Nat):Int); omega
    rw [h1,h2]
    change (power up (k+2) (a,b)).1 = (power up (k+1) (a,b)).1 + (power up k (a,b)).1
    simp only [power, up]
    omega
  | negSucc k =>
    cases k with
    | zero =>
      have h1 : Int.negSucc 0+1 = Int.ofNat 0 := by decide
      have h2 : Int.negSucc 0+2 = Int.ofNat 1 := by decide
      rw [h1,h2]
      simp [signed,power,up,down] <;> omega
    | succ k =>
      cases k with
      | zero =>
        have h1 : Int.negSucc 1+1 = Int.negSucc 0 := by omega
        have h2 : Int.negSucc 1+2 = Int.ofNat 0 := by decide
        rw [h1,h2]
        simp [signed,power,up,down] <;> omega
      | succ k =>
        have h1 : Int.negSucc (k+2)+1 = Int.negSucc (k+1) := by omega
        have h2 : Int.negSucc (k+2)+2 = Int.negSucc k := by omega
        rw [h1,h2]
        simp only [signed, power, down]
        omega
theorem oneUnique (f g : Int → Int) (hf : Recurs f) (hg : Recurs g)
    (h0 : f 0 = g 0) (h1 : f 1 = g 1) : f = g := by
  have positive (k : Nat) : f k = g k ∧ f ((k:Int)+1)=g ((k:Int)+1) := by
    induction k with
    | zero => exact ⟨h0,h1⟩
    | succ k ih =>
      rw [Int.ofNat_succ]
      constructor
      · exact ih.2
      · have h : (k:Int)+1+1=(k:Int)+2 := by omega
        rw [h,hf,hg,ih.1,ih.2]
  have negative (k : Nat) : f (-(k:Int)) = g (-(k:Int)) ∧
       f (1-(k:Int)) = g (1-(k:Int)) := by
    induction k with
    | zero => exact ⟨h0,h1⟩
    | succ k ih =>
      rw [Int.ofNat_succ]
      have h : 1-((k:Int)+1)=-(k:Int) := by omega
      constructor
      · let t := -((k:Int)+1)
        have i : t+1 = -(k:Int) := by dsimp [t]; omega
        have j : t+2 = 1-(k:Int) := by dsimp [t]; omega
        have pf := hf t
        have pg := hg t
        rw [i,j,ih.1,ih.2] at pf
        rw [i,j] at pg
        change f t = g t
        omega
      · rw [h];exact ih.1
  funext z
  cases z with
  | ofNat k => exact (positive k).1
  | negSucc k =>
    rw [Int.negSucc_eq]
    rw [← Int.ofNat_succ]
    exact (negative (k+1)).1

def Tensor (A : Type) : Nat → Type
  | 0 => Unit
  | d+1 => A × Tensor A d

def AxisRec : (d : Nat) → (Tensor Int d → Int) → Prop
  | 0, _ => True
  | d+1, f => (∀ t : Tensor Int d, Recurs (fun n => f (n,t))) ∧
              (∀ n : Int, AxisRec d (fun t => f (n,t)))

theorem axisLinear (d : Nat) (f g : Tensor Int d → Int) (a b : Int)
    (hf : AxisRec d f) (hg : AxisRec d g) :
    AxisRec d (fun t => a*f t+b*g t) := by
  induction d with
  | zero => exact True.intro
  | succ d ih =>
    change (∀ t : Tensor Int d, Recurs (fun n => a*f (n,t)+b*g (n,t))) ∧
      (∀ n : Int, AxisRec d (fun t => a*f (n,t)+b*g (n,t)))
    constructor
    · intro t n
      simp only
      have ff : f (n+2,t) = f (n+1,t)+f (n,t) := hf.1 t n
      have gg : g (n+2,t) = g (n+1,t)+g (n,t) := hg.1 t n
      rw [ff,gg]
      simp only [Int.mul_add]
      ac_rfl
    · intro n
      exact ih (fun t => f (n,t)) (fun t => g (n,t)) (hf.2 n) (hg.2 n)

def B0 := signed 1 0
def B1 := signed 0 1

theorem basisShift : B0 = fun n => B1 (n-1) := by
  apply oneUnique
  · exact signedRecurs 1 0
  · intro n
    simp only
    have h := signedRecurs 0 1 (n-1)
    have i : n+2-1=(n-1)+2 := by omega
    have j : n+1-1=(n-1)+1 := by omega
    rw [i,j]
    exact h
  · rfl
  · rfl

def seedPoint : (d : Nat) → Tensor Bool d → Tensor Int d
  | 0, _ => ()
  | d+1, (b,t) => (if b then 1 else 0, seedPoint d t)

def interpolate : (d : Nat) → (Tensor Bool d → Int) → Tensor Int d → Int
  | 0, c, _ => c ()
  | d+1, c, (n,t) => B0 n * interpolate d (fun e => c (false,e)) t +
                       B1 n * interpolate d (fun e => c (true,e)) t

theorem seedInterpolation (d : Nat) (c : Tensor Bool d → Int) :
    ∀ e : Tensor Bool d, interpolate d c (seedPoint d e) = c e := by
  induction d with
  | zero => intro e;cases e;rfl
  | succ d ih =>
    intro e
    obtain ⟨b,t⟩ := e
    cases b <;> simp [seedPoint, interpolate, B0, B1, signed, power, up, ih]

theorem allAxisRecurrence (d : Nat) (c : Tensor Bool d → Int) :
    AxisRec d (interpolate d c) := by
  induction d with
  | zero => exact True.intro
  | succ d ih =>
    constructor
    · intro t n
      simp only [interpolate]
      change B0 (n+2) * _ + B1 (n+2) * _ = (B0 (n+1) * _ + B1 (n+1) * _) + (B0 n * _ + B1 n * _)
      have r0 : Recurs B0 := signedRecurs 1 0
      have r1 : Recurs B1 := signedRecurs 0 1
      rw [r0 n,r1 n]
      simp only [Int.add_mul]
      ac_rfl
    · intro n
      exact axisLinear d _ _ (B0 n) (B1 n) (ih _) (ih _)

theorem seedUnique (d : Nat) (f g : Tensor Int d → Int)
    (hf : AxisRec d f) (hg : AxisRec d g)
    (seeds : ∀ e, f (seedPoint d e) = g (seedPoint d e)) : f = g := by
  induction d with
  | zero =>
    funext t
    cases t
    exact seeds ()
  | succ d ih =>
    have hs0 : (fun t : Tensor Int d => f (0,t)) = (fun t : Tensor Int d => g (0,t)) :=
      ih _ _ (hf.2 0) (hg.2 0) (fun e => seeds (false,e))
    have hs1 : (fun t : Tensor Int d => f (1,t)) = (fun t : Tensor Int d => g (1,t)) :=
      ih _ _ (hf.2 1) (hg.2 1) (fun e => seeds (true,e))
    funext c
    obtain ⟨n,t⟩ := c
    exact congrFun (oneUnique _ _ (hf.1 t) (hg.1 t) (congrFun hs0 t) (congrFun hs1 t)) n

theorem F09 (d : Nat) (c : Tensor Bool d → Int) :
    AxisRec d (interpolate d c) ∧
    (∀ e, interpolate d c (seedPoint d e) = c e) ∧
    ∀ f : Tensor Int d → Int, AxisRec d f →
      (∀ e, f (seedPoint d e) = c e) → f = interpolate d c := by
  exact ⟨allAxisRecurrence d c,seedInterpolation d c,
    fun f hf h => seedUnique d f (interpolate d c) hf (allAxisRecurrence d c)
      (fun e => (h e).trans (seedInterpolation d c e).symm)⟩

theorem F09_two (c : Tensor Bool 2 → Int) :
    AxisRec 2 (interpolate 2 c) ∧
    (∀ e, interpolate 2 c (seedPoint 2 e) = c e) ∧
    ∀ f : Tensor Int 2 → Int, AxisRec 2 f →
      (∀ e, f (seedPoint 2 e) = c e) → f = interpolate 2 c := F09 2 c

theorem inverseRepresentation (d : Nat) (f : Tensor Int d → Int) (hf : AxisRec d f) :
  interpolate d (fun e => f (seedPoint d e)) = f :=
  ((F09 d (fun e => f (seedPoint d e))).2.2 f hf (fun _ => rfl)).symm

def seedVertices : (d : Nat) → List (Tensor Bool d)
  | 0 => [()]
  | d+1 => (seedVertices d).map (false, ·) ++ (seedVertices d).map (true, ·)

def basisProduct : (d : Nat) → Tensor Bool d → Tensor Int d → Int
  | 0, _, _ => 1
  | d+1, (b,e), (n,t) => (if b then B1 n else B0 n) * basisProduct d e t

theorem cubeSize (d : Nat) : (seedVertices d).length = 2^d := by
  induction d with
  | zero => rfl
  | succ d ih =>
    simp only [seedVertices,List.length_append,List.length_map,ih,Nat.pow_succ]
    omega

theorem cubeExhausts (d : Nat) (e : Tensor Bool d) : e ∈ seedVertices d := by
  induction d with
  | zero => cases e; simp [seedVertices]
  | succ d ih =>
    obtain ⟨b,e⟩ := e
    cases b with
    | false =>
      apply List.mem_append_left
      exact List.mem_map_of_mem (f := (false, ·)) (ih e)
    | true =>
      apply List.mem_append_right
      exact List.mem_map_of_mem (f := (true, ·)) (ih e)

private theorem intSumAppend (l r : List Int) : (l++r).sum = l.sum+r.sum := by
  induction l with
  | nil => simp
  | cons x xs ih => simp [ih, Int.add_assoc]

private theorem sumFactor {α : Type} (l : List α) (f : α → Int) (a : Int) :
    (l.map (fun y => a*f y)).sum = a*(l.map f).sum := by
  induction l with
  | nil => simp
  | cons _ _ ih => simp [ih,Int.mul_add]

/-- The executable recursive basis is exactly the finite Boolean-cube sum. -/
theorem interpolationFormula (d : Nat) (c : Tensor Bool d → Int) (x : Tensor Int d) :
    interpolate d c x = ((seedVertices d).map (fun e => c e * basisProduct d e x)).sum := by
  induction d with
  | zero => cases x; simp [interpolate,seedVertices,basisProduct]
  | succ d ih =>
    obtain ⟨n,t⟩ := x
    simp only [interpolate, ih, seedVertices, List.map_append, intSumAppend, List.map_map]
    congr 1
    · rw [← sumFactor]
      congr 1
      congr 1
      funext e
      simp [Function.comp_def,basisProduct]
      ac_rfl
    · rw [← sumFactor]
      congr 1
      congr 1
      funext e
      simp [Function.comp_def,basisProduct]
      ac_rfl

#print axioms interpolationFormula

#print axioms basisShift
#print axioms F09
#print axioms F09_two
#print axioms inverseRepresentation

def fromIndex (A : Type) : (d : Nat) → (Fin d → A) → Tensor A d
  | 0, _ => ()
  | d+1, f => (f 0, fromIndex A d (fun i => f i.succ))

def toIndex (A : Type) : (d : Nat) → Tensor A d → Fin d → A
  | 0, _, i => Fin.elim0 i
  | d+1, (a,t), i => Fin.cases a (toIndex A d t) i

theorem indexRightInverse (A : Type) (d : Nat) (f : Fin d → A) :
    toIndex A d (fromIndex A d f) = f := by
  induction d with
  | zero => funext i;exact Fin.elim0 i
  | succ d ih =>
    funext i
    refine Fin.cases ?_ (fun j => ?_) i
    · simp [fromIndex,toIndex]
    · simp only [fromIndex,toIndex,Fin.cases_succ]
      exact congrFun (ih (fun k => f k.succ)) j

theorem indexLeftInverse (A : Type) (d : Nat) (t : Tensor A d) :
    fromIndex A d (toIndex A d t) = t := by
  induction d with
  | zero => cases t; rfl
  | succ d ih =>
    obtain ⟨a,t⟩ := t
    simp [fromIndex,toIndex,ih]

theorem enumerateOnce (d : Nat) : (seedVertices d).Nodup := by
  induction d with
  | zero => simp [seedVertices]
  | succ d ih =>
    simp only [seedVertices,List.Nodup,List.pairwise_append,List.pairwise_map]
    exact ⟨ih.imp (fun h hn => h (congrArg Prod.snd hn)),
      ih.imp (fun h hn => h (congrArg Prod.snd hn)),
      fun _ hx _ hy e => by
        obtain ⟨_,_,rfl⟩ := List.mem_map.mp hx
        obtain ⟨_,_,rfl⟩ := List.mem_map.mp hy
        cases (congrArg Prod.fst e : false = true)⟩


namespace Rationalizable

class ModuleLaws (A : Type) [Add A] [Zero A] where
  scale : Int → A → A
  addAssociates : ∀ x y z : A, (x+y)+z=x+(y+z)
  addCommutes : ∀ x y : A, x+y=y+x
  leftCancel : ∀ x y z : A, x+y=x+z → y=z
  rightZero : ∀ x : A, x+0=x
  zeroScalar : ∀ x : A, scale 0 x=0
  oneScalar : ∀ x : A, scale 1 x=x
  zeroValue : ∀ n : Int, scale n 0=0
  addScalars : ∀ n m : Int, ∀ x : A, scale (n+m) x=scale n x+scale m x
  addValues : ∀ n : Int, ∀ x y : A, scale n (x+y)=scale n x+scale n y
  mulScalars : ∀ n m : Int, ∀ x : A, scale (n*m) x=scale n (scale m x)

variable {A : Type} [Add A] [Zero A] [ModuleLaws A]
local infixr:73 " •ₘ " => ModuleLaws.scale
local instance : Std.Associative (fun x y : A => x+y) := ⟨ModuleLaws.addAssociates⟩
local instance : Std.Commutative (fun x y : A => x+y) := ⟨ModuleLaws.addCommutes⟩
private theorem zeroLeft (x : A) : 0+x=x := (ModuleLaws.addCommutes 0 x).trans (ModuleLaws.rightZero x)

def OneRec (f : Int → A) := ∀ n : Int, f (n+2) = f (n+1)+f n

theorem lineUnique (f g : Int → A) (hf : OneRec f) (hg : OneRec g)
    (h0 : f 0 = g 0) (h1 : f 1 = g 1) : f = g := by
  have positive (k : Nat) : f k = g k ∧ f ((k:Int)+1)=g ((k:Int)+1) := by
    induction k with
    | zero => exact ⟨h0,h1⟩
    | succ k ih =>
      rw [Int.ofNat_succ]
      constructor
      · exact ih.2
      · have h : (k:Int)+1+1=(k:Int)+2 := by omega
        rw [h,hf,hg,ih.1,ih.2]
  have negative (k : Nat) : f (-(k:Int)) = g (-(k:Int)) ∧
       f (1-(k:Int)) = g (1-(k:Int)) := by
    induction k with
    | zero => exact ⟨h0,h1⟩
    | succ k ih =>
      rw [Int.ofNat_succ]
      have h : 1-((k:Int)+1)=-(k:Int) := by omega
      constructor
      · let t := -((k:Int)+1)
        have i : t+1 = -(k:Int) := by dsimp [t]; omega
        have j : t+2 = 1-(k:Int) := by dsimp [t]; omega
        have pf := hf t
        have pg := hg t
        rw [i,j,ih.1,ih.2] at pf
        rw [i,j] at pg
        exact ModuleLaws.leftCancel _ _ _ (pf.symm.trans pg)
      · rw [h];exact ih.1
  funext z
  cases z with
  | ofNat k => exact (positive k).1
  | negSucc k =>
    rw [Int.negSucc_eq,← Int.ofNat_succ]
    exact (negative (k+1)).1

def EveryAxis : (d : Nat) → (Tensor Int d → A) → Prop
  | 0, _ => True
  | d+1, f => (∀ t : Tensor Int d, OneRec (fun n => f (n,t))) ∧
              (∀ n : Int, EveryAxis d (fun t => f (n,t)))

theorem linearAxes (d : Nat) (f g : Tensor Int d → A) (a b : Int)
    (hf : EveryAxis d f) (hg : EveryAxis d g) :
    EveryAxis d (fun t => a •ₘ f t + b •ₘ g t) := by
  induction d with
  | zero => exact True.intro
  | succ d ih =>
    constructor
    · intro t n
      simp only
      have ff : f (n+2,t) = f (n+1,t)+f (n,t) := hf.1 t n
      have gg : g (n+2,t) = g (n+1,t)+g (n,t) := hg.1 t n
      rw [ff,gg]
      simp only [ModuleLaws.addValues]
      ac_rfl
    · intro n
      exact ih (fun t => f (n,t)) (fun t => g (n,t)) (hf.2 n) (hg.2 n)

def reconstruct : (d : Nat) → (Tensor Bool d → A) → Tensor Int d → A
  | 0, c, _ => c ()
  | d+1, c, (n,t) => B0 n •ₘ reconstruct d (fun e => c (false,e)) t +
                       B1 n •ₘ reconstruct d (fun e => c (true,e)) t

private theorem seed0 : B0 0 = 1 := rfl
private theorem seed1 : B0 1 = 0 := rfl
private theorem seed2 : B1 0 = 0 := rfl
private theorem seed3 : B1 1 = 1 := rfl

theorem exactSeeds (d : Nat) (c : Tensor Bool d → A) :
    ∀ e : Tensor Bool d, reconstruct d c (seedPoint d e) = c e := by
  induction d with
  | zero => intro e;cases e;rfl
  | succ d ih =>
    intro e
    obtain ⟨b,t⟩ := e
    cases b <;> simp [seedPoint, reconstruct, seed0, seed1, seed2, seed3,
          ModuleLaws.zeroScalar, ModuleLaws.oneScalar, ModuleLaws.rightZero, zeroLeft, ih]

theorem everyAxisRec (d : Nat) (c : Tensor Bool d → A) :
    EveryAxis d (reconstruct d c) := by
  induction d with
  | zero => exact True.intro
  | succ d ih =>
    constructor
    · intro t n
      simp only [reconstruct]
      change B0 (n+2) •ₘ _ + B1 (n+2) •ₘ _ = (B0 (n+1) •ₘ _ + B1 (n+1) •ₘ _) + (B0 n •ₘ _ + B1 n •ₘ _)
      have r0 : Recurs B0 := signedRecurs 1 0
      have r1 : Recurs B1 := signedRecurs 0 1
      rw [r0 n,r1 n]
      simp only [ModuleLaws.addScalars]
      ac_rfl
    · intro n
      exact linearAxes d _ _ (B0 n) (B1 n) (ih _) (ih _)

theorem uniqueFromSeeds (d : Nat) (f g : Tensor Int d → A)
    (hf : EveryAxis d f) (hg : EveryAxis d g)
    (seeds : ∀ e, f (seedPoint d e) = g (seedPoint d e)) : f = g := by
  induction d with
  | zero => funext t;cases t;exact seeds ()
  | succ d ih =>
    have hs0 : (fun t : Tensor Int d => f (0,t)) = (fun t : Tensor Int d => g (0,t)) :=
      ih _ _ (hf.2 0) (hg.2 0) (fun e => seeds (false,e))
    have hs1 : (fun t : Tensor Int d => f (1,t)) = (fun t : Tensor Int d => g (1,t)) :=
      ih _ _ (hf.2 1) (hg.2 1) (fun e => seeds (true,e))
    funext c
    obtain ⟨n,t⟩ := c
    exact congrFun (lineUnique _ _ (hf.1 t) (hg.1 t) (congrFun hs0 t) (congrFun hs1 t)) n

theorem genericF09 (d : Nat) (c : Tensor Bool d → A) :
    EveryAxis d (reconstruct d c) ∧
    (∀ e, reconstruct d c (seedPoint d e) = c e) ∧
    ∀ f : Tensor Int d → A, EveryAxis d f →
      (∀ e, f (seedPoint d e) = c e) → f = reconstruct d c := by
  exact ⟨everyAxisRec d c,exactSeeds d c,
    fun f hf h => uniqueFromSeeds d f (reconstruct d c) hf (everyAxisRec d c)
      (fun e => (h e).trans (exactSeeds d c e).symm)⟩

private theorem moduleSumAppend (l r : List A) : (l++r).sum = l.sum+r.sum := by
  induction l with
  | nil => simp [zeroLeft]
  | cons x xs ih => simp [ih, ModuleLaws.addAssociates]

private theorem moduleSumFactor {α : Type} (l : List α) (f : α → A) (a : Int) :
    (l.map (fun y => a •ₘ f y)).sum = a •ₘ (l.map f).sum := by
  induction l with
  | nil => simp [ModuleLaws.zeroValue]
  | cons _ _ ih => simp [ih,ModuleLaws.addValues]

theorem moduleFormula (d : Nat) (c : Tensor Bool d → A) (x : Tensor Int d) :
    reconstruct d c x = ((seedVertices d).map (fun e => basisProduct d e x •ₘ c e)).sum := by
  induction d with
  | zero => cases x; simp [reconstruct,seedVertices,basisProduct,ModuleLaws.oneScalar,ModuleLaws.rightZero]
  | succ d ih =>
    obtain ⟨n,t⟩ := x
    simp only [reconstruct, ih, seedVertices, List.map_append, moduleSumAppend, List.map_map]
    congr 1
    · rw [← moduleSumFactor]
      congr 1
      congr 1
      funext e
      simp [Function.comp_def,basisProduct,ModuleLaws.mulScalars]
    · rw [← moduleSumFactor]
      congr 1
      congr 1
      funext e
      simp [Function.comp_def,basisProduct,ModuleLaws.mulScalars]

#print axioms genericF09
#print axioms moduleFormula

/-- Replace the selected coordinate in the nested finite product. -/
def setCoord (A : Type) : (d : Nat) → Tensor A d → Fin d → A → Tensor A d
  | 0, _, i, _ => Fin.elim0 i
  | d+1, (a,t), i, v => Fin.cases (v,t) (fun j => (a,setCoord A d t j v)) i

theorem setCoordMatches (T : Type) (d : Nat) (t : Tensor T d) (i j : Fin d) (v : T) :
    toIndex T d (setCoord T d t i v) j = if j=i then v else toIndex T d t j := by
  induction d with
  | zero => exact Fin.elim0 i
  | succ d ih =>
    obtain ⟨a,t⟩ := t
    refine Fin.cases ?_ (fun k => ?_) i
    · refine Fin.cases ?_ (fun l => ?_) j
      · simp [setCoord,toIndex]
      · simp [setCoord,toIndex,Fin.succ_ne_zero]
    · refine Fin.cases ?_ (fun l => ?_) j
      · simp [setCoord,toIndex,Ne.symm (Fin.succ_ne_zero k)]
      · simp [setCoord,toIndex,ih]

omit [Zero A] [ModuleLaws A] in
theorem eachAxisEquiv (d : Nat) (f : Tensor Int d → A) :
    EveryAxis d f ↔ ∀ t (i : Fin d), OneRec (fun n => f (setCoord Int d t i n)) := by
  induction d with
  | zero =>
    constructor
    · intro _ _ i;exact Fin.elim0 i
    · intro _;exact True.intro
  | succ d ih =>
    constructor
    · intro h t i
      obtain ⟨a,t⟩ := t
      refine Fin.cases ?_ (fun k => ?_) i
      · simpa [setCoord] using h.1 t
      · simpa [setCoord] using (ih _).mp (h.2 a) t k
    · intro h
      constructor
      · intro t
        simpa [setCoord] using h (0,t) 0
      · intro a
        apply (ih _).mpr
        intro t i
        simpa [setCoord] using h (a,t) i.succ

#print axioms eachAxisEquiv

end Rationalizable

end Fibfinity
