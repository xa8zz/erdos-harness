# Rank-free suffix drafting breaks the obligatory-band ceiling

**True minimax theorem (informal proof, both starters).** For sufficiently
large \(n\),
\[
        \min\{L(n),L_S(n)\}\gg \frac{n}{(\log n)^{79/100}}.
\]
This is a lower bound, **not** an exact critical exponent. No band is
required to supply a prime. The same prime can have different ranks in
different completions of a projection. We pay the half-draft once per
*actual* prime and integrate over all separated prime sequences.

## 1. The target family and its mass

Write \(H=\log\log n,\ r=\lfloor H/8\rfloor,\ k=r+1,\ \lambda=2/5\),
\(\eta=(\log n)^{-10}\), and
\[
 Y=\exp((\log n)^{.002}),\qquad Z=\exp((\log n)^{.998}).
\]
Partition \([Y,Z]\) into bins of ratio \(1+\eta\) starting at \(Y\),
clipping the final bin. Denote a bin's lower endpoint by \(A\). In each
bin discard a final segment of fewer than \(B_*=2^{\lceil\log_2\log n\rceil}\)
primes, making the retained count divisible by \(B_*\). Use consecutive
dyadic subblocks aligned from the beginning of each retained list.
The harmonic mass discarded from *all* bins is at most
\(O(B_*/(\eta Y))=o(1)\) by summing their inverse endpoints. No prime
number theorem for the thin bins is used.

A target \(t=(p_1,\ldots,p_r,q)\) consists of increasing retained small
primes and one final prime \(q>n^{2/3}\). Its product is in \((n/2,n]\);
the only spacing requirement on the small primes is
\[
       \log A(p_{j+1})\ge20\log A(p_j).
\]
Call the family \(F\); \(F^+\) uses the same primes, gaps, and \(q\le n\),
but the shell \((n/[2(1+\eta)],(1+\eta)n]\). Products identify tuples,
so \(|F^+\setminus F|=O(\eta n+1)\). Model each possible \(q\) by its
own singleton bin above all small bins.

Here is the entropy gain. Put mass \(1/p\) at \(\log\log A(p)\) for
each retained small prime. Uniformly on \([.002H,.998H]\), its cumulative
mass differs from \(u-.002H\) by \(o(1)\). This follows from Mertens at
cutoffs at least \(Y\), the preceding trimming estimate, and the \(o(1)\)
displacement of a bin in \(\log\log\) coordinates. Thus the quantile map
from Lebesgue mass on \([0,M]\), \(M=.996H+o(1)\), differs from translation
by \(.002H\) by at most \(\epsilon=o(1)\); this also holds at the atoms.
Ordered \(r\)-tuples of source points with gaps at least
\(g=\log 20+2\epsilon\) push to admissible prime tuples. Their volume is
\((M-(r-1)g)^r/r!\), by subtracting \((i-1)g\) from coordinate \(i\).
The pushforward is product reciprocal mass, counting each increasing
sequence just once. For each corresponding small product \(m\le Z^r=n^{o(1)}\)
the dyadic prime number theorem gives \(\gg n/(m\log n)\) choices for
\(q\), uniformly. Consequently, with \(\rho=1/8\), Stirling gives
\[
 \lambda^k|F|\ \gg\ \frac n{\log n}
   \exp\!\left[\left\{\rho\left(1+
       \log\frac{\lambda(.996-\rho\log20)}{\rho}\right)+o(1)\right\}H\right].
\]
The coefficient is \(0.21094816089\ldots>0.21\). For a strict rational
certificate it suffices that \(\log20<3\) and
\(\exp(17/25)<(2/5)(249/250-3/8)\,8\); see `check_rankfree.py`.

## 2. The residual budget identifies a child without a rank label

A node fixes the suffix \(\alpha\) (the largest \(k-h\) primes of a
target), leaving \(h\) factors. Put \(x=n/\prod\alpha\), \(F_\alpha\)
the original extensions with that suffix, \(W_\alpha=|F_\alpha|\);
define \(W^+_\alpha\) similarly. Consider nodes with \(h\ge1\) and
positive original weight; \(x\ge Y\). For every extension in either shell
write \(p_h\) for its next (largest unfinished) prime, including \(q\)
at the root. Uniformly,
\[
 p_h>x^{.94},\qquad \prod_{j<h}p_j < x^{.06}.
 \tag{1}
\]
Indeed away from the root, endpoint spacing bounds the log of the
lower product by \(\log p_h/19 + r\log(1+\eta)\). Meanwhile the full
residual log is \(\log x+O(1)\), so \(\log p_h\ge(.95-o(1))\log x\).
At the root, \(m=n^{o(1)}\) and \(q=n^{1-o(1)}\). In particular, a
possible child bin at a node is disjoint from **every** lower bin of
**every** completion, not just from the smaller primes of its own tuple.
Each descendant carrier contains exactly the chosen child in this high
window. By induction from the root, every target containing all primes of
a valid suffix has that suffix in their intended ranks.

In a prephase cell whose smallest occupied bin has endpoint \(A\), take
the dyadic batch length
\[
       b(x,A)=2^{\lfloor\log_2(.85\log x/\log A)\rfloor}.
\]
The pivot is lower than the missing child, so \(b\ge1\). These lengths
are within the global cap and, crucially, **nested down each branch**.
For a pivot of rank \(i<h\) in any completion in either shell,
\[
                    \frac1{b(x,A)}\le\frac{5/2}{20^{\,h-i}}.       \tag{2}
\]
At a nonroot, \(20^{h-i}\log A\le\log p_h\le\log x+O(1)\);
dyadic rounding gives \(b>.425\log x/\log A\), so the uniform slack
down to \(.4\) suffices. At the root,
\(20^{k-i}\log A\le20\log Z=o(\log n)\); this last-gap check is
necessary, not a consequence merely of \(q>n^{2/3}\).

## 3. Real moves, including arbitrary Shortener replies

Use the [tagged protection rule](../a1-lower/round-02-power-lower.md)
and [deferred-pass half-draft](../a1-lower/round-01-fiber-draft.md),
now on these adaptive nodes. Take the tag prime \(\ell=2\) if Prolonger
starts. Against a first Shortener integer \(y\), take the least prime
\(\ell\nmid y\); the primorial up to \(2\log n\) exceeds \(n\) eventually,
so \(\ell\le2\log n<Y\). The root opener \(\ell^k\) is incomparable with
\(y\). Treat \(y\) also as an extra root prephase reply.

* Open the node with \(\ell^h\prod\alpha\). A leaf thus plays the exact
  target. Any prospective move dividing an earlier move is already
  protected: mark a virtual claim, paired with a virtual Shortener pass.
  Continue the **same local engine** immediately through virtual claims
  until it produces an actual move or exhausts; never suspend an open
  child between a virtual pass and its next indicated action.
* Before drafting a child, process the nonempty projections onto lower
  primes **omitting the next prime** of original extensions. To form a
  cell, fix the suffix, the other projected primes, the smallest occupied
  bin, and the aligned block of \(b(x,A)\) primes in that bin. Merge
  identical cells even if their pivots have different ranks in different
  extensions. Order cells by the single priority queue in §4.
* With \(s\) occupied bins (including the suffix), propose \(\ell^{k-s}\)
  times the fixed product times the product of **all** members \(a\)
  of the block whose skinny assignment \(e(a)\) has an original completion
  and contains no earlier recorded prohibition. Skip an empty block.
  The occupancy count is the number of bins, not the number of factors
  in the fat product. Every such carrier fits: outside the suffix its
  base has log at most \(.85\log x+b\log(1+\eta)+.06\log x\) by (1).
  The remaining tag costs \(k\log\ell=o(\log Y)\) and \(b\eta=o(1)\).
  Skinny proper openers also fit, since \(x\ge Y\).
* After the prephase, abandon pre-spoiled children and children whose
  thin suffix contains a recorded prohibition. Open the highest local
  guaranteed value among the remaining virgins. Immediately answer a
  threat to an open unfinished child there; abandon a threatened virgin;
  use other free turns to open a virgin or advance an open child. An
  inactive child does not receive a pass just because its parent played
  elsewhere: insert the local pass only when giving that child another
  Prolonger move without an intervening routed attack.

**Why these are legal and one reply cannot run through multiple games.**
An earlier Prolonger carrier cannot properly divide a new one. Containment
of its occupied bins would be necessary; strict containment reverses tag
exponents. For equal bin supports at one node, differing fixed primes or
disjoint pivot blocks rule out divisibility, and a cell is processed once.
A node prephase omits its whole high window, whereas a descendant contains
its fixed child there. At a first branching divergence each carrier
contains its own child and no other prime in the common high window, even
when both children belong to the same bin. The node opener itself has
only its suffix. These comparisons cover every pair of nodes.

Now consider a legal Shortener integer potentially **dividing** a future
carrier (the reverse direction is free protection). Its non-tag part must
be squarefree with modeled primes, at most one per bin except possibly
in its smallest occupied bin. A pure tag power is harmless after the
root opener: if it could divide a future proposal it already divides
that opener. Route from the root downward. A relevant reply containing
a prime in a node's high child window can hurt only the child it names:
a prephase carrier has none there, a descendant has exactly its own
choice there. If it contains two there or the value is not a child,
it cannot hurt a descendant. During prephase charge the one child as
spoiled; during the draft route to it or discard its virgin value.
Thus whenever a reply reaches a node it contains the fixed suffix.
If nothing else is present, it cannot harm a future carrier: a tag small
enough for that purpose already divides the node opener along with
the suffix.

For residual primes but no named child, their fixed values, smallest
bin and aligned block identify at most **one** prephase cell. Repeated
pivot primes in distinct blocks cannot together divide a later carrier,
because lower nodes' blocks are nested. If the cell is still unprocessed,
forbid one skinny assignment (suffix, fixed primes, any one attacking
pivot prime). No later viable carrier can contain the whole attack:
if its pivot is still this bin that alternative is now forbidden, and
if its pivot is a different smaller bin every skinny in it contains the
forbidden fixed assignment. If the old cell already closed, suppose a
future viable carrier contained the attack. Each attacking pivot prime
separately had a positive prohibition-free extension in the old cell:
use the future skinny with that pivot, or any viable skinny if the future
pivot is smaller. Positivity is for the original family and prohibitions
only increase. All attacking pivot primes therefore appeared **together**
in the old carrier, whose tag was at least that of the future carrier.
The attack would have divided a prior move, even if the old protection
was virtual, contradicting legality. This also excludes damage from an
absent or empty old cell. Apart from already paid prohibitions, there
is consequently no shared harmful move after a prephase. An exact leaf
credited by virtual protection divides an actual earlier move; as it
exceeds \(n/2\) that move was the very same target.

## 4. Charging when the same prime has several possible ranks

Work conditionally at the node, with an arbitrary schedule of local
Shortener replies or passes. For an inherited skinny prohibition \(e\)
not contained in \(\alpha\), give it the price
\[
 P_h(\alpha,e)=\sum_{\substack{t\in F_\alpha\\e\subseteq t}}
           2^{-(h-i+1)}\lambda^{i-1},\qquad
 i=i(t,e)=\min\{j\le h:p_j\in e\}.
\]
This is a sum **over extensions**; assigning the projection a single
fixed rank would be wrong. During a prephase the priority of a cell is
\[
 V(C)=\max_{a\in C}\ \sum_{\substack{t\in F_\alpha\\e(a)\subseteq t}}
                         2^{-(h-i)}\lambda^{i-1}.
\]
This prices a new prohibition at the child level before half-drafting;
its pivot omits the child and \(i<h\). A reply to an actual prephase
move that forbids a not-yet-processed cell has price at most the
just-processed priority. Virtual moves need not pay a reply. A reply
immediately after the opener (two available at the root for Shortener
first) costs \(O(x/Y)\) if it forbids a skinny: fixing even one residual
prime leaves at most \(x/Y\) other integer products.

For the maximizing \(a\) of a cell, replace it in each original
completion by every block member. This injects pairs (completion,
replacement) into \(F^+_\alpha\) **within that cell**; it preserves ranks,
bin gaps and all fixed primes. Divide by \(b(x,A)\). A given expanded
target can be counted for several possible projections, but for each
subset of its actual lower ranks there is only one cell and one preimage.
There are \(2^{h-i-1}\) subsets with smallest rank \(i\). Thus, by (2),
\[
 \sum_C V(C)\ \le\
 W^+_\alpha\sum_{i<h}2^{h-i-1}\frac{5/2}{20^{h-i}}\,
                         2^{-(h-i)}\lambda^{i-1}
 \ \le\ \frac5{28}\lambda^{h-1}W^+_\alpha .
\]
The last factor is \((5/4)\sum_{d\ge1}(20\lambda)^{-d}=5/28\).
For early child spoilage, each positive cell admits a **distinct** skinny
lower product \(\le x^{.06}\) by (1) and unique factorization. There
are at most \(x^{.06}+O(1)\) early replies. A single named child has
weight at most \(x/p_h\le x^{.06}\). The total early-spoilage error is
therefore \(O(x^{.12})\), not a product of ambient bin populations.

We prove the local lower value
\[
       \lambda^hW_\alpha-\sum_{\rm inherited\ e}P_h(\alpha,e)-E_\alpha
\]
for opened nodes whose suffix contains no prohibition. At a leaf count
the distinct actual target. At a parent take the positive parts of
the child lower bounds and half-draft. The opened values total at least
half the eligible sum: pair every abandoned virgin with a distinct
earlier opening of at least its value; an attack on an open child gets
its required local response, so each open game completes. A prohibition
with \(i<h\) splits targetwise over children; multiplying the child
prices by \(1/2\) gives exactly the parent price. If \(i=h\) it completes
on the child opener, so losing that entire child costs precisely the
same parent coefficient after the half-draft. For new prohibitions the
priority bound is before this half factor. The retained main coefficient is
\[
        (1-5/28)/2=23/56>2/5=\lambda .
\]
We may thus take \(E_{\rm leaf}=0\) and
\[
 E_\alpha=\sum_p E_{\alpha p}
       +O\big(W^+_\alpha-W_\alpha+x/Y+x^{.12}\big),
\]
giving up discounts on errors. At a fixed depth each expanded target
has a unique sorted suffix, so all shell error sums to
\(O(k(\eta n+1))\). Across all nonleaf nodes the suffix products are
distinct positive integers \(s\le n\) and \(x=n/s\ge Y\).
Therefore the geometry errors total \(O(n(1+\log n)/Y^{.88})\).
Both errors are \(o(n/\log n)\). At the root there is no inherited
damage, proving the theorem by §1.

## What is, and is not, exact

With length \(T\) of available log-log prime scale, fixed minimum gap
\(g\), and price \(\lambda\) per actual prime, the *certificate's*
continuum hard-rod partition sum is
\[
 \sum_{j\ge0}\lambda^j\frac{(T-(j-1)g)_+^j}{j!}
       = \exp((b+o(1))T),\qquad b\,e^{gb}=\lambda .
\]
Use Stirling and maximize the summand at density
\(b/(1+gb)\); there are \(O(T)\) nonzero terms (the empty term is one).
This exact pressure is for the separated-target count with fixed
per-prime discount. It is **not** a limiting minimax theorem about the
whole divisibility game. The new entropy of *where* the occupied primes
occur is what was missing from the obligatory-band ceiling \(1/(2e)\).
