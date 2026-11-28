// Control autónomo de la pila. Enumera las 24 permutaciones completas de cada pared.
// La dominancia por pesos ordenados se prueba emparejando las mayores posiciones.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using Matching=array<int,4>;
struct Case{int a,b,c;};
bool less_all(int small,int big){
 vector<int> a,b;
 for(int i=7;i>=0;i--){if(small&(1<<i))a.push_back(i);if(big&(1<<i))b.push_back(i);}
 if(a.size()>b.size())return false;
 for(unsigned i=0;i<a.size();i++)if(a[i]>b[i])return false;
 return true;
}
int main(){
 array<int,8> perm{0,1,2,3,4,5,6,7};
 set<Matching> unique;
 do{
  Matching e;
  for(int i=0;i<4;i++)e[i]=(1<<perm[2*i])|(1<<perm[2*i+1]);
  sort(e.begin(),e.end());unique.insert(e);
 }while(next_permutation(perm.begin(),perm.end()));
 vector<Matching> ms(unique.begin(),unique.end());assert(ms.size()==105);
 vector<int> legal(ms.size());
 vector<vector<array<int,3>>> orders(ms.size());
 for(int i=0;i<(int)ms.size();i++){
  auto e=ms[i];legal[i]=find(e.begin(),e.end(),192)==e.end();
  do{orders[i].push_back({e[0],e[0]|e[1],e[0]|e[1]|e[2]});}while(next_permutation(e.begin(),e.end()));
 }
 bool le[256][256];
 for(int i=0;i<256;i++)for(int j=0;j<256;j++)le[i][j]=less_all(i,j);
 vector<Case> todo;
 for(int i=0;i<105;i++)for(int j=i;j<105;j++)for(int k=j;k<105;k++)
    if(legal[i]||legal[j]||legal[k])todo.push_back({i,j,k});
 long long n=todo.size();array<int,5> mid{4,3,2,1,0};int tested=0;
 do{
    tested++;array<int,6> prefixes;prefixes[0]=32;
    for(int s=0;s<5;s++)prefixes[s+1]=prefixes[s]|(1<<mid[s]);
    int ok[105][2]={};
    for(int i=0;i<105;i++)for(int g=0;g<2;g++){
     int buffer=1<<(6+g);
     for(auto cuts:orders[i]){
      bool all=true;
      for(auto p:prefixes){
       bool covered=false;for(auto cut:cuts)if(le[p][cut]&&le[cut][p|buffer]){covered=true;break;}
       if(!covered){all=false;break;}
      }
      if(all){ok[i][g]=1;break;}
     }
    }
    auto verifies=[&](Case cc){
      for(auto role:array<array<int,3>,3>{{{cc.a,cc.b,cc.c},{cc.b,cc.c,cc.a},{cc.c,cc.a,cc.b}}}){
       auto [a,b,c]=role;
       if(legal[a]&&((ok[b][0]&&ok[c][1])||(ok[c][0]&&ok[b][1])))return true;
      }
      return false;
    };
    todo.erase(remove_if(todo.begin(),todo.end(),verifies),todo.end());
 }while(!todo.empty()&&prev_permutation(mid.begin(),mid.end()));
 cout<<"Matchings "<<ms.size()<<", ternas "<<n<<", órdenes "<<tested<<", pendientes "<<todo.size()<<endl;
 assert(n==197805&&todo.empty());
}
