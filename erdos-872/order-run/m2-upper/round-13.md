# Round 13 — audited strict separation and the finite-type adaptive law

M4's [independent whole-join audit](https://github.com/xa8zz/erdos-harness/blob/0656487e289e761243503afbec24e9faf6ceef04/erdos-872/order-run/m4-oracle/hour12/whole-join.md)
**passes** the strict implication of M3 `d479025f72dd` for both
starters, with the earlier H7 endpoint/guard and ideal-pressure
results as inputs. Some fixed \(d'>0\) has
\[
 .6000875\ \le\ \liminf_N\alpha_i(N)\ \le\ \limsup_N\alpha_i(N)
 \ \le\ c_{\rm clone,full}-d',\qquad
 c_{\rm clone,full}\le
 96253648513402881/159968636582790500.
\]
This does not quantify the improvement, identify a limit, or turn the
distinct sign \(.601<c_{\rm clone,full}\) into a game lower bound.
Both starters have the same liminf and the same limsup; equality
between those two quantities is open. This audit supersedes the
pending status in Round 12.

The [physical dispatch card](endgame/physical-router-card.md) and
[cash audit](endgame/fresh-physical-cash-audit.md) tested the
alternative physical chain. In particular, classify losses relative
to entry **before** the current local preparation. The sibling
containing the largest varying coordinate supplies the real lifted
marginal; a legitimate current small-face win is not a prior loss.
Those changes are `3452e9606d17` and `7cafc197b6ef`.

On the other side the [three-type constructions](endgame/adaptive-three-prices.md)
strictly separate adaptive play from all single supportwise prices.
They are two exact stock-game values, including an ordinary integer
knapsack. The [general face program](endgame/face-price-program.md)
then gives the exact fluid value for every fixed finite down-closed
count menu; the lower bound does not assume that the physical
divisor game can supply every abstract pickup.
The [rank-two four-pool construction](endgame/adaptive-four-pools.md)
uses equal Cartesian stocks \(M\) on the six edges: any supportwise
static price costs at least \(245M/6\), whereas draining one edge and
choosing a continuation after its stock is known costs at most
\(449M/11\) with S first, plus at most 38 with P first. Its gain
\(M/66\) is a local inequality, not a separation of global
pressure crossings.

The exact face checker reproduced \(59/32\) and \(93/32\) on the
two three-type samples. Independent exact dynamic programming
checked 11,767 two-type states including degenerate menus. The
four-pool verifier checked 29 actions, 21 remaining after the
first controller exhausted.

Wall `13:49:32–14:39:24 UTC`, `49m52s`: theory/proofs `34m05s`,
empirical `4m48s`, audit/handoff `10m59s`, Lean `0`. Parallel
workers were not added to foreground wall.
