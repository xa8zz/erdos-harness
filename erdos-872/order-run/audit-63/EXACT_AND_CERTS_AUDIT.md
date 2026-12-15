# Erdős 872: exact lengths and pressure certificates

Source snapshot: [`cf8a8df`](https://github.com/xa8zz/erdos-harness/tree/cf8a8df60a271d836cdeb2d5b27dd78871b9a529/erdos-872/order-run).
The finite game and the two asymptotic calculations are separate checks. The finite data do not imply an asymptotic exponent.

| Check | Result |
|---|---|
| Optimal play | All 200 pairs cross-checked, including the eight previously missing boards. |
| Actual-game saving exponent | \(48007/80000\) reproduced; the independent moment enclosure also permits \(20529/34210\). |
| Ideal crossing | Both chart builds and both pairs of signs reproduced. The sharper enclosure is \(0.60108794<c_{\rm clone,full}\le96252449402301881/159968636582790500\). |

## Finite result

**Both starts are now cross-checked at every \(1\le n\le200\).** [The issue draft](ISSUE_708_SUBMISSION.md) and the indexed [L](L.txt) and [S](S.txt) files are ready to use. No issue comment or OEIS submission was made.

No discrepancy in any of the 191 pairs in [A3's exact.csv](../a3-empirical/exact.csv).
These are precisely `n = 2,…,191` and `200`. In particular the new run gives `(66,54)` at 191 and **`(69,57)` at 200**.
The file `extra.csv` contains large-board strategy matches, not exact minimax values.
I ran A3 afresh on each missing board 192–199 and compared the [eight new pairs](a3-gap.csv) with the independent solver: `(66,54), (67,55), (67,55), (67,55), (67,55), (68,56), (68,56), (69,57)`, all equal.

* [The issue](https://github.com/teorth/erdosproblems/issues/708) contains both lists at 1–75. [Wenlan Wei's comment](https://github.com/teorth/erdosproblems/issues/708#issuecomment-7600236586) gives `30 30 30 31 31` and `23 23 23 24 24` at 76–80.
* The issue and A3 agree at **all 158 overlapping terms**. A3 has no row at 1. There are no legal moves there, so both values are 0. The new solver matches **all 160 published terms** including that pair. The comparison reads the two lists and the five columns of the comment from GitHub's API, not a hand transcription.
* [The new implementation](verify.cpp) starts from divisibility and takes no game values as inputs. I read A3 before writing it; this is an independent implementation, not a blind test. It has its own graph representation and code, no source or cache shared with A3. Plain minimax in [check.py](check.py), which tries every move and memoizes only literal tuples, agrees for both starters at 1–30.

### What was solved

On the comparability graph of the remaining legal numbers, choosing \(x\) removes the closed neighborhood \(N[x]\). The value counts future choices, including the current one. For a nonempty graph,

\[
P(G)=1+\max_x S(G-N[x]),\qquad S(G)=1+\min_x P(G-N[x]).
\]

Both values on the empty graph are zero. Every complete play is an independent dominating set; optimality is about the order of choices, not optimizing directly over those sets.

### Audit of [A3's exact.cpp](../a3-empirical/exact.cpp)

1. **Cliques, isolates, turn.** `strip` takes \(C=N[i]\) only when every other member's live closed neighborhood equals \(C\). This is exactly a connected component which is a clique, including a singleton. Its only effect is to allow one move on either player's turn. Adding two such moves raises the value by two: either player can follow their old strategy, answering any play in the reserved pair immediately with the other member. If the original game ends first the remaining pair is forced. Applying this to either player's guarantee proves equality. So `pass + strip` credits its even part against the threshold and retains its parity as a real, optional move. A single isolate is not simply deleted or forced now.
2. **Permutation symmetry.** For ambient bound \(B\), at most one prime \(p>\sqrt B\) divides a vertex; it occurs to exponent one. Vertices \(pj\) form a group with internal edges exactly the comparabilities of \(j\). Different groups have no edges between them. A vertex \(y\) without such a prime is adjacent to \(pj\) iff \(y\mid j\). Consequently a live group is specified by its mask of coefficients, even when moved to a different prime's slot. Sorting nonzero masks in descending order is sound: the needed bit widths then decrease, and the \(i\)-th width fits the \(i\)-th largest slot since at least \(i\) original slots could accommodate that width. Empty groups move to the end. `representatives` need try each coordinate of just one copy of each equal mask; the copies are interchangeable. This is not a rule identifying arbitrary vertices of the same degree. In `range` mode all prefix boards use the **same** ambient graph; equality of these canonical masks is still sufficient.
3. **The special terminal test.** `pure_draft` does not assume components in general have additive values. Starting from an edge it proposes the union of the two closed neighborhoods. In a complete multipartite component this is the entire component. It partitions the proposal by nonadjacency to representatives, requires disjoint parts, checks equal *open* neighborhoods within each part (false twins), and rejects any edge leaving the proposal. Thus success proves the graph consists entirely of complete multipartite components. There is no general true- or false-twin contraction in this code.
4. **Value of that terminal case.** Playing in a part of size \(a\) leaves exactly \(a-1\) isolated moves there. For each component let \(u_i\) be its smallest part size and \(d_i\) its largest size minus \(u_i\). Sort \(d_1\ge\cdots\ge d_h\). The answer is the existing neutral count plus \(\sum u_i\) plus either the odd-indexed sum \(A\) (P to move) or even-indexed sum \(B\) (S to move). Induct on remaining vertices including neutral moves. The formula on the child includes new isolates additively, hence P takes a largest part and S a smallest part in their chosen component. Removing component \(i\), the loss \(A-d_i-B(\text{rest})=\sum_{2j\le i}(d_{2j-1}-d_{2j})\ge0\) is also \(A(\text{rest})-B\). Both optima occur at \(i=1\). A pass cannot improve either choice since \(A\ge B\); with no components only the neutral moves remain. This proves the formula without assuming that isolated moves are generally additive.
5. **Integer bounds.** Each disjoint live closed neighborhood in `order_pack` must be hit by at least one final choice. Grouping by the odd part partitions the remaining numbers into chains, each contributing at most one. Append the guaranteed remaining pass to both bounds. The initial full board has at most \(\lceil n/2\rceil\) such chains. A canonical permutation need not preserve this chain partition: using the actual new labels still gives a valid cover. Trivial empty, nonempty and vertex-count tests are consistent with those bounds.
6. **Threshold search.** For \(V\ge k\), P needs one child with \(V'\ge k-1\) and S needs every child to satisfy that inequality. The first decisive child suffices; otherwise the optional pass is checked. A true answer raises a lower bound to at least \(k\), a false answer lowers an upper bound to at most \(k-1\). These are integer null-window alpha-beta tests. Degree, burn, and opening guesses change only the order of tests. After local probing `solve` bisects the remaining interval; it assumes no monotonicity in \(n\). The auxiliary `openings` test compares a child with `opt−1` on P's turn or `< opt` on S's turn; it does not feed the unrestricted search.
7. **Cache and width.** `mix` only indexes the table. A hit compares the flags (side and pass), `lo,hi`, and in `A3_WIDE` also `xlo,xhi`: *every bit* of the 128- or 256-bit mask. The zero-initialized unused flags cannot match. Even after a descendant overwrites that slot, bounds are intersected only on a fresh full match. Collision means eviction, never a proof by hash. For the audited boards the wide shifts are 0–199; the full-width mask uses an explicit special case. The small build suffices through 129. At most 46 large-prime groups fit the 64-element temporary array, their widths are at most 14, and each proposed draft component has at least two vertices. Threshold bounds fit 16 bits. Reproduction uses valid cache sizes, not unvalidated arbitrary command-line shifts.

I found no unsound reduction, alpha-beta cutoff or collision risk in this use of A3. The source SHA-256 is `33f25b096776b283de2d570097af238d6c448072dca71c0795fca3917d3cf139`; `exact.csv` is `5d19c74726f3642cdf8f55cff9c0fc08d2143c3d451effa7215eac4102b33f68`.

### Independent solver: a five-vertex interface

`verify.cpp` does not use A3's terminal formula, ambient board, mask packing, search routine or previous-\(n\) guesses.

* For each \(n\), move every \(jp\), with \(p\) prime, \(p\ge7\), \(p>n/7\), to the **fringe**. Here \(1\le j\le6\). No vertex belongs to two such groups. Only the five main-board vertices 2 through 6 can have edges into the fringe. The main board (at most 126 labels through 200; checked against the 128-bit limit before shifting) is stored in increasing order, so these contacts occupy the first five bits when present.
* Within a prime group use divisibility of the coefficient \(j\). Split disconnected surviving coefficient graphs into **individual components**, even ones that share neighbors on the main board. No future deletion can join them. For example, after a group splits, it no longer matters whether two of its fragments originated at the same prime. Remove an internally complete component only if no live main vertex touches it; count it as one neutral move. Sort the remaining component masks, retaining multiplicities. A `std::map` interns the entire vector and union of live contact bits by exact lexicographic comparison. That union suffices because the contacts of each individual coefficient are the live divisors of \(j\) in 2–6. An unused contact cannot reappear.
* A main choice outside 2–6 can only remove contacts, not fringe vertices. Selecting a contact \(d\) removes exactly the coefficients divisible by \(d\) throughout the fringe. The remaining contact mask for that choice is determined by the old mask and \(d\), so the cached contact-action and deletion-only transitions are separate. A fringe choice removes its comparable coefficients in its own component and its contacted main divisors, **not their neighbors**. All other fragments persist subject to the lost contacts. Choices in equal fragments at equal coefficients give isomorphic children. The transition cache is built from these rules, not from solved positions.
* Main-board clique stripping rejects any member with a live fringe contact. Only labels \(\le n/2\) can have a larger multiple, so the upper-half labels are pairwise nonadjacent. Scanning the lower half detects all nontrivial main cliques by the closed-neighborhood criterion; an untouched upper vertex with no contact is isolated. The parity argument above applies to the resulting neutral moves.
* For the lower bound, greedily pack disjoint closed neighborhoods in the fringe, recording both their local footprints and their used contacts. Continue on the main board **only at centers with no live fringe edge**, rejecting any neighborhood intersecting the used main vertices. These centers have their full neighborhood on the main board. For the upper bound, sum the main chain cover and the independence numbers of the tiny fringe parts. Each independence number is tabulated by including or excluding its first vertex; ignoring cross edges can only raise this upper bound.
* Signed negamax stores \(V\) for a P turn and \(-V\) for an S turn. With \(t=+1,-1\) respectively, a move scores \(t-\mathrm{child}\); the child window is \((t-\beta,t-\alpha)\). Strip the signed even credit from the window before probing the cache, then add it back on return. Fail-low stores an upper bound, fail-high a lower bound. A repeated null-window driver closes an integer interval starting at \([-201,201]\); the estimate affects speed only. The cache compares both main words and a nonzero tag encoding the exact fringe index, side and odd pass. An explicit overflow check keeps this encoding injective. No hash or statistical equality is trusted.

**A trap caught in this audit.** An initial, discarded version of the new solver would have allowed a packing center at a main contact. For \(n=42\), play \(4,9,5\). The component on \(\{6,7,14,21,42\}\) has a universal vertex 42. A putative packing centered at 6 and 7 looks disjoint if 6's fringe neighbors are omitted, but both closed neighborhoods contain 42. This is not a lower bound of two. A3 has no such split. The final solver excludes those centers; the regression test includes this component. Only the corrected runs are used here.

### Tests and reproduction

[audit_positions.cpp](audit_positions.cpp) is a **test harness only**, not part of either solver. It computes a bottom-up reference table from divisibility on *every induced subset* of seven specified lists of 16 or 17 vertices, even when not reachable from the full board. It includes 0–3 explicitly playable isolates and both turns. For each of **4,718,592** values it checks A3 at the two consecutive thresholds and the independent full-window signed result. It passes both optimized and AddressSanitizer/UndefinedBehaviorSanitizer builds. Reintroducing the packing error above makes the test fail on the subset \(\{2,7,14\}\): S can take 14 and finish in one, not two.

The independent solver also matched with a single cache entry through 50, 512 entries through 80, and sanitizers through 80. Halving the table at 200 from \(2^{27}\) to \(2^{26}\) entries changed the number of search calls to 1,610,019,400 but still gave `(69,57)`. A3 matched with one entry through 30. These stress replacements; the reason hash collisions are harmless is full key comparison, not empirical absence of disagreements.

The corrected source (`verify.cpp`, SHA-256 `7d545d08d960c20c6f76aaa165a452729077a9403bef87688d0fa8acfacbd27c`) was rebuilt and all 200 boards were solved anew. The [results](verified.csv) total 24,431,790,433 search calls, with 1,546,635,828 at \(n=200\). The regenerated integer columns, **including** the search and state counts, match `verified.csv` byte-for-byte (SHA-256 `c025f3e2bbf14aafe0f2279809970883709db3afc4362de2292e620e71aeda1d`).

I also **reran every archived A3 row** in `range` mode. All 191 pairs agreed with the archive, including 739,444,347 search calls at 200 yielding `(69,57)` with a \(2^{26}\)-entry table. Together with the single-board A3 runs at 192–199, this gives two fresh exact computations at every nonempty board through 200.

Run from `erdos-872/order-run/audit-63`, using Python 3.10+ and GCC with C++20 and unsigned 128-bit integers. No root consumes an answer from another root. Independent ranges may be run concurrently; the largest table uses 3 GiB **per process**. `nodes` counts search calls including hits; `states` counts interned fringe states, not game-tree positions; `bits` is the base-two log of the cache length.

```bash
set -eu
out=$(mktemp -d)
mkdir "$out/run" "$out/gap"
opts=(-O3 -march=native -std=c++20 -Wall -Wextra -Werror)
g++ "${opts[@]}" verify.cpp -o "$out/verify"
g++ "${opts[@]}" audit_positions.cpp -o "$out/positions"
g++ "${opts[@]}" -DA3_WIDE ../a3-empirical/exact.cpp -o "$out/a3"
"$out/positions"
gh api repos/teorth/erdosproblems/issues/708 > "$out/issue.json"
gh api --paginate --slurp repos/teorth/erdosproblems/issues/708/comments > "$out/comments.json"
python3 check.py --github "$out/issue.json" "$out/comments.json" --brute 30 --exports
for spec in '1 100 17' '101 130 21' '131 150 23' '151 160 24' '161 168 25' '169 184 26' '185 200 27'; do
    set -- $spec
    "$out/verify" "$@" > "$out/run/$1.csv"
done
for n in {192..199}; do
    "$out/a3" "$n" "$n" 26 > "$out/gap/$n.csv"
done
python3 check.py --solver "$out"/run/*.csv --gap "$out"/gap/*.csv \
    --github "$out/issue.json" "$out/comments.json" --brute 30 --exports
```

To repeat the additional A3 archive check in the same shell:

```bash
mkdir "$out/archive"
g++ "${opts[@]}" ../a3-empirical/exact.cpp -o "$out/small"
"$out/small" range 2 129 20 > "$out/archive/2.csv"
for spec in '130 154 24' '155 168 25' '169 175 26' '176 179 26' '180 182 26' '183 185 26' '186 187 26' '188 189 26' '190 191 26' '200 200 26'; do
    set -- $spec
    "$out/a3" range "$@" > "$out/archive/$1.csv"
done
python3 - "$out/archive" <<'PY'
from check import A3, compare, load
from pathlib import Path
import sys
cols = ("L_P", "L_S")
data = load(Path(sys.argv[1]).glob("*.csv"), cols)
archive = load([A3], cols)
assert data.keys() == archive.keys()
compare("A3 range reruns", archive, data, sorted(archive))
PY
```

The text of the two cited GitHub API `body` fields (UTF-8, no appended newline) had SHA-256 `a042f39d25517654a0254c06c01d42b2a65a5875a313f0454bfaa0a786000b06` (issue) and `9583de5157be4b1188d0deb5c4894243036d7ac50c5c1f5fca25f0878f9e13cd` (comment). The parser checks the actual terms, not these fingerprints.

## Numerical certificates

These are checks of source computations and their mathematical directions, **not** formal proofs of all the analytic and strategy-transfer theorems surrounding them. The two crossings have opposite interpretations. An upper bound on actual game length gives a **lower** bound on its logarithmic saving exponent. A negative sign for the ideal pressure gives a lower bound on the **ideal** crossing, not on that actual exponent.

### Whole-word Shortener bound

**Reproduced.** See [M2_AUDIT.md](M2_AUDIT.md) for commands, exact integers and the mathematical checks. Starting without the low table, high charts or witness in the working tree, the audit regenerated 4,656 low rows (1,534,440 nonzeros), the v2/v3/tail3 charts and the positive vector. All three assembled chart inputs agree byte-for-byte. Four intermediate text files differ only by trailing spaces. The fresh integer checks give the maximum at zero-based row 0:

\[
R=\frac{13457427570007428899886731596721}{6733334164840202402000000000000}.
\]

The low-price kernel uses **padded binary64**, not rational arithmetic throughout. Decisions about locks and integer floors precede those positive floating operations. The direction of padding, geometric endpoints and the two conditional prime mixtures matter. In particular, when the smaller and larger costs of a residual pair are \(a,h\) with \(80h<R_0\), `integer_pair_price` maximizes \(j(R_0-jh)\) at the two integers around \(R_0/(2h)\) and divides by \(a\) **after** multiplying. This can overestimate the integer packing count, but then the offer is smaller and the survival estimate larger, the safe direction.

The exact comparison \(21^7R^{23993}<2^{24000}\) passes. The normalized slack, multiplied by \(10^{15}\) and floored, is 9,850,865,395,530. Use Hölder on the **same true word integral** with the same nonnegative price product at both exponents, not on conditionally averaged matrices. With \(\theta=7/24000\) this yields \(48007/80000=0.6000875\) for both starters under the stated fixed-block transfer. The independent moment bound also permits the small arithmetic improvement \(20529/34210\) explained at the end of the M2 audit.

### Unrestricted ideal clone pressure

**Standard signs reproduced.** See [M1_AUDIT.md](M1_AUDIT.md) for the full argument and measurements. The 7,077,888-cell banked chart rebuilt byte-for-byte, including its rank-5/6/7 caps. The 31,565/5,188/646-state transfer gave \(1999911484/10^9<2\) at `.601`. The tagged cost matrices for both positive laws regenerated without loading recorded costs. The upper transfer and the chart producer ran separately; the input equivalence is established by a full byte comparison, not by silently assuming a precomputed chart. The three historical M2 inputs also match the separately regenerated ones above.

The negative sign is an **upper** pressure certificate over all ranks. The positive sign is a **lower** pressure certificate from a specified law on ranks one through four. These are different constructions. Keeping the same law at nearby exponents bounds the log surplus from below by \(G-(.602-c)D\), with \(G\) a gain lower bound and \(D\) a positive slope upper bound. It is enough to prove positive surplus **just above** the zero of this line; there is no claim of strict positive surplus at that zero.

The rational endpoints should be used in place of the decimal equalities in the parent report:

| Right endpoint | Exact value | First decimal digits |
|---|---|---|
| Standard | \(96253648513402881/159968636582790500\) | \(0.60170324989666063753\ldots\) |
| Refined | \(96252449402301881/159968636582790500\) | \(0.60169575398292019998\ldots\) |

The shorter decimals `0.6017032498966607` and `0.6016957539829202` are safe **upper** roundings, not literal prefixes. Also, the historical `399772f` report says that the standard chart job was launched but not counted as a success. The completed byte comparison is in `d3fb409`. These are reporting corrections, not changes to either rational certificate.

For the two target matrices, the reproduced directed gains in units of \(10^{-14}\) are 94,941,418,874 and 97,339,641,076; the common upper slope in those units is 319,937,273,165,581. Substitution into \(2+2(G-(.602-c)D)\) gives the exact lower pressures \(500154769821204419/250000000000000000>2\) at `.6018` and \(6250004919377103961/3125000000000000000>2\) at `.601696` respectively. The first matrix alone would *not* certify the latter sign.

**Refined transfer reproduced.** The fresh 46,468/6,468/838-state computation matched all seven clipped upper numerators. In particular \(1999584805^{6603}2000807132^{3397}<(2\cdot10^9)^{10000}\); the interpolation parameter \(3397/10000\) between `.60102` and `.60122` gives exactly `.60108794`. Thus the sharper interval is
\[
0.60108794<c_{\mathrm{clone,full}}\le\frac{96252449402301881}{159968636582790500}.
\]

#### Rebuilding the late high chart

[m1_clipped.py](m1_clipped.py) calls the rank-3/4 producers on \(192^2\cdot256+40^2\cdot48\cdot128=19,267,584\) primitives, splitting **profiles**, not measures. Each shard generates every primitive and uses the original `M1_PROFILE_PART` selector for a disjoint residue class of the 584 future profiles. The merge requires exactly those keys, the same 1,598-type dictionary, and the complete union. Hence no partial mass is rounded before adding across shards. A separate run computes the uniform `.9` moments and direct rank-5/6/7 caps. `make_clipped77_chart.join` sums the moments using the `.9` table's own type labels. Neither the `.6015625` labels nor a second copy of the old tail is used for this sum.

**Byte-identical rebuild.** All 584 profiles were regenerated from scratch in 13 shards (12 of 45 profiles and one of 44). The unjoined rank-3/4 gzip had SHA-256 `2b63561f727d6717cd97350d5451b3f2902060e94cedd5fd25b569886408b4a1`. The separately rebuilt `.9` moment numerators were `0, 0, 13533220, 3043158133, 12520278630, 14779272320`. After joining these and the three fresh rank tails, the SHA-256 was `f33301a7e4c4c0e9549736d6170f7982f73a5509a29c026db0252cc4b40e1c79`; direct file comparison with the transfer input passed. An earlier four-way run did not finish before a worker expired. No fragment of that run was used in the successful rebuild.

Run in the audit directory, with Python 3.12 on Linux for the final gzip comparison. The 13 `shard` commands and the `tails` command are independent; each can use its own machine and temporary directory.

```bash
set -eu
work=$(mktemp -d)
src=$work/src
mkdir "$src"
git -C "$(git rev-parse --show-toplevel)" archive d60bb1879c6c7bf6ab12e275c2fb9a3ea9cc5817:erdos-872/order-run/m1-exact | tar -x -C "$src"
export OMP_NUM_THREADS=64
for i in {0..12}; do
    python3 m1_clipped.py shard "$src" "$work/$i.gz" "$i/13"
done
python3 m1_clipped.py tails "$src" "$work/extra"
python3 m1_clipped.py merge "$src" "$work/joined.gz" "$work/extra" "$work"/{0..12}.gz
```

#### Independent clipped input checks

A second local reconstruction from `d60bb18` gave SHA-256 `e143678c0ce6a48888a827fe36ee9698b3016e5575f64ea65e95869e9feb50b1` (raw low cells) and `ac04161c28ad2aa51a676c471ca7a34baa80f083edc48c7a1d26202760b2ee74` (assembled transfer). [m1_transfer_check.py](m1_transfer_check.py) matched all 233,472 retained primitives to the raw rows, checked that each of 44,864 fine groups maps to just one intermediate group and each intermediate group to just one terminal group, and verified all 4,423,680 dimer corner inequalities. Indeed, at fixed multiplicity \(k\), atom \(x\) and normalized reserve cap \(B\), the inequality \(1-kx\le Bu\) is affine separately in the residual and width fraction on each tile. It suffices to test the four corners, including zero residual. The sentinel for an unbounded reserve discards the discount instead. Only 1–2 copies of the larger and 1–3 of the smaller atom can have positive remaining room: in the interior the respective costs exceed \(1/3\) and \(1/4\).

For every one of 325,276 scale factors \(f\) (including repetitions), the checker verifies \(f/10^{12}\ge u_{\max}^{\Delta}\) via an upper log interval for \(\log(10^{12}/f)\) and a lower interval for \(\Delta\log(1/u_{\max})\). This covers the initial shift from \(77/128\) to `.60122` and all six further shifts. It does not take the input's floating grouping or a rounded decimal power as the bound.

```bash
out=$(mktemp -d)
bash m1_replay.sh "$(git rev-parse --show-toplevel)" clip-input "$out/check"
python3 m1_transfer_check.py "$out/check/prepared"
```
