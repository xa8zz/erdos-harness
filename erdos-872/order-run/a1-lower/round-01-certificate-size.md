# Arithmetic size of the two slot certificates, including growing rank

**An estimate for a proved minimax lower bound, not an upper bound on
the game.** Let $H=\log\log n$, $I_n=(n/2,n]\cap\mathbb Z$, and
$S(n)=\sum_{t\in I_n}2^{-(\tau(t)-2)}$. Then, with absolute constants,
$$
 S(n)\asymp\frac n{\log n}
 \max_{k\ge1}\frac{H^{k-1}}{(k-1)!}2^{-2^k}.
$$
In particular non-squarefree targets or combining ranks cannot beat an
optimized single squarefree rank by more than a constant factor. The max
formula retains the integer-rounding oscillations at the maximizing rank.
Its logarithm after removing $n/\log n$ is
$(\log H)(\log\log H)/\log 2+O(\log H)$.

For A4’s original bounded-slot certificate, optimized over all upper-half
families and slot bounds, the corresponding maximum has the factor
$(2^k-1)^{-(2^k-2)}$ in place of $2^{-2^k}$. Its logarithm is
$$
 \frac{\log H}{\log2}\big(\log\log H-\log\log\log H\big)+O(\log H).
$$
No uniform Sathe–Selberg estimate is needed for either result.

## Upper estimate

Use $\omega$ for the number of distinct prime factors. Uniformly in
$k\ge1$,
$$
 \#\{t\in I_n:\omega(t)=k\}\ll
 \frac n{\log n}\frac{(H+C)^{k-1}}{(k-1)!}.
$$
Indeed, expand $\log t=\sum_{p^a\parallel t}a\log p$ and write $t=up^a$.
For fixed $u$, summing $a\log p$ over $p^a\le n/u$ costs $O(n/u)$ by
Chebyshev's bound for primes (higher powers cost
$O(\sqrt{x}\log^2(2x))=O(x)$ at endpoint $x$). Now
$$
 \sum_{u\le n:\omega(u)=k-1}\frac1u
 \le\frac1{(k-1)!}\left(\sum_{p\le n}\frac1{p-1}\right)^{k-1}
 \le\frac{(H+C)^{k-1}}{(k-1)!}.
$$
Divide by $\log(n/2)$. Since $\tau(t)\ge2^k$, this bounds the entire
base-two certificate by the corresponding rank sum. It also bounds any
family with at most $r$ slots and common coefficient $(r+1)^{-r}$: a
rank-$k$ member has coefficient at most $(2^k-1)^{-(2^k-2)}$.

For base two the successive term ratios at harmonic parameter $h$ are
$R_k=(h/k)2^{-2^k}$. They fall by at least a factor four per step,
so the sum is within an absolute factor of its maximum. For the other
bank put $g(k)=(2^k-2)\log(2^k-1)$, $g(1)=0$. Its log ratios are
$\log(h/k)-[g(k+1)-g(k)]$. Here $g(k+1)-g(k)=(k+2)2^k\log2+O(k)$
and its successive differences grow to infinity. Again the sum is within
an absolute factor of its maximum (the finitely many initial indices
cost only an absolute constant). In both cases a maximizing $k$ is
$O(\log\log H)$, so replacing $h=H+C$ by $H$ there costs $1+o(1)$.

## Matching lower estimate

Take $k=j+1$ in the squarefree construction of
[`round-01-nested-selector.md`](round-01-nested-selector.md). At each choice
of a new prime, the available reciprocal sum is at least
$H-\log(3j)-C-j/2$. For $j=O(\log\log H)$ its $j$-th power is
$(1-o(1))H^j$, since $j(\log(3j)+C+j/2)=o(H)$. Dyadic PNT on the last
prime therefore supplies the matching rank lower estimate with an absolute
constant. The two crossing ratios locate the optimal $k$ respectively at
$\log_2\log H+O(1)$ and
$(\log\log H-\log\log\log H)/\log2+O(1)$, giving the displayed asymptotics.

This also works **Shortener first**, up to $1-o(1)$ of the chosen squarefree
family: deleting a small prime $p\le n^{1/(3j)}$ removes
$O((n/\log n)H^{j-1}/(p(j-1)!))$, i.e. an $O(j/H)$ fraction. To see the
upper bound, fix $p$, sum over the other $j-1$ distinct small primes, and
use dyadic prime **upper** estimates since $n/m\ge n^{2/3}$. A large prime
outside the small pool occurs in at most $n^{1/3}$ targets (at most one
per multiplier). A composite first move hits a subfamily of a prime star,
and an exact move scores. Then start the selector on the surviving family.

## Why discarding tiny stars does not produce a power gain

Suppose each target has weight $0\le w_t\le1$ and tracks only a subset
$G_t$ of its proper nontrivial divisors. Allow the solver to pay for
untracked hits from true move credit: for each $d$ the total weight of
targets with $d\mid t$, $d\ne t$, $d\notin G_t$ is at most $B$. Then the
same selector indeed gives the valid lower certificate
$$
 \frac{1}{B+1}\sum_t w_t\,2^{-|G_t|}.
$$
For a mixed reply charge the tracked hits by telescoping, then the sum
of post-Prolonger coefficients of untracked hits is at most $B$, charged
to an additional $B$ per actual move. Dividing by $B+1$ normalizes all
credits to length. This includes any degree cutoff or fractional weighting.

But its value is at most
$$
 \sqrt n+\sum_{t\in I_n}2^{-(\tau(t)-2)/2}.
$$
Indeed all targets missing *any* small proper divisor $d\le\sqrt n$
have total weight at most $B\lfloor\sqrt n\rfloor$ by summing the leakage
condition. On all remaining targets, pairing complementary proper
divisors shows $|G_t|\ge(\tau(t)-2)/2$. Replacing the coefficient
$\log2$ of $2^k$ by half that coefficient in the preceding maximum
changes the optimizing rank by $O(1)$, hence the logged gain by
$O(\log H)$ only. This rules out a fixed power gain from this masking
and charging variation; it is not a claim about history-dependent
or nonlocal charges.

## Checks and time

Direct numerical maximization for $\log H=10,100,1000,10000$ gave the
base-two optima $k=4,8,11,14$ and the original optima $2,5,8,11$.
The masking estimate was also checked on 298 boards with random weights and
slot subsets. Reproduce with `python3 check_certificate_size.py`.
01:28–01:38 UTC (rounded): 9 minutes theory, including alternative
strategies that did not close, 1 minute empirical testing, 0 minutes Lean.
