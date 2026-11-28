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
int table[512][512];
bool dom(Term a,Term b,int f=0){return a.F<=b.F&&table[a.m][b.m]+(b.F-a.F)*f>=a.e-b.e;}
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
 for(int a=0;a<512;a++)for(int b=0;b<512;b++){bool ok=true;for(int i=0;i<9;i++)if(pc(a>>i)>pc(b>>i))ok=false;table[a][b]=ok?2*(pc(b)-pc(a)):-100;}
 string line;long long total=0,done=0;int seen=0;
 while(getline(cin,line)){
  istringstream st(line);string s;int n;st>>s>>n;V ls(7);for(int &x:ls)st>>x;
  int d=0;for(int l:ls)d+=(l>>6)&1;if(d!=1||find(ls.begin(),ls.end(),448)==ls.end())continue;
  array<V,7> edges;array<int,7> off{};int K=0;
  for(int x=0;x<7;x++)for(int y=x+1;y<7;y++){
    int a=(1<<x)|(1<<y);if(none_of(ls.begin(),ls.end(),[a](int l){return (a&l)==a;})){
      if(edges[x].empty())edges[x].resize(7,-1);if(edges[y].empty())edges[y].resize(7,-1);
      edges[x][y]=edges[y][x]=K++;off[x]|=1<<y;off[y]|=1<<x;
    }
  }
  assert(K==15);vector<bool>covered(1<<K);int count=0;
  for(int v=6;v>=0&&count<(1<<K);v--)for(int high=7;high<=8&&count<(1<<K);high++){
   int h2=15-high;auto p=rows(ls,high,127,0),t=rows(ls,h2,127|(1<<high),0);vector<int>su(p.size(),-1);
   for(int a=0;a<(int)p.size();a++)for(int b=0;b<(int)t.size();b++)if(step(p[a].l,t[b].l,1<<high,0)){su[a]=b;break;}
   vector<V>multi(128);for(int i=0;i<1<<K;i++)if(!covered[i]){
    int proj=0;for(int j=0;j<7;j++)if((off[v]>>j&1)&&(i>>edges[v][j]&1))proj|=1<<j;multi[proj].push_back(i);
   }
   for(int m=0;m<128;m++)if(!multi[m].empty()){
    int f=pc(m);bool ok=false;auto q=rows(ls,v,127^(1<<v),m);
    for(auto &x:q){for(int a=0;a<(int)p.size();a++)if(su[a]>=0&&step(x.l,p[a].l,1<<v,f)){
     cout<<"cert";for(int z:ls)cout<<" "<<z;cout<<" : "<<v<<" "<<high<<" "<<m;out(x);out(p[a]);out(t[su[a]]);cout<<"\n";
     ok=true;break;
    }if(ok)break;}
    if(ok)for(int j:multi[m]){assert(!covered[j]);covered[j]=true;count++;}
   }
  }total+=(1<<K);done+=count;seen++;
  if(count<(1<<K)&&seen<=5){cerr<<"NO "<<(1<<K)-count;for(int z:ls)cerr<<' '<<z;cerr<<'\n';}
 }
 cerr<<"Sistemas "<<seen<<" firmas "<<total<<" certificados "<<done<<" restantes "<<total-done<<"\n";
}
