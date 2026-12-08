"""Check the compiled tagged intensity against exact infinite two-state laws."""

from fractions import Fraction as F
from pathlib import Path
from subprocess import check_call, check_output
from sys import argv
from tempfile import TemporaryDirectory


def check(source):
    header = Path(source).resolve() / "tag_cdf.hpp"
    assert header.is_file()
    program = r"""
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I=std::int64_t; using W=__int128_t; constexpr I Q=1000000000;
I up(W a,W b){return I((a+b-1)/b);}
struct Cell{int c;I ul,uh,al,ah,bl,bh,cl=0,ch=0,dl=0,dh=0,m;};
#include "tag_cdf.hpp"
int main(){
  for (int t:{256,257}) for(int radius:{0,1440033}){
    std::vector<Cell> cells{
      {0,Q/4-radius,Q/4+radius,3*Q/4-radius,3*Q/4+radius,0,0,0,0,0,0,1},
      {1,Q/4-radius,Q/4+radius,7*Q/16-radius,7*Q/16+radius,
                                  5*Q/16-radius,5*Q/16+radius,0,0,0,0,1}};
    Intensity data(t,2,cells,2,1,{1,1},{3,2,1,3},{5,4},{0,0},{0,1});
    for(int k=1;k<=t;k++)for(int s=0;s<2;s++)
      std::cout<<t<<" "<<radius<<" "<<k<<" "<<s<<" "
               <<data.cnt[2*k+s]<<" "<<data.tag[2*k+s]<<"\n";
  }
}
"""
    with TemporaryDirectory() as d:
        cpp = Path(d) / "test.cpp"
        exe = Path(d) / "test"
        cpp.write_text(program)
        check_call(["g++","-std=c++20","-O2","-I",str(header.parent),str(cpp),"-o",str(exe)])
        lines = check_output([exe],text=True).splitlines()
    state = ((F(3,5),F(2,5)),(F(1,4),F(3,4)))
    tops = ((F(3,4),),(F(7,16),F(5,16)))
    for line in lines:
        t, radius, k, s, cu, mu = map(int,line.split())
        threshold = F(k,t)
        h = [F(q==s) for q in range(2)]
        n = large = F(0)
        scale = F(1)
        while scale > threshold:
            h = [sum(h[i]*state[i][j] for i in range(2)) for j in range(2)]
            for j, xs in enumerate(tops):
                for x in xs:
                    if scale*x > threshold:
                        n += h[j]
                        large += scale*x*h[j]
            scale /= 4
        assert F(cu,10**9) >= n and F(mu,10**9) >= 1-large, (line,n,1-large)
    print("all-depth count/size CDF pairs compared:",len(lines))


if __name__ == "__main__":
    check(argv[1])
