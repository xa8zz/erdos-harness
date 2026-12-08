#include "upper_pack.hpp"
#include <vector>
#include <iostream>
#include "upper_high_action.hpp"
int main(){
    HighAction h;int nt;std::cin>>h.nh>>h.profiles>>nt;
    for(int j=0;j<h.nh;j++){int g;std::cin>>g;h.group.push_back(g);}
    std::vector<U>w(h.nh*nt);for(auto&v:w)std::cin>>v;
    for(int k=0;k<h.profiles;k++){
        for(int g=0;g<6;g++){U a;std::cin>>a;h.total.push_back(a);}
        for(int g=0;g<h.nh;g++){U a;std::cin>>a;h.atom.push_back(a);}
    }
    for(W z:h.apply<W>(w,0,nt)){std::cout<<U(z>>64)<<" "<<U(z)<<"\n";}
}
