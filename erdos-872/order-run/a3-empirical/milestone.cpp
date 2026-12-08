#define main exact_program_main
#include "exact.cpp"
#undef main

int main(int argc,char**argv){
    if(argc<3){std::cerr<<"milestone N opening... [certify]\n";return 2;}
    int n=std::atoi(argv[1]);Solver g(n,23);
    U full=ones(g.sz);int best=0,guess=std::lround(.345*n);
    std::cout<<"n,first_move,length,scope\n";
    for(int a=2;a<argc;++a){
        if(std::string_view(argv[a])=="certify"){
            bool higher=g.at_least(full,0,false,best+1);
            if(higher)best=g.solve(full,n,false,best+1);
            std::cout<<n<<",all,"<<best<<",L_P"<<std::endl;continue;
        }
        int x=std::atoi(argv[a]);
        auto it=std::find(g.value.begin(),g.value.begin()+g.sz,x);
        if(it==g.value.begin()+g.sz)return 2;
        U child=full&~g.nb[it-g.value.begin()];
        int v=1+(child?g.solve(child,n,true,guess-1):0);
        best=std::max(v,best);guess=v;
        std::cout<<n<<","<<x<<","<<v<<",one_opening"<<std::endl;
    }
    return 0;
}
