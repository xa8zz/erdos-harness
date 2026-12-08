std::vector<I> outer_breaks(const ChartTail& chart,B mina,B maxa,int n){
    std::vector<I> cuts={mina.l,maxa.h};
    for(int i=1;i<n;++i)cuts.push_back(fl(W(n-i)*mina.l+W(i)*maxa.h,n));
    std::array<I,3> z{};
    for(auto& p:chart.corners)for(int i=0;i<3;++i)z[i]+=p[i];
    for(auto& p:z)p/=4;
    auto threshold=[&](std::array<int,4> v){
        I al=D*v[0],bt=v[1]*z[0]+v[2]*z[1]+v[3]*z[2];
        I p=D-bt,q=al-bt;
        if(q<0){p=-p;q=-q;}
        if(p<=0||q<=0||p>=q)return;
        I a=fl(W(p)*D,q);if(mina.l<a&&a<maxa.h)cuts.push_back(a);
    };
    for(int S=1;S<16;++S){
        if((S&7)==7)continue;
        std::array<int,4> v{};
        for(int j=0;j<4;++j)v[j]=(S>>j)&1;
        for(int j=0;j<4;++j)if(v[j]){
            auto w=v;
            for(int f=1;f<=(j==3?8:7);++f){++w[j];threshold(w);}
            for(int k=j+1;k<4;++k)if(v[k]){w=v;++w[j];++w[k];threshold(w);}
        }
    }
    std::sort(cuts.begin(),cuts.end());cuts.erase(std::unique(cuts.begin(),cuts.end()),cuts.end());
    return cuts;
}
