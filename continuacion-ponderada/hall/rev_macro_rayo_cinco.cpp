// Construye las macrotuplas desde las dos ramas del tamaño máximo exterior.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <set>
using namespace std;
using Tuple=array<int,5>;
int c(int x){return x*(x-1)/2;}
constexpr int N=146;
int dp[N+1][N+1],atleast[N+1][N+1];
int main(int argc,char**argv){
 for(auto &row:dp)fill(begin(row),end(row),-1000000);
 dp[0][0]=0;
 for(int n=1;n<=N;n++)for(int d=1;d<=n;d++)for(int v=1;v<=min(n,4);v++)dp[n][d]=max(dp[n][d],dp[n-v][d-1]+c(v));
 for(int n=0;n<=N;n++)for(int d=n;d>=0;--d)atleast[n][d]=max(dp[n][d],d<n?atleast[n][d+1]:-1000000);
 set<Tuple> result;long long loops=0;
 for(int W=1;W<=N;W++)for(int H=8;4*H<3*W;H++)for(int r=5;7*r<3*W;r++)for(int B=5;B<=r;B++){
  int mass=W-r-B;if(mass<5)continue;
  for(int m=1;m*5<=mass;m++){
   int n=m+2,small=mass-5*m,groups=max(0,H-n);if(groups>small)continue;loops++;
   int P=c(W)-c(r)-c(B)-10*m-atleast[small][groups];
   int primary=H>=r,other=W-max(H,r);
   int room=other-B-1;if(room<0)continue;
   int T=5*min(m-1,room/5)-r-n+10+(primary?0:r-4);
   if(T<0||(!primary&&H-4>T))continue;
   int top=min(H,4+T),S0=P-primary*c(H);
   if(primary&&2*H>=W+2*(top-2))continue;
   int excess=0,loss=0;
   for(int l=5;l<=top;l++){
    int penalty=l==5?28:l==6?18:c(l)+6*l+7;
    excess=max(excess,penalty*T/(l-4));loss=max(loss,(c(l)-6)*T/(l-4));
   }
   if(S0>=3*(2*W-r-B)+excess)continue;
   int e=primary+(S0-loss+5)/6,V=W-r;
   if(e+c(B)+10*m-V*(B-1)>=V/2+c(H-2)+H-3)continue;
   result.insert({W,r,B,n,H});
  }
 }
 assert(result.size()==231&&(*result.rbegin())[0]==48);
 if(argc>1){set<Tuple> comp;ifstream f(argv[1]);Tuple t;while(f>>t[0]>>t[1]>>t[2]>>t[3]>>t[4])comp.insert(t);assert(f.eof()&&comp==result);}
 cout<<"Tuplas geométricas recorridas "<<loops<<", restos "<<result.size()<<", W máximo "<<(*result.rbegin())[0]<<". Rango superior analítico desde W=147.\n";
}
