// Presupuesto entero de parejas en cada uno de cuatro lápices con secundarias de masa cinco.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
int C(int n){return n*(n-1)/2;}
int bits(int m){return __builtin_popcount(m);}
using Hist=array<int,8>;
int main(int argc,char**argv){
 assert(argc==2);ifstream in(argv[1]);assert(in);string line;set<Hist> hist;
 while(getline(in,line)){
    istringstream s(line);char tag;int j,k,K,e,H;s>>tag>>j>>k>>K>>e>>H;
    if(j!=3||K<=6||K+k-4<=9)continue;
    int V=K+k-8;assert(4*V/2<64);
    for(auto internal:vector<vector<int>>{{15},{7,9,10,12},{3,5,9,6,10,12}}){
     int delta=0;for(int m:internal)delta+=bits(m)-1;
     for(int A=0;A<16;A++){
      int a=bits(A),G=K-2*a,U=V-G;
      if(G<0||U<0||k-4+a<=4||(!a&&H!=K)||(a&&H>5))continue;
      if(a>1&&find(internal.begin(),internal.end(),A)==internal.end())continue;
      vector<int> secondary;for(int m:internal)if(m!=A)secondary.push_back(m);
      if(any_of(secondary.begin(),secondary.end(),[](int m){return bits(m)>2;}))continue;
      set<array<int,6>> signatures;
      for(int pick=0;pick<(1<<secondary.size());pick++){
        int marked=bits(pick);array<int,4> incidence{};
        for(int n=0;n<int(secondary.size());n++)if(pick>>n&1)
          for(int p=0;p<4;p++)incidence[p]+=bool(secondary[n]>>p&1);
        vector<int> inside,outside;
        for(int p=0;p<4;p++)((A>>p&1)?inside:outside).push_back(incidence[p]);
        sort(inside.begin(),inside.end());sort(outside.begin(),outside.end());
        array<int,6> key={marked,a,0,0,0,0};int z=2;
        for(int v:inside)key[z++]=v;for(int v:outside)key[z++]=v;
        if(!signatures.insert(key).second)continue;
        array<unsigned long long,64> dp{};dp[0]=1;int singles=0,maxcross=0;
        for(int p=0;p<4;p++){
            bool insideA=A>>p&1;int t=incidence[p],n=(insideA?U:V)-t;
            int groups=max(0,H-t-int(insideA&&G>0));if(!insideA)groups=max(groups,G-t);
            array<unsigned long long,64> next{};
            for(int h=0;h<=n/3;h++)for(int f=0;2*f+3*h<=n&&f+2*h<=n-groups;f++){
                for(int row=0;row+h<64;row++)next[row+h]|=dp[row]<<f;
            }
            singles+=n;dp=next;
            if(!insideA)maxcross+=min({n,2*G,2*U});
        }
        int pure=e-int(!a);if(pure<0)continue;
        for(int n5=0;n5<=pure;n5++)for(int n4=0;n4+n5<=pure;n4++)for(int n3=0;n3+n4+n5<=pure;n3++){
            int n2=pure-n3-n4-n5,top=n5?5:n4?4:n3?3:n2?2:0;
            if(a && top!=H)continue;
            int pureLinks=4*n5+3*n4+2*n3+n2;
            int Q=C(V)-C(G)-10*n5-6*n4-3*n3-n2;
            for(int h=0;3*h<=Q && h<64;h++){
                int f=Q-3*h;
                if(f>=64||!(dp[h]>>f&1))continue;
                if(G*U>pureLinks+min(f+2*h,maxcross))continue;
                int n1=singles-2*f-3*h;
                int x3=n1+n3,x4=f+n4+secondary.size()-marked,x5=h+n5+marked;
                if(!x5)continue;
                assert(2*x3+5*x4+9*x5==k*K+C(k)-e-3+delta);
                hist.insert({j,k,K,e,4-delta,x3,x4,x5});
            }
        }
      }
     }
    }
 }
 for(auto a:hist){cout<<"f";for(int v:a)cout<<" "<<v;cout<<"\n";}
}
