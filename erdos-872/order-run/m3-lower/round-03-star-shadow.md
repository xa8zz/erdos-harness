# A hereditary guard must contain a repeated pivot jointly

**Scope.** These are finite reserve statements, a fixed-arity transfer, and an
actual counterexample to an interface between stages. They are not a new
asymptotic estimate for the game. The two- and higher-row all-subsets reserve
is proved separately in [the matching argument](round-03-diffuse-reserve.md).
This note explains exactly what typical-star regularity also buys, and what
neither a per-row density nor a perfect matching by itself buys.

## Arbitrarily adaptive label sets defeat rectangle discrepancy

Let a fixed linear `k`-uniform template family `H` on `m` labels have
`M ≫ m` edges, maximum degree `O(M/m)`, and many edges in each
constant-density label subset. Given `R` rows, choose independent binary
vertex colours `c_f` for each row and one shared fair bit `η_e` per template.
If `e` is monochromatic `d` in `c_f`, assign `(f,e)` to the row exactly
when `η_e=d`; if mixed, use an independent fair bit. For each ordered pair
of different rows set `B_fg={v:c_f(v)=0,c_g(v)=1}`. It has expected density
`1/4`, concentrates uniformly for `log R=o(m)`, and **not one** template
contained in `B_fg` is owned by both rows. In particular even this
factorization of `B_fg` into a restriction in each row is not enough.

Ordinary unweighted two-sided rectangle control does not preclude this.
Conditional on all `η_e`, different rows are independent. For any column
set `Y`, the expected row sum need not be exactly `|Y|/2` conditional on
`η_e` for mixed probabilities in general, but here the equal probabilities
of all-zero and all-one cancel it exactly. Bounded differences for the
`m` vertex bits and mixed coins give
`Pr(|row(Y)−|Y|/2|>εM | η) ≤ 2exp(−c_k ε²m)`.
The probability that at least `εR` rows fail this bound for a specified
`Y` is at most `binom(R,ceil(εR)) [2exp(−c_kε²m)]^{ceil(εR)}`.
Union over `2^M` column sets costs `M log 2`: choose, for example,
`R=m²`, `M=O(m log²m)`, and let `ε→0` slowly. Every row-set/column-set
rectangle then differs from half by `O(εRM)`. Thus both the cut conclusion
and the adaptive failure occur in the very same incidence matrix.

The all-`A` independent within-row matchings in the companion note address
this stronger problem directly. It is not a consequence of cut discrepancy.

## Fixed-size packs: stars transfer common eligible degrees

Let `H` be linear, `k` fixed, degree at most `D→∞`, and average degree
`(1−o(1))D`. Imagine a support `I` of `r` high coordinates, with `N_I`
possible row assignments. On the board `(rows_I,e)` the eligible mask
`E_I` is fixed before play. Each eligible slot can be served; a routed S
reply can take at most one not-yet-served eligible slot. No unsettled
proper divisor is now allowed to take multiple slots. Extra already-down
slots help P, and sparse prehits can be removed. The required sparsity is
relative to the tested stars on average; a total `o(N_I |H|)` gives this
outside `o(m)` stars by incidence counting.

Use a shadow draft to get a protected `X_I⊆E_I` with near-half parity
on the whole board. A virtual P choice designates one available already-down
slot; an S miss/pass may be replaced by one artificial shadow discard. Use
the normal immediate continuation through virtual claims and route a real
hit to the appropriate active board only once. The shadow balance concerns
the chosen subset, not all of physical `D`. Extra physical down slots are
not deficits. When a later phase needs a physically complete interval of
cheaper *types*, leftover live shadow discards must be settled physically,
or handled as a separate live-mask case; a shadow discard is not `U`.

For each vertex `p` consider all cylinders on `(rows_I,e∈star(p))`,
where an elementary cylinder omits any one input coordinate (the **whole
template** `e` is one input). Include complements of these tests *inside
the star* as additional weighted tests. The log class count on one star
is `O_r(N_I + N_I D Σ_{j∈I}1/m_j)` where `m_j` are row-pool sizes.
There are `m` stars. The ES greedy potential of M1, applied to this class,
has one-sided discrepancy `o(N_I D)` per test provided

```
1/D + sum(1/m_j) + log(m)/(N_I D) -> 0 .
```

Here the quadratic variation of a test is `O(N_I D)`, not the size of
the entire board: only slots *in the tested star* affect its price.
On a P step maximize the incident price, multiply each included test's
price by `1−λ`; multiply on an S hit by `1+λ`; take `λ` to balance the
test-count logarithm and the quadratic term. This gives
`2|X_I∩C|−|E_I∩C|≥−o(N_I D)` uniformly for the tests.

Global shadow parity gives `Σ_p(2|X_I∩star(p)|−|E_I∩star(p)|)=O(k)`
because every template has exactly `k` vertices. Combined with the one-sided
estimate this makes the total star imbalance `o(N_I D)` on all but `o(m)`
stars. Applying the one-sided bound to a test's within-star complement
therefore yields **two-sided** `o(N_I D)` discrepancy there. This need
not hold at every individual vertex.

For a high tuple `γ` and a fixed list of its distinct coatoms, let
`D_X(γ,p)=Σ_{e∋p}∏_I X_I(γ_I,e)`; define `D_E` similarly.
If there are `ℓ` coatoms then

```
  E_{γ,p} [ (D_X − 2^(−ℓ) D_E)^2 / D² ] = o(1).
```

In the squared/mixed expansion use two independent star draws `e,e'`.
When replacing a factor at `e`, first freeze `e'` and coordinates outside
the indicated face. The same coatom at `e'` omits `e`; every other coatom
at `e` omits a high coordinate of the face being replaced. Their product
is a legitimate cylinder, even though play was adaptive. The diagonal
costs `O(1/D)` after normalization. Atypical stars/rows have bounded
contribution. This argument is relative to the **common** eligible
graph: two individually regular masks can have disjoint intersection.

In the special all-proper-support board, if `E_I` is the product of the
actual shadow-guard masks for the strict subsupports of `I` on the same
template, up to negligible prehits, substitute recursively. Choose a
largest remaining face in each template copy; after replacing its guard
by half its eligibility, insert the masks of its smaller faces and deduplicate
Boolean factors. Reverse face order retains the cylinder condition.
Every nonempty proper high face appears once per copy, giving typical
degrees `(2^(−(2^d−2))+o(1))D` for fixed `d` and near-regular base `H`.
With a nonfactorizing extra eligible mask the preceding *relative* estimate
is all that follows. Nothing here gives a rate for unbounded `d`.

## Matching an almost regular common graph

Suppose the common graph has degree `≤D` everywhere and
`(c+o(1))D` on all but `o(m)` vertices, `c>0` fixed.
Take `Δ=(c+o(1))D` rounded up with slack tending slowly to zero. Trim
incident edges while degrees exceed `Δ`; the total count trimmed is
at most the sum of positive degree excesses, `o(mD)`. The average
remains `(1−o(1))Δ`. Low-degree exceptions preclude applying an
all-vertices regular theorem directly.

Make `kq` disjoint copies for a prime `q>max(Δ,k)`, indexed by group
`j=0,…,k−1` and `x∈F_q`. For each original vertex `v` of deficit `h`,
add the edge `{(v,j,x+ja):0≤j<k}` for every `x∈F_q` and
`a=0,…,h−1`. Every copy of `v` receives exactly `h` incidences.
Two vertices in different groups determine at most one slope edge;
two vertices in the same group cannot share a slope edge. Internal-copy
edges were linear. The enlarged hypergraph is `Δ`-regular, codegree
`≤1`. Pippenger–Spencer for fixed `k` edge-colours it with `(1+o(1))Δ`
colours. Restrict to any one original copy: its largest colour class has
`(1−o(1))m/k` disjoint original edges. For `k=2`, ordinary simple graph
edge colouring suffices.

**Use in the endpoint game.** In one common suffix skeleton `s`,
`se∈D` protects the gcd of carriers in different high rows. For one row
`r`, establish `sr∈D` and `srp∈D` on the live labels `W_r` before
playing the truncated slots `sr·(e∩W_r)`. Two different templates in
one row meet in at most one pivot, so their gcd is already down.
One S hit therefore removes at most one live slot. Template identity
survives truncation in all rows; labels of a later common surviving
set are still present in all the corresponding guards. An empty
truncation gives no useful label. In *untagged raw comparable-deletion
play*, directly playing a small `srp` can kill intended multiples; the
endpoint convention is to choose a maximal live multiple of the request.
Timing, proper ancestral rows and joint-slot prehits still need work.

## Finite counterexamples to carrying the matching across a restart

1. In the raw board `n=10^9`, use `q=107,f=101,g=103`, pivot labels
   `3,5,7,11`. The old (missing `q`) pair guards are
   `16fg·(3·5)` and `16fg·(7·11)`; both current coatoms `8qf`, `8qg`
   guard the two pairs `3·7,5·11`. All six proposed plays are legal with
   the interleaved neutral primes in the checker. Both the old and the new
   matchings are perfect; the new coatoms even agree. The legal S attack
   `218463=fg·3·7` kills `23375541=qfg·3·7`. The old guard never
   contained `3,7` **together**. Perfect matching sizes are not enough.
2. In the actual endpoint board `n=100000` take `p=97,101`,
   `d=89,103,107,109`, and eight upper-half targets `6dp`. Play the
   twenty guards `576d,8dp,9dp`, each exceeding `n/2`, with neutral
   prime replies between them. Compare two final S replies: another neutral
   prime, or the minimal live `9797=97·101`. In both states all eight targets
   are live and their only proper live blockers are `6p`, one per
   four-target group. In the first state P plays `58782=6·97·101`;
   afterwards every target is safe from proper blockers and P gets four.
   S can always take a minimal live divisor of some target, erasing at
   least one target per turn, so four is optimal. In the second state no
   single carrier secures both groups. After P's first choice S erases
   one unprotected group and then takes targets: at most `1+ceil(3/2)=3`
   for P. Conversely P starts with an exact target; if S immediately
   erases the other group P gets two more, otherwise P secures that
   group next by choosing one of its exact targets. Thus the actual
   **P-only endpoint minimax is four versus three**. This is not a
   counterexample to a policy that enforces hereditary joint containment.

See `check_star_restart.py` for both histories, a third `n=900` carrier
witness, the two-copy face checks, the finite exact regularization and
the adaptive-mask example. No Lean claims.
