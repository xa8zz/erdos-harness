# Two signs for the unrestricted ideal crossing

With the before-half convention,
\[
 P^\star(.601)\ \le\ \frac{1999911484}{10^9}<2,\qquad
 P^\star(.6018)\ \ge\
 \frac{500154769821204419}{250000000000000000}>2 .
\]
The resulting interval for the ideal crossing, using the stronger
same-law upper endpoint, is
\[
 .601<c_{\rm clone,full}\ \le\
 \frac{96253648513402881}{159968636582790500}
       =.6017032498966607\ldots .
\]
This says nothing new about an actual S strategy and does not
identify a limiting physical exponent. The known P transfer from
the ideal pressure is a separate theorem; a strict game/ideal gap
requires an actual physical strategy, not these two computations.

## Unrestricted upper at .601

`round-11-banked-upper.md` describes the source chart, all-rank
tail, four disjoint workers and mass-conserving upper rows.
There are 31,565 fine, 5,188 intermediate, and 646 terminal states,
including the six unrestricted remainder types. The actual low
group counts are 29,961/3,584/640 on 139,264 primitives. Floating
iterations propose the positive vector; the final maximum of the
directed integer ratios is `1999911484/1000000000`.

```
OMP_NUM_THREADS=48 python3 upper_shapes.py .601 banked
OMP_NUM_THREADS=48 python3 make_refined_shapes.py banked /tmp/rebuilt.gz
cmp /tmp/rebuilt.gz highshapes-banked.json.gz
```

The primary numerical run used a 48-core, 96 GiB machine.
Budget generous free memory for the upper transfer and scratch
disk for the optional 7,077,888-cell source regeneration.
The adjacent `.601` **relative** comparison is `2.000404710`;
the rank-5/6/7 bank split and fine high-neighbor pricing matter.

## Full-model lower via a fixed four-rank law

The finite law under `lower_quad_certificate/` is a sublaw of the
full root shift, not a relaxed price on missing ranks. Its
variable dyadic mesh has sizes `640 576 512 384 256 160 96 64 40 24`,
two old-bank alternatives, tag-CDF mesh 32,768, cutoff 160 and both
native trimer/quad coefficient charts. It bounds **all** coupon
layers, including the remaining tag. At `.602` its directed log
surplus is `94941418874/10^14`. The exact stationary slope of this
same law is at most `319937273165581/10^14`. The three required
directed row diagnostics are `0.48767774824441, 0.67868946161696,
-2.14145836239642`. They are not diagnostics of the unrestricted
equilibrium. At `.601704`, the pressure lower is already
`12500029998252123503/6250000000000000000 > 2`.

```
cd lower_quad_certificate
M1_REPLAY_THREADS=6 bash replay.sh /tmp/872-fixed-law .6018
```

The default reconstructs and hash-checks the native inputs and
rebuilds the tagged integer matrix. For a cheaper, arithmetic-only
matrix replay set `M1_USE_RECORDED_MATRIX=1` explicitly. The
recorded cost matrix's SHA-256 is
`92f60941e62ee55a90e98685ae94c78b86d53d8886d5dc86919f37d06ea588ea`.
Neither this local sign replay nor the earlier H9 audit of the
coarser old law is an independent blind audit of the new machinery.
M4 subsequently reproduced the **standard two signs** independently
at `399772f`, including the full 31,565-state upper transfer, full
native lower matrix construction and a separate stationary
minorization certificate. Its report does not count the concurrently
launched high-shape table regeneration as completed at that commit.
The standard right endpoint bounds both real game limsups by the
separately audited `977652c` transfer. The certified actual lower
endpoint remains `48007/80000`, not `.601`.

On the same law the higher grid certifies `97339641076/10^14` log
surplus at `.602`, with the same slope. Consequently the crossing is
at most `96252449402301881/159968636582790500` and `.601696`
has pressure at least `6250004919377103961/3125000000000000000 > 2`.
Select this alternative using `M1_QUAD_REFINEMENT=high` and target
`.601696` in the command above. Both complete lower matrices were
regenerated from their compact source packages on clean machines;
that is a source replay, not an independent mathematical review.

The finer low-state geometry at the other endpoint also gives
`P(.601) ≤ 1999845255/10^9` on 38,567/6,084/806 states; use
`python3 upper_shapes.py .601 banked-fine` with adequate memory.
