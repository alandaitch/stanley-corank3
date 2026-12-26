// control_caso_a.cpp
// Control de CASO_CRUZADO_CASO_A.md: el caso A del caso cruzado.
// 24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch.
// Ningun humano reviso este programa. No hay prueba general.
//
// Es determinista: las cuentas no dependen de la corrida. Los tiempos si.
// Compilar: c++ -O2 -std=c++17 -o control_caso_a control_caso_a.cpp
// Usar: ./control_caso_a [cmax]. cmax va de 8 a 12. Por omision vale 12.
//
//   Parte 1. Recorre el caso A con c de 8 a cmax. Baja los pares bajables con el Lema A3.
//            Decide los demas con (F6) y con la busqueda completa.
//   Parte 2. Prueba el Lema A3 por computo, con c de 9 a min(cmax,11).
//   Parte 3. Compara el metodo de un paso con el motor, con c de 8 a min(cmax,11).
//
// Notacion: m=c-3, n=c-2, g=c-1. W0 es W_{c-2}. V es W_{c-3}.
// Una ventana q=(p,w,x,y) da W_{c-1}={p,n} y W_c={x,n}{y,g}{p,w}, con p>x y p>y.
// El motor de cadenas es copia del de control_caso_cruzado.cpp.
// Cada cadena hallada se verifica con la definicion literal de transicion.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <functional>
#include <map>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32;

static double ahora(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}

// Orden de Gale. gale(x,y) dice x<=y: sobre cada umbral, x tiene a lo sumo tantas letras como y.
struct Cnt{u64 a,b;};
static vector<Cnt> CN;
static void initCnt(int bits){CN.resize(1u<<bits);for(u32 m=0;m<(1u<<bits);m++){u64 w[2]={0,0};int k=0;for(int t=15;t>=0;t--){if(m>>t&1)k++;w[t/8]|=(u64)k<<(8*(t%8));}CN[m]={w[0],w[1]};}}
static const u64 HI=0x8080808080808080ull;
static inline bool gale(u32 x,u32 y){const Cnt&X=CN[x],&Y=CN[y];return (((Y.a|HI)-X.a)&((Y.b|HI)-X.b)&HI)==HI;}

// Palabra: n letras y un emparejamiento m (m[i]<0: suelta).
struct Pal{int n; signed char m[16];Pal(){n=0;memset(m,-1,16);} void par(int a,int b){m[a]=b;m[b]=a;}
 string s()const{string r;char t[16];for(int i=0;i<n;i++)if(m[i]>i){snprintf(t,16,"{%d,%d}",i,m[i]);r+=t;}return r.empty()?"-":r;}
 int k()const{int r=0;for(int i=0;i<n;i++)r+=m[i]>i;return r;}};
// Disposicion: lista de bloques. Cada bloque es una mascara de una o dos letras.
typedef vector<u32> Disp;
static string ds(const Disp&D){string r;char t[16];for(u32 b:D){if(!r.empty())r+=" ";int x=__builtin_ctz(b);int y=31-__builtin_clz(b);if(x==y)snprintf(t,16,"%d",x);else snprintf(t,16,"[%d %d]",x,y);r+=t;}return r;}

// Tabla de estados visitados del motor.
struct Vis{vector<u64> t;vector<u32> e;u32 ep=0;u64 mask;size_t cnt=0;Vis(int b=20){t.resize(1u<<b);e.assign(1u<<b,0);mask=(1u<<b)-1;}
 void clear(){ep++;cnt=0;} bool add(u64 k){u64 h=(k*0x9E3779B97F4A7C15ull)>>30&mask;while(e[h]==ep){if(t[h]==k)return false;h=(h+1)&mask;}e[h]=ep;t[h]=k;if(++cnt>mask*3/4){puts("tabla llena");exit(1);}return true;}};

// Motor: busca B y E con C->B->E. Copia del control publicado.
struct Cadena{
 Vis vis;const Pal*W1,*W2;int c;u32 pc[17];bool cc[17];u32 n,g,full1;
 vector<u32> pb,pe;
 bool rec(u32 b,int s,u32 e,int t){
  if(b==full1)return true;
  if(!vis.add((u64)b<<16|e))return false;
  for(int x=0;x<c-1;x++)if(!(b>>x&1)){int y=W1->m[x];if(y>=0&&y<x)continue;
   u32 nb=b|1u<<x;int ns=s+1;if(y>=0){nb|=1u<<y;ns++;}
   if(ns==s+1){if(cc[s]&&!gale(pc[s],b)&&!gale(nb,pc[s]|n))continue;}
   else{if(cc[s]&&!gale(pc[s],b))continue;if(s+1<=c-2&&cc[s+1]&&!gale(nb,pc[s+1]|n))continue;}
   if(mov(b,s,nb,ns,e,t)){pb.push_back(nb);return true;}
  }
  return false;}
 bool mov(u32 b,int s,u32 nb,int ns,u32 e,int t){
  if(t>=ns)return rec(nb,ns,e,t);
  bool cut=(t==s);
  for(int x=0;x<c;x++)if(!(e>>x&1)){int y=W2->m[x];if(y>=0&&y<x)continue;
   u32 ne=e|1u<<x;int nt=t+1;if(y>=0){ne|=1u<<y;nt++;}
   if(nt==t+1){if(cut&&!gale(b,e)&&!gale(ne,b|g))continue;}
   else{if(cut&&!gale(b,e))continue;if(t+1==ns&&!gale(ne,nb|g))continue;}
   if(mov(b,s,nb,ns,ne,nt)){pe.push_back(ne);return true;}
  }
  return false;}
 bool tiene(const Disp&C,const Pal&w1,const Pal&w2){W1=&w1;W2=&w2;c=w2.n;n=1u<<(c-2);g=1u<<(c-1);full1=(1u<<(c-1))-1;
  memset(cc,0,sizeof cc);u32 p=0;int k=0;cc[0]=true;pc[0]=0;for(u32 b:C){p|=b;k+=__builtin_popcount(b);cc[k]=true;pc[k]=p;}
  vis.clear();pb.clear();pe.clear();return rec(0,0,0,0);}
};
// Transicion literal: cada prefijo de D, vacio y total incluidos, tiene un servidor en E.
static bool paso(const Disp&D,const Disp&E,u32 g){vector<u32> q{0};for(u32 b:E)q.push_back(q.back()|b);u32 p=0;for(size_t i=0;i<=D.size();i++){bool ok=false;int k=__builtin_popcount(p);for(u32 v:q){int l=__builtin_popcount(v);if((l==k&&gale(p,v))||(l==k+1&&gale(v,p|g)))ok=true;}if(!ok)return false;if(i<D.size())p|=D[i];}return true;}
static vector<u32> bloques(const Pal&W){vector<u32> r;for(int i=0;i<W.n;i++)if(W.m[i]<0)r.push_back(1u<<i);else if(W.m[i]>i)r.push_back(1u<<i|1u<<W.m[i]);sort(r.begin(),r.end());return r;}
static void emparejar(int n,int k,int desde,Pal&W,const function<void(Pal&)>&f){W.n=n;if(k==0){f(W);return;}for(int a=desde;a<n;a++)if(W.m[a]<0)for(int b=a+1;b<n;b++)if(W.m[b]<0){W.par(a,b);emparejar(n,k-1,a+1,W,f);W.m[a]=W.m[b]=-1;}}

static Cadena K;
static long verificadas=0,malverif=0;
// C es abierta si tiene cadena C->B->E. Verifica la cadena hallada con paso().
static bool abierta(const Disp&C,const Pal&W1,const Pal&W2,Disp*Bs=nullptr,Disp*Es=nullptr){
 if(!K.tiene(C,W1,W2))return false;
 Disp B,E;u32 a=0;for(size_t i=K.pb.size();i--;){B.push_back(K.pb[i]&~a);a=K.pb[i];}
 a=0;for(size_t i=K.pe.size();i--;){E.push_back(K.pe[i]&~a);a=K.pe[i];}
 u32 full=(1u<<W2.n)-1;if(a!=full)E.push_back(full&~a);
 Disp b1=B,e1=E;sort(b1.begin(),b1.end());sort(e1.begin(),e1.end());
 verificadas++;if(b1!=bloques(W1)||e1!=bloques(W2)||!paso(C,B,1u<<(W1.n-1))||!paso(B,E,1u<<(W2.n-1)))malverif++;
 if(Bs)*Bs=B;if(Es)*Es=E;
 return true;}

// Ventana de la familia 6.
struct Q{int p,w,x,y;};
// (F6) para la ventana q. pos[] da el lugar del bloque de cada letra.
static bool forma(const Q&q,const int*pos){int P=pos[q.p],W=pos[q.w],X=pos[q.x],Y=pos[q.y];
 if(q.p>q.w)return (P<W&&P<X&&P<Y)||(P>W&&P>X&&P>Y);
 return (P<X&&P<Y&&W>X&&W>Y)||(P>X&&P>Y&&W<X&&W<Y);}
static void palabras(const Q&q,int c,Pal&W1,Pal&W2){W1=Pal();W2=Pal();W1.n=c-1;W1.par(q.p,c-2);W2.n=c;W2.par(q.x,c-2);W2.par(q.y,c-1);W2.par(q.p,q.w);}
// Continuaciones de D en la palabra de bloques bl (letras 0..c-3), con poda por prefijos.
struct Cont{int c;u32 pc[17];bool cc[17];u32 mg;vector<u32> bl;Disp C;int pos[16];
 void pon(const Disp&D,int c_){c=c_;mg=1u<<(c-3);memset(cc,0,sizeof cc);u32 u=0;int k=0;cc[0]=true;pc[0]=0;for(u32 b:D){u|=b;k+=__builtin_popcount(b);cc[k]=true;pc[k]=u;}}
 template<class F> bool rec(u32 b,int s,F&f){if(s==c-2)return f();
  for(u32 bb:bl)if(!(b&bb)){u32 nb=b|bb;int ns=s+__builtin_popcount(bb);
   if(ns==s+1){if(cc[s]&&!gale(pc[s],b)&&!gale(nb,pc[s]|mg))continue;}
   else{if(cc[s]&&!gale(pc[s],b))continue;if(s+1<=c-3&&cc[s+1]&&!gale(nb,pc[s+1]|mg))continue;}
   pos[__builtin_ctz(bb)]=pos[31-__builtin_clz(bb)]=(int)C.size();C.push_back(bb);bool r=rec(nb,ns,f);C.pop_back();if(r)return true;}
  return false;}
 template<class F> bool recorre(F f){C.clear();return rec(0,0,f);}};
// Ventanas compatibles con W0: p y x sueltas en W0, letras distintas, p>x y p>y.
static vector<Q> cuadruplas(const Pal&W0,int c){vector<Q>r;for(int p=0;p<c-2;p++)if(W0.m[p]<0)for(int w=0;w<c-2;w++)if(w!=p)for(int x=0;x<c-2;x++)if(x!=p&&x!=w&&W0.m[x]<0)for(int y=0;y<c-2;y++)if(y!=p&&y!=w&&y!=x){Q q{p,w,x,y};if(q.p>max(q.x,q.y))r.push_back(q);}return r;}
// Un paso: hay continuacion de D (letras 0..k-1) en la palabra de bloques bl (letras 0..k)?
struct Paso{u32 pc[20];bool cc[20];u32 g;int tot;vector<u32> bl;char memo[1<<12];
 bool rec(u32 b,int s){if(s==tot)return true;if(memo[b])return memo[b]==1;bool r=false;
  for(u32 bb:bl)if(!(b&bb)){u32 nb=b|bb;int ns=s+__builtin_popcount(bb);
   if(ns==s+1){if(cc[s]&&!gale(pc[s],b)&&!gale(nb,pc[s]|g))continue;}
   else{if(cc[s]&&!gale(pc[s],b))continue;if(s+1<tot&&cc[s+1]&&!gale(nb,pc[s+1]|g))continue;}
   if(rec(nb,ns)){r=true;break;}}
  memo[b]=r?1:2;return r;}
 bool hay(const Disp&D,const vector<u32>&blq,int k){bl=blq;g=1u<<k;tot=k+1;memset(cc,0,sizeof cc);u32 u=0;int s=0;cc[0]=true;pc[0]=0;
  for(u32 b:D){u|=b;s+=__builtin_popcount(b);cc[s]=true;pc[s]=u;}memset(memo,0,(size_t)1<<(k+1));return rec(0,0);}
};
static Paso PS;
// Quitar la letra z y renumerar; sube() es la inversa.
static inline u32 baja(u32 x,int z){u32 lo=x&((1u<<z)-1);return lo|(x>>(z+1))<<z;}
static inline u32 sube(u32 x,int z){u32 lo=x&((1u<<z)-1);return lo|(x>>z)<<(z+1);}

// ---------- Recorrido comun del caso A ----------
struct Ctx{
 int c=0,m=0;Pal W0,V;vector<Q> qs;vector<u32> qmask;vector<int> q0;
 vector<u32> bl0;vector<vector<u32>> bl0z;vector<int> Z;u32 Zmask=0;Disp D;
};
// Recorre toda W0 con dos parejas separadas, toda V compatible y toda D en la excepcion.
// fw: una vez por W0 con ventanas. fv: una vez por (W0,V) con ventanas compatibles. fd: una vez por D.
template<class FW,class FV,class FD> static void enumera(int c,FW&&fw,FV&&fv,FD&&fd){
 int m=c-3;Ctx X;X.c=c;X.m=m;
 for(int a1=0;a1<=m;a1++)for(int b1=a1+1;b1<=m;b1++)for(int a2=b1+1;a2<=m;a2++)for(int b2=a2+1;b2<=m;b2++){
  X.W0=Pal();X.W0.n=c-2;X.W0.par(a1,b1);X.W0.par(a2,b2);
  X.qs=cuadruplas(X.W0,c);if(X.qs.empty())continue;
  X.qmask.assign(X.qs.size(),0);for(size_t i=0;i<X.qs.size();i++){auto&q=X.qs[i];X.qmask[i]=(1u<<q.p)|(1u<<q.w)|(1u<<q.x)|(1u<<q.y);}
  X.bl0=bloques(X.W0);
  X.bl0z.assign(m,{});for(int z=0;z<m;z++)if(X.W0.m[z]<0)for(u32 b:X.bl0)if(b!=(1u<<z))X.bl0z[z].push_back(baja(b,z));
  fw(X);
  // El tramo: letras de D entre a2 y b2. La excepcion las pone entre los bloques de a1 y de b1.
  u32 Smask=0;for(int z=a2;z<=min(b2,m-1);z++)Smask|=1u<<z;
  u32 AB=(1u<<a1)|(1u<<b1);
  for(int s=0;2*s<=m;s++){Pal Y;emparejar(m,s,0,Y,[&](Pal&V){
   // V compatible con W0.
   for(int i=0;i<m;i++)if(V.m[i]>=0&&(X.W0.m[i]==V.m[i]||X.W0.m[i]==m))return;
   // Ventanas compatibles con V.
   X.q0.clear();for(size_t i=0;i<X.qs.size();i++){auto&q=X.qs[i];int o=q.p==m?q.w:q.w==m?q.p:-1;if(o>=0&&V.m[o]>=0)continue;if(o<0&&V.m[q.p]==q.w)continue;X.q0.push_back((int)i);}
   if(X.q0.empty())return;
   X.V=V;
   X.Z.clear();X.Zmask=0;for(int z=0;z<m;z++)if(V.m[z]<0&&X.W0.m[z]<0){X.Z.push_back(z);X.Zmask|=1u<<z;}
   fv(X);
   auto blV=bloques(V);u32 full=(1u<<m)-1;X.D.clear();
   // D = X0 alfa X1 beta X2, con el tramo entero en X1. Fase 0: antes de alfa. Fase 1: entre alfa y beta. Fase 2: despues de beta.
   function<void(u32,int)> gen=[&](u32 used,int fase){
    if(used==full){if(fase==2)fd(X);return;}
    for(u32 bb:blV)if(!(used&bb)){
     bool hA=bb&AB,hS=bb&Smask;if(hA&&hS)continue;if(hS&&fase!=1)continue;
     int nf=fase;if(hA){if((bb&AB)==AB)continue;if(fase==0)nf=1;else if(fase==1){if(((used|bb)&Smask)!=Smask)continue;nf=2;}else continue;}
     X.D.push_back(bb);gen(used|bb,nf);X.D.pop_back();}
   };
   gen(0,0);});}
 }
}
// A_D: letras z<=m-1 sueltas en V y en W0 tales que D-z tiene continuacion.
static Disp DZ;
static u32 calculaA(const Ctx&X){u32 A=0;for(int z:X.Z){DZ.clear();for(u32 b:X.D)if(b!=(1u<<z))DZ.push_back(baja(b,z));if(PS.hay(DZ,X.bl0z[z],X.m-1))A|=1u<<z;}return A;}
static string qs_(const Q&q){char b[48];snprintf(b,48,"q=(%d,%d,%d,%d)",q.p,q.w,q.x,q.y);return b;}

// ---------- Parte 1 ----------
struct Ej{bool hay=false;Pal W0,V;Q q{0,0,0,0};Disp D;};
struct Decision{int c;Q q;Disp C;};
static vector<Decision> DEC;
static map<int,double> TIEMPO;

// Todas las continuaciones de D, con (F6) y con la cadena hallada.
static void detalle(const Ej&e,int c){
 Pal W1,W2;palabras(e.q,c,W1,W2);
 Cont T;T.bl=bloques(e.W0);T.pon(e.D,c);
 printf(" detalle de la primera busqueda completa: W0=%s V=%s %s W_{c-1}=%s W_c=%s D=%s\n",e.W0.s().c_str(),e.V.s().c_str(),qs_(e.q).c_str(),W1.s().c_str(),W2.s().c_str(),ds(e.D).c_str());
 int k=0,kf=0,ka=0;
 T.recorre([&]{k++;bool f=forma(e.q,T.pos);if(f)kf++;Disp B,E;bool ab=abierta(T.C,W1,W2,&B,&E);if(ab)ka++;
  printf("  C=%s F6=%s cadena=%s",ds(T.C).c_str(),f?"cumple":"viola",ab?"si":"no");if(ab)printf(" B=%s E=%s",ds(B).c_str(),ds(E).c_str());printf("\n");return false;});
 printf(" detalle: continuaciones=%d cumplen_F6=%d con_cadena=%d\n",k,kf,ka);
}

static void parte1(int c,bool guardar){
 int m=c-3;clock_t t0=clock();long v0=verificadas,mv0=malverif;
 long nW0=0,nV=0,nexc=0,ndead=0,nlive=0,npares=0,nbaj=0,nnob=0,nnobD=0,nnobGen=0,nF6=0,ncomp=0,ndec=0,ndecAb=0,nmemo=0,nfal=0;
 long f6cuenta=0,f6prob=0,f6ab=0;long salF6=c<=9?1:c==10?100:c==11?10000:100000;
 double tA=0,tCl=0,tF6=0,tF6c=0,tBus=0,tDec=0;
 map<int,long> porA;vector<string> ejBus;string ejVacio,ejGen;Ej primero;
 vector<Pal> Q1,Q2;unordered_map<u64,char> memo;Cont T;vector<int> irr,v;
 enumera(c,
  [&](Ctx&X){nW0++;Q1.assign(X.qs.size(),Pal());Q2.assign(X.qs.size(),Pal());for(size_t i=0;i<X.qs.size();i++)palabras(X.qs[i],c,Q1[i],Q2[i]);memo.clear();T.bl=X.bl0;},
  [&](Ctx&){nV++;},
  [&](Ctx&X){
   nexc++;
   double t1=ahora();
   u32 A=calculaA(X);
   // Si A_D no es vacio, D es viva: el Lema H sube la continuacion de D-z.
   bool viva=A?true:PS.hay(X.D,X.bl0,m);
   double t2=ahora();tA+=t2-t1;
   if(!viva){ndead++;return;}
   nlive++;porA[__builtin_popcount(A)]++;
   if(!A&&ejVacio.empty())ejVacio="W0="+X.W0.s()+" V="+X.V.s()+" D="+ds(X.D);
   irr.clear();
   for(int i:X.q0){npares++;
    if(A&~X.qmask[i]){nbaj++;continue;}   // bajable: Lema A3 y el dato de c-1
    irr.push_back(i);
    u32 G=X.Zmask&~X.qmask[i];            // letras genericas del par: sueltas en las cuatro palabras
    if(G){nnobGen++;if(ejGen.empty())ejGen="W0="+X.W0.s()+" V="+X.V.s()+" "+qs_(X.qs[i])+" D="+ds(X.D)+" z="+to_string(__builtin_ctz(G));}}
   double t3=ahora();tCl+=t3-t2;
   if(irr.empty())return;
   nnob+=irr.size();nnobD++;
   // (F6): una continuacion que viola (F6) para q es abierta para q.
   T.pon(X.D,c);v=irr;double tc=0;
   T.recorre([&]{size_t j=0;for(int i:v){if(forma(X.qs[i],T.pos)){v[j++]=i;continue;}
     if((f6cuenta++)%salF6==0){double u0=ahora();f6prob++;if(abierta(T.C,Q1[i],Q2[i]))f6ab++;tc+=ahora()-u0;}}
     v.resize(j);return v.empty();});
   nF6+=irr.size()-v.size();
   double t4=ahora();tF6+=t4-t3-tc;tF6c+=tc;
   // Busqueda completa: alguna continuacion abierta para q. Memoria por W0.
   for(int i:v){ncomp++;
    if(ejBus.size()<2)ejBus.push_back("W0="+X.W0.s()+" V="+X.V.s()+" "+qs_(X.qs[i])+" D="+ds(X.D));
    if(!primero.hay){primero.hay=true;primero.W0=X.W0;primero.V=X.V;primero.q=X.qs[i];primero.D=X.D;}
    bool ok=T.recorre([&]{u64 key=(u64)i<<44;int sh=0;for(u32 b:T.C){key|=(u64)__builtin_ctz(b)<<sh;sh+=4;}
      auto it=memo.find(key);if(it!=memo.end()){nmemo++;return it->second==1;}
      ndec++;double u0=ahora();bool r=abierta(T.C,Q1[i],Q2[i]);tDec+=ahora()-u0;if(r)ndecAb++;
      if(guardar)DEC.push_back({c,X.qs[i],T.C});
      memo.emplace(key,r?1:2);return r;});
    if(!ok){nfal++;printf(" EXCEPCION DE TRES PASOS: W0=%s V=%s %s D=%s\n",X.W0.s().c_str(),X.V.s().c_str(),qs_(X.qs[i]).c_str(),ds(X.D).c_str());}}
   tBus+=ahora()-t4;
  });
 double tt=(double)(clock()-t0)/CLOCKS_PER_SEC;TIEMPO[c]=tt;
 printf("c=%d\n",c);
 printf(" palabras_W0=%ld pares_(W0,V)=%ld\n",nW0,nV);
 printf(" D_en_la_excepcion=%ld muertas=%ld vivas=%ld\n",nexc,ndead,nlive);
 printf(" vivas_por_|A_D|:");for(auto&p:porA)printf(" %d:%ld",p.first,p.second);printf("\n");
 printf(" pares_(D,q)=%ld bajables=%ld no_bajables=%ld D_con_no_bajables=%ld no_bajables_con_letra_generica=%ld\n",npares,nbaj,nnob,nnobD,nnobGen);
 printf(" decididos_por_F6=%ld busquedas_completas=%ld decisiones_de_dos_pasos=%ld (abiertas=%ld) respuestas_de_la_memoria=%ld excepciones_de_tres_pasos=%ld\n",nF6,ncomp,ndec,ndecAb,nmemo,nfal);
 printf(" control_de_F6: uno_de_cada=%ld probados=%ld abiertos=%ld fallas=%ld\n",salF6,f6prob,f6ab,f6prob-f6ab);
 printf(" cadenas_halladas=%ld fallidas_en_la_verificacion=%ld\n",verificadas-v0,malverif-mv0);
 printf(" tiempos_de_reloj_s: A_D_y_vida=%.1f clasificacion=%.1f F6=%.1f busqueda=%.1f (decisiones=%.1f) control_de_F6=%.1f\n",tA,tCl,tF6,tBus,tDec,tF6c);
 printf(" procesador_s=%.1f\n",tt);
 for(auto&e:ejBus)printf(" ejemplo_de_busqueda_completa: %s\n",e.c_str());
 if(!ejVacio.empty())printf(" ejemplo_con_A_D_vacio: %s\n",ejVacio.c_str());
 if(!ejGen.empty())printf(" ejemplo_no_bajable_con_letra_generica: %s\n",ejGen.c_str());
 if(c==8&&primero.hay)detalle(primero,c);
 fflush(stdout);
}

// ---------- Parte 2: prueba del Lema A3 ----------
// Primer servidor de Q (prefijo del origen) en Y, con letra nueva g. Devuelve el prefijo S de Y.
static bool servidor(u32 Q,const Disp&Y,u32 g,u32&S){vector<u32> pr{0};for(u32 b:Y)pr.push_back(pr.back()|b);int k=__builtin_popcount(Q);
 for(u32 v:pr){int l=__builtin_popcount(v);if(l==k&&gale(Q,v)){S=v;return true;}}
 for(u32 v:pr){int l=__builtin_popcount(v);if(l==k+1&&gale(v,Q|g)){S=v;return true;}}return false;}
// Pone el bloque zb justo despues del prefijo Q de X. Si Q no es prefijo, devuelve vacio.
static Disp inserta(const Disp&X,u32 Q,u32 zb){Disp r;u32 u=0;bool puesto=false;if(Q==0){r.push_back(zb);puesto=true;}
 for(u32 b:X){r.push_back(b);u|=b;if(!puesto&&u==Q){r.push_back(zb);puesto=true;}}if(!puesto)r.clear();return r;}
static Pal quita(const Pal&W,int z){Pal R;R.n=W.n-1;for(int i=0;i<W.n;i++)if(i!=z&&W.m[i]>=0){int a=i-(i>z),b=W.m[i]-(W.m[i]>z);R.m[a]=b;}return R;}
// D en la excepcion de W0 (dos parejas separadas).
static bool enExcepcion(const Disp&D,const Pal&W0){
 vector<int> pr;for(int i=0;i<W0.n;i++)if(W0.m[i]>i)pr.push_back(i);if(pr.size()!=2)return false;
 int a1=pr[0],b1=W0.m[a1],a2=pr[1],b2=W0.m[a2];if(b1>a2)return false;
 int pa=-1,pb=-1;for(int j=0;j<(int)D.size();j++){if(D[j]>>a1&1)pa=j;if(D[j]>>b1&1)pb=j;}
 if(pa<0||pb<0||pa==pb)return false;int lo=min(pa,pb),hi=max(pa,pb);
 for(int j=0;j<(int)D.size();j++)for(int u=0;u<16;u++)if(D[j]>>u&1)if(a2<=u&&u<=b2&&!(lo<j&&j<hi))return false;
 return true;}

static void parte2(int c,long salto){
 int m=c-3;clock_t t0=clock();long v0=verificadas;
 long nbaj=0,cuenta=0,prob=0,ok=0,malinst=0,sincad=0,malhilo=0,malver=0;
 Cont T2;
 enumera(c,[&](Ctx&){},[&](Ctx&){},[&](Ctx&X){
  u32 A=calculaA(X);if(!A)return;
  for(int i:X.q0){u32 R=A&~X.qmask[i];if(!R)continue;nbaj++;
   if((cuenta++)%salto)continue;prob++;
   int z=__builtin_ctz(R);auto&q=X.qs[i];
   // Instancia con cima c-1: quitar z y renumerar.
   Pal W0z=quita(X.W0,z),Vz=quita(X.V,z);DZ.clear();for(u32 b:X.D)if(b!=(1u<<z))DZ.push_back(baja(b,z));
   Q qz{q.p-(q.p>z),q.w-(q.w>z),q.x-(q.x>z),q.y-(q.y>z)};
   int mz=m-1;bool bien=true;
   // Punto 1: dos parejas separadas, V-z compatible, ventana del recorrido con c-1, D-z en la excepcion y viva.
   for(int u=0;u<mz;u++)if(Vz.m[u]>=0&&(W0z.m[u]==Vz.m[u]||W0z.m[u]==mz))bien=false;
   {auto qsz=cuadruplas(W0z,c-1);bool esta=false;for(auto&r:qsz)if(r.p==qz.p&&r.w==qz.w&&r.x==qz.x&&r.y==qz.y)esta=true;
    int o=qz.p==mz?qz.w:qz.w==mz?qz.p:-1;if(o>=0&&Vz.m[o]>=0)esta=false;if(o<0&&Vz.m[qz.p]==qz.w)esta=false;if(!esta)bien=false;}
   if(!enExcepcion(DZ,W0z)||!PS.hay(DZ,bloques(W0z),mz))bien=false;
   if(!bien){malinst++;continue;}
   // Una cadena de D-z con cima c-1.
   Pal U1,U2;palabras(qz,c-1,U1,U2);
   T2.bl=bloques(W0z);T2.pon(DZ,c-1);Disp Cz,Bz,Ez;bool hay=false;
   T2.recorre([&]{if(!K.tiene(T2.C,U1,U2))return false;Cz=T2.C;
     Bz.clear();Ez.clear();u32 a=0;for(size_t t=K.pb.size();t--;){Bz.push_back(K.pb[t]&~a);a=K.pb[t];}
     a=0;for(size_t t=K.pe.size();t--;){Ez.push_back(K.pe[t]&~a);a=K.pe[t];}u32 fz=(1u<<U2.n)-1;if(a!=fz)Ez.push_back(fz&~a);hay=true;return true;});
   if(!hay){sincad++;printf(" SIN CADENA CON c-1: W0=%s V=%s D=%s z=%d\n",X.W0.s().c_str(),X.V.s().c_str(),ds(X.D).c_str(),z);continue;}
   // Punto 2: hilo de servidores (numeracion de c-1). Letras nuevas: m-1, c-3 y c-2.
   u32 Q0=0;for(u32 b:X.D){if(b==(1u<<z))break;Q0|=b;}u32 Q0z=baja(Q0,z),S1,S2,S3;
   if(!servidor(Q0z,Cz,1u<<(m-1),S1)||!servidor(S1,Bz,1u<<(c-3),S2)||!servidor(S2,Ez,1u<<(c-2),S3)){malhilo++;continue;}
   auto subeD=[&](const Disp&Y){Disp r;for(u32 b:Y)r.push_back(sube(b,z));return r;};
   Disp Cp=inserta(subeD(Cz),sube(S1,z),1u<<z),Bp=inserta(subeD(Bz),sube(S2,z),1u<<z),Ep=inserta(subeD(Ez),sube(S3,z),1u<<z);
   Pal W1,W2;palabras(q,c,W1,W2);
   Disp c1=Cp,b1v=Bp,e1=Ep;sort(c1.begin(),c1.end());sort(b1v.begin(),b1v.end());sort(e1.begin(),e1.end());
   bool sub=!Cp.empty()&&!Bp.empty()&&!Ep.empty()&&c1==X.bl0&&b1v==bloques(W1)&&e1==bloques(W2)&&paso(X.D,Cp,1u<<m)&&paso(Cp,Bp,1u<<(c-2))&&paso(Bp,Ep,1u<<(c-1));
   if(sub)ok++;else{malver++;if(malver<5)printf(" FALLA: W0=%s V=%s D=%s %s z=%d\n",X.W0.s().c_str(),X.V.s().c_str(),ds(X.D).c_str(),qs_(q).c_str(),z);}
  }
 });
 (void)v0;
 printf(" c=%d pares_bajables=%ld probados=%ld (uno_de_cada=%ld) subidos_y_verificados=%ld instancia_invalida=%ld sin_cadena_con_c-1=%ld hilo_roto=%ld fallas=%ld procesador_s=%.1f\n",c,nbaj,prob,salto,ok,malinst,sincad,malhilo,malver,(double)(clock()-t0)/CLOCKS_PER_SEC);
 fflush(stdout);
}

// ---------- Parte 3: metodo de un paso ----------
// Recorre las continuaciones B de X en la palabra de bloques bl, con letra nueva g.
struct Sig{u32 pc[20];bool cc[20];u32 g;int tot;const vector<u32>*bl;Disp B;
 void pon(const Disp&X,u32 g_,int tot_,const vector<u32>*bl_){g=g_;tot=tot_;bl=bl_;memset(cc,0,sizeof cc);u32 u=0;int s=0;cc[0]=true;pc[0]=0;for(u32 b:X){u|=b;s+=__builtin_popcount(b);cc[s]=true;pc[s]=u;}B.clear();}
 template<class F> bool rec(u32 b,int s,F&f){if(s==tot)return f(B);
  for(u32 bb:*bl)if(!(b&bb)){u32 nb=b|bb;int ns=s+__builtin_popcount(bb);
   if(ns==s+1){if(cc[s]&&!gale(pc[s],b)&&!gale(nb,pc[s]|g))continue;}
   else{if(cc[s]&&!gale(pc[s],b))continue;if(s+1<tot&&cc[s+1]&&!gale(nb,pc[s+1]|g))continue;}
   B.push_back(bb);bool r=rec(nb,ns,f);B.pop_back();if(r)return true;}
  return false;}};
// Un paso de B a W_c, con memoria por sello.
struct PasoE{u32 pc[20];bool cc[20];u32 g;int tot;const vector<u32>*bl;vector<u32> sello;vector<char> val;u32 sl=0;
 PasoE(){sello.assign(1u<<16,0);val.assign(1u<<16,0);}
 bool rec(u32 b,int s){if(s==tot)return true;if(sello[b]==sl)return val[b];bool r=false;
  for(u32 bb:*bl)if(!(b&bb)){u32 nb=b|bb;int ns=s+__builtin_popcount(bb);
   if(ns==s+1){if(cc[s]&&!gale(pc[s],b)&&!gale(nb,pc[s]|g))continue;}
   else{if(cc[s]&&!gale(pc[s],b))continue;if(s+1<tot&&cc[s+1]&&!gale(nb,pc[s+1]|g))continue;}
   if(rec(nb,ns)){r=true;break;}}
  sello[b]=sl;val[b]=r;return r;}
 bool hay(const Disp&X,const vector<u32>&blq,int k){bl=&blq;g=1u<<k;tot=k+1;memset(cc,0,sizeof cc);u32 u=0;int s=0;cc[0]=true;pc[0]=0;
  for(u32 b:X){u|=b;s+=__builtin_popcount(b);cc[s]=true;pc[s]=u;}sl++;return rec(0,0);}};
static Sig SG;static PasoE PE;static long nBprob=0;
// C es abierta si alguna continuacion B de C es viva: tiene continuacion en W_c.
static bool abierta1(const Disp&C,const vector<u32>&bl1,const vector<u32>&bl2,int c){
 SG.pon(C,1u<<(c-2),c-1,&bl1);auto f=[&](Disp&B){nBprob++;return PE.hay(B,bl2,c-1);};return SG.rec(0,0,f);}

static void parte3(int c){
 long nd=0,ndist=0,nab=0;long b0=nBprob;double tM=0,tU=0;
 for(auto&d:DEC)if(d.c==c){nd++;
  Pal W1,W2;palabras(d.q,c,W1,W2);auto bl1=bloques(W1),bl2=bloques(W2);
  double u0=ahora();bool r0=K.tiene(d.C,W1,W2);double u1=ahora();bool r1=abierta1(d.C,bl1,bl2,c);double u2=ahora();
  tM+=u1-u0;tU+=u2-u1;if(r0)nab++;if(r0!=r1){ndist++;printf(" DISTINTAS: %s C=%s motor=%d un_paso=%d\n",qs_(d.q).c_str(),ds(d.C).c_str(),(int)r0,(int)r1);}}
 printf(" c=%d decisiones=%ld abiertas=%ld distintas=%ld B_probadas_un_paso=%ld reloj_motor_s=%.2f reloj_un_paso_s=%.2f\n",c,nd,nab,ndist,nBprob-b0,tM,tU);
 fflush(stdout);
}

int main(int ac,char**av){
 initCnt(16);int cmax=ac>1?atoi(av[1]):12;if(cmax<8||cmax>12){puts("cmax va de 8 a 12");return 1;}
 clock_t t0=clock();
 printf("control_caso_a cmax=%d\n",cmax);
 printf("Notacion: m=c-3, n=c-2, g=c-1. W0=W_{c-2}. V=W_{c-3}. q=(p,w,x,y): W_{c-1}={p,n}, W_c={x,n}{y,g}{p,w}.\n");
 printf("Disposiciones: [a b] es un bloque de dos letras.\n\n");
 printf("PARTE 1. Recorrido del caso A.\n");
 for(int c=8;c<=cmax;c++)parte1(c,c<=11);
 if(cmax>=12&&TIEMPO.count(11)&&TIEMPO.count(12))printf(" cociente_de_procesador_c12_sobre_c11=%.1f\n",TIEMPO[12]/TIEMPO[11]);
 printf("\nPARTE 2. Prueba por computo del Lema A3.\n");
 for(int c=9;c<=min(cmax,11);c++)parte2(c,c<=10?1:1000);
 printf("\nPARTE 3. Metodo de un paso contra el motor.\n");
 for(int c=8;c<=min(cmax,11);c++)parte3(c);
 printf("\nprocesador_total_s=%.1f cadenas_halladas=%ld fallidas_en_la_verificacion=%ld\n",(double)(clock()-t0)/CLOCKS_PER_SEC,verificadas,malverif);
 return 0;
}
