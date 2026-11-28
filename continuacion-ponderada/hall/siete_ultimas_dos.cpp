// Dos transiciones de tres filas; contaminación sólo en las seis partes de la primera.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using namespace std;using V=vector<int>;using U=uint64_t;
int pc(int a){return __builtin_popcount((unsigned)a);}
int ar[512][512];
bool dom(int a,int b){return ar[a/16][b/16]>=a%16-b%16;}
bool cubre(int c,int u,const V &B){
 u*=16;
 for(int d:B)if(dom(c,d)&&dom(d,c+u))return true;
 if(!dom(c,B.back())||!dom(B[0],c+u))return false;
 for(size_t j=1;j<B.size();j++){int a=B[j-1],b=B[j];if(!dom(c,a)&&!dom(b,c+u)&&!dom(b-a,u+1))return false;}
 return true;
}
vector<V> filas(const V &ls,int p,int S){
 int libres=S;V gr;
 for(int l:ls)if((l>>p&1)&&(l&S)){gr.push_back(l&S);libres^=l&S;}
 while(libres){gr.push_back(libres&-libres);libres^=gr.back();}
 sort(gr.begin(),gr.end());vector<V> ans;
 do{V cuts;int z=0;for(int g:gr){z|=g;cuts.push_back(16*z);}ans.push_back(cuts);}while(next_permutation(gr.begin(),gr.end()));
 return ans;
}
int main(){
 for(int a=0;a<512;a++)for(int b=0;b<512;b++){
  bool ok=true;for(int j=0;j<9;j++)if(pc(a>>j)>pc(b>>j))ok=false;
  ar[a][b]=ok?2*(pc(b)-pc(a)):-100;
 }
 string line;long long nr=0,nok=0,fail=0;
 while(getline(cin,line)){
  istringstream s(line);string no;s>>no;int cnt;s>>cnt;V L(7);for(int &v:L)s>>v;
  array<int,9> d{};for(int i=0;i<9;i++)for(int l:L)d[i]+=(l>>i)&1;
  if(count(d.begin(),d.end(),0)==2)continue;
  assert(d[7]==4&&d[8]==4&&d[6]==1&&cnt==7);nr++;
  auto q=filas(L,6,63),p=filas(L,7,127),t=filas(L,8,255);
  assert(q.size()==720&&p.size()==24&&t.size()==24);
  U falta=~0ULL;
  for(const V &y:p){
   V z;
   for(auto &v:t){
    bool ok=true;for(int j=0;j+1<(int)y.size();j++)if(!cubre(y[j],128,v))ok=false;
    if(ok){z=v;break;}
   }
   if(z.empty())continue;
   for(const V &x:q){
    U listo=0;
    for(U ii=falta;ii;ii&=ii-1){
     int m=__builtin_ctzll(ii);bool ok=true;
     for(int j=0;j+1<(int)x.size();j++)if(!cubre(x[j]+pc((x[j]/16)&m),64,y)){ok=false;break;}
     if(ok)listo|=1ULL<<m;
    }
    if(listo){
     cout<<"cert";for(int l:L)cout<<" "<<l;cout<<" : "<<hex<<listo<<dec;
     for(auto v:{x,y,z}){cout<<" /";for(int m:v)cout<<' '<<m/16;}cout<<"\n";
     nok+=__builtin_popcountll(listo);falta^=listo;
    }
    if(!falta)break;
   }
   if(!falta)break;
  }
  if(falta){for(U ii=falta;ii;ii&=ii-1){int m=__builtin_ctzll(ii);fail++;if(fail<=10){cerr<<"NO "<<m<<":";for(int l:L)cerr<<" "<<l;cerr<<"\n";}}}
 }
 cerr<<"Sistemas "<<nr<<" firmas "<<nok<<" restantes "<<fail<<"\n";
}
