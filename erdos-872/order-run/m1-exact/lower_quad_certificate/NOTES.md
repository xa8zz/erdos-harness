# Independent M1 fixed-law lower witness

Base checkout: `4d94735`, `erdos-872/order-run/m1-exact`. All changes here are scratch copies. No alteration of the degree-aware solver is needed.

## Native supports and old-bank choices

A trimer cell is a trapezoid in `(u,a)`, because both lines at fixed first shape fraction are affine and the native grid splits at `u=1/6`. Within it, the second atom is `b=(1-u-a)/2+y*min(3a-1+u,u,1-3u-a)/2`, and the third is the corresponding expression with `-y`. Subdivide the trapezoid on `a=1/3`, `a=1-4u`, and `a=1/2-u`. On each resulting polygon and at either end of the last relative coordinate `y`, all atom sizes are affine. `tight_support.py` enumerates every polygon vertex, including the three-line intersection, and rounds the resulting extrema outward; the extrema over `y` are at its endpoints.

`tri_vertices.py` also serializes those endpoint charts for the outer trimer price. For an old multiplicity vector `k`, let `s=Σ k_i a_i`. The bank is feasible on the entire cell if `s≤1` at every chart vertex; the same pointwise check for `1-s-Tu≥0` certifies `T` residual units for a tagged future packing. Both checks are affine on each polygon for an endpoint of `y`, and affine in `y` with the other coordinates fixed. The sidecar rounds `u` and every `a_i` up, so its nonnegative comparisons are directed. At a vertex with `u=0`, the check is simply `s≤1`. The integer min over positive-`u` vertices gives a directed lower bound for `T`; the inverse normalization upper is `ceil(Q²/(⌊QT⌋-Q))` when `T>1`. This does not assume that any fractional multiplicity is feasible.

For a quad atom `a_i`, denote by `F_i(t)` its size as a function of its reverse coordinate `t_i=t`, with the earlier relative coordinates fixed. `F_1(t)=1/t` and
`F_{i+1}(t)=F_i(2+s_i(t-1)) [s_i+(1-s_i)/t]`.
Both factors are nonnegative and nonincreasing in `t`, inductively. Each earlier relative coordinate, with `t_i` fixed, can only increase the preceding residual and thus increases `a_i`. Every later relative coordinate or the last reverse variable increases `t_i`; hence mixed corners give exact minima and maxima of the individual atom sizes. `tight_support.py` asserts that these bounds tighten every original interval and does not change any lower mass.

`tagcdf_tight.cpp` additionally uses `u+Σa_i=1` for subset bounds and enumerates old multiplicity banks for every proper outer high-root mask. It uses `min(Σ_{i∈S} a_i^hi,1-u_lo-Σ_{i∉S}a_i^lo)` for a selected sum upper bound. For an old bank, either that selected-sum upper bound plus the extra multiplicity cost, or the omitted sum lower bound plus `u`, supplies a valid residual-budget lower bound. Keeping the larger lower bound is valid. On a trimer with a vertex sidecar, enumeration uses lower rather than upper individual sizes as eligibility bounds and accepts only via the directed vertex checks; this includes potential vertex-admissible copies omitted by interval boxes. The exact tag recursion is unchanged except that rank ≤3 uses its native integer residual endpoints rather than rounding them again to a `1/2048` mesh. Quads retain the inexpensive coarser grouping rounded outward.

For parallel atom CDF evaluation a threshold index `i` only depends on indices at least `2i`, because every root residual is at most `1/2`. The parallel bands start at `ceil(end/2)`; all their dependencies are in prior completed bands. Within a resolving grid, per-cell contributions are exact integers reduced by addition, so threads do not alter the rounding.

## Proposal versus verifier

`propose.cpp` and `reverse.hpp` differentiate the finite tagged-proxy calculation: exact-branch argmin selections in the primal, reverse weights for nonsingletons and count/mass CDFs, a transpose moment solve, and a stationary bias for the marginal likelihood. Derivatives, exponentials and fitted weights are proposals, never part of a sign. `fit_law.py` implements the finite-state entropy updates and computes conditional shading credits using `lower_log`. `expand_policy.py` first lifts the old 16 previous-size bins to 64, initially with identical outgoing probabilities in every old bin. The enlarged chain has transient unused composite bins. The modified `trimer_rows.py` checks the exact active recurrent set in both directions and retains the strict all-row drift checks.

`sign.py` checks the positive log surplus at the requested exponent by applying the original directed slope bound to the **same** fitted `.602` law. No Monte Carlo number supplies a sign.

Passing `4096` as the optional last argument to `sign.py` uses a tighter native-prime slope. All prime cell endpoints are checked against the exact cubic grid. For noninitial prime cells the exact positive lower endpoint bounds `-log u`. In the first cell `[0,h]`, the raw density is the `u^{-c}` reference tilted by the increasing factor `1/(1-u)`, so the expectation of decreasing `-log u` is no greater than its reference value `-log h+1/(1-c)`. This follows by the nonpositive covariance of an increasing and a decreasing function. `lower_log` bounds the log in the directed direction, and the other ranks keep the original floor and small-tail allowance. The resulting slope uppers are `3.20326273910017` for the original law and `3.19997224690790` for the 64-bin standard fine law.

## High-cell refinement

`refine_native.py` uses the original directed Jensen mass formula on finer native grids: `(576,96,24)` trimer and `(96,32,16,16)` quad. `assemble_refinement.py` produces a new valid fixed law on those cells; a child's shaded integer mass is floored using the old parent shading ratio, so the old lower log credit is still directed for the child. The category probability rows remain fixed, but this refinement **changes the within-category law**; compute its own likelihood credit and slope.

`split_same_law.py` instead creates a pure pricing view of the old law. For original cell weight `w`, original true raw mass upper `U`, and subcell true raw mass lower `l_D`, allocate `floor(w*l_D/U)` to `D`. This is at most the weight of that subcell in the true conditional distribution. The leftover component still lies on the original envelope. The script verifies exact equality of every old and new category mass. For this representation use the original body file, original likelihood credit, and original slope file, not the split pricing view as a likelihood input.

## Matched small-grid checks

At `32 8 2 1536 43`, all numbers below are the exact directed log surplus at `.602`, not signs at `.6018`:

| Pricing and law | Log surplus |
|---|---:|
| Original cells, original law, reference tagged solver | `-0.00053672503671` |
| Original cells, first adjoint law fit | `-0.00047774122451` |
| Tighter native cells and subset conservation, first fit | `-0.00036125964493` |
| Also exact high-root old banks and native smaller-rank residual endpoints, first fit | `-0.00028304009071` |
| Also 64-bin stationary previous-size fit, standard fine mesh | `-0.00017537431222` |
| Also trimer vertex banks, standard fine mesh | `-0.00011651432800` |
| Also refined native trimer and quad fine mesh | `-0.00000476798405` |

The final matched comparison improved all 256 trimer category/age cost entries and left all 2,176 other entries identical. The largest trimer entry reduction was `0.108535806`. Serial and two-thread small-grid matrices were byte-identical.

The same-law pricing view in `base-split.fine` has 2,507,712 rows, with 95.133968% of trimer and 95.485056% of quad weight moved to smaller envelopes. For a separate same-law likelihood improvement, `same_law_bonus.py` takes the maximum of the old native lower mass and the sum of the disjoint child native lower masses before recomputing each original cell's integer log ratio. At the original 192 grid with its original cost matrix, this changes the log lower bound from `0.00012124231562` to `0.00012638641445`.

## First positive `.60184` sign

The pilot law on `384 10 2 16384 112` gives the exact `.602` log surplus `52532926800/10^14`. Its tightened native-prime slope upper is `321153099357219/10^14`. Hence the fixed-law crossing upper is
`32213605481040973/53525516559536500 = .6018364240391728…`. Direct sign replay at `.60184` gives
`P_clone,full ≥ 625007177693142781/312500000000000000 > 2`.
The `.6018` pilot sign is not positive.

```sh
python3 sign.py pilot.policy pilot384-result.cost pilot.bonus tight-pilot.fine .60184 4096
```

`pilot384-result.cost` was generated from `pilot.policy`, `tight-pilot.body`, and `tight-pilot.fine` with `tagcdf_tight.cpp` before the optional trimer vertex sidecar; the cost SHA-256 is `1fd013391b35d3388627fb8485f3bb8ee670130ff484a55309f8dd6ae42675ee`. The remote integer matrix completed; its remote `python` alias was absent, and the separate local arithmetic replay above uses `python3`.

## Positive `.60173` sign with the refined native law

The 64-bin fine law on `384 10 2 32768 160` with the larger native mesh gives the exact `.602` log surplus `87095672767/10^14`. The original slope already proves the `.6018` sign; the native-prime slope upper `319937273165581/10^14` gives the fixed-law crossing upper `96257571386456381/159968636582790500 = .6017277726602304…`. At `.60173`, exact sign replay gives log surplus `71260901229313/10^19` and pressure at least `10000071260901229313/5000000000000000000 > 2`. At `.6018`, the pressure lower is `500115541090669419/250000000000000000`.

```sh
python3 sign.py fine64.policy large64-384-result.cost large64.bonus large64.fine .60173 4096
```

The matrix SHA-256 is `341279db6ecc04d50a8eb9091f993a0c5879add98301b8b540f56f736827ca32`; the recorded integer local arithmetic replay is `large64-384-certified-60173.txt`. `compact-large/` contains a deterministic source replay with about 2.5 MB of immutable compressed policy/weights and no raw cells; `bash replay.sh ./work .60173` reconstructs and checks the raw/shaded refinement, tight supports, vertex chart, tagged cost matrix, and sign/slope.

## Quad-normalized `.601704` sign

Write `R_j` for the residual after the first `j` atoms, and let `γ_j=1-k_j` with `k_j=0` for an omitted axis. The normalized partial sum `w_j=Σ_{i≤j}γ_i a_i/R_j` satisfies
`w_j=(t_j w_{j-1}+γ_j)/(t_j-1)`, with `w_0=0`. The ratio is increasing in the previous `w`. Given its lower bound, the ratio is nonincreasing in `t_j` when `w+γ_j≥0`, and nondecreasing otherwise. Use the corresponding outward endpoint (upper or lower respectively), then round the result down. A singular unfavorable endpoint `t_j=1` yields no offer. With this calculation, `1+w_4` is a lower bound for the normalized residual `(1-Σ_j k_j a_j)/u`. A nonnegative bound certifies the old direct packing; a positive one supplies a tag budget. This uses the same native reverse domains and keeps the current support-bank alternatives as well. The `quad_vertices.py` chart stores `t` endpoint bounds at scale `2^28`; `tagcdf_quad.cpp` implements the directed recurrence. No additional arity or degree split is used.

The dyadic resolving bands may have distinct counts. The C++ lookup checks that the resulting index is the first grid point at least as large as the requested argument. The unequal-band inverse was checked independently against binary search at 656,387 grid-edge and random points. The run used most to least significant counts `640 576 512 384 256 160 96 64 40 24`, tag mesh `32768`, cutoff `160`, and bank range `2`.

This gives `.602` log surplus `94941418874/10^14` and the unchanged slope `319937273165581/10^14`. The fixed-law crossing upper is `96253648513402881/159968636582790500 = .6017032498966607…`. At `.601704`, the pressure lower bound is `12500029998252123503/6250000000000000000 > 2`; at `.6018` it is `500154769821204419/250000000000000000 > 2`. The exact cost SHA-256 is `92f60941e62ee55a90e98685ae94c78b86d53d8886d5dc86919f37d06ea588ea`.
