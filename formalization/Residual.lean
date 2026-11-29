import Std

namespace Compression

/-- Disjoint residual witnesses identify at most one packed center. -/
theorem identify_residual {V : Type} (packed : V → Prop)
    (residual : V → V → Prop)
    (disjoint : ∀ v w, packed v → packed w → v ≠ w →
      ∀ m, residual v m → ¬ residual w m)
    {v w m : V} (pv : packed v) (pw : packed w)
    (hv : residual v m) (hw : residual w m) : v = w := by
  exact Classical.byContradiction (fun h => disjoint v w pv pw h m hv hw)

/-- A terminal predecessor costs one sample only while a slot is free. -/
theorem label_budget (positives grows negatives terminal cap : Nat)
    (distinct_bound : negatives ≤ grows + terminal)
    (final_capacity : positives + grows + terminal ≤ cap) :
    positives + negatives ≤ cap := by omega

#print axioms identify_residual
#print axioms label_budget
end Compression
