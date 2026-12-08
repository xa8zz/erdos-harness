#include <numeric>
#include <type_traits>

struct HighAction{
    int profiles=0,nh=0,ny=0,nz=0;
    std::vector<int>group,used;
    std::vector<U>total,atom;
    template<class Out,class V>std::vector<Out> apply(const std::vector<V>&w,int first,int nt)const{
        std::vector<Out>ans(std::size_t(nt)*profiles);
#ifdef _OPENMP
#pragma omp parallel for schedule(static)
#endif
        for(int t=0;t<nt;t++){
            std::vector<int>order(nh);std::iota(order.begin(),order.end(),0);
            if(!atom.empty())std::sort(order.begin(),order.end(),[&](int i,int j){return w[(first+i)*nt+t]>w[(first+j)*nt+t];});
            for(int q=0;q<profiles;q++){
                if(!used.empty()&&!used[t*ny+q/nz])continue;
                std::array<U,6>left{};for(int g=0;g<6;g++)left[g]=total[q*6+g];
                Out z=0;
                for(int j:order){
                    int g=group[j];
                    U take=atom.empty()?left[g]:std::min(left[g],atom[q*nh+j]);left[g]-=take;
                    z+=Out(take)*w[(first+j)*nt+t];
                }
                ans[std::size_t(t)*profiles+q]=z;
            }
        }
        return ans;
    }
};
