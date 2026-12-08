# Two compressed banks that fail locally

Neither counterexample disproves a lower bound on `L(n)`; each refutes the proposed **one target move per round, nondecreasing-bank proof**. As in A1, an honest Prolonger target captures *all* its actual divisors; only the coefficient being tested changes.

**Reciprocal true slots:** `w(t)=1/(1+#unmarked proper divisors)`. Take all squarefree upper-half targets for `n=161`. After legal pairs `(143,2),(83,3)`, the marked divisors are `11,13`. The 23 remaining targets have pre-round bank mass `103/6`; all non-prime survivors are semiprimes. Every target choice admits a legal reply 5 or 7 making the paired bank change at most `−1/6`, even with the selected target fully scored. This state uses an allowed preparatory line, not a forced line.

**Maximal true slots:** `w(t)=2^(−#unmarked maximal proper divisors)`. At `n=20,000` take two 8-target families of squarefree triples `2ab` and `3cd` in the upper half, with all 32 other prime factors distinct (`compressed_banks.py` gives them). Each token has three maximal proper divisors, so starts at `1/8`. Any target chosen in one family captures no maximal proper divisor of another token; the gain is `7/8`. Shortener legally plays the opposite center, deleting eight tokens and costing `1`. Thus *at the initial board* every target choice loses `1/8` in the pair. Capturing the shared small prime really does help Prolonger, but this particular credit does not register it.

`python compressed_banks.py` checks every Prolonger target and explicit Shortener responses using exact rational arithmetic.
