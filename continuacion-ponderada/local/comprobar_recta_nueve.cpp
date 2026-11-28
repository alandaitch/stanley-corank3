// Lee el certificado descomprimido. Construye cada partición desde las rectas.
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
using V=vector<int>;
struct Window{int lo,hi;V candidates;};
using Proof=vector<Window>;
bool lessmass[512][512];
int sumray[512][9],counts[2]{},singles=0,totals=0;
long long certified=0,cones=0,stages=0,windows=0;
V geom;set<int> lines;string category;int idx=-1;
vector<Proof> pools;
array<vector<V>,2> expect;
V readvec(string s){
 istringstream in(s);V a;int x;while(in>>x)a.push_back(x);return a;
}
bool le_independent(int a,int b){
 for(int g=0;g<9;g++)if(sumray[a][g]>sumray[b][g])return false;
 return true;
}
bool accepts(const Proof& proof,const array<int,512>& mask,bool partial){
 for(const auto&win:proof){
  bool good=false;for(int v:win.candidates){
   if(partial?(le_independent(win.lo,v)&&le_independent(v,win.hi)):(lessmass[mask[win.lo]][mask[v]]&&lessmass[mask[v]][mask[win.hi]])){good=true;break;}
  }if(!good)return false;
 }return true;
}
bool single=false;
void finish(){
 if(idx<0)return;
 if(single){singles++;return;}
 V p{0,1,2,3,4,5,6,7,8};
 do{
  if(!is_sorted(p.begin(),p.begin()+5))continue;
  array<int,512> table{};
  for(int m=1;m<512;m++)table[m]=table[m&(m-1)]|(1<<p[__builtin_ctz(m)]);
  bool ok=false;for(const auto &proof:pools)if(accepts(proof,table,false)){ok=true;break;}
  assert(ok);cones++;
 }while(next_permutation(p.begin(),p.end()));
 totals++;
}
void newgeom(istringstream& in){
 finish();single=false;pools.clear();in>>category>>idx;
 int kind=category=="uniformes"?0:1;assert(kind==0||category=="no_uniformes");
 assert(idx==counts[kind]++);geom.clear();int n;while(in>>n)geom.push_back(n);
 assert(geom==expect[kind].at(idx));lines=set<int>(geom.begin(),geom.end());
 assert(lines.count(480)&&lines.size()==geom.size());
 for(int i=0;i<9;i++)for(int j=0;j<i;j++){
  int both=(1<<i)|(1<<j);
  int n=count_if(lines.begin(),lines.end(),[&](int a){return (a&both)==both;});
  assert(n<=1);if(!n)lines.insert(both);
 }
}
void check(char typ,string data){
 stringstream in(data);string s;getline(in,s,'/');V start=readvec(s);assert(start.size()==1);
 int used=start[0];assert(__builtin_popcount(used)>=2&&any_of(lines.begin(),lines.end(),[&](int x){return (x&used)==used;}));
 V prior;int previous=-1;Proof proof;
 while(getline(in,s,'/')){
  V row=readvec(s);assert(!row.empty());int p=row.front();row.erase(row.begin());assert(p>=0&&p<9&&!(used>>p&1));
  set<int> parts;for(int l:lines)if((l>>p&1)&&(l&used))parts.insert(l&used);
  assert(parts.size()>=2);V closed=row;closed.push_back(used);int acc=0;
  for(int mask:closed){
   assert(mask>=0&&mask<512&&(acc&mask)==acc&&acc!=mask);
   assert(parts.erase(acc^mask)==1);acc=mask;
  }
  assert(parts.empty());
  if(previous>=0)for(int c:prior)proof.push_back({c,c|(1<<previous),row});
  previous=p;prior=row;used|=1<<p;stages++;
 }
 assert(used==511);windows+=proof.size();certified++;
 if(typ=='S'){array<int,512>a{};assert(accepts(proof,a,true));single=true;}
 else {assert(typ=='T');pools.push_back(proof);}
}
int main(int argc,char**argv){
 assert(argc==3);
 for(int f=0;f<2;f++){ifstream in(argv[f+1]);assert(in);string s;while(getline(in,s))expect[f].push_back(readvec(s));}
 for(int a=0;a<512;a++)for(int g=0;g<9;g++)
  sumray[a][g]=__builtin_popcount((g<5?(2<<g)-1:(1<<g))&a);
 for(int a=0;a<512;a++)for(int b=0;b<512;b++){
  bool ok=true;
  for(int r=1;r<=9;r++){int ray=(1<<r)-1;if(__builtin_popcount(a&ray)>__builtin_popcount(b&ray))ok=false;}
  lessmass[a][b]=ok;
 }
 string s;while(getline(cin,s)){istringstream in(s);char t;in>>t;if(t=='G')newgeom(in);else check(t,s.substr(1));}
 finish();assert(counts[0]==int(expect[0].size())&&counts[1]==int(expect[1].size()));
 cout<<"Geometrías "<<counts[0]<<" + "<<counts[1]<<" = "<<counts[0]+counts[1]<<"\n";
 cout<<"Pila individual en todo el cono exterior "<<singles<<"\n";
 cout<<"Inventarios por orden total "<<totals<<"; conos verificados "<<cones<<"\n";
 cout<<"Pilas válidas "<<certified<<"; contracciones "<<stages<<"; ventanas "<<windows<<"\n";
}
