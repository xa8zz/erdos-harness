#define main exact_program_main
#include "exact.cpp"
#undef main
#include <random>

int main(int argc,char**argv){
    int top=argc>1?std::atoi(argv[1]):100;
    int trials=argc>2?std::atoi(argv[2]):500;
    std::mt19937 rng(872);
    bool delay=false,force=false;
    for(int n=2;n<=top && !(delay&&force);++n){
        Solver g(n,16);
        for(int j=0;j<trials && !(delay&&force);++j){
            U m=ones(g.sz);std::vector<int> history;
            while(m){
                U iso=0;
                for(U a=m;a;a&=a-1){
                    int i=first(a);
                    if((m&g.nb[i])==bit(i))iso|=bit(i);
                }
                U core=m&~iso;
                if(count(iso)%2 && count(core)<=28){
                    bool s=history.size()%2;
                    int actual=g.position(m,s),fixed_delay=count(iso)+g.position(core,s);
                    int fixed_force=count(iso)+g.position(core,!s);
                    if((fixed_delay!=actual&&!delay)||(fixed_force!=actual&&!force)){
                        std::cout<<"n="<<n<<" "<<(s?"S":"P")<<" transcript:";
                        for(int x:history)std::cout<<" "<<x;
                        std::cout<<" ; actual="<<actual<<" delay="<<fixed_delay<<" force="<<fixed_force<<" ; isolated:";
                        for(U v=iso;v;v&=v-1)std::cout<<" "<<g.value[first(v)];
                        std::cout<<std::endl;
                    }
                    delay|=fixed_delay!=actual;force|=fixed_force!=actual;
                }
                int target=std::uniform_int_distribution<int>(0,count(m)-1)(rng);
                U a=m;
                for(int i=0;i<target;++i)a&=a-1;
                int i=first(a);history.push_back(g.value[i]);m&=~g.nb[i];
            }
        }
    }
    std::cout<<"observed force error="<<force<<" delay error="<<delay<<"\n";
}
