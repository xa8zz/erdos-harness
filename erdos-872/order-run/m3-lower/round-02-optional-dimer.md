# Optional two-prime clusters in the nonnested certificate

**Structural lower certificate; no new rounded numerical exponent claimed here.**
An ordinary single-prime step and a near-square paired step can occur in
the same target family, with one final draft rather than an independent
cost for choosing which pattern to play. The terminal comparison below
shows that the resulting certificate pressure is strictly larger than
the ordinary-only pressure for the same finite state law. Neither
pressure is asserted to be the exponent of the whole game. This extends
[the nonnested game strategy](round-02-overlap.md), including its
virtual-pass convention, using [the weighted matching
draft](round-02-paired-draft.md).

## Target state and inherited coefficients

Fix the final total number of small primes by pigeonhole (after the ascending mass count). A prefix is divided into stages: initial singleton, ordinary singleton, or dimer of two nearly equal adjacent log sizes. For a prefix of length j, write its positive main value W, S=sum of its bin-log endpoints s_i, and per-target inherited prohibition coefficient P_{j,i}, where i is the smallest residual rank in a skinny prohibition. The coefficient is multiplied by the count of original targets containing the full prohibition, including its fixed suffix. Initialize W=1/2, P_{1,1}=1/2. Define

    Q_{j,i}=2^(j-i+1) P_{j,i},  E=sum_i Q_{j,i} s_i,
    u=SW/E, y=log(E/W), z=E/(W s_j).

Initially Q=1, E=s_1, u=1/2, z=2. All lower inherited coefficients halve when appending either type of stage, irrespective of whether a prohibition also specifies one or more of the newly appended high primes. A prohibition with no lower residual prime (high-only) is assigned W/2 per target, for either type. Thus the Q update is:

* ordinary: old Q unchanged, new Q=W;
* dimer: old Q doubled, first new Q=2W, second new Q=W.

Prices depend on bin labels, not on the identity of a prime within its fine bin. If a prohibition's high-only part deletes a whole child, use the stated high-only price; if it also has lower primes, its price is the lower inherited coefficient divided by two. Multiple overlapping prohibitions are conservatively summed.

Ordinary transition with next log s, t=E/(Ws), K=13/8, T=6/5:

    v=1/2-Kt/[4(1+tu)],  a<=t<=T,
    W'=vW, E'=E+Ws, S'=S+s,
    u'=v(1+tu)/(1+t), y'-y=log((1+t)/(tv)).

This is precisely the overlap recurrence, now with effective debt E. For a dimer, choose a small fixed tau>0 (e.g. tau=.001), t=E/(W s_B) in [tau,2tau], and r=s_C/s_B in [1+ut/4,1+ut/2]. Set c=1/10 and

    W'=cW, E'=2E+2W s_B+W s_C, S'=S+s_B+s_C,
    u'=c(tu+1+r)/(2t+2+r),
    y'-y=log((2+(2+r)/t)/c).

On ordinary steps 1/80<=v<=1/2, u' >=1/176, u'<=1/2 if 0<u<=1/2. The dimer update lies in the same interval. Consequently z=(S/s_j)/u is bounded: for an ordinary stage S/s_j=1+tu<=1.6, dimer S/s_C=(tu+1+r)/r<=2.01. Both types keep z>=2. Ordinary gaps s_new/s_prev>=2/T; dimer starts with gap z/t>=2/(2tau) and has adjacent high ratio very near one. This distinguishes the parsing of every target by bin labels alone. No intermediate W at the first dimer high is needed; the P,Q entries are determined at the end of that stage. Append mandatory singleton q at the root with weight .49W (ordinary price update): relative debt E/(W log q)=z s_last/log q=o(1).

## Common node geometry and scheduler

At a suffix node alpha, the same remaining rank count h can have different types across target extensions. Let x=n/prod(alpha). For an ordinary extension the largest unfinished log is >=(.625-o(1))log x and all other logs sum <=(.375+o(1))log x. For a dimer extension, write S for its lower-tail sum. Its two high logs s_B,s_C satisfy S/s_B=ut and r-1 in [ut/4,ut/2]. Their fractions of total log are in [.49,.5-epsilon] uniformly for a fixed epsilon>0 (using u>=1/176,t>=tau). Their tail log fraction is O(tau). All modeled high labels are therefore disjoint from all modeled lower labels at this node. Ordinary and dimer high windows are mutually disjoint. The type is not selected by an extra draft. Descending through an ordinary high fixes one prime, descending through a full dimer fixes the two largest primes, and the remaining prefix is uniquely identified in every extension containing that suffix.

At each open node use these consecutive phases:

1. Shared lower prephase: all nonempty lower projections of original extensions of BOTH types (omit the ordinary high or both dimer highs), with the overlap windows from `round-02-overlap.md`. All group priorities are targetwise sums of P_child,i, where child prefix length is h-1 or h-2 according to the extension's type. An attack naming an ordinary high spoils that virgin child; one naming a dimer high spoils that macro label; two dimer highs in different bins spoil a full class; two in the same bin can forbid only that matching edge. An attack with O and dimer high labels cannot divide a planned carrier. Nonthreatening replies can be ignored or conservatively charged to one applicable class.
2. Dimer singleton phase: all dimer high labels (from both high positions) are vertices. Pair fixed adjacent members within each globally retained fine bin, dropping odd final member at bin trimming. A matched pair physically carries two primes in the SAME fine bin and the singleton tag; it opens both singleton subgames virtually. Every opened label guards all its lower projections (only dimer extensions containing that label), with the half-stride cover below. A damaging one-label reply routes to that opened label, or deletes a virgin; a two-label same-bin reply can forbid only its prescribed edge; a two-label distinct-bin reply can spoil a future full class, but cannot damage a singleton guard or pair opener. Such a spoil does not prevent the free engine from opening the next vertex. Ordinary high attacks during this phase are early spoils. Execute each local guard completely, with immediate virtual continuation and deferred passes; bank vertex weight at opening, not a claimed exact target score.
3. Common final draft: ordinary high children and full dimer classes (two exact high values, both opened during phase 2) are in ONE virgin pool. Each has its recursive lower-prefix guarantee conditional on all inherited/new lower prohibitions. Abandon spoiled or ineligible classes. A damaging reply naming an ordinary high is unique; a damaging reply naming both dimer highs names a unique full class; a reply naming only one dimer high is neutral by its completed singleton guard (or no eligible target contains it). Missing-high attacks are neutral by shared guard. Thus one half-draft obtains half the sum of positive class values, not an additional pattern selection factor. Open and exhaust the recursively selected subgames, routing a threat to an open local engine even if inside it a virgin subchild is abandoned. A virtual full class opener or exact leaf has a physical witness as usual.

Early errors: shared phase census O(x^.38); dimer singleton phase census O(x^(.5+delta_tail)) from distinct products of one high and lower projection, with bounded window multiplicity. Ordinary child mass <=x^.38, dimer singleton mass <=x^.51, full dimer class mass <=x^delta_tail. Thus earlier high spoils/edge bans have O(x^(1-epsilon0)) total cost (e.g. exponent .9 with small tau). A full dimer pair attack during phase 2 may be a full-class spoil even if a singleton is already opened; it is not a second virgin event. Opener-extra lower bans in a singleton guard cost O(x/(pY)); summing over labels uses reciprocal sums. Across suffix nodes the old O(n log n/Y^epsilon0) argument still applies; for extra reciprocal sums use O(log n), harmless. Shell differences at most O(k eta n+k).

## Window containment and pair legality

Keep the two-tag vectors from overlap proof, counted by occupied fine bins, with one bin for a paired singleton carrier (even though it uses two different primes). The paired prime list is a fixed pair of adjacent positions, never an arbitrary pair of surviving positions; if one endpoint is unavailable, the other stays singleton. This restriction is crucial. An arbitrary cross-bin pair need not occur jointly in ANY target, so an ancestor may never have guarded its joint support (ghost edge). An arbitrary separated same-bin pair may straddle every ancestor window. Adjacency removes both problems.

Shared windows use width W=floor((log(n/f)-sigma)/s_top), stride D=floor(log x/(1.61 s_top))+1, same starts across fixed f. For macro singleton lower guards, use actual width with added fixed high p, starts at 1+jD and 1+jD+floor(D/2). Macro pivot is tiny, hence D is uniformly large. The gaps between starts are floor(D/2),ceil(D/2). Width is between (.49-o(1))log x/s_top and (.51+o(1))log x/s_top. It exceeds the max gap and is less than twice the min gap. Alternate colors in this finer sequence; equal-color windows cannot overlap. Every finer window fits in old shared window at base start 1+jD, since offset<=D/2 and width drops by log p/s_top >D/2 (integer floors only cost O(1), with uniform margin). If a future full class adds the other high, or descends beneath it, its width decreases by at least max finer gap-1, hence every contiguous future bundle fits an old finer window. Same-phase comparable supports have identical starts, smaller width; smaller future pivot requires only pointwise coverage. At ordinary/full-dimer recursion from a shared guard, the newly fixed high mass exceeds D-1, so old overlap containment applies.

For a reply with both matched high primes that omits some ancestor suffix, traverse to its first missing child and natural old guard. The two high primes are in the same fine bin and adjacent in the retained list; each individually has a positive original extension with the attack's fixed primes, since each belongs to an eligible label class. No earlier skinny ban can contain either of these relevant skinny projections without killing that entire label class (the pair opener itself contains no lower factors). The future pair fits within its width capacity (at least 2) and is contiguous, so the ancestral cap-drop argument puts both in one old window. Old tag dominates by strict support inclusion or prior missing child. It is illegal if the old cell closed; if it was recorded earlier, the ban kills one label. Thus no uncharged ancestral edge blocker. Earlier actual moves containing the full suffix must have been routed to its virgin class or local engine, as before. At current node the shared-prephase ghost is not relevant: attacks containing high labels are explicitly early spoils/edge bans, not lower-guard attacks. High-only attacks after singleton opening divide the physical singleton/paired witness if their tag can threaten any future carrier. Active one-label lower attacks route to its local guard; closed-cell immunity uses shared/finer containment above. A future two-label class shares only guarded singleton divisors. No extra prime is attached to exact leaves.

Pair antichain: pair opener and singleton opener have the same support count/tag; distinct prescribed pairs are disjoint, and an opened endpoint cannot enter another pair. A pair has no lower factors, whereas later local guard with one endpoint has only one high prime, so neither proper divisor direction creates a new illegal planned guard. A full target never repeats the high fine bin. Strict support inclusions for all regular windows retain the old reverse tag inequalities. A pair opener can virtually protect its two singleton openers but cannot directly score extra exact targets.

## Main accounting including inherited high-only prices

At a given macro-type part of a node let M=sum of W_lower over original macro targets. Vertex weights are sums of W_lower over targets containing that label; total 2M. Adjacent label weights a,b within a fine bin satisfy a<=b^+, b<=a^+ by swapping that high prime in each original target into enlarged shell, keeping all bin trajectory rules, shell being the only change. No target contains both matched labels (dimer logs in distinct bins). Thus sum min(a,b)>=M-E_shell for all fixed adjacent pairs. Before vertex drafting, let L be the mass removed by inherited high-only bans, early singleton deletions, and optionally early full-class spoils. Do not filter the counting family by lower bans: these are debt terms. Remaining vertex weights total 2(M-L), and min sum decreases by at most 2L. Matching potential (half vertex mass plus quarter sum min intact) gives opened vertex mass >=(M-L)+(M-E_shell-2L)/4 minus early edge penalties. A full target with neither label open has nonnegative main weight, so union bound gives main mass with BOTH labels open >= M/4-L/2-E_shell/4-edge penalties. Further early full spoils can be subtracted separately. This uses MAIN nonnegative W, not signed main-minus-debt (whose union bound is false). After common half-draft the macro main is >=M/8, less at most L/4 (so inherited high-only coefficient W_lower/2 is conservative) and half the accumulated LOWER prices. Ordinary high-only inherited bans lose at most W_lower/2 exactly as before. If an inherited prohibition contains lower primes, include its lower-level price for each target containing all its high/low fixed primes, then halve at final draft. If it has no lower primes, exclude affected targets before vertex/ordinary drafting and use W_lower/2. Overlap of bans only overcharges. New lower bans contain the opened singleton label (except shared guard bans); they are charged once at P_lower, then halve. No high main mass is counted twice as exact score: phase 2 banks only label protection, common final pool contains disjoint full target families.

For a lower pivot rank i in a prefix of length j, there are 2^(j-i) subset projections. Each cell maximizer replacement across entire bin preserves both target type and P_lower; restrict high eligibility if desired since lower replacement doesn't change it, but don't restrict by tail prohibitions. Thus after the final half, shared guard charge per target is <= (K/4) E/S_total because 2^(j-i)P_{j,i}/2=Q_{j,i}/4. Each singleton guard uses at most twice the number of windows as the shared cover (2N/D+2; same strict K margin), gives <=(2K/4) E/S_total; every macro target has two labels. Total <=(5K/4) E/S_total <=(5K/8)t W_lower. With t<=.01 this is <.011 W_lower, so c=1/10 <1/8-.011 supplies the macro main retention. Ordinary targets are absent from singleton-guard groups; their shared cost is exactly the old overlap recurrence. Thus the induction delivers sum of the type-specific W_h and inherited P_h penalties, with conservative absolute errors.

## No pattern entropy loss in renewal

Both steps start from any prefix state u in [1/176,1/2], and both may occur at the same physical node (common strategy above). For ordinary, existing tilted kernel is unchanged. Dimer has tilted kernel on potential phi:

    integral_{tau}^{2tau} integral_{1+ut/4}^{1+ut/2}
       c exp(-b log((2+(2+r)/t)/c)) phi(u') dr/r dt/t.

It is uniformly positive for continuous positive phi, since parameters are compact with interval lengths uniformly >0. Harmonic measure of two ordered high logs is ds_B/s_B ds_C/s_C=dt/t dr/r. Iterated uniform Mertens/partial summation on compact parameter intervals gives the discrete tilted sums with o(1) uniform error (the second interval length depends on first log and u but is bounded below). All transitions and final stopping depend only on bin labels. Stop below a common upper y boundary with one maximum increment margin (ordinary t truncated away from 0); additive operator is A_b+M_b. A positive potential with both kernels sum >1 gives the old stopped renewal lower mass by induction, undoing bounded phi. Pattern choices are included at every sequence step; distinct paths cannot map to same sorted prime tuple because near-equal pairs identify dimers. Terminal total prime count is O(H); pigeonhole one count loses O(H), not exponential. Append q by dyadic PNT and apply one root ordinary draft.

**Uniform errors.** A macro singleton guard has at most one extra
opening reply even when the two virtual singleton openings came from
one real pair move. Summing its bound \(O(x/(pY))\) over macro labels
costs \(O(x(1+\log n)/Y)\) per node before any optional logarithmic
coefficient majorants. The old \(Q\)'s double on macro transitions:
do **not** assume raw \(Q\le1\). The discounted prices \(P\) remain
bounded; even the crude majorant \(\sum_i Q_{h,i}=O(k2^k)\) is harmless.
Every two adjacent new ranks include a factor-\(5/3\) log growth,
so \(k<4H+O(1)\). Thus \(k^2 2^k\eta n=o(n/\log n)\) at
\(\eta=(\log n)^{-10}\); extra polynomial-log factors in
the geometry errors are absorbed by the positive powers of \(Y\).

## Why the gain is strictly above the ordinary-only pressure

Fix the ordinary law \(K=13/8,T=6/5\), including the interval
\(0<t\le T\) in its continuum operator, and the compact state
\(J=[1/176,1/2]\). Write \(A_b\) for that operator and \(M_b\) for
the dimer term displayed above, with fixed \(\tau=.001,c=.1\).
The ordinary operator has a strictly positive continuous eigenfunction
for every \(b>0\). Here is a direct check of the needed conditions.

The ordinary transition \(G(u,t)=[1/2+(u/2-13/32)t]/(1+t)\) is
Lipschitz in \(u\) with constant at most
\(\rho=T/(2(1+T))<1\). At fixed \(t\), the log of the kernel weight
has bounded \(u\)-derivative (depending on \(b\)), since \(v\ge1/80\).
The \(t^{b-1}\) singularity is integrable. On continuous functions
normalized to 1 at one state, consider positive \(f\) satisfying
\(f(u)\le e^{L|u-v|}f(v)\). This is a compact convex family by
Arzelà–Ascoli; the normalization gives a uniform positive lower
bound. For large fixed \(L\) the map
\(f\mapsto A_b f/(A_b f)(u_0)\) preserves this family: the new
log-Lipschitz constant is at most \(C_b+\rho L\). It is continuous,
so Schauder's fixed-point theorem gives the desired eigenfunction.
The eigenvalue \(\lambda(b)\) is independent of the choice: since
each positive eigenfunction is within constant factors of 1,
\(\|A_b^j1\|_\infty^{1/j}\to\lambda(b)\).

The eigenvalue is continuous on \(b>0\) by uniform dominated
convergence, tested on the positive eigenfunction at a fixed \(b\)
(the minimum and maximum one-step ratios bound \(\lambda\)).
It is strictly decreasing, since a step has \(d\ge d_{\min}>0\).
It tends to zero for large \(b\) and diverges at \(0^+\), the latter
from the uniformly positive \(v\) as \(t\downarrow0\). Let \(b_0\)
be its unique root \(\lambda(b_0)=1\); upper-side geometric summation
and the stopped lower bound (truncating \(t\) away from zero in the
strict lower case) identify this with the ordinary-only certificate
pressure. With \(f\) its positive eigenfunction,
\(M_{b_0}f\) is uniformly bounded below by a positive constant.
Consequently \((A_{b_0}+M_{b_0})f/f>1\) uniformly. The inequality
survives a small **strict increase** of \(b\) and then a sufficiently
small positive cutoff \(a\) on ordinary steps. The stopped arithmetic
extraction above applies. This comparison is to the **optimized
ordinary potential for these parameters**, not just to its previously
tested affine dual. It does not quantify a practically significant
gap, optimize all macrostages, or give a corresponding Shortener bound.

**Actual-board falsification.** `uv run --with sympy python
check_dimer_game.py` runs eight complete schedules through one mixed
node on 940 integer targets, with the shared lower queue, physical
one- or two-label openers, staggered label guards, forced real replies,
and a single pool of ordinary/full-pair children. These runs check
move legality and exercise both kinds of children. They do not
recursively stress repeated dimer stages or certify an exponent from
finite play.

`python -B check_dimer.py` separately checks 160 mixed effective-debt
recurrences, 5,184 weighted matching/intersection cases and a mixed
label tree with two different dimer stages on one path. Its 51,850
divisor checks use pairwise coprime integer atoms and whole-atom
attacks, not a full prime-board oracle.

**Why this does not reach an exponent of \(2/3\).** At gain \(b=1/3\)
the *fixed* ordinary-plus-dimer menu above has a strict upper test
with constant \(f=1\). For ordinary steps, replace \(u\) by \(1/2\)
to increase \(v\); there \(v=(16-5t)/(16(2+t))\). Integrate in
\(t^{1/3}\) using 256 left rectangles per unit and rounding the
remaining cube root and product upwards. `fixed_menu_ceiling()` gives
\(A_{1/3}1\le23800161/25600000<.93\). The dimer term is at most
\(c\tau/8=1/80000\): drop the tilt and use
\(\log[(1+ut/2)/(1+ut/4)]\le ut/4\), \(u\le1/2\).
The sum is strictly below 1 in every state, so no choice of a better
state potential for *these two fixed kernels* can deliver that gain.
This is not a ceiling on other cluster geometries, guard strategies,
or the actual game.
