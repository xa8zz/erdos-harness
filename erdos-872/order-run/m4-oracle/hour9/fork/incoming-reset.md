# A small incoming prime controls all older-proper nominal coupons

Let \(P\) be a complete finite canonical prefix with incoming residual
budget \(R\). Every prefix atom exceeds \(R\); all of \(P\) at unit
multiplicity leave \(R\). For \(S\subseteq P\) define
\[
 C_S=\max_n\bigl(\textstyle\prod n_i\bigr)
          (1-\sum_{i\in S}n_i x_i),\qquad
 A(P)=R\sum_{S\subsetneq P} C_S^{-1},\quad C_\varnothing=1 .
\]
Take feasible integer counts in the max. Each \(C_S>0\);
\(C_P=R\) since the entire prefix is compulsory. The earlier
singleton ledger at the next root satisfies \(A(P)\le4I_j\):
each singleton \(x\) of that root has \(b(S,x)\le C_S/x\) and
\(\log(1+1/b(S,x))\ge x/(2C_S)\); their total cost exceeds \(R/2\).
Since the ledgers sum at most the full energy, this state is bounded
on a positive-density class of complete ideal Gibbs prefixes
(the entropy/energy bound in `hour7/joint-pressure/small-residual.md`).

**Reset.** Append a prime \(p=(1-u)R\). For each proper \(S\), choose
an optimizer of product \(M\), slack \(m\), so \(Mm=C_S\).
If \(m\ge2R\), add \(p\) once leaving at least half the slack.
Otherwise the optimizer has some repeated older atom: the one-copy
slack is strictly greater than \(2R\), because an older atom \(>R\)
is missing. Replacing one duplicate by \(p\) loses at most half the
product and does not diminish slack. In either case \(C_{S+p}\ge C_S/2\).
The only other proper subset in \(P+p\) is the old full prefix
without \(p\). Consequently
\[
                   A(P+p)\le u(1+3A(P)).
\]
In particular a fixed sufficiently tiny incoming prime reset inside
the common older history can ensure \(2^r A(P+p)\le1\) for any fixed
marked rank \(r\). The reset's rarity affects how often the boundary
occurs, not a *conditional* comparison between siblings after it.

**Universal forward energy.** At a prefix with state \(A(P)\), append
\(k\) current atoms \(H\) of total at most \(R\), and an arbitrary
finite future list of total at most \(vR\), \(v\le1/(8e)\).
For each proper older \(S\) and each \(U\subseteq H\), include all
future subsets \(T\) for which \(U\cup T\ne\varnothing\). The sum
of their genuine joint coupon log costs is at most
\[
       16\,2^k A(P)
            \left(1+\sum_{j\ge1}\frac{(4j)^j}{j!}v^j\right).
\]
In particular there is no future-rank or length cutoff.

For \(T\ne\varnothing\), \(j=|T|\), set each future count to
\(1+\lfloor R/(4j y)\rfloor\) at its absolute cost \(y\).
These use at most \(R/4+vR\le R/2\) and have product at least
\(\prod_{y\in T}R/(4j y)\). Add \(U\) once. If the older maximizing
slack \(m\ge4R\), the current and future allocations use at most
\(3R/2\); multiply one of these coordinates' counts by
\(\lceil m/(4R)\rceil\). Its previous allocated mass is at most
\(R\), so the additional cost is at most \(m/4\), and the entire
request fits. This gains at least \(m/(4R)\) relative to the
displayed future product. If \(m<4R\), remove at most two old
duplicates until the available slack is at least \(2R\). Every
duplicate costs \(>R\), and if duplicates run out first the
one-copy slack of this proper \(S\) exceeds \(2R\). At least
\(M/4\ge C_S/(16R)\) product remains. These arguments give
\[
 b_{S,U,T}\ \ge\ \frac{C_S}{16R}
                  \prod_{y\in T}\frac{R}{4|T|y}.
\]
For \(T=\varnothing,\ U\ne\varnothing\) the same construction
omits the future allocation and repeats a current coordinate
when needed. Now use \(\log(1+1/b)\le1/b\), elementary symmetric
sums at most \((vR)^j/j!\), and sum over \(U,S\).

For the **full** \(S=P\), if every current \(H\)-atom exceeds
\(aR\) and \(v\le a/(8e)\), the total of crossing terms with
\(U\subsetneq H,\ T\ne\varnothing\) is \(O(2^k v/a)\).
One copy of each chosen old and current atom leaves at least
\(aR\), so the same future allocation with budget \(aR\) suffices.
For \(U=H\) and a canonical entire \(H\) leaving precisely \(vR\)
the full-prefix counts are forced once, hence all such prices are
*exactly* the independently normalized future prices.

These bounds are on nominal coupon energy. They neither clear an
actual earlier S ban nor grant a turn currently owed to a mixed cell.
