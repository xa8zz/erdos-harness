# The same finite minimax, seen as a prime-band entropy game

**Exact for the integer game, both starters separately.** Put
\(\mu_n=\operatorname{Unif}\{2,\ldots,n\}\), \(H=\log\log n\). If
\(A\) is the set of moves in a complete play, let \(C(A)=-\log\mu_n(A)\).
There are equal primal and dual formulas
\[
 C(A)=\min_{Q:\ Q(A)=1}D(Q\Vert\mu_n)
     =\max_{R\ {\rm probability}}\min_{x\in A}\log\frac{R(x)}{\mu_n(x)}.
 \tag{1}
\]
Indeed \(D(Q\Vert\mu_n)=C(A)+D(Q\Vert\mu_n(\cdot\mid A))\) on
that support. The least ratio on \(A\) is bounded by its \(\mu_n\)-weighted
mean \(R(A)/\mu_n(A)\); the conditional law attains both extrema.
With the initial player fixed and \(A_{\sigma\tau}\) the played set of a
P/S strategy pair, ordinary perfect-information minimax now gives
\[
 \log((n-1)/L_{\rm starter}(n))
 = \min_\sigma\max_\tau C(A_{\sigma\tau})
 = \max_\tau\min_\sigma C(A_{\sigma\tau}).                   \tag{2}
\]
There is no randomized-game or interchangeable-private-information
assumption. Applying a decreasing transform to the original payoff
reverses the optimization directions; a backward-induction saddle
still works. Divide (2) by \(H\) for the exact effective exponent.
Existence of its limit, or equality of the two starters' limits, is open.

**A concrete common proof obligation.** For a game lower bound, exhibit
a single P strategy and, after every opposing play, a sampler supported
on the resulting \(A\) with total KL at most \((\alpha+o(1))H\).
For a game upper bound, exhibit one S strategy and, after every
opposing play, a probability ledger whose likelihood ratio on **every**
played integer is at least \(\exp((\alpha-o(1))H)\). The witnesses may
depend on the terminal history. Designing an online strategy that
certifies its witnesses is the nontrivial quantifier; just writing down
the posterior of the eventual \(A\) has not achieved this.

## Prime bands, including the dust

Partition prime labels into bins, e.g. fixed-width cells on **absolute**
\(s=\log\log p\). Encode an integer by the *actual* prime-power product
in each bin. Reveal the bins in either order. Let \(Y_j\) be the
product in bin \(j\) and \(h\) the revealed prefix. Then the exact
primal cost in (1) is a sum of conditional KL expenditures
\[
 \sum_j \mathbb E_{h\sim Q}
     D\big(Q(Y_j\mid h)\ \Vert\ \mu_n(Y_j\mid h)\big).
 \tag{3}
\]
The dual odds \(R(h)/\mu_n(h)\) form a nonnegative mean-one martingale
under \(\mu_n\) and multiply the successive conditional likelihood
ratios. The reference \(\mu_n(Y_j\mid h)\) is exact by counting the
possible remaining cofactors of \(hY_j\) with the residual size budget.
No assertion of independent Poisson prime bins is needed.

More explicitly let \(b(x)\) be *any* coarse prime profile, let
\(\mu_b\) be its prior frequency, and let
\(s_b=|A\cap b^{-1}(b)|/|b^{-1}(b)|\). Then
\[
 C(A)=\min_{\rho} \left\{D(\rho\Vert\mu_b)+
                     \sum_b \rho_b[-\log s_b]\right\}.        \tag{4}
\]
The minimizing \(\rho_b=\mu_b s_b/\mu_n(A)\) is determined **after**
the play. The two terms are profile rarity and within-profile selection
cost. They clarify what a proposed pressure has to estimate; choosing
\(\rho\) before the opponent responds is a different game.

For a diagnostic, `entropy_ledger.py` uses four equal cells of
\([\log\log2,\log\log n]\). Its first reveal is the full sorted multiset
of within-bin prime exponents (not identities). The remaining reveals
give the actual prime labels. On an exact A3 optimal \(n=180\) line
the P-start terminal cost is 1.060251 nats, of which the pooled profile
explains .636068; S-start is 1.236142, of which .802365. In the **fixed
heuristic matchup**, burn-squared versus topkill at \(100,000\), the
length is 18,710, \(C=1.676102\), and only .440790 comes from the
pooled profile. The remaining 73.7% is conditional label information.
These are exact decompositions of the particular lines, not asymptotic
attributions or a bound on optimal play. Results: `entropy-optimal-lines.csv`
and `entropy-one-match.csv`. To reproduce the latter:

```
g++ -O3 -std=c++20 ../a3-empirical/arena.cpp -o /tmp/m1-arena
/tmp/m1-arena 100000 burnsq topkill trace >/tmp/m1-score 2>/tmp/m1-actions
python3 entropy_ledger.py --trace 100000 /tmp/m1-actions
```

The ordinary diffuse limit cannot supply (3) on its own. Two independent
uniform test integers share a prime \(>n^\delta\) with probability
\(\le(1+o(1))\sum_{m>n^\delta}m^{-2}=O(n^{-\delta})\). Yet an
intentional move at precisely such a prime deletes an entire family
of multiples. A finite collection of independent limiting
Poisson–Dirichlet samples almost surely has no equal macroscopic prime
labels. One needs conditionally shared labels (or growing samples), not
merely the marginal distribution of a typical factorization. The
[moment wall](round-01-moment-wall.md) makes the stronger all-histories
failure quantitative.

## Bilateral potentials without averaging away the player

For a P-to-move live state \(R\), write \(R_{xy}\) for the state after
the P choice \(x\) and S reply \(y\); if \(x\) ends the game take a
formal null \(y\). Let \(d_{xy}=2\) or \(1\) accordingly. For a scalar
\(\Phi(\varnothing)=0\), define its pair slope
\[
 h_\Phi(R)=\min_x\max_y\frac{\Phi(R)-\Phi(R_{xy})}{d_{xy}}.
 \tag{5}
\]
If \(0<c\le h_\Phi(R)\le C\) at every such nonempty reachable
state, then \(\Phi(R_0)/C\le L_P(R_0)\le\Phi(R_0)/c\).
For the upper bound S makes the drop at least \(c\) per actual ply;
for the lower bound P makes it at most \(C\). Telescope until empty.
The exact unrestricted choice \(\Phi=L_P\) gives \(h_\Phi=1\) by
the two-ply Bellman equation, including the one-ply boundary. The
S-first value is \(1+\min_y L_P(R_y)\); it is not automatically the
same as the P-first estimate on \(R_0\). Equations (1)–(5) are
finite common-dual formulations, not closed low-dimensional formulas.
`audit_pair_slope.py` verified the two entropy-transformed starting
values and unit pair slopes on all 20,152 reachable \((n,R)\) pairs
for \(2\le n\le22\), counting the empty state for each \(n\).
