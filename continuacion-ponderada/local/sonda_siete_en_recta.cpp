#include <algorithm>
#include <array>
#include <cassert>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <unordered_map>
#include <vector>
using namespace std;
constexpr int n=7, np=5040, chunks=(np+63)/64;
using V=vector<int>;int count(int m){return popcount((unsigned)m);}
int idx(int m){return countr_zero((unsigned)m);}
struct Move{int add,del;};
struct Part{int lines,points,type;array<uint64_t,chunks> valid{};vector<Move>move;};
vector<Part>parts;V lines,blocks;unordered_map<int,int>ids;
array<array<int,7>,np>orders;map<int,int>type_id;vector<char>accept;
long long profiles,simple,used,fail;vector<int> bad;map<V,int> status;
int typecode(V z){
 sort(z.rbegin(),z.rend());int id=0;for(int v:z)id=id*8+v;
 return id;
}
void getparts(int stage,int selected,int points,V &sizes){
 if(stage<(int)lines.size()){
  getparts(stage+1,selected,points,sizes);
  if(!(points&lines[stage])){sizes.push_back(count(lines[stage]));getparts(stage+1,selected|1<<stage,points|lines[stage],sizes);sizes.pop_back();}
  return;
 }
 if(!selected)return;
 V all=sizes;for(int i=count(points);i<n;i++)all.push_back(1);
 int t=typecode(all);ids[selected]=parts.size();Part p{selected,points,type_id.at(t)};p.move.resize(np);
 for(int ord=0;ord<np;ord++){
  int after=127,prev=0,ok=1,add=0,del=0;
  for(int i=0;i<n;i++){
   int q=orders[ord][i],v=0;after^=1<<q;
   for(int m=selected;m;m&=m-1){int line=lines[idx(m)];if((line>>q)&1){v=count(after&line);break;}}
   if(i>0){int diff=prev-v;if(abs(diff)>1){ok=0;break;}if(diff>0)add|=1<<(i-1);if(diff<0)del|=1<<(i-1);}
   prev=v;
  }
  if(ok){p.valid[ord/64]|=1ULL<<(ord%64);p.move[ord]={add,del};}
 }
 parts.push_back(move(p));
}
bool order(int ord,int taken,int level,vector<char>&dead){
 if(!taken)return true;
 if(dead[taken])return false;
 for(int b=taken;b;b&=b-1){
  int j=idx(b);auto [add,del]=parts[ids[blocks[j]]].move[ord];
  if((level&add)||(level&del)!=del)continue;
  if(order(ord,taken^(1<<j),(level|add)^del,dead))return true;
 }
 dead[taken]=1;return false;
}
bool common(){
 array<uint64_t,chunks> candidates;candidates.fill(~0ULL);
 for(int z:blocks)for(int j=0;j<chunks;j++)candidates[j]&=parts[ids[z]].valid[j];
 for(int j=0;j<chunks;j++)for(unsigned long long bits=candidates[j];bits;bits&=bits-1){
  vector<char> dead(1<<blocks.size(),0);int ord=64*j+countr_zero(bits);
  if(order(ord,(1<<blocks.size())-1,0,dead))return true;
 }
 return false;
}
void enumerate(int j){
 if(j==(int)lines.size()){
  profiles++;int mask=1; // Se añaden centros y anclas sin secante mediante el tipo individual.
  for(int v:blocks)mask|=1<<parts[ids[v]].type;
  V sig;for(int v:blocks)sig.push_back(parts[ids[v]].type);sort(sig.begin(),sig.end());
  if(accept[mask]){simple++;status[sig]|=1;return;}
  used++;if(!common()){fail++;status[sig]|=4;}else status[sig]|=2;
  return;
 }
 for(int k=0;k<(int)blocks.size();k++){
  int x=blocks[k];
  if(parts[ids[x]].points&lines[j])continue;
  blocks[k]=x|(1<<j);enumerate(j+1);blocks[k]=x;
 }
 blocks.push_back(1<<j);enumerate(j+1);blocks.pop_back();
}
int main(int argc,char**argv){
 int ntypes;cin>>ntypes;for(int i=0;i<ntypes;i++){int x;cin>>x;type_id[x]=i;}
 int typ;while(cin>>typ){
  if(argc>1&&typ!=atoi(argv[1])){int n;cin>>n;while(n--){int a;cin>>a;}continue;}
  lines={15};
  if(typ==0)lines.push_back(112);else{
   lines.push_back(49);if(typ>=2)lines.push_back(82);if(typ==3)lines.push_back(100);
  }
  for(int i=0;i<7;i++)for(int j=0;j<i;j++){
   int pair=(1<<i)|(1<<j);bool found=false;for(int l:lines)if((l&pair)==pair)found=true;
   if(!found)lines.push_back(pair);
  }
  accept.assign(1<<ntypes,0);int n;cin>>n;while(n--){int x;cin>>x;accept[x]=1;}
  array<int,7> o;iota(o.begin(),o.end(),0);int p=0;do{orders[p++]=o;}while(next_permutation(o.begin(),o.end()));
  assert(p==np);parts.clear();ids.clear();V sizes;getparts(0,0,0,sizes);
  profiles=simple=used=fail=0;status.clear();enumerate(0);
  int f=0;for(auto &[vec,j]:status)if(j==4){f++;cout<<"Inventario sin testigo";for(int v:vec)cout<<" "<<v;cout<<endl;}
  cout<<"Firmas por tamaños "<<status.size()<<" sin alternativa "<<f<<endl;
  cout<<"Tipo "<<typ<<" particiones "<<profiles<<" dos listas "<<simple<<" a prefijos "<<used<<" fallan ambas "<<fail<<endl;
 }
}
