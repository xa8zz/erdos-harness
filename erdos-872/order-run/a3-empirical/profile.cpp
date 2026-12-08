#define main exact_program_main
#include "exact.cpp"
#undef main
#include <fstream>
#include <sstream>

static std::pair<int,int> burn(const Solver& g,U board,int n) {
    std::array<int,SIZE> up{};
    for(U a=board;a;a&=a-1){
        int j=first(a);
        for(U z=board&g.nb[j];z;z&=z-1){
            int i=first(z);
            if(g.value[i]>g.value[j])++up[j];
        }
    }
    int best=-1,score=-1;
    for(U a=board;a;a&=a-1){
        int i=first(a),x=g.value[i];
        if(2*x<=n)continue;
        int s=0;
        for(U z=board&g.nb[i];z;z&=z-1){
            int j=first(z);
            if(g.value[j]<x)s+=up[j]*up[j];
        }
        if(s>score || (s==score && (best<0 || x>g.value[best]))){best=i;score=s;}
    }
    if(score<=0){
        int bestdegree=SIZE,big=-1;
        for(U a=board;a;a&=a-1){
            int i=first(a),deg=count(board&g.nb[i])-1;
            if(big<0 || g.value[i]>g.value[big])big=i;
            if(deg && (deg<bestdegree || (deg==bestdegree && g.value[i]>g.value[best]))){
                bestdegree=deg;best=i;
            }
        }
        if(bestdegree==SIZE)best=big;
    }
    return {best,std::max(0,score)};
}

int main(int argc,char** argv){
    if(argc<4 || argc>7){
        std::cerr<<"profile FIRST LAST exact.csv [TT_LOG2=21] [DEPTH=1] [STEP=1]\n";return 2;
    }
    int lo=std::atoi(argv[1]),hi=std::atoi(argv[2]),lg=argc>4?std::atoi(argv[4]):21;
    int depth=argc>5?std::atoi(argv[5]):1,step=argc>6?std::atoi(argv[6]):1;
    if(step<1 || lo>hi || depth<1)return 2;
    Solver g(hi,lg);
    std::ifstream f(argv[3]);std::string line;
    if(!f)return 2;
    std::array<std::array<int,2>,SIZE+2> vals{};
    std::getline(f,line);
    while(std::getline(f,line)){
        for(char& c:line)if(c==',')c=' ';
        std::istringstream row(line);
        int n,p,s;row>>n>>p>>s;
        if(row && n<=hi)vals[n]={p,s};
    }
    std::cout<<"n,starter,ply,actor,value,chosen,live_divs,live_prime_divs,live_multiples,burnsq,burnsq_regret,burnsq_score,all_optimal\n";
    for(int n=lo;n<=hi;n+=step){
        if(!vals[n][0]){std::cerr<<"missing n="<<n<<"\n";return 2;}
        U root=0;for(int i=0;i<g.sz;++i)if(g.value[i]<=n)root|=bit(i);
        for(bool starter:{false,true}){
            U m=root;int k=vals[n][starter];bool s=starter;
            for(int ply=1;m && ply<=depth;++ply){
                std::vector<int> options;
                for(U a=m;a;a&=a-1){
                    int i=first(a);U child=m&~g.nb[i];
                    if(s?!g.at_least(child,0,false,k):g.at_least(child,0,true,k-1))options.push_back(i);
                }
                if(options.empty())throw std::logic_error("no optimal move");
                std::sort(options.begin(),options.end(),[&](int i,int j){return g.value[i]<g.value[j];});
                int chosen=options.front(),x=g.value[chosen],mult=0,div=0,prime=0;
                for(U a=m&g.nb[chosen]&~bit(chosen);a;a&=a-1){
                    int v=g.value[first(a)];
                    if(v>x){++mult;continue;}
                    ++div;bool isp=true;
                    for(int d=2;d*d<=v;++d)if(v%d==0){isp=false;break;}
                    prime+=isp;
                }
                int bx=0,regret=0,bscore=0;
                if(!s){
                    auto [bi,score]=burn(g,m,n);bx=g.value[bi];bscore=score;
                    if(std::find(options.begin(),options.end(),bi)==options.end()){
                        regret=1;
                        while(k-regret>1 && !g.at_least(m&~g.nb[bi],0,true,k-regret-1))++regret;
                    }
                }
                std::cout<<n<<","<<(starter?"S":"P")<<","<<ply<<","<<(s?"S":"P")<<","<<k<<","<<x
                         <<","<<div<<","<<prime<<","<<mult<<","<<bx<<","<<regret<<","<<bscore<<",";
                for(size_t j=0;j<options.size();++j)std::cout<<(j?" ":"")<<g.value[options[j]];
                std::cout<<std::endl;
                m&=~g.nb[chosen];--k;s=!s;
            }
        }
    }
}
