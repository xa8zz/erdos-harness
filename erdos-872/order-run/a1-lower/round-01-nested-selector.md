# A1: a nested-star selector with base two

**True minimax, Prolonger first.** For every family of upper-half targets
$F\subset(n/2,n]\cap[2,n]$,
$$
 L(n)\ \ge\ \sum_{t\in F}2^{-(\tau(t)-2)}.
$$
In fact the right side counts guaranteed exact plays from $F$ by the two
players. No factorization pattern, phase change, off-model error estimate,
or fixed-rank hypothesis is needed. This is a proof draft, not a Lean result.

## A finite lemma

Tokens $e$ have finite sets of blocking slots $D_e$ and optional positive
rewards $w_e$. A Prolonger move scores a live token and permanently captures
all its slots. A Shortener move can delete every live token incident to one
uncaptured slot, score one token at its reward (without having to capture
anything), or pass. Arbitrary incidence, repeated slot sets, empty slot
sets, and mixed sizes are allowed.

Bank the scored rewards plus the sum over live tokens of
$b_e=w_e\,2^{-|D_e\setminus C|}$, where $C$ consists of the slots previously
captured by Prolonger. Construct a *nested* sequence. Let $P_0=\varnothing$.
Given $P_i$, among uncaptured $v\notin P_i$ maximize
$$
 \sum_{e:\ P_i\cup\{v\}\subseteq D_e} b_e
$$
over the pre-move live tokens. If the maximum is positive, append an
attainer to form $P_{i+1}$; otherwise stop. Choose a token $f$ containing
the final prefix $P_m$ (any live token is fine when $m=0$). Its uncaptured
slots are exactly $P_m$.

Write $a_i=\sum_{e:P_i\subseteq D_e}b_e$ for $1\le i\le m$ and
$a_{m+1}=0$. Suppose Shortener deletes an uncaptured slot $z\notin P_m$.
If $m=0$, the slot hits nothing. Otherwise its pre-move mass is at most
$a_1$. Among the tokens containing $P_i$, those also containing $z$ have
mass at most $a_{i+1}$: $z$ was itself a candidate for the next extension.
Thus the mass containing $P_i$ but not $z$ is at least $a_i-a_{i+1}$.
Every unhit token $e$ gains
$(2^{|P_m\cap D_e|}-1)b_e$, including $f$, whose new value is its scored
reward. This pays $b_e$ for *each* nonempty prefix contained in $D_e$,
since their number is at most $|P_m\cap D_e|$. Summing pays at least
$\sum_{i=1}^m(a_i-a_{i+1})=a_1$, enough to cover all hit tokens at their
pre-move values. A pass needs no payment; an exactly scored reply replaces
a coefficient at most $w_e$ by $w_e$. The bank is therefore nondecreasing
over full rounds, including a final Prolonger move without a reply.

For the divisor game let $D_t$ be **all** proper divisors of $t$ other
than $1$. Other upper-half targets are incomparable to a played target.
A non-target reply can affect $F$ only by being a proper divisor of some
live target, and a slot dividing a previously played Prolonger target is
illegal. Shortener's other incidental captures can be ignored. This is the
finite lemma with $w_t=1$; when no target remains, the bank is exact plays.

## Arithmetic and growing rank

Put $H=\log\log n$, with natural logs. For $j=k-1\ge1$, take the product
$m$ of $j$ distinct primes $\le Y=n^{1/(3j)}$ and one prime
$n/(2m)<q\le n/m$. The latter is uniquely the largest prime and
$m\le n^{1/3}$. The dyadic prime number theorem supplies
$\gg n/(m\log n)$ choices uniformly. In the ordered sum of reciprocals of
the small primes, at each stage exclusion of previously chosen primes
costs at most $j/2$. Mertens gives, for $j=o(H)$ and $n$ sufficiently large,
$$
 \#F_k\ \gg\ \frac{n}{\log n}\frac{(H/2)^j}{j!},
 \qquad L(n)\ \ge\ 2^{-(2^k-2)}\#F_k .
$$
This gives the requested lower bound for every fixed $k$ without uniform
Sathe–Selberg estimates. Choosing $k=\lfloor\log_2\log H\rfloor$ gives
$$
 L(n)\ \ge\ \frac{n}{\log n}\,
 \exp\!\left[
      \frac{\log H\,\log\log H}{\log 2}-O(\log H)
 \right].
$$
Indeed $2^k\le\log H$ and $\log(j!)=o(\log H)$. This beats every fixed
power of $\log\log n$ on top of $n/\log n$, but **does not** give a fixed
power gain in $\log n$. The previous $(r+1)^{-r}$ slot bound with
$r=2^k-2$ gives the same leading exponent but the lower-order loss
$O(\log H\,\log\log\log H)$, by taking
$k=\lfloor\log_2(\log H/\log\log H)\rfloor$.

No choice of families or of non-squarefree numbers can make this particular
initial bank yield a fixed power gain. Indeed $\tau(m)\ge 2^{\omega(m)}$,
so for any fixed $0<z<1$,
$2^{-(\tau(m)-2)}\le C_z z^{\omega(m)}$. The standard multiplicative mean
estimate $\sum_{m\le n}z^{\omega(m)}\ll_z n(\log n)^{z-1}$ follows, for
example, from Selberg–Delange applied to
$\zeta(s)^z\prod_p(1+(z-1)p^{-s})(1-p^{-s})^{z-1}$.
Apply this with arbitrarily small fixed $z$. This is a ceiling on the
**certificate**, not an upper bound on the actual game or the selector.

## Checks

`python3 check_nested_selector.py` checks every possible slot or scored
reply using exact scaled integers: 17,488 three-slot incidence states with
weights in $\{1,2\}$, 2,016 states of the common-slot $K_4$ (Rosero $K_5$)
fiber, and 5,000 larger random weighted states. Empty/repeated edges are
allowed in the random tests. Wall time to this checkpoint, 01:08–01:19 UTC
(rounded): 8 minutes theory/proof and reading, 3 minutes empirical checks
and coding, 0 minutes formal verification.
