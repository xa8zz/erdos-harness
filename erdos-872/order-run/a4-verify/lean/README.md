# Finite-core verifier

This Lake package imports the actual minimax `Erdos872.L` and robust `PartsIDisproof.V`, not copies. The manifest pins `miraleung/formal-conjectures@000affb1` (formal-conjectures#8872), Lean 4.33.1 and Mathlib `0df444a3`. Its upstream `872.lean` is byte-for-byte identical to the sprint's reference.

```sh
lake exe cache get Mathlib
lake build
lake env lean Check.lean
```

`OrderAudit.upper_half_target_sum` proves the rational sum of `2^-(τ(t)−2)` over **any** upper-half target family is at most the official minimax value. The argument counts actual moves. `Nested.select` is the abstract weighted local lemma. `TargetGame.lower` does the actual strategy induction for any initially legal antichain, including arbitrary non-target replies, early exhaustion and the official fuel convention. `DivisorBound` specializes the actual legal blocker count to the proper nontrivial divisors.

Use `lower_of_certificate` for another Prolonger invariant and `upper_of_robust` for any estimate on `V 1 n`. Do not build all of the upstream `FormalConjectures` library; Lake builds just the actual problem and its transitive imports here. Upstream includes unrelated `sorry` declarations. `Check.lean` shows what the named results actually depend upon.
