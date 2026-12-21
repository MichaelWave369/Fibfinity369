import Init
namespace Kernel
universe u v w
variable {V : Type u} {J : Type v} {W : J → Type w}
variable [Sub V] [Zero V] [∀ j, Sub (W j)] [∀ j, Zero (W j)]

/-- Only the additive structure used by the proof; every linear map preserves subtraction. -/
structure Observation (V : Type u) (Y : Type w) [Sub V] [Sub Y] where
  apply : V → Y
  map_sub : ∀ x y, apply (x-y) = apply x - apply y

def CommonKernel (L : (j : J) → Observation V (W j)) (x : V) : Prop :=
  ∀ j, (L j).apply x = 0

def injective (f : α → β) : Prop := ∀ ⦃x y⦄, f x = f y → x = y

omit [Zero V] in
theorem F08_difference
    (L : (j : J) → Observation V (W j))
    (codomain_sub_eq_zero : ∀ j (a b : W j), a-b = 0 ↔ a=b)
    (x y : V) :
    (∀ j, (L j).apply x = (L j).apply y) ↔ CommonKernel L (x-y) := by
  constructor
  · intro h j
    rw [(L j).map_sub, codomain_sub_eq_zero j]
    exact h j
  · intro h j
    have q := h j
    rw [(L j).map_sub, codomain_sub_eq_zero j] at q
    exact q

theorem F08_injective
    (L : (j : J) → Observation V (W j))
    (codomain_sub_eq_zero : ∀ j (a b : W j), a-b = 0 ↔ a=b)
    (source_sub_eq_zero : ∀ (a b : V), a-b = 0 ↔ a=b)
    (source_sub_zero : ∀ a : V, a-0=a) :
    injective (fun (x : V) (j : J) => (L j).apply x) ↔
      (∀ x, CommonKernel L x → x=0) := by
  constructor
  · intro inj x hx
    have h : CommonKernel L (x-0) := by rwa [source_sub_zero]
    exact inj (funext ((F08_difference L codomain_sub_eq_zero x 0).mpr h))
  · intro kernel x y equal
    have h := (F08_difference L codomain_sub_eq_zero x y).mp (fun j => congrFun equal j)
    exact (source_sub_eq_zero x y).mp (kernel _ h)

theorem F08_recovery
    (L : (j : J) → Observation V (W j))
    (codomain_sub_eq_zero : ∀ j (a b : W j), a-b = 0 ↔ a=b)
    (source_sub_eq_zero : ∀ (a b : V), a-b = 0 ↔ a=b)
    (source_sub_zero : ∀ a : V, a-0=a) :
    (∃ recover : (∀ j, W j) → V, ∀ x, recover (fun j => (L j).apply x) = x) ↔
      (∀ x, CommonKernel L x → x=0) := by
  rw [← F08_injective L codomain_sub_eq_zero source_sub_eq_zero source_sub_zero]
  constructor
  · rintro ⟨recover, exactRecover⟩ x y equal
    simpa [exactRecover] using congrArg recover equal
  · intro inj
    classical
    let recover := fun w : (∀ j, W j) =>
      if h : ∃ x : V, (fun j => (L j).apply x) = w then Classical.choose h else 0
    refine Exists.intro recover ?_
    intro x
    unfold recover
    split
    · rename_i h
      exact inj (Classical.choose_spec h)
    · rename_i h
      exact False.elim (h ⟨x,rfl⟩)
#print axioms F08_difference
#print axioms F08_injective
#print axioms F08_recovery
end Kernel
