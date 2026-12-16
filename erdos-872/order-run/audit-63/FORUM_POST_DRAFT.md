A December update on #872: we have quantitative bounds for both starters in the original divisibility game. The exact order remains open.

Lean 4.33.1 checks, end to end, an upper bound $L_i(n)=O(n/(1+\log n)^{1/5000})$ and a lower bound that eventually beats every fixed multiple of $n(\log\log n)^k/\log n$, for each fixed $k$ and either starter $i$. These proofs use the unchanged public game definition and no problem-specific axioms.

Separately, mathematical proofs with independently replayed numerical certificates place the liminf and limsup of $\log(n/L_i(n))/\log\log n$ in $[0.60008759,0.601696]$. The lower endpoint uses a repaired terminal-padding argument. The two starters have the same liminf and the same limsup, and the common limsup is strictly below the unrestricted ideal clone-pressure crossing, by a positive gap we have not quantified. Neither convergence nor the exact exponent is known. Lean checks finite parts of this argument, not the full analytic transfers.

The two exact minimax sequences through $n=200$ are in <a href="https://github.com/teorth/erdosproblems/issues/708#issuecomment-7733739289">the issue #708 comment</a>. See <a href="https://github.com/xa8zz/erdos-harness/blob/v2.0-order-audit/erdos-872/order-run/VERIFIED_RESULTS.md">the results index</a> for proof statements, audit caveats, and reproduction commands. Palomar entry: [PALOMAR_ID_TBD].

AI disclosure: GPT-6.2 Astra, GPT-6.3 Astra, and GPT-6.2 Sol contributed under my direction. Verification included separate Lean kernel checks and independent solver and certificate replays from empty caches. Corrections and comments are welcome.
