// control_sin_genericas.cpp
// Control de CASO_B_SIN_GENERICAS.md (la familia sin genericas del caso B).
// 24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningun humano reviso este programa.
// No hay prueba general. Tiene revision independiente por IA (REVISION_CASO_B_SIN_GENERICAS.md), con hallazgos aplicados.
//
// Es determinista: las cuentas no dependen de la corrida. Los tiempos si.
// Compilar: c++ -O2 -std=c++17 -o control_sin_genericas control_sin_genericas.cpp
// Correr todo: ./control_sin_genericas > sin_genericas.log
// La parte 6 corre en dos procesos. El segundo recorre la mitad de los pares y el primero imprime su salida.
// Pruebas: "corto" omite la parte 6; "lista" lista los 90 pares con c=12; "par i" recorre solo el par i;
// "sin6" corre solo la parte 6, sin los pares con x=6; "parte2" corre solo la parte 2.
//
// Partes:
//   1. Autopruebas: el Lema de las letras vecinas y la transicion rapida contra la literal.
//   2. Base del Lema de la forma: toda C de todo par con c=8 y c=10. Reciproca sin motor: toda C de las listas.
//   3. c=12: toda C de los 90 pares con ventana alta y {w,y} en pareja; una muestra de pares sin lista.
//   4. c=10: excepciones, cuatro pasos y las mediciones de los intentos fallidos.
//   5. Ejemplos de los intentos fallidos, verificados.
//   6. c=12: excepciones, cuatro y cinco pasos en los 90 pares, con las mismas mediciones.
//   7. Resumen de controles.
//
// Notacion: cima c, m=c-3, n=c-2, g=c-1. T=W_{c-5}, U=W_{c-4}, V=W_{c-3}, W0=W_{c-2}, W1=W_{c-1}={p,n},
// W2=W_c={x,n}{y,g}{p,w}. Una disposicion es una lista de bloques; un bloque es una mascara de una o dos
// letras. La ventana es q=(p,w,x,y). Un par es (W0,q). Una cuaterna es (V,W0,q).
// La lista de un par es la lista predicha de la nota: vacia salvo con ventana alta y {w,y} en pareja.
//
// Las lineas que siguen, hasta codC inclusive, son copia sin cambios de control_caso_b.cpp
// (lineas 28 a 154 y 157): el orden de Gale, el motor de cadenas, la transicion literal (paso),
// los enumeradores Cont, Pred y Paso, la compatibilidad, la ventana y quitar letras.
// Lo nuevo empieza en "Herramientas de esta nota".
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
static u64 codC(const Disp&C){u64 e=0;int k=0;u64 junta=0;for(u32 b:C){int a=__builtin_ctz(b),bb=31-__builtin_clz(b);e|=(u64)a<<(4*k);k++;if(a!=bb){junta|=1ull<<k;e|=(u64)bb<<(4*k);k++;}}return e|junta<<44|(u64)k<<58;}

// ======================= Herramientas de esta nota =======================
#include <sys/resource.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

// Inversa de codC.
static void decodEn(u64 k,Disp&D){int n=(int)(k>>58);u64 j=k>>44;D.clear();
 for(int i=0;i<n;i++){u32 a=(u32)(k>>(4*i))&15u;if(i+1<n&&(j>>(i+1)&1)){u32 b=(u32)(k>>(4*(i+1)))&15u;D.push_back(1u<<a|1u<<b);i++;}else D.push_back(1u<<a);}}
// Transicion rapida. Es la transicion literal con los servidores indexados por tamano. Un servidor de un
// prefijo de tamano s tiene tamano s (caso i) o s+1 (caso ii). Los prefijos de E tienen tamanos distintos.
// La parte 1 la compara con paso().
static bool pasoR(const Disp&D,const Disp&E,u32 g){u32 por[40];bool hay[40];memset(hay,0,sizeof hay);
 u32 a=0;int s=0;hay[0]=true;por[0]=0;for(u32 b:E){a|=b;s+=__builtin_popcount(b);hay[s]=true;por[s]=a;}
 u32 p=0;int k=0;
 for(size_t i=0;i<=D.size();i++){if(!((hay[k]&&gale(p,por[k]))||(hay[k+1]&&gale(por[k+1],p|g))))return false;
  if(i<D.size()){p|=D[i];k+=__builtin_popcount(D[i]);}}
 return true;}
static u32 permuta(u32 b,int a,int c2){u32 r=b&~((1u<<a)|(1u<<c2));if(b>>a&1)r|=1u<<c2;if(b>>c2&1)r|=1u<<a;return r;}
static Disp permutaD(const Disp&D,int a,int b){Disp r;for(u32 x:D)r.push_back(permuta(x,a,b));return r;}
static Pal permutaP(const Pal&W,int a,int b){Pal R;R.n=W.n;for(int i=0;i<W.n;i++)if(W.m[i]>i){int s=i,t=W.m[i];if(s==a)s=b;else if(s==b)s=a;if(t==a)t=b;else if(t==b)t=a;R.par(s,t);}return R;}
static Q quitaQ2(const Q&q,int a,int b){return quitaQ(quitaQ(q,b),a);}
// Ventana alta: p=c-3 y {x,w,y}={c-6,c-5,c-4}.
static bool ventanaAlta(const Q&q,int c){if(q.p!=c-3)return false;int s[3]={q.x,q.w,q.y};sort(s,s+3);return s[0]==c-6&&s[1]==c-5&&s[2]==c-4;}
// Parejas de afuera: parejas de W0 sin letras de la ventana.
static vector<u32> deAfuera(const Pal&W0,const Q&q){vector<u32> r;for(int i=0;i<W0.n;i++)if(W0.m[i]>i&&!enVentana(q,i)&&!enVentana(q,W0.m[i]))r.push_back(1u<<i|1u<<W0.m[i]);return r;}
// Lista predicha: [w y] x Pi p y [w y] x Pi' p B para todo orden Pi de las parejas de afuera (B es la ultima
// de Pi y Pi' es Pi sin B), y sus inversas. Vacia si la ventana no es alta o si {w,y} no es pareja de W0.
static vector<Disp> listaPredicha(const Pal&W0,const Q&q,int c){vector<Disp> r;if(!ventanaAlta(q,c)||W0.m[q.w]!=q.y)return r;
 vector<u32> P=deAfuera(W0,q);sort(P.begin(),P.end());u32 wy=1u<<q.w|1u<<q.y,X=1u<<q.x,Pp=1u<<q.p;
 do{Disp a{wy,X};for(u32 b:P)a.push_back(b);a.push_back(Pp);r.push_back(a);
  if(!P.empty()){Disp b2{wy,X};for(size_t i=0;i+1<P.size();i++)b2.push_back(P[i]);b2.push_back(Pp);b2.push_back(P.back());r.push_back(b2);}
 }while(next_permutation(P.begin(),P.end()));
 size_t n=r.size();for(size_t i=0;i<n;i++)r.push_back(Disp(r[i].rbegin(),r[i].rend()));return r;}
// Un par con su lista; S tiene los codigos de la lista, ordenados.
struct Par{Pal W0;Q q;vector<Disp> L;vector<u64> S;};
static Par hazPar(const Pal&W0,const Q&q,int c){Par P{W0,q,listaPredicha(W0,q,c),{}};for(auto&C:P.L)P.S.push_back(codC(C));
 sort(P.S.begin(),P.S.end());P.S.erase(unique(P.S.begin(),P.S.end()),P.S.end());return P;}
// Los pares de la familia con lista no vacia, en el orden de enumeracion.
static vector<Par> paresConLista(int c,long&pares,long&incomp){vector<Par> r;int t=(c-4)/2;Pal Z;pares=0;incomp=0;
 emparejar(c-2,t,0,Z,[&](Pal&W0){for(auto&q:ventanas(W0,c)){pares++;if(!ventanaCompat(W0,q,c)){incomp++;continue;}Par P=hazPar(W0,q,c);if(!P.L.empty())r.push_back(P);}});
 return r;}
static bool enLista(const vector<u64>&S,const Disp&C){return binary_search(S.begin(),S.end(),codC(C));}
// Tabla de dispersion de codigo a estado (el codigo 0 no ocurre).
struct MapaC{vector<u64> k;vector<char> v;size_t n=0,mask=0;
 MapaC(){init(12);}
 void init(int b){k.assign((size_t)1<<b,0);v.assign((size_t)1<<b,0);mask=((size_t)1<<b)-1;n=0;}
 static size_t hs(u64 x){x^=x>>33;x*=0xff51afd7ed558ccdull;x^=x>>33;return (size_t)x;}
 bool get(u64 x,char&r)const{size_t h=hs(x)&mask;while(k[h]){if(k[h]==x){r=v[h];return true;}h=(h+1)&mask;}return false;}
 void put(u64 x,char r){if(2*(n+1)>mask+1)crece();size_t h=hs(x)&mask;while(k[h]){if(k[h]==x){v[h]=r;return;}h=(h+1)&mask;}k[h]=x;v[h]=r;n++;}
 void crece(){vector<u64> k0;vector<char> v0;k0.swap(k);v0.swap(v);int b=__builtin_ctzll((u64)mask+1)+1;init(b);for(size_t i=0;i<k0.size();i++)if(k0[i])put(k0[i],v0[i]);}
};
// Cadena C->B->E hallada por el motor y verificada con la transicion literal.
static bool cadenaCBE(const Disp&C,const Pal&W1,const Pal&W2,string&out){
 if(!abierta(C,W1,W2)){out="sin_cadena";return false;}
 Disp B,E;u32 a=0;for(size_t i=K.pb.size();i--;){B.push_back(K.pb[i]&~a);a=K.pb[i];}
 a=0;for(size_t i=K.pe.size();i--;){E.push_back(K.pe[i]&~a);a=K.pe[i];}
 u32 full=(1u<<W2.n)-1;if(a!=full)E.push_back(full&~a);
 bool v=paso(C,B,1u<<(W1.n-1))&&paso(B,E,1u<<(W2.n-1));out="B="+ds(B)+" E="+ds(E)+(v?" (verificada)":" (FALLA)");return v;}
// Cadena de tres pasos desde D (letras 0..c-4) en el par (W0,q): primera continuacion C abierta.
static bool cadena3(const Disp&D,const Pal&W0,const Q&q,int c,string&out){Pal W1,W2;palabras(q,c,W1,W2);Cont T;T.pon(D,c-3,bloques(W0));bool ok=false;out="sin_cadena_de_tres_pasos";
 auto f=[&]{if(!paso(D,T.C,1u<<(c-3)))return false;string o;if(cadenaCBE(T.C,W1,W2,o)){out="C="+ds(T.C)+" "+o;ok=(o.find("FALLA")==string::npos);return true;}return false;};T.rec(0,0,f);return ok;}

// ======================= Parte 1: autopruebas =======================
static u64 semilla=88172645463325252ull;
static u32 rnd32(){semilla^=semilla<<13;semilla^=semilla>>7;semilla^=semilla<<17;return (u32)semilla;}
// Disposicion al azar con letras 0..nl-1 y a lo sumo npar parejas; 'forzado' es un bloque de dos letras fijo (0 si no hay).
static Disp dispAzar(int nl,int npar,u32 forzado){vector<int> L(nl);for(int i=0;i<nl;i++)L[i]=i;for(int i=nl-1;i>0;i--)swap(L[i],L[rnd32()%(i+1)]);
 vector<u32> bl;vector<char> usado(nl,0);if(forzado){bl.push_back(forzado);for(int i=0;i<nl;i++)if(forzado>>i&1)usado[i]=1;}
 int pares=0;for(int i=0;i<nl;i++){if(usado[L[i]])continue;usado[L[i]]=1;
  if(pares<npar&&i+1<nl&&!usado[L[i+1]]&&rnd32()%2){usado[L[i+1]]=1;bl.push_back(1u<<L[i]|1u<<L[i+1]);pares++;i++;}else bl.push_back(1u<<L[i]);}
 for(int i=(int)bl.size()-1;i>0;i--)swap(bl[i],bl[rnd32()%(i+1)]);return bl;}
static void parte1(){
 printf("== Parte 1: autopruebas\n");
 // Lema de las letras vecinas. D tiene letras 0..k-1 y C letras 0..k; la letra nueva es k; u+1<k.
 long n[2]={0,0},ig[2]={0,0},con[2]={0,0};
 for(int it=0;it<2000000;it++){int k=4+rnd32()%7;int u=rnd32()%(k-1);u32 blk=1u<<u|1u<<(u+1);int pt=it%2;
  if(pt==0){Disp C=dispAzar(k+1,rnd32()%3,blk);Disp D=dispAzar(k,rnd32()%3,0);bool a=paso(D,C,1u<<k),b=paso(permutaD(D,u,u+1),C,1u<<k);n[0]++;ig[0]+=(a==b);con[0]+=a;}
  else{Disp D=dispAzar(k,rnd32()%3,blk);Disp C=dispAzar(k+1,rnd32()%3,0);bool a=paso(D,C,1u<<k),b=paso(D,permutaD(C,u,u+1),1u<<k);n[1]++;ig[1]+=(a==b);con[1]+=a;}}
 printf("letras_vecinas punto_1 (u y u+1 en un bloque de C): pruebas=%ld coinciden=%ld con_transicion=%ld\n",n[0],ig[0],con[0]);
 printf("letras_vecinas punto_2 (u y u+1 en un bloque de D): pruebas=%ld coinciden=%ld con_transicion=%ld\n",n[1],ig[1],con[1]);
 // Transicion rapida contra la literal: pares al azar y continuaciones halladas por Cont.
 long nr=0,igr=0,conr=0;
 for(int it=0;it<1000000;it++){int k=3+rnd32()%9;Disp D=dispAzar(k,rnd32()%4,0);Disp E=dispAzar(k+1,rnd32()%4,0);bool a=paso(D,E,1u<<k),b=pasoR(D,E,1u<<k);nr++;igr+=(a==b);conr+=a;}
 for(int it=0;it<300000;it++){int k=3+rnd32()%9;Disp D=dispAzar(k,rnd32()%4,0);Disp E0=dispAzar(k+1,rnd32()%4,0);vector<u32> bl=E0;sort(bl.begin(),bl.end());
  Cont T;T.pon(D,k,bl);int vistas=0;auto f=[&]{bool a=paso(D,T.C,1u<<k),b=pasoR(D,T.C,1u<<k);nr++;igr+=(a==b);conr+=a;return ++vistas>=3;};T.rec(0,0,f);}
 printf("transicion_rapida_contra_literal: pruebas=%ld coinciden=%ld con_transicion=%ld\n",nr,igr,conr);}

// ======================= Parte 2: base del Lema de la forma =======================
static void reciprocaSinMotor();   // al final de la parte 2; definida en la parte 5
static void parte2(){
 printf("== Parte 2: base del Lema de la forma (toda C de todo par)\n");
 for(int c:{8,10}){int t=(c-4)/2;long pares=0,incomp=0,conLista=0,decid=0,cerr=0,conCerr=0,fuera=0,listaAb=0,abFuera=0,iguales=0;long v0=verificadas,m0=malverif;double t0=cpu();Pal Z;
  emparejar(c-2,t,0,Z,[&](Pal&W0){for(auto&q:ventanas(W0,c)){pares++;if(!ventanaCompat(W0,q,c)){incomp++;continue;}
    Pal W1,W2;palabras(q,c,W1,W2);Par P=hazPar(W0,q,c);if(!P.L.empty())conLista++;set<u64> cer;Disp C=bloques(W0);
    do{decid++;bool ab=abierta(C,W1,W2);bool en=enLista(P.S,C);if(!ab){cer.insert(codC(C));if(!en)fuera++;}else{if(en)listaAb++;else abFuera++;}}while(next_permutation(C.begin(),C.end()));
    cerr+=cer.size();if(!cer.empty())conCerr++;if(cer==set<u64>(P.S.begin(),P.S.end()))iguales++;
    if(c==8&&!cer.empty())printf("  c=8 par_con_cerradas: W0=%s %s cerradas=%zu ventana_alta=%d {w,y}_en_pareja=%d\n",W0.s().c_str(),qs_(q).c_str(),cer.size(),(int)ventanaAlta(q,c),(int)(W0.m[q.w]==q.y));}});
  printf("base c=%d: pares=%ld ventanas_incompatibles=%ld pares_con_lista=%ld C_decididas=%ld cerradas=%ld pares_con_cerradas=%ld cerradas_fuera_de_la_lista=%ld C_de_la_lista_abiertas=%ld C_fuera_de_la_lista_abiertas=%ld pares_con_cerradas_iguales_a_la_lista=%ld cadenas_verificadas=%ld fallidas=%ld procesador=%.1fs\n",
   c,pares,incomp,conLista,decid,cerr,conCerr,fuera,listaAb,abFuera,iguales,verificadas-v0,malverif-m0,cpu()-t0);}
 reciprocaSinMotor();
 fflush(stdout);}

// ======================= Parte 3: c=12, los 90 pares =======================
// Muestra de pares sin lista con c=12: uno de cada 'cada', en el orden de enumeracion.
static void muestraSinLista(int c,long cada){int t=(c-4)/2;Pal Z;long idx=0,np=0,decid=0,cerr=0;long v0=verificadas,m0=malverif;double t0=cpu();
 emparejar(c-2,t,0,Z,[&](Pal&W0){for(auto&q:ventanas(W0,c)){if(!ventanaCompat(W0,q,c))continue;if(!listaPredicha(W0,q,c).empty())continue;if((idx++)%cada)continue;np++;
   Pal W1,W2;palabras(q,c,W1,W2);Disp C=bloques(W0);do{decid++;if(!abierta(C,W1,W2))cerr++;}while(next_permutation(C.begin(),C.end()));}});
 printf("muestra de pares sin lista c=%d: uno_de_cada=%ld pares_sin_lista=%ld pares_revisados=%ld C_decididas=%ld cerradas=%ld cadenas_verificadas=%ld fallidas=%ld procesador=%.1fs\n",c,cada,idx,np,decid,cerr,verificadas-v0,malverif-m0,cpu()-t0);}
static void parte3(const vector<Par>&P12,long pares,long incomp){
 printf("== Parte 3: c=12, pares con ventana alta y {w,y} en pareja\n");
 int porX[3]={0,0,0};for(auto&P:P12)porX[P.q.x-6]++;
 printf("c=12: pares=%ld ventanas_incompatibles=%ld pares_con_lista=%zu (x=6: %d, x=7: %d, x=8: %d) C_por_lista=%zu\n",pares,incomp,P12.size(),porX[0],porX[1],porX[2],P12.empty()?(size_t)0:P12[0].S.size());
 long decid=0,cerr=0,fuera=0,listaAb=0,abFuera=0,iguales=0;long v0=verificadas,m0=malverif;double t0=cpu();
 for(auto&P:P12){Pal W1,W2;palabras(P.q,12,W1,W2);Disp C=bloques(P.W0);set<u64> cer;
  do{decid++;bool ab=abierta(C,W1,W2);bool en=enLista(P.S,C);if(!ab){cer.insert(codC(C));if(!en)fuera++;}else{if(en)listaAb++;else abFuera++;}}while(next_permutation(C.begin(),C.end()));
  cerr+=cer.size();if(cer==set<u64>(P.S.begin(),P.S.end()))iguales++;}
 printf("toda C de los %zu pares: C_decididas=%ld cerradas=%ld cerradas_fuera_de_la_lista=%ld C_de_la_lista_abiertas=%ld C_fuera_de_la_lista_abiertas=%ld pares_con_cerradas_iguales_a_la_lista=%ld cadenas_verificadas=%ld fallidas=%ld procesador=%.1fs\n",
  P12.size(),decid,cerr,fuera,listaAb,abFuera,iguales,verificadas-v0,malverif-m0,cpu()-t0);
 muestraSinLista(12,100);
 fflush(stdout);}

// ======================= Recorrido de un par (partes 4 y 6) =======================
enum{T_PARES,T_CAND,T_EXC,T_PM,T_WMY,T_CUAT,T_U,T_DP,T_AT,T_U5,T_T,T_DPP,T_AT5,T_SIMPLE,T_OTRA,T_HPAR,
 T_LDC,T_LDCM,T_LRE,T_LREM,T_LES,T_LESM,T_LW,T_LWM,T_L5,T_L5M,T_INC,
 T_M1N,T_M1E0,T_M1E1,T_M1E2,T_M1A0,T_M1A1,T_M1A2,T_M1A3,T_M1L,T_M1LM,
 T_M2N,T_M2R0,T_M2R1,T_M2R2,T_M2L,T_M2LM,T_M4N,T_M4SI,
 T_NC0,T_PV0=T_NC0+16,T_AU0=T_PV0+5,T_AV0=T_AU0+5,T_N=T_AV0+5};
struct Tot{long v[T_N];Tot(){memset(v,0,sizeof v);}void suma(const Tot&o){for(int i=0;i<T_N;i++)v[i]+=o.v[i];}};
static string ejSinSalida;   // primera D'' sin salida simple, con su salida y su cadena
static string ejAtascada;    // primera D' atascada
static vector<u64> bufCand,bufDp;
static void recorre(int c,const Par&P,Tot&R){
 int m=c-3;Pal W1,W2;palabras(P.q,c,W1,W2);const Pal&W0=P.W0;const Q&q=P.q;auto blW0=bloques(W0);
 R.v[T_PARES]++;
 // Los pares de abajo, al quitar cada pareja de afuera (intento de bajar por una pareja de afuera).
 struct Baja{int z,z2;Pal W0b;Q qb;vector<u64> Sb;vector<u32> blb;};vector<Baja> bajas;
 for(u32 f:deAfuera(W0,q)){Baja b;b.z=__builtin_ctz(f);b.z2=31-__builtin_clz(f);b.W0b=quitaP(quitaP(W0,b.z2),b.z);b.qb=quitaQ2(q,b.z,b.z2);
  b.Sb=hazPar(b.W0b,b.qb,c-2).S;b.blb=bloques(b.W0b);bajas.push_back(b);}
 // Lista del par con w e y cambiadas (Corolario de la simetria).
 Q qs{q.p,q.y,q.x,q.w};vector<u64> Ss=hazPar(W0,qs,c).S;
 // Estado frente a una lista: 0 muerta, 1 toda continuacion en la lista, 2 alguna fuera (testigo verificado).
 auto estadoCon=[&](const Disp&D,int mm,const vector<u32>&bl,const vector<u64>&SS,long&lit,long&litm)->int{Cont T;T.pon(D,mm,bl);bool alg=false;Disp wit;
   auto f=[&]{alg=true;if(!enLista(SS,T.C)){wit=T.C;return true;}return false;};
   if(T.rec(0,0,f)){if(pasoR(D,wit,1u<<mm)){lit++;return 2;}litm++;return 1;}return alg?1:0;};
 // ---- Fase 1: excepciones (predecesores de la lista con toda continuacion en la lista)
 struct Cu{Pal V;vector<Disp> D;};vector<Cu> cuats;
 Cont T1;Disp Dd;
 todos(m,[&](Pal&V){if(!compat(V,m,W0)||!compat(V,m,W1)||!compat(V,m,W2))return;
  auto blV=bloques(V);vector<u64>&cand=bufCand;cand.clear();
  for(auto&C:P.L){Pred Pr;Pr.pon(C,m,blV);auto f=[&]{cand.push_back(codC(Pr.P));};Pr.rec(0,0,f);}
  sort(cand.begin(),cand.end());cand.erase(unique(cand.begin(),cand.end()),cand.end());R.v[T_CAND]+=cand.size();
  Cu cu{V,{}};
  for(u64 k:cand){decodEn(k,Dd);T1.pon(Dd,m,blW0);long nc=0;bool ab=false;Disp wit;
   auto f=[&]{nc++;if(!enLista(P.S,T1.C)){ab=true;wit=T1.C;return true;}return false;};T1.rec(0,0,f);
   if(ab){if(pasoR(Dd,wit,1u<<m))R.v[T_LRE]++;else R.v[T_LREM]++;continue;}
   if(nc==0){R.v[T_INC]++;continue;}
   {Cont T2;T2.pon(Dd,m,blW0);auto f2=[&]{if(paso(Dd,T2.C,1u<<m))R.v[T_LDC]++;else R.v[T_LDCM]++;return false;};T2.rec(0,0,f2);}
   R.v[T_EXC]++;R.v[T_PM]+=(q.p==m);R.v[T_WMY]+=(q.w<q.y);R.v[T_NC0+min(nc,15L)]++;R.v[T_PV0+min(V.k(),4)]++;
   cu.D.push_back(Dd);
   int a1=0;for(auto&b:bajas){Disp D2=quitaD(quitaD(Dd,b.z2),b.z);int s=estadoCon(D2,m-2,b.blb,b.Sb,R.v[T_M1L],R.v[T_M1LM]);R.v[T_M1N]++;R.v[T_M1E0+s]++;if(s==1)a1++;}
   if(!bajas.empty())R.v[T_M1A0+min(a1,3)]++;
   {long d1=0,d2=0;int s=estadoCon(permutaD(Dd,q.w,q.y),m,blW0,Ss,d1,d2);R.v[T_M4N]++;if(s==1)R.v[T_M4SI]++;}}
  if(!cu.D.empty())cuats.push_back(cu);});
 R.v[T_CUAT]+=cuats.size();
 // ---- Fase 2: cuatro pasos (D' atascadas) y cinco pasos
 for(auto&cu:cuats){const Pal&V=cu.V;auto blV=bloques(V);MapaC est;Cont TE;
  // estado2: 2 si alguna continuacion en W0 esta fuera de la lista (testigo verificado); 1 viva; 0 muerta.
  auto estado2=[&](const Disp&Dt)->char{u64 k=codC(Dt);char s;if(est.get(k,s))return s;
    TE.pon(Dt,m,blW0);bool alg=false;Disp wit;auto f=[&]{alg=true;if(!enLista(P.S,TE.C)){wit=TE.C;return true;}return false;};
    if(TE.rec(0,0,f)){if(pasoR(Dt,wit,1u<<m)){R.v[T_LES]++;s=2;}else{R.v[T_LESM]++;s=1;}}else s=alg?1:0;
    est.put(k,s);return s;};
  todos(m-1,[&](Pal&U){if(!compat(U,m-1,V)||!compat(U,m-1,W0)||!compat(U,m-1,W1)||!compat(U,m-1,W2))return;R.v[T_U]++;
   auto blU=bloques(U);vector<u64>&dp=bufDp;dp.clear();Pred Pr;
   for(auto&D:cu.D){Pr.pon(D,m-1,blU);auto f=[&]{dp.push_back(codC(Pr.P));};Pr.rec(0,0,f);}
   sort(dp.begin(),dp.end());dp.erase(unique(dp.begin(),dp.end()),dp.end());R.v[T_DP]+=dp.size();
   vector<Disp> atU;Cont TB;Disp Dp;
   for(u64 k:dp){decodEn(k,Dp);TB.pon(Dp,m-1,blV);
    auto h=[&]{if(estado2(TB.C)==2){if(pasoR(Dp,TB.C,1u<<(m-1)))return true;R.v[T_LWM]++;}return false;};
    if(TB.rec(0,0,h)){R.v[T_LW]++;continue;}
    R.v[T_AT]++;atU.push_back(Dp);R.v[T_AU0+min(U.k(),4)]++;R.v[T_AV0+min(V.k(),4)]++;
    if(ejAtascada.empty())ejAtascada="U="+U.s()+" V="+V.s()+" W0="+W0.s()+" "+qs_(q)+" D'="+ds(Dp);
    // bajar la atascada por cada pareja de afuera: mejor estado de sus continuaciones con cima c-2
    for(auto&b:bajas){Disp Dp2=quitaD(quitaD(Dp,b.z2),b.z);Pal V2=quitaP(quitaP(V,b.z2),b.z);Cont T3;T3.pon(Dp2,m-3,bloques(V2));int mejor=0;
     auto h3=[&]{int s=estadoCon(T3.C,m-2,b.blb,b.Sb,R.v[T_M2L],R.v[T_M2LM]);if(s>mejor)mejor=s;return s==2;};T3.rec(0,0,h3);R.v[T_M2N]++;R.v[T_M2R0+mejor]++;}}
   if(atU.empty())return;
   // ---- cinco pasos: predecesores D'' de las atascadas en toda T compatible
   R.v[T_U5]++;int h=m-2;unordered_map<u64,char> bM;Cont TBu;
   auto buena=[&](const Disp&X)->bool{u64 k=codC(X);auto it=bM.find(k);if(it!=bM.end())return it->second;
     TBu.pon(X,m-1,blV);auto hh=[&]{if(estado2(TBu.C)==2){if(pasoR(X,TBu.C,1u<<(m-1)))return true;R.v[T_LWM]++;}return false;};
     bool r=TBu.rec(0,0,hh);bM[k]=r;return r;};
   for(auto&a:atU)bM[codC(a)]=0;
   todos(h,[&](Pal&T5){if(!compat(T5,h,U)||!compat(T5,h,V)||!compat(T5,h,W0)||!compat(T5,h,W1)||!compat(T5,h,W2))return;R.v[T_T]++;
    auto blT=bloques(T5);unordered_set<u64> vis5;vector<u64> l5;Pred P5;
    for(auto&a:atU){P5.pon(a,h,blT);auto f5=[&]{u64 k=codC(P5.P);if(vis5.insert(k).second)l5.push_back(k);};P5.rec(0,0,f5);}
    R.v[T_DPP]+=l5.size();Disp Dpp;
    for(u64 k5:l5){decodEn(k5,Dpp);bool simple=false;
     // salida simple: para alguna atascada D' con D''->D', mover solo la letra h en D' da una salida
     if(U.m[h]<0){for(size_t ai=0;ai<atU.size()&&!simple;ai++){const Disp&A=atU[ai];if(!pasoR(Dpp,A,1u<<h))continue;
        Disp r;for(u32 b:A)if(b!=(1u<<h))r.push_back(b);
        for(size_t j=0;j<=r.size()&&!simple;j++){Disp cd=r;cd.insert(cd.begin()+j,1u<<h);if(cd==A)continue;if(pasoR(Dpp,cd,1u<<h)&&buena(cd))simple=true;}}}
     else R.v[T_HPAR]++;
     if(simple){R.v[T_SIMPLE]++;R.v[T_L5]++;continue;}
     // otra salida: cualquier continuacion con cadena de cuatro pasos
     Disp sal;bool alg=false;{Cont T4;T4.pon(Dpp,h,blU);auto h4=[&]{if(buena(T4.C)){if(pasoR(Dpp,T4.C,1u<<h)){sal=T4.C;return true;}R.v[T_L5M]++;}return false;};alg=T4.rec(0,0,h4);}
     if(alg){R.v[T_OTRA]++;R.v[T_L5]++;
      if(ejSinSalida.empty()&&U.m[h]<0){string at;for(auto&A:atU)if(pasoR(Dpp,A,1u<<h))at+=" ["+ds(A)+"]";
       Cont T6;T6.pon(sal,m-1,blV);string ch;Disp Dt;auto h6=[&]{if(estado2(T6.C)!=2)return false;string o;if(!cadena3(T6.C,W0,q,c,o))return false;ch=o;Dt=T6.C;return true;};T6.rec(0,0,h6);
       ejSinSalida="T="+T5.s()+" U="+U.s()+" V="+V.s()+" W0="+W0.s()+" "+qs_(q)+" D''="+ds(Dpp)+" ; atascadas_con_D''->D':"+at+" ; salida D~'="+ds(sal)+" (D''->D~' "+to_string((int)paso(Dpp,sal,1u<<h))+") D="+ds(Dt)+" (D~'->D "+to_string((int)paso(sal,Dt,1u<<(m-1)))+") "+ch;}
      continue;}
     R.v[T_AT5]++;printf("  ATASCADA_DE_CINCO_PASOS: T=%s U=%s V=%s W0=%s %s D''=%s\n",T5.s().c_str(),U.s().c_str(),V.s().c_str(),W0.s().c_str(),qs_(q).c_str(),ds(Dpp).c_str());}});});}}

static const char* NOMBRE_T(int i){static char b[64];
 static const char*N[]={"pares","predecesores_revisados","excepciones","excepciones_con_p=m","excepciones_con_w<y","cuaternas_con_excepcion","pares_(cuaterna,U)","D'_revisadas","D'_atascadas",
  "pares_(cuaterna,U)_con_atascada","ternas_(cuaterna,U,T)","D''_revisadas","atascadas_de_cinco_pasos","D''_con_salida_simple","D''_con_otra_salida","D''_con_c-5_en_pareja_en_U",
  "lit_D->C_de_excepciones","lit_D->C_fallidas","lit_testigo_de_no_excepcion","lit_testigo_de_no_excepcion_fallido","lit_testigo_D->C_abierta","lit_testigo_D->C_fallido","lit_testigo_D'->D","lit_testigo_D'->D_fallido","lit_testigo_D''","lit_testigo_D''_fallido","inconsistencias",
  "bajar_excepcion_pares","bajar_excepcion_muerta","bajar_excepcion_excepcion","bajar_excepcion_con_cadena","excepciones_sin_bajada_a_excepcion","excepciones_con_1_bajada_a_excepcion","excepciones_con_2_bajadas_a_excepcion","excepciones_con_3_bajadas_a_excepcion","lit_bajar_excepcion","lit_bajar_excepcion_fallido",
  "bajar_atascada_pares","bajar_atascada_sin_cadena_de_dos_pasos","bajar_atascada_atascada","bajar_atascada_con_cadena_de_cuatro_pasos","lit_bajar_atascada","lit_bajar_atascada_fallido","simetria_excepciones","simetria_siguen_excepcion"};
 if(i<T_NC0)return N[i];
 if(i<T_PV0){snprintf(b,64,"excepciones_con_%d_continuaciones",i-T_NC0);return b;}
 if(i<T_AU0){snprintf(b,64,"excepciones_con_V_de_%d_parejas",i-T_PV0);return b;}
 if(i<T_AV0){snprintf(b,64,"atascadas_con_U_de_%d_parejas",i-T_AU0);return b;}
 snprintf(b,64,"atascadas_con_V_de_%d_parejas",i-T_AV0);return b;}
static void imprimeTot(const char*rot,const Tot&R){printf("%s:",rot);for(int i=0;i<T_N;i++)if(R.v[i]||i<T_NC0)printf(" %s=%ld",NOMBRE_T(i),R.v[i]);printf("\n");}
static void lineaPar(int idx,int c,const Par&P,const Tot&d,double seg){
 printf("  par %d: W0=%s %s x=%d excepciones=%ld cuaternas=%ld D'_revisadas=%ld atascadas=%ld D''_revisadas=%ld atascadas_de_cinco_pasos=%ld salida_simple=%ld otra_salida=%ld procesador=%.1fs\n",
  idx,P.W0.s().c_str(),qs_(P.q).c_str(),P.q.x,d.v[T_EXC],d.v[T_CUAT],d.v[T_DP],d.v[T_AT],d.v[T_DPP],d.v[T_AT5],d.v[T_SIMPLE],d.v[T_OTRA],seg);fflush(stdout);}
static Tot resta(const Tot&a,const Tot&b){Tot r;for(int i=0;i<T_N;i++)r.v[i]=a.v[i]-b.v[i];return r;}

static Tot G10,G12;   // totales de las partes 4 y 6, para el resumen
// ======================= Parte 4: c=10 =======================
static void parte4(){
 printf("== Parte 4: c=10, recorrido de los pares con lista\n");long pares,incomp;vector<Par> P10=paresConLista(10,pares,incomp);Tot R;
 for(size_t i=0;i<P10.size();i++){Tot a=R;double u=cpu();recorre(10,P10[i],R);lineaPar((int)i,10,P10[i],resta(R,a),cpu()-u);}
 imprimeTot("c=10 total",R);G10=R;fflush(stdout);}

// ======================= Parte 5: ejemplos verificados =======================
// Decision sin motor: C es cerrada si ninguna B de W1 con C->B tiene continuacion en W2.
// Recorre toda B de W1 con la transicion rapida; la continuacion de B la decide el paso con memoria (Paso).
static bool cerradaSinMotor(const Disp&C,const Pal&W1,const Pal&W2,long&nB){nB=0;Disp B=bloques(W1);Paso PS;auto bl2=bloques(W2);
 do{if(!pasoR(C,B,1u<<(W1.n-1)))continue;nB++;if(PS.hay(B,bl2,W2.n-1))return false;}while(next_permutation(B.begin(),B.end()));
 return true;}
// Reciproca del Lema de la forma con c=8 y c=10: toda C de las listas, decidida sin motor.
static void reciprocaSinMotor(){
 for(int c:{8,10}){long pares,incomp;vector<Par> PP=paresConLista(c,pares,incomp);long nC=0,cer=0,ab=0,nBt=0;double t0=cpu();
  for(auto&P:PP){Pal W1,W2;palabras(P.q,c,W1,W2);for(auto&C:P.L){nC++;long nB;if(cerradaSinMotor(C,W1,W2,nB))cer++;else ab++;nBt+=nB;}}
  printf("reciproca_sin_motor c=%d: pares_con_lista=%zu C_de_la_lista=%ld cerradas_sin_motor=%ld abiertas_sin_motor=%ld B_con_C->B=%ld procesador=%.1fs\n",c,PP.size(),nC,cer,ab,nBt,cpu()-t0);}}
// Fuerza bruta de una D' (adaptada de control_caso_b.cpp, parte 4: agrega la decision sin motor de cada C cerrada).
static void fuerzaBruta(int c,const string&us,const string&vs,const string&w0s,Q q,const string&dps){
 Pal U=leePal(us,c-4),V=leePal(vs,c-3),W0=leePal(w0s,c-2);Disp Dp=leeD(dps);Pal W1,W2;palabras(q,c,W1,W2);
 bool comp=compat(U,c-4,V)&&compat(U,c-4,W0)&&compat(U,c-4,W1)&&compat(U,c-4,W2)&&compat(V,c-3,W0)&&compat(V,c-3,W1)&&compat(V,c-3,W2)&&ventanaCompat(W0,q,c);
 bool ventana=q.p>q.x&&q.p>q.y&&W0.m[q.p]<0&&W0.m[q.x]<0;
 Disp sd=Dp;sort(sd.begin(),sd.end());bool esDisp=(sd==bloques(U));
 long nD2=0,nViva=0,nCad=0,nC=0;vector<string> vivas;
 Disp D2=bloques(V);
 do{if(!paso(Dp,D2,1u<<(c-4)))continue;nD2++;bool viva=false,cad=false;string cs;
  Disp C=bloques(W0);
  do{if(!paso(D2,C,1u<<(c-3)))continue;viva=true;nC++;bool ab=abierta(C,W1,W2);if(ab)cad=true;cs+="\n      C="+ds(C)+(ab?" abierta":" cerrada");
   if(!ab){long nB;bool ce=cerradaSinMotor(C,W1,W2,nB);cs+=string(" ; sin_motor: ")+(ce?"cerrada":"ABIERTA")+" (B_con_C->B="+to_string(nB)+")";}}while(next_permutation(C.begin(),C.end()));
  nViva+=viva;nCad+=cad;if(viva)vivas.push_back("    continuacion_viva D="+ds(D2)+cs);}while(next_permutation(D2.begin(),D2.end()));
 bool atasc=comp&&ventana&&esDisp&&nViva>0&&nCad==0;
 printf("  U=%s V=%s W0=%s %s D'=%s\n    compatibles=%d ventana=%d disposicion=%d continuaciones=%ld vivas=%ld con_cadena=%ld C_decididas=%ld => %s\n",
  U.s().c_str(),V.s().c_str(),W0.s().c_str(),qs_(q).c_str(),ds(Dp).c_str(),comp,ventana,esDisp,nD2,nViva,nCad,nC,atasc?"ATASCADA":"NO ATASCADA");
 for(auto&s:vivas)printf("%s\n",s.c_str());}
// Estado de D (de V) por fuerza bruta: toda C de W0 con la transicion literal; cada C decidida con el motor.
// Con sinMotor, cada C cerrada para el motor se decide tambien sin motor.
static int estadoFB(const Disp&D,const Pal&W0,const Q&q,int c,string&det,bool sinMotor=false){Pal W1,W2;palabras(q,c,W1,W2);Disp C=bloques(W0);long nc=0,nab=0;det="";
 do{if(!paso(D,C,1u<<(c-3)))continue;nc++;bool ab=abierta(C,W1,W2);nab+=ab;det+="\n      C="+ds(C)+(ab?" abierta":" cerrada");
  if(!ab&&sinMotor){long nB;bool ce=cerradaSinMotor(C,W1,W2,nB);det+=string(" ; sin_motor: ")+(ce?"cerrada":"ABIERTA")+" (B_con_C->B="+to_string(nB)+")";}}while(next_permutation(C.begin(),C.end()));
 return nc==0?0:(nab?2:1);}
static void parte5(){
 printf("== Parte 5: ejemplos de los intentos fallidos, verificados\n");
 // Intento 1: quitar el punto c-1. Toda C de la lista tiene continuacion en W'={x,n}{p,w}.
 for(int c:{10,12}){long pares,incomp;vector<Par> PP=paresConLista(c,pares,incomp);long nC=0,conE=0,lit=0;
  for(auto&P:PP){Pal Wp;Wp.n=c-1;Wp.par(P.q.x,c-2);Wp.par(P.q.p,P.q.w);auto bl=bloques(Wp);
   for(auto&C:P.L){nC++;Cont T;T.pon(C,c-2,bl);Disp E;auto f=[&]{E=T.C;return true;};if(T.rec(0,0,f)){conE++;if(paso(C,E,1u<<(c-2)))lit++;}}}
  printf("quitar_el_punto_c-1 c=%d: C_de_la_lista=%ld con_continuacion_en_W'=%ld verificadas_literal=%ld\n",c,nC,conE,lit);}
 {int c=10;Q q{7,5,4,6};Pal W0=leePal("{0,1}{2,3}{5,6}",8);Disp C=leeD("[5 6] 4 [0 1] [2 3] 7");Pal W1,W2;palabras(q,c,W1,W2);
  Pal Wp;Wp.n=9;Wp.par(4,8);Wp.par(5,7);Disp E=leeD("[5 7] 6 [4 8] 0 1 2 3");Disp es=E;sort(es.begin(),es.end());
  // C cerrada por fuerza bruta: toda B de W1 con C->B, y toda E de W2 con B->E (transicion rapida)
  long nB=0,nBE=0;Disp B=bloques(W1);
  do{if(!pasoR(C,B,1u<<(c-2)))continue;nB++;Disp E2=bloques(W2);bool hay=false;do{if(pasoR(B,E2,1u<<(c-1))){hay=true;break;}}while(next_permutation(E2.begin(),E2.end()));nBE+=hay;}while(next_permutation(B.begin(),B.end()));
  printf("  ejemplo: W0=%s %s C=%s en_la_lista=%d cerrada_con_el_motor=%d ; fuerza_bruta: B_con_C->B=%ld de_ellas_con_continuacion_en_W2=%ld ; W'=%s E'=%s disposicion=%d transicion_literal=%d\n",
   W0.s().c_str(),qs_(q).c_str(),ds(C).c_str(),(int)enLista(hazPar(W0,q,c).S,C),(int)!abierta(C,W1,W2),nB,nBE,Wp.s().c_str(),ds(E).c_str(),(int)(es==bloques(Wp)),(int)paso(C,E,1u<<8));}
 // Intento 2: bajar una excepcion por una pareja de afuera, c=12.
 {int c=12;Pal V=leePal("{0,4}{1,7}",9),W0=leePal("{0,1}{2,3}{4,5}{6,8}",10);Q q{9,6,7,8};Disp D=leeD("[0 4] 2 [1 7] 6 3 8 5");Pal W1,W2;palabras(q,c,W1,W2);string det;
  bool comp=compat(V,9,W0)&&compat(V,9,W1)&&compat(V,9,W2)&&ventanaCompat(W0,q,c);int s=estadoFB(D,W0,q,c,det,true);
  printf("bajar_por_una_pareja_de_afuera ejemplo: V=%s W0=%s %s D=%s compatibles=%d estado_por_fuerza_bruta=%d (0 muerta, 1 excepcion, 2 con cadena)%s\n",V.s().c_str(),W0.s().c_str(),qs_(q).c_str(),ds(D).c_str(),(int)comp,s,det.c_str());
  int prs[3][2]={{0,1},{2,3},{4,5}};
  for(auto&pz:prs){int z=pz[0],z2=pz[1];Disp D2=quitaD(quitaD(D,z2),z);Pal W02=quitaP(quitaP(W0,z2),z),V2=quitaP(quitaP(V,z2),z);Q q2=quitaQ2(q,z,z2);string d2;int s2=estadoFB(D2,W02,q2,c-2,d2);string ch;if(s2==2)cadena3(D2,W02,q2,c-2,ch);
   printf("  quitar {%d,%d}: V'=%s W0'=%s %s D-z-z'=%s estado_por_fuerza_bruta=%d %s\n",z,z2,V2.s().c_str(),W02.s().c_str(),qs_(q2).c_str(),ds(D2).c_str(),s2,ch.c_str());}}
 // Intento 2, con atascadas: la D' atascada del ejemplo, por fuerza bruta; quitar {0,5} da una D' con cadena de cuatro pasos.
 {int c=12;printf("bajar_una_atascada ejemplo, fuerza bruta de la D':\n");fuerzaBruta(c,"-","{0,8}{2,5}{3,7}","{0,5}{1,2}{3,4}{6,8}",Q{9,6,7,8},"2 3 4 5 1 0 6 7");
  Pal V=leePal("{0,8}{2,5}{3,7}",9),W0=leePal("{0,5}{1,2}{3,4}{6,8}",10);Q q{9,6,7,8};Disp Dp=leeD("2 3 4 5 1 0 6 7");
  int z=0,z2=5;Disp Dp2=quitaD(quitaD(Dp,z2),z);Pal V2=quitaP(quitaP(V,z2),z),W02=quitaP(quitaP(W0,z2),z);Q q2=quitaQ2(q,z,z2);
  Cont T;T.pon(Dp2,c-2-4,bloques(V2));string ch;Disp D2;auto f=[&]{string o;if(!paso(Dp2,T.C,1u<<(c-2-4)))return false;if(cadena3(T.C,W02,q2,c-2,o)){ch=o;D2=T.C;return true;}return false;};T.rec(0,0,f);
  printf("  quitar {0,5}: V'=%s W0'=%s %s D'-z-z'=%s continuacion D=%s transicion_literal=%d %s\n",V2.s().c_str(),W02.s().c_str(),qs_(q2).c_str(),ds(Dp2).c_str(),ds(D2).c_str(),(int)paso(Dp2,D2,1u<<(c-2-4)),ch.c_str());}
 // Intento 3: la simetria con x=c-5. La excepcion del intento 2 gana cadena al cambiar w por y.
 {int c=12;Pal V=leePal("{0,4}{1,7}",9),W0=leePal("{0,1}{2,3}{4,5}{6,8}",10);Q q{9,6,7,8};Disp D=leeD("[0 4] 2 [1 7] 6 3 8 5");
  Disp Ds=permutaD(D,6,8);Pal Vs=permutaP(V,6,8);Q qs{9,8,7,6};Pal W1s,W2s;palabras(qs,c,W1s,W2s);bool comp=compat(Vs,9,W0)&&compat(Vs,9,W1s)&&compat(Vs,9,W2s);string ch;cadena3(Ds,W0,qs,c,ch);
  printf("simetria_con_x=c-5 ejemplo: D=%s %s -> V'=%s D'=%s %s compatibles=%d : %s\n",ds(D).c_str(),qs_(q).c_str(),Vs.s().c_str(),ds(Ds).c_str(),qs_(qs).c_str(),(int)comp,ch.c_str());}
 fflush(stdout);}

// ======================= Parte 6: c=12 =======================
static const int NX=3;
static double segProc2=0;
static void corrida(const vector<Par>&P12,const vector<int>&orden,const vector<int>&comp,Tot*Rx,double&seg){
 double u0=cpu();Tot dPrev;int aPrev=-1;
 for(size_t i=0;i<orden.size();i++){int a=orden[i];Tot*R=&Rx[P12[a].q.x-6];Tot ant=*R;double u=cpu();recorre(12,P12[a],*R);Tot d=resta(*R,ant);lineaPar(a,12,P12[a],d,cpu()-u);
  if(aPrev>=0&&comp[a]==aPrev)printf("  companeros %d y %d: W0=%s x=%d excepciones=%ld y %ld atascadas=%ld y %ld\n",aPrev,a,P12[a].W0.s().c_str(),P12[a].q.x,dPrev.v[T_EXC],d.v[T_EXC],dPrev.v[T_AT],d.v[T_AT]);
  dPrev=d;aPrev=a;}
 seg=cpu()-u0;}
static void parte6(const vector<Par>&P12){
 printf("== Parte 6: c=12, recorrido de los %zu pares con lista\n",P12.size());
 // companero: mismo W0, w e y cambiadas
 int n=(int)P12.size();vector<int> comp(n,-1);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(j!=i&&P12[j].W0.s()==P12[i].W0.s()&&P12[j].q.p==P12[i].q.p&&P12[j].q.x==P12[i].q.x&&P12[j].q.w==P12[i].q.y&&P12[j].q.y==P12[i].q.w)comp[i]=j;
 // reparto por parejas de companeros: con x=6 alternan empezando por el segundo proceso; las demas, por el primero
 vector<int> o1,o2;int k6=0,ko=0;
 for(int i=0;i<n;i++){if(comp[i]<0){o1.push_back(i);continue;}if(comp[i]<i)continue;bool alProc2=(P12[i].q.x==6)?(k6++%2==0):(ko++%2==1);
  auto&o=alProc2?o2:o1;o.push_back(i);o.push_back(comp[i]);}
 printf("reparto: proceso_1=%zu pares proceso_2=%zu pares\n",o1.size(),o2.size());fflush(stdout);
 Tot R1[NX],R2[NX];double seg1=0,seg2=0;long dec2=0,ver2=0,verm2=0;string salida2;bool dos=false;
 FILE*tmp=tmpfile();int fdt=tmp?fileno(tmp):-1;pid_t pid=-1;
 if(fdt>=0){fflush(stdout);pid=fork();}
 if(pid==0){dup2(fdt,1);
  printf("-- proceso 2\n");ejSinSalida="";ejAtascada="";long d0=decisiones,v0=verificadas,m0=malverif;double s;corrida(P12,o2,comp,R2,s);
  if(!ejAtascada.empty())printf("  primera_atascada: %s\n",ejAtascada.c_str());
  if(!ejSinSalida.empty())printf("  ejemplo_sin_salida_simple: %s\n",ejSinSalida.c_str());
  for(int x=0;x<NX;x++){printf("TOTALES_PROCESO_2 x=%d",x+6);for(int i=0;i<T_N;i++)printf(" %ld",R2[x].v[i]);printf("\n");}
  printf("MOTOR_PROCESO_2 %ld %ld %ld %.3f\n",decisiones-d0,verificadas-v0,malverif-m0,s);fflush(stdout);_exit(0);}
 if(pid<0){o1.insert(o1.end(),o2.begin(),o2.end());o2.clear();printf("(sin segundo proceso: el primero recorre todo)\n");}
 printf("-- proceso 1\n");ejSinSalida="";ejAtascada="";corrida(P12,o1,comp,R1,seg1);
 if(!ejAtascada.empty())printf("  primera_atascada: %s\n",ejAtascada.c_str());
 if(!ejSinSalida.empty())printf("  ejemplo_sin_salida_simple: %s\n",ejSinSalida.c_str());
 fflush(stdout);
 double segHijo=0;
 if(pid>0){int st;waitpid(pid,&st,0);struct rusage ru;getrusage(RUSAGE_CHILDREN,&ru);segHijo=ru.ru_utime.tv_sec+ru.ru_utime.tv_usec/1e6+ru.ru_stime.tv_sec+ru.ru_stime.tv_usec/1e6;
  lseek(fdt,0,SEEK_SET);char buf[65536];ssize_t r;while((r=read(fdt,buf,sizeof buf))>0)salida2.append(buf,(size_t)r);
  fwrite(salida2.data(),1,salida2.size(),stdout);dos=true;
  // leer los totales del proceso 2
  stringstream ss(salida2);string lin;
  while(getline(ss,lin)){if(lin.rfind("TOTALES_PROCESO_2",0)==0){int x;stringstream ls(lin);string tok;ls>>tok>>tok;x=atoi(tok.c_str()+2)-6;for(int i=0;i<T_N;i++)ls>>R2[x].v[i];}
   if(lin.rfind("MOTOR_PROCESO_2",0)==0){stringstream ls(lin);string tok;ls>>tok>>dec2>>ver2>>verm2>>seg2;}}
  if(!WIFEXITED(st)||WEXITSTATUS(st)!=0)printf("AVISO: el proceso 2 no termino bien\n");}
 if(tmp)fclose(tmp);
 printf("-- totales de la parte 6 (procesos 1 y 2)\n");
 Tot G;for(int x=0;x<NX;x++){Tot t=R1[x];t.suma(R2[x]);char rot[64];snprintf(rot,64,"c=12 x=%d",x+6);imprimeTot(rot,t);G.suma(t);}
 imprimeTot("c=12 total",G);G12=G;
 segProc2=segHijo;
 printf("procesador_parte_6: proceso_1=%.1fs proceso_2=%.1fs (segun el proceso 2) %.1fs (segun el sistema)\n",seg1,seg2,segHijo);
 printf("motor_proceso_2: decisiones=%ld cadenas_verificadas=%ld fallidas=%ld segundo_proceso=%d\n",dec2,ver2,verm2,(int)dos);
 fflush(stdout);}

// ======================= main =======================
int main(int ac,char**av){initCnt(16);double t0=cpu();string modo=ac>1?av[1]:"";
 printf("control_sin_genericas: control de CASO_B_SIN_GENERICAS.md\n");fflush(stdout);
 long pares12,incomp12;vector<Par> P12=paresConLista(12,pares12,incomp12);
 if(modo=="lista"){for(size_t i=0;i<P12.size();i++)printf("par %zu: W0=%s %s x=%d\n",i,P12[i].W0.s().c_str(),qs_(P12[i].q).c_str(),P12[i].q.x);return 0;}
 if(modo=="par"&&ac>2){int i=atoi(av[2]);Tot R;double u=cpu();recorre(12,P12[i],R);lineaPar(i,12,P12[i],R,cpu()-u);imprimeTot("par",R);
  if(!ejSinSalida.empty())printf("  ejemplo_sin_salida_simple: %s\n",ejSinSalida.c_str());return 0;}
 if(modo=="sin6"){vector<Par> Q12;for(auto&P:P12)if(P.q.x!=6)Q12.push_back(P);parte6(Q12);return 0;}
 if(modo=="parte2"){parte2();return 0;}
 parte1();parte2();parte3(P12,pares12,incomp12);parte4();parte5();
 if(modo!="corto")parte6(P12);
 printf("== Parte 7: resumen\n");
 printf("motor_proceso_1: decisiones=%ld cadenas_halladas_y_verificadas=%ld fallidas=%ld\n",decisiones,verificadas,malverif);
 {const int F[]={T_LDCM,T_LREM,T_LESM,T_LWM,T_L5M,T_M1LM,T_M2LM};long fal=0,ok=0;const int O[]={T_LDC,T_LRE,T_LES,T_LW,T_L5,T_M1L,T_M2L};
  for(int i:F)fal+=G10.v[i]+G12.v[i];for(int i:O)ok+=G10.v[i]+G12.v[i];
  printf("verificaciones_literales_partes_4_y_6: hechas=%ld fallidas=%ld inconsistencias=%ld atascadas_de_cinco_pasos=%ld\n",ok,fal,G10.v[T_INC]+G12.v[T_INC],G10.v[T_AT5]+G12.v[T_AT5]);}
 double s1=cpu()-t0;printf("procesador: proceso_1=%.1fs proceso_2=%.1fs total=%.1fs\n",s1,segProc2,s1+segProc2);
 return 0;}
