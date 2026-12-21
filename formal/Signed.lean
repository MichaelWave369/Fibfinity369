import Init
namespace Signed
def pos : Nat → Int
  | 0 => 0
  | 1 => 1
  | n+2 => pos (n+1) + pos n
def neg : Nat → Int
  | 0 => 1
  | 1 => -1
  | n+2 => neg n - neg (n+1)
def fib : Int → Int
  | .ofNat n => pos n
  | .negSucc n => neg n
theorem F02 (n : Int) : fib (n+2) = fib (n+1) + fib n := by
  cases n with
  | ofNat k =>
    change pos (k+2) = pos (k+1) + pos k
    rw [pos]
  | negSucc k =>
    cases k with
    | zero => decide
    | succ k =>
      cases k with
      | zero => decide
      | succ k =>
        have a : (Int.negSucc (k+2))+2 = .negSucc k := by omega
        have b : (Int.negSucc (k+2))+1 = .negSucc (k+1) := by omega
        rw [a,b]
        change neg k = neg (k+1) + neg (k+2)
        rw [neg]
        omega

theorem int_walk (P : Int → Prop) (zero : P 0)
    (up : ∀ n, P n → P (n+1)) (down : ∀ n, P n → P (n-1)) :
    ∀ n, P n := by
  intro n
  cases n with
  | ofNat a =>
    induction a with
    | zero => exact zero
    | succ k h => exact up (.ofNat k) h
  | negSucc a =>
    induction a with
    | zero => exact down 0 zero
    | succ k h =>
      have e : (Int.negSucc k)-1 = Int.negSucc (k+1) := by omega
      rw [← e]
      exact down _ h

def sign (n : Int) : Int := if n % 2 = 0 then 1 else -1

theorem sign_turn (n : Int) : sign (n+1) = -sign n := by
  unfold sign
  split <;> split <;> omega

def cassini (n : Int) := fib (n+1) * fib (n-1) - fib n * fib n

theorem cassini_turn (n : Int) : cassini (n+1) = -cassini n := by
  have h := F02 (n-1)
  have h' := F02 n
  have e : n-1+2 = n+1 := by omega
  have e' : n-1+1 = n := by omega
  rw [e,e'] at h
  unfold cassini
  have e'' : n+1-1 = n := by omega
  rw [e'']
  rw [show n+1+1=n+2 by omega, h', h]
  simp only [Int.mul_add, Int.add_mul, Int.mul_comm]
  omega

theorem F04 (n : Int) : cassini n = sign n := by
  apply int_walk (fun k => cassini k = sign k) (by decide) _ _ n
  · intro k h
    rw [cassini_turn, sign_turn, h]
  · intro k h
    have hc := cassini_turn (k-1)
    have hs := sign_turn (k-1)
    have e : k-1+1 = k := by omega
    rw [e] at hc hs
    omega

def addRhs (m n : Int) := fib m * fib (n+1) + fib (m-1) * fib n

theorem addRhs_step (m n : Int) : addRhs m (n+2) = addRhs m (n+1) + addRhs m n := by
  unfold addRhs
  rw [show n+2+1=n+1+2 by omega, F02 (n+1), F02 n]
  simp only [Int.mul_add, Int.add_mul, Int.mul_comm]
  omega

theorem F05 (m n : Int) : fib (m+n) = addRhs m n := by
  let P := fun k : Int => fib (m+k) = addRhs m k ∧ fib (m+(k+1)) = addRhs m (k+1)
  have base : P 0 := by
    constructor
    · simp [addRhs, fib, pos]
    · have h := F02 (m-1)
      rw [show m-1+2 = m+1 by omega, show m-1+1=m by omega] at h
      simpa [addRhs, fib, pos] using h
  have up : ∀ k, P k → P (k+1) := by
    intro k ⟨a,b⟩
    refine ⟨b, ?_⟩
    rw [show k+1+1=k+2 by omega, show m+(k+2)=m+k+2 by omega, F02, addRhs_step]
    rw [show m+k+1=m+(k+1) by omega, a, b]
  have down : ∀ k, P k → P (k-1) := by
    intro k ⟨a,b⟩
    have hk := F02 (m+(k-1))
    have hr := addRhs_step m (k-1)
    have e : k-1+1=k := by omega
    have e' : k-1+2=k+1 := by omega
    rw [show m+(k-1)+2=m+(k+1) by omega, show m+(k-1)+1=m+k by omega] at hk
    rw [e,e'] at hr
    constructor
    · omega
    · rw [e]
      exact a
  exact (int_walk P base up down n).1

abbrev Pair := Int × Int
def q (p : Pair) : Pair := (p.1+p.2, p.1)
def qi (p : Pair) : Pair := (p.2,p.1-p.2)
theorem cancel_left (x : Pair) : q (qi x) = x := by
  rcases x with ⟨a,b⟩
  apply Prod.ext <;> simp [q,qi] <;> omega
theorem cancel_right (x : Pair) : qi (q x) = x := by
  rcases x with ⟨a,b⟩
  apply Prod.ext <;> simp [q,qi] <;> omega
def iterate (f : Pair → Pair) : Nat → Pair → Pair
  | 0, x => x
  | k+1, x => f (iterate f k x)
def qpow : Int → Pair → Pair
  | .ofNat k => iterate q k
  | .negSucc k => iterate qi (k+1)
theorem qpow_succ (n : Int) (x : Pair) : qpow (n+1) x = q (qpow n x) := by
  cases n with
  | ofNat k => rfl
  | negSucc k =>
    cases k with
    | zero => exact (cancel_left x).symm
    | succ h =>
      rw [show (Int.negSucc (h+1))+1 = Int.negSucc h by omega]
      exact (cancel_left (iterate qi (h+1) x)).symm
theorem qpow_pred (n : Int) (x : Pair) : qpow (n-1) x = qi (qpow n x) := by
  have w := qpow_succ (n-1) x
  rw [show n-1+1=n by omega] at w
  rw [w, cancel_right]
theorem F03 (m n : Int) : qpow m ∘ qpow n = qpow (m+n) := by
  funext x
  change qpow m (qpow n x) = qpow (m+n) x
  apply int_walk (fun k => qpow k (qpow n x) = qpow (k+n) x) _ _ _ m
  · simp [qpow, iterate]
  · intro k h
    rw [show k+1+n=k+n+1 by omega, qpow_succ, qpow_succ, h]
  · intro k h
    rw [show k-1+n=k+n-1 by omega, qpow_pred, qpow_pred, h]
theorem qpow_inverses (m : Int) :
    qpow m ∘ qpow (-m) = id ∧ qpow (-m) ∘ qpow m = id := by
  rw [F03, F03, show m + -m = 0 by omega, show -m + m = 0 by omega]
  exact ⟨rfl,rfl⟩
theorem qpow_fibonacci_state (m : Int) :
    qpow m (1,0) = (fib (m+1),fib m) := by
  apply int_walk (fun k => qpow k (1,0) = (fib (k+1),fib k)) rfl _ _ m
  · intro k h
    rw [qpow_succ,h]
    change (fib (k+1)+fib k,fib (k+1)) = (fib (k+1+1),fib (k+1))
    rw [show k+1+1=k+2 by omega, F02]
  · intro k h
    rw [qpow_pred,h,show k-1+1=k by omega]
    change (fib k,fib (k+1)-fib k) = (fib k,fib (k-1))
    have a := F02 (k-1)
    rw [show k-1+2=k+1 by omega,show k-1+1=k by omega] at a
    apply Prod.ext
    · rfl
    · simp only
      omega
#print axioms qpow_fibonacci_state
#print axioms qpow_inverses
#print axioms F03
#print axioms F02
#print axioms F04
#print axioms F05
end Signed
