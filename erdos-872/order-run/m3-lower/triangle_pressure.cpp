#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <vector>
int main(int argc,char**argv){
  int N=argc>1?atoi(argv[1]):12, L=argc>2?atoi(argv[2]):4;
  double T=argc>3?atof(argv[3]):.4,c=argc>4?atof(argv[4]):.65,K=argc>5?atof(argv[5]):1;
  bool tail=argc>6&&atoi(argv[6]), mult=argc>7&&atoi(argv[7]);
  int base=argc>8?atoi(argv[8]):1;
  int n=1;for(int l=0;l<L;l++) n*=N;
  std::vector<double> u(N), w(N);
  for(int i=0;i<N;i++){
    u[i]=T*pow((i+.5)/N,1/(1-c));
    w[i]=pow(T,1-c)/((1-c)*N*(1-u[i]));
  }
  std::vector<float> e((long)n*N);
  double asym=0;
  for(int s=0;s<n;s++){
    int n0=s;
    double pr=1;
    std::vector<double> sums(1,0);
    for(int l=0;l<L;l++){
      double v=u[n0%N];n0/=N;
      pr*=v;double a=(1-v)/pr;
      int M=sums.size();sums.resize(2*M);
      for(int j=0;j<M;j++)sums[j+M]=sums[j]+a;
    }
    for(int i=0;i<N;i++){
      double h=0, m=1;
      for(unsigned j=1;j<sums.size();j++){
        double k=floor((1+sums[j])/(1-u[i]));
        double row=K<0?1/(base*pow(2.,floor(log2((1+k)/base)))):K/(1+k);
        h+=row; m*=1-row;
      }
      double t=(1-u[i])/(1-T)*(1<<L)*pr*T/(1-2*T)*(K<0?2:K);
      e[(long)s*N+i]=w[i]*std::max(0.,(mult?m:1-h)-(tail?t:0));
    }
  }
  std::vector<double> f(n,1),g(n);
  for(int step=0;step<21;step++){
    for(int s=0;s<n;s++){
      double a=0;for(int i=0;i<N;i++)a+=e[(long)s*N+i]*f[(s*N+i)%n];
      g[s]=a;
    }
    asym=g[0];for(double&z:g)z/=asym;
    std::swap(g,f);
  }
  std::cout<<N<<" "<<L<<" "<<T<<" "<<c<<" "<<K<<" "<<tail<<" "<<mult<<" "<<base<<" -> "<<std::setprecision(11)<<asym<<"\n";
}
