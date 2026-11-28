// Control por composiciones de cada lápiz y suma de sus pares unitarios.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using I=pair<int,int>; using P=array<int,8>;
int pairs(int n){return n*(n-1)/2;}
int pc(int n){return __builtin_popcount(n);}
using Pens=array<I,4>;
map<Pens,set<I>> memorized;
const set<I>& feasible(Pens pens){
 sort(pens.begin(),pens.end());if(memorized.count(pens))return memorized[pens];
 set<I> reachable{{0,0}};
 for(auto [n,minparts]:pens){
  set<I> next;
  // c,s,d significan ternas, individuales y parejas de unitarios.
  for(int c=0;c*3<=n;c++)for(int s=0;s+3*c<=n;s++){
   int rem=n-s-3*c;if(rem%2||s+c+rem/2<minparts)continue;
   for(auto [q,h]:reachable)next.emplace(q+c*3+rem/2,h+c);
  }
  reachable.swap(next);
 }
 return memorized.emplace(pens,reachable).first->second;
}
int main(int argc,char**argv){
 ifstream source(argv[1]),claimed(argv[2]);set<P> expected,got;
 char ch;P v;while(claimed>>ch){for(int &i:v)claimed>>i;expected.insert(v);}
 int J,k,K,e,H;long long iter=0;
 while(source>>ch>>J>>k>>K>>e>>H){
  if(J!=3||K<7||K+k<=13)continue;
  int V=k+K-8;
  for(auto lines:vector<vector<int>>{{15},{7,9,10,12},{3,5,6,9,10,12}}){
   int delta=0;for(int l:lines)delta+=pc(l)-1;
   for(int a=0;a<16;a++){
    int cnt=pc(a),g=K-2*cnt,u=V-g;if(g<0||u<0||u+4-cnt<=4)continue;
    if(cnt==0?H!=K:H>5)continue;
    if(cnt>=2&&!count(lines.begin(),lines.end(),a))continue;
    vector<int> sec;for(int l:lines)if(l!=a)sec.push_back(l);
    if(any_of(sec.begin(),sec.end(),[](int l){return pc(l)>=3;}))continue;
    int e2=e-!cnt;if(e2<0)continue;
    // Se prueban todas las líneas secundarias entre dos dobles con o sin unitario.
    for(int pattern=0;pattern<(1<<sec.size());pattern++){
     int marked=pc(pattern),allunits=0,crosslimit=0;Pens pens;
     for(int v=0;v<4;v++){
      int ray=0;for(int i=0;i<int(sec.size());i++)if(pattern>>i&1&&sec[i]>>v&1)ray++;
      bool ina=a>>v&1;int available=V-ray-(ina?g:0);
      int minparts=H-ray-(ina&&g>0);if(!ina)minparts=max(minparts,g-ray);
      pens[v]={available,max(0,minparts)};allunits+=available;
      if(!ina)crosslimit+=min({available,2*g,2*u});
     }
     auto& variants=feasible(pens);if(variants.empty())continue;
     for(int i2=0;i2<=e2;i2++)for(int i3=0;i3+i2<=e2;i3++)for(int i4=0;i2+i3+i4<=e2;i4++){
      int i5=e2-i2-i3-i4,top=i5?5:i4?4:i3?3:i2?2:0;
      if(cnt&&H!=top)continue;int needed=pairs(V)-pairs(g)-i2-3*i3-6*i4-10*i5;
      auto it=variants.lower_bound({needed,0});
      while(it!=variants.end()&&it->first==needed){
       int t=it->second,f=needed-3*t;++it;
       if(g*u-(i2+2*i3+3*i4+4*i5)>min(crosslimit,f+2*t))continue;
       int x5=t+marked+i5;if(!x5)continue;
       got.insert({3,k,K,e,4-delta,allunits-2*f-3*t+i3,f+i4+int(sec.size())-marked,x5});iter++;
      }
     }
    }
   }
  }
 }
 assert(got==expected);cout<<"Histogramas "<<got.size()<<"; derivaciones "<<iter<<"; perfiles distintos de cuatro lápices "<<memorized.size()<<"\n";
}
