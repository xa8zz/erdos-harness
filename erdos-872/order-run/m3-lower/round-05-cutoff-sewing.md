# A uniform two-end restart and a strict `.65` crossing

**Both-starter lower theorem.** For some absolute `ε>0`,

```
             min(L(n), L_S(n)) ≫ n/(log n)^(13/20−ε).
```

The proof combines the [actual cutoff ledger](round-05-cutoff-game.md)
with the [directed finite-state sign](round-05-triangle-sign.md).
It requires only a single fixed (possibly enormous) cutoff and block
length before sending `n→∞`. It does not prove optimality of the
result. All formulas below index highs from largest downwards.

## Both boundary charges in the right orientation

Use `z=E/(WA)` for old debt, `u_h`, `g_h`, `x_h` and `R_h` as in
the game lemma. Put

```
b_h=2u_h/g_h,       a_h=2(1−u_h)/g_h.
```

These letters denote boundary factors, not the singleton clone count.
For a block of length `D`, the normalized new mixed bill and the next
normalized inherited debt given by the game lemma satisfy

```
κ ≤ Kz/[4(1−T)] Σ_{h=1}^D ∏_{v=h}^D b_v ,

E'/(W'X) =
 [ z∏_{v=1}^D b_v + Σ_{h=1}^D a_h ∏_{v<h} b_v ]/(1−κ).
```

For the first formula, a mixed support whose first omitted high
is `h` has already received every larger prefix's gross `g` cap;
`R_D/x_h=(u_h/(1−u_h))∏_{v>h}u_v`. For the second, a ban ending
at high `h` was priced at the prospective lower main `G_{h+1:D}`.
Thus one charge exposes small-end products and the other large-end
products. Bounding high bans by raw `W` or dropping all previously
earned gross caps would instead leave a spurious inverse of the
*entire* block survival on every summand.

## Supercritical path sampling

Fix `c=.65`, `T=.49` and `μ(du)=u^(−c)du/(1−u)`. The integer
certificate has positive initial state and positive-support test
vector `f` of finite ratio `max f/min_{f>0}f`. On positive states
there is a conservative density `g_low(state,u)` (including zero
on illegal transition subcells), bounded above by the actual
triangular `g` of any compatible history, with

```
Z_s = [∫ g_low(s,u) f(s') μ(du)/2]/f(s) ≥ λ>1.
```

The destination is the upper, conservative, quantized successor.
Use the fine integration subcells of `triangular-cert/certify.cpp`;
the directed mass of each is no larger than the corresponding
integral. A finite common lower trim `u_min>0` preserves both
strict excess and positive connector arcs. This follows from
absolute continuity of the finitely many integrals and the positive
minimum of the nonzero test entries. One can shrink open intervals
inside any connector arcs as needed. Also, positive transitions
have a uniform positive lower `g_*` since the state/subcell set is
finite. Short starting history is bounded by the padded state zero.

Define a true auxiliary Markov law

```
P_s(du)=g_low(s,u) f(s') μ(du)/(2 Z_s f(s)).
```

Restriction to positive states is implicit. On any positive event
of `m` interior digits, the raw tilted path mass `∏ g_h μ(du_h)/2`
dominates its probability under this law times
`λ^m min f/max f`. No game randomization or independent masking
assumption is involved. Uniformly in the entering past,

```
E_P[∏segment b_h | start] ≤ (max f/min f) q^length ,
q = [∫₀ᵀ u μ(du)]/λ < .57 .
```

Indeed `g_low/g_h≤1` at each multiplication and `f` telescopes.
The integral is at most `T^(2−c)/[(2−c)(1−T)]<.57`.
Accordingly, for **any deterministic** `m`, the prefix sum
`Σ_{h≤m} a_h ∏_{v<h}b_v` and the suffix sum
`Σ_{h≤m}∏_{v=h}^m b_v` both have uniformly bounded expectations
(`a_h≤2/g_*`). The expected full product is `O(q^m)`. Markov's
inequality gives a fixed positive probability of a joint event on
which both sums are bounded by a constant `C₁`, and the full product
is below any prescribed fixed threshold provided `m` is large
enough. No stopped-path change of measure is needed.

## Uniform good block with one fixed shrink slab

Every positive state can reach a certified terminal-safe state in
at most three positive transitions; this is explicitly checked by
the integer program. Append one such connector from each current
state, chosen from a fixed positive-mass set of its transition
subcells, so the raw tilted connector mass is uniformly at least
`p₀>0`. Its length is `0,1,2` or `3`. These connector digits have
bounded `a,b`; therefore they enlarge the two good-event bounds by
only fixed constants. The full prefix product remains below a small
prescribed constant on the good event, by taking the original
`O(q^m)` threshold sufficiently small.

Append **one more** last digit `u_D∈[η₀/2,η₀]` for a small fixed
`η₀>0`. Terminal safety gives `g_D≥1/8` down to zero; there is no
need to continue the bulk chain from this exceptional digit.
Consequently `a_D≤16`, `b_D≤16η₀`. The whole suffix sum after this
digit is at most `16η₀` times one plus the previously bounded suffix
sum. The large-end sum stays uniformly bounded independently of `η₀`.
Use the following order of constants to avoid circularity:

1. Choose the joint prefix/suffix good-event bounds and the connector
   constants. Choose a constant `M≥2` so large that the final large-end
   sum (including the last term `≤16` times the preterminal full
   product) is `<M/2`. For sufficiently large `m` require the final
   full product `<1/8`; it suffices to impose a fixed smaller threshold
   on the interior full product and use `b_D≤16`.
2. For **every incoming `z≤M`**, choose `η₀` so small that `κ≤1/4`
   by the small-end bound; also require `4eη₀<1/2`. These choices
   cost only fixed positive terminal tilted mass, independent of `m`.
3. Now `E'/(W'X)≤(M/8+M/2)/(1−1/4)<M` uniformly. One can use the
   smaller common main `2^(−D) WG(1−κ_max)` calculated at `z=M`
   in place of the true smaller debt; the same bound on the next
   normalized ratio holds.

The initial low singleton state has `W=1/2,E=A`, hence `z=2`.
All good-event restrictions may use the worst entering value `M`;
the resulting block family does not change with the previous
state. This is the restart invariant.

There remains the geometrical issue of having a single physical
high/low cutoff rather than a different one at every sampled
trajectory. After the `m` interior digits and the bounded connector,
`−log R_{D−1}` lies in an interval of length `O(m)` because all
these digits lie in a fixed positive compact range. Pigeonhole
one unit-length slab and one connector length, losing at most
`O(m)` in raw tilted mass. Thus, for one fixed `H` and arity `D`,
`e^(−H−1)≤R_{D−1}≤e^(−H)` throughout. Set `τ=e^(−H−1)/4`.
Every earlier high has normalized log at least
`(1−T)R_{D−1}/T>2τ`; the last high is at least
`(1−η₀)4τ>2τ`. The remaining normalized low sum is
`R_D≤η₀e^(−H)=4eη₀τ<τ/2`, exactly the separation in the actual
game lemma.

Including all fixed good-event factors, the bounded connector,
terminal digit, the slab, and the factor `1−κ_max≥3/4`, the
unrescaled tilted block mass is at least `C λ^m/m` for a constant
`C>0` independent of `m`. Thus for **one fixed sufficiently large**
`m` it exceeds one strictly. There is no need for a bound uniform
in the game-board size as `D→∞`; we fix `D,τ` first.

## Remove discontinuities before the arithmetic transfer

For this fixed block all high logs are normalized away from zero
and there are finitely many supports, dyadic capacity thresholds,
certificate cells, viable connectors and good-event comparisons.
Canonical capacity equality surfaces have measure zero: for fixed
larger coordinates the capacity
`(1+Σ a_l)/(1−u_h)` is strictly increasing in `u_h`. All profile
measures used above are absolutely continuous. Remove small
neighborhoods of the boundaries; by the strict mass and debt
margins retain a finite union of interior boxes with tilted mass
`>1`, a common slab/cutoff, uniform clearance at the floors, and
uniform `z'≤M`. For the good-event inequalities one may first
enlarge the Markov thresholds slightly, keeping the numerical
`1/4,1/8,M/2` conclusions strict. Within fixed capacity/transition
cells all products/sums used in these inequalities are continuous.
The canonical bin upper endpoints, actual shell budget and nominal
log sums then give the same dyadic pure-group sizes for sufficiently
large `n`. This also settles hard-cap versus guaranteed-main equality
at the level of individual bin fibers.

Let `b=1−c=.35`. With entering lower log sum `A` fixed, generate the
block from inner to outer. A one-digit relation is
`s=A(1−u)/u`, hence `ds/s=−du/[u(1−u)]`; iterate in this order
to obtain the triangular Jacobian. The new log sum is `X=A/R_D`.
Therefore

```
(X/A)^(-b) ∏ ds_h/s_h = ∏ u_h^(−c) du_h/(1−u_h).
```

The proved strict tilted block inequality uses precisely the desired
reciprocal prime measure with that tilt. Since the block increment
`log(X/A)` is bounded on the retained fixed boxes, the same strict
inequality holds at some `b'>.35`. On the compact boxes the
multidimensional discrete prime-bin sums converge uniformly under
translations in `log A`: use the usual Mertens quantile coupling
between Lebesgue `d log log p` and retained reciprocal-prime mass,
with cutoffs at least `Y=exp((log n)^δ)`. Thin bins individually
require no PNT. Equivalently use a slightly smaller finite union
of rectangles in log ratios, keeping the strict margins.

Run the block renewal until one maximum increment short of the
upper `log log` boundary. Undo the tilt by backward induction,
starting from a singleton in a fixed-width lower entry interval.
There is no path ambiguity: the number `D` per block is fixed;
from the low end group the primes after the singleton in consecutive
`D`-tuples. Stop after the stated upper boundary, fixing a unique
length for each path. Pigeonhole one total small-prime count at cost
`O(log log n)`. Choose the small fixed endpoint loss `δ>0` with
`(1−2δ)b'>.35`. For each resulting small product `n^o(1)`, append a
final prime in its dyadic terminal interval, obtaining `≫n/(m log n)`
choices uniformly. Use the ordinary top-root half-draft with main
`.49W`, valid since `E/(W log q)≤M A/log q=o(1)`; its shared dyadic
cells contain all future high groups. The errors in the game lemma
are `o(n/log n)`. Thus actual endpoint down mass in the upper half
is `≫n/(log n)^(13/20−ε₀)` for some `ε₀>0`, up to polynomial
log-log losses. The established both-starter endpoint bridge costs
`(log n)^o(1)`, giving the asserted strict exponent. No inversion
of this sufficient lower strategy into an upper bound is claimed.
