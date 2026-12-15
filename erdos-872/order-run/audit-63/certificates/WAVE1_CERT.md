# Erdős #872: independent Wave 1 certificate regeneration

**Verdict:** the seven signs pass. The closest matrix sign is the historical
`.545` export, still strictly below 2; the strongest Wave 1 exponent
is `.551`. These are asymptotic upper bounds for the actual minimax
game, conditional on the cited analytic inputs and game proof, not on a
model of Prolonger play. Neither an optimal exponent nor an end-to-end Lean
proof follows.

Source: `xa8zz/erdos-harness`, branch `erdos-872-order`, exact HEAD
`cf8a8df60a271d836cdeb2d5b27dd78871b9a529`. Scope: A2's two Round 1
upper bounds and five Round 2 upper bounds; A4's corresponding audits
and matrix exports. The two historical export pins are
`f3a49b6d46fea77aed54df1f82e90e239ed0923b` (`.545`) and
`ff73513279f20d8ca71813c9ae2119cb5c6cf224` (`.55`).

## Results

All displayed endpoints are rounded **outward**. Matrices count rows and
columns from zero, with composite type first.

| Exponent / variant | Exact test | Outward endpoint or enclosure |
|---|---|---:|
| `.3434` | \(B(c)<-2\), equivalently \(M(c)<2\) here | \(B\in[-2.000062669158019,-2.000045647858318]\) |
| `.3435` control | \(B(c)>-2\), not a game lower bound | \(B\in[-1.999596817054964,-1.999579793964139]\) |
| `.431` | pre-sweep coefficient before the factor \(1/2\) | \(\le 1.999554251712960\) |
| `.5019` | stratified prime-coupon \(\Gamma(c)\) | \([1.999380636095744,1.999581669108478]\) |
| `.53` | \(\Gamma_{\rm upper}\) minus certified extra savings | \(\le 1.997011996387668\) |
| `.545`, A4 historical | maximum exact row ratio, 13 types | \(\le 1.999830420012080\) |
| `.545`, HEAD | maximum exact row ratio, 13 types, extra cross-pairs | \(\le 1.998451240565372\) |
| `.55` | maximum exact row ratio, 49 types | \(\le 1.997069139689000\) |
| `.551` | maximum exact row ratio, 97 types | \(\le 1.999408113255275\) |

`.3434` also gives \(M(c)\le 1.999954354225314\). At `.53`, 62,205
rank-three and 528,179 higher-rank cells contribute at least
`0.0255588707894` and `0.1455379186528`, off old upper
`2.168108785829868`. The two savings at `.545` are
`0.0286077703830`, `0.1683342616938`; at `.55`,
`0.0311892215251`, `0.1893592127552`; at `.551`,
`0.0315022979858`, `0.1916916440062`. The composite upper before
conditional semiprime savings is `0.380192365785086`, `0.367254874236577`,
and `0.366775786313323` for the three exponents, respectively (outward
values; exact fractions in JSON).

Matrix SHA-256 (compact JSON array of integer arrays, no LF):

| Matrix | SHA-256 |
|---|---|
| `.545` historical | `a83b2fd147cf545205a364fe28e3d1f24fbfaadbfa18ced2aebe28b55a01f8bf` |
| `.545` HEAD | `c108c10bee97f374952735246912282788137ed438070e1cf5f6666373b86ebd` |
| `.55` HEAD | `da2f4f8b25cc59691eec11559ae9ec5e7861015d2d6db56ba81e3c47116294f9` |
| `.551` HEAD | `3dad84af9478ef29f10d68a87434de48f714c3dd1445ad8b7b44ec731fb6c655` |

The generated JSON files hold every rational endpoint, both `.545` matrices, every
positive integer vector, maximum exact ratio, worst row, and each margin
\(2Qv_i-\sum_j B^{\rm int}_{ij}v_j>0\), \(Q=10^{13}\).
The maxima for historical `.545` and `.55`, respectively, are
`6282070864289566285780811/3141301783104000000000000000` (row 8) and
`1237019092919091616347641/619417259190000000000000` (row 48).
The `.551` maximum is `26081631855816646885637/13044676413437500000000`
(row 85), with minimum integer row slack `1467653941107859297206`.

## What was checked

- **Root law and Mellin signs.** Checked the definition of the boundary
  family and Weingartner's original
  [arXiv:2310.13038v2](https://arxiv.org/pdf/2310.13038v2), (6)–(8),
  (29): \(D(x,y)\) concerns \(F(n)/n\le y\), has the required uniform
  bound for \(x\ge y\ge2\), and the Laplace identity initially has
  \(\Re s>0\). Finite dilation and \(u\pm\epsilon\) then account for
  floors and the unassigned mass. The quotient CDF is \(O(u)\),
  so the \(u^{-c}\) moment is uniformly integrable for \(c<1\).
  Subtraction of \(h=e^{-\gamma}\) above \(\log 2\) continues the
  product identity; \(M=B/(1+B)\) and the sign is decided on the
  correct side of the pole. The integer Buchstab recurrence encloses
  \(g(y)=y\omega(y)\) on \([1,9]\) with \([1,2]\) initialized to 1 and
  uses \(g(y-1)/(y-1)\) from the previous cell. The weight is positive
  decreasing for every exponent used, including the two negative
  `.431` shifts. The derivative-based factor encloses
  \((1+x)^{-a}\) between \(1-ax\) and \(1-ax+a(a+1)x^2/2\);
  product endpoints are selected by sign. The post-9 error is bounded
  by \(11/(10\cdot10!)\) using the shrinking adjacent Buchstab hulls
  and weight \(\le1\). Harmonic truncation encloses \(h\); the source's
  alternate positive Taylor exponential tail has ratios at most
  \(x/98<1\), and integer powers bracket \(2^{c-1}\).
- **Scalar prices.** The `.431` discount uses \(u<1/3\) for composite
  roots, hence \(1/(1-u^2)\le 1+u^2+(9/8)u^4\); the `9/16`
  coefficient includes the later \(1/2\) in the composite price.
  Total and prime moments use the correct upper-minus-lower direction
  and positive series with bounded geometric tails. For `.5019`,
  the \(J_1\) range is \([1/3,1/2]\), with the ordered largest-prime
  bijection \(s\mapsto ps\); \(J_2\) uses the semiprime region with
  breakpoints \(1/6,1/4,1/3\) in the residual \(u\). The first cell is
  enclosed in absolute value by integrating \(12u^{1-c}\). This also
  follows directly below \(1/12\) from
  \(-\log(1-2u)\le 2u/(1-2u)\) and the bounded rational prefactors.
  Subsequent signed Darboux products use all four endpoint products.
  CPython Decimal receives directed inputs and correctly rounds
  `ln`/`exp`; the output is expanded by one representable step.
  The independently written code uses 42-digit Decimal rather than
  A2's 36-digit intermediate convention. Final comparisons are
  fractions or integers, not floating point.
- **Prefix savings.** The cap CDF satisfies \(f_c'=f_c(t/(1-t))/
  [t(1-t)^c]\) below \(1/2\) by peeling the largest non-crossing
  prime. Backward integration uses endpoint monotonicity, retaining
  only cap indices already available; earlier lower entries remain
  zero. On a cell \((i,j,k)/m+[0,1/m]^3\), the residual ranges from
  \(r/m=(m-i-j-k-3)/m\) to \(R/m=(m-i-j-k)/m\).
  The crossing case needs \(R\le k\), the non-crossing case \(r\ge k+1\);
  other cells are skipped, as are uncertain prefix/order/coupon
  boundaries. For non-crossing use the **lower** cap mass at
  \(\lfloor n k/R\rfloor\), and for either case use \(R/m\) for the
  lower \(u^{-c}\) weight. Upper prices use upper reciprocal/exponential
  factors, lower savings use nonnegative differences and downward
  rounding. Pair, triple and quadruple product groups are disjoint by
  their known-factor counts/sets and use the strict majority and total
  size tests. The constants are safe: \(\log(1+x)\ge.89x\) up to
  \(1/4\) (use the four-term alternating lower series at \(1/4\) and
  decreasing \(\log(1+x)/x\)), \(\ge.95x\) for \(x\le.04\), and
  \(\ge.99x\) for \(x\le.01\) (use \(x-x^2/2\)). The packed
  cap-square bound and the conservative floor count of too-large
  factors were checked. The exponential table is an upper bound via
  \((1+x/64)^{-64}\), successive upward squares, downward indices
  and clipping only to a larger upper price. The largest grid's
  indices fit the tables and the arithmetic fits the chosen integer
  types. The native rich path uses two downward fixed-point divisions
  instead of forming a triple scaled product.
- **Matrix independently reconstructed.** Prime row \(1+\lfloor
  2\,{\rm bins}\,i/{\rm grid}\rfloor\) integrates the parent cell
  \(u\in[i/{\rm grid},(i+1)/{\rm grid}]\), including the first
  integrable cell by the power antiderivative. Columns are future
  child types. A composite child's visible atoms have cap \(u/2\),
  so their pair costs sum to at least \(u^2\). A prime child's leading
  atom is at least \(u(1-h)\) and remaining mass at least \(ul\);
  the pair factor uses \(l(1-l)\) on \([l,h]\subset[0,1/2]\).
  In semiprime parent cells the lower residual `R-2` is safe even
  across more than one child mesh cell: shrinking all child-side
  factors to that endpoint only increases their coupon product.
  Affordability of the extra \(a,b\) cross-pairs is checked using
  the **upper** residual \(R\) and upper endpoints; savings use
  lower endpoints and only eligible distinct targets. The upper
  composite row subtracts the lower rank-\(\ge3\) and semiprime
  savings from disjoint parent domains. Cells outside the integrated
  subsets retain the old majorant. A strict row test for a positive
  vector implies the desired nonnegative matrix-iteration bound
  in this orientation. The independent candidate vector was built
  by integer-normalized power iterations, not read from a witness.
- **From signs to the game.** The half-draft is a deterministic greedy
  policy against all replies, including passes and prior hits.
  The nonnegative majority-divisor costs are bounded jointly with
  the original prime coupons by the disjoint subset-event argument
  and \(4R_LR_S\le(R_L+R_S)^2\); no generic-position assumption
  on Prolonger's moves is needed for that finite inequality.
  On regular terminal tags, repeated primes, band collisions and
  cutoff surfaces are removed at arbitrarily small normalized cost
  by Mertens, a higher \(c'<1\) moment, and fixed-depth kernel limits.
  Child types are bookkeeping for coupons on already known terminal
  tags, not information about future play. The limiting finite-depth
  product incurs a bounded multiplicative loss because the final
  leaf log mass from \(k\) levels away is at most \(2^{-k}+o(1)\);
  the last step is bounded by \(M(c)\), not a fictitious child.
  Fix depth using the strict sign, then cutoffs and finite bands,
  then take \(N\) large. This does not supply a useful explicit
  starting \(N\). The robust \(V_2\) control also handles
  Shortener-first by choosing 2, interpreting the next Prolonger
  choice together with 2 as the two robust openings, and continuing
  from precisely that board.

## Reproduction and comparisons

Requirements: Python ≥3.10 with the standard library, GCC or Clang
supporting C++20 and `__int128`, and a little-endian host for the native
input records. Tested on x86-64 Linux, CPython 3.12.3, g++ 13.3. Keep
`wave1.py` and `wave1.cpp` together. Run without Python `-O`.

From this directory, with the audited Git history and `a2-upper`, `a4-verify`
unchanged:

```sh
out=$(mktemp -d)
python3 wave1.py --out "$out" --lean-comparison ../../a4-verify/lean/OrderAudit
python3 -B wave1.compare.py --repo "$(git rev-parse --show-toplevel)" \
  --out "$out" --fresh-clis "$out/reference.log"
python3 check551.py "$out/wave1.551.json"
```

Omit `--lean-comparison` for a fully standalone regeneration, or use
`--cases .3434 .431 .5019 .53` for a quicker scalar run. The optional
Lean paths contribute only comparison metadata to `.545` and `.55`
JSON; all entries and vector checks are complete before any published
matrix is read. We used the original checked-out programs only for
fresh reference runs and comparison, never as libraries or tables for
the independent computation. Grid dimensions were taken from the
published commands: Buchstab `120000/9` for Round 1, `100000/9` for
Round 2; correction mesh `500`; prefix/cap/transfer/bins
`360/3000/–/–`, `660/4500/720/12`, `3000/30000/3072/48`,
`4800/48000/4608/96`. Lean's `.545` and `.55` integer matrices agreed
entry for entry with the independently derived values, and the A4
exporter regenerated both Lean files byte-for-byte. The fresh original
CLI vectors for `.545` HEAD, `.55`, and `.551` also matched the
independently generated vectors and gave the same maximum ratios on
the independent matrices. The historical
`.545` and current HEAD results differ as expected: HEAD also takes
optional eligible cross-pairs with the larger semiprime factor. Neither
Lean archive contains a `.551` matrix.

Fresh runs of the existing finite audits also passed:
51,040 dilation thresholds, 44,020 pre-sweep transitions, 404 hierarchy
cases, 480 prehit/draft cases, 598 prefix-bijection boards, 83,297
terminal paths, 10,197 support budgets, and 3,011 transfer profiles plus
Shortener-first through \(N=20\). `check551.py` uses the existing
Lean `witnessCheck` on the newly generated 97×97 integer matrix, with the
same scale as the archived smaller matrices. See [Lean setup](../lean/README.md).

No decisive upstream numerical bug found. The scalar-only multipliers
above `.5019` need their separately certified discounts, so a printed
`False` for their *undiscounted* scalar test is expected. A preliminary
independent native port tripped its overflow assertion on the simple
prefix path, where the original uses unbounded Python integers. The
delivered implementation uses quotient/remainder splitting so the
rational floor is identical without forming a triple scaled product.
