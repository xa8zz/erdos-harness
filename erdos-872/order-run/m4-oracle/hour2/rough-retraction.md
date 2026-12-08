# Discarding a growing microscopic set of prime generators

**Corollary of the odd-part shadow.** Put \(H=\log\log n\), and take
\(B(n)\le H^{1+o(1)}\). Delete from the unit-weight endpoint board
every multiple of every prime up to \(B\). The surviving rough-board
endpoint minimax, for either starter, has the same upper and lower
logarithmic exponents as the original length. No asymptotic prime
independence or smooth-number density estimate is needed.

First, for any fixed \(n\) and *any* chosen set of primes \(\mathcal P\),
the entire endpoint game with nonnegative score supported on
\(\mathcal P\)-free integers has precisely the value of their induced
subgame with that score. They form a downset. Repeat the exact two-way
coupling in `round-02-starter-bridge.md`: project a real P move \(y\)
to \(u=y/\prod_{p\in\mathcal P}p^{v_p(y)}\), its greatest
\(\mathcal P\)-free divisor. If \(u=1\) there was no such game vertex
downward; if \(u\) is virtually down, all possible scored divisors
are already banked virtually. Otherwise it is virtually live, since a
virtually up \(u>1\) would put \(y\) in the real upset. The S response
and terminal cases are unchanged.

For the comparison of scores let \(\mathcal P=\{p:p\le B\}\) and
\(\Psi(x,B)\) count the \(B\)-smooth integers in \([1,x]\), unit
included. Every integer is uniquely \(u d\) with \(u\) rough and \(d\)
smooth. For any fixed \(0<s<1/2\), Rankin's elementary bound gives
\[
 \Psi(x,B)\le x^s\prod_{p\le B}(1-p^{-s})^{-1}
 \le x^s\exp(O_s(B^{1-s}))=x^s\exp(o(H)).
\]
For this last estimate one may sum over all integers up to \(B\);
\(-\log(1-p^{-s})\ll_s p^{-s}\).
Set \(M=\lfloor n/\log^3 n\rfloor\). The total number of integers
with rough part \(u\le M\) is at most
\[
 n^s\exp(o(H))\sum_{1\le u\le M}u^{-s}
 \ll_s n/(\log n)^{3(1-s)-o(1)}=o(n/\log n).
\]
For \(u>M\), its fiber has at most
\(\Psi(\log^3 n,B)\le(\log n)^{3s+o(1)}\) members, and if any member
belongs to a downset \(D\), then \(u\in D\). Thus total unit weight
is at most \((\log n)^{3s+o(1)}\) times its rough-only weight plus
the uniform negligible tail. Choose \(s\) fixed after any desired
exponent tolerance, then let \(n\to\infty\). The optimal rough-board
value is \(\gg n/\log n\) by the isolated primes above \(n/2\) and
unit P equalities. The pointwise inequality, exact shadow, and M1
length bridge prove the claim.

This does not permit silently setting \(B=n^\delta\) or even
\(B=(\log n)^\delta\): the displayed Rankin error is not subpower
there. It removes a specific growing small-prime range without
changing the exponent, not the full shared-core problem.
