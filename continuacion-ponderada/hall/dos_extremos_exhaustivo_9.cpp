// Un certificado por la comparación simbólica de las dos mayores masas.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <unordered_set>
#include <vector>
using namespace std;
using V=vector<int>;
const int N=9,ALL=511;
int pc(int x){return __builtin_popcount((unsigned)x);}
int bitnum(int x){return __builtin_ctz((unsigned)x);}
array<int8_t,512*512> maxextra;
int inc[9][9],deg[9]; // Incidencia pura, sin puntos de fondo.
int pasos[512][9],epoca[512][9],turno=0;
bool menores(int a,int e,int b,int f){return maxextra[a*512+b]>=e-f;}
int grupos(int S,int q,int * out){
 int n=0;
 while(S){
  int v=bitnum(S),gr=(1<<v)|inc[q][v];
  gr&=S;out[n++]=gr;S^=gr;
 }
 return n;
}
bool paso(int S,int p,int q){
 int newg[9],needs[2],plus[2];int ng=grupos(S,q,newg),u=1<<p,n=0;
 for(int v=0;v<ng;v++){
  int G=newg[v];int extra=(pc(G)==1&&!inc[q][bitnum(G)]);
  if(menores(G,extra,u,1))continue;
  if(n==2)return false;
  needs[n]=G;plus[n++]=extra;
 }
 if(!n)return true;
 int before[9];int nb=grupos(S^u,p,before);
 int choix[2]={0,0};
 for(int j=0;j<n;j++){
   for(int i=0;i<nb;i++)if(menores(needs[j],plus[j],before[i]|u,0))choix[j]|=1<<i;
   if(!choix[j])return false;
 }
 return n==1||pc(choix[0]|choix[1])>=2;
}
bool dp(int S,int q){
 if(pc(S)<=1)return true;
 if(epoca[S][q]==turno)return pasos[S][q]>=0;
 epoca[S][q]=turno;pasos[S][q]=-1;
 for(int p=8;p>=0;p--)if(S>>p&1){
  if(paso(S,p,q)&&dp(S^(1<<p),p)){pasos[S][q]=p;return true;}
 }
 return false;
}
bool test(){
 turno++;
 for(int q=0;q<N;q++)if(deg[q]<=2&&dp(ALL^(1<<q),q))return true;
 return false;
}
struct Bloque {int m,x,y,z;uint64_t pares;};
vector<Bloque> tri;V actual;
long long cuantos[13]{},fallos[13]{},directos[13]{},problemas;
int lim,mostrar=-1;
void crecer(int k,uint64_t usados){
 int h=actual.size();
 cuantos[h]++;
 if(*max_element(begin(deg),end(deg))<=2)directos[h]++;
 else if(!test()){
  fallos[h]++;
  problemas++;
  if((mostrar<0&&problemas<=100000)||h==mostrar){
   cout<<"NO "<<h;for(int i:actual)cout<<" "<<tri[i].m;cout<<"\n";
  }
 }
 if(h==lim)return;
 for(int j=k;j<(int)tri.size();j++){
  auto &B=tri[j];if(usados&B.pares)continue;
  int x=B.x,y=B.y,z=B.z;
  inc[x][y]=inc[y][x]=1<<z;inc[x][z]=inc[z][x]=1<<y;inc[y][z]=inc[z][y]=1<<x;
  deg[x]++;deg[y]++;deg[z]++;actual.push_back(j);
  crecer(j+1,usados|B.pares);
  actual.pop_back();deg[x]--;deg[y]--;deg[z]--;
  inc[x][y]=inc[y][x]=inc[x][z]=inc[z][x]=inc[y][z]=inc[z][y]=0;
 }
}
int main(int argc,char**argv){
 lim=argc>1?atoi(argv[1]):6;mostrar=argc>2?atoi(argv[2]):-1;
 for(int a=0;a<=511;a++)for(int b=0;b<=511;b++){
  bool ok=true;for(int j=0;j<9;j++)if(pc(a>>j)>pc(b>>j))ok=false;
  maxextra[a*512+b]=ok?2*(pc(b)-pc(a)):-100;
 }
 int e[9][9]{},id=0;for(int x=0;x<9;x++)for(int y=x+1;y<9;y++)e[x][y]=id++;
 for(int x=0;x<9;x++)for(int y=x+1;y<9;y++)for(int z=y+1;z<9;z++){
  uint64_t p=(1ULL<<e[x][y])|(1ULL<<e[x][z])|(1ULL<<e[y][z]);
  tri.push_back({(1<<x)|(1<<y)|(1<<z),x,y,z,p});
 }
 crecer(0,0);
 for(int i=0;i<=lim;i++)cerr<<"triples "<<i<<" sistemas "<<cuantos[i]<<" directos por grado "<<directos[i]<<" sin pico doble "<<fallos[i]<<"\n";
}
