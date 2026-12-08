# M2 Hour 2 — full-board wall, a genuine depth-three saving, and a family cap

**Main verdict.** The explicit above-square-root sieve does **not**
shatter \(0.63\). In fact no optimally priced label-symmetric static
product of arbitrary divisor offers reaches \(5/8\). The shared-core
endpoint operator has a genuinely non-product, extensive saving starting
at depth three, but its prevalence against arbitrary play on the full
board is unproved. **No change to the overall minimax upper exponent.**

| Question | Result and boundary |
|---|---|
| How far can all-range static pricing go? | [Universal clone wall](static-wall-5-8.md). On prime-only paths, conditioning on the next prime and cloning the remaining support gives a rational lower kernel ratio \(2.0124444917>2\) at \(5/8\). Even before considering composite-root cones, no such product transfer contracts. The explicit mixed strategy separately fails at \(0.63\), lower mass \(2.008339409>2\). |
| Can a real off-target core selection make a larger difference? | [Depth-three guard](depth-three-core.md). In a virgin \(p\)-fiber with two small columns \(a,b\), \(m\) high rows, and targets \(pha,phb\), forbidding the *carrier* \(ab\) changes the upper-target mean from \(3m/8+O(1)\) to \(5m/16+O(1)\). No target contains \(ab\). The difference \(m/16+O(1)\) persists **unweighted** and for two odd labels. This is an actual conditional integer-fiber theorem, not a full-board gain. Exact thermographs also refute submodularity of the common-core functional on four reachable core statuses. |
| Can that saving be summed over arbitrary label pairs? | [No, not in a diffuse guarded pool](diffuse-or-concentrated.md). With capacity \(k\) and a robust \(k\)-pack in every \(s\)-set, a single max-minimum rule loses at most the weight of the top \(s\) columns from the usual P capacity guarantee. When that mass, row maxima, and shared-phase exceptions are negligible, the *actual* depth-three mean recovers the static product \(k/[8(k+1)]\) times total cell weight. A [sparse linear reservoir](reserve-and-endpoints.md) enforces robust packing at fixed gap; it need not survive through incompatible composite coatoms. |
| How well can S hold M3's published `011b014` program? | [True family upper](balanced-target-upper.md). For both starters, against arbitrary P, all selections in its debt-filtered target family are \(O(n/\log^{2/3}n)\). Its own prescribed non-target P moves are \(o(n/\log n)\), giving the same upper on program plies *before unspecified fallback*. The renewal operator has one state and a rational upper ratio \(0.987836767<1\); its numerical limiting threshold is near \(0.6711\), not an exact game exponent. The direct unrestricted pure-prime lift has its own threshold near \(0.60216\). |
| Is there a global upper criterion other than a static coupon? | [Endpoint boundary scheduling](priority-boundary.md). With least-live S, a terminal ideal is attainable exactly when its maximal donors and ascending minimal nonmembers admit a release/deadline permutation. This is a full-board extremal formulation for that S policy, not yet an asymptotic estimate. |

The \(2/3\) target-family upper is consistent with a lower \(n/\log^{9/13} n\).
It does not cover later, differently admissible M3 families. The \(5/8\)
obstruction is to a proof system, **not** a lower bound on \(L\) or an
upper bound on the game's critical exponent. In particular the endpoint
reduction does not turn a static price obstruction into a global conclusion.

**Reproduction** (from this directory, stock Python):

```sh
python3 clone_transfer_wall.py
python3 prime_chain_ceiling.py
python3 target_renewal.py
python3 core_mean.py
python3 pack_tests.py
python3 priority_boundary.py
```

The first three have rational sign tests. The fourth computes piecewise
rational thermographs from the two stops, replays four reachable
core histories, and runs four small core minimax relaxations; in those
small samples both ascending and greedy-mean S match the optimal
auxiliary P-first value. The fifth tests 84 exact weighted star means,
170 adversarial weighted packing games, and 20 pair-protection schedules,
each against all 8,008 tested 10-subsets. No asymptotic frequency is
inferred from those boards. No Lean claim.

**UTC wall clock through the final evidence check:** 03:59:16–04:54:31,
**55m15s**. By dominant activity: **30m58s theory/proof**, **14m46s
empirical implementation and tests**, **9m31s audit/scope**, **0m00s
Lean**. Empirical windows: 04:02:54–04:05:55, 04:07:44–04:09:27,
04:24:37–04:27:29, 04:29:09–04:32:53, 04:47:36–04:51:02. Audit:
03:59:16–04:00:24, 04:21:28–04:23:01, 04:41:11–04:44:32,
04:51:02–04:54:31. The other intervals were theory/proof. Background
jobs are not double-counted, and version-control handoff follows this
research cutoff.
