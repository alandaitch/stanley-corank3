// Enumera las opciones de tamaño tres en orden por su máscara binaria.
// Mide cada diferencia lineal mediante sus coeficientes mínimos sobre pesos crecientes.
#include <array>
#include <algorithm>
#include <cassert>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
int third[9][9],stamp[512][9],failid,limit=7;
long long visited[8]{},miss[8]{},iso=0,six=0,other=0;
// cons[a][b] es el mínimo de w(b)-w(a), -100 si no está acotado.
int cons[512][512];
int size(int m){return popcount((unsigned)m);}
vector<int> partition_at(int v,int mask){
 vector<int>result;
 while(mask){int a=countr_zero((unsigned)mask),b=third[v][a];int part=1<<a;
  if(b>=0&&(mask>>b&1))part|=1<<b;result.push_back(part);mask^=part;
 }return result;
}
bool step(int current,int prev,int next){
 vector<int>large,eps;
 for(int a:partition_at(next,current)){
  int m=countr_zero((unsigned)a),e=(size(a)==1&&third[next][m]<0);
  if(cons[a][1<<prev]>=e-1)continue;
  large.push_back(a);eps.push_back(e);if(large.size()>2)return false;
 }
 if(large.empty())return true;
 vector<int>slots=partition_at(prev,current^(1<<prev));int adj[2]={};
 for(int i=0;i<(int)large.size();i++)for(int j=0;j<(int)slots.size();j++)
  if(cons[large[i]][slots[j]|(1<<prev)]>=eps[i])adj[i]|=1<<j;
 if(!adj[0])return false;return large.size()==1||(adj[1]&&size(adj[0]|adj[1])>=2);
}
bool trace(int S,int next){
 if(size(S)<2)return true;
 if(stamp[S][next]==failid)return false;
 for(int i=8;i>=0;i--)if((S>>i&1)&&step(S,i,next)&&trace(S^(1<<i),i))return true;
 stamp[S][next]=failid;return false;
}
struct T{int m,p,q,r;};vector<T> pool,used;int deg[9];
void walk(int cursor){
 int count=used.size();visited[count]++;
 // Los sistemas de grado <=2 reciben también una búsqueda efectiva aquí.
 failid++;bool found=false;
 for(int q=8;q>=0&&!found;q--)if(deg[q]<=2)found=trace(511^(1<<q),q);
 if(!found){miss[count]++;if(count==7){
   int empty=std::count(deg,deg+9,0);
   if(empty==2)iso++;
   else if(third[7][8]==6&&deg[6]==1&&deg[7]==4&&deg[8]==4)six++;
   else other++;
 }}
 if(count==limit)return;
 for(int j=cursor;j<(int)pool.size();j++){
  auto [m,p,q,r]=pool[j];if(third[p][q]>=0||third[p][r]>=0||third[q][r]>=0)continue;
  third[p][q]=third[q][p]=r;third[p][r]=third[r][p]=q;third[q][r]=third[r][q]=p;
  deg[p]++;deg[q]++;deg[r]++;used.push_back(pool[j]);walk(j+1);used.pop_back();
  deg[p]--;deg[q]--;deg[r]--;third[p][q]=third[q][p]=third[q][r]=third[r][q]=third[p][r]=third[r][p]=-1;
 }
}
int main(int argc,char**argv){
 if(argc>1)limit=atoi(argv[1]);for(auto&t:third)fill(t,t+9,-1);
 for(int a=0;a<512;a++)for(int b=0;b<512;b++){
  int ta=0,tb=0;bool all=true;
  for(int j=8;j>=0;j--){ta+=(a>>j)&1;tb+=(b>>j)&1;if(ta>tb)all=false;}
  cons[a][b]=all?2*(tb-ta):-100;
 }
 for(int g=0;g<512;g++)if(size(g)==3){
  vector<int> xs;for(int i=0;i<9;i++)if(g>>i&1)xs.push_back(i);pool.push_back({g,xs[0],xs[1],xs[2]});
 }
 walk(0);for(int i=0;i<=limit;i++)cout<<i<<" triples: sistemas "<<visited[i]<<", residuos "<<miss[i]<<'\n';
 cout<<"Dos aislados "<<iso<<", hexágono más pareja mayor "<<six<<", otros "<<other<<endl;
}
