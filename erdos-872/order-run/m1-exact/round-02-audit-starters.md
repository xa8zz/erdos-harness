# Independent audit of M4 `56a79a9`: PASS

I checked the prime-swap, odd projection, dyadic remainder and Hanner
sandwich against the actual game. Conditional on the separately audited
endpoint bridge, no additional unproved combinatorial hypothesis is needed.

* Under \(q\mapsto p\) on \(p\)-free integers, the inverse on the image
  replaces \(p\mapsto q\). It preserves divisibility; applying the
  inverse to a divisor of an image produces a divisor of the preimage,
  automatically below the cutoff. Thus this is a **downset** embedding,
  not just a graph injection. It proves S's optimal initial choice of
  2 for unit endpoint weights, not uniqueness and not finite literal
  length optimality.
* A full P move has odd part \(u\). If \(u=1\) it buys no odd vertex;
  if \(u\) was virtually down, every odd divisor it could buy is
  already virtually down. A virtual up \(u>1\) would put \(u\) in
  the real upset, contradicting availability of its full multiple.
  S's virtual-to-real reply can take a real minimum below the odd
  virtual move, or any minimum when that odd move is already real up.
  At either stopping boundary the two inclusions give the claimed
  score comparison. Unit 1 is not implicitly played.
* For odd part \(u>B=\lfloor n/\log^3n\rfloor\), the integer
  \(u\ge B+1\) is strictly greater than \(n/\log^3n\), giving
  tower depth at most \(1+3\log\log n/\log2\). Summing full towers
  over **all** \(u\le B\) is an overcount and gives
  \(O(n\log\log n/\log^3 n)=o(n/\log n)\), by the factorial
  inequality; it includes powers of two.
* Root 1 in the intentionally enlarged poset makes the S cooling
  scaffold \(t\). The mean equals the temperature at first contact,
  and the left stop's slopes \(0,-1\) yield
  \(m\le1+E_P\le2m\), not an unwarranted exact half.

`audit_m4_starter.py` independently compares 184 P/S odd projections
on random integer weights up to 22, every prime-pair downset image
for five cutoffs (6,559 pairs), exact rooted means through \(n=17\),
and dyadic counts through \(1,786,931\). The result is equality of
liminf and limsup exponents *between* starters, not proof that
liminf equals limsup.
