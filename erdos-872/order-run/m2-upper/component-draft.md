# Price the remaining carrier choices, not just each divisor slot

**Finite conditional minimax upper.** Take one swept antichain \(D\) of
divisors and a fixed family of still-live target tags, each assigned to
at most one \(d\in D\) dividing it. Give each group a nonnegative
continuation price \(w_d\). A Shortener selection of \(d\) deletes its
group. The only harmful way for a Prolonger choice \(y\) to disable a
still-live \(d\) is as a *proper multiple* of \(d\). Let the **carrier
graph** join two slots if a legal \(y\) is a proper multiple of both.
One Prolonger action can preempt only slots of one connected component.
This uses the actual history; the arithmetic lcm test alone can
overestimate the graph. This section gives alternatives to a product
coupon for a band, not an asymptotic exponent.

### Weighted components

For a component \(C\), sort weights \(w_1\ge\cdots\ge w_b\) and put
\[
 T(C)=\sum_{i=1}^b2^{-i}w_i,\qquad V(C)=\sum_i w_i-T(C).
\]
Shortener chooses a component with greatest \(T\), then its largest
weight. The \(V\)-decrease is exactly \(T(C)\). Prolonger may bank the
weight of *any* subset \(A\) of one component, even if not jointly
realizable. The increase of banked weight plus \(V\) is
\(T(C)-T(C\setminus A)\le T(C)\). No intervening decrease of weights or
splitting of a component raises its own maximum temperature: \(T\) is
monotone. A split can only lower total \(V\), since the sum of the sorted
geometric prices \(T(C_i)\) of split parts is at least \(T(C)\).
Favorable deaths of live targets or slots can be discarded. Hence a
Shortener-first sweep leaves at most \(\sum_C V(C)\) continuation price.

One may combine this with a static unit-budget coupon inside the same
band: independently for each initial component choose the cheaper of
\(V(C)\) and \(\sum_{d\in C}w_d/(1+g_d)\). For a coupon component the
temperature is its largest current discounted group price. That price
pays any one Prolonger preemption because \(\sum_{d\mid y}g_d\le1\).
Choose the hottest component across both kinds. An initial unpaid
Prolonger move costs at most one initial maximal temperature. Further
splits or cheaper local bills may be taken between completed pairs.
This is a history-dependent saving, not a fictitious second discount
on every factor.

If Prolonger **can** take the entire content of any one component and
there are no further cross-deletions, he takes the hottest component:
his gain \(T(C)\) pays the next Shortener decrease. Thus the weighted
disjoint-bundle game has score in
\([\,\sum V-\max T,\sum V\,]\) with Shortener first and
\([\,\sum V,\sum V+\max T\,]\) with Prolonger first. For unit weights
these intervals give the exact floor and ceiling.

### Exact capped-pool draft, both starters

For unit prices one can retain a capacity \(k_i\) as well. In the
**abstract pool game**, a Shortener move deletes one slot; Prolonger banks
between 1 and \(k_i\) remaining slots of one pool, of his choice. For
pool sizes \(b_i=(k_i+1)q_i+r_i\), \(0\le r_i\le k_i\), put
\[
 t_r=1-2^{-r},\quad v_r=r-t_r,\qquad
                    M=\sum_i(k_i q_i+v_{r_i}).
\]
The exact Prolonger score is **\(\lfloor M\rfloor\) with Shortener first
and \(\lceil M\rceil\) with Prolonger first**.

**Upper.** Use the current \(M\) as outstanding liability. A normal
Shortener choice deletes a slot from a pool with maximal \(t_r\);
if all residues vanish choose any nonempty pool. In the former case
liability falls by \(t_r\) and no residue temperature increases. In
the latter it falls by \(t_k\) and the new residue has temperature
\(t_k\). Thus just before a Prolonger turn maintain slack at least
\(\max_i t_{r_i}\) below the initial budget (banked score plus \(M\) is
the expenditure). If his draw \(j\le r\), expenditure rises only by
\(t_r-t_{r-j}\); run the normal Shortener rule again. A pass is also
harmless. If \(j>r\), this pool had a full block. Shortener instead
**answers in that same pool**, which is nonempty after the draw. The
combined pair replaces \(r\) by \(r'=r+k-j\) and lowers expenditure
by \(t_{r'}-t_r\), at least the possible rise of the global maximum.
This restores the invariant. The first normal Shortener choice
establishes it with zero opening allowance; a Prolonger start needs
only \(\max t_r<1\) extra initially. Round the integer terminal score.

**Lower.** Prepartition each pool into blocks of \(k_i+1\) and a residual
box of size \(r_i\). Respond immediately to Shortener's first hit in
any untouched full block by banking its \(k_i\) remaining slots. These
pairs do not alter the residual game. On available turns in the
residual game take the hottest whole box, as above. If an unmatched
Prolonger turn remains when the residual game is finished, he may bank
\(k_i\) in an untouched full block, guaranteeing its share already;
a later Shortener selection of the single leftover is harmless. This
guarantees \(k_i\) per full block and the correct starting-order lower
rounding on residues.

**What transfers.** The upper conclusion holds for a true integer layer
with unit-price groups whenever every legal harmful preemption takes at
most \(k_i\) from a single indicated pool. Compare to the abstract game:
retain favorably erased slots as ghosts; when the abstract policy fires a
ghost, remove it virtually and fire any real available layer slot. The
real preempted slots embed into the virtual pool and passes are allowed.
The converse only describes the **toy game**; real Prolonger carriers
need not realize its draws.

The static price \(b_i k_i/(k_i+1)\) exceeds the exact pool mean by
\(t_{r_i}-r_i/(k_i+1)\in[0,1)\). Thus finite, roughly equal-weight pools
improve the coupon, but in a homogeneous pool of growing cardinality
the improvement is only \(O(1)\) per pool. This is a concrete constraint
on attacking M3's fixed batches: enforcing many small *actual*
compatibility components or strongly uneven weights matters; merely
labeling the same unrestricted slots as separate dyadic batches is not
a valid Shortener upper.

**Seed shield (actual board, no voluntary erasures).** Suppose an actual
earlier Prolonger selection \(z\) contained all primes of some batch
\(Q\), and \(p>\sqrt N\), \(p\nmid z\). In a virgin \(p\)-fiber, for
every \(a\mid\prod_{q\in Q}q\) with \(pa\le N\), the carrier \(pa\)
is immune to *every* outside move. Indeed an outside integer comparable
to \(pa\) cannot be a multiple of it; as a divisor coprime to \(p\),
it must divide \(a\mid z\). Such a move was impossible before \(z\)
as well as after \(z\) in a history containing that selection. Thus a
global mixed sweep, even one targeting off-tag guard pairs, cannot
fracture a compatible preseeded batch in a still-virgin large-prime
fiber. It takes local service or an attack on the seed before it is
played. This is why the conditional component theorem is not an
automatic upper against M3's coordinated carriers.

**Caution on surprise/likelihood.** \(V\) is an explicit online upper
liability within a layer: a Shortener decrease pays the actual banked
mass or the next unlock. This could fund an atom-by-atom likelihood
witness after a global scale estimate. The identity
\(\min_{\operatorname{supp}Q\subseteq A}D(Q\|\mathrm{unif})
=\log((N-1)/|A|)\) is terminal; it does not supply those prospective
credits or justify conditioning on the terminal antichain in advance.
Nor does the naive fair-coin-turn component price give an alternating
upper. One pool of three unit slots with capacity two has random-turn
value \((5/4+2+1/2)/2=15/8\), but actual alternating value **2** even
with Shortener first. At \(N=1000\) after Prolonger opens \(851=37\cdot23\),
take \(D=37\{2,3,5\}\) and single-target groups \(37\{14,21,25\}\),
in corresponding order. Whichever slot the *band* Shortener chooses,
Prolonger legally selects 37 times the other two primes, preempting
both slots with their targets still live. This refutes only that
specific coin-turn liability and only claims survival of this layer,
not survival against every subsequent integer choice.

`component_bank.py` exhausts 12,649 distinct mixed-capacity configurations,
251 unit whole-bundle cases, 126 weighted envelope checks, and 47,784
actual integer-layer Shortener states, testing every legal opposing move
and pass on those layers. No conclusion here estimates the asymptotic
frequency of favorable components.
