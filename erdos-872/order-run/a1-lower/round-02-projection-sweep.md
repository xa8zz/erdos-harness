# A projection sweep defeats constant-per-coordinate tensoring

**Actual-family obstruction, not a bound on total game length.** For every
fixed $k\ge2$ there are arbitrarily large upper-half arithmetic Cartesian
grids $F=P_1\cdots P_k$ of squarefree rank-$k$ targets on which Shortener
can cap the fraction of exact plays from $F$ as follows:

* If Prolonger only plays grid targets while any is live, the cap is
  $2^{-(2^k-2)}+o(1)$. **This matches the nested-selector guarantee.**
  Thus even a history-dependent, nonseparable exact-target strategy
  cannot in general improve the base-two slot bound.
* Even if Prolonger may play **arbitrary legal integers**, including
  lower-half composite openers, the cap is
  $$
  \prod_{j=1}^{k-1}(1+2^{j-k})^{-\binom{k}{j}}+o(1)
  =\exp\big(-(1+o_{k\to\infty}(1))(3/2)^k\big)+o(1).
  $$
  The outside $o(1)$ tends to zero with grid sizes for each fixed $k$.
  No universal $\alpha^k$ exact-play guarantee holds for full
  arithmetic Cartesian grids, even with unrestricted carriers.

Unlike the Round 1 twin-star example this starts from an **empty actual
history on a full product**, and rules out all strategies under the stated
move allowances, not merely round-by-round banks.

## Grid and strategy

For an integer $X\to\infty$, take $m_i=X^{2^{i-1}}$ primes in part $P_i$,
$1\le i\le k$. All parts are disjoint, drawn from a narrow interval
$[Y,(1+\epsilon)Y]$, where $(1+\epsilon)^k<2$ and $Y$ is sufficiently
large for these prime counts. Take $n=\lfloor((1+\epsilon)Y)^k\rfloor$.
Every product in $F$ lies in $(n/2,n]$ and every integer $\le n$ contains
at most $k$ modeled primes. Set $M=\prod_i m_i$.

For each nonempty proper subset $I\subset[k]$, the $I$-projections
$d=\prod_{i\in I}p_i$ partition $F$ into
$N_I=\prod_{i\in I}m_i=X^{\sum_{i\in I}2^{i-1}}$ equal cells. Sweep *all*
such subsets by increasing $N_I$. Within a phase, Shortener plays a legal
projection of maximum remaining cell mass, until none with positive mass
is legal. Skip exhausted phases without spending a turn. Track as live
mass all already scored grid targets and all grid targets still legal;
non-grid moves can only reduce this mass. A cell containing a scored
target has its projection already protected against Shortener.

At phase $I$ a Prolonger carrier can protect at most $b_I$ cells by being
a multiple of their projections. For grid carriers, $b_I=1$; for arbitrary
carriers, $b_I=2^{k-|I|}$ suffices. Indeed if the carrier contains $a_i$
primes from each used part $i\in I$, the count is $\prod_{i\in I}a_i$,
zero if any is zero and otherwise at most
$2^{\sum_{i\in I}(a_i-1)}\le2^{k-|I|}$. A move *dividing* a projection
instead kills its entire cell; it cannot rescue any mass there. Earlier
Shortener moves cannot protect a positive-mass cell: an earlier projection
containing the current one would have feature set $\supseteq I$ and could
not have a smaller population. If it divides the current projection the
cell is dead. Distinct assignments of the same phase do not divide one another.

Let $W$ be mass at phase entry and $\mu=M/N_I$ the initial (hence maximum)
mass of one current cell. Prior Prolonger moves number at most
$1+\sum_{J\text{ earlier}}N_J$. Thus the mass in cells protected on entry
is at most $b_I(1+\sum_{J\text{ earlier}}N_J)\mu$. A first Prolonger
move, if any, can scoop up at most another $b_I\mu$. Subsequently each
newly protected cell has mass at most that of the immediately preceding
Shortener deletion, since that deletion chose the heaviest then-available
cell and cell masses only decrease. Pair the at-most-$b_I$ protected
cells on one turn with that deletion. At phase end every surviving
positive cell is protected, so
$$
 W_{\rm end}\le b_I(W-W_{\rm end})+
 b_I(2+\sum_{J\text{ earlier}}N_J)\mu.
$$
The population ratio makes the last term $O_k(M/X)$ (there are at most
$2^k$ phases). This proves
$W_{\rm end}\le[b_I/(1+b_I)]W+O_k(M/X)$. Composing gives the claimed
product. If the actual game ends sooner, the remaining positive cells
consist only of scored targets, hence are protected and the same argument
works through the empty remaining phases. Shortener can play arbitrarily
after the sweep; no killed target can return.

Finally
$\sum_{1\le j<k}\binom{k}{j}2^{j-k}=(3/2)^k-1-2^{-k}$ and
$\sum_j\binom{k}{j}4^{j-k}=(5/4)^k$, so expanding $\log(1+2^{j-k})$
gives the stated exponent.

## What survives this obstruction

These deliberately uneven **part cardinalities** come from sparse subsets
of comparably sized primes and do not model the harmonic weight of the
full integer interval. Wide, numerically separated scale bands can let one
carrier protect far more projections than $2^{k-|I|}$, and equally populous
projections cannot be swept one after another at negligible opening cost.
The theorem kills a general product-tensoring principle, not a power-of-log
lower bound for $L(n)$ from better arithmetic families or from other moves.

## Verification

`python3 check_projection_sweep.py` checks the weighted drafting
inequality on 5,000 exact integer states with arbitrary erasures plus a
direct sweep of small full products under adversarial/random carriers.
Round 2, 01:45–01:51 UTC (rounded): 4 minutes theory and relevant
literature/harness review, 2 minutes empirical checks, 0 minutes Lean.
