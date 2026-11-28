// Auditoría autónoma. Lee sólo palabras; recorre particiones y demandas enteras.
// Una sola palabra suele cubrir la caja de cotas de todo un intervalo.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using Vec=array<int,4>;
long long partitions=0, coarse=0, exact=0;
int n;
vector<int> groups;
vector<string> words;
vector<vector<Vec>> contributions;
vector<Vec> cap;
int C(int x){return x*(x-1)/2;}
bool covers(const Vec& a,int x,int y,int z,int t){
 return a[0]>=x&&a[1]>=y&&a[2]>=z&&a[3]>=t;
}
void audit(){
 if(groups.size()<6)return;
 ++partitions;
 int B=C(n),H=C(n-6)+10,inc=0,s=groups.size(),G=groups.front(),largestProduct=0;
 for(int j=0;j<s;j++){
   int g=groups[j];B-=C(g);H-=C(g);
   if(j<6)H+=g-1;
   inc+=g*((n-g)/5);largestProduct=max(largestProduct,g*(n-g));
 }
 H=min(H,B-largestProduct);
 int J=C(n-6-G+1);
 int hint=0;
 auto possible=[&](int a,int b,int c,int d){
    if(covers(cap[hint],a,b,c,d))return true;
    for(int i=0;i<(int)cap.size();i++)if(covers(cap[i],a,b,c,d)){hint=i;return true;}
    return false;
 };
 for(int z=1;15*z<=B&&6*z<=inc&&10*z<=H&&14*z<=B-s;z++){
   for(int p=0;15*z+10*p<=B&&10*z+6*p<=H&&14*z+9*p<=B-s&&6*(z-1)+3*p<=J;p++){
     int qmax=min({(B-15*z-10*p)/6,(H-10*z-6*p)/3,(B-s-14*z-9*p)/5,J-6*(z-1)-3*p});
     int tmax=min({(B-15*z-10*p)/3,H-10*z-6*p,(B-s-14*z-9*p)/2});
     // F1 no crece con #cuádruples. F2 sí crece.
     if(possible(tmax+3*p+4*z,qmax+2*p+3*z,p+2*z,z)){++coarse;continue;}
     for(int q=0;q<=qmax;q++){
       int t=min({(B-15*z-10*p-6*q)/3,H-10*z-6*p-3*q,(B-s-14*z-9*p-5*q)/2});
       assert(t>=0);
       if(!possible(t+2*q+3*p+4*z,q+2*p+3*z,p+2*z,z)){
         cerr<<"Falla n="<<n<<" g";for(auto g:groups)cerr<<" "<<g;
         cerr<<" q,p,z,t "<<q<<" "<<p<<" "<<z<<" "<<t<<endl;exit(2);
       }
       ++exact;
       // Una palabra que ya cubre F1 seguirá cubriéndola hasta que su F2 se agote.
       q=max(q,cap[hint][1]-2*p-3*z);
     }
   }
 }
}
void enumerate(int rem,int maximum){
 if(rem==0){audit();return;}
 for(int g=min(rem,maximum);g>=1;g--){
   if((int)groups.size()+1+rem-g<6)continue;
   groups.push_back(g);
   for(size_t i=0;i<cap.size();i++)for(int k=0;k<4;k++)cap[i][k]-=contributions[g][i][k];
   enumerate(rem-g,g);
   for(size_t i=0;i<cap.size();i++)for(int k=0;k<4;k++)cap[i][k]+=contributions[g][i][k];
   groups.pop_back();
 }
}
int main(int argc,char**argv){
 assert(argc>=5);
 for(int i=3;i<argc;i++){ifstream f(argv[i]);assert(f);string w;while(f>>w)words.push_back(w);}
 int lo=stoi(argv[1]),hi=stoi(argv[2]);
 for(n=lo;n<=hi;n++){
    set<string> canonical;
    for(string w:words){string v;for(int j=0;j<n-1;j++)v+=w[j%w.size()];
      assert(v[0]=='0');for(int j=1;j<n-1;j++)assert(v[j]=='0'||v[j]==v[j-1]+1);
      canonical.insert(v);
    }
    contributions.assign(n+1,vector<Vec>(canonical.size()));
    int i=0;for(string w:canonical){
      for(int r=1;r<=n;r++)for(int j=0;j<r-1;j++)
        if(w[j]!='0')contributions[r][i][w[j]-'1']+=r-j-1;
      i++;
    }
    cap=contributions[n];enumerate(n,n);cerr<<n<<" "<<partitions<<endl;
 }
 cout<<"W="<<lo<<".."<<hi<<" particiones="<<partitions<<" cajas="<<coarse<<" saltos_exactos="<<exact<<endl;
}
