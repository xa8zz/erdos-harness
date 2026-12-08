#define main tailmain
#include "rank_tail_upper.cpp"
#undef main
int main(){
    int r;while(std::cin>>r){
        TailBox b{};b.r=r;for(int i=0;i<r;i++)std::cin>>b.n[i];for(int i=0;i<r;i++)std::cin>>b.j[i];
        Arr a{},tmp{},x{},l{},h{};U u,z;
        b.corner(-1,false,x,u,l);b.corner(-1,true,x,z,h);
        Banks k{};k.r=r;
        for(int i=0;i<r;i++){
            b.corner(i,false,tmp,z,x);a[i]=tmp[i];
            k.a[i]=a[i];k.lo[i]=U(W(Q)*Q/h[i]);k.hi[i]=up(W(Q)*Q,l[i]);
        }
        k.walk(0,0,1,Q);
        std::cout<<u;
        for(int i=0;i<r;i++){b.corner(i,true,tmp,z,x);std::cout<<" "<<a[i]<<" "<<tmp[i];}
        for(int m=0;m+1<(1<<r);m++){
            Opt o;for(int i=0;i<r;i++)if(m>>i&1)o.x[o.n++]=a[i];o.order();
            std::cout<<" "<<k.b[m]<<" "<<k.c[m]<<" "<<o.get(false)<<" "<<o.get(true);
        }
        std::cout<<"\n";
    }
}
