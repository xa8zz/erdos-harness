# An elementary log-power bound for Erdős #872

`Power/Upper.lean` imports the actual minimax definitions via the existing
[`a4-verify/lean`](../../a4-verify/lean) package, not a separate game. The
stronger all-board result and the eventual coefficient-one version are:

```lean
theorem Erdos872.both_log_bound :
    ∃ C : ℝ, ∀ n : ℕ, max (Erdos872.L n : ℝ) (OrderAudit.shortFirst n : ℝ) ≤
      C * n / (1 + Real.log n) ^ (1/5000 : ℝ)

theorem Erdos872.L_log_power :
    ∀ᶠ n : ℕ in Filter.atTop, (Erdos872.L n : ℝ) ≤
      (n : ℝ) / (Real.log n) ^ (1/10000 : ℝ)
```

`Erdos872.both_log_power` proves the second inequality for the maximum as
well. The pins are Lean 4.33.1, Mathlib `0df444a3`, and Mira Leung's
`formal-conjectures@000affb1` (PR 8872). Lines 1–152 of that problem file,
through `L`, match [the official source at `91804c04`](https://github.com/google-deepmind/formal-conjectures/blob/91804c04e56b45f7b1a8c398737b9df77a3118d8/FormalConjectures/ErdosProblems/872.lean#L1-L152)
byte for byte (SHA-256 `144549d00b1705646fc0f57748e11f47207930d770c98698de417539488f0635`).
`shortFirst` changes only the initial Boolean. The imported library has
unrelated open problems; the dependency check is on these particular
theorems, not on the library as a whole.

With `elan` on `PATH`, run from this directory:

```sh
(cd ../../a4-verify/lean && lake exe cache get Mathlib)
./check.sh
```

The script builds only the necessary existing modules, then runs Lean
directly on all nine new files, in order, with warnings fatal and an empty
temporary output directory. It prints theorem types and axiom dependencies.
There is no numerical certificate input.

## Proof map

Put \(s(n)=1+\log n,\ w_c(n)=n/s(n)^c\) for positive integers. Write
\(q_r=\lfloor N/r\rfloor\) for each divisibility-minimal integer \(r>1\)
with \(rP^-(r)>N\). The cones of multiples are disjoint. Work on the
dilated board \(1\le y\le X=\lfloor N/A\rfloor\), first with \(1\le A\le X\).
Let \(P_y\) consist of the **distinct** primes \(A<p\le X\) dividing \(y\);
put \(k_y=|P_y|\), \(R=s(N)/s(A)\), and
\(u_y=(s(N)-\sum_{p\in P_y}\log p)/s(A)\).

1. [Dense](Power/Dense.lean): if no root divides \(y\), then \(R\le u_y2^{k_y}\).
   Indeed, for every nonempty subset of \(P_y\) with product \(d\) and
   least prime \(p\), one has \(dp\le N\), or a minimal root would divide
   \(d\). Removing \(p\) therefore at most doubles the remaining log loss.
   Iterate. No information about exponents of small primes is required.
2. [LogLoss](Power/LogLoss.lean) and [Mertens](Power/Mertens.lean):
   \[
     \sum_{y\le X}\left(\log X-\sum_{p\in P_y}\log p\right)\le 15Xs(A),
     \qquad \sum_{A<p\le X}\frac1p\le\log\frac{s(X)}{s(A)}+9.
   \]
   The first follows by factoring \(X!\), bounding \(\sum_{p\le A}\log p/p\)
   by \(2\log A\), and charging all extra powers by
   \(4X\sum_{m\ge1}m^{-3/2}\). For the second, sandwich the finite Euler
   product at \(1+1/s(X)\) between \(s(X)/(2e)\) and \(2s(X)\), take logs
   with a quadratic remainder, and subtract the lower bound at \(A\).
3. [PrimeMoment](Power/PrimeMoment.lean) and [Cover](Power/Cover.lean):
   counting multiples inductively gives
   \(\sum_y(13/10)^{k_y}\le X\exp((3/10)\sum_{A<p\le X}1/p)\).
   Since \(N<2AX\), the mean of \(u_y\) is at most 17. With
   \(\delta=3/125\), on uncovered points
   \[
     R^\delta\le u_y+(13/10)^{k_y}/R^{3/10}.
   \]
   Otherwise \(R\le u_y2^{k_y}<R^{4\delta+9/10}\le R\), using
   \(2<(13/10)^3\). Thus the uncovered count is at most \(44X/R^\delta\).
4. [RootMoment](Power/RootMoment.lean): the original finite dilation adds
   a floor remainder \(<A\) to \(A\) times the uncovered count. For \(X<A\),
   \(R\le2\) suffices. The resulting number of points outside all cones
   or in cones with \(q_r<A\) is at most \(47N/R^\delta\).
   Set \(x_r=s(N)/s(q_r)\). For the tail \(x_r\ge t\ge1\), take \(A\)
   one past the largest included quotient and use \(s(q+1)\le2s(q)\).
   This gives \(\sum_{x_r\ge t}q_r\le94N/t^\delta\).
5. [TailMoment](Power/TailMoment.lean): dyadic summation bounds
   \(\sum_r q_r x_r^{\delta/2}\) by \(189N\). Bernoulli's inequality at
   \(x_r^c/(6/5)\), raised to 30, gives
   \(x_r^c\le29/25+x_r^{\delta/2}/5000\) for \(c\le1/2500\).
   Therefore \(\sum_r w_c(q_r)\le(6/5)w_c(N)\).
6. [Game](Power/Game.lean): use the existing `Weighted.Budget` theorem for
   **all** opening allowances \(b\ge1\), with rate \(B(b+5)w_a(N)\) and
   \(a=1/5000\). The root count is bounded by the moment at \(2a\), since
   \(w_{2a}(q)\ge1\); outside points use step 4 at \(A=1\). Together they
   cost \(\le w_a(N)/10\) eventually. In the nontrivial range
   \(b<s(N)^a\), the largest opening charge satisfies
   \(b\sqrt N\le w_a(N)/10\) eventually. The recurrence coefficient is at
   most \(1/10+(6/5)(6/5+1/10)/2=0.88\). One fixed \(B\) handles all
   smaller boards. The actual games use \(b=1,2\). Absorb the constant
   by halving the exponent once more.

The finite game core is due to the earlier weighted-sweep work built on
Leung's robust minimax recursion. The large-prime band, residual-log
estimate and explicit power-saving bridge here do not require a dense-divisor
theorem, a prime-number theorem, or any transfer matrix.
