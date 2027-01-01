// control_caso_b.cpp
// Control de CASO_CRUZADO_CASO_B.md (el caso B del caso cruzado).
// 24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch.
// Ningun humano reviso este programa. No hay prueba general.
// Una revision independiente por IA rehizo sus cifras con un programa propio. No audito este codigo.
// Ver REVISION_CASO_CRUZADO_CASO_B.md.
//
// Es determinista: las cuentas no dependen de la corrida. Los tiempos si.
// Compilar: c++ -O2 -std=c++17 -o control_caso_b control_caso_b.cpp
// Correr todo: ./control_caso_b > caso_b.log
// Con el argumento 10 no hace c=11 (prueba corta): ./control_caso_b 10
//
// Partes:
//   1. Cerradas del caso B por el Lema de generacion, sin (F6), con validacion contra la decision directa.
//   2. Caso B con c=10 y c=11: excepciones de tres pasos, Lema BE y cuatro pasos (D' atascadas).
//   3. Intentos fallidos con c=10.
//   4. c=12 con cuatro parejas: dos D' atascadas por fuerza bruta, la clase (12,4) y un par (W0,q)
//      completo.
//
// Notacion: cima c, m=c-3, n=c-2, g=c-1. U=W_{c-4}, V=W_{c-3}, W0=W_{c-2}, W1=W_{c-1}={p,n},
// W2=W_c={x,n}{y,g}{p,w}. Una disposicion es una lista de bloques; un bloque es una mascara de
// una o dos letras. La ventana es q=(p,w,x,y). En el registro, un par es (W0,q) y una cuaterna
// es (V,W0,q). Una clase (c,t) junta las cerradas con cima c y t parejas en W0.
//
// El orden de Gale, el motor de cadenas y la transicion literal son copia de control_caso_cruzado.cpp.
// El recorrido de continuaciones (Cont) usa la misma poda que el de ese control, con la letra nueva
// como parametro. Los predecesores (Pred) y el paso con memoria (Paso) son nuevos.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <functional>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32;
static double cpu(){return (double)clock()/CLOCKS_PER_SEC;}

// ======================= Motor =======================
// gale(x,y): x<=y en el orden de Gale (sobre cada umbral, x tiene a lo sumo tantas letras como y).
struct Cnt{u64 a,b;};
static vector<Cnt> CN;
static void initCnt(int bits){CN.resize(1u<<bits);for(u32 m=0;m<(1u<<bits);m++){u64 w[2]={0,0};int k=0;for(int t=15;t>=0;t--){if(m>>t&1)k++;w[t/8]|=(u64)k<<(8*(t%8));}CN[m]={w[0],w[1]};}}
static const u64 HI=0x8080808080808080ull;
static inline bool gale(u32 x,u32 y){const Cnt&X=CN[x],&Y=CN[y];return (((Y.a|HI)-X.a)&((Y.b|HI)-X.b)&HI)==HI;}
struct Pal{int n; signed char m[16];Pal(){n=0;memset(m,-1,16);} void par(int a,int b){m[a]=b;m[b]=a;}
 string s()const{string r;char t[16];for(int i=0;i<n;i++)if(m[i]>i){snprintf(t,16,"{%d,%d}",i,m[i]);r+=t;}return r.empty()?"-":r;}
 int k()const{int r=0;for(int i=0;i<n;i++)r+=m[i]>i;return r;}};
typedef vector<u32> Disp;
static string ds(const Disp&D){string r;char t[16];for(u32 b:D){if(!r.empty())r+=" ";int x=__builtin_ctz(b);int y=31-__builtin_clz(b);if(x==y)snprintf(t,16,"%d",x);else snprintf(t,16,"[%d %d]",x,y);r+=t;}return r;}
struct Vis{vector<u64> t;vector<u32> e;u32 ep=0;u64 mask;size_t cnt=0;Vis(int b=20){t.resize(1u<<b);e.assign(1u<<b,0);mask=(1u<<b)-1;}
 void clear(){ep++;cnt=0;} bool add(u64 k){u64 h=(k*0x9E3779B97F4A7C15ull)>>30&mask;while(e[h]==ep){if(t[h]==k)return false;h=(h+1)&mask;}e[h]=ep;t[h]=k;if(++cnt>mask*3/4){puts("tabla llena");exit(1);}return true;}};
// Motor: busca B y E juntas con C->B->E, con poda por prefijos y memoria de estados (b,e).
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
// Transicion literal: cada prefijo de D (vacio y total incluidos) tiene un servidor en E; g es la letra nueva.
static bool paso(const Disp&D,const Disp&E,u32 g){vector<u32> q{0};for(u32 b:E)q.push_back(q.back()|b);u32 p=0;for(size_t i=0;i<=D.size();i++){bool ok=false;int k=__builtin_popcount(p);for(u32 v:q){int l=__builtin_popcount(v);if((l==k&&gale(p,v))||(l==k+1&&gale(v,p|g)))ok=true;}if(!ok)return false;if(i<D.size())p|=D[i];}return true;}
static vector<u32> bloques(const Pal&W){vector<u32> r;for(int i=0;i<W.n;i++)if(W.m[i]<0)r.push_back(1u<<i);else if(W.m[i]>i)r.push_back(1u<<i|1u<<W.m[i]);sort(r.begin(),r.end());return r;}
static void emparejar(int n,int k,int desde,Pal&W,const function<void(Pal&)>&f){W.n=n;if(k==0){f(W);return;}for(int a=desde;a<n;a++)if(W.m[a]<0)for(int b=a+1;b<n;b++)if(W.m[b]<0){W.par(a,b);emparejar(n,k-1,a+1,W,f);W.m[a]=W.m[b]=-1;}}
static void todos(int n,const function<void(Pal&)>&f){for(int k=0;2*k<=n;k++){Pal W;emparejar(n,k,0,W,f);}}
static Cadena K;
static long verificadas=0,malverif=0,decisiones=0;
// C es abierta si tiene cadena C->B->E. Verifica cada cadena hallada con la transicion literal.
static bool abierta(const Disp&C,const Pal&W1,const Pal&W2){decisiones++;
 if(!K.tiene(C,W1,W2))return false;
 Disp B,E;u32 a=0;for(size_t i=K.pb.size();i--;){B.push_back(K.pb[i]&~a);a=K.pb[i];}
 a=0;for(size_t i=K.pe.size();i--;){E.push_back(K.pe[i]&~a);a=K.pe[i];}
 u32 full=(1u<<W2.n)-1;if(a!=full)E.push_back(full&~a);
 Disp b1=B,e1=E;sort(b1.begin(),b1.end());sort(e1.begin(),e1.end());
 verificadas++;if(b1!=bloques(W1)||e1!=bloques(W2)||!paso(C,B,1u<<(W1.n-1))||!paso(B,E,1u<<(W2.n-1)))malverif++;
 return true;}
// Continuaciones de D (letras 0..k-1) en la palabra de bloques bl (letras 0..k); la letra nueva es k.
struct Cont{u32 pc[20];bool cc[20];u32 g;int tot;vector<u32> bl;Disp C;
 template<class F> bool rec(u32 b,int s,F&f){if(s==tot)return f();
  for(u32 bb:bl)if(!(b&bb)){u32 nb2=b|bb;int ns=s+__builtin_popcount(bb);
   if(ns==s+1){if(cc[s]&&!gale(pc[s],b)&&!gale(nb2,pc[s]|g))continue;}
   else{if(cc[s]&&!gale(pc[s],b))continue;if(s+1<tot&&cc[s+1]&&!gale(nb2,pc[s+1]|g))continue;}
   C.push_back(bb);bool r=rec(nb2,ns,f);C.pop_back();if(r)return true;}
  return false;}
 void pon(const Disp&D,int k,const vector<u32>&b){bl=b;C.clear();g=1u<<k;tot=k+1;memset(cc,0,sizeof cc);u32 u=0;int s=0;cc[0]=true;pc[0]=0;for(u32 x:D){u|=x;s+=__builtin_popcount(x);cc[s]=true;pc[s]=u;}}
};
// Predecesores de D2 (letras 0..k) en la palabra de bloques bl (letras 0..k-1); la letra nueva es k.
// Cada prefijo nuevo del predecesor debe tener un servidor en D2: es la definicion, prefijo a prefijo.
struct Pred{vector<u32> bl;vector<int> sz;vector<u32> pm;u32 g;int tot;Disp P;
 bool sirve(u32 p,int s){for(size_t i=0;i<sz.size();i++){if(sz[i]==s&&gale(p,pm[i]))return true;if(sz[i]==s+1&&gale(pm[i],p|g))return true;}return false;}
 template<class F> void rec(u32 b,int s,F&f){if(s==tot){f();return;}
  for(u32 bb:bl)if(!(b&bb)){u32 nb=b|bb;int ns=s+__builtin_popcount(bb);if(!sirve(nb,ns))continue;P.push_back(bb);rec(nb,ns,f);P.pop_back();}}
 void pon(const Disp&D2,int k,const vector<u32>&b){bl=b;g=1u<<k;tot=k;sz.assign(1,0);pm.assign(1,0);u32 u=0;int s=0;for(u32 x:D2){u|=x;s+=__builtin_popcount(x);sz.push_back(s);pm.push_back(u);}P.clear();}
};
// Un paso con memoria: tiene D (letras 0..k-1) alguna continuacion en bl (letras 0..k)?
struct Paso{u32 pc[20];bool cc[20];u32 g;int tot;vector<u32> bl;vector<char> memo;
 bool rec(u32 b,int s){if(s==tot)return true;if(memo[b])return memo[b]==1;bool r=false;
  for(u32 bb:bl)if(!(b&bb)){u32 nb=b|bb;int ns=s+__builtin_popcount(bb);
   if(ns==s+1){if(cc[s]&&!gale(pc[s],b)&&!gale(nb,pc[s]|g))continue;}
   else{if(cc[s]&&!gale(pc[s],b))continue;if(s+1<tot&&cc[s+1]&&!gale(nb,pc[s+1]|g))continue;}
   if(rec(nb,ns)){r=true;break;}}
  memo[b]=r?1:2;return r;}
 bool hay(const Disp&D,const vector<u32>&blq,int k){bl=blq;g=1u<<k;tot=k+1;memset(cc,0,sizeof cc);u32 u=0;int s=0;cc[0]=true;pc[0]=0;
  for(u32 b:D){u|=b;s+=__builtin_popcount(b);cc[s]=true;pc[s]=u;}memo.assign((size_t)1<<(k+1),0);return rec(0,0);}
};
// Compatibilidad de W (centro cw) con X (centro cx>cw): sus ternas comparten a lo sumo un punto.
// Falla si hay una pareja comun, o si una letra de una pareja de W esta emparejada con cw en X.
static bool compat(const Pal&W,int cw,const Pal&X){for(int i=0;i<W.n;i++)if(W.m[i]>=0){if(X.m[i]==W.m[i]||X.m[i]==cw)return false;}return true;}
// Ventana de la familia 6.
struct Q{int p,w,x,y;};
static void palabras(const Q&q,int c,Pal&W1,Pal&W2){W1=Pal();W2=Pal();W1.n=c-1;W1.par(q.p,c-2);W2.n=c;W2.par(q.x,c-2);W2.par(q.y,c-1);W2.par(q.p,q.w);}
// Ventanas para W0 (letras 0..c-3): p y x sueltas en W0, cuatro letras distintas, p>x y p>y.
static vector<Q> ventanas(const Pal&W0,int c){vector<Q>r;for(int p=0;p<c-2;p++)if(W0.m[p]<0)for(int w=0;w<c-2;w++)if(w!=p)for(int x=0;x<c-2;x++)if(x!=p&&x!=w&&W0.m[x]<0)for(int y=0;y<c-2;y++)if(y!=p&&y!=w&&y!=x){Q q{p,w,x,y};if(q.p>max(q.x,q.y))r.push_back(q);}return r;}
static bool ventanaCompat(const Pal&W0,const Q&q,int c){Pal W1,W2;palabras(q,c,W1,W2);return compat(W0,c-2,W1)&&compat(W0,c-2,W2)&&compat(W1,c-1,W2);}
static string qs_(const Q&q){char b[48];snprintf(b,48,"q=(%d,%d,%d,%d)",q.p,q.w,q.x,q.y);return b;}
static bool enVentana(const Q&q,int z){return z==q.p||z==q.w||z==q.x||z==q.y;}
// Quitar la letra z y renumerar; sube() es la inversa.
static inline u32 baja(u32 x,int z){u32 lo=x&((1u<<z)-1);return lo|(x>>(z+1))<<z;}
static inline u32 sube(u32 x,int z){u32 lo=x&((1u<<z)-1);return lo|(x>>z)<<(z+1);}
static Pal quitaP(const Pal&W,int z){Pal R;R.n=W.n-1;for(int i=0;i<W.n;i++)if(i!=z&&W.m[i]>=0&&W.m[i]!=z){int a=i-(i>z),b=W.m[i]-(W.m[i]>z);R.m[a]=b;}return R;}
static Disp quitaD(const Disp&D,int z){Disp r;for(u32 b:D){u32 d=baja(b&~(1u<<z),z);if(d)r.push_back(d);}return r;}
static Q quitaQ(const Q&q,int z){return Q{q.p-(q.p>z),q.w-(q.w>z),q.x-(q.x>z),q.y-(q.y>z)};}
// Estado de D en (W0,W1,W2), decidido con el motor: 0 muerta, 1 excepcion de tres pasos, 2 con cadena.
static int estado(const Disp&D,const Pal&W0,const Pal&W1,const Pal&W2){int c=W2.n;Cont T;bool alg=false;
 auto f=[&]{alg=true;return abierta(T.C,W1,W2);};T.pon(D,c-3,bloques(W0));if(T.rec(0,0,f))return 2;return alg?1:0;}
static Pal leePal(const string&s,int n){Pal W;W.n=n;if(s=="-")return W;size_t i=0;while((i=s.find('{',i))!=string::npos){int a,b;sscanf(s.c_str()+i,"{%d,%d}",&a,&b);W.par(a,b);i++;}return W;}
static Disp leeD(const string&s){Disp D;stringstream ss(s);string tok;while(ss>>tok){if(tok[0]=='['){int a=atoi(tok.c_str()+1);ss>>tok;int b=atoi(tok.c_str());D.push_back(1u<<a|1u<<b);}else D.push_back(1u<<atoi(tok.c_str()));}return D;}

// ======================= Parte 1: cerradas por el Lema de generacion =======================
static u64 codC(const Disp&C){u64 e=0;int k=0;u64 junta=0;for(u32 b:C){int a=__builtin_ctz(b),bb=31-__builtin_clz(b);e|=(u64)a<<(4*k);k++;if(a!=bb){junta|=1ull<<k;e|=(u64)bb<<(4*k);k++;}}return e|junta<<44|(u64)k<<58;}
static u32 codQ(const Q&q){return q.p|q.w<<4|q.x<<8|q.y<<12;}
struct Clave{u64 a;u32 b;bool operator==(const Clave&o)const{return a==o.a&&b==o.b;}};
struct HC{size_t operator()(const Clave&k)const{return (size_t)(k.a*0x9E3779B97F4A7C15ull^((u64)k.b*0xC2B2AE3D27D4EB4Full));}};
static u64 codW(const Pal&W){u64 e=W.n;for(int i=0;i<W.n;i++)e|=(u64)(W.m[i]+1)<<(4+4*i);return e;}
struct Grupo{Pal W0;Q q;vector<Disp> S;};   // un par (W0,q) con sus cerradas
struct Clase{bool hecha=false;unordered_set<Clave,HC> cer;map<pair<u64,u32>,int> idx;vector<Grupo> gr;long decis=0,candid=0,pares=0,malcompat=0;};
static map<pair<int,int>,Clase> CL;
static Pal palDe(const Disp&C,int n){Pal W;W.n=n;for(u32 b:C){int a=__builtin_ctz(b),bb=31-__builtin_clz(b);if(a!=bb)W.par(a,bb);}return W;}
static Disp quitaPar(const Disp&C,int a,int b){Disp r;for(u32 x:C){if(x==((1u<<a)|(1u<<b)))continue;r.push_back(baja(baja(x,b),a));}return r;}
static Q quitaQ2(const Q&q,int a,int b){return quitaQ(quitaQ(q,b),a);}
static Clase&clase(int c,int t);
static bool esCerrada(int c,int t,const Disp&C,const Q&q){Clase&K=clase(c,t);return K.cer.count(Clave{codC(C),codQ(q)})>0;}
// Condiciones necesarias, de la herencia (Lema de generacion, prueba): quitar una generica deja una cerrada con cima c-1;
// quitar el bloque de una pareja fuera de la ventana deja una cerrada con cima c-2.
static bool pasaHerencia(int c,int t,const Disp&C,const Q&q,const Pal&W0){
 for(int z=0;z<c-2;z++){
  if(W0.m[z]<0&&!enVentana(q,z)){if(!esCerrada(c-1,t,quitaD(C,z),quitaQ(q,z)))return false;}
  else if(W0.m[z]>z&&!enVentana(q,z)&&!enVentana(q,W0.m[z])){if(!esCerrada(c-2,t-1,quitaPar(C,z,W0.m[z]),quitaQ2(q,z,W0.m[z])))return false;}}
 return true;}
static void registra(Clase&K,const Disp&C,const Q&q,const Pal&W0){K.cer.insert(Clave{codC(C),codQ(q)});auto key=make_pair(codW(W0),codQ(q));auto it=K.idx.find(key);
 if(it==K.idx.end()){K.idx[key]=(int)K.gr.size();K.gr.push_back(Grupo{W0,q,{C}});}else K.gr[it->second].S.push_back(C);}
// Decision directa de toda C de todo par (W0,q) con t parejas; con cada>1 toma uno de cada 'cada' pares.
static void directa(int c,int t,Clase&K,long cada){
 Pal Z;long cnt=0;emparejar(c-2,t,0,Z,[&](Pal&W0){auto qs=ventanas(W0,c);for(auto&q:qs){if((cnt++)%cada)continue;K.pares++;if(!ventanaCompat(W0,q,c)){K.malcompat++;continue;}
  Pal W1,W2;palabras(q,c,W1,W2);Disp C=bloques(W0);
  do{K.decis++;if(!abierta(C,W1,W2))registra(K,C,q,W0);}while(next_permutation(C.begin(),C.end()));}});}
static Clase&clase(int c,int t){Clase&K=CL[{c,t}];if(K.hecha)return K;K.hecha=true;
 if(c<6||2*t+2>c-2)return K;
 if(c<=8){directa(c,t,K,1);return K;}
 set<pair<u64,u32>> vistos;
 auto prueba=[&](const Disp&C,const Q&q){if(!vistos.insert({codC(C),codQ(q)}).second)return;K.candid++;
  Pal W0=palDe(C,c-2);if(W0.m[q.p]>=0||W0.m[q.x]>=0)return;
  if(!pasaHerencia(c,t,C,q,W0))return;
  Pal W1,W2;palabras(q,c,W1,W2);K.decis++;if(!abierta(C,W1,W2))registra(K,C,q,W0);};
 // punto 1 del Lema de generacion: insertar una letra suelta r en una cerrada con cima c-1
 {Clase&A=clase(c-1,t);for(auto&g:A.gr)for(auto&C0:g.S)for(int r=0;r<=c-3;r++){Q q{g.q.p+(g.q.p>=r),g.q.w+(g.q.w>=r),g.q.x+(g.q.x>=r),g.q.y+(g.q.y>=r)};
   Disp Cs;for(u32 b:C0)Cs.push_back(sube(b,r));for(size_t pos=0;pos<=Cs.size();pos++){Disp C=Cs;C.insert(C.begin()+pos,1u<<r);prueba(C,q);}}}
 // punto 2 del Lema de generacion: insertar un bloque de dos letras nuevas r1<r2 en una cerrada con cima c-2
 if(t>=1){Clase&B=clase(c-2,t-1);for(auto&g:B.gr)for(auto&C0:g.S)for(int r1=0;r1<=c-3;r1++)for(int r2=r1+1;r2<=c-3;r2++){
   auto up=[&](int v){v+=(v>=r1);v+=(v>=r2);return v;};Q q{up(g.q.p),up(g.q.w),up(g.q.x),up(g.q.y)};
   Disp Cs;for(u32 b:C0)Cs.push_back(sube(sube(b,r1),r2));for(size_t pos=0;pos<=Cs.size();pos++){Disp C=Cs;C.insert(C.begin()+pos,(1u<<r1)|(1u<<r2));prueba(C,q);}}}
 return K;}

// ======================= Parte 2: recorrido del caso B =======================
struct Exc{Pal V,W0;Q q;Disp D;};
struct Res{long ncand=0,nexc=0,ngen=0,npm=0,nquad=0,nU=0,nDp=0,natasc=0;map<string,long> razones;vector<string> ejSin,ejAt;
 long be_ok=0,be_mal=0,litDC=0,litDCmal=0,litW=0,litWmal=0;};
static long controlados=0,control_malos=0,usosAbierta=0;
static const long MUESTRA=1000;
// Recorre los grupos dados: fase 1 (excepciones de tres pasos) y fase 2 (cuatro pasos).
static Res barre(int c,const vector<Grupo>&grupos,bool controlBE,vector<Exc>*guarda){
 Res R;int m=c-3;
 struct Ent{size_t gi;Pal V;vector<Disp> D;};vector<Ent> lista;
 for(size_t gi=0;gi<grupos.size();gi++){const Grupo&g=grupos[gi];Pal W1,W2;palabras(g.q,c,W1,W2);
  unordered_set<u64> Sset;for(auto&C:g.S)Sset.insert(codC(C));
  auto abiertaC=[&](const Disp&C){if(Sset.count(codC(C)))return false;usosAbierta++;
    if(usosAbierta%MUESTRA==0){controlados++;if(!abierta(C,W1,W2))control_malos++;}return true;};
  auto blW0=bloques(g.W0);
  todos(m,[&](Pal&V){if(!compat(V,m,g.W0)||!compat(V,m,W1)||!compat(V,m,W2))return;
   auto blV=bloques(V);set<Disp> cand;
   for(auto&C:g.S){Pred Pr;Pr.pon(C,m,blV);auto f=[&]{cand.insert(Pr.P);};Pr.rec(0,0,f);}
   R.ncand+=cand.size();vector<Disp> exV;
   map<Disp,char> est;
   auto estado2=[&](const Disp&D)->int{auto it=est.find(D);if(it!=est.end())return it->second;Cont T;T.pon(D,m,blW0);bool alg=false;
     auto f=[&]{alg=true;return abiertaC(T.C);};int s=T.rec(0,0,f)?2:(alg?1:0);est[D]=(char)s;return s;};
   for(auto&D:cand){if(estado2(D)!=1)continue;
    // verificacion literal de D->C para toda continuacion de la excepcion
    {Cont T;T.pon(D,m,blW0);auto f=[&]{if(paso(D,T.C,1u<<m))R.litDC++;else R.litDCmal++;return false;};T.rec(0,0,f);}
    // letras sueltas de W0 fuera de {p,x}: G generica de D, V letra de la ventana, P en pareja de V,
    // X con D-z muerta, M la letra m
    string rz;bool gen=false;
    for(int z=0;z<=m;z++)if(g.W0.m[z]<0&&z!=g.q.p&&z!=g.q.x){char r;
     if(z==m)r='M';else if(z==g.q.w||z==g.q.y)r='V';else if(V.m[z]>=0)r='P';
     else{Paso PS;r=PS.hay(quitaD(D,z),bloques(quitaP(g.W0,z)),m-1)?'G':'X';}
     if(r=='G'){gen=true;
      if(controlBE){Q q2=quitaQ(g.q,z);Pal W12,W22;palabras(q2,c-1,W12,W22);int s=estado(quitaD(D,z),quitaP(g.W0,z),W12,W22);if(s==1)R.be_ok++;else R.be_mal++;}}
     rz+=r;}
    sort(rz.begin(),rz.end());if(rz.empty())rz="-";R.razones[rz]++;
    R.nexc++;R.ngen+=gen;R.npm+=(g.q.p==m);exV.push_back(D);
    if(guarda)guarda->push_back(Exc{V,g.W0,g.q,D});
    if(!gen&&R.ejSin.size()<4)R.ejSin.push_back("V="+V.s()+" W0="+g.W0.s()+" "+qs_(g.q)+" D="+ds(D)+" letras="+rz);}
   if(exV.empty())return;R.nquad++;lista.push_back(Ent{gi,V,exV});});}
 // fase 2: cuatro pasos
 for(auto&e:lista){const Grupo&g=grupos[e.gi];Pal W1,W2;palabras(g.q,c,W1,W2);const Pal&V=e.V;
  unordered_set<u64> Sset;for(auto&C:g.S)Sset.insert(codC(C));
  auto abiertaC=[&](const Disp&C){if(Sset.count(codC(C)))return false;usosAbierta++;
    if(usosAbierta%MUESTRA==0){controlados++;if(!abierta(C,W1,W2))control_malos++;}return true;};
  auto blW0=bloques(g.W0),blV=bloques(V);map<Disp,pair<char,Disp>> est;
  // estado con testigo: 2 y una continuacion C fuera de las cerradas
  auto estado2=[&](const Disp&D)->const pair<char,Disp>&{auto it=est.find(D);if(it!=est.end())return it->second;Cont T;T.pon(D,m,blW0);bool alg=false;Disp wit;
    auto f=[&]{alg=true;if(abiertaC(T.C)){wit=T.C;return true;}return false;};int s=T.rec(0,0,f)?2:(alg?1:0);return est[D]=make_pair((char)s,wit);};
  todos(m-1,[&](Pal&U){if(!compat(U,m-1,V)||!compat(U,m-1,g.W0)||!compat(U,m-1,W1)||!compat(U,m-1,W2))return;R.nU++;
   auto blU=bloques(U);set<Disp> vistos;
   for(auto&D:e.D){Pred Pr;Pr.pon(D,m-1,blU);
    auto f=[&]{if(!vistos.insert(Pr.P).second)return;R.nDp++;Cont T;T.pon(Pr.P,m-1,blV);bool ok=false;Disp D2,C2;
      auto h=[&]{const auto&s=estado2(T.C);if(s.first==2){ok=true;D2=T.C;C2=s.second;return true;}return false;};T.rec(0,0,h);
      if(ok){if(paso(Pr.P,D2,1u<<(m-1))&&paso(D2,C2,1u<<m))R.litW++;else R.litWmal++;}
      else{R.natasc++;if(R.ejAt.size()<4)R.ejAt.push_back("U="+U.s()+" V="+V.s()+" W0="+g.W0.s()+" "+qs_(g.q)+" D'="+ds(Pr.P));}};
    Pr.rec(0,0,f);}});}
 return R;}
static void imprime(const char*rot,int c,const Res&R,bool controlBE){
 printf("%s c=%d: predecesores_revisados=%ld excepciones=%ld con_generica=%ld sin_generica=%ld con_p=m=%ld cuaternas_con_excepcion=%ld\n",rot,c,R.ncand,R.nexc,R.ngen,R.nexc-R.ngen,R.npm,R.nquad);
 for(auto&p:R.razones)printf("  letras_sueltas_de_W0_fuera_de_{p,x} %s : %ld\n",p.first.c_str(),p.second);
 for(auto&s:R.ejSin)printf("  ejemplo_sin_generica: %s\n",s.c_str());
 if(controlBE)printf("  control_Lema_BE: D-z_excepcion_con_cima_%d=%ld otro_estado=%ld\n",c-1,R.be_ok,R.be_mal);
 printf("  verificacion_literal: D->C_de_excepciones=%ld fallidas=%ld ; testigos_D'->D2->C=%ld fallidos=%ld\n",R.litDC,R.litDCmal,R.litW,R.litWmal);
 printf("  cuatro_pasos: pares_(cuaterna,U)=%ld D'_revisadas=%ld D'_atascadas=%ld\n",R.nU,R.nDp,R.natasc);
 for(auto&s:R.ejAt)printf("  ejemplo_atascada: %s\n",s.c_str());}

// ======================= Parte 4: fuerza bruta de una D' =======================
static void fuerzaBruta(int c,const string&us,const string&vs,const string&w0s,Q q,const string&dps){
 Pal U=leePal(us,c-4),V=leePal(vs,c-3),W0=leePal(w0s,c-2);Disp Dp=leeD(dps);Pal W1,W2;palabras(q,c,W1,W2);
 bool comp=compat(U,c-4,V)&&compat(U,c-4,W0)&&compat(U,c-4,W1)&&compat(U,c-4,W2)&&compat(V,c-3,W0)&&compat(V,c-3,W1)&&compat(V,c-3,W2)&&ventanaCompat(W0,q,c);
 bool ventana=q.p>q.x&&q.p>q.y&&W0.m[q.p]<0&&W0.m[q.x]<0;
 Disp sd=Dp;sort(sd.begin(),sd.end());bool esDisp=(sd==bloques(U));
 long nD2=0,nViva=0,nCad=0,nC=0;vector<string> vivas;
 Disp D2=bloques(V);
 do{if(!paso(Dp,D2,1u<<(c-4)))continue;nD2++;bool viva=false,cad=false;string cs;
  Disp C=bloques(W0);
  do{if(!paso(D2,C,1u<<(c-3)))continue;viva=true;nC++;bool ab=abierta(C,W1,W2);if(ab)cad=true;cs+="\n      C="+ds(C)+(ab?" abierta":" cerrada");}while(next_permutation(C.begin(),C.end()));
  nViva+=viva;nCad+=cad;if(viva)vivas.push_back("    continuacion_viva D="+ds(D2)+cs);}while(next_permutation(D2.begin(),D2.end()));
 bool atasc=comp&&ventana&&esDisp&&nViva>0&&nCad==0;
 printf("  U=%s V=%s W0=%s %s D'=%s\n    compatibles=%d ventana=%d disposicion=%d continuaciones=%ld vivas=%ld con_cadena=%ld C_decididas=%ld => %s\n",
  U.s().c_str(),V.s().c_str(),W0.s().c_str(),qs_(q).c_str(),ds(Dp).c_str(),comp,ventana,esDisp,nD2,nViva,nCad,nC,atasc?"ATASCADA":"NO ATASCADA");
 for(auto&s:vivas)printf("%s\n",s.c_str());}

int main(int ac,char**av){initCnt(16);int CMAX=ac>1?atoi(av[1]):11;if(CMAX<10)CMAX=10;if(CMAX>11)CMAX=11;
 double t0=cpu(),u;
 printf("control_caso_b: cmax=%d muestra_de_abiertas=uno_de_cada_%ld\n",CMAX,MUESTRA);

 // ---------------- Parte 1
 printf("\n== Parte 1. Cerradas por el Lema de generacion, sin (F6) ==\n");u=cpu();
 for(int c=10;c<=CMAX;c++)clase(c,3);
 for(auto&kv:CL){Clase&K=kv.second;int c=kv.first.first,t=kv.first.second;if(!K.hecha||c<6||2*t+2>c-2)continue;size_t ns=0;for(auto&g:K.gr)ns+=g.S.size();
  printf("clase c=%d t=%d: modo=%s pares_(W0,q)_con_cerradas=%zu cerradas=%zu candidatas=%ld decisiones=%ld ventanas_incompatibles=%ld\n",c,t,c<=8?"directa":"generacion",K.gr.size(),ns,K.candid,K.decis,K.malcompat);}
 printf("procesador_de_las_clases=%.1fs\n",cpu()-u);
 {int val[3][3]={{9,2,1},{10,3,1},{11,3,50}};
  for(auto&v:val){int c=v[0],t=v[1];long cada=v[2];if(c>CMAX)continue;Clase D;double w=cpu();directa(c,t,D,cada);Clase&Kc=clase(c,t);
   long falt=0;for(auto&k:D.cer)if(!Kc.cer.count(k))falt++;
   printf("validacion c=%d t=%d: uno_de_cada=%ld pares_(W0,q)=%ld ventanas_incompatibles=%ld disposiciones_decididas=%ld cerradas_directas=%zu faltan_en_la_lista=%ld procesador=%.1fs\n",c,t,cada,D.pares,D.malcompat,D.decis,D.cer.size(),falt,cpu()-w);}}
 printf("procesador_parte_1=%.1fs\n",cpu()-u);fflush(stdout);

 // ---------------- Parte 2
 printf("\n== Parte 2. Caso B: excepciones de tres pasos, Lema BE y cuatro pasos ==\n");
 vector<Exc> ex10;
 for(int c=10;c<=CMAX;c++){u=cpu();Res R=barre(c,clase(c,3).gr,c==11,c==10?&ex10:nullptr);imprime("parte_2",c,R,c==11);printf("  procesador=%.1fs\n",cpu()-u);fflush(stdout);}

 // ---------------- Parte 3
 printf("\n== Parte 3. Intentos fallidos con c=10, sobre las excepciones de la parte 2 ==\n");u=cpu();
 {int c=10,m=7;
  // Intento 1: quitar una letra z de una pareja {z,z'} de W0 fuera de la ventana, con z suelta en V.
  long n1=0;map<int,long> e1;vector<string> ej1;
  for(auto&x:ex10){Pal W1,W2;palabras(x.q,c,W1,W2);
   for(int z=0;z<=m-1;z++){int z2=x.W0.m[z];if(z2<0||x.V.m[z]>=0||enVentana(x.q,z)||enVentana(x.q,z2))continue;n1++;
    Disp D2=quitaD(x.D,z);int s=estado(D2,quitaP(x.W0,z),quitaP(W1,z),quitaP(W2,z));e1[s]++;
    if(s==2&&ej1.size()<2)ej1.push_back("V="+x.V.s()+" W0="+x.W0.s()+" "+qs_(x.q)+" D="+ds(x.D)+" z="+to_string(z)+" D-z="+ds(D2)+" (cadena con cima 9)");}}
  printf("intento_1 (quitar una letra de pareja): pares_(excepcion,z)=%ld D-z_muerta=%ld D-z_excepcion=%ld D-z_con_cadena=%ld\n",n1,e1[0],e1[1],e1[2]);
  for(auto&s:ej1)printf("  contraejemplo: %s\n",s.c_str());
  // Intento 2: quitar una pareja {z,z'} de W0 fuera de la ventana, con z y z' sueltas en V.
  long n2=0,sin2=0;map<int,long> e2;vector<string> ej2;
  for(auto&x:ex10){Pal W1,W2;palabras(x.q,c,W1,W2);bool alguna=false;
   for(int z=0;z<=m-1;z++){int z2=x.W0.m[z];if(z2<=z||z2>m-1||x.V.m[z]>=0||x.V.m[z2]>=0||enVentana(x.q,z)||enVentana(x.q,z2))continue;alguna=true;n2++;
    Disp D2=quitaD(quitaD(x.D,z2),z);Pal W02=quitaP(quitaP(x.W0,z2),z);int s=estado(D2,W02,quitaP(quitaP(W1,z2),z),quitaP(quitaP(W2,z2),z));e2[s]++;
    if(s==2&&ej2.size()<2)ej2.push_back("V="+x.V.s()+" W0="+x.W0.s()+" "+qs_(x.q)+" D="+ds(x.D)+" {z,z'}={"+to_string(z)+","+to_string(z2)+"} D-z-z'="+ds(D2)+" W0'="+W02.s()+" (cadena con cima 8)");}
   if(!alguna)sin2++;}
  printf("intento_2 (quitar una pareja): pares_(excepcion,pareja)=%ld D-z-z'_muerta=%ld D-z-z'_excepcion=%ld D-z-z'_con_cadena=%ld excepciones_sin_pareja_asi=%ld\n",n2,e2[0],e2[1],e2[2],sin2);
  for(auto&s:ej2)printf("  contraejemplo: %s\n",s.c_str());
  // Intentos 3 y 4: reemplazo comun. Para la excepcion D y cada U compatible, las D2 con cadena de tres
  // pasos tales que todo predecesor D' de D en U cumple D'->D2. Universal: lo mismo en toda U.
  map<tuple<u64,u64,u32>,vector<size_t>> porQ;for(size_t i=0;i<ex10.size();i++)porQ[make_tuple(codW(ex10[i].V),codW(ex10[i].W0),codQ(ex10[i].q))].push_back(i);
  long nDU=0,nDUsin=0,nsin=0,ncon=0;map<int,long> mov;vector<string> ejCon,ejSin;
  for(auto&kv:porQ){const Exc&x0=ex10[kv.second[0]];Pal W1,W2;palabras(x0.q,c,W1,W2);auto blV=bloques(x0.V);
   map<Disp,int> st;auto est=[&](const Disp&D){auto it=st.find(D);if(it!=st.end())return it->second;int s=estado(D,x0.W0,W1,W2);st[D]=s;return s;};
   vector<Pal> Us;todos(m-1,[&](Pal&U){if(compat(U,m-1,x0.V)&&compat(U,m-1,x0.W0)&&compat(U,m-1,W1)&&compat(U,m-1,W2))Us.push_back(U);});
   for(size_t i:kv.second){const Disp&D=ex10[i].D;set<Disp> tw;bool primero=true,algunUsin=false;
    for(auto&U:Us){Pred Pr;Pr.pon(D,m-1,bloques(U));set<Disp> twU;bool primU=true;
     auto f=[&]{set<Disp> s;Cont T;auto h=[&]{if(est(T.C)==2)s.insert(T.C);return false;};T.pon(Pr.P,m-1,blV);T.rec(0,0,h);
      if(primU){twU=s;primU=false;}else{set<Disp> r;for(auto&d:twU)if(s.count(d))r.insert(d);twU.swap(r);}};
     Pr.rec(0,0,f);if(primU)continue;
     nDU++;if(twU.empty()){nDUsin++;algunUsin=true;}
     if(primero){tw=twU;primero=false;}else{set<Disp> r;for(auto&d:tw)if(twU.count(d))r.insert(d);tw.swap(r);}}
    if(tw.empty()){nsin++;if(ejSin.size()<2)ejSin.push_back("V="+x0.V.s()+" W0="+x0.W0.s()+" "+qs_(x0.q)+" D="+ds(D)+(algunUsin?" (sin reemplazo en alguna U)":""));}
    else{ncon++;int best=99;vector<Disp> bd;  // bd: todos los reemplazos a la distancia minima, en orden
     for(auto&d:tw){int k=0;for(size_t j=0;j<D.size();j++)k+=d[j]!=D[j];if(k<best){best=k;bd.clear();}if(k==best)bd.push_back(d);}mov[best]++;
     if(ejCon.size()<2){string s;for(auto&d:bd)s+=" | "+ds(d);
      ejCon.push_back("V="+x0.V.s()+" W0="+x0.W0.s()+" "+qs_(x0.q)+" D="+ds(D)+" reemplazos_mas_cercanos="+to_string(bd.size())+":"+s.substr(2));}}}}
  printf("intento_3 (reemplazo universal): excepciones=%zu con_reemplazo=%ld sin_reemplazo=%ld\n",ex10.size(),ncon,nsin);
  for(auto&p:mov)printf("  bloques_fuera_de_lugar_en_los_reemplazos_mas_cercanos=%d : %ld\n",p.first,p.second);
  for(auto&s:ejCon)printf("  ejemplo_con_reemplazo: %s\n",s.c_str());
  for(auto&s:ejSin)printf("  contraejemplo: %s\n",s.c_str());
  printf("intento_4 (reemplazo por U): pares_(excepcion,U)_con_predecesores=%ld sin_reemplazo_en_esa_U=%ld\n",nDU,nDUsin);}
 printf("procesador_parte_3=%.1fs\n",cpu()-u);fflush(stdout);

 // ---------------- Parte 4
 printf("\n== Parte 4. c=12 con cuatro parejas ==\n");u=cpu();
 {int c=12;Q q{9,6,7,8};string w0s="{0,5}{1,2}{3,4}{6,8}";
  printf("fuerza_bruta: toda disposicion de V y de W0 con la transicion literal; cada C con el motor\n");
  fuerzaBruta(c,"-","{0,7}{2,5}{3,8}",w0s,q,"5 4 1 3 0 2 6 7");
  fuerzaBruta(c,"-","{0,8}{1,5}{2,7}",w0s,q,"1 2 3 5 4 6 0 7");
  printf("procesador_fuerza_bruta=%.1fs\n",cpu()-u);fflush(stdout);
  // un par (W0,q) completo: decide toda C de W0 con el motor y recorre toda V y toda U compatibles
  double w=cpu();Grupo G;G.W0=leePal(w0s,c-2);G.q=q;Pal W1,W2;palabras(q,c,W1,W2);long nd=0;Disp C=bloques(G.W0);
  do{nd++;if(!abierta(C,W1,W2))G.S.push_back(C);}while(next_permutation(C.begin(),C.end()));
  printf("par_completo W0=%s %s ventana_compatible=%d disposiciones_decididas=%ld cerradas=%zu\n",G.W0.s().c_str(),qs_(q).c_str(),(int)ventanaCompat(G.W0,q,c),nd,G.S.size());
  for(auto&Cc:G.S)printf("  cerrada: %s\n",ds(Cc).c_str());
  // la clase (12,4) por el Lema de generacion; comparacion con la decision directa de este par
  {double w2=cpu();Clase&K12=clase(12,4);size_t ns=0;for(auto&g:K12.gr)ns+=g.S.size();
   printf("clase c=12 t=4: modo=generacion pares_(W0,q)_con_cerradas=%zu cerradas=%zu candidatas=%ld decisiones=%ld procesador=%.1fs\n",K12.gr.size(),ns,K12.candid,K12.decis,cpu()-w2);
   auto it=K12.idx.find(make_pair(codW(G.W0),codQ(q)));set<u64> a,b;for(auto&Cc:G.S)a.insert(codC(Cc));if(it!=K12.idx.end())for(auto&Cc:K12.gr[it->second].S)b.insert(codC(Cc));
   printf("par_completo_contra_la_clase: directas=%zu en_la_clase=%zu coinciden=%d\n",a.size(),b.size(),(int)(a==b));}
  Res R=barre(c,vector<Grupo>{G},false,nullptr);imprime("par_completo",c,R,false);printf("  procesador=%.1fs\n",cpu()-w);}
 printf("procesador_parte_4=%.1fs\n",cpu()-u);

 printf("\n== Resumen de controles ==\n");
 printf("abiertas_por_muestra: probadas=%ld no_abiertas=%ld\n",controlados,control_malos);
 printf("decisiones_del_motor=%ld cadenas_halladas_y_verificadas=%ld fallidas=%ld\n",decisiones,verificadas,malverif);
 printf("procesador_total=%.1fs\n",cpu()-t0);
}
