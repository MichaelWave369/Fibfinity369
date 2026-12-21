import ScopeIndependent
import ScopeExtended
import MathlibKernel

namespace FibInfinityProofs
theorem signedBasisOne (n : Int) : Fibfinity.B1 n = Signed.fib n := by
  have h : Fibfinity.B1 = Signed.fib :=
    Fibfinity.oneUnique _ _ (Fibfinity.signedRecurs 0 1) Signed.F02 rfl rfl
  exact congrFun h n

theorem signedBasisZero (n : Int) : Fibfinity.B0 n = Signed.fib (n-1) := by
  rw [Fibfinity.basisShift]
  exact signedBasisOne _
#print axioms signedBasisOne
#print axioms signedBasisZero
end FibInfinityProofs
