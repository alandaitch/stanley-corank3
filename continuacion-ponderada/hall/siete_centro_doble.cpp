// Un bloque unitario central; ambos lados pueden cambiar de longitud entre filas.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;using V=vector<int>;using U=uint64_t;
int pc(int a){return __builtin_popcount((unsigned)a);}
struct Term{int m,F,e;};
bool dom(Term a,Term b,int f=0){
 if(a.F>b.F||2*(pc(b.m)-pc(a.m))+(b.F-a.F)*f<a.e-b.e)return false;
 for(int i=0;i<9;i++)if(pc(a.m>>i)>pc(b.m>>i))return false;
 return true;
}
struct G{Term a,b;};
using Line=vector<G>;
Line material(const V& order,int dirty,int split,int mask){
 Line L;int S=0,n=0;int d=pc(dirty&mask);
 for(int i=0;i<(int)order.size();i++){
  int a=S,e=n;S|=order[i];n=pc(S&dirty);
  int f=i>=split;if(f){e-=d;}
  L.push_back({{a,f,e},{S,f,n-(f?d:0)}});
 }
 return L;
}
bool step(const Line& old,const Line& after,int u,int F){
 for(const auto &G:after){Term len{G.b.m^G.a.m,0,G.b.e-G.a.e};
  if(dom(len,{u,0,1},F))continue;
  bool ok=false;
  for(auto &o:old){
   Term cap=o.b;cap.m|=u;
   if(dom(o.a,G.a,F)&&dom(G.b,cap,F)){ok=true;break;}
  }
  if(!ok)return false;
 }return true;
}
vector<V> orders(const V &ls,int p,int S){int libres=S;V gr;
 for(int l:ls)if((l>>p&1)&&(l&S)){gr.push_back(l&S);libres^=l&S;}
 while(libres){gr.push_back(libres&-libres);libres^=gr.back();}
 sort(gr.begin(),gr.end());vector<V> ans;
 do{ans.push_back(gr);}while(next_permutation(gr.begin(),gr.end()));return ans;
}
struct Order{V gs;int split;Line l;};
vector<Order> rows(const V&ls,int q,int S,int m){vector<Order>r;for(auto z:orders(ls,q,S))for(int i=0;i<=int(z.size());i++)r.push_back({z,i,material(z,m,i,S)});return r;}
void out(const Order&o){cout<<" / "<<o.split;for(int v:o.gs)cout<<" "<<v;}
int main(){
 string line;int total=0,done=0;while(getline(cin,line)){
  istringstream st(line);string s;int n;st>>s>>n;V ls(7);for(int &x:ls)st>>x;
  int d=0;for(int l:ls)d+=(l>>6)&1;if(d!=1||find(ls.begin(),ls.end(),448)==ls.end())continue;
  auto p=rows(ls,7,127,0),t=rows(ls,8,255,0);vector<int>su(p.size(),-1);
  for(int a=0;a<(int)p.size();a++)for(int b=0;b<(int)t.size();b++)if(step(p[a].l,t[b].l,128,0)){su[a]=b;break;}
  for(int m=0;m<64;m++){
   total++;int f=pc(m);bool ok=false;auto q=rows(ls,6,63,m);
   for(auto &x:q){for(int a=0;a<(int)p.size();a++)if(su[a]>=0&&step(x.l,p[a].l,64,f)){
    cout<<"cert";for(int z:ls)cout<<" "<<z;cout<<" : "<<m;out(x);out(p[a]);out(t[su[a]]);cout<<"\n";
    ok=true;break;
   }if(ok)break;}
   if(ok)done++;else if(total-done<=5){cerr<<"NO "<<m;for(int v:ls)cerr<<' '<<v;cerr<<'\n';}
  }
 }cerr<<"Total "<<total<<" certificados "<<done<<" restantes "<<total-done<<"\n";
}
