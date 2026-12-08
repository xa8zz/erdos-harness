# Blind audit: M3 `470630c` passes the strict two-thirds lower

**PASS.** For some fixed \(\varepsilon>0\), both original starter
lengths satisfy \(L_i(n)\gg n/\log^{\,2/3-\varepsilon}n\).
This is an actual minimax statement, not just a supercritical
formal kernel. It does not identify the best \(\varepsilon\) or a
limiting exponent. The previous measured M2 upper still gives the
opposite saving exponent \(59/100\).

**Geometry and physical clock.** For \(a=A/s\le.199\) and
\(R\ge1.005(1+2a),R+a\le4.995\), the following endpoint bounds are
strictly on the advertised sides:
\[
 A/X\le199/1199,\quad s/X\ge200/1199,\quad
 (s+A)/X\le200/401,\quad r/X\ge201/401,\quad
 (r+A)/X\le999/1199,\quad h/X\ge1000/1199 .
\]
The full macro \(s+r\) uses \(>.90X\). The inter-block log gap
is \(\ge1000/199>5\), each within-pair gap is \(<5\), so actual
sorted suffixes parse uniquely. The gaps absorb shell displacements.
With \(k_\mathrm{phys}=\lfloor X/a_+-.005\rfloor\) and nominal
\(k=\lfloor1+R+a-.01\rfloor\ge2\), eventually \(k_\mathrm{phys}
\ge k\) throughout, not necessarily equality at a floor transition.
Its maximum is 5; 60 is divisible by every group size 3–6.

An interior omission can leave two retained pivots at opposite ends
of the **whole \(k_\mathrm{phys}+1\) group**. The older window's missing
log must cover its pitch *and* one complete future pivot; pitch alone
is not enough. For the old small-high row,
\(r-X/2.008-A_{\rm old}/2\ge(163/25100)s\); for the old big-high
row \(s-(s+A_{\rm old})/1.34-A_{\rm old}/2\ge(767/134000)s\).
Both exceed \(.005s\). A future pure cloned pivot costs at most
\(A_{\rm old}/2+o(A_{\rm old})\) because it has a still larger partner.
Thus the floor difference really is at least \(1+\lfloor
\mathrm{pitch}/a_+\rfloor\), leaving room for the extra unit. The
last old start before a new span proves containment even at the
right-clipped bin end. For unchanged starts the fixed-support
ordering suffices. Within a closed earlier window each actual
pivot in a future proposal had its *own* surviving original
supporting completion there; a joint original target with several
copies of that pivot bin is neither needed nor possible.

The shared prephase is common to all target patterns. A damaging
reply to an open singleton row must actually name that row;
a multi-small pivot cannot divide any singleton-row request,
and spanning two virgin groups cannot spoil their separate proposed
carriers. A possible unmatched first local reply is paid: it is not
a free virtual action. In particular an already-down \(r\) does
**not** make every \(r p\) down. At \(n=17114=2\cdot43\cdot199\),
after legal endpoint moves P16384, S10007, P9353, S398 is minimal
and kills the target while naming \(r=199\), not \(s=43\).
This debt belongs to the \(r\)-row; its opener cost is
\(O(x/(rY))\), while later local hits are charged to the previous
local priority. A pre-big-phase hit to a virgin \(r\) is charged by
the earlier global census; an in-phase hit to a virgin pair lets
P choose its mate. Those are distinct cases.

**Signed weights, ghosts and two halves.** After row \(s\) admission
write \(g_{sr}\) for the signed low guarantee including already
accrued debts. Pair adjacent frozen nonnegative values
\(V_r=(\sum_s g_{sr})_+\) within **one entire \(r\) bin**, not
separately for each \(s\). Even if the adversary always leaves
the cheaper mate, their sum is at least half the total minus half
the maximum. At most half the bin positions are admitted. For
new nonnegative \(r\)-row debts \(d_{sr}\), the final joint
child draft still has
\(\sum_s(g_{sr}-d_{sr})_+\ge V_r-\sum_s d_{sr}\).
Only the *last* half applies to these new debts. The predicate
that an actual \(r\)-slot is selected is common across the \(s\)'s.
Hence raw nonnegative \(r\)-charge incidence is bounded by the
Cartesian \(\chi_{\rm phys}m_s\,m_r/2\), after the lower-pivot
swap, then swaps throughout the full \(s\) and \(r\) bins.
Three replacements need \((1+\eta)^3\) shell enlargement in both
directions; the inequality is on gross counts, never on the
fraction of arbitrary signed incident weight.

The small group contains exactly \(k_\mathrm{phys}\) formal positions
but admits at most that many real labels. A ghost is never played.
Its missing positive original gross is debited to the actual high
ban/prehit; unavailable low completions use their inherited debts.
An incoming lower ban need not be evenly spread among surviving
rows: it is multiplied only by the \(r\)-half and final joint half.
An incoming high-only \(s,r\), or \(sr\) ban likewise costs raw
\(W/4\), **not \(\chi W/4\)**. Therefore old \(Q\)'s remain
unattenuated, and the two new coefficients give
\(E'=E+Ws+Wr/2\). The three new lower-guard penalties have the
factors \(1/4,\chi/4,\chi/4\) after their respective raw exchanges.
This yields the stated \(v=\chi/4-t[c_0+\chi(c_s+c_r)]/8\);
where positive its derivative in \(\chi\) is positive. Ordinary
roots \(h\) and full roots \(sr\) really can use one last half-draft:
after the completed missing-high queues any remaining harmful
generator names one exact ordinary child or both labels of one
macro child, not two distinct virgin children. Virtual down requests
are credits only when down, and do not manufacture adversary turns.

**Errors and starter transfer.** The three preparation exponents
.1661, .499, .83325 are strictly below the next vulnerable label
exponents .1667, .501, .8339. Charging a named premature label at
most \(x/\text{label}\) gives a strict power saving even with log
factors. Sum \(x^{1-c}\) over distinct suffix products by the
elementary power sum to obtain \(O(nY^{-c})\) per depth. The
unmatched row cost sums by a harmonic prime bound. The rank is
at most \(2H/\log5+O(1)\). Any ambiguity in an unspecified
fixed polynomial factor in \(2^k\) multiplying shell errors can
be removed harmlessly by taking \(\eta=L^{-D}\) for a sufficiently
large fixed \(D\): the bin-trimming error
\(O(L^2/(\eta Y))\) still vanishes. No narrow-bin PNT is assumed.
There are only \(O(H)\) possible *total prime counts*, not an
exponential second pattern choice. The terminal \(q\) is a single
ordinary high since the small product is \(n^{o(1)}\) and its
relative debt tends to zero. All terminal credits are actual
endpoint down-mass in \((n/2,n]\); use M1's
\(E_i\le L^{o(1)}L_i\) in that direction for the same starter.
The one initial S move is one unmatched opening, not one per child.

**Independent all-state certificate.** `audit_two_block.cpp` integrates
the raw admissible kernels on a separate \(z=t^{1/3},R\) mesh at
scales \(10^8,10^{15}\). The only shared witness inputs are the
nine displayed test values/knots and domain constants. Every
positive cell is wholly admissible, and the integer cube candidate
is adjusted in both directions until it passes exact cube tests.
The lower \(R\) mass uses \(\Delta R/R_{\rm high}\). All 100
raw rows passed; minimum row 91 is
**1010754876372347/1000000000000000**. Each finer-grid row is
at least its archived-resolution counterpart. A second independent
interval implementation `two_block_archive.cpp` reproduces **all
100 published-resolution rows** at \(10^6,10^{12}\), including
row 94 with ordinary mass 776446771512, macro mass 243504131773,
upper potential 1012178 and minimum **1007679383749/10^12**.
The complete tables are `two-block-{independent,archive}.csv`.

On the archived finite retained cells \(t\ge1.25\,10^{-10}\),
\(v\ge10^{-6}\), \(B'/B<5/(tv)\), so \(\Delta\log B<40\).
Increasing \(b\) from \(1/3\) by \(10^{-4}\), for example, costs
at most the factor \(e^{-.004}>.996\) on these cells, still
strictly supercritical before the vanishing arithmetic errors.
The stopped positive renewal, with a sufficiently small fixed cutoff
margin \(\delta\), leaves \((1-2\delta)b'>1/3\); endpoint transfer
and the polynomial-log-log pigeonhole do not consume that strictness.
No fitted \(\varepsilon\) is asserted.

`two_block_geometry.py`: 400 exact extremal geometry cases, 137,704
right-truncated full-span subsets, 4,050 adaptive Cartesian
triple exchanges, and 1,024 nonuniform signed/ghost ledgers.
`two-block-checks/` adds an independent change of variables
\(w=(t/(t+1+R/2))^{1/3}, x=1/R\): all 100 strict-interior rows
are at least \(1.00904002805952\) even with \(v\ge.001\) and
\(10^{-4}\) admission/floor clearance. This avoids relying on
measure-zero floor boundaries or inadmissible endpoint boxes.
Its physical cross-check has 32,238 exact capacity/stride cases,
2,200 hostile signed schedules (1,605 with negative frozen
\(r\)-rows) and the explicit \(n=17114\) legal \(r\)-only reply.
