# Exterior worker vs. tagged packet drafting

**48 completed policy matches, not minimax.** Every game uses the full board `2..N` and deletes the chosen integer, all its divisors and all its multiples. Four cutoffs (`1M, 2M, 5M, 10M`), three specified target families and both starters give 24 full/control pairs. Every pair has an identical history through the move before the first above-`√N` exterior offer. The control declines that offer and disables subsequent above-`√N` exterior worker offers; it does not restart or change the policy below the threshold.

## The obstruction and the positive control

For a literal M3 chain target \(T=mq \in (N/2,N]\), \(q>N^{2/3}\) is prime and is a canonical root. A divisor containing \(q\) is in that root cone, so it is not exterior. Every divisor omitting \(q\) is at most \(m<N^{1/3}<\sqrt N\). A proper multiple of \(T\) is outside the board. **No above-`√N` exterior move can directly kill a literal M3 target**, at any size or play history. The same divisor argument applies to every feasible carrier inside a \(q\)-subgame: its \(q\)-free part is at most \(N/q\). Such a move can still attack a \(q\)-free root-prephase fat carrier or change the timing of other actions. In the asymptotic construction a skinny root projection, even with the \(N^{o(1)}\) tag, is below `√N`, so a harmful high exterior divisor of a carrier must use repeated-bin factors.

| Family | Result in the completed pairs |
|---|---|
| `large-q` | Zero above-threshold incidence, as proved above. The full and control packet scores agree on both starters at all four sizes (e.g. 541 P-first and 149 S-first of 639 targets at `10M`). |
| `stress-q` | Many eligible above-threshold incidences, but no direct target kills by below-to-above worker play. Across the eight full games, 1,642 chain-covering high slots were preempted by a packet move with a covered target still live, and the remaining 98 were erased by a low exterior move. Exact scores agree in all pairs. |
| `early-q` | The high exterior worker directly kills 592 live chain targets in 76 selections. All deaths occur inside an open child's prephase. There are no such deaths at `1M` or `2M`. At `5M` and `10M`, the exact target set played in the control equals the full run's exact target set plus those actual victims. This family deliberately violates the literal M3 \(q\) condition. |

| `early-q` | Starter | Full / control whole-board plies | Full / control exact targets | Actual high moves that kill targets | Targets they kill |
|---:|:---:|---:|---:|---:|---:|
| 5M | P | 403,844 / 405,186 | 176 / 233 | 9 | 57 |
| 5M | S | 381,168 / 382,457 | 91 / 155 | 10 | 64 |
| 10M | P | 728,809 / 731,896 | 473 / 709 | 27 | 236 |
| 10M | S | 720,660 / 723,317 | 334 / 569 | 30 | 235 |

All 24 full runs are shorter than their controls, by 9–3,087 plies (at most 0.513% of the control length). Nobody directly lost a chain target to a root worker move in the 48 games; this does **not** mean no target was in a root cone. Each target is in a canonical cone. Across the eight `early-q` full games, below-threshold exterior choices kill 12,091 chain targets, versus 592 by the high exterior worker. In all 48 games the chain is already resolved when the packet schedule hands off to fallback; the reported length still includes the rest of the board.

## Finite fixtures and policies

The experiment does **not** implement the literal `M=128` theorem at feasible sizes. Even at `N=10M` a literal fine bin has width at most \(N(\log N)^{-10}<1\), so it cannot fill even one asymptotic packet. The empirical bins below are deliberately broad and the tags, capacities and price weights are finite analogues:

- The small-prime bins are `(5,7,11,13,17)`, `(19,23,29,31,37)` and `(41,43,47,53,59)`. Each splits into consecutive packets of lengths `2,3`; packet bisections are fixed and aligned. These packet frequencies are not the asymptotic optimized ensemble.
- `large-q` takes two small primes from different bins and any prime \(q>N^{2/3}\) with \(mq\in(N/2,N]\). Discard any \(q\) for which a bin would serve as both a high child bin and a lower bin within its suffix node. Keep up to 192 evenly spaced eligible \(q\)'s (by sorted index), preserving all of their qualifying chains.
- `stress-q` takes one prime from each of the last two bins and `2*isqrt(N)//3 <= q <= isqrt(N)`. `early-q` takes one from **each** bin and `isqrt(N)//12 <= q <= isqrt(N)//5`. Both use the same upper-half shell and require \(q\) larger than every modeled small prime. Neither is used to make a claim about the literal construction.
- P runs a tagged suffix draft with immediate local continuation through virtual claims, one skinny prohibition per harmful prephase reply, and static original-family cell priorities. The reserve tag is 2 or 3, chosen after any opening S move. Carrier capacity is computed from the exact fixed product, tag exponent and largest prime in its pivot bin. If a fixed prime is added at the same pivot, it is larger than the tag, so available capacity cannot rise. Child priorities use prefix debt weights with `K=.25` for `large-q`/`stress-q` and `K=.10` for `early-q`; these are specified heuristics, not proved lower certificates. Cell ties use ascending cell keys, child ties ascending labels. Once the plan ends, P plays the highest surviving label.
- S adapts `042d883:mixed_schedule.py`: greedy worker in increasing 1.3-ratio integer bands, squarefree exterior slots up to `floor(N^.79)` passing the exact `dz` exclusion, and canonical roots mixed in those bands or in the final roots-only band. Each upper-half tag has unit base price and at most one assigned slot per band; the chain designation does not enter S's scores. Discounts use the observed per-band cap `c/(c+1)`; tag weights are rounded to integer tickets at scale `10^9`. Greedy ties prefer the smaller slot. First P entry into a current live root starts normal service; repeat entries get the permitted local response (greatest live comparability within that cone, smaller label on ties). Premature cones lose their worker tags and are not serviced. When the worker is exhausted, S finishes available normal cones, then chooses the smallest live vertex other than an above-threshold exterior; only if none exists does S take the largest remaining vertex. Such forced cleanup plays are separately recorded and are not high worker offers.

## A legal indirect attack on a sparse large-q fixture

`sparse.py` uses actual integers at a 675-bit cutoff. Its 28 targets share the prime \(q=2^{607}-1>N^{2/3}\). The 28 consecutive primes just above \(2^{51}\) form three scaled aligned packets of lengths `8,8,12`. P opens `8` in both runs. The treatment forces S to play the product of nine primes from the last packet. The move is legal, squarefree, exterior, above `√N`, below `N^.79`, and passes the same exact band exclusion; this assertion is checked for every divisor of the move. It is **not** a claim that the increasing-band worker picks it on that turn.

The move kills **zero** exact targets arithmetically, but forces one compound skinny prohibition. With the same legal neutral fillers thereafter, the packet plan scores **27** targets instead of **28**, leaving the omitted target physically live. The replay stops when the packet plan ends; it does not simulate the rest of the 675-bit board or claim an optimal adversary.

## Artifacts and verification

- `data/paired.csv` reports the shared prefix, first divergent moves, whole-board lengths and exact scores. `games.csv` and `roles.csv` give fixture coverage, packet work, moves and actual removals by policy role.
- `data/exterior-events.csv` lists **every** above-threshold worker choice, including zero hits. `data/high-killed-targets.csv` attributes each actual chain victim to its move and records whether that target is played in the corresponding control.
- `data/cover-slots.csv` traces elimination of each eligible high slot incident to an initial chain target. Its live-incident counts distinguish a slot preempted by a carrier from one erased after its chain is gone. `data/stages.csv` distinguishes physical kills/exact plays from a branch abandonment or prohibition and its live incidence. `open_prephase` means the targeted branch was already open and a descendant prephase was under way.
- `data/sparse.json` is the complete sparse comparison summary.

An independent factorization replay checked every physical move, terminal exhaustion, shell and chain removals, canonical root/exterior eligibility, and slot attribution on **all 15,912,258 plies**. The small check separately recomputed every S choice using rational tickets on 80 complete matches, exercising both worker kinds, local service and fallback.

```sh
scratch=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1
g++ -O3 -march=native -std=c++20 -Wall -Wextra -Werror worker.cpp -o "$scratch/worker"
python3 check_worker.py "$scratch/worker"
python3 run.py "$scratch/worker" "$scratch/native"
python3 verify.py "$scratch/native" --hits "$scratch/high-killed-targets.csv"
python3 sparse.py > "$scratch/sparse.json"
```

These are empirical effects of explicit finite policies plus the arithmetic no-direct-hit observation. They do not compare minimax values, prove an exponent, or show that a full-strength exterior policy has no indirect effect on literal chains.
