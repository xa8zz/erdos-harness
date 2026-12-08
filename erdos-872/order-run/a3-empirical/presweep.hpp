#pragma once

struct PrePlan {
    struct Good {
        int t,k;
        std::array<int,12> slots;
        long double weight,original;
    };
    std::vector<int> primes;
    std::vector<long double> cost;
    std::vector<Good> good;
    PrePlan(const Board& b,int q,int a,int z){
        if(q<=1)return;
        long double ln=std::log((long double)q);
        std::vector<int> index(q+1,-1);
        for(int p=2;p<=q;++p)if(b.spf[p]==p){
            long double u=std::log((long double)p)/ln;
            if(100*u+1e-16L<a || 100*u-1e-16L>z)continue;
            index[p]=primes.size();primes.push_back(p);cost.push_back(u);
        }
        for(int t:b.partitions.at(q).roots){
            if(b.spf[t]==t)continue;
            Good row{t,0,{},0,0};
            bool ok=true;
            for(int y=t;y>1;){
                int p=b.spf[y],j=index[p];
                y/=p;
                if(j<0 || y%p==0){ok=false;break;}
                if(row.k>=int(row.slots.size()))throw std::logic_error("root factor capacity");
                row.slots[row.k++]=j;
            }
            if(!ok)continue;
            int h=q/t;
            row.weight=h/std::pow(std::log(2.L*h),.431L);
            long double m=cost[row.slots[0]],sum=std::log((long double)t)/ln;
            row.original=row.weight/((1+m)*(1+sum-m));
            good.push_back(row);
        }
    }
};

struct PreSweep {
    const Board& b;
    int a,z;
    bool top_only;
    int top_moves=0,local_moves=0,top_tracked=0,last_top_tracked=0,top_deferred=0;
    std::vector<char> done,deferred,preempted,exhausted;
    std::map<int,PrePlan> plans;
    PreSweep(const Board& b,const std::string& name):b(b),top_only(name.starts_with("pretop_")),
            done(b.n+1),deferred(b.n+1),preempted(b.n+1),exhausted(b.n+1){
        auto i=name.find('_'),j=name.find('_',i+1);
        if(i==name.npos || j==name.npos)throw std::invalid_argument(name);
        a=std::stoi(name.substr(i+1,j-i-1));z=std::stoi(name.substr(j+1));
        if(a<1 || a>=z || z>=50)throw std::invalid_argument("cutoffs must obey 0 < a < b < 50");
        top_tracked=plan(b.n).good.size();
    }
    PrePlan& plan(int q){return plans.try_emplace(q,b,q,a,z).first->second;}
    void note(int x){
        preempted[x]=1;
        for(int p:b.ds(x))preempted[p]=1;
    }
    int choose(int node,const std::vector<char>&live){
        if(done[node] || (top_only && node!=1))return 0;
        int q=b.n/node;
        auto const& pl=plan(q);
        int pick=-1;
        for(size_t j=0;j<pl.primes.size();++j)if(live[node*pl.primes[j]]){pick=j;break;}
        if(pick<0){
            done[node]=1;
            if(node==1)last_top_tracked=std::count_if(pl.good.begin(),pl.good.end(),
                                                     [&](auto const& row){return live[row.t];});
            for(int t:b.partitions.at(q).roots)if(preempted[node*t]){
                deferred[node*t]=1;
                if(node==1)++top_deferred;
            }
            return -1;
        }
        if(!exhausted[node]){
            std::vector<long double> h(pl.primes.size());
            int tracked=0;
            for(auto const& row:pl.good)if(live[node*row.t]){
                bool full=true;
                long double cost=0;
                for(int k=0;k<row.k;++k){
                    int j=row.slots[k];
                    if(preempted[node*pl.primes[j]]) full=false;else cost+=pl.cost[j];
                }
                long double price=full?row.original:row.weight/(1+cost);
                for(int k=0;k<row.k;++k){
                    int j=row.slots[k];
                    if(live[node*pl.primes[j]])h[j]+=price;
                }
                ++tracked;
            }
            if(node==1)last_top_tracked=tracked;
            if(!tracked)exhausted[node]=1;
            for(size_t j=pick+1;j<pl.primes.size();++j)
                if(live[node*pl.primes[j]] && h[j]>h[pick])pick=j;
        }
        if(node==1)++top_moves;else ++local_moves;
        return node*pl.primes[pick];
    }
};
