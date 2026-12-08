# M2 Round 1 — the square-root cutoff breaks; static coupons do not suffice

**Target.** Find a Shortener upper paradigm beyond A2's \(0.63\)
method ceiling, identify what `topkill` actually exploits, and test a
dual against separated prime chains. **No new overall minimax exponent
is claimed.** The three results have different scopes.

1. [Mixed-band transfer](mixed-band-transfer.md): a genuine minimax
   upper-strategy lemma. Interleave the root draft with arbitrary-support
   exterior composite offers extending to \(N^{1-\eta}\); do not run a
   long sieve followed by a restart. Every outside divisor preemptible
   from inside root \(r\) is smaller than \(r\). Same-band interference
   forces \(dz\) close to \(N\) for a divisor \(z\mid d\), an avoidable
   hyperplane in the terminal profile rather than a generic-opponent
   assumption. An early root entry is charged at its own scale.
   The previously explicit \(\sqrt N\) scheduling wall is gone; an open
   set of four-prime roots gains a genuinely new non-majority coupon.
2. [All-subset obstruction](all-subset-obstruction.md): a **method
   bound**, not a game lower bound. Even giving every possible
   divisor-subset its own optimally priced label-symmetric static
   support coupon cannot certify \(c=2/3\). Cloning multiple prime
   labels in each factor bin forces each individual price down. The
   true prime-root-chain measure alone contributes at least
   \(2.0500813016>2\) per level before the half-draft at this \(c\).
   This includes more offers and more pricing freedom than A2's old
   \(0.63\) obstruction. It does **not** rule out crossing \(0.63\)
   below \(2/3\).
3. [Component draft](component-draft.md): an exact non-product
   draft for a **toy** with a true conditional one-band upper when its
   carrier containment is verified. With \(b_i=(k_i+1)q_i+r_i\)
   equal-weight slots in each pool, and one Prolonger turn claiming up
   to \(k_i\) of a single pool, its exact two starts round
   \(\sum_i[k_iq_i+r_i-1+2^{-r_i}]\) down/up. For nonuniform entire
   pools the online liability is \(\sum w_i-\sum_i2^{-i}w_{(i)}\).
   A real legal-carrier component may only fragment as the board
   shrinks. This gives a sharper Shortener choice when label
   compatibility or price concentration matters. Uniform large
   components save **less than one unit each** over a capacity coupon;
   a Prolonger seed can shield an entire batch against every external
   move in a virgin prime fiber. A pressure-changing prevalence of
   fragmentation is unproved.

## Does topkill beat the pre-sweep on prime chains?

**No at one million, in the precise accounting sense below.** Replayed
every move against `burnsq` on the unchanged A3 policies, reconstructing
legality and the unique minimal self-rough owner of every integer.
At \(10^6\) the total actual selections by root class are:

| root class | `topkill` | `presweep_1_49` | pre-sweep minus topkill |
|---|---:|---:|---:|
| uncovered (outside all cones) | 3,307 | 86 | −3,221 |
| prime | 131,313 | 129,216 | −2,097 |
| semiprime | 4,154 | 5,881 | +1,727 |
| at least three prime factors, counted with multiplicity | 17,993 | 25,425 | +7,432 |
| **total** | **156,767** | **160,608** | **+3,841** |

Topkill's exterior-composite moves strictly deleted **5,888** still-live
upper-half targets; **all** of those blocker moves were **above**
\(\sqrt N\), and all their victims had rank-\(\ge3\) roots. Of those
victims, 4,362 died on a move hitting at least two distinct root cones.
At ply 1,690, \(9,409=97^2\) killed 42 live upper-half targets in 29
cones. At ply 2,206, the squarefree \(12,629=73\cdot173\) killed 33
in 25. The pre-sweep recorded zero such exterior-composite hits. This
is an exact decomposition of this **policy match**, not an intervention
estimating the causal value of one move. `presweep_1_49` is A3's
implementation of the **Round 1** price—not the Round 2 majority matrix.
At \(10^5\) topkill actually runs 44 moves longer. The complete tables
are `root_scores.csv`, `cross_kills.csv`, and `cross_examples.csv`.

The independent full replay at \(10^7\) shows the same sign pattern.
From pre-sweep to topkill, rank-\(\ge3\) and semiprime selections fall by
56,736 and 14,860, but prime-cone and uncovered selections **rise** by
23,117 and 23,958. Net saving: **24,521** (\(1,410,468\to1,385,947\)).
Here topkill's exterior composites below the square root also matter:
they strictly deleted 104,379 upper-half targets, including 46,433 in
prime cones. Above \(\sqrt N\) they strictly deleted 38,442, all in
rank-\(\ge3\) cones; 30,804 of those deaths were on multi-cone moves.
The first listed example, \(44,521=211^2\) at ply 6,908, struck 85 upper
targets in 58 cones. See `ten-million/`. Neither experiment establishes
that a high exterior divisor *cannot* hit a semiprime cone, or that the
full minimax optimum has similar statistics.

**Failed fast test.** In activated large-prime stars \(p>\sqrt N\)
probe \(pq\) slots at \(q\in[2,4],[5,12],[13,30]\). Retain only slots
with positive live upper-half weight, counting targets with exactly one
of the band's live slot divisors. At plies \(20,200,2000,20000\) when
available on \(10^4,10^5,10^6\), three policies generated 1,494
star/snapshot/bin observations with arithmetic packing capacity at
least two. Against `burnsq`, **zero** had smaller maximum packing
capacity on the legal board, and **zero** had more connected components
than the budget-only compatibility graph. The blanket hypothesis that
earlier play automatically erodes that capacity is not borne out here.
Unequal group sizes and finite pools still yield a positive *conditional*
component credit: in the \(10^6\) topkill snapshot after 2,000 plies,
\(3101/8\) on 7,910 single-bin target incidences over 375 stars. These
are sampled overlapping scopes, not a population estimate or a minimax
bound. See `pack_loss.csv`.

## Reproduction

From this directory (no third-party Python packages):

```sh
python3 all_subset_barrier.py
python3 mixed_band_audit.py
python3 mixed_schedule.py
python3 component_bank.py
g++ -std=c++20 -O3 ../a3-empirical/arena.cpp -o /tmp/m2-arena
python3 interdiction_replay.py /tmp/m2-arena
python3 interdiction_replay.py /tmp/m2-arena --sizes 10000000 \
  --policies topkill presweep_1_49 --no-packs --out ten-million
```

The barrier uses rational arithmetic. The integer tests assert 562,088
root/exterior/common-multiple instances (18,949 above-square-root
resonance witnesses), 384 donor budgets, and 64 interleaved worker/service
ledgers with 532 premature entries, 871 normal entries, and three
nonempty compressed local responses. Separate minimax checks exhaust
12,649 mixed-capacity configurations and 47,784 actual integer band
states. These checks audit finite joints, **not** the asymptotic
multiscale theorem end-to-end. No Lean work this round.

**Wall clock to final evidence check.** 03:12:01–03:58:00 UTC =
**45m59s** elapsed: **23m49s theory/proof**, **13m26s empirical
implementation, games and certificates**, **8m44s audit and scope
checking**, **0m00s Lean**. Dominant activity by interval (no double
counting background runs): theory 03:14:30–03:23:10, 03:24:42–03:28:28,
03:33:18–03:39:01, 03:41:15–03:46:55; empirical 03:23:10–03:24:42,
03:29:43–03:33:18, 03:39:01–03:41:15, 03:48:41–03:52:48,
03:54:09–03:56:07; audit the five intervening/endpoint intervals.
Version-control handoff follows that evidence cutoff.
