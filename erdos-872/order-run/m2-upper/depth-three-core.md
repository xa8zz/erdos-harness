# A depth-three off-target guard has an extensive Milnor price

**Conditional theorem on a real fiber, not a full-board exponent.**
Fix an outer prime \(p>\sqrt N\), \(Q=\lfloor N/p\rfloor\), and two
smaller primes \(a,b\). In the frozen core consider the following
downset, intersected with \([1,Q]\):
\[
    \{1,a,b\}\ \cup\ \{h,ha,hb:h\in H\},
\]
with the **optional, unscored carrier \(ab\)**. All entries are distinct
squarefree monomials. The \(h\)'s are large mutually incompatible
primes, and \(hab>Q\). Give row \(h\) nonnegative weights \(w_h,s_h,t_h\)
on \(h,ha,hb\); leave the shared vertices initially unweighted.
In the original board the two scored columns are \(pha,phb\):
**neither is divisible by \(ab\)**. Let
\[
 W=\max_h(w_h+s_h+t_h),\quad B_0=\sum_h w_h/2,\quad
 A=\sum_h s_h/2,\quad B=\sum_h t_h/2,\quad
 C=\sum_h[\max(s_h,t_h)/2+\min(s_h,t_h)/4].
\]
The two uncooled fiber **means**, with an absolute error at most \(3W\)
in each, are
\[
 m_{\rm allowed}=(B_0+C)/2,\qquad
 m_{\rm forbidden}=B_0/2+(C+\max(A,B))/4.                 \tag{1}
\]
In particular preventing the donor \(ab\) saves
\((C-\max(A,B))/4+O(W)\) even though it directly removes **no scored
column target**. For \(s_h=t_h=1\) this is \(|H|/16+O(W)\). This is
different from the static pair coupon for targets divisible by \(ab\).

**Row calculation.** When the shared labels have been resolved, every
undisturbed row is a disjoint star with bottom \(h\) and its remaining
weighted leaves. Its mean is \(w_h/2\) for no leaves,
\(w_h/2+s_h/2\) for just column \(a\), and
\(w_h/2+\max(s_h,t_h)/2+\min(s_h,t_h)/4\) for both. With two leaves,
the minimizing root choice pays 0. The maximizing choice takes the
heavier leaf and bottom; the other isolated leaf has mean and temperature
\(\min(s_h,t_h)/2\). The stated root mean is at least that temperature,
so at the root freezing point that option is cooled to its mean.
The zero- and one-leaf statements follow directly.

**Compression lemma.** Replace the entire population of rows by terminal
payoffs \(B_0,\ B_0+A,\ B_0+B,\ B_0+C\) depending on which small primes
are put in \(D\), after the outer root 1 has gone to \(D\). An opening
root deletion still pays zero. The resulting finite macro game has
nonnegative initiative: a player may mark any currently available
own-side label; the four terminal payments are monotone in the two
labels. Directly, once one small label has been claimed, the remaining
switch has upper and lower options \(B_0+C\) and the single-column
payment, in that order. Opening with neither small label is dominated
by claiming one.

To compare means, play \(J\) disjoint copies. Each side can insist on
macro play using its optimal strategy in the sum of the finite macro
games, with the opponent's row-only actions treated as passes.
A physical P move in a row can claim at most one *new* small label;
its projected shared option is legal. Physical S row-only actions
claim no shared label. Both sides can play one-sided, nonendpoint
choices if desired by endpoint dominance; a macro claim of a small
label or of the allowed donor is available without needing a particular
row. Nonnegative initiative makes an adversarial pass harmless. Until
the shared choices resolve, the side insisting on macro play makes at
most \(3J\) moving turns (root and two labels per copy). It need not play
the now irrelevant guard after both labels resolve. The other side has
at most \(3J+1\) actual turns; each can disturb **one** row beyond its
projected shared effect. On all untouched rows, the joining/splitting
has finished and the Hanner means add, with a single error bounded by
the largest row temperature, at most \(W\). Each disturbed row, including
anything already banked, costs at most \(W\) error. Take \(J\to\infty\);
the actual and macro means differ by at most \(3W\). The argument is
two-sided; it is not an assumption that both players cooperate in the
core phase. An opponent breaking a tie by taking only the root for P
is an inferior opening to taking a small label, not a privileged pass.

**Macro thermograph.** With \(ab\) allowed P can take both columns at
once. The superior left option at the root freezing point is \(B_0+C\),
the right option zero. Without \(ab\), the better single-column opening
leaves a switch with mean \(B_0+(C+\max(A,B))/2\) and temperature
\((C-\max(A,B))/2\). The unweighted root mean in (1) is at least that
temperature since \(C\le A+B\le2\max(A,B)\). The other single-column
opening is pointwise no better (at high tax it has lower mean; at lower
tax its right stop is lower or equal). This proves (1).

**Arithmetic and the unweighted version.** One may use \(a=3,b=5\) and
as many distinct \(h\in(Q/6,Q/5]\) as needed: both leaves are actual
upper-half cofactors, no two high primes coexist, and \(15h>Q\).
Putting weight one on *all* vertices sets \(w_h=1\) and adds at most
four units of shared-vertex score. The allowed-minus-forbidden gap is
at least \(|H|/16-18-3\): the row comparison costs at most \(3W=9\)
per position and the unweighted forbidden position adds only three
shared vertices. Thus (1) is not an artifact of choosing an arbitrary
signed or highly nonuniform score. In the upper-target-only version
the corresponding lower saving is \(|H|/16-12\).

**Why this is not yet a bound on \(L\).** These are conditional downset
inputs to the common-core operator, not downsets Shortener can force
against all Prolongers. Just splitting a large homogeneous column bin
into pairs is invalid: other pairs may still provide legal crossing
carriers. At fixed gap a sparse [reserve](reserve-and-endpoints.md)
resists such fragmentation. Converting (1) to pressure requires actual
conditional concentration onto a few balanced columns, or another
proof forcing a large co-occurrence deficit. No prevalence is proved.

**Two-column projection on an ambient board.** For the payoff *restricted
to the indicated rows*, other unscored integers in the frozen downset
do not invalidate this calculation. Every S option that directly kills
a column target is a divisor of \(ha\) or \(hb\), hence is in the
displayed small/row poset. Any P donor can contain at most one high
row; it can preempt both small columns in one move only if \(ab\)
is allowed. If both small slots are live and \(ab\) is permitted, such
a joint option exists: a local ideal claim of \(ab\), or a maximal
extension. After the shared labels resolve, any extra P option touching
a row can take at most one of its two weighted leaves since \(hab>Q\);
its projected option is dominated by taking an available weighted leaf
when there is one. Root and row choices in the projected strategy are
legal as one-sided claims. Unscored choices with no shared or row
effect are passes. This extends the *restricted-payoff* result, not
the unweighted formula on a larger board carrying additional scores.

**A genuine simultaneous guard credit.** Suppose a collection of such
cofactor-specific, disjoint prime-fiber bills has a certified drop
\(c_i\ge0\) from denying each designated exterior guard \(d_i\),
*uniformly* in the other decisions. At a core turn suppose the \(d_i\)
are live minima with pairwise disjoint prime supports and
\(d_i\ge N^\epsilon\). S can force a total drop at least
\(\sum_i c_i/(1+\lfloor1/\epsilon\rfloor)\) from a Shortener-first
sweep: choose the remaining guard of largest \(c_i\). Each opposing
maximum preempts at most \(\lfloor1/\epsilon\rfloor\) such guards,
each then no more valuable than the preceding seizure. This uses
*relative carrier credits* as the weights, even though no weighted
target need be divisible by a guard. For an additional initial P
turn deduct the largest possible unmatched preemption. Without
uniform simultaneous drops or without enough still-live guards, the
sum is invalid; the unresolved job is to prove those hypotheses on
a positive fraction of the full-board log-pressure.

**A failed global simplification.** Neither additivity nor even ordinary
submodularity of the frozen-core mean is available. Write
\(A_0=\{1,2,3,4,6,8,16\}\). With all weights 1 and \(Q=16\), the four
means for \(A_0,A_0\cup\{9\},A_0\cup\{12\},A_0\cup\{9,12\}\) are
\(3,25/8,7/2,15/4\): joint increment exceeds the sum by \(1/8\).
The interaction is zero on every smaller quotient and persists with
positive sign in the *actual sum* of prime fibers (e.g. \(+1/4\)
at \(N=997,Y=17,p>N/Y\)). `core_mean.py` constructs the exact
piecewise-rational thermographs, not an approximate temperature mesh,
and replays four actual P-maximum/S-core-minimum histories reaching all
four indicated core statuses. The quoted sum is the virgin-fiber
functional, not a claim that early touched fibers were undisturbed.
It also solves a small carrier-projection core relaxation; those finite
values are diagnostics, not exponents or full-board minimax values.
