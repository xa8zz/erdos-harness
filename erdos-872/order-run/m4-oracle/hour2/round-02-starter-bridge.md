# The two starting players have the same lower and upper logarithmic exponents

**True minimax theorem.** Write \(L_P(n),L_S(n)\) for the original
integer game. Then, without assuming either exponent converges,
\[
       \frac{\log L_P(n)-\log L_S(n)}{\log\log n}\longrightarrow0.
\]
Thus the two liminf exponents agree and the two limsup exponents agree.
If one critical exponent exists, both exist and are equal. This does
**not** identify the exponent or prove its existence. The proof uses
the separately audited M1 endpoint bridge `a508d66`; the new steps are
the prime-swap, odd-part retraction, and dyadic downset estimate.

## 1. Unit weights and an optimal Shortener opener

Use the endpoint game on \(X_n=\{2,\ldots,n\}\). P claims the live
ideal of a current maximum into \(D\); S sends the live filter of a
current minimum into \(U\). Write \(E_i(X;w)\) for the optimal
terminal \(w(D)\), \(E_i(X)\) for weight 1 at every vertex.
Changing M1's threshold weights to all-unit weights changes the score
on **every play** by at most \(n/\log^2 n\); the move set is unchanged.
Since the threshold values are \(\gg n/\log n\), by M1 this makes a
\(1+o(1)\) change of endpoint values. In particular \(\log E_i(X_n)\)
and \(\log L_i(n)\) differ by \(o(\log\log n)\) for each starter.

If \(A\) is a downset of a poset \(B\), the \(A\) game is the \(B\)
game started from \((\varnothing,B\setminus A)\); the latter set is an
upset. M1's same-mover state monotonicity gives \(E_i(A)\le E_i(B)\).
After an initial S move the chosen vertex must be a prime \(p\), and
the residual board is \(A_p=\{x\in X_n:p\nmid x\}\). For primes \(p<q\)
map \(A_p\) into \(A_q\) by replacing each factor \(q\) with \(p\),
leaving all other factors fixed. The integer never increases. Unique
factorization makes this an order isomorphism onto its image, and the
image is a downset: each nonunit divisor of an image lifts to a divisor
of its preimage, hence still lies below the cutoff. Unit weights are
preserved. Consequently \(E_P(A_p)\le E_P(A_q)\).

**Exact finite conclusion for this payoff:** an S opening of \(2\) is
optimal for every \(n\ge2\), with
\[
 E_S(X_n)=E_P(O_n), \qquad O_n=\{x\in X_n:x\text{ odd}\}.
\]
This does not assert 2 is optimal for the original finite length
payoff, nor for arbitrary nonconstant weights.

## 2. Exact odd-part shadow

For either mover, the entire \(X_n\) endpoint game with weight 1 only
on odd vertices has value **exactly** \(E_i(O_n)\).
The \(\ge\) direction is downset monotonicity, with those weights.
For the reverse, couple the real full game to the virtual odd game
while maintaining
\[
 D_{\rm real}\cap O_n\subseteq D_{\rm virt},\qquad
 U_{\rm real}\cap O_n\supseteq U_{\rm virt}.
\]
When real P takes \(y\), every odd divisor of \(y\) divides its odd
part \(u=y/2^{v_2(y)}\). If \(u>1\), it cannot be virtually up:
that would put \(u\) in the real upset and make \(y\) already dead.
If \(u\) is virtually live, extend it to a virtual maximum and claim
that ideal. If it is virtually down, all the needed odd divisors are
already down. If \(u=1\), there is no such odd divisor in the game.
In either latter case take any virtual maximum. No P move increases
either upset.

When virtual S takes \(x\), it cannot be real down (otherwise it was
virtually down). If it is real live, take any real current minimum
below it; its upset contains \(x\) and all odd multiples sent up by
the virtual move. If \(x\) is already real up, any real minimum works.
No S move increases either downset. These responses give S a strategy
against all real P choices, using her optimal virtual odd strategy.
If the real board ends first its odd bank is already bounded above
by the virtual bank; if the odd board ends first, all still-available
real odd vertices lie in virtual \(D\) since virtual \(U\) is already
in real \(U\). Neither early termination can reverse the score bound.
The proof covers the empty odd board at \(n=2\); it never plays vertex 1.

## 3. A log-log, not log, charge for dyadic towers

Let \(H=\log\log n\), \(B=\lfloor n/\log^3 n\rfloor\), and let \(D\)
be **any** downset of \(X_n\), not necessarily a game terminal. All
elements with odd part \(u>B\) lie in chains of at most
\(1+3H/\log2\) finite members each. A nonempty such chain in \(D\)
contains \(u\in D\cap O_n\). Elements with odd part \(u\le B\),
including powers of 2, have total count at most
\[
 \sum_{1\le u\le B}\left(1+\frac{\log(n/u)}{\log2}\right)
 \le B\left(1+\frac{\log(n/B)+1}{\log2}\right)
 =O(nH/\log^3 n)=o(n/\log n).
\]
The middle inequality uses \(\log B!\ge B\log B-B\). Thus
uniformly \(|D|\le(1+3H/\log2)|D\cap O_n|+o(n/\log n)\).
Both full-board payoffs here have the identical endpoint history set,
so this inequality passes through minimax. Part 2 then gives
\[
 E_P(X_n)\le(1+3H/\log2)E_P(O_n)+o(n/\log n).
\]
The odd-board value itself is \(\gg n/\log n\): the primes above
\(n/2\) are isolated mandatory moves, and P claims his own selected
vertices with unit weight at at least half the number of moves minus
one. By Part 1 and nonnegative initiative,
\[
             1\ \le\ \frac{E_P(X_n)}{E_S(X_n)}
                    \ \ll\ \log\log n .
\]
Taking logs and applying Part 1 proves the theorem.

## One scalar Hanner mean for both exponents

Let \(G_n\) be the unit-weight endpoint game on \(\{1,\ldots,n\}\),
now intentionally **including** 1. Rooted \(G_n\) has a unique S
opening on 1 killing everything, so its right cooling scaffold is \(t\).
P's first choice is a maximum and gains one extra point for 1, leaving
exactly the residual game after the same move in \(X_n\). Therefore
its P-start value is \(1+E_P(X_n)\). In Hanner's recursion the two
scaffolds meet at the temperature, equal in this case to the mean
\(m(G_n)\), because the right scaffold is \(t\). The left stop starts
at \(1+E_P(X_n)\), is nonincreasing with slopes 0 or \(-1\), and
freezes at that mean. Hence
\[
           m(G_n)\le 1+E_P(X_n)\le2m(G_n).
\]
So the **single scalar function** \(m(\{1,\ldots,n\})\) has both
original starters' lower and upper exponents. This does not make
calculating that function asymptotically easy.
