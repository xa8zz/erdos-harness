# M1 `60233af`: two independently reproduced signs

Clean source: `60233af12167d977f1a5de5f11b64866b465bc10`.
The ordinary before-half ideal pressure at `.601` is at most
`1999911484/10^9`, whereas the fixed genuine four-rank law
at `.6018` gives at least `500154769821204419/250000000000000000`.
The tighter same-law endpoint gives the ideal crossing
\[
     .601<c_{\rm clone,full}\le
           96253648513402881/159968636582790500
           = .6017032498966607\ldots .
\]
The strict **positive** fixed-law surplus is guaranteed above the
right endpoint, not asserted equal to it. By the separately audited
unrestricted transfer `977652c`, the right endpoint also bounds
both actual game limsups. The `.601` negative ideal sign is **not**
a new Shortener strategy: the lower endpoint of the actual
liminf window remains `48007/80000=.6000875`.

## Fixed-law lower: full clean construction, not the cached matrix

Ran the nominated `M1_REPLAY_THREADS=6 bash replay.sh
/tmp/872-fixed-law .6018` in the fresh extracted
`lower_quad_certificate`. It completed successfully in 1,130.5 s.
It constructed 2,148,096 native fine and 26,627 body cells,
1,324,800 vertex-chart entries, and passed all six input
checksums *and* the newly calculated native matrix hash
`92f60941e62ee55a90e98685ae94c78b86d53d8886d5dc86919f37d06ea588ea`.
The gain and slope in \(10^{-14}\) units were
`94941418874` and `319937273165581`. The unshaded three
row drift diagnostics were `.48767774824441, .67868946161696,
-2.14145836239642`.

`fixed-law.py WORK M1_SOURCE/lower_quad_certificate` is a separate
stationary proof, not a reimplementation of relative value
iteration. Choosing its prime category zero twice ends
at state 256 from every history, so the transition squared has
a common point mass at least
\(\delta=(\min_s p_s[0])^2>8.40174\,10^{-6}\). A \(10^{36}\)-unit
integer distribution proposal, with every floor and normalization
defect in the two verification steps charged explicitly, has
stationary \(\ell^1\) error at most its two-step residual divided
by \(\delta\), below \(8.79\,10^{-27}\). Independent fixed-point
logarithms use 32 odd terms and directed multiplication. For
the native first prime cell the mean log tail is at most
\(-\log h+1/(1-.602)\): the increasing factor \(1/(1-u)\)
in its true density can only lower the expectation of decreasing
\(-\log u\) versus pure \(u^{-.602}\). All other zero-lower-end
cells use the proposal/raw cap and \(u^{-1/4}\) remainder; the
rank-\(r\) sliced coordinate density is at most
\(2^{r^2}/(r-1)!\), using \(a_i\ge2^{-r}\) and the original
ordered free simplex. Only the price matrix is read from its
recorded copy here, verified identical to the regenerated one.
It independently certified

```
gain ≥ 94941418896/10^14,
slope ≤ 319937273154496/10^14,
P(.6018) ≥ 20006190792853169/10^16.
```

`native-bank-check.py M1_SOURCE/lower_quad_certificate` tested
51,168 normalized-reserve comparisons, 14,174 actual integer
packings and 128,248 nonuniform lookup/edge checks. The normalized
lower-bank update chooses the adverse share endpoint by the sign
of its normalized free room minus the bought multiplicity. Opposite
native-coordinate corners follow by writing the ordered atom
as its reciprocal head product. `tight-tag-check.py` checks the
actual C++ header on 3,072 exact all-depth, two-state, mixed-width
CDF and remaining-tag mass cases, including threshold equality.
The two reserve alternatives and the remaining tag apply to
the correct terms; the tag is not counted twice.

## Unrestricted upper: original chart transfer, independent production probes

Ran `OMP_NUM_THREADS=48 python3 upper_shapes.py .601 banked` from a
fresh source archive on an independent 112-GiB-limit machine. The
historic M2 charts were read by `git show` from their original
`5febc45` Git objects, not synthesized or taken from an unrelated
working tree. The input bank SHA was
`f989d1f33216e6fa21373744f4b92c718d70cddc05bc444c72893088bd73caef`.
The unmodified command completed in 17m09.531s and printed

```
c = .601 two known future roots 31565/5188/646, directed upper pressure <= 1999911484/1000000000
```

`upper-audit.md` records the relative-bank, singleton-deficit,
disjoint tail and LP proof and bounds the integer range. For the
archived probes use `h11-tail-oracle.py M1_SOURCE`,
`h11-high-oracle.py M1_SOURCE ERDOS_GIT_CHECKOUT`, and
`h11-reachable.py M1_SOURCE`. They compile the shipped two small
probe translation units against the genuine headers. Results:
6,838,662 feasible actual integer allocations across 396 rational
rank-5/6/7 roots (29,172 proper masks); 120 real high-mass actions
versus an independent six-bin dual with 156 nontrivially binding
cases; and all 1,598 typed shape summaries individually realizable.
`future-price.py M1_SOURCE` additionally compares the complete
unpaid-deficit bank on 60 enclosed low-rank roots to independent
exact charged-mask product upper checks (6,540 integer packings).
All passed. The renamed unused native `main` in the tail-only
probe emits a harmless compiler fallthrough warning; it is never
invoked by these tests.

The separate 7,077,888-cell full source-chart producer and
byte-for-byte comparison also **passed**. On a second independent
48-thread worker `python3 make_refined_shapes.py banked /tmp/rebuilt.gz`
reconstructed the rank-three/four and banked high classes plus
the directed rank-five/six/seven tails in 24m47.942s. The rebuilt
gzip had exactly the same SHA above and `cmp /tmp/rebuilt.gz
highshapes-banked.json.gz` exited zero. Neither run reused the other
worker's intermediate outputs; both workers were terminated.
