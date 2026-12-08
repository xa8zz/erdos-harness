# Blind audit: M1 `c02956a` passes

**Verdict.** The unweighted rootless endpoint minimax on squarefree
integers at most \(n\) preserves both lower and upper exponents, for
both starters. Its rooted Hanner mean gives the same two exponents.
Small-prime removal and this reduction compose. No critical exponent
or convergence follows.

1. On any nonsquarefree P move \(x\), the squarefree divisors form
   precisely the ideal of \(\operatorname{rad}(x)\). It is a member of
   the starting board (rootless \(x\ge2\Rightarrow \operatorname{rad}
   (x)\ge2\); a forbidden prime cannot reappear). For the upper
   comparison, real P is mirrored by any maximum over the projected
   radical. A virtual-up radical would be real-up, forcing real \(x\)
   up; a virtual-down radical needs no new credit, so any virtual P
   choice works. A virtual S minimum cannot be real-down, because
   every real-down squarefree face is already virtual-down. A real
   minimum under it, or an arbitrary real minimum if it was already
   up, maintains the up inclusion. If virtual play finishes first,
   all virtual-up faces stay real-up, so no subsequent real play
   breaches the down inclusion. If real play finishes first, its
   credit is already bounded. The reverse inequality uses inclusion
   of the squarefree downset: a real S move outside it has no
   multiple inside; real P can extend a virtual P move upward.
   The same proof works with 1 adjoined and nonnegative weights.
2. The local divisor-increment sum for the mean of
   \((x/\operatorname{rad}(x))^\eta\) is bounded by
   \(1+(p^\eta-1)/(p^2(1-p^{\eta-1}))\). All increments are
   nonnegative and \(\lfloor n/d\rfloor/n\le1/d\); the product
   converges for fixed \(0<\eta<1\). At \(\eta=3/4\), throwing out
   excess \(x/\operatorname{rad}(x)>\log^2n\) costs
   \(O(n/\log^{3/2}n)\), uniformly in histories.
3. For \(y=\operatorname{rad}(x)\) the remaining fiber injects into
   \(d=x/y\le\log^2n\) with \(\operatorname{rad}(d)\mid y\). Rankin
   gives the claimed \((\log n)^{2s}g_s(y)\). The positive Euler
   increments of \(g_s^r\) start with
   \(((1-p^{-s})^{-r}-1)/p=O_{s,r}(p^{-1-s})\).
   Hölder over all \(n\) integers also bounds a rough subboard.
   Therefore the increasing pathwise upper bound transfers under
   either minimax order. Isolated primes \(>n/2\) in the rootless
   rough board force \(\gg n/\log n\) alternating turns and P gets
   at least one face per P turn. Division leaves
   \((\log n)^{2s+1/r+o(1)}\). Choose \(s,r\) fixed *before*
   letting \(n\to\infty\), then take arbitrary exponent precision.
   The rooted mean comparison attaches 1 only after this step.

Independent `python hour3/audit_radical.py`: **792 weighted starter
comparisons**, 207,678 ordinary subset-DP states, no shadow or
pair-isolate reductions in either game, covering rooted/rootless and
three forbidden-prime sets. **121,581 exact fiber counts** through
200,000. Rebuilding M1's separate finite opener program gave its
`78 24 15 30 0 ... 78;` row. Its finite primorial counter is not
needed in the exponent proof.
