# Strict minimax separation from the unrestricted full-clone crossing

**Audited result.** For some fixed \(d>0\) and either
starting player in the original Erdős #872 game,
\[
 \limsup_{N\to\infty}
 \frac{\log(N/L_i(N))}{\log\log N}
       \le c_{\rm clone,full}-d .
\]
Here \(c_{\rm clone,full}\) is the crossing of two in the
unrestricted finite-root-arity, per-support optimal integer
clone pressure. Its separate static coupon optima are *not*
the true minimax frontier: Prolonger can force a paid
many-signature advantage from the actually empty board.
Shortener may concentrate damage on particular prefixes
but cannot interdict every such gain on the financed
original inventory.

The complete submission is M3 **`d479025f72dd`**,
[`round-13-strict-submission.md`](round-13-strict-submission.md).
M4's independent whole-proof audit **`0656487`**,
[`hour12/whole-join.md`](https://github.com/xa8zz/erdos-harness/blob/0656487/erdos-872/order-run/m4-oracle/hour12/whole-join.md),
issued **PASS** on that submission on 2026-12-08,
using the previously audited H7 guard/endpoint and
ideal-pressure theorems. The proof reviewed includes
`2ca7c71`'s full-grid ambient fallback repair and M4
`2bd7f54`'s reserved one-minimum auxiliary line. It
does not restore the false fixed-high packet oracle
or a matching theorem for two tied fake affine tests.
`d0758ca` records further integer-lattice/ledger details.
The earlier "submitted, not yet audited" captions remain
as the historical state when those working notes were
written.

This is a mathematical audit, **not** a Lean proof of
the full game. The gap \(d\) has not been numerically
evaluated; the argument neither identifies the true
exponent nor proves that its defining sequence converges.
The independent **`399772f`** audit of M1 **`60233af`**
separately gives
\[
 .601<c_{\rm clone,full}\le .6017032498966607\ldots .
\]
Combined with the previously certified Shortener bound,
the true numeric window from those inputs is
\(.6000875\ldots \le \liminf\alpha_i
\le \limsup\alpha_i\le .6017032498966607\ldots\).
The negative ideal sign at `.601` is not itself a true
Shortener lower bound.
