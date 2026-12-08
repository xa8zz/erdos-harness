from fractions import Fraction as F
from pathlib import Path
from subprocess import check_call,check_output
from sys import argv
from tempfile import TemporaryDirectory

p=Path(argv[1])
cpp="""
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I=std::int64_t;using W=__int128_t;constexpr I Q=1000000000;
I up(W a,W b){return I((a+b-1)/b);}
struct Cell{int c;I ul,uh,al,ah,bl,bh,cl=0,ch=0,dl=0,dh=0,m;};
#include "tag_cdf_tight.hpp"
int main(){for(int t:{255,256,257})for(I rad:{0,841173}){
 auto h=[&](int a){return Q*a/128+rad;};auto l=[&](int a){return Q*a/128-rad;};
 std::vector<Cell> cells{{0,l(32),h(32),l(96),h(96),0,0,0,0,0,0,7},
 {1,l(4),h(4),l(48),h(48),l(36),h(36),l(21),h(21),l(19),h(19),11}};
 Intensity z(t,2,cells,2,1,{7,11},{3,2,1,3},{5,4},{0,0},{0,1});
 for(int i=1;i<=t;i++) for(int j=0;j<2;j++)std::cout<<t<<" "<<i<<" "<<j<<" "
 <<z.cnt[i*2+j]<<" "<<z.tag[i*2+j]<<"\\n";
}}
"""
with TemporaryDirectory() as tmp:
    n=Path(tmp)
    (n/"q.cpp").write_text(cpp)
    check_call(["g++","-std=c++20","-O1","-I",p,n/"q.cpp","-o",n/"q"])
    lines=check_output([n/"q"],text=True).splitlines()
tr=((F(3,5),F(2,5)),(F(1,4),F(3,4)))
cost=((96,), (48,36,21,19))
for l in lines:
    t,i,s,c,tag=map(int,l.split())
    prob={(0,s):F(1)};count=mass=0
    for age in range(12):
        if F(1,2**age)<=F(i,t):break
        for old in range(2):
            z=prob.get((age,old),0)
            if not z:continue
            for j,(xs,skip) in enumerate(zip(cost,(2,5))):
                w=z*tr[old][j]; u=(age+skip,j);prob[u]=prob.get(u,0)+w
                for a in xs:
                    a=F(a,128*2**age)
                    if a>F(i,t):count+=w;mass+=a*w
    assert c>=count*10**9 and tag>=(1-mass)*10**9
print('actual tightened header dominates exact all-depth CDF on',len(lines),'threshold/state/radius cases')
