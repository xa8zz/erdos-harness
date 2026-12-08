#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>

using I=std::int64_t;
int main(){
    std::cout<<"n,q,pi_floor_n_q\n";
    for(I n,t;std::cin>>n>>t;){
        I r=std::sqrt((long double)n);
        while(r+1<=n/(r+1))++r;
        while(r>n/r)--r;
        if(t>r||n<4)return 1;
        std::vector<I> a(r+1),b(r+1);
        for(I i=1;i<=r;++i){a[i]=i-1;b[i]=n/i-1;}
        for(I p=2;p<=r;++p)if(a[p]!=a[p-1]){
            I low=a[p-1],split=r/p,bound=std::min(r,n/p/p);
            for(I i=1;i<=std::min(split,bound);++i)b[i]-=b[i*p]-low;
            for(I i=split+1;i<=bound;++i)b[i]-=a[n/(i*p)]-low;
            for(I j=r;j>=p*p;--j)a[j]-=a[j/p]-low;
        }
        for(I q=1;q<=t;++q)std::cout<<n<<','<<q<<','<<b[q]<<'\n';
    }
}
