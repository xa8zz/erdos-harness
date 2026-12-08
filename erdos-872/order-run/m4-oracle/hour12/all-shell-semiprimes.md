# The exact first-order empty-board value of every top-half semiprime

Give unit score to **every** semiprime \(n\in(N/2,N]\), and zero to
other integers, on the full rootless endpoint divisor board. Let \(W_N\)
be the number of these integers, counting each just once. For either
starter the true minimax subtotal is
\[
  E_i^{\rm semi}(N)=\left(\tfrac14+o(1)\right)W_N
       \ \sim\ \frac{N\log\log N}{8\log N}.
\]
This is an empty-board game, not cooperative preparation or a
complete-stock count surrogate. It is still a restricted **score**;
other integers may be selected and have their usual divisibility
effects. In particular it does not identify the original length
exponent. This total is a factor \(\log\log N\) larger than each
one fixed normalized low-log slab in `upper-shell-pair-draft.md`.

## The dominating low/high stock

For any fixed \(0<\delta<1/2\), retain all marked pairs with their
smaller prime \(p\le N^\delta\). Their larger prime \(q\) is
\(>N^{1-\delta}/2>\sqrt N\). Let \(W\) be this retained count.
Omitted pairs have \(N^\delta<p\le\sqrt N\), and have total
\[
 O\!\left(\frac{N}{\log N}
              \sum_{N^\delta<p\le\sqrt N}\frac1p\right)
                  = O_\delta(N/\log N).
\]
This also absorbs prime squares. Uniformly for retained \(p\), the
partner count is \((1/2+o(1))N/[p\log(N/p)]\) by the PNT. Moreover
\[
 \sum_{p\le N^\delta}\frac{\log N}{p\log(N/p)}
    =\sum_{p\le N^\delta}\frac1p+O_\delta(1)
    =\log\log N+O_\delta(1)
\]
by \(\sum_{p\le x}(\log p)/p=O(\log x)\).
Thus \(W\sim W_N\sim N\log\log N/(2\log N)\).
The two valuations differ on every possible play by at most the
same \(O_\delta(N/\log N)\).

## Shortener's upper does not need prepared low points

For a retained high \(q\) let \(d(q)\) be its original number of
low partners (\(\le N^\delta\)). S takes a heaviest live high
point until none remains. Each P turn can bank **at most one** high
as two exceed capacity. Pair every such P acquisition with the
preceding heaviest S strike, apart from at most one opener. Thus
the total original degree of P-banked highs is at most
\(W/2+O(N^\delta)\). This stage lasts \(O(\pi(N))=O(N/\log N)\)
turns; each P move can score only **one top-half integer**, regardless
of its other divisors.

Every still collectible target is incident to a banked high. On
each ensuing turn S kills a live target by taking a minimal live
divisor of it (which exists; the low point need not be down). Such
a move kills at least one, while P scores at most one. Already
scored targets cost only the early-turn term. Consequently
\[
                 E_i^{\rm semi}(N)\le W/4+o_\delta(W).
\]

## Prolonger can almost entirely protect the weighted low inventory

Fix an arbitrary integer \(k\ge2\), then fix
\(0<\delta<\min(1/k,1/2)\). Give each low prime its original
high-partner count \(d(p)\). We have \(\sum d(p)=W\) and
\(\max d(p)=O(N/\log N)=o(W)\). At every P turn take the
product of the \(k\) heaviest remaining **live** low points,
or all of them if fewer remain, extending to a maximal live
multiple. The product fits since \(k\delta<1\). It is live:
if it were P-down, every named point would already be down;
if S-up, the earlier S generator would be a product of a
nonempty subset of its distinct fresh point primes. A prime
generator would have removed its own still-live point, and
a composite could not be a minimal live move while its prime
divisors were live. The maximal extension may bank *additional*
points, which is harmless.

Each S move kills at most one low point. Except for a possible
initial S move, a low kill of weight \(s\) follows a P turn
which banked at least \(ks\); if fewer than \(k\) were available
that turn, no ensuing low kill was possible. The banked low
set \(D\) therefore has total original degree
\[
             \sum_{p\in D}d(p)
                 \ge \frac{k}{k+1}W-O(\max d(p)).
\]
This first phase has \(O(N^\delta)\) turns. S high-point strikes
during it cost at most \(O(N^{2\delta})=o(W)\) potential
incidences, even if all are concentrated on the highest-degree
remaining \(q\). Direct pair strikes cost only \(O(N^\delta)\).

Now assign each high its **observed** degree \(d_D(q)\) into the
actually banked lows. Previously banked high points already
contribute their degrees in full. Among the remaining live highs
P always secures a heaviest high by a maximal live multiple.
Every ensuing S high-point kill has no larger degree; any
initial unmatched S high kill costs at most \(N^\delta\).
Thus banked lows and banked highs have at least
\[
              \frac{k}{2(k+1)}W-o_k(W)
\]
common incidences. This stage takes \(O(\pi(N))=o(W)\) turns.
No point strike can kill an edge between two finally banked
points. Every S strike that did individually kill such an edge
had to name the pair itself and could kill only one. The same
one-per-turn bound holds for early P receipts. Each unsettled
target on the bank is now a genuine legal minimum (its two
primes are down) and a genuine maximum (above \(N/2\)). P
takes one whenever possible; no S move can remove two of them.
The resulting P guarantee is
\[
              E_i^{\rm semi}(N)\ge
                   \frac{k}{4(k+1)}W-o_k(W).
\]
First take the large-\(N\) limit at each **fixed** \(k,\delta\),
then send \(k\) to infinity. No growing-\(k\) PNT or uniform
error term in the low cutoff has been used. This matches the
upper and explains why a high-landscape price has to be read
from the surviving low incidence rather than a per-target
unconditional independence assumption.
