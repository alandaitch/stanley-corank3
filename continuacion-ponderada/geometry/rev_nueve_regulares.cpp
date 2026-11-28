#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
#include <zlib.h>
using namespace std;
using Bits=uint64_t;using V=vector<int>;using Struct=array<int,9>;using Marks=array<Bits,8>;
constexpr int full=511;int pairs[9][9],cnt[512];bool ordered[512][512];
vector<pair<int,Bits>> byEdge[36],tris;map<Struct,Marks> found;
long long calls=0,coatings=0,queries=0,patches=0;
void enumerate(Bits remain,Struct s,int a){
 if(!remain){sort(s.begin(),s.end());assert(a==9 && !found.count(s));found[s]={};return;}
 int i=__builtin_ctzll(remain);for(auto [u,e]:byEdge[i])if((e&remain)==e){s[a]=u;enumerate(remain^e,s,a+1);}
}
void build(){
 int k=0;for(int u=0;u<9;u++)for(int v=u+1;v<9;v++)pairs[u][v]=pairs[v][u]=k++;
 for(int a=0;a<512;a++){cnt[a]=__builtin_popcount(a);if(cnt[a]!=3)continue;Bits e=0;
  for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)if((a>>i&1)&&(a>>j&1))e|=Bits(1)<<pairs[i][j];
  tris.push_back({a,e});for(int j=0;j<36;j++)if(e>>j&1)byEdge[j].push_back({a,e});}
 for(int a=0;a<512;a++)for(int b=0;b<512;b++){
  bool ok=true;for(int i=0;i<9;i++)if(cnt[a>>i]>cnt[b>>i])ok=false;ordered[a][b]=ok;}
 set<Bits> leaves;
 // Todo resto es un grafo simple de grado dos. Enumeramos sus ciclos por posición.
 vector<int> perm={0,1,2,3,4,5,6,7,8};
 do{
  for(const V& lengths:vector<V>{{9},{3,6},{4,5},{3,3,3}}){
   int from=0;Bits edges=0;
   for(int n:lengths){for(int j=0;j<n;j++)edges|=Bits(1)<<pairs[perm[from+j]][perm[from+(j+1)%n]];from+=n;}
   leaves.insert(edges);
  }
 }while(next_permutation(perm.begin(),perm.end()));
 for(auto b:leaves)enumerate(((Bits(1)<<36)-1)^b,{},0);
 cout<<"cubiertas exactas: "<<found.size()<<" sistemas y "<<leaves.size()<<" restos de parejas\n"<<flush;
}
bool dom(int a,int b){return ordered[a>>4][b>>4] && 2*(cnt[b>>4]-cnt[a>>4])+(b&15)-(a&15)>=0;}
using Stages=vector<pair<int,V>>;
void parseSteps(string line,Stages &S,int div){
 istringstream in(line);string part;
 while(getline(in,part,'/')){istringstream ss(part);int q,v;if(!(ss>>q))continue;V vs;while(ss>>v)vs.push_back(div?v/div:v);S.push_back({q,vs});}
}
void check(Struct sys,const Marks &allowed,const Stages&st){
 assert(found.count(sys));int need[9];fill(begin(need),end(need),full);
 for(int i=0;i<9;i++)need[i]^=1<<i;
 for(auto l:sys)for(int i=0;i<9;i++)if(l>>i&1)need[i]&=~l;
 V edges;for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)if(need[i]>>j&1)edges.push_back(1<<i|1<<j);
 assert(edges.size()==9 && st.size()==9);calls++;
 int live=0;for(auto [q,ds]:st){int used=0;V groups;for(int l:sys)if((l>>q&1)&&(l&live)){groups.push_back(l&live);used|=l&live;}
  int spare=used^live;while(spare){int one=spare&-spare;groups.push_back(one);spare^=one;}
  V got;int past=0;for(auto c:ds){int m=c;got.push_back(m-past);past=m;}
  sort(got.begin(),got.end());sort(groups.begin(),groups.end());assert(groups==got && !(live>>q&1));live|=1<<q;}
 assert(live==full);
 auto& done=found[sys];
 for(int group=0;group<8;group++){
  Bits fresh=allowed[group]&~done[group];done[group]|=fresh;
  while(fresh){int index=__builtin_ctzll(fresh);fresh&=fresh-1;int mask=group*64+index;coatings++;
  int incident[9]={};for(int i=0;i<9;i++)if(mask>>i&1){int e=edges[i];for(int j=0;j<9;j++)if(e>>j&1)incident[j]|=e^(1<<j);}
  V prev;int old=-1;
  for(auto [q,prefix]:st){V curr;for(int item:prefix){int m=item;int d=16*m+cnt[m&incident[q]];curr.push_back(d);}
   if(old>=0){auto test=[&](int v){queries++;int top=v+(16<<old);
    for(int c:curr)if(dom(v,c)&&dom(c,top))return;
    assert(!curr.empty() && dom(curr.front(),top) && dom(v,curr.back()));
    for(size_t h=1;h<curr.size();++h){
     assert(dom(v,curr[h-1]) || dom(curr[h],top) || dom(curr[h]-curr[h-1],(16<<old)+1));
    }
    ++patches;
   };
   for(int i=0;i+1<(int)prev.size();i++)test(prev[i]);
   int last=prev.empty()?0:prev.back(),fi=curr.empty()?0:curr.back()%16;
   for(int a=max(last%16,int(!last));a<fi;a++)test((last&~15)+a);
   }prev=curr;old=q;
  }
 }}
}
void cert(const string&fn){gzFile file=gzopen(fn.c_str(),"rb");assert(file);char buf[2000];while(gzgets(file,buf,sizeof(buf))){
 string line(buf);size_t k=line.find('/');assert(k!=string::npos);istringstream head(line.substr(0,k));string word;Struct s;Marks allowed;head>>word;for(int &x:s)head>>x;head>>word;assert(word==":");for(auto&b:allowed)head>>hex>>b;assert(head);Stages st;parseSteps(line.substr(k),st,0);check(s,allowed,st);
 }gzclose(file);}
int main(int argc,char**argv){
 assert(argc==2);build();string folder=argv[1];
 if(folder=="-")cert("/dev/stdin");
 else for(string stem:{"nueve_3c3_vector","nueve_c6c3_vector","nueve_c9_vector"}){
  cert(folder+"/"+stem+".cert.gz");cout<<stem<<": "<<coatings<<" decoraciones acumuladas\n"<<flush;
 }
 for(auto const& [m,v]:found)for(auto x:v)assert(x==~Bits(0));
 cout<<"Pilas "<<calls<<"; decoraciones "<<coatings<<"; ventanas "<<queries<<"; ventanas adaptativas "<<patches<<'\n';
}
