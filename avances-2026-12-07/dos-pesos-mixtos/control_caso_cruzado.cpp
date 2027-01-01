// control_caso_cruzado.cpp
// Claude Opus (Anthropic), a pedido de Alan Daitch. Ningun humano reviso este programa.
//
// Que hace: reproduce las cifras de CASO_CRUZADO_TRES_TERNAS.md. Es determinista.
//   Parte 1. Ventanas finales cruzadas: 1572 ventanas, 20 con falla, 1808 listas. Compara el patron del parrafo 2.
//   Parte 2. Cerradas con c<=8, con genericas y con parejas en W_{c-2}.
//   Parte 3. Lema A: cerradas de las familias 9 y 10 con parejas en W_{c-2}.
//   Parte 4. Proposicion I, con c=6 a 9.
//   Parte 5. Listas ordenadas en las familias 9 y 10 (redundante).
//   Parte 6. Bases del Lema C, con una y con dos parejas en W_{c-2}.
//   Parte 7. Tres pasos, recorrido completo de la familia 6 con c=6 a 10: las 600 excepciones.
//   Parte 8. Sistemas de 11 puntos con las palabras altas de las excepciones.
//   Parte 9. Ejemplos escritos en la nota, por fuerza bruta con la definicion literal.
// Compilar: c++ -O2 -std=c++17 -o control_caso_cruzado control_caso_cruzado.cpp
// Usar: ./control_caso_cruzado            (todo, de 10 a 15 minutos)
//       ./control_caso_cruzado 1 4 9      (solo esas partes; la 8 corre tambien la 7)
//
// Modelo: orden por peso puro y pila de un lado. Una mascara es un conjunto de letras.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <map>
#include <set>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32;
struct Cnt{u64 a,b;};
static vector<Cnt> CN;
static void initCnt(int bits){CN.resize(1u<<bits);for(u32 m=0;m<(1u<<bits);m++){u64 w[2]={0,0};int k=0;for(int t=15;t>=0;t--){if(m>>t&1)k++;w[t/8]|=(u64)k<<(8*(t%8));}CN[m]={w[0],w[1]};}}
static const u64 HI=0x8080808080808080ull;
static inline bool gale(u32 x,u32 y){const Cnt&X=CN[x],&Y=CN[y];return (((Y.a|HI)-X.a)&((Y.b|HI)-X.b)&HI)==HI;}
struct Pal{int n; signed char m[16];Pal(){n=0;memset(m,-1,16);} void par(int a,int b){m[a]=b;m[b]=a;}
 string s()const{string r;char t[16];for(int i=0;i<n;i++)if(m[i]>i){snprintf(t,16,"{%d,%d}",i,m[i]);r+=t;}return r.empty()?"-":r;}
 int k()const{int r=0;for(int i=0;i<n;i++)r+=m[i]>i;return r;}};
typedef vector<u32> Disp; // bloques como mascaras
static string ds(const Disp&D){string r;char t[16];for(u32 b:D){if(!r.empty())r+=" ";int x=__builtin_ctz(b);int y=31-__builtin_clz(b);if(x==y)snprintf(t,16,"%d",x);else snprintf(t,16,"[%d %d]",x,y);r+=t;}return r;}
struct Vis{vector<u64> t;vector<u32> e;u32 ep=0;u64 mask;size_t cnt=0;Vis(int b=20){t.resize(1u<<b);e.assign(1u<<b,0);mask=(1u<<b)-1;}
 void clear(){ep++;cnt=0;} bool add(u64 k){u64 h=(k*0x9E3779B97F4A7C15ull)>>30&mask;while(e[h]==ep){if(t[h]==k)return false;h=(h+1)&mask;}e[h]=ep;t[h]=k;if(++cnt>mask*3/4){puts("tabla llena");exit(1);}return true;}};
// Cadena C->B->E. W1 tiene c-1 letras, W2 tiene c.
struct Cadena{
 Vis vis;const Pal*W1,*W2;int c;u32 pc[17];bool cc[17];u32 n,g,full1;
 vector<u32> pb,pe; // testigo (prefijos al reves)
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
  bool cut=(t==s); // t es corte de B si t==s; si t==s+1<ns no lo es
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
// Un paso, literal: D->E con letra nueva g
static bool paso(const Disp&D,const Disp&E,u32 g){vector<u32> q{0};for(u32 b:E)q.push_back(q.back()|b);u32 p=0;for(size_t i=0;i<=D.size();i++){bool ok=false;int k=__builtin_popcount(p);for(u32 v:q){int l=__builtin_popcount(v);if((l==k&&gale(p,v))||(l==k+1&&gale(v,p|g)))ok=true;}if(!ok)return false;if(i<D.size())p|=D[i];}return true;}
static vector<u32> bloques(const Pal&W){vector<u32> r;for(int i=0;i<W.n;i++)if(W.m[i]<0)r.push_back(1u<<i);else if(W.m[i]>i)r.push_back(1u<<i|1u<<W.m[i]);sort(r.begin(),r.end());return r;}
static bool cruzadas(const Pal&W){vector<pair<int,int>>p;for(int i=0;i<W.n;i++)if(W.m[i]>i)p.push_back({i,W.m[i]});for(auto&a:p)for(auto&b:p)if(a.second<b.first)return false;return true;}
static bool compat12(const Pal&W1,const Pal&W2){int c=W2.n;for(int i=0;i<c-1;i++)if(W1.m[i]>=0){if(W2.m[i]==W1.m[i])return false;if(W2.m[i]==c-1)return false;}return true;}
// W0 con c-2 letras
static bool compat0(const Pal&W0,const Pal&W1,const Pal&W2){int n=W0.n;for(int i=0;i<n;i++)if(W0.m[i]>=0){if(W1.m[i]==W0.m[i]||W2.m[i]==W0.m[i]||W1.m[i]==n||W2.m[i]==n)return false;}return true;}
static void emparejar(int n,int k,int desde,Pal&W,const function<void(Pal&)>&f){W.n=n;if(k==0){f(W);return;}for(int a=desde;a<n;a++)if(W.m[a]<0)for(int b=a+1;b<n;b++)if(W.m[b]<0){W.par(a,b);emparejar(n,k-1,a+1,W,f);W.m[a]=W.m[b]=-1;}}

static Cadena K;
static long verificadas=0,malverif=0;
// Decide si C es abierta. Si halla cadena, la verifica con la transicion literal.
static bool abierta(const Disp&C,const Pal&W1,const Pal&W2){
 if(!K.tiene(C,W1,W2))return false;
 Disp B,E;u32 a=0;for(size_t i=K.pb.size();i--;){B.push_back(K.pb[i]&~a);a=K.pb[i];}
 a=0;for(size_t i=K.pe.size();i--;){E.push_back(K.pe[i]&~a);a=K.pe[i];}
 u32 full=(1u<<W2.n)-1;if(a!=full)E.push_back(full&~a);
 Disp b1=B,e1=E;sort(b1.begin(),b1.end());sort(e1.begin(),e1.end());
 verificadas++;if(b1!=bloques(W1)||e1!=bloques(W2)||!paso(C,B,1u<<(W1.n-1))||!paso(B,E,1u<<(W2.n-1)))malverif++;
 return true;}
static vector<Disp> todas(const Pal&W){vector<Disp>r;auto b=bloques(W);do r.push_back(b);while(next_permutation(b.begin(),b.end()));return r;}
struct Final{int c;Pal W1,W2;vector<int> C;};
static vector<Final> finales;
struct Q{int p,w,x,y;};   // familia 6: W1={p,n}, W2={x,n}{y,g}{p,w}
static bool peso(const Q&q){int M=max(q.x,q.y);return (q.p>q.w&&q.p>M)||(q.w>q.p&&q.p>M);}
// forma necesaria de una cerrada de la familia 6; pos = lugar del bloque de cada letra
static bool forma(const Q&q,const int*pos){int P=pos[q.p],W=pos[q.w],X=pos[q.x],Y=pos[q.y];
 if(q.p>q.w)return (P<W&&P<X&&P<Y)||(P>W&&P>X&&P>Y);
 return (P<X&&P<Y&&W>X&&W>Y)||(P>X&&P>Y&&W<X&&W<Y);}
static void palabras(const Q&q,int c,Pal&W1,Pal&W2){W1=Pal();W2=Pal();W1.n=c-1;W1.par(q.p,c-2);W2.n=c;W2.par(q.x,c-2);W2.par(q.y,c-1);W2.par(q.p,q.w);}

// ---------- Parte 1
static bool patron(int c,const Pal&W1,const Pal&W2,const vector<int>&C){
 int a=0;while(W1.m[a]<0)a++;
 if(c==6){if(a==3&&W1.m[a]==4)return C[0]==3||C[3]==3;
  if(a==2&&W1.m[a]==4&&W2.m[2]==3)return (C[0]==2&&C[3]==3)||(C[0]==3&&C[3]==2);return false;}
 if((c!=9&&c!=10)||a!=6||W1.m[a]!=7)return false;
 u32 T=0,U=0;for(int i=0;i<3;i++){T|=1u<<C[i];U|=1u<<C[C.size()-1-i];}
 auto es=[&](u32 X){return (T==X&&U==(63u^X))||(U==X&&T==(63u^X));};
 return es(7)||(W2.m[2]==3&&es(11));}
static void parte1(){puts("PARTE 1. Ventanas finales: una pareja en W_{c-1}, tres cruzadas en W_c, compatibles.");
 long tv=0,tl=0,tf=0,ts=0,dis=0,lit=0;
 for(int c=6;c<=10;c++){long nv=0,nl=0,nf=0,ns=0;Pal A;
  emparejar(c-1,1,0,A,[&](Pal&W1){Pal Z;emparejar(c,3,0,Z,[&](Pal&W2){if(!cruzadas(W2)||!compat12(W1,W2))return;for(int z=0;z<=c-3;z++)if(W1.m[z]<0&&W2.m[z]<0)return;
   nv++;vector<int>p;for(int i=0;i<c-2;i++)p.push_back(i);long s=0;
   do{nl++;Disp C;for(int x:p)C.push_back(1u<<x);bool t=abierta(C,W1,W2);
    if(c==6){bool u=false;for(auto&B:todas(W1))if(paso(C,B,1u<<4))for(auto&E:todas(W2))if(paso(B,E,1u<<5))u=true;if(u!=t)lit++;}
    if(t==patron(c,W1,W2,p))dis++;
    if(!t){s++;finales.push_back({c,W1,W2,p});}
   }while(next_permutation(p.begin(),p.end()));
   if(s){nf++;printf(" falla c=%d W_{c-1}=%s W_c=%s listas cerradas=%ld\n",c,W1.s().c_str(),W2.s().c_str(),s);}ns+=s;});});
  printf(" c=%d ventanas=%ld listas=%ld con_falla=%ld cerradas=%ld\n",c,nv,nl,nf,ns);fflush(stdout);tv+=nv;tl+=nl;tf+=nf;ts+=ns;}
 printf(" TOTAL ventanas=%ld listas=%ld con_falla=%ld cerradas=%ld\n",tv,tl,tf,ts);
 printf(" listas donde el patron de la nota no coincide=%ld ; discrepancias con fuerza bruta en c=6: %ld\n",dis,lit);}

// ---------- Partes 2 y 3
struct Caso{Pal W1,W2;Disp C;};
static string clave(const Caso&x){string r;r+=(char)x.W2.n;for(int i=0;i<x.W1.n;i++)r+=(char)(x.W1.m[i]+1);for(int i=0;i<x.W2.n;i++)r+=(char)(x.W2.m[i]+1);for(u32 b:x.C){r+=(char)(b&255);r+=(char)(b>>8);}return r;}
static inline u32 sub(u32 m,int z){u32 lo=m&((1u<<z)-1);return lo|(m-lo)<<1;}
static Pal subp(const Pal&W,int z){Pal R;R.n=W.n+1;for(int i=0;i<W.n;i++){int j=i<z?i:i+1;if(W.m[i]>=0)R.m[j]=W.m[i]<z?W.m[i]:W.m[i]+1;}return R;}
// inserta letra suelta de rotulo z en el lugar pos
static Caso ins(const Caso&x,int z,int pos){Caso r;r.W1=subp(x.W1,z);r.W2=subp(x.W2,z);for(int i=0;i<=(int)x.C.size();i++){if(i==pos)r.C.push_back(1u<<z);if(i<(int)x.C.size())r.C.push_back(sub(x.C[i],z));}return r;}
static Pal w0(const Caso&x){Pal W;W.n=x.W2.n-2;for(u32 b:x.C){int i=__builtin_ctz(b),j=31-__builtin_clz(b);if(i!=j)W.par(i,j);}return W;}
typedef unordered_map<string,Caso> Conj;
static inline u32 baja(u32 m,int z){u32 lo=m&((1u<<z)-1);return lo|(m>>(z+1))<<z;}
static Pal bajap(const Pal&W,int z){Pal R;R.n=W.n-1;for(int i=0;i<W.n;i++)if(i!=z&&W.m[i]>=0){int j=i<z?i:i-1;R.m[j]=W.m[i]<z?W.m[i]:W.m[i]-1;}return R;}
static Caso quita(const Caso&x,int z){Caso r;r.W1=bajap(x.W1,z);r.W2=bajap(x.W2,z);for(u32 b:x.C){u32 d=baja(b&~(1u<<z),z);if(d)r.C.push_back(d);}return r;}
static unordered_map<string,char> memo;
static long pruebas=0;
static bool cerrada(const Caso&x){string k=clave(x);auto it=memo.find(k);if(it!=memo.end())return it->second;bool r=true;
 for(int z=0;z<x.W2.n-2&&r;z++)if(x.W1.m[z]<0&&x.W2.m[z]<0)r=cerrada(quita(x,z));
 if(r){pruebas++;r=!K.tiene(x.C,x.W1,x.W2);}memo.emplace(k,r);return r;}
static void probar(Conj&F,unordered_set<string>&vistos,const Caso&x){if(!compat0(w0(x),x.W1,x.W2))return;string k=clave(x);if(!vistos.insert(k).second)return;if(cerrada(x))F.emplace(k,x);}
static Conj agrega(const Conj&A){Conj R;unordered_set<string>v;for(auto&kv:A){const Caso&x=kv.second;int n=x.W2.n-2;for(int z=0;z<=n;z++)for(int p=0;p<=(int)x.C.size();p++)probar(R,v,ins(x,z,p));}return R;}
static Conj empareja(const Conj&A){Conj R;unordered_set<string>v;auto unir=[&](const Caso&x,int i){Caso y=x;y.C[i]|=y.C[i+1];y.C.erase(y.C.begin()+i+1);probar(R,v,y);};
 auto suel=[](u32 b){return !(b&(b-1));};
 for(auto&kv:A){const Caso&x=kv.second;int n=x.W2.n-2,m=x.C.size();
  for(int i=0;i+1<m;i++)if(suel(x.C[i])&&suel(x.C[i+1]))unir(x,i);
  for(int z=0;z<=n;z++)for(int p=0;p<=m;p++){Caso y=ins(x,z,p);if(p<m&&suel(y.C[p+1]))unir(y,p);if(p>0&&suel(y.C[p-1]))unir(y,p-1);
    for(int z2=z+1;z2<=n+1;z2++)unir(ins(y,z2,p+1),p);}}
 return R;}

static Conj semilla(int c){Conj F;for(auto&f:finales)if(f.c==c){Caso x;x.W1=f.W1;x.W2=f.W2;for(int z:f.C)x.C.push_back(1u<<z);F.emplace(clave(x),x);}return F;}
static void parte2(){puts("PARTE 2. Cerradas con c<=8 y palabras compatibles. t = parejas de W_{c-2}. g = genericas.");
 Conj F=semilla(6);map<int,long> tot;
 for(int t=0;!F.empty();t++){Conj G=F;for(int g=0;!G.empty();g++){map<int,long>h;for(auto&k:G)h[k.second.W2.n]++;for(auto&p:h){printf(" t=%d g=%d c=%d cerradas=%ld\n",t,g,p.first,p.second);tot[p.first]+=p.second;}
   Conj H;for(auto&k:G)if(k.second.W2.n<8)H.insert(k);G=agrega(H);}
  Conj N=empareja(F);F.clear();for(auto&k:N)if(k.second.W2.n<=8)F.insert(k);fflush(stdout);}
 for(auto&p:tot)printf(" c=%d total=%ld\n",p.first,p.second);}
static void parte3(){puts("PARTE 3. Lema A. Cerradas sin genericas con t parejas en W_{c-2}, palabras compatibles.");
 for(int c=9;c<=10;c++){Conj F=semilla(c);memo.clear();for(int t=0;;t++){map<string,long>h;for(auto&k:F)h["c="+to_string(k.second.W2.n)+" W_{c-2}="+w0(k.second).s()+" W_{c-1}="+k.second.W1.s()]++;
   printf(" familia %d t=%d cerradas=%zu\n",c,t,F.size());for(auto&p:h)printf("   %s : %ld\n",p.first.c_str(),p.second);fflush(stdout);if(F.empty())break;F=empareja(F);}}
 memo.clear();}

// ---------- Parte 4
static void parte4(){puts("PARTE 4. Proposicion I: W_{c-1}={c-3,c-2}, W_c={w,c-3}{x,c-2}{y,c-1}, listas con c-3 en una punta.");
 for(int c=6;c<=9;c++){long v=0,tot=0,cer=0;for(int w=0;w<=c-4;w++)for(int x=0;x<=c-4;x++)for(int y=0;y<=c-4;y++){if(w==x||w==y||x==y)continue;v++;Q q{c-3,w,x,y};Pal W1,W2;palabras(q,c,W1,W2);
   vector<int>d;for(int i=0;i<=c-4;i++)d.push_back(i);do for(int s=0;s<2;s++){Disp C;for(int z:d)C.push_back(1u<<z);if(s)C.push_back(1u<<(c-3));else C.insert(C.begin(),1u<<(c-3));tot++;if(!abierta(C,W1,W2))cer++;}while(next_permutation(d.begin(),d.end()));}
  printf(" c=%d ventanas=%ld listas=%ld cerradas=%ld\n",c,v,tot,cer);fflush(stdout);}}

// ---------- Parte 5
static void parte5(){puts("PARTE 5. Listas ordenadas L_S con una pareja en W_{c-2}, ventanas irreducibles de las familias 9 y 10.");
 for(int fam=9;fam<=10;fam++){long tl=0;for(int c=fam;c<=fam+3;c++){long v=0,l=0,mal=0;Pal A;emparejar(c-1,1,0,A,[&](Pal&W1){int a=0;while(W1.m[a]<0)a++;if((fam==9)!=(W1.m[a]==c-2))return;
   Pal Z;emparejar(c,3,0,Z,[&](Pal&W2){if(!cruzadas(W2)||!compat12(W1,W2))return;for(int i=a;i<c;i++)if(W2.m[i]>=0)return;
    Pal Y;emparejar(c-2,1,0,Y,[&](Pal&W0){if(!compat0(W0,W1,W2))return;for(int z=0;z<=c-4;z++)if(W0.m[z]<0&&W1.m[z]<0&&W2.m[z]<0)return;v++;int p=0;while(W0.m[p]<0)p++;int q=W0.m[p];
     for(u32 S=0;S<(1u<<p);S++){Disp C;for(int i=0;i<p;i++)if(S>>i&1)C.push_back(1u<<i);C.push_back(1u<<p|1u<<q);for(int i=0;i<c-2;i++)if(i!=p&&i!=q&&!(i<p&&(S>>i&1)))C.push_back(1u<<i);l++;if(!abierta(C,W1,W2))mal++;}});});});
   printf(" familia %d c=%d ventanas=%ld listas=%ld cerradas=%ld\n",fam,c,v,l,mal);tl+=l;fflush(stdout);}
  printf(" familia %d total de listas=%ld\n",fam,tl);}}

// ---------- Partes 6 y 7: continuaciones de D en W_{c-2}
struct Cont{int c;u32 pc[17];bool cc[17];u32 mg;vector<u32> bl;Disp C;int pos[16];
 void pon(const Disp&D,int c_){c=c_;mg=1u<<(c-3);memset(cc,0,sizeof cc);u32 u=0;int k=0;cc[0]=true;pc[0]=0;for(u32 b:D){u|=b;k+=__builtin_popcount(b);cc[k]=true;pc[k]=u;}}
 // f se llama en cada continuacion C; si devuelve true, corta
 template<class F> bool rec(u32 b,int s,F&f){if(s==c-2)return f();
  for(u32 bb:bl)if(!(b&bb)){u32 nb=b|bb;int ns=s+__builtin_popcount(bb);
   if(ns==s+1){if(cc[s]&&!gale(pc[s],b)&&!gale(nb,pc[s]|mg))continue;}
   else{if(cc[s]&&!gale(pc[s],b))continue;if(s+1<=c-3&&cc[s+1]&&!gale(nb,pc[s+1]|mg))continue;}
   pos[__builtin_ctz(bb)]=pos[31-__builtin_clz(bb)]=(int)C.size();C.push_back(bb);bool r=rec(nb,ns,f);C.pop_back();if(r)return true;}
  return false;}
 template<class F> bool recorre(F f){C.clear();return rec(0,0,f);}};
static vector<Q> cuadruplas(const Pal&W0,int c){vector<Q>r;for(int p=0;p<c-2;p++)if(W0.m[p]<0)for(int w=0;w<c-2;w++)if(w!=p)for(int x=0;x<c-2;x++)if(x!=p&&x!=w&&W0.m[x]<0)for(int y=0;y<c-2;y++)if(y!=p&&y!=w&&y!=x){Q q{p,w,x,y};if(peso(q))r.push_back(q);}return r;}
static void parte6(){puts("PARTE 6. Bases del Lema C. D es una lista. Letras de D: parejas de W_{c-2}, p, w, x, y, y a lo sumo un testigo.");
 puts(" directa = ventanas con busqueda de cadena sin usar la forma del parrafo 2 (t=1 entero; t=2 con c<=9).");
 Cont T;for(int t=1;t<=2;t++)for(int c=6;c<=13;c++){long ven=0,par=0,cas=0,exc=0,sinc=0,comp=0,fal=0,dir=0,fdir=0;
  Pal Z;emparejar(c-2,t,0,Z,[&](Pal&W0){T.bl=bloques(W0);bool sep=false;int a1=0,b1=0,a2=0,b2=0;
   if(t==2){vector<int>v;for(int i=0;i<c-2;i++)if(W0.m[i]>i)v.push_back(i);a1=v[0];b1=W0.m[a1];a2=v[1];b2=W0.m[a2];sep=b1<a2;}
   vector<Q> qs;for(auto&q:cuadruplas(W0,c)){int lib=0;for(int z=0;z<=c-4;z++)if(W0.m[z]<0&&z!=q.p&&z!=q.w&&z!=q.x&&z!=q.y)lib+=(sep&&z>a2&&z<b2)?1:9;if(lib<=(sep?1:0))qs.push_back(q);}
   if(qs.empty())return;ven+=(long)qs.size();vector<int> d;for(int i=0;i<c-3;i++)d.push_back(i);
   do{if(sep){int pd[16];for(int i=0;i<c-3;i++)pd[d[i]]=i;int lo=min(pd[a1],pd[b1]),hi=max(pd[a1],pd[b1]);bool ex=true;for(int z=a2;z<=min(b2,c-4);z++)if(pd[z]<lo||pd[z]>hi)ex=false;if(ex){exc++;continue;}}
    par++;cas+=(long)qs.size();Disp D;for(int z:d)D.push_back(1u<<z);T.pon(D,c);vector<Q> v=qs;bool alg=false;
    T.recorre([&]{alg=true;size_t j=0;for(auto&q:v)if(forma(q,T.pos))v[j++]=q;v.resize(j);return v.empty();});
    if(!alg)sinc++;
    for(auto&q:v){comp++;Pal W1,W2;palabras(q,c,W1,W2);if(!T.recorre([&]{return abierta(T.C,W1,W2);}))fal++;}
    if(t==1||c<=9)for(auto&q:qs){dir++;Pal W1,W2;palabras(q,c,W1,W2);if(!T.recorre([&]{return abierta(T.C,W1,W2);}))fdir++;}
   }while(next_permutation(d.begin(),d.end()));});
  printf(" t=%d c=%d ventanas=%ld pares(D,W_{c-2})=%ld casos(D,ventana)=%ld en_excepcion=%ld sin_continuacion=%ld busqueda_completa=%ld fallas=%ld ; directa=%ld fallas=%ld\n",t,c,ven,par,cas,exc,sinc,comp,fal,dir,fdir);fflush(stdout);}}
struct Exc{Disp D;Pal V,W0,W1,W2;};
static vector<Exc> excepciones;
static void parte7(){puts("PARTE 7. Tres pasos en la familia 6: toda D, con y sin parejas, cuatro palabras compatibles.");
 Cont T;for(int c=6;c<=10;c++){int m=c-3;map<int,array<long,5>>R;
  for(int t=0;2*t<=c-2;t++){Pal Z;emparejar(c-2,t,0,Z,[&](Pal&W0){auto qs=cuadruplas(W0,c);if(qs.empty())return;auto&r=R[t];T.bl=bloques(W0);
   for(int s=0;2*s<=c-3;s++){Pal Y;emparejar(c-3,s,0,Y,[&](Pal&V){for(int i=0;i<c-3;i++)if(V.m[i]>=0&&(W0.m[i]==V.m[i]||W0.m[i]==m))return;
     vector<Q> q0;for(auto&q:qs){int o=q.p==m?q.w:q.w==m?q.p:-1;if(o>=0&&V.m[o]>=0)continue;if(o<0&&V.m[q.p]==q.w)continue;q0.push_back(q);}
     if(q0.empty())return;auto D=bloques(V);do{r[0]++;T.pon(D,c);vector<Q> v=q0;bool alg=false;
       T.recorre([&]{alg=true;size_t j=0;for(auto&q:v)if(forma(q,T.pos))v[j++]=q;v.resize(j);return v.empty();});
       if(!alg){r[1]++;continue;}r[4]+=(long)q0.size();
       for(auto&q:v){r[2]++;Pal W1,W2;palabras(q,c,W1,W2);if(!T.recorre([&]{return abierta(T.C,W1,W2);})){r[3]++;excepciones.push_back({D,V,W0,W1,W2});}}
     }while(next_permutation(D.begin(),D.end()));});}});}
  for(auto&k:R)if(k.second[0])printf(" c=%d t=%d pares(D,W_{c-2})=%ld sin_continuacion=%ld casos_con_continuacion=%ld busqueda_completa=%ld excepciones=%ld\n",c,k.first,k.second[0],k.second[1],k.second[4],k.second[2],k.second[3]);fflush(stdout);}
 long f=0;set<string>ven;map<int,int>nc;for(auto&e:excepciones){bool ok=e.W2.n==10&&e.W0.k()==3&&e.W0.m[5]==6&&e.W0.m[4]<0&&e.W1.m[7]==8&&e.W2.m[4]==8&&((e.W2.m[5]==7&&e.W2.m[6]==9)||(e.W2.m[6]==7&&e.W2.m[5]==9));f+=ok;
  ven.insert(e.V.s()+e.W0.s()+e.W1.s()+e.W2.s());T.bl=bloques(e.W0);T.pon(e.D,10);int n=0;T.recorre([&]{n++;return false;});nc[n]++;}
 printf(" excepciones=%zu ; con la forma de la nota=%ld ; cuaternas de palabras=%zu\n",excepciones.size(),f,ven.size());
 for(auto&p:nc)printf(" excepciones con %d continuaciones=%d\n",p.first,p.second);}

// ---------- Parte 8
static void parte8(){puts("PARTE 8. Sistemas de ternas de 11 puntos con las cuatro palabras altas de una excepcion.");
 map<string,pair<Exc,set<Disp>>> P;for(auto&e:excepciones){auto&x=P.emplace(e.V.s()+e.W0.s()+e.W1.s()+e.W2.s(),make_pair(e,set<Disp>())).first->second;x.second.insert(e.D);}
 long sis=0,malpref=0,alguna=0,solo=0,malos=0;
 for(auto&kv:P){Exc&e=kv.second.first;auto&X=kv.second.second;const Pal*v[4]={&e.V,&e.W0,&e.W1,&e.W2};bool us[11][11];memset(us,0,sizeof us);bool ok=true;
  auto pon=[&](int a,int b,int c,bool q){us[a][b]=us[b][a]=us[a][c]=us[c][a]=us[b][c]=us[c][b]=q;};
  for(int j=0;j<4;j++)for(int i=0;i<7+j;i++)if(v[j]->m[i]>i){int x=i,y=v[j]->m[i],z=7+j;if(us[x][y]||us[x][z]||us[y][z])ok=false;pon(x,y,z,true);}
  if(!ok){puts(" palabras no compatibles");continue;}
  auto sig=[&](const set<Disp>&A,const Pal&W){set<Disp>r;for(auto&E:todas(W))for(auto&D:A)if(paso(D,E,1u<<(W.n-1))){r.insert(E);break;}return r;};
  auto t8=todas(e.W0);
  function<void(int,const set<Disp>&)> sube=[&](int c,const set<Disp>&A){
   if(c==7){sis++;auto D7=sig(A,e.V);if(D7.empty()){malpref++;return;}bool a=false,b=false;for(auto&D:D7){if(X.count(D))a=true;else b=true;}alguna+=a;solo+=(a&&!b);
     bool viva=false;for(auto&C:t8){bool al=false;for(auto&D:D7)if(paso(D,C,1u<<7)){al=true;break;}if(al&&abierta(C,e.W1,e.W2)){viva=true;break;}}if(!viva)malos++;return;}
   Pal Z;Z.n=c;function<void(int)> el=[&](int i){if(i==c){auto S=sig(A,Z);if(S.empty()){sis++;malpref++;}else sube(c+1,S);return;}
    el(i+1);if(Z.m[i]<0)for(int j=i+1;j<c;j++)if(Z.m[j]<0&&!us[i][j]&&!us[i][c]&&!us[j][c]){Z.par(i,j);pon(i,j,c,true);el(i+1);pon(i,j,c,false);Z.m[i]=Z.m[j]=-1;}};
   el(0);};
  set<Disp> B;Pal W;W.n=2;for(auto&E:todas(W))B.insert(E);sube(3,B);}
 printf(" cuaternas=%zu sistemas=%ld con_prefijo_malo=%ld que_alcanzan_una_excepcion=%ld que_alcanzan_solo_excepciones=%ld malos=%ld\n",P.size(),sis,malpref,alguna,solo,malos);}

// ---------- Parte 9
static Pal pal(int n,initializer_list<pair<int,int>> l){Pal W;W.n=n;for(auto&p:l)W.par(p.first,p.second);return W;}
static bool literal(const Disp&C,const Pal&W1,const Pal&W2,long&nb){int c=W2.n;auto Es=todas(W2);bool r=false;for(auto&B:todas(W1))if(paso(C,B,1u<<(c-2))){nb++;if(!r)for(auto&E:Es)if(paso(B,E,1u<<(c-1))){r=true;break;}}return r;}
static void parte9(){puts("PARTE 9. Ejemplos de la nota, por fuerza bruta con la definicion literal.");
 auto uno=[&](const char*q,Disp C,Pal W1,Pal W2){long nb=0;bool r=literal(C,W1,W2,nb);printf(" %s: C=%s W_{c-1}=%s W_c=%s continuaciones=%ld %s\n",q,ds(C).c_str(),W1.s().c_str(),W2.s().c_str(),nb,r?"abierta":"cerrada");fflush(stdout);};
 uno("Proposicion I",{1,2,4,8,16},pal(6,{{4,5}}),pal(7,{{0,4},{1,5},{2,6}}));
 uno("dos parejas abajo",{3,32,16,12},pal(7,{{5,6}}),pal(8,{{2,7},{3,5},{4,6}}));
 uno("lista ordenada",{3,4,8},pal(5,{{3,4}}),pal(6,{{0,3},{1,5},{2,4}}));
 uno("la misma ventana, otra C",{4,8,3},pal(5,{{3,4}}),pal(6,{{0,3},{1,5},{2,4}}));
 Disp D{17,4,32,2,64,8};Pal W0=pal(8,{{0,1},{2,3},{5,6}});printf(" excepcion: D=%s W_7={0,4} W_8=%s\n",ds(D).c_str(),W0.s().c_str());
 for(auto&C:todas(W0))if(paso(D,C,1u<<7))uno("  continuacion de D",C,pal(9,{{7,8}}),pal(10,{{4,8},{5,7},{6,9}}));}

int main(int ac,char**av){initCnt(16);auto va=[&](int i){if(ac<2)return true;for(int j=1;j<ac;j++)if(atoi(av[j])==i)return true;return false;};
 if(va(1)||va(2)||va(3))parte1();
 if(va(2))parte2();if(va(3))parte3();if(va(4))parte4();if(va(5))parte5();if(va(6))parte6();if(va(7)||va(8))parte7();if(va(8))parte8();if(va(9))parte9();
 printf("Cadenas verificadas con la transicion literal=%ld ; verificaciones fallidas=%ld\nFIN\n",verificadas,malverif);}
