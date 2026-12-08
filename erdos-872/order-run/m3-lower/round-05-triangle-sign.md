# An exact supercritical sign for the physical triangular pivot ledger

**Static, all ranks.** At `c=13/20=.65`, `0<u≤.49`, the canonical
one-pivot kernel with genuine dyadic groups, additive holes grouped by
**smallest present pivot**, and the mandatory half per high has a
finite-state minorant with pressure `≥1.002828834>1`. This statement
is not itself a lower bound on the actual game. The triangular local
mechanism is described in [checkpoint 04](round-04-triangular.md).

## Variables and the all-rank tail

Append an inner pivot to a descending high history. Its residual
fraction is `u`, so its size is `1−u` in units of the entering
residual. Write `v₁,v₂,…` for the preceding gaps from nearest to
farthest and `P_l=∏_{j≤l}v_j`. Earlier high `l` has size
`a_l=(1−v_l)/P_l` in these same units. Every non-prefix row with this
pivot is specified by a nonempty omitted subset `M` among the earlier
highs. Its conservative dyadic hole is

```
  1/B_M,   B_M=2^floor(log₂(1+k_M)),
  k_M=floor((1+Σ_{l∈M}a_l)/(1−u)).
```

The certificate rounds strict capacity thresholds toward fewer
clones. With `e=Σ_M 1/B_M`, `g=[1−e]_+`, the one-step mass at `c` is
`g(u) μ_c(du)/2`, `μ_c(du)=u^(−c)du/(1−u)`. The product over all
incoming pivots counts the per-pivot union guarantee; a product of
coupons grouped by first omitted high would be a different operator.

The seven nonempty subsets of the three most recent gaps are charged
individually. For a farthest omitted position `l≥4`, half of the
`2^(l−1)` subsets also omit `l−1`. A dyadic hole is at most
`2(1−u)/(1+Σa)`. For the half omitting both use
`a_l+a_{l−1}=(1−v_l v_{l−1})/P_l≥(1−T v_l)/P_l`, `T=.49`;
for the other half use `a_l≥(1−v_l)/P_l`. Thus all far terms cost
at most `(1−u)·8P₃·S_deep`, where the upper-bound state for earlier
history updates on a new digit by

```
S' = v/(1−v)+v/(1−Tv)+2vS.
```

This prices every older rank, including arbitrary length. Pad a short
initial history by artificial small older gaps (counting extra holes
only weakens the lower bound).

## Reproduce the integer sign

From `erdos-872/order-run/m3-lower/`:

```sh
build=$(mktemp -d)
python3 triangular-cert/grid.py > "$build/grid.h"
c++ -O3 -std=c++20 -Wall -Wextra -Werror -I "$build" \
  triangular-cert/certify.cpp -o "$build/certify"
"$build/certify"
```

For `.49` the output is

```
triangular half-normalized lower ratio 1002828834000/1000000000000 at row 1135532; initial witness 1000000000
positive states 1029891; terminal-safe 902035; can reach terminal-safe 1029891; max length 3; minimum positive witness 1/1000000000
```

The three history coordinates have respectively 64, 32 and 16
bins. The `S_deep` grid has 36 bins of width `1/8`, capped at `9/2`.
The entering digit is integrated on `128` bins with endpoints
`u=.49(j/128)^(3/2)`. `grid.py` bounds these endpoints and their
`u^(7/20)` values by integer comparisons. On each cell use upper
endpoints for the history gaps (lower-bound all `a_l`, upper-bound
`P₃`), a lower endpoint of the new `u` to charge holes, and a
conservative upper scalar and destination. Throw away transitions
exceeding the scalar cap. The cell mass lower bound is
`(10/7)Δ(u^(7/20))/(1−u_lower)` including the half.
Floating iteration only proposes a positive integer test vector.
Every final row ratio and the zero-state support check are integer
computations. The row sums times the bounded test vector fit in
64 bits: the row mass is bounded by
`(10/7)T^(7/20)/(1−T)<3`, in the program's units; the cube products
and directed spectral comparisons use 128 bits. The witness is
nonincreasing in the upper scalar index, as separately asserted.

For `T=.475` generate the header with
`grid.py 96 48 24 19 40`; the minimum lower ratio is `1.000278727`.
The `.49` certificate suffices for the sign. The positive margin
allows a sufficiently tiny fixed cutoff `u_min>0` at the lower
endpoint and a small perturbation of the tilt. In the finite witness
the minimum nonzero coordinate is positive; the perturbation loss is
uniform over its finite positive support.

## A usable boundary interface

The endpoint safety check selects states whose *entire* tail-inclusive
hole upper bound, with `u=0`, is at most `7/8`. Hole costs are
nonincreasing in `u`; thus a new arbitrarily small fixed positive
terminal digit can be used from a safe state with `g≥1/8`. A breadth
calculation on positive integer transition weights and positive test
states proves that every positive state can reach a safe one in at
most three steps. Choose a small interior subinterval of each such
transition if needed. This is a fixed positive-probability connector,
not a claim that every state is itself terminal-safe.

Let `h` be the finite test vector restricted to its positive states
and `Z_s=Kh(s)/h(s)≥λ>1` for the conservative minorant (discard
zero destinations). Sample digits from
`P_s(du)=g_low(s,u) μ_c(du)h(s')/[2Z_s h(s)]`.
Then each positive physical path integral dominates the corresponding
Markov-path mass times `λ^d h(start)/h(end)`. Also, for any segment
of length `l`,

```
 E[∏segment (2u/g_true) | starting state] ≤
 (max h/min h)(∫₀ᵀ u μ_c(du)/λ)^l .
```

This follows by telescoping and cancelling `g_low≤g_true`; the
integral is `<.57` at `.65`. It holds in the physical orientation.
It is a candidate tool for controlling two end-debt sums in a game
restart, not a substitute for proving their targetwise coefficients.
