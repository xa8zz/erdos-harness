# Pay the clone rate and a second guard on the same physical turn

In a regular fixed-window type, Prolonger can keep its original
scalar \(B/(B+1)\) payout and simultaneously protect one of the following:

1. one-half of every proper cylinder test (additive \(o(M)\) error);
2. for a prespecified projection, the **free-side clone rate** on
   almost every row, in the summed-deficit sense below.

Here \(M=\prod_i m_i\) is the number of raw slots of this type in
the fixed-ratio prime pools, \(B=\prod k_i\) is its integer optimal
box, and the scalar stakes are frozen when the stage starts.
Neither conclusion asks for a second turn or an initially
uncorrelated stock. The earlier nontransverse guard preparation and
the transverse-type hypotheses are those of the
[physical weighted window](../continuum-transverse.md).

## An arbitrary anchor has only \(o(M)\) failed top-ups

Partition the stage's eligible slots into \(J\) buckets according to
their actual primary weights; for example take intervals of width
\(w_{\max}/J\). When S hits a bucket, route P's next service to it.
Choose **any** remaining live anchor there, using the secondary
objective. Take a full legal \(B\)-corner box of live cells of this
bucket containing that anchor, if one exists. Otherwise take the
anchor singly. An additional free service may use any nonempty
bucket. As usual one may down a legal slot by a maximal extension;
other same-stage downward captures are favorable. One unmatched hit
per finished bucket costs at most \(J\) slots.

Fix a bucket and let \(F\) be its complete set of failed anchors;
it is selected by the entire history. If \(|F|\ge\kappa M\), the
multipartite box argument gives a positive density of full boxes
with all corners in \(F\). The earlier-stage nontransverse cylinder
substitutions still apply: a corner in \(F\) was eligible at the
start and has all its proper transverse faces down; an arbitrary
corner indicator misses a coordinate of each earlier nontransverse
face. Insert the latter from larger down to smaller as in the
weighted window. Those cylinder inequalities were uniform over
all proper cylinders, so using the *retrospective* set \(F\) is
legitimate. Exclude repeated labels and **all** higher-cost S
generators through this stage by the same cost-gap union bound.
At least one such box is clean apart from possible same-stage hits.

Consider the *first* failed anchor in that box. All corners were
then alive: each was taken singly by P at that time or later. In
this regular type a same-stage S divisor of the box must be a
corner. There was no such S hit at that time; a later one need not
be excluded by the density estimate. Thus this very box could have
topped up the first anchor, a contradiction. It follows that
\(|F|=o(M)\), uniformly at the fixed cutoffs. First hold \(J\)
fixed, then let \(J\) grow after the large-board limit. This is
stronger than the statement that an arbitrary dense live set
contains *some* box; it justifies choosing a specific anchor for
an unrelated purpose throughout an adaptive history.

In a bucket, each matched service pays \(B\) except for these
singleton shortfalls. Hence against a scalar \(w\) on the slots
the stage pays at least
\[
     {B\over B+1} \sum_{\rm eligible} w
        - O_B(Mw_{\max}/J)-o_J(Mw_{\max}).
\]
The original bound \(Mw_{\max}\le\sum_{\mathcal T\supset S} A_{\mathcal T}\)
lets these errors be summed over all registered microtypes and phases
without paying for nonexistent targets.

## The two secondary choices

For (1), run a one-claim Maker in each bucket. More generally let
\(\mathcal G\) be a fixed family of \([0,1]\)-tests with
\(\log(2+|\mathcal G|)=o(M)\). For each test \(g\), maintain
the debt \(S(g)-D(g)\) and the exponential price
\(\exp(\lambda[S(g)-D(g)])\). On P's anchor turn maximize
the sum of price times \(g(x)\) over live cells in this bucket.
Compare that P declaration with the next S hit in the same bucket.
The other P captures only decrease all debts and remove available
S choices. At the start of a matched pair, the priced gain of the
next S hit is at most the priced gain of the anchor. Thus the sum
of prices after the pair rises by at most a factor
\(1+O(\lambda^2)\), by the ordinary bounded-increment exponential
inequality for the two declared actions. Out-of-turn P collateral
is coordinatewise favorable. There is at most one unmatched opening
per bucket. With \(\lambda\to0\) and
\(\log(2+|\mathcal G|)/(\lambda M)\to0\), the positive debt for
any test is \(o_J(M)\). This yields \(D(g)\ge\tfrac12\sum_{\rm elig}g-o(M)\).
The proper-cylinder family has log cardinality
\(O_K(M/\min_i m_i)=o(M)\). This is a half rate, **not** the full
clone rate on arbitrary history-selected cylinders.

For (2), a row \(u\) fixes the coordinates outside \(Y\), with
\(b_Y=\prod_{i\in Y} k_i\). When S hits row \(u\), choose any
remaining anchor in that very row and primary bucket. If successful,
its box captures \(b_Y\) there and \(B\) globally. A row×bucket
which S exhausts has at most one unmatched hit. For a row×bucket
\(A\), writing \(f_A\) for its singleton failures,
\[
   D_A\ \ge\ b_Y(S_A-1)-(b_Y-1)f_A.
\]
With \(R\) raw rows, \(JR=o_J(M)\) if a free dimension grows.
Thus
\[
  \sum_A\left({b_Y\over1+b_Y}|{\rm eligible}\cap A|-D_A\right)_+
   =o_J(M).
\]
The same-bucket payment after a row has become empty can still be
made anywhere in that bucket. Alternatively retire the whole
row×bucket when no box visits it, then retire an entire bucket
only when no box remains. Its failed cells still contain no
retrospectively clean box: at the earliest *mark* all such cells
were physically live, even if S took some of them later. Finish
any retired live singles before the next stage.
`row_checks.py` exhausts 345,792 finite two-color histories of
this version. There is no relative lower bound in rows with a
vanishing eligible fraction. One designated projection per type
is supported, not arbitrary incomparable projections simultaneously.

## Why this matters for joint donors

On every Hamming-option-only type, choose (1) whenever it carries
primary scalar stakes. Irregular types which carry no primary
clone claim may use the ordinary single-claim cylinder policy.
This gives half-cylinder lower bounds on **all** earlier option
projections while still paying the common true scalar target ledger
of the regular window. In a bounded prospective Hamming donor,
insert its actual earlier projections from larger to smaller.
Conditioning on outside labels turns every remaining incomparable
predicate into a proper cylinder of the face being removed. All
proper faces are explicitly present, so eligibility is redundant
at that substitution. Each step costs at most a factor two and
the fixed errors are \(o(1)\). Thus a fixed positive fraction
of the full product stock has every strictly lower mask down.
Repeated-label multiplicity faces of the **dedicated** boxes are
covered by the older nontransverse preparation. The point is
simultaneity with the paid scalar portfolio, not a stronger
standalone Maker density than the earlier empty-board burst.

On disjoint regular mixed types \(Hz\), option (2) gives a different
conditional guarantee; see [the selector tranche](mixed-selectors.md).
The retrospective higher-cost union bound here samples **independent
Cartesian prime-label choices** as in the fixed window. In a packet
realization with correlated repeats, the cost of a repeated face
need not bound its incidence: proper-footprint protection and a
through-epoch bound on all remaining full-footprint compound
spoilers would be needed instead. A current-live-set top-box oracle
alone does not imply the retrospective property.
No theorem above upper-bounds the aggregate signed stake of all
other completions of a physical marked slot. An adaptive ordering
alone does not overcome that condition.
