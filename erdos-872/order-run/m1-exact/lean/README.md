# Finite stopped joint-shadow bound

`StoppedJointShadow.lean` formalizes the finite compensated greedy
step and its stopped consequence from [`2469097`](../round-07-joint-shadow.md).
The eight public theorems prove the exact P-then-S edge update,
weighted codegree bound, exponential price update, scalar inequality
\(\exp(z-z^2)\le1+z\) for \(z\ge-1/2\), monotonicity with arbitrary
test deletions, and the individual loss bound for any surviving
test at any finite stop. The choice of greedy vertex, physical
packet routing/codegree census, asymptotic parameters, and the
unrestricted pressure theorem are not claimed as formalized.

Verified in a fresh sandbox with Lean `v4.28.0`, mathlib
`8f9d9cff6bd728b17a24e163c9402775d9e6a365`:

```sh
lake env lean -DwarningAsError=true -o /tmp/StoppedJointShadow.olean StoppedJointShadow.lean
```

Each public theorem's `#print axioms` gives only `propext`,
`Classical.choice`, and `Quot.sound`. No `sorry` or custom axiom.
Source SHA-256:
`5b6e89bcf3e04f84b5c773f5a7f8ea376207b9345b7a5896592d30900bf13a49`.

## Additive saved-gross and signed-splice checks

`SavedGross.lean` formalizes five more finite results:
`signed_splice`, `small_stake_defect`, `weighted_cube_loss`,
`incident_cover` and `kept_gross`. The last one proves the
weighted union/degree lower bound for the remaining genuine
edges without dividing by a potentially empty survivor set.
The positive-probe hypothesis and the physical first-failure
router are assumptions of the application, not Lean theorems.
The signed-splice result preserves clearance even if the earlier
window is followed by an adversarial signed remainder.

The same pinned Mathlib/Lean versions in a fresh sandbox verified
`lake env lean -DwarningAsError=true -o /tmp/SavedGross.olean SavedGross.lean`.
`#print axioms` on all five returned only `propext`, `Classical.choice`,
`Quot.sound`. Source SHA-256:
`76aa3842921858edea148c0fe4895aac2ba30f92d937737b9010fee7144b1b08`.
