# Candidate true minimax power lower bound: tagged projection batches

**For adversarial audit.** The construction below claims an absolute
$\beta>0$ with $L(n)\gg n/(\log n)^{1-\beta}$. Unlike an exact-target
selector, Prolonger plays engineered *lower-half, even* numbers to secure
large sets of odd projections. All bounds concern the actual game against
arbitrary legal Shortener moves. Only the exact final odd targets are
needed for the score.

## Arithmetic board

Take $\lambda=1/4$, integer $B=64$, $D=e^{16}$ and $R=512$.
Write $H=\log\log n$ and
$$
 j=\left\lfloor\frac{H}{4\log(RD)}\right\rfloor,\qquad k=j+1.
$$
For $1\le i\le j$, let
$\log Y_i=(RD)^{i-1}(\log n)^{1/4}$ and $\log Z_i=D\log Y_i$.
The disjoint parts $P_i$ consist of primes in $[Y_i,Z_i]$; the last
part $P_k$ consists of primes in $(n^{2/3},n]$ and $Y_k=n^{2/3}$.
Use $\eta=(\log n)^{-10}$. Within each small part sort the primes in
multiplicative bins of ratio $1+\eta$, removing fewer than $B^k$ primes
per bin to get multiples of $B^k$ in each bin. Consecutive batches of
length $B^d$ are now nested for $0\le d\le k$, never crossing a bin.
The total reciprocal weight removed per small part is
$O(B^k/(\eta Y_i))=o(1)$. Mertens gives
$\sum_{p\in P_i}1/p=16+o(1)$ uniformly in $i\le j$.

$F$ consists of all tuples, one prime from each part, with product in
$(n/2,n]$. Write $W=|F|$. Their small-prime multipliers $m$ satisfy
$m\le\prod_{i<k}Z_i=n^{o(1)}$. Dyadic PNT on $n/m$ gives
$W\gg (n/\log n)15^{k-1}$. Let $F^+$ have the same prime parts and
the enlarged shell $(n/[2(1+\eta)],(1+\eta)n]$.
$|F^+\setminus F|=O(\eta n+1)$ by uniqueness of factorization.

## Which carriers are played

Coordinate indices are $1,\ldots,k$, smaller primes first. A tree node
fixes a suffix $\alpha=(p_{h+1},\ldots,p_k)$, with $h$ coordinates left.
An upper target belongs to this node if it extends the suffix. The root
has $h=k$. Activate a node by protecting its suffix (see below); at the
root the actual first move is $2^k$. Inside the node:

1. Before drafting children $p_h$, process all supports consisting of the
   fixed suffix and a **nonempty** subset $J\subseteq[1,h-1]$. They thus
   omit $h$. Write $i=\min J$. Fix the values at $J\setminus\{i\}$ and
   a consecutive batch of $B^{h-i}$ values in $P_i$: this is one cell.
   A skinny assignment $e$ specifies just one value in that batch.
   With $W_{\alpha,e}$ the *original* number of targets extending $\alpha$
   and $e$, use **one priority queue over all supports $J$ at this node**,
   processing cells in decreasing order of
   $\max_{e\text{ in cell}}\lambda^{i-1}W_{\alpha,e}$. Zero cells can be
   skipped.
2. In the cell keep all $a$ with $W_{\alpha,e(a)}>0$ whose skinny
   assignment (including $\alpha$) does not extend a recorded forbidden
   skinny assignment. For support $I=\mathrm{supp}(\alpha)\cup J$,
   the carrier is $2^{k-|I|}$ times the product of the fixed primes and
   **all** these retained $a$'s. Skip an empty cell. If the carrier
   divides an earlier move it is already protected and is marked without
   using a turn. A virtual claim is paired internally with a virtual
   Shortener pass; continue until an actual move is needed. Otherwise
   play it. Cell protection refers to the full
   retained collection, not separate witnesses for its members.
3. After the prephase, the children are disjoint for harmful replies.
   A child $p_h$ is eligible if its thin suffix extends no recorded
   prohibition, it has original weight, and it has not previously been
   spoiled by a reply containing $p_h$. Opening it protects the skinny
   suffix with the same $2^{k-|I|}$ tag. For $h=1$ a child's opener is
   an exact upper target, tag $1$. Use the half-draft: open a highest-value
   virgin child; answer threats to an open child there according to its
   strategy; abandon a virgin child on a threat there; use free turns to
   open another virgin or advance an open child. This retains at least
   half the sum of local guaranteed child values. Passes/virtual
   protections are allowed internally. Passes are **deferred**: an
   outside turn does not append a pass to every inactive local transcript;
   insert a pass only if the scheduler next gives that child Prolonger
   another move without an intervening local attack. A threat to a virgin
   subchild of an already-open parent must route the next P turn back to
   that parent, not become a global free turn. See the Round 1 fiber lemma.

All carriers fit. A thin eligible projection extends at least one $t\le n$.
In a fat carrier the factor used in place of the omitted $p_h$ costs at most
$2^k Z_i^{B^{h-i}}<Y_h$ (uniformly, using $R>B$, with the last part even
larger). For a proper skinny suffix the tag costs at most $2^k<Y_1$.

## Why Shortener cannot sabotage the batches for free

Prolonger's carriers form an antichain: different supports can only have
divisibility with nested supports, and a strict subset has a *larger*
power-of-two tag. At the same support distinct cells have distinct fixed
coordinates or disjoint pivot batches. The initial $2^k$ precludes
pure-power-of-two attacks. Only squarefree modeled odd parts can divide a
future carrier. Ignore external odd primes, squared odd factors, and
patterns that cannot fit into a carrier; a move *containing* a carrier
only provides free protection.

For a threatening Shortener integer, its occupied coordinate support $I$
determines a unique node and action: $h$ is its largest missing coordinate,
all larger coordinates give $\alpha$, and its remaining occupied coordinates
form $J$. More than one prime can occur only at $\min I$, since every
future carrier has repeats in at most one part, its smallest. If $J$ is
nonempty, the primes of the pivot must all be in the same $B^{h-i}$ batch:
in any later carrier with a larger support the repeated coordinate is
either absent as a repeat, or remains the smallest and its batch is nested
inside this batch. For a thin suffix action ($J$ empty) only one prime in
each part can occur in a descendant carrier.

If the relevant cell is not yet protected during its node prephase,
record **one** forbidden skinny assignment: the fixed primes and any one
of the attacking pivot primes. Its elimination ensures that a new carrier
cannot contain the attacking integer. Once the cell is protected, every
later viable carrier containing all those attacking primes would also have
had every one of its repeated pivot choices viable in the old cell (the
prohibitions only increase; the skinny projections extend original targets).
The old carrier contained all those primes simultaneously, and its tag
exponent is at least that of the later support. A legal Shortener move
therefore cannot divide the later carrier. If the earlier cell had no
viable values the same implication rules out a later threat.

During the node's prephase, a reply occupying the still-unopened coordinate
$h$ can prejudice at most **one** future child: if it uses two primes of
$P_h$ it divides no child carrier, and otherwise discard the child with its
specified value. The same rule applies during the draft for virgin children.
A reply omitting any already fixed suffix coordinate is handled in an
ancestor's processing: its prohibition was already paid for, or it cannot
divide viable carriers by the protected-cell argument. Thus it is neutral
inside this child. A Shortener move can be routed to at most one active
node once its own parent prephase ends. A single local Shortener turn just
after the opener but before the first prephase carrier is allowed below.

## Counting the cost

Give a recorded skinny prohibition of minimum coordinate $i$ price
$\lambda^{i-1}W_{\alpha,e}$ at node $\alpha$. The count is the original
mass, disregarding other deletions, so prices add safely and split over
children. The prephase at level $h$ adds total price at most
$$
 c_0\lambda^{h-1}W^+_\alpha + O\big(n/((\prod\alpha)Y_1)\big),\qquad
 c_0=\tfrac12\sum_{d\ge1}(2/(B\lambda))^d=1/14.
$$
Indeed every reply to a real prephase move damages an unprocessed cell of
priority no larger than the cell just processed, or damages no such cell.
An extra opening reply costs at most the error term since it fixes a small
prime $\ge Y_1$. The total of all priorities on a single $J$ is at most
$\lambda^{i-1}W^+_\alpha/B^{h-i}$: for any maximizing prime $a$ in a
batch, replacing $a$ by each other batch member carries each original
completion into $F^+$, and the batch cells partition the projections.
There are $2^{h-i-1}$ subsets with minimum $i$. This proves the bound.

At most $R_h+O(1)$ children can be spoiled before drafting, where
$R_h=\prod_{\ell<h}(1+|P_\ell|)\le\sqrt{Y_h}$ uniformly for large $n$.
Their total original mass $\Delta_\alpha$ is at most
$(R_h+O(1))n/((\prod\alpha)Y_h)$: once the suffix and $p_h$ are fixed
the remaining product is an integer at most $n/((\prod\alpha)p_h)$.

Induct on $h$. The local lower value is
$$
 \lambda^h W_\alpha -
 \sum_{\text{inherited }e:\ i(e)\le h}\lambda^{i(e)-1}W_{\alpha,e}
 -E_\alpha.
$$
Only nodes whose suffix itself avoids inherited prohibitions are opened.
The leaf credits its actual exact play (or an already scored exact move).
At a parent, apply the half-draft to the positive parts of the child lower
bounds. Inherited or new prohibitions of minimum $<h$ split by additivity
over the children. Those of minimum $h$ can eliminate an entire child,
costing exactly the corresponding $\lambda^{h-1}$-weighted original mass.
Pre-spoiled children cost at most $\lambda^{h-1}\Delta_\alpha$. Hence the
prephase charge just bounded is subtracted from $\lambda^{h-1}W_\alpha$
before the factor $1/2$. Since $(1-c_0)/2>\lambda$, retain
$\lambda^h W_\alpha$. The inherited price after the $1/2$ is at most the
full inherited price displayed. It suffices to take
$$
 E_\alpha=\sum_{\text{children}}E_{\alpha p}+
 O\left(W^+_\alpha-W_\alpha+
 \frac{n}{(\prod\alpha)Y_1}+
 \frac{(R_h+2)n}{(\prod\alpha)Y_h}\right),\qquad E_{\rm leaf}=0.
$$
This intentionally gives up all discounts on errors. Summing over every
suffix at each level, $\sum_\alpha1/(\prod\alpha)\le C^k$ by Mertens and
$\sum_\alpha(W^+_\alpha-W_\alpha)=|F^+\setminus F|$. Thus
$$
 E_{\varnothing}\ll k(\eta n+1)+knC^k/\sqrt{Y_1}
      =o(n/\log n).
$$
At the root there is no inherited damage. The result is
$L(n)\ge \lambda^k W-o(n/\log n)
\gg (n/\log n)(15/4)^{k-1}$, hence the claimed power, for example any
$0<\beta<\log(15/4)/(4\log(RD))$.

## Clean exponent: $\beta=1/10$

Without changing the strategy or induction, use
$$
 \lambda=9/20,\quad B=32,\quad R=40,\quad D=e^9,\quad
 \log Y_1=(\log n)^{0.02},\quad
 j=\left\lfloor\frac{0.96H}{\log(RD)}\right\rfloor .
$$
Then $\log Y_j\le(\log n)^{0.98}$, still giving $m=n^{o(1)}$ and
the same uniform arithmetic estimates. In particular $B^k/\eta$ and
$C^k$ are fixed powers of $\log n$, negligible against $\sqrt{Y_1}$.
Now $c_0=1/(B\lambda-2)=5/62$ and $(1-c_0)/2=57/124>9/20$.
Each small part has harmonic mass at least $8.9$ eventually.
The new exponent is at least
$$
 \frac{0.96\log((9/20)\,8.9)}{\log 40+9}
   =0.1049771\ldots > 1/10 .
$$
Consequently the same proof would give $L(n)\gg n/(\log n)^{9/10}$.

## Shortener first

Let $y\ge2$ be the opening integer. Replace the tag prime $2$ *everywhere*
by the smallest prime $\ell\nmid y$. By the prime number theorem,
$\prod_{p\le 2\log n}p>n$ eventually, so $\ell\le2\log n<Y_1$.
The root carrier $\ell^k$ is incomparable with $y$. For the capacity
checks, $k\log\ell=O(H^2)=o(\log Y_1)$; all comparisons of tags use
only their exponents, so the legality and routing proofs are unchanged.
Classify $y$ as one extra opening reply at the root. If it could damage a
small-coordinate cell its price is at most $n/Y_1$; if it contains the
last coordinate it spoils at most one child of mass $\le n/Y_k$.
An outside factor or nonfitting repetition cannot divide any carrier.
This only changes the absolute constants in $E_\varnothing$. The same
bound holds for $L_S(n)$. Merely raising the exponent of $2$ would not
be valid against an opening $2$.

For the further improvement to **$1-\beta=17/20$** with the same two
turn orders, see [`round-02-gap-optimization.md`](round-02-gap-optimization.md).

## Verification boundary

`python3 check_tagged_batches.py` exercises the lower-carrier immunity
invariant in arbitrary cell orders with mixed and repeated-coordinate
attacks, and checks the numerical induction with exact fractions. These
checks are not a formal proof of the scheduling and arithmetic synthesis.
`uv run --with sympy python check_tagged_end_to_end.py` executes the whole
recursive routing and actual-integer legality checks on 64 small asymmetric
prime grids: both complete upper-half grids and grids cut by the upper shell.
It exercises compound Shortener moves and virtual claims. The batch radix
is only 2, and tiny child pools can all be spoiled during an earlier
prephase; these runs check legality, not a positive asymptotic constant.
