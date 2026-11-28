// Perfiles enteros de tres y cuatro columnas, tramos de longitud hasta cuatro.
#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <tuple>
#include <unordered_set>
#include <vector>
using namespace std;
using Key=uint64_t;
const int Z=64;
int pack(int h1,int h2,int h3){return h1+Z*(h2+Z*h3);}
void parts(int k,int w,vector<int>& now,vector<vector<int>>& all){
 if(!k){all.push_back(now);return;}
 for(int v=min(k,w);v;--v){now.push_back(v);parts(k-v,v,now,all);now.pop_back();}
}
int main(int argc,char**argv){
 int r=argc>1?atoi(argv[1]):3;assert(r<=5);
 int S=1<<(2*r),mask=S-1;
 vector<vector<pair<int,int>>> trans(S);
 for(int north=0;north<S;++north){
  for(int marks=1;marks<(1<<r);++marks){
   int digits=north,word=0,east=4;array<int,4> h{};bool ok=true;
   for(int j=0;j<r;++j){
    east=(marks>>j&1)?0:1+min(east,digits%4);digits/=4;
    if(east==4){ok=false;break;}
    word|=east<<(2*j);++h[east];
   }
   if(ok)trans[north].push_back({word,pack(h[1],h[2],h[3])});
  }
  // Una fila puede carecer de marcas si la superior las protege.
  int digits=north,word=0,east=4;array<int,4> h{};bool ok=true;
  for(int j=0;j<r;++j){east=1+min(east,digits%4);digits/=4;if(east==4){ok=false;break;}
   word|=east<<(2*j);++h[east];}
  if(ok)trans[north].push_back({word,pack(h[1],h[2],h[3])});
 }
 vector<int> K;int trials=0,missing=0;
 for(int k=1;k<=38;++k){
  vector<int> a;vector<vector<int>> P;parts(k,4,a,P);
  uint64_t common=(1ULL<<(k+1))-2-(1ULL<<k);
  for(auto& v:P){uint64_t u=1;for(auto x:v)u|=u<<x;common&=u;}
  if(!common)K.push_back(k);
 }
 unordered_set<Key> run{0}; // comienza con la fila entera marcada.
 for(int k=1;k<=K.back();++k){
  if(find(K.begin(),K.end(),k)!=K.end()){
   vector<int> a;vector<vector<int>> P;parts(k,4,a,P);
   set<int> wants{0};for(int j=0;j<r;++j){set<int> nxt;for(auto& m:P){
    int h[4]={};for(int t:m)for(int x=1;x<t;++x)++h[x];
    for(int q:wants)nxt.insert(q+pack(h[1],h[2],h[3]));
   }wants=move(nxt);}
   unordered_set<int> ok;for(auto u:run)ok.insert(u>>(2*r));
   for(int q:wants){++trials;if(!ok.count(q)){++missing;cout<<"falla k="<<k<<" h1,h2,h3="<<q%Z<<","<<q/Z%Z<<","<<q/Z/Z<<"\n";}}
  }
  unordered_set<Key> nxt;for(auto u:run)for(auto [v,h]:trans[u&mask])nxt.insert(((u>>2*r)+h)*(Key)S+v);
  run=move(nxt);
 }
 cout<<"columnas "<<r<<", alturas indivisibles";for(int x:K)cout<<" "<<x;
 cout<<"; perfiles "<<trials<<", fallos "<<missing<<"\n";
}
