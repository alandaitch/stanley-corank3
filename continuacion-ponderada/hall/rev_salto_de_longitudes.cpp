// Cota de parejas por separado en rayos grandes y pequeños; revisa todas las longitudes.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <set>
using namespace std;
using T=array<int,6>;
int C(int x){return x*(x-1)/2;}
int grupal(int sum,int groups,int lo,int hi){
 if(!groups)return 0;assert(groups*lo<=sum&&sum<=groups*hi);
 if(lo==hi)return groups*C(lo);
 int holes=hi*groups-sum,full_lo=holes/(hi-lo),mixed=holes%(hi-lo);
 return full_lo*C(lo)+(groups-full_lo)*C(hi)-(mixed?C(hi)-C(hi-mixed):0);
}
int main(int argc,char**argv){
 set<T> pending;long long tests=0;int rounded=0;
 for(int t=5;t<35;++t)for(int W=5*t-6;W<=164;W++)for(int H=max(2*t-3,8);H*4<3*W;H++)for(int r=t;r*7<3*W;r++)for(int B=t;B<=r;B++){
  int mass=W-r-B,V=W-r,U=W-H,k=min(U,V),principal=H>=r;
  if(k<=B)continue;
  for(int m=1;m*t<=mass;m++){
   int n=m+2;int gMin=max(0,H-n);if(m*t+gMin>mass)continue;tests++;
   int gweight=max(gMin,mass-m*B);
   int gcount=max(gMin,(gweight+t-2)/(t-1));
   int inside=grupal(mass-gweight,m,t,B)+grupal(gweight,gcount,1,t-1);
   int Tcap=min((t-1)*n-r-t,k-1-r-B-n+2*t)+(principal?0:r-t+1);
   if(Tcap<t-2||(!principal&&Tcap<H-t+1))continue;
   int top=min(H,Tcap+t-1);if(principal&&H>=U+2*(top-2))continue;
   int free=C(W)-C(r)-C(B)-inside-principal*C(H);int cost=0,lost=0;
   for(int ell=2*t-3;ell<=top;ell++){
    int d=ell-t+1;cost=max(cost,Tcap*(C(ell)+6*ell-3)/d);lost=max(lost,Tcap*(C(ell)-6)/d);
   }
   int target=3*(2*W-r-B)+cost;
   if(free>=target)continue;
   int e=(free-lost+5)/6+principal;
   if(e+C(B)+m*C(t)>=V*(B-1)+V/2+C(H-2)+H-3)continue;
   pending.insert({W,t,r,B,n,H});
   if(B>5){assert(free>=target-3);rounded++;}
  }
 }
 if(argc>1){set<T> ref;ifstream f(argv[1]);T z;while(f>>z[0]>>z[1]>>z[2]>>z[3]>>z[4]>>z[5])ref.insert(z);assert(f.eof()&&ref==pending);}
 assert(pending.size()==14&&rounded==1);cout<<"Tuplas recorridas "<<tests<<", restos "<<pending.size()<<", resueltos por congruencia "<<rounded<<".\n";
}
