# Sparse linear packs: what survives a change of fixed support?

**Positive local use.** Fix one projection skeleton \(f\) and a fine bin
of \(m\) labels. Assume singleton carriers for the viable \(fp_i\) are
protected with tag exponents dominating the future pack tags. Take a
linear family of \(k\)-label candidates (distinct members meet in at
most one label), organized in designated pairs. Then a Shortener reply
dividing a candidate and containing at least two pivot labels can spoil
at most **one candidate at this skeleton**. A reply with at most one
pivot label and nonpivot part dividing \(f\) is already stopped by
singleton protection, provided its tag can divide the prospective
pack. Subject to the usual capacity, antichain and turn-order conditions,
Prolonger can secure at least one candidate of every designated pair:
respond at its mate if the first was spoiled while the pair was virgin;
use a free turn to open an unserved pair. One initial attack also works
if immediately answered at its mate.

If every set of at least \(\delta m\) labels contains *both* candidates
of some designated pair, every such set then contains a protected pack.
Greedy removal packs all but fewer than \(\delta m\) labels from any
eligible set using these candidates. For bin-invariant weights, exchange
across the whole fine bin bounds the missed original weight by a
\(\delta\) fraction of the corresponding enlarged-shell group weight.
This can be useful when a future fixed support is free to choose its
pack among those already guarded at all relevant ancestors.

**Obstruction 1: wrong direction of containment.** A set of live
labels *containing* a guarded pack does not imply that an arbitrary
attacking subset is *contained* in a guarded pack. On \(n=100000\)
take labels \(3,5,7,11,13,17\), with paired candidate 2-sets
\[
 (7\cdot11,13\cdot17),\quad(3\cdot13,5\cdot17),\quad
 (3\cdot7,5\cdot11).
\]
Every five-label set contains both members of some pair. Protect each
singleton using \(4p\), and the first candidate of each pair using
twice its product. The five-set \(\{3,5,7,11,13\}\) contains
protected candidates, but no candidate contains \(\{3,5\}\).
After \(8\cdot401\), the legal attack \(15\) blocks the previously
legal descendant carrier \(401\cdot15\). These are actual integers;
unrelated legal prime replies can separate the Prolonger moves.
Covering the entire two-shadow of an \(m\)-set with guards of capacity
\(k\) needs at least \(\binom m2/\binom k2\) guards. The sparse
reservoir has a different, useful guarantee.

**Obstruction 2: simultaneously compatible coatoms.** On \(n=10000\),
\((30,606)\) is a legal history. The base pack \(2\cdot3\) was
protected by 30, and both \(101\cdot13\cdot2\) and
\(101\cdot13\cdot3\) remain legal. Their joint carrier
\(101\cdot13\cdot2\cdot3=7878\) is dead: \(606=101\cdot2\cdot3\)
divides it. Protection missing *both* fixed factors need not protect
the same pair through the proper fixed support 101. A sufficient
hereditary condition is to have a guard containing the same pack
at **each** maximal proper fixed support that a later attack may omit,
with dominating tag exponents. Per-support existence does not give
this intersection. Indeed the union of **any two perfect matchings**
on a common finite list of candidates consists of even cycles and
doubled edges. Its two color classes are disjoint, yet each contains
a member of *every* matched pair in both matchings. Thus arbitrary
independent one-of-each-pair certificates are compatible with empty
intersection. This is a logical obstruction to that proof, not a
claim that Shortener forces these choices against coordinated play.

**Setup cost has real \(k,\delta\) dependence.** Suppose there are
\(e\) designated pairs as above. Include labels independently with
probability \(p>\delta\), and then delete one label for every wholly
included paired union. Each union has size at least \(2k-1\).
The result contains no whole pair and has expected size at least
\(pm-ep^{2k-1}\). Consequently
\[
       e\ \ge\ (p-\delta)m/p^{2k-1}.
\]
For \(\delta\le1/2,\ k\ge2\), take
\(p=(2k-1)\delta/(2k-2)\): the implicit multiplier in \(O_{k,\delta}(m)\)
is at least of order \(\delta^{-(2k-2)}/k\).
Setup could still be cheap in a genuinely neutral postphase, but is
not automatically the \(O(m/k)\) per-group price in a live priority
queue. No new asymptotic exponent follows from the reservoir alone.

`python check_reservoir.py` checks density, actual legality, the separate
composite-prefix example, and the disjoint two-matching witnesses.

## The \(m\log^2m\) upgrade and an explicit cross-support reply

The upgrade **does** permit intersection protection for a bounded
number of already-known contexts, provided the next context is clean
enough when its matching is chosen. Let \(E\) have \(M=m\log^2m\)
candidate packs and suppose every admissible label set starts with
at least \(\rho_0M\) candidates. At each context, include among the
tests every such set intersected with the protected packs at up to
\(b-1\) earlier contexts, for a fixed \(b\). Suppose the preceding
induction gives \(\rho_j M\) packs in every \(j\)-way test and
fewer than \(\rho_{b-1}M/2\) packs are pre-spoiled at the new context
before making its matching. Ignore pre-spoiled candidates and pair
the rest uniformly at random, leaving at most one unpaired.

For a test of remaining size \(t\), expose the partners of at least
\(\lfloor t/4\rfloor\) yet-unexposed test vertices. At each reveal
the conditional probability of a partner in the test is
\(\ge (t/2-O(1))/M\). A binomial Chernoff bound gives
\(\Omega(t^2/M)\) internal pairs except with probability
\(\exp(-\Omega(t^2/M))\). A union bound handles \(2^m n^{O(b)}\)
tests when \(m\gg\log n\) and all \(\rho_j\) are fixed positive
constants. Choose a good matching *after* observing previous
outcomes; securing one per matched pair preserves
\(\rho_{j+1}M\) in all new intersections for
\(\rho_{j+1}=c\rho_j^2\) with a sufficiently small constant \(c>0\).
This answers the disjoint-coloring objection for *clean sequential*
contexts. It does not establish that cleanliness in the simultaneous
arithmetic game, nor a uniform bound at unbounded depth.

**Why the entry assumption is substantive.** With two distinct
fixed primes \(F=101,G=103\), use bin labels \(3,5,7,11,13,17\)
on \(n=4{,}000{,}000\), and condition on prior singleton guards
\(4Fp,4Gp\). During a phase in which Prolonger secures one candidate
\(\{p,q\}\) by the prefix-only carrier \(2Fpq\), Shortener can
immediately play \(Gpq\) at the *other* fixed support. Every such
reply is legal; distinct bare uniform-rank products are incomparable,
and the previous singletons have a larger tag. After all 15 candidate
pairs, every desired \(FGpq\) is dead, although \(F\)'s tagged
reservoir secured all 15. The same one-for-one mirror works for any
uniform candidate list in this prefix-only schedule when the two
families fit. Merely increasing \(M\) does not bound pre-spoilage by
\(O(m)\) during an earlier \(M\)-turn reserve phase. This is not
an upper bound against Prolonger: direct joint guards involving
both \(F,G\), per-turn multi-candidate claims, or coordinated
responsive stages can evade the mirror and need their own accounting.
