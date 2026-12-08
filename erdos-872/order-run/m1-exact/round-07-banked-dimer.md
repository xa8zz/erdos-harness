# A scalar logarithmic/reciprocal bank certifies multiaxis pressure at .605

**Rigorous path-model sign, not a standalone integer-game theorem.**
On unrestricted sequences of canonical prime and dimer roots, the
ideal multiaxis pressure before the compulsory half obeys
\[
 P^\star_{\le2}(121/200)\ \ge\ 200201655018118/10^{14}>2.
\]
Thus this critical point, and also the formal unrestricted-rank
one, are strictly below `.605`. The stationary witness uses
`3.003024273869%..3.003024273872%` dimer roots; every row satisfies
\(\mathbb E[3^r u]<.464,\ \mathbb E[2^r\sqrt u]<.658\) and
\(\mathbb E[\log(2^r u)+\text{parent negative log coupons}]<-2.22\).
All external masks to arbitrarily late descendants are included.
No guessed tail sign, independent coupon rule on the board, or
finite-history numerical Perron eigenvalue is used.

## The banked one-dimensional recursion

As in [the sparse single-pivot derivation](round-06-single-dimer-sign.md),
after a partial first-omitted head, measure available capacity in
units of the residual and write \(t=1+1/v\), \(0<v\le1\).
An already chosen multiplicity vector on earlier selected atoms
contributes a *banked integer product* \(b\). For \(b=1,2\)
let \(F_{s,b}(v)\) be the expected total sum over nonempty
future subsets \(J\) of \(\log(1+1/[b\,b_J(t)])\), where
\(b_J(t)\) is the true maximal integer clone product for those
future atom sizes and budget \(t\). Also let \(G_s(v)\) use
reciprocal \(1/b_J(t)\) in place of log. The Markov proposal's
previous state is \(s\). These true functions are nondecreasing
in \(v\); all inequalities can first be read at finite tail
length, starting at zero.

For a sampled next root \((D,u)\), its nonempty subsets \(S\)
ending in this head are priced immediately with **any feasible**
integer allocation on \(S\). For sets extending farther, fix its
selected \(S\subseteq D\), including \(S=\emptyset\). Choose
positive integer counts \(k_i\) on \(S\); set
\[
 p=\prod_{i\in S}k_i,\qquad
 v'=\frac{u}{\,t-u-\sum_{i\in S}k_i a_i\,}.
\]
The budget available thereafter in units of the next residual
is exactly \(1+1/v'\). The further subset's true capacity is
**at least** \(p\) times its capacity using this remaining
budget. Consequently a valid upper bound on that branch is

* for \(G_s(v)\): \(G_{s'}(v')/p\);
* for \(F_{s,b}(v)\): \(F_{s',bp}(v')\) if the finite bank keeps
  \(bp\), otherwise \(G_{s'}(v')/(bp)\) since \(\log(1+x)\le x\).

Minimize this upper bound separately for each \(S\) over a
finite feasible menu, add the immediate and continuation terms,
then average over the emitted root and next state \(s'\). This
is a *super*-solution bound on the full optimum, not an assumption
that future optimal choices have no history. Different masks are
allowed different feasible boxes, as in the definition of ideal
price. The reciprocal cost scales exactly by the bank product;
there is no table of the identities of earlier atoms. At the
outer parent take \(t=1\), omit its full head and allow the same
banking on every partial selection; its separate compulsory half
is not included in these branch prices.

For all-one counts \(v'\le v/2\) internally and \(v'\le1\) at
the partially omitted outer head. For nontrivial alternatives
only choices with positive denominator and rounded \(v'\) strictly
below the current grid index are admitted (at the outer evaluation
any internal grid point is allowed). Thus the directed finite
calculation is acyclic. Counts are proposed by floor/ceiling of
balanced allocations on every active subset of the at-most-two
current atoms, but only their actual feasible costs/products
are used. An unequal proposal cannot overstate a capacity.
The one-pivot bound \(G_s(v)\le D_s v\) and hence
\(F_{s,b}(v)\le D_s v/b\) follow from the same positive linear
majorant as the single-axis proof: \(\lfloor(t-\sum_{S\setminus
\{\min S\}}a)/\min S\rfloor\ge1/(v\min S)\).

## Replay

```
python3 multi_dimer.py
```

The retained integer Markov table's uncompressed SHA-256 is
`e7778d116d7bcc13c27040f2747f2e396889a62e927307b3d523cc30a91d1a91`.
It uses the eight prior \(u\) bins, prime/dimer flag and one
further two-way prior flag, with no forbidden consecutive dimers.
Emissions have 128 prime and \(32\times4\) dimer categories.
The witness was proposed by `dimer_gibbs.cpp` for a nearby
single-axis problem; that optimizer is **not** used by the proof.
`multi_sign_inputs.py` computes exact rational lower cell masses
with directed integer powers \(u^{1-c}\), 1024 prime cells and
\(256\times8\) dimer cells by default. Every endpoint, continuation,
bank division, cost and expectation in `multi_sign.cpp` is rounded
up using integer arithmetic. Lower true likelihood and the exact
rowwise bias test are the existing `dimer_sign_row.py` calculation.
The directed minimum log surplus after halves is
\(100827509059/10^{14}\); \(e^x\ge1+x\) yields the claimed number.

For another rational exponent or mesh, e.g.
`python3 multi_dimer.py .603 2048 512 16 128 9 2`, the script
reports the actual directed lower bound even if it is below 2;
such a result is not a proof of subcriticality.
