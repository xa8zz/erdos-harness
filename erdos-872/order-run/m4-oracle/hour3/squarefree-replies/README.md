# Matched Shortener replies on the squarefree rough kernel

**Completed policy games, not minimax.** The board is \(K_N(B)=\{2\le x\le N:x\text{ squarefree},\ P^-(x)>B\}\), each vertex worth one. P chooses a live maximum and banks its entire live principal downset; S chooses a live minimum and erases its entire live principal upset. There is no root `1`. The reported number is P's bank, not the move count of the original divisibility game. `B=floor(log(log N))` equals **2** at every tested cutoff (`10^5` to `10^7`), so fixed B=2 is exactly the automatic board. Fixed B=3 really changes it; the automatic threshold reaches 3 only near \(5.28\times10^8\).

## Where the alternative reply wins

The shared-history test forks immediately before S's turn. Every candidate sees the exact same live vertices and P's already banked score, and takes its own genuine P response. The rest of each branch uses the same fixed policies, so differences are outcomes of actual complete continuations, not estimates of a local payoff.

| Common history | Static S → alternative | S vertices removed | Next P vertices banked | Completed P score |
|---|---|---:|---:|---:|
| `N=100k`, `B=2`, shield P starts; after P's opener | `17 → 19` | `2,251 → 2,026` | `14 → 14` | **12,226 → 12,212** |
| `N=3M`, `B=2`, shield S starts; after 8 shared plies | `79 → 89` | `10,504 → 9,335` | `7 → 7` | **237,901 → 237,859** |
| `N=1M`, `B=3`, cash S starts; after 8 shared plies | `53 → 59` | `4,278 → 3,852` | `12 → 16` | **67,966 → 67,807** |

At `3M`, `79` is the coupon, numerical and strict-kill choice; the other simple candidate `83` actually **raises** the final P score by 57. `89` is selected by `punish`: among live minima under the highest-priority P maximum, it has the fewest live strict multiples. It removes the prospective P reply \(716539=83\cdot89\cdot97\); the replacement is \(636029=79\cdot83\cdot97\). Both P replies bank seven vertices, but they protect different primes. The alternative initially leaves 1,169 extra live vertices for equal P banking, and each of the 2-, 8- and 32-ply projections ranks it worse. When the two traces first favor `89` on the half-live proxy, it is **ply 5,268**. At exhaustion of the interactions, the two P banks are `92,132/92,131`, but the isolated tails are `291,538/291,456`, with P next in both. Thus **41 of the 42 points** come from the smaller isolated tail; only one comes from the explicit bank. The `100k` example instead gains 19 bank points but gives five back in the isolated tail. The CSVs preserve these differences, without pretending that the branches still share a history after the deviation.

Across 124 primary sampled histories, the menu finds an improvement in 28. Four histories strictly favor a coface-only candidate over the numerical, coupon and strict-kill candidates. For the `100k` audits we also checked every interacting S minimum and one representative isolated waiting move at four histories per starter and cutoff: **42,525 complete one-deviation branches**. The primary full menu reaches the exhaustive best score at all 16 audited histories; a shortened menu misses two optima. This is an exhaustive one-deviation test there, not an extrapolation to every state or size.

The gains are conditional on the continuation. At the same three forks, changing only the shared future S rule gives:

| Reply | Coupon continuation | Most-live-multiples continuation | Least-live-minimum continuation |
|---|---:|---:|---:|
| `17 → 19`, `100k B=2` | +14 | −32 | −280 |
| `79 → 89`, `3M B=2` | +42 | −8 | −1,831 |
| `53 → 59`, `1M B=3 cash` | +159 | +54 | +71 |

At the last fork the replacement P basket protects `53`, not `59` and `61`. So the next S reply can take `61` instead of `67`, and the half-live proxy favors the alternative by ply 14 despite disfavoring its first pair. In the `3M` fork, keeping `79` but changing the S continuation to most live multiples gives `232,422` instead of `237,901`: the scheduling rule is a bigger effect than the isolated local improvement.

### Costs that a shallow cut misses

- The two-turn search keeps the next S decision on the history created by the first S move and intervening P reply. At `100k, B=2`, S-first and after 16 S turns, the exact-output best single move is `229`, taking `9,631→9,627`. The pair `229,241` takes it to **9,621**. The 12-layer, four-state beam is a further restricted search over early S reply sequences.
- At each adaptive checkpoint, the complete-rollout policy accepts a move only if its ensuing fixed-policy continuation improves on the coupon continuation at that same state. The competitor instead chooses the least \(2\,\mathrm{bank}+|\mathrm{live}|\) after 32 plies (or the true doubled score if interactions end sooner). At `1M, B=2`, P-first, complete rollouts give **106,677→106,596**. The 32-ply policy makes things worse at those same scheduled checkpoint indices, **106,677→106,790**, on its own evolving history. These compare choice rules, not a matched history after each policy's first disagreement; `adaptive.csv` has the matched branches within each chosen history.
- The smaller exact oracle allows **every** legal S move at **every** turn against the fixed P policy, including isolated waiting moves. At `N=175, B=2`, P-first, the first coupon reply `13` loses two points: exact S chooses `11` and achieves **33** instead of **35**. At `N=300`, the exact result is 55 instead of 57 even though the coupon's initial reply is among the optimal initial choices. P is fixed in these statements.

### A larger effect: stale prices after a phase cut

With B=2 and S starting, the coupon rule plays `3` at every tested size. The remaining live board is **exactly** \(K_N(3)\), with P next and no bank. A surviving face that is maximal on \(K_N(3)\) was maximal on \(K_N(2)\) if and only if \(3x>N\). Indeed any former multiplier would have had to contain `3`, and `3x` itself fits whenever \(3x\le N\). Surviving tickets already present have the same weights as on fresh B=3; the stale ledger is missing the newly maximal nonisolated faces.

At `10M` this omits **347,398 of 1,948,381** ticketable faces. Rebuilding once at this *identical physical state* lowers the complete P score `745,294→739,645`, exactly the independently initialized B=3 P-first result. Across sizes the score gains are `108, 287, 813, 1,799, 5,649`. The rebuild also helps at all five sizes against cash P or with reversed label ties; the `10M` gains are `5,185` and `8,782`, respectively. Rebuilding once after **20** S turns on the `10M B=2` coupon path gives `745,294→737,707`, now pricing `280,296` previously unticketed faces. Repricing can matter without new faces, too: at `10M B=3` P-first, repricing after 16 S turns adds zero faces but reduces the score by `1,883`, changing the weights on surviving maximal faces after P removes their proper divisors.

These are precise effects of the fixed-ticket implementation, not a proposed coupon upper bound for all strategies. Refreshing **unconditionally** at every halving of remaining comparable pairs performs poorly: at `10M B=2` P-first it **raises** the score `944,554→992,029`. Conversely, switching to most live strict multiples from the same shared history after nine plies lowers it to **912,924**. Most of that improvement is a different continuation, not the 42-point effect of a single move. At `3M B=3` S-first the best sampled max-up switch is after 420 S turns (`204,383` versus `204,395` for switching from the start), showing that phase placement can help but need not dominate the underlying choice of ranking.

The repeated-refresh audit separates the harm into exact matched forks: on the `10M B=2` P-first path, its first refresh helps by `1,066`; relatively early renewals after `274`, `3,072` and `15,261` S turns cost `13,166`, `26,936` and `8,426`, respectively. At the largest of these forks, keeping the existing prices and adding the new tickets costs `5,289`; changing only existing prices costs `21,774`. For each fork, both continuation forecasts stop refreshing from then on. The differences telescope to the actual final score as subsequent refreshes replace that forecast. On the separate **selective** path, keep a renewal only when its full fixed-ticket continuation beats the no-renewal forecast. At `10M`, only two or three renewals out of 22–23 tests are accepted:

| Cutoff | P-first coupon → selective | S-first coupon → selective |
|---|---:|---:|
| `B=2` | `944,554 → 942,972` | `745,294 → 737,489` |
| `B=3` | `739,645 → 737,685` | `653,448 → 649,567` |

At `10M B=3` P-first, neither accepted renewal adds any ticketed face. These decisions use exact full-game forecasts, not an online criterion based on edges or the next few moves.

The same-history ablation changes either the set of eligible tickets or the weights, but not both. At `10M B=2` S-first after 20 S turns, adding `280,296` newly maximal faces at their live prices and keeping the surviving prices gains `5,512`. Repricing only the previously ticketed live faces gains **11,138** (`745,294→734,156`); doing both gains `7,587`. So the two effects do not add, and the missing faces are not the main source of gain at this later cut. At the exact post-`3` cutoff before P acts, surviving ticket prices are already identical to fresh B=3, so this later result does not explain away the original cutoff effect.

## Policies and compression

- **Shield P:** among interacting maxima maximize \(\sum_{d<x,\ d\mid x,\ d\;\mathrm{live}}u(d)^2\) where \(u(d)\) is the live strict-multiple count; then maximize the bankable count. **Cash P** reverses those two priorities. Remaining P ties choose the larger label (`reverse` flips the default P and S order; the `least` menu candidate is still numerically least).
- **Coupon S:** freeze tickets on initially maximal vertices. For a proper divisor \(d\), use \(\gamma(d)=\min(1,\omega(d)!\prod_{p\mid d}\log_N p)\); a target receives factor \(1/(1+\gamma(d))\) when just one proper divisor is present in the corresponding multiplicative `1.3` bin. This is a finite fixed-ticket analogue, **not** the analytic M2 transfer. Actual S minimizes P's prospects by taking the live minimum killing the greatest sum of surviving tickets; break ties by the live strict-multiple count, then smaller label. The menus also propose numerical minima, largest strict-multiple kills, the next coupon choice, cofaces of the 64 hottest currently live P maxima, their coface-per-square-root-of-kill refinement, and the `punish` minimum. Numerical least and the cheapest punishing minimum are separate notions.
- **Compression:** the board stores squarefree factor incidences exactly. A P deletion is a downset and modifies only the down counts of surviving multiples; an S deletion is an upset and modifies only the up counts and ticket masses of surviving divisors. Policies defer isolated vertices while an edge remains. Once the edge count is zero, the remaining isolated tail contributes exactly `ceil(left/2)` if P is next and `floor(left/2)` otherwise. The exhaustive and staged searches may deliberately spend an S action on one representative isolated vertex: all isolated labels have identical effects in this continuation. The exact small oracle carries their count as a state and verifies it against recursion without this compression.

## Scaling, with no exponent inference

`completed.csv` includes \(P/N\), \(P/|K_N|\), \(P(\log N)^{5/8}/N\), and adjacent effective log exponents \(-\Delta\log(P/N)/\Delta\log\log N\), both for the coupon baseline and for the best tested one-deviation continuation. The \(5/8\) normalization is only a diagnostic. For example, on the automatic B=2 board the P-first coupon normalization drops from `.56302` at `100k` to `.53678` at `10M`; the last adjacent exponent is `.779`. With S starting, `.44352` drops to `.42354`, last exponent `.799`. Fixed B=3 changes both the board size and those finite curves. Neither the curves nor the modest reply gains identify a limiting exponent or locate the minimax score relative to \(5/8\).

At `10M`, B=2 has `4,052,874` kernel vertices versus `3,039,658` for B=3. With P starting the baseline scores `944,554/739,645`, and with S starting `745,294/653,448`. The harsher cutoff therefore lowers the *absolute* bank but raises it as a fraction of the remaining kernel in these matches. The `100k`–`10M` log-exponent secants for B=2 versus B=3 are `.767/.751` with P starting and `.762/.708` with S starting.

## Data and checks

- `completed.csv`, `replies.csv`, `snapshots.csv`: primary grid at `100k,300k,1M,3M,10M`, both starters and both cuts. The three smaller sizes use the wider menu; `3M,10M` use the brief menu and fewer checkpoints. `sensitivity.csv` gives fixed cash P and reversed ties at `1M`.
- `exhaustive.csv`, `paired*.csv`, `adaptive*.csv`, `beam.csv`, `exact-response.csv`: increasingly broad or coordinated searches, with their scopes distinguished.
- `*-opening.csv`, `*-timing.csv`, `*-flow.csv`: three exact branch witnesses. `isolated_tail` in a flow denotes vertices deferred to the terminal tail, not a claim that a particular label was eventually allocated to P.
- `follow-choices.csv` keeps each witness's physical history and forced S comparison unchanged and changes only the shared continuation: coupon, most live strict multiples, or least live interacting minimum.
- `cutoff-refresh.csv`, `cutoff-controls.csv`, `refresh.csv`, `periodic-refresh.csv`, `refresh-cuts.csv` and `refresh-paths.csv` separate one-time renewal on the same live board, repeated renewal along an actual history, and exact-forecast acceptance of a renewal. `refresh-mechanisms.csv` and `refresh-audit-mechanisms.csv` separately change the set of eligible tickets and the weights, on the baseline and on the blind-renewal histories. `switches.csv` and `best-switches.csv` compare complete continuations that change S's ranking once on a shared baseline history.

`verify.py` independently reconstructs the rough squarefree board by an SPF sieve and replays recorded arithmetic closures, checking endpoint legality, capture/erasure, remaining edges, cumulative bank and terminal isolation. It verified 181 recorded complete traces (8,693,794 interacting plies), checks 832 candidate continuations, 46 same-state refreshes, 54 support/price ablations and 12 periodic-refresh matches (including 60 forecasts and 16 additional ablated forks) against an independent slow policy simulator, and separately checks completeness of the candidate lists in the exhaustive native runs. `exact_response.py --check` tests isolated-wait compression against uncompressed recursion (16 starter cases, 36,183 states).

```bash
scratch=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1
g++ -O3 -march=native -std=c++20 -Wall -Wextra -Werror replies.cpp -o "$scratch/replies"
g++ -O3 -march=native -std=c++20 -Wall -Wextra -Werror refresh.cpp -o "$scratch/refresh"
g++ -O3 -march=native -std=c++20 -Wall -Wextra -Werror follow.cpp -o "$scratch/follow"
mkdir -p "$scratch/raw"/{exhaust,paired,adapt,beam,sensitivity,switches,refresh,periodic,selective,split,audit-split}
for n in 100000 300000 1000000 3000000 10000000; do
  mode=standard
  if [ "$n" -ge 3000000 ]; then mode=brief; fi
  for b in 2 3; do
    "$scratch/replies" "$n" "$b" both shield label "$mode" "$scratch/raw/N${n}B${b}" > "$scratch/raw/$n-$b.csv"
    "$scratch/replies" "$n" "$b" both shield label switch "$scratch/raw/switches/N${n}B${b}" > "$scratch/raw/switches/$n-$b.csv"
    "$scratch/refresh" "$n" "periodic$b" > "$scratch/raw/periodic/$n-$b.csv"
  done
  "$scratch/refresh" "$n" cutoff >> "$scratch/raw/cutoff-refresh.csv"
  for mode in cutoff-cash cutoff-reverse; do
    "$scratch/refresh" "$n" "$mode" >> "$scratch/raw/cutoff-controls.csv"
  done
done
for b in 2 3; do
  "$scratch/replies" 100000 "$b" both shield label exhaust "$scratch/raw/exhaust/N100000B${b}" > "$scratch/raw/exhaust/100000-$b.csv"
  for n in 100000 1000000; do
    for mode in paired paired16; do
      "$scratch/replies" "$n" "$b" both shield label "$mode" "$scratch/raw/paired/N${n}B${b}-${mode}" > "$scratch/raw/paired/$n-$b-$mode.csv"
    done
    for mode in improve local; do
      "$scratch/replies" "$n" "$b" both shield label "$mode" "$scratch/raw/adapt/N${n}B${b}-${mode}" > "$scratch/raw/adapt/$n-$b-$mode.csv"
    done
    "$scratch/replies" "$n" "$b" both shield label beam "$scratch/raw/beam/N${n}B${b}" > "$scratch/raw/beam/$n-$b.csv"
  done
  "$scratch/replies" 100000 "$b" both shield label paired4 "$scratch/raw/paired/N100000B${b}-at4" > "$scratch/raw/paired/100000-$b-at4.csv"
  "$scratch/replies" 1000000 "$b" both cash label standard "$scratch/raw/sensitivity/N1000000B${b}-cash-label" > "$scratch/raw/sensitivity/1000000-$b-cash-label.csv"
  "$scratch/replies" 1000000 "$b" both shield reverse standard "$scratch/raw/sensitivity/N1000000B${b}-shield-reverse" > "$scratch/raw/sensitivity/1000000-$b-shield-reverse.csv"
  "$scratch/replies" 10000000 "$b" both shield label improve "$scratch/raw/adapt/N10000000B${b}-improve" > "$scratch/raw/adapt/10000000-$b-improve.csv"
  for n in 1000000 10000000; do
    "$scratch/refresh" "$n" "$b" > "$scratch/raw/refresh/$n-$b.csv"
    "$scratch/refresh" "$n" "split$b" > "$scratch/raw/split/$n-$b.csv"
  done
done
for n in 1000000 10000000; do
  for mode in audit2 select2; do
    "$scratch/refresh" "$n" "$mode" > "$scratch/raw/selective/$n-$mode.csv"
  done
done
"$scratch/refresh" 10000000 select3 > "$scratch/raw/selective/10000000-select3.csv"
"$scratch/refresh" 10000000 audit-split2 > "$scratch/raw/audit-split/10000000-2.csv"
python3 analyze.py "$scratch/raw" "$scratch/summary"
python3 verify.py "$scratch/raw" --binary "$scratch/replies" --refresh-binary "$scratch/refresh"
python3 exact_response.py --check --sizes 50,75,100,125,150,175,200,250,300 > "$scratch/summary/exact-response.csv"
r="$scratch/raw"
{
  printf '%s\n' 'N,B,starter,P_rule,tie,common_plies,prefix_hash,coupon_move,reply_move,S_continuation,coupon_branch_score,reply_branch_score,gain'
  "$scratch/follow" 100000 2 shield label "$r/N100000B2.P.base" 1 17 19
  "$scratch/follow" 1000000 3 cash label "$r/sensitivity/N1000000B3-cash-label.S.base" 8 53 59
  "$scratch/follow" 3000000 2 shield label "$r/N3000000B2.S.base" 8 79 89
} > "$scratch/summary/follow-choices.csv"
python3 witness.py 100000 2 "$r/N100000B2.P.base" "$r/N100000B2.P.best" "$scratch/summary" --name shield-100k-B2-P
python3 witness.py 1000000 3 "$r/sensitivity/N1000000B3-cash-label.S.base" "$r/sensitivity/N1000000B3-cash-label.S.best" "$scratch/summary" --name cash-1m-B3-S
python3 witness.py 3000000 2 "$r/N3000000B2.S.base" "$r/N3000000B2.S.best" "$scratch/summary" --name punish-3m-B2-S
```
