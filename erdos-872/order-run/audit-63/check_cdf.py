"""Compare the production count and mass recursions with exact threshold distributions."""

from fractions import Fraction as F
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory

temp = TemporaryDirectory()
root = Path(temp.name)
source = Path(__file__).resolve().parents[1] / "m1-exact/lower_quad_certificate"
p = root / "test_cdf.cpp"
p.write_text(r"""
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I=std::int64_t;
using W=__int128_t;
constexpr I Q=1000000000;
I up(W a,W b){assert(a>=0&&b>0);return I((a+b-1)/b);}
struct Cell {int c; I ul,uh,al,ah,bl,bh,cl=0,ch=0,dl=0,dh=0,m;};
#include "tag_cdf_tight.hpp"
int main(){
    for(int T:{127,128,129,257})for(I pad:{0,404729}){
        auto lo=[&](I a){return a?Q*a/64-pad:0;};
        auto hi=[&](I a){return a?Q*a/64+pad:0;};
        auto C=[&](I j,I u,I a,I b,I c,I d,I w){
            return Cell{int(j),lo(u),std::min(hi(u),Q/2),lo(a),hi(a),
                lo(b),hi(b),lo(c),hi(c),lo(d),hi(d),w};
        };
        std::vector<Cell> cells{C(0,32,32,0,0,0,11),C(1,16,28,20,0,0,13),
            C(2,8,24,17,15,0,17),C(3,4,19,17,14,10,19)};
        Intensity z(T,3,cells,4,3,{11,13,17,19},
            {5,3,2,1, 3,1,4,2, 13,3,10,1},{11,10,27},{0,1,2},
            {2,1,0,1, 1,0,2,0, 0,2,1,2});
        for(int i=1;i<=T;i++)for(int s=0;s<3;s++)
            std::cout<<T<<" "<<pad<<" "<<i<<" "<<s<<" "<<z.cnt[3*i+s]<<" "<<z.tag[3*i+s]<<"\n";
    }
}
""")
exe = root / "test_cdf"
check_call(
    [
        "g++",
        "-std=c++20",
        "-O2",
        "-Wall",
        "-Wextra",
        "-Werror",
        "-fopenmp",
        "-I",
        source,
        p,
        "-o",
        exe,
    ]
)
codes = check_output([exe], text=True).splitlines()
assets = [(32,), (28, 20), (24, 17, 15), (19, 17, 14, 10)]
weights = [(5, 3, 2, 1), (3, 1, 4, 2), (13, 3, 10, 1)]
nex = [(2, 1, 0, 1), (1, 0, 2, 0), (0, 2, 1, 2)]
records = {}
for ln in codes:
    t, pad, i, s, c, m = map(int, ln.split())
    if (t, s, i) not in records:
        P = {(0, s): F(1)}
        count = F(0)
        mass = F(0)
        cursor = 0
        while t > i * (1 << cursor):
            for st in range(3):
                prev = P.get((cursor, st), F(0))
                if not prev:
                    continue
                for k, (w, h) in enumerate(zip(weights[st], assets)):
                    z = prev * F(w, sum(weights[st]))
                    key = cursor + k + 1, nex[st][k]
                    P[key] = P.get(key, F(0)) + z
                    for a in h:
                        if t * a > 64 * (1 << cursor) * i:
                            count += z
                            mass += z * F(a, 64 * (1 << cursor))
            cursor += 1
        records[t, s, i] = count, 1 - mass
    count, mass = records[t, s, i]
    assert c >= 10**9 * count and m >= 10**9 * mass
print(
    "Production header >= exact all-depth count and mass in",
    len(codes),
    "threshold/state/radius cases (",
    len(records),
    "distinct exact thresholds and initial states )",
)
