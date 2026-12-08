# Two pitfalls in promoting a Hamming-band bonus to an exponent

There is a positive-density Hamming burst from the empty board
(`empty-burst.md`), and a genuine finite-window positive coupon on
an interior patch would move the ideal crossing (`conditional-mark.md`).
Neither bridges arbitrary *signed* continuation weights. Here are
two precise failures of tempting bridges.

## Equal expected stakes need not yield any weighted burst dividend

Take the prepared 48-pair or 300-pair construction with \(Q\)
target types and common individual integer optimum \(B\). A donor
attaining \(B\) corners of any one type cannot hit another type.
Indeed its nominal base costs require all 192 capacity units in
the former construction and all 1,500 half-units in the latter.
The maximum after losing one unit is only \(25B/32\) or \(3B/4\)
respectively, by the two-class integer balance formula. The small
positive perturbation and actual physical slack leave less than
one additional outside label.

Let \(H\) bound all target corners in any donor, e.g. \(2^D\) for
the fixed maximum number \(D\) of modeled prime factors. Give all
slots of type \(j\) weight \(w_j=(2H)^{-j}\), \(0\le j<Q\).
Among the live slots write \(w\) for the largest weight. Any
one-type donor scores at most \(Bw\). In a mixed donor its highest
type accounts for at most \(B-1\) corners and its lower types
account for at most \(H\) corners at a factor \(\le1/(2H)\).
Thus its **total live score never exceeds \(Bw\)**.

On the prepared band S takes a highest-weight live slot, which
is legal because its proper blockers are down. Pair each such
turn with P's *next* turn, whose maximum live weight cannot have
risen. This bounds \(P_{\rm score}\le B S_{\rm score}+O(B)\)
(the bounded error is an initial unmatched P move). It gives
the independent weighted baseline \(B/(1+B)\) times total starting
weight, up to \(O(B)\), even with an initially clean joint donor
stock. Dedicated per-type cleanup gives the reverse asymptotic
bound in the prepared continuation. Randomly permuting these
priorities across the \(Q\) signature names makes all *mean*
prospective stakes identical, but the adaptive bound holds in
every realized state. This is not a statement that these particular
priorities can be forced by S in a natural canonical macro: it
disproves an inference from exchangeability or from positivity
alone. Earlier filler/low interactions affect the actual signed
stakes even when the dummy and all nominal costs coincide.

## Coding caps the effective entropy of higher-cost projections

Suppose 300 pairs each have a light base index and a heavy
symbol consisting of the same index plus a field coordinate with
size \(N^{(1/2)/C+o(1)}\). Couple the latter through an
\([300,165]\) MDS code, with at most \(N^{o(1)}\) replicas.
This matches the cardinality exponent of the full donor stock to
that of a 165-heavy target. But a projection specifying \(s>165\)
distinct heavy axes has exponent at most
\(\sum_{\rm axes}a_i+165/2\) in the same unnormalized cost units,
not \(\sum(a_i+1/2)\).

For instance 256 heavy-only axes have nominal cost about 384,
above target cost \(t\simeq382.5\), but only about 338.5 units of
projection entropy, **strictly below** \(t\). Only
\(N^{338.5/C+o(1)}\) projected blocker slots are possible, up
to the harmless small perturbation, versus
\(N^{382.5/C+o(1)}\) target slots. The ordinary argument that
all higher-cost generators have negligible total incidence over
target-scale play no longer applies. Polylogarithmic replicas do
not fill this polynomial missing entropy.

For a fixed code, two tied cheaper signatures on the same 210
base axes using 200 heavy positions, differing by a single
light/heavy swap, share 199 heavy positions. A common assignment
already fixes the entire codeword and the same base indices,
so each compatible pair of slot projections can determine one
another: their incidence codegree can equal their degree. In
generic replicated codes, the 199 shared equations will usually
identify even the replica; no general low-codegree conclusion
follows from the MDS dimension. This is not a proof that S can
eliminate every coded stock: P may explicitly guard the extra
blockers. It rules out silently importing the full independent
product's incidence and earlier-layer ES estimates.

## What the below-half triple-option mark does and does not fix

For the later \(r=242\) three-option proposal with base costs \(4,15,37\)
and counts \(22,66,154\), \(t=28r/(56r+1)<1/2\).
Making the outgoing \(u\) sufficiently small gives a common
dummy \(d=1-t-u>1/2>t\). It is necessarily its own canonical
prime head: the proposed marker is the **two-head** event
\(d\mid E_J\), not a single rank-243 head. At \(d\)'s parent no
dummy-involving footprint can precede the tied stage. This is a
real improvement over the previous construction. Perturbing each
base coordinate separately makes the numerical atom multisets
near-equal, not identical, although a fixed finite list of
nominal prices can be made constant away from its thresholds.
Also shifts \(0,w,3w\) fix \(\#\text{middle}+3\#\text{heavy}\),
not each of those counts. Other compositions can be genuine
same-cost blockers with the same rank; the full independent
product's incidence estimate can include them.

A preceding complete parent can already have processed a proper
exterior projection \((d,x_i)\) in its smaller tail. A tiny prior
reset makes these distant relative to that parent's missing
capacity; it does not make the predicates identical. Showing
their *total actual* loss on the common stock is small requires
the old far-book estimate and a good boundary. A tiny outgoing
residual similarly helps the \(2^ru\) and \(3^ru\) drifts but
must pay the extra mixed suffix projections in signed units.

Finally a physical \(E_J\)-slot is shared by all positive target
completions through those labels. Other targets can spend their
remaining roughly half in multiple fillers and have a non-tiny
tail. Their scored lower and filler faces may have been settled
before \(t\), even when the marker's own dummy has not. The
one physical move cannot be activated only after its *future*
completion is revealed. A strict analytic bump on a rare mark is
sufficient **once** a real row-level signed inequality pays the
whole baseline, including these foreign continuations. Positive
equilibrium mass for the desired mark or nominal equality on it
alone does not prove this. Whether a sufficient isolation or an
integrated terminal accounting exists remains open here.
