# Full-clone fixed-law `.601704` witness

Run from this directory:

```sh
M1_REPLAY_THREADS=6 bash replay.sh ./work .601704
```

Requires Python 3, GNU `sha256sum`, and a C++20 compiler with OpenMP. The default rebuilds the integer cost matrix. To regenerate and hash-check all inputs but use the recorded 29 KiB matrix for a shorter arithmetic-only audit, add `M1_USE_RECORDED_MATRIX=1`. The latter is not a physical matrix rebuild.

The archive contains the immutable category policy and shaded weights, not raw cells, fine cells, or vertex charts. Generation uses the original exact Jensen mass minorants, checked against the original SHA-256s, then constructs tighter trimer polygon and quad mixed-corner supports. The refined trimer and quad dimensions are `(576,96,24)` and `(96,32,16,16)`. Body and fine masses, probability rows, shading credits and both charts are checked before building the tagged matrix. The immutable policy came from a reverse-adjoint entropy proposal; the verifier uses only its integer weights. `NOTES.md` describes the support and old-bank arguments, the normalized quad budget, and the nonuniform dyadic grid.

At `.602`, the directed log surplus is `94941418874 / 10^14`, and the same-law native-prime slope is at most `319937273165581 / 10^14`. At `.601704`, the directed log surplus is at least `29998252123503/12500000000000000000`, so the before-half full-clone pressure is at least `12500029998252123503/6250000000000000000 > 2`. The fixed-law crossing upper is `96253648513402881/159968636582790500 = .6017032498966607…`. This archive does not claim a minimax theorem.
