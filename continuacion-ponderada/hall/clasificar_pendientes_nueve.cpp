// Identifica exhaustivamente las órbitas de las etiquetas que fallaron al criterio general.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <vector>
using namespace std;
#ifndef TRIPLES
#define TRIPLES 8
#endif
using System=array<int,TRIPLES>;
int main(int argc,char**argv){
 assert(argc==2);ifstream inventory(argv[1]);assert(inventory);auto&res=cin;
 string s;set<System> misses;while(getline(res,s)){
  istringstream st(s);string no;int n;st>>no>>n;assert(no=="NO"&&n==TRIPLES);System S;
  for(int &m:S)st>>m;sort(S.begin(),S.end());assert(misses.insert(S).second);
 }
 long long total=0;int type=-1;while(getline(inventory,s)){type++;
  istringstream st(s);vector<int> v;int m;while(st>>m)v.push_back(m);if(v.size()!=TRIPLES)continue;
  array<int,9> perm;iota(perm.begin(),perm.end(),0);set<System> orb;
  do{
   System sys;
   for(int i=0;i<TRIPLES;i++){int a=v[i],z=0;while(a){int x=__builtin_ctz((unsigned)a);a&=a-1;z|=1<<perm[x];}sys[i]=z;}
   sort(sys.begin(),sys.end());orb.insert(sys);
  }while(next_permutation(perm.begin(),perm.end()));
  int count=0;for(auto E:orb)count+=misses.erase(E);if(count)cout<<"Tipo "<<type<<" órbita "<<orb.size()<<" pendientes "<<count<<'\n';
  total+=orb.size();
 }
 cout<<"Sistemas en órbitas "<<total<<", pendientes sin clasificar "<<misses.size()<<'\n';assert(misses.empty());
}
