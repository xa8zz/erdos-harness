# A nonlocal route and its first arithmetic obstruction

**Finite positive lemma.** Suppose different fibers have disjoint harmful
slots, and a Prolonger claim is a local target move. Let $v_i$ be the
number of exact target plays that a local Prolonger-first strategy forces
against every local reply **including passes**. In their unrestricted
interleaving the global Prolonger forces at least $\frac12\sum_i v_i$ exact
plays, whatever Shortener does. This is a strategy theorem for the
stated disjoint-fiber model, not a global bound for overlapping fibers.

Open a virgin fiber of largest $v_i$ using its local first move. If
Shortener attacks an open unfinished fiber, answer there according to its
local strategy, unless that attack finished the fiber. If Shortener touches
a virgin fiber, abandon that fiber. Whenever there is no response to make,
open a remaining virgin fiber of largest value; once none is left, continue
any unfinished open fiber, using a local Shortener pass if necessary. Each
open fiber sees its indicated local history through exhaustion. Before
each newly abandoned fiber there is a distinct, as-yet-unpaired earlier
opening at least as valuable: between two abandonments there is a fresh
opening if a virgin fiber still remains. The first abandonment has the
initial opening available. The sum of open values is at least half the total.

**Arithmetic use.** This applies directly to prime fibers $q>\sqrt n$
*if every surviving target's $q$-free divisors are already unavailable*.
Conditional on that history it reduces the task to single-fiber subgames;
one need not pay an independent bank factor for every $q$-divisor of each
target. Making that precondition hold on enough well-structured multipliers
is the unresolved step in a recursive log-power lower bound.

**Why one cannot just drop the precondition.** Choose $m$ primes $a$ near
$X$ and $m$ primes $q$ near $2X$, disjoint, and take $n$ near $2.1X^2$
so all $aq$ are upper-half targets and $q>\sqrt n$. In a $q$-fiber with
$q$-free divisors ignored, the only harmful proper slot is $q$ itself:
its local Prolonger-first exact value is $m$. The hypothetical half-draft
would force $m^2/2$ exact plays. In the actual game, Shortener can keep
this very family's exact plays below $(4/9+o(1))m^2$, even against arbitrary
off-family Prolonger moves:

* Whenever possible Shortener plays a legal modeled prime, of either type.
  Each Prolonger integer contains at most two modeled primes because
  $X^3>n$. Primes only become illegal by being factors of played integers.
  When no virgin prime remains, if Shortener took $s$ of them then
  $2m\le s+2(s+1)$, hence $s\ge(2m-2)/3$.
* No exact target played at any time can contain any of Shortener's $s$
  chosen primes. If $a_0,q_0$ primes of the two kinds escaped, the count
  is at most $a_0q_0\le(2m-s)^2/4$.

This is an upper bound on **exact plays from the selected family** under
one Shortener strategy, not on total game length. It rules out inferring
the half-sum of the unguarded fiber values. Other families and losses below
a factor of one half are not excluded.

**Checks.** `python3 check_fiber_draft.py` verifies the lower half-draft
against 220 small exact minimax products. For $m=3$, the $3\times3$ grid
already yields only 4 exact plays (in the exact-target model), against
isolated local sum 9. Time 01:38–01:44 UTC (rounded): 4 minutes theory,
2 minutes empirical, 0 minutes Lean.
