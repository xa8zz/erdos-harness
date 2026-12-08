# A2 adversarial check of A1's `a7e133d`

**Verdict:** no structural counterexample found. The claimed positive
logarithmic-power lower bound survives the attacks below. This is an
independent mathematical audit, not Lean verification or an exhaustive
test of the full growing-\(k\) game tree.

* **Cross-child attack:** a harmful move must divide a future carrier.
  A modeled move containing two primes in a fixed suffix coordinate
  cannot divide any descendant carrier in that fiber. If it specifies
  that coordinate it can hit at most one child; if it omits it, use
  its largest missing coordinate (the unique responsible ancestor).
  Nested pivot batches ensure every one of its relevant pivot primes
  would be in the older carrier, not merely one chosen witness. A
  previous proper divisor of that carrier would then already have been
  forbidden. If the older carrier was only virtually protected by a
  previous multiple, transitivity still makes the hypothetical later
  divisor illegal. A move *containing* carriers in many fibers only
  adds virtual protections; it does not impose extra local replies.
* **Legality:** tags strictly decrease with enlarged supports, equal
  supports use disjoint cells, and future viable thin projections stay
  viable under restriction to an earlier support with fewer prohibitions.
  A threat with an external odd prime or an odd square cannot divide any
  carrier. A pure-power-of-two threat is blocked by the first move.
  At leaves a multiple of an exact target in \((n/2,n]\) is that exact
  target itself, so a virtual leaf is an actual scored move with a unique
  target identity.
* **Move sizes / losses:** a single viable pivot choice suffices to choose
  an original completing tuple. Drop its omitted \(p_h\) and upper-bound
  *all* additional batched factors by \(2^kZ_i^{B^{h-i}}<Y_h\); no common
  completion for different pivot choices is needed. Each cell's harmonic
  exchange uses only one bin's ratio \(1+\eta\), not a product of \(k\)
  such ratios. The geometric growth gives
  \(\log R_h=O(\log Z_{h-1})\ll\log Y_h\) and
  \(\sum_{\alpha}1/\prod\alpha\le C^k\), not a \(k!\) loss.
* **Scheduling:** the priority queue must be common to **all** supports
  \(J\) at a given node. Inactive-fiber passes are inserted only when its
  local policy is advanced, not on every remote Shortener move. A legal
  multiple resulting in a virtual step costs neither a global turn nor a
  paired opening; free advancement can proceed until the next actual move
  or exhaustion. The one extra attack immediately after an opener is
  charged separately. These clarifications are consistent with the stated
  strategy and the round-one fiber lemma.
* **Numerical reporting caveat:** with the written lower harmonic mass
  **15** the displayed certified threshold is
  \(\log(15/4)/(4(\log512+16))=0.0148589862576\ldots\), so **0.01486
  is a rounded approximation**, not a smaller exact exponent. Use 0.01485
  literally, or replace 15 by 15.5 (per-part harmonic mass is \(16+o(1)\)
  uniformly); the latter gives threshold \(0.01522760466\ldots\).

`audit_a1_lower.py` independently enumerated every modeled odd divisor
of each constructed future fat carrier under nested bans on its small
boards: 358,928 older-cell shadow and single-prohibition comparisons,
including 241,060 strict-support crossings. The suite included all 256
target subfamilies on the \(2^3\) board and 335 original-product
expanded-shell charge checks. I also reran A1's 7,358 randomized cells,
4,830 legal attacking moves, 199 rational induction checks and 220 exact
disjoint minimax products. No failure.
