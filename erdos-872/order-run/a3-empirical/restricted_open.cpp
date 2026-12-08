#define main exact_program_main
#include "exact.cpp"
#undef main
#include "burn_move.hpp"

static bool at_least(Solver& g,U m,bool s,int threshold,int fixed,int n){
    if(!m || threshold<=0)return threshold<=0;
    if(!fixed)return g.at_least(m,0,s,threshold);
    if(!s){
        int i=burn(g,m,n).first;
        return at_least(g,m&~g.nb[i],true,threshold-1,fixed-1,n);
    }
    for(int j=0;j<g.sz;++j){
        int i=g.order_s[j];
        if((m&bit(i)) && !at_least(g,m&~g.nb[i],false,threshold-1,fixed,n))return false;
    }
    return true;
}

int main(int argc,char** argv){
    if(argc!=4 && argc!=5){std::cerr<<"restricted N OPTIMAL_LP MAX_FORCED_P [TT_LOG2=21]\n";return 2;}
    int n=std::atoi(argv[1]),v=std::atoi(argv[2]),maxfix=std::atoi(argv[3]);
    Solver g(n,argc==5?std::atoi(argv[4]):21);
    U m=ones(g.sz);
    std::cout<<"n,fixed_P_opening_moves,length_against_optimal_S,unrestricted_L_P\n";
    for(int f=1;f<=maxfix;f++){
        while(v>0 && !at_least(g,m,false,v,f,n))--v;
        std::cout<<n<<","<<f<<","<<v<<","<<argv[2]<<std::endl;
    }
    return 0;
}
