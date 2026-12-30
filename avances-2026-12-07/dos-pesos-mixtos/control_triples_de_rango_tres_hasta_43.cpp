// C++17. Franjas de ancho seis y parejas en los cortes. Sin NDEBUG.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <fstream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;

namespace franjas {
constexpr int p=6, MM=729, N=110;
using Forma=array<int,p+1>;
struct Arco {short d,j,a;};
struct I {short lo,hi;};
constexpr I VAC={2000,-1};

// Si los intervalos son disjuntos con hueco se conserva el de menor inicio.
// La expresión también funciona al recibir uno o dos intervalos vacíos.
inline void unir(I &x,I y){
 short t=max(x.hi,y.hi);
 x.hi=x.lo<y.lo ? (x.hi+1<y.lo ? x.hi:t) : (y.hi+1<x.lo ? y.hi:t);
 x.lo=min(x.lo,y.lo);
}
struct Estado {int tope; I a[N];};
Estado mem[46][MM];
map<Forma,vector<I>> tablas;
Forma ultima[46];
vector<Arco> desde[p+1][p+1][2][MM];
int lim[8]={1};

void inicio(){
 for(int i=1;i<=p;i++)lim[i]=3*lim[i-1];
 // Fila de arriba de ancho v y código j. Fila nueva de ancho w y código i.
 // g indica si la celda de la derecha tiene sucesora en otra franja.
 for(int w=1;w<=p;w++)for(int v=0;v<=w;v++){
  for(int g=0;g<2;g++)for(int i=0;i<lim[w];i++)for(int j=0;j<lim[v];j++){
   int D=0,J=0;
   bool ok=true;
   for(int s=0;s<w;s++){
    int x=i/lim[s]%3,z=s+1==w?2:i/lim[s+1]%3,y=s>=v?2:j/lim[s]%3;
    if(!x)continue;
    if((x==2&&s==w-1&&g)||x!=1+min(z,y)){ok=false;break;}
    D+=x==2;J+=x==1;
   }
   if(ok)desde[w][v][g][j].push_back({(short)D,(short)J,(short)i});
  }
 }
 mem[0][0].tope=0;mem[0][0].a[0]={0,0};
}

// Para cada altura n, mem[n] guarda la última forma procesada de esa
// altura con su última fila. Las tablas sin esa fila se conservan todas.
void completar(Forma h){
 int n=h[0];
 if(!n||ultima[n]==h)return;
 Forma u=h;for(int &a:u)if(a)a--;
 completar(u);
 ultima[n]=h;
 int w=0,v=0;
 for(int i=0;i<p;i++){w+=h[i]>0;v+=h[i]>1;}
 for(int i=0;i<lim[w];i++)mem[n][i].tope=-1;
 for(int j=0;j<lim[v];j++){
  Estado &b=mem[n-1][j];
  if(b.tope<0)continue;
  for(Arco x:desde[w][v][h[p]>0][j]){
   Estado &a=mem[n][x.a];int t=b.tope+x.d;
   assert(t<N);
   while(a.tope<t)a.a[++a.tope]=VAC;
   for(int i=0;i<=b.tope;i++)if(b.a[i].hi>=0){
    I c={(short)(b.a[i].lo+x.j),(short)(b.a[i].hi+x.j)};
    unir(a.a[i+x.d],c);
   }
  }
 }
 vector<I> z(N,VAC);
 for(int i=0;i<lim[w];i++){
  Estado &a=mem[n][i];
  for(int k=0;k<=a.tope;k++)unir(z[k],a.a[k]);
 }
 assert(z[0].lo==0);
 while(z.back().hi<0)z.pop_back();
 tablas[h]=z;
}

I sol[1000],alt[1000];
int combinar(int W,const int hh[],int primero=p){
 int r=0;
 sol[0]={0,0};
 for(int j=0;j<W && hh[j];){
  int w=j?p:primero;
  Forma h{};
  for(int i=0;i<w;i++)h[i]=hh[j+i];
  h[p]=hh[j+w];
  auto it=tablas.find(h);
  if(it==tablas.end()){completar(h);it=tablas.find(h);}
  assert(it!=tablas.end());
  auto &v=it->second;int s=int(v.size())-1;
  assert(r+s<1000);
  fill(alt,alt+r+s+1,VAC);
  for(int a=0;a<=r;a++)if(sol[a].hi>=0)for(int b=0;b<=s;b++){
   I c={(short)(sol[a].lo+v[b].lo),(short)(sol[a].hi+v[b].hi)};
   unir(alt[a+b],v[b].hi>=0?c:VAC);
  }
  r+=s;copy(alt,alt+r+1,sol);
  j+=w;
 }
 return r;
}
}

int W,hh[55];
vector<int> c;
int q2(int i){return i*(i-1)/2;}

// Cotas previas por W, B, l y tamaños de los grupos de pesos.
struct A {int u,b,t,m,tau,N,Q,G,X;};
vector<A> aux[48][48];
void preparar(){
 for(int B=2;B<=W-8;B++)for(int l=0;l<=W-B-4;l++){
  auto &v=aux[B][l];v.clear();
  for(int t=3;t<=15;t++)for(int b=0;b<=15;b++){
   int u=W+4-2*b-3*t,M=u+b+t;
   if(u+t<9||u+b<3||M<11||b+t>u+2-l)continue;
   for(int m=2;m<t&&3*m<=B+4;m++){
    int mn=max((m-1)*(t-m),((t-1)*(t-m)+m-1)/m);
    int mx=min(q2(t-1)-q2(m-1),(u+t-b-m-l)/2);
    if(mn>mx)continue;
    int N=(t-m)*u+m*(2*mn-t+2)-t-mn;
    int Q=t*(M-2)-m*(m-2)-l,G=100000,X=u*W+5*t*b+12*q2(t);
    int amax=min(u,u+t-b-m-l-2*mn+4);
    for(int h=0;h<=m;h++)for(int j=0;j<=b;j++){
     int i=B+4-2*j-3*h,s=M-i-j-h;
     if(i<0||i>amax||s<6||i+j>=u+b)continue;
     if(2*mn+(h?max(0,i-1):B)+b+m+l>u+t)continue;
     int a=u-i,k=W-B,L=i+j+h;
     G=min(G,max({u*((W+2)/(B+3)),i*s-q2(s)+a*(L-1),(i-1)*k/3+a*(L-1)}));
    }
    if(G==100000)continue;
    v.push_back({u,b,t,m,mx,N,Q,G,X});
   }
  }
 }
}

// Rectángulos de cotas sobre D,J,F,2D-J y D-J.
struct Filtro {
 int N=1000,ta=-1,fix=900,hy=0,f=10000,Q=0;
 void agrega(A a,int l,int H,int o){
  int u=a.u,t=a.t,m=a.m;
  int tc=min(a.tau,(W-l-c[0]-c[1])/2);
  if(tc*m<(t-1)*(t-m)||tc<(m-1)*(t-m))return;
  int q=0;
  for(int z:c)q+=q2(min(m,(z+4)/3));
  if(q<q2(t))return;
  ta=max(ta,tc);
  f=min(f,max(a.G,(a.X-W*(W+1)+2*H-3*(W-l)+2)/3));
  fix=min(fix,(2*H-o+l-(u+t)*(u+t-2)+3)/4);
  hy=max(hy,(2*H-o+l-u-t)/4);
  N=min(N,max(1,a.N));
  Q=max(Q,a.Q);
 }
 bool sirve(int D,int J,int H)const{
  return D>=N&&J>=D-ta&&J>=fix&&J<=hy&&2*H-2*D-3*J>=f&&2*D-J<=Q;
 }
};
namespace pares43{
struct Registro{int D,J;};
using Saldo=array<int,7>;
int dlt,cl,sufTT[51],sufTV[51],M;
vector<Registro> faltan;
set<vector<int>> muestra;
long long hojas,ramas;
// Parejas 11,22,12,13,23,33 y cota para 2D-J.
void alta(int r,int cod,Saldo s,A a,int im,int bm,int tm,int sm,int m){
 if(s[4]>sufTV[r]||s[5]>sufTT[r])return;
 ramas++;
 if(r==cl){
   if(m!=a.m)return;
   hojas++;
   auto [X,Y,Z,G,V,T,y]=s;
   assert(!V&&!T);
   for(auto [D,J]:faltan){
    int e=D-(cl-dlt-1+Y+G);
    for(int p=0;p<=min({e,X,Z/2});p++){
     int r=y-2*D+J-Z+2*p,l=e-p;
     if(r<0||p+3*r+6*l>X)continue;
     vector<int> h={W+1};
     for(int j=0;j<W;j++){
       int z=q2(j+2);
       for(int C:c)z-=q2(max(0,j-W+C+2));
       h.push_back(z);
     }
     int H=h.back();
     h.push_back(H-D);h.push_back(H-D-J);
     muestra.insert(h);
     break;
    }
   }
   return;
 }
 int C=c[r],u=a.u,b=a.b,t=a.t;
 for(int H=0;H<=tm&&3*H<=C+4;H++)for(int j=0;j<=bm&&2*j+3*H<=C+4;j++){
   int i=C+4-2*j-3*H,n=i+j+H,id=H*50+j;
   if(id<cod||n<2||n>sm||i>im||i+j>=u+b||q2(H)>s[5]||j*H>s[4])continue;
   Saldo k={s[0]-q2(i),s[1]-q2(j),s[2]-i*j,s[3]-i*H,s[4]-j*H,s[5]-q2(H),s[6]-H*(n-2)};
   if(min({k[0],k[1],k[2],k[3]})<0)continue;
   int C2=r+1<cl?c[r+1]:-1;
   if(max(m,H)<a.m&&3*a.m>C2+4)continue;
   alta(r+1,C==C2?id:0,k,a,min(im,u+1-i),min(bm,b+1-j),min(tm,t+1-H),min(sm,M+1-n),max(m,H));
 }
}
void filtrar(int l,int o,int H){
 if(faltan.empty())return;
 dlt=l;cl=c.size();
 for(A a:aux[c[0]][l]){
   Filtro z;z.agrega(a,l,H,o);
   bool hay=false;
   for(auto [D,J]:faltan){
    if(z.sirve(D,J,H)){hay=true;break;}
   }
   if(!hay)continue;
   int u=a.u,b=a.b,t=a.t;
   M=u+b+t;sufTT[cl]=sufTV[cl]=0;
   for(int i=cl-1;i>=0;i--){
    int f=min(a.m,(c[i]+4)/3),v=0;
    for(int p=1;p<=f;p++)v=max(v,p*min(b,(c[i]+4-3*p)/2));
    sufTT[i]=sufTT[i+1]+q2(f);sufTV[i]=sufTV[i+1]+v;
   }
   alta(0,0,{q2(u),q2(b),u*b,u*t,b*t,q2(t),t*(M-2)-l},a,u,b,a.m,M-6,0);
 }
}
}

long long listas,pares,abiertos;
void perfil(int l,int H,int o){
 if(c.size()<3||c[2]<2)return;
 int B=c[0];
 Filtro a;
 static vector<Filtro> filtros;
 filtros.clear();
 for(auto z:aux[B][l]){
  a.agrega(z,l,H,o);
  Filtro b;b.agrega(z,l,H,o);
  if(b.ta>=1)filtros.push_back(b);
 }
 if(a.ta<0)return;
 listas++;
 int x=0;
 for(int z:c){int y=W-x-z;for(int j=0;j<z;j++)hh[x++]=y;}
 for(;x<W;x++)hh[x]=W-x;
 fill(hh+W,hh+55,0);
 int m=franjas::combinar(W,hh);
 pares43::faltan.clear();
 for(int D=a.N;D<=(2*H+3*a.ta-a.f)/5;D++){
  int lo=max({D-a.ta,2*D-a.Q,a.fix,0});
  int hi=min((2*H-2*D-a.f)/3,a.hy);
  if(lo>hi)continue;
  pares+=hi-lo+1;
  auto r=D<=m?franjas::sol[D]:franjas::VAC;
  for(int J=lo;J<=hi;J++){
   if(J>=r.lo&&J<=r.hi){J=r.hi;continue;}
   for(const auto &b:filtros)if(b.sirve(D,J,H)){
    pares43::faltan.push_back({D,J});
    abiertos++;break;
   }
  }
 }
 pares43::filtrar(l,o,H);
}
void rec(int l,int top,int H,int o){
 perfil(l,H,o);
 for(int j=1;j<=min(top,l);j++){
  c.push_back(j);rec(l-j,j,H-q2(j+1),o+j%2);c.pop_back();
 }
}

// Se recuperan los cortes del vector por segundas diferencias.
bool otras_franjas(const vector<int> &h,int it){
 W=h[0]-1;
 int D=h[W]-h[W+1],J=h[W+1]-h[W+2];
 fill(hh,hh+55,0);
 vector<int> ls;
 int l=W;
 for(int j=1;j<W;j++){
  int a=h[j+1]-h[j],b=h[j]-(j==1?0:h[j-1]);
  int tot=1-a+b,C=W-j;
  assert(tot>=int(ls.size()));
  while(int(ls.size())<tot){ls.push_back(C);l-=C;}
 }
 assert(l>=0);
 ls.insert(ls.end(),l,0);
 if(it>=14)for(int j=0;j<int(ls.size());j++)
  swap(ls[j],ls[(13*it+j*29+it*j)%ls.size()]);
 if(it%2==0)reverse(ls.begin(),ls.end());
 rotate(ls.begin(),ls.begin()+(it/2)%ls.size(),ls.end());
 int x=0;
 for(int a:ls){
  if(!a){hh[x]=W-x;x++;continue;}
  int y=W-x-a;for(int j=0;j<a;j++)hh[x++]=y;
 }
 assert(x==W);
 for(int prim=6;prim>=1;prim--){
  int m=franjas::combinar(W,hh,prim);
  if(D<=m&&franjas::sol[D].lo<=J&&franjas::sol[D].hi>=J)return true;
 }
 return false;
}

void tabla_final(){
 ifstream f("maximales_triples_de_rango_tres_hasta_43.txt");
 assert(f);
 int casos=0,coef=0;
 string linea;
 while(getline(f,linea)){
  auto k=linea.find('|');assert(k!=string::npos);
  istringstream a(linea.substr(0,k)),b(linea.substr(k+1));
  int i,j;
  vector<int> v;
  while(a>>i)v.push_back(i);
  assert(a.eof());
  int r=int(v.size())-1;
  v.insert(v.begin(),r);
  assert(pares43::muestra.erase(v)==1);
  set<array<int,3>> div;
  while(b>>i){
   char coma;b>>coma>>j;
   assert(b&&coma==','&&min({i,j,r-i-j})>=0);
   for(int x=0;x<=i;x++)for(int y=0;y<=j;y++)for(int z=0;z<=r-i-j;z++)
    div.insert({x,y,z});
  }
  assert(b.eof());
  vector<int> h(r+2);h[0]=r;
  for(auto d:div)h[1+d[0]+d[1]+d[2]]++;
  assert(h==v);
  casos++;coef+=r+1;
 }
 assert(pares43::muestra.empty());
 printf("Tabla completa. %d vectores, %d coeficientes.\n",casos,coef);
}

int main(){
 franjas::inicio();
 puts("W listas pares_envolvente pares_pendientes vectores_acumulados");
 long long L=0,P=0,A=0;
 for(W=13;W<=43;W++){
  listas=pares=abiertos=0;
  preparar();rec(W,W-8,q2(W+1),0);
  printf("%d %lld %lld %lld %zu\n",W,listas,pares,abiertos,pares43::muestra.size());
  L+=listas;P+=pares;A+=abiertos;
  fflush(stdout);
 }
 printf("Totales %lld %lld %lld\n",L,P,A);
 printf("Nodos %lld, hojas %lld.\n",pares43::ramas,pares43::hojas);
 printf("Restantes por ronda");
 for(int it=0;it<30;it++){
  auto &s=pares43::muestra;
  for(auto k=s.begin();k!=s.end();){
   if(otras_franjas(*k,it))k=s.erase(k);
   else ++k;
  }
  printf(" %zu",s.size());
 }
 puts("");
 tabla_final();
}
