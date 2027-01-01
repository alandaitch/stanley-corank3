// control_anclaje.cpp: control de ANCLAJE_GENERAL.md.
// 24 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch.
// Ningún humano revisó este programa. Tiene revisión independiente por IA: REVISION_ANCLAJE_GENERAL.md.
//
// Compilar: clang++ -O2 -std=c++17 -o control_anclaje control_anclaje.cpp
// Correr:   ./control_anclaje > anclaje.log
// Un hilo y sin azar: los resultados son deterministas. Los tiempos de procesador cambian entre corridas.
// El argumento "rapido" corta en c = 8. Sirve solo para probar el programa. El registro sale sin argumentos.
//
// Modelo: orden por peso puro y pila de un lado (CIMA_CUATRO_TERNAS.md, §1).
// Las líneas entre «INICIO COPIA» y «FIN COPIA» son copia literal de control_cima_cuatro_ternas.cpp,
// versión del commit 340038a: líneas 26 a 193 (motor de dos pasos, ventanas, cpu) y 404 a 423 (vivaB).
// Lo demás es nuevo. Solo la sección 5 usa el motor: lo compara con el método de un paso.
// El método de un paso recorre la forma explícita de la parte 4. Hace el segundo paso con vivaB.
//
// Secciones del registro:
//   1. Lema del anclaje general y Proposición de cada nivel: toda transición C -> B.
//   2. Lema del canje: continuaciones en W y en sigma(W). Ejemplo del segundo paso.
//   3. Corolario de las pesadas juntas: familias con las pesadas juntas.
//   4. Pesadas separadas: listas máximas por clase.
//   5. Aceleración: ventanas finales (1,4) con una pareja en W_{c-1}.
//   6. Fuerza bruta literal, sin poda: reglas que fallan y fallas de dos pasos.
// ===== INICIO COPIA =====
#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <functional>
#include <map>
#include <random>
#include <string>
#include <thread>
#include <unordered_map>
#include <vector>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32;
typedef vector<pair<int,int>> Par;
static u64 CT[1<<14], GU;
static int sh[14];
static void iniciar(){ // umbrales 1..13 con ancho variable; el umbral 0 es el tamaño
  int p=0; GU=0; for(int t=1;t<14;t++){int w=t<=6?5:4; sh[t]=p; p+=w; GU|=1ull<<(p-1);}
  for(int m=0;m<1<<14;m++){CT[m]=0; for(int t=1;t<14;t++) CT[m]|=(u64)__builtin_popcount(m>>t)<<sh[t];}
}
static inline int pc(int x){return __builtin_popcount(x);}
// X<=Y (con |X|<=|Y|)
static inline bool le(int X,int Y){return (((CT[Y]|GU)-CT[X])&GU)==GU;}
static void empar(int m,int j,vector<Par>&o,Par e=Par(),int us=0,int d=0){
  if((int)e.size()==j){o.push_back(e);return;}
  for(int x=d;x<m;x++)if(!(us>>x&1))for(int y=x+1;y<m;y++)if(!(us>>y&1)){e.push_back({x,y});empar(m,j,o,e,us|1<<x|1<<y,x+1);e.pop_back();}
}
static int letras(const Par&p){int m=0;for(auto&a:p)m|=1<<a.first|1<<a.second;return m;}
static vector<int> bloq(const Par&p,int m){vector<int>b;int us=letras(p);for(auto&a:p)b.push_back(1<<a.first|1<<a.second);for(int i=0;i<m;i++)if(!(us>>i&1))b.push_back(1<<i);return b;}
static bool compat(const Par&v,int cv,const Par&w){for(auto&a:v)for(auto&b:w)if(pc((1<<a.first|1<<a.second|1<<cv)&(1<<b.first|1<<b.second))>1)return false;return true;}
static int separ(const Par&p){int s=0;for(auto&a:p)for(auto&b:p)if(a.second<b.first)s++;return s;}
static string str(const Par&p){string s;for(auto&a:p){char t[32];snprintf(t,32,"{%d,%d}",a.first,a.second);s+=t;}return s.empty()?"-":s;}
struct VecH{size_t operator()(const vector<u32>&v)const{u64 h=1469598103934665603ull;for(u32 x:v){h^=x;h*=1099511628211ull;h^=h>>29;}return h;}};
struct Motor{
  int c,m,n,g; vector<int> bB,bE; u64 nodos=0;
  unordered_map<u64,char> memo; u64 tope=300000; bool juego=true;
  unordered_map<vector<u32>,u64,VecH> fm;
  void poner(int c_,const Par&w1,const Par&w2){c=c_;m=c-2;n=1<<(c-2);g=1<<(c-1);bB=bloq(w1,c-1);bE=bloq(w2,c);memo.clear();fm.clear();nodos=0;}
  // E avanza de Y (menor prefijo con |Y|>=|X|) hasta servir X y llegar a |X2|
  template<class F> bool avE(int X,int Y,int X2,F f){
    int s=pc(X),s2=pc(X2),y=pc(Y);
    if(y>=s2){ if(y==s2+1&&!le(Y,X2|g))return false; return f(Y);}
    bool pk=y==s&&le(X,Y);
    for(int b:bE)if(!(Y&b)){int Z=Y|b,z=pc(Z);
      if(y==s){ if(z==s+1){if(!pk&&!le(Z,X|g))continue;} else if(!pk)continue; }
      if(avE2(X,Z,X2,f))return true;}
    return false;
  }
  template<class F> bool avE2(int,int Z,int X2,F f){ // X ya servido
    int s2=pc(X2),z=pc(Z);
    if(z>=s2){ if(z==s2+1&&!le(Z,X2|g))return false; if(z>s2+1)return false; return f(Z);}
    for(int b:bE)if(!(Z&b))if(avE2(0,Z|b,X2,f))return true;
    return false;
  }
  // Sucesores de (C,X,Y) al leer un bloque: C -> C2 (|C2|=|C|+1 o +2). f(X2,Y2) devuelve true para cortar.
  template<class F> bool suc(int C,int X,int Y,int C2,F f){
    int k=pc(C),k2=pc(C2),x=pc(X);
    if(x>=k2){ if(x==k2+1&&!le(X,C2|n))return false; return f(X,Y);}
    bool pk=x==k&&le(C,X);
    for(int b:bB)if(!(X&b)){int X2=X|b,z=pc(X2);
      if(x==k){ if(z==k+1){if(!pk&&!le(X2,C|n))continue;} else if(!pk)continue; }
      if(z>k2+1)continue;
      if(z==k2+1&&!le(X2,C2|n))continue;
      if(avE(X,Y,X2,[&](int Y2){ if(z>=k2)return (bool)f(X2,Y2); return seg(X2,Y2,C2,f);}))return true;}
    return false;
  }
  template<class F> bool seg(int X,int Y,int C2,F f){ // C ya servido, |X|<|C2|
    int k2=pc(C2);
    for(int b:bB)if(!(X&b)){int X2=X|b,z=pc(X2); if(z>k2+1)continue; if(z==k2+1&&!le(X2,C2|n))continue;
      if(avE(X,Y,X2,[&](int Y2){return (bool)f(X2,Y2);}))return true;}
    return false;
  }
  bool fin(int X,int Y){ int T=(1<<(c-1))-1; if(X==T)return true; return avE(X,Y,T,[](int){return true;}); }
  // juego en línea: hay estrategia para B y E aunque C se lea letra a letra
  bool gana(int C,int X,int Y){
    int T=(1<<m)-1; if(C==T)return fin(X,Y);
    u64 key=((u64)C<<28)|((u64)X<<14)|Y; auto it=memo.find(key); if(it!=memo.end())return it->second;
    if(nodos>tope)return false; nodos++;
    bool r=true;
    for(int l=m-1;l>=0&&r;l--)if(!(C>>l&1)) r=suc(C,X,Y,C|1<<l,[&](int a,int b){return gana(C|1<<l,a,b);});
    if(nodos<=tope||r)memo[key]=r; return r;
  }
  static u64 fac(int k){u64 r=1;while(k>1)r*=k--;return r;}
  void paso(int C,const vector<u32>&S,int C2,vector<u32>&R){
    R.clear(); for(u32 e:S)suc(C,e>>14,e&16383,C2,[&](int a,int b){R.push_back((u32)a<<14|b);return false;});
    sort(R.begin(),R.end());R.erase(unique(R.begin(),R.end()),R.end());
  }
  // cantidad de órdenes de lo que falta de C (en letras sueltas) sin cadena
  u64 cerr(int C,const vector<u32>&S){
    int T=(1<<m)-1; if(S.empty())return fac(m-pc(C));
    if(C==T){for(u32 e:S)if(fin(e>>14,e&16383))return 0;return 1;}
    vector<u32>k=S;k.push_back((u32)C|1u<<31); auto it=fm.find(k); if(it!=fm.end())return it->second;
    u64 r=0; bool ya=false;
    if(juego)for(u32 e:S)if(gana(C,e>>14,e&16383)){ya=true;break;}
    if(!ya){vector<u32>R;for(int l=0;l<m;l++)if(!(C>>l&1)){paso(C,S,C|1<<l,R);r+=cerr(C|1<<l,R);}}
    fm[k]=r;return r;
  }
  u64 cerradas(){return cerr(0,vector<u32>{0});}
  // enumera las listas cerradas
  void lista(int C,const vector<u32>&S,string&w,vector<string>&o,size_t mx){
    if(o.size()>=mx||!cerr(C,S))return; int T=(1<<m)-1; if(C==T){o.push_back(w);return;}
    vector<u32>R;for(int l=0;l<m;l++)if(!(C>>l&1)){paso(C,S,C|1<<l,R);w.push_back((char)('0'+l));lista(C|1<<l,R,w,o,mx);w.pop_back();}
  }
  // decide una disposición con bloques cualesquiera
  bool tiene(const vector<int>&D){vector<u32>S{0},R;int C=0;for(int b:D){paso(C,S,C|b,R);C|=b;S.swap(R);if(S.empty())return false;}for(u32 e:S)if(fin(e>>14,e&16383))return true;return false;}
};
struct M2:Motor{ unordered_map<vector<u32>,u64,VecH> hm;
 void poner2(int c,const Par&p,const Par&q){poner(c,p,q);hm.clear();ids.clear();cj.clear();sg.clear();cjC.clear();m2.clear();nod2=0;}
 void b1(int C,const vector<u32>&S1,int C2,vector<u32>&R){R.clear();int k=pc(C),k2=pc(C2);
  for(u32 X0:S1){int X=X0,x=pc(X);if(x>=k2){if(x==k2+1&&!le(X,C2|n))continue;R.push_back(X);continue;}
   bool pk=x==k&&le(C,X);
   for(int b:bB)if(!(X&b)){int Z=X|b,z=pc(Z);if(x==k){if(z==k+1){if(!pk&&!le(Z,C|n))continue;}else if(!pk)continue;}
    if(z<k2){for(int b2:bB)if(!(Z&b2)){int V=Z|b2,w=pc(V);if(w>k2+1||(w==k2+1&&!le(V,C2|n)))continue;R.push_back(V);}continue;}
    if(z>k2+1||(z==k2+1&&!le(Z,C2|n)))continue;R.push_back(Z);}}
  sort(R.begin(),R.end());R.erase(unique(R.begin(),R.end()),R.end());}
 // juego con vida: gana tambien si C queda sin continuacion. id nombra al conjunto S1.
 unordered_map<vector<u32>,int,VecH> ids; vector<vector<u32>> cj; vector<vector<int>> sg; vector<int> cjC; unordered_map<u64,char> m2; u64 nod2=0; int w1=99,w2=99;
 int idde(int C,const vector<u32>&S1){vector<u32>k=S1;k.push_back((u32)C|1u<<31);auto it=ids.find(k);if(it!=ids.end())return it->second;int r=cj.size();ids[k]=r;cj.push_back(S1);cjC.push_back(C);sg.push_back(vector<int>(m,-1));return r;}
 int sig(int id,int l){if(sg[id][l]>=0)return sg[id][l];vector<u32>R;int D=cjC[id]|1<<l;b1(cjC[id],cj[id],D,R);int r=idde(D,R);sg[id][l]=r;return r;}
 bool gana2(int id,int X,int Y){if(cj[id].empty())return true;int C=cjC[id];if(C==(1<<m)-1)return fin(X,Y);
  u64 key=((u64)id<<28)|((u64)X<<14)|Y;auto it=m2.find(key);if(it!=m2.end())return it->second;if(nod2>tope)return false;nod2++;
  bool r=true;for(int l=m-1;l>=0&&r;l--)if(!(C>>l&1)){int j=sig(id,l);if(cj[j].empty())continue;r=suc(C,X,Y,C|1<<l,[&](int a,int b){return pc(a&~(C|1<<l))<=w1&&pc(b&~a)<=w2&&gana2(j,a,b);});}
  if(nod2<=tope||r)m2[key]=r;return r;}
 // Certificado angosto: solo prefijos con |X\\C|<=w y |Y\\X|<=w. Si da 0 fallas, no hay fallas. Si no, no decide.
 bool raiz(){for(int w=1;w<=3;w++){w1=w2=w;m2.clear();nod2=0;hm.clear();u64 r=fallas(0,{0},{0});w1=w2=99;m2.clear();nod2=0;hm.clear();if(!r)return true;}return false;}
 void pasoA(int C,const vector<u32>&S,int C2,vector<u32>&R){if(w1==99){paso(C,S,C2,R);return;}
  R.clear();for(u32 e:S)suc(C,e>>14,e&16383,C2,[&](int a,int b){if(pc(a&~C2)<=w1&&pc(b&~a)<=w2)R.push_back((u32)a<<14|b);return false;});
  sort(R.begin(),R.end());R.erase(unique(R.begin(),R.end()),R.end());}
 u64 fallas(int C,const vector<u32>&S,const vector<u32>&S1){
  int T=(1<<m)-1;if(S1.empty())return 0;
  if(C==T){for(u32 e:S)if(fin(e>>14,e&16383))return 0;return 1;}
  vector<u32>k=S;k.push_back((u32)C|1u<<31);k.insert(k.end(),S1.begin(),S1.end());
  auto it=hm.find(k);if(it!=hm.end())return it->second;
  bool ya=false;for(u32 e:S)if(gana2(idde(C,S1),e>>14,e&16383)){ya=true;break;}
  u64 r=0;if(!ya){vector<u32>R,R1;for(int l=0;l<m;l++)if(!(C>>l&1)){int D=C|1<<l;b1(C,S1,D,R1);if(R1.empty())continue;pasoA(C,S,D,R);r+=fallas(D,R,R1);if(r&&w1!=99)return r;}}
  hm[k]=r;return r;}
 void listaF(int C,const vector<u32>&S,const vector<u32>&S1,string&w,vector<string>&o,size_t mx){
  if(o.size()>=mx||!fallas(C,S,S1))return;if(C==(1<<m)-1){o.push_back(w);return;}
  vector<u32>R,R1;for(int l=0;l<m;l++)if(!(C>>l&1)){int D=C|1<<l;b1(C,S1,D,R1);if(R1.empty())continue;paso(C,S,D,R);w.push_back((char)('0'+l));listaF(D,R,R1,w,o,mx);w.pop_back();}}
 // estado de una disposicion con bloques: 0 muerta, 1 falla, 2 con cadena
 int estado(const vector<int>&D){vector<u32>S{0},S1{0},R,R1;int C=0;for(int b:D){b1(C,S1,C|b,R1);S1.swap(R1);if(S1.empty())return 0;if(!S.empty()){paso(C,S,C|b,R);S.swap(R);}C|=b;}
  for(u32 e:S)if(fin(e>>14,e&16383))return 2;return 1;}
};

#include <set>

static int NHILOS = 2;
struct Ventana { int c; Par p, q; };
static vector<Ventana> ventanas(int c, int i, int j, bool final_, bool compatibles) {
  vector<Par> A, B; empar(c - 1, i, A); empar(c, j, B); vector<Ventana> v; int lo = (1 << (c - 2)) - 1;
  for (auto& p : A) for (auto& q : B) {
    if (final_ && ((letras(p) | letras(q)) & lo) != lo) continue;
    if (compatibles && !compat(p, c - 1, q)) continue;
    v.push_back({c, p, q});
  }
  return v;
}
static void paralelo(size_t n, const function<void(size_t, M2&)>& f) {
  atomic<size_t> sig(0); vector<thread> h;
  for (int t = 0; t < NHILOS; t++) h.emplace_back([&]() { M2 M; for (;;) { size_t i = sig++; if (i >= n) break; f(i, M); } });
  for (auto& x : h) x.join();
}
static double cpu() { return double(clock()) / CLOCKS_PER_SEC; }
// ================= familiaAnclada =================
// Continuacion de una disposicion B de W_{c-1} (lista de bloques) en W_c (bloques bE). Programacion dinamica sobre
// los prefijos de E, como la funcion "continua" de la decimoctava nota, con la comparacion le() del motor.
static bool vivaB(const vector<int>& B, int c, const vector<int>& bE) {
  int g = 1 << (c - 1), m = c - 1, V[18]; for (int i = 0; i < 18; i++) V[i] = -1; V[0] = 0; int P = 0;
  for (int b : B) { P |= b; V[pc(P)] = P; }
  static thread_local vector<int> visto; static thread_local int sello = 0;
  if ((int)visto.size() < (1 << c)) visto.assign(1 << c, 0);
  sello++; vector<int> cola[18]; cola[0].push_back(0);
  for (int s = 0; s <= m; s++) for (size_t q = 0; q < cola[s].size(); q++) {
    int X = cola[s][q]; bool porI = V[s] < 0 || le(V[s], X);
    for (int b : bE) {
      if (X & b) continue; int Y = X | b; if (visto[Y] == sello) continue; int s2; bool okk;
      if (!(b & (b - 1))) { s2 = s + 1; okk = porI || le(Y, V[s] | g); }
      else { s2 = s + 2; okk = porI && (V[s + 1] < 0 || le(Y, V[s + 1] | g)); }
      if (!okk) continue; visto[Y] = sello; if (s2 == m + 1) return true; cola[s2].push_back(Y);
    }
  }
  return false;
}
// ===== FIN COPIA =====

// ============================ código nuevo ============================
// Letras 0..c-1, de menor a mayor peso. C es una lista de 0..m-1, con m = c-2. La letra nueva de C -> B es n = m.
// B es una disposición de W_{c-1}: un orden de bloques; un bloque es una pareja o una letra suelta.
// Servir: (i) |V| = |P| y P <= V ; (ii) |V| = |P|+1 y V <= P u {n}. Un conjunto es una máscara de bits.

// Orden de Gale literal: X <= Y si |X n [t,oo)| <= |Y n [t,oo)| para todo umbral t. El umbral 0 compara tamaños.
static bool galeLit(int X, int Y) { for (int t = 0; t < 16; t++) if (pc(X >> t) > pc(Y >> t)) return false; return true; }
static u64 fact(int x) { u64 r = 1; for (int i = 2; i <= x; i++) r *= i; return r; }
static string strL(const vector<int>& L) { string s; for (size_t i = 0; i < L.size(); i++) { if (i) s += ' '; s += to_string(L[i]); } return s; }
static string strB(const vector<int>& B) {  // la pareja se escribe [a b]
  string s;
  for (int b : B) {
    if (!s.empty()) s += ' ';
    if (pc(b) == 2) s += "[" + to_string(__builtin_ctz(b)) + " " + to_string(31 - __builtin_clz(b)) + "]";
    else s += to_string(__builtin_ctz(b));
  }
  return s;
}
static string strS(int X) { string s = "{"; bool p = true; for (int z = 0; z < 20; z++) if (X >> z & 1) { if (!p) s += ","; s += to_string(z); p = false; } return s + "}"; }
// Lee una disposición escrita como "0 1 [3 5] 6". Devuelve sus bloques.
static vector<int> leerB(const string& s) {
  vector<int> B; int par = -1, prim = 0; size_t i = 0;
  while (i < s.size()) {
    char ch = s[i];
    if (ch == '[') { par = 0; i++; continue; }
    if (ch == ']') { par = -1; i++; continue; }
    if (ch < '0' || ch > '9') { i++; continue; }
    int x = 0; while (i < s.size() && s[i] >= '0' && s[i] <= '9') x = 10 * x + (s[i++] - '0');
    if (par < 0) B.push_back(1 << x);
    else if (par == 0) { prim = x; par = 1; }
    else B.push_back(1 << prim | 1 << x);
  }
  return B;
}
static vector<int> leerL(const string& s) { vector<int> L; for (int b : leerB(s)) L.push_back(__builtin_ctz(b)); return L; }

// ===================== continuaciones de una lista =====================
// Búsqueda en profundidad sobre los bloques de W_{c-1}. Aplica la definición de servir prefijo por prefijo.
// El prefijo C_k lo sirve B_k por (i) o B_{k+1} por (ii). B tiene un prefijo de tamaño s si un bloque termina en s.
struct Enum {
  int c, m, nbit; vector<int> blk; int L[16], Cp[17], Bp[18], seq[18], ns = 0;
  void poner(int c_, const Par& w) { c = c_; m = c - 2; nbit = 1 << m; blk = bloq(w, m + 1); }
  void lista(const vector<int>& l) { Cp[0] = 0; for (int i = 0; i < m; i++) { L[i] = l[i]; Cp[i + 1] = Cp[i] | 1 << l[i]; } }
  bool servido(int k) const {
    if (Bp[k] >= 0 && galeLit(Cp[k], Bp[k])) return true;
    if (Bp[k + 1] >= 0 && galeLit(Bp[k + 1], Cp[k] | nbit)) return true;
    return false;
  }
  template <class F> void dfs(int usado, int s, F& f) {
    if (s == m + 1) { f(seq, ns); return; }
    for (int b : blk) if (!(usado & b)) {
      int s2 = s + pc(b);
      if (pc(b) == 2) Bp[s + 1] = -1;
      Bp[s2] = usado | b;
      bool ok = true; for (int k = s; k < s2 && ok; k++) if (!servido(k)) ok = false;
      if (!ok) continue;
      seq[ns++] = b; dfs(usado | b, s2, f); ns--;
    }
  }
  template <class F> void todas(F f) { Bp[0] = 0; ns = 0; dfs(0, 0, f); }
};
static u64 codB(const int* seq, int ns) {  // código de una disposición: sus letras en orden, 4 bits cada una
  u64 r = 0; int k = 0;
  for (int q = 0; q < ns; q++) { int b = seq[q]; while (b) { int z = __builtin_ctz(b); b &= b - 1; r |= (u64)z << (4 * k++); } }
  return r;
}

// Transición literal D -> E entre dos disposiciones dadas por sus bloques. nb es la letra nueva del paso.
// Si falla, deja en *falla el primer prefijo de D sin servidor.
static bool transLit(const vector<int>& D, const vector<int>& E, int nb, int* falla = nullptr) {
  int PD[20], PE[21]; for (int& x : PD) x = -1; for (int& x : PE) x = -1;
  int P = 0, md = 0; PD[0] = 0; for (int b : D) { P |= b; PD[pc(P)] = P; md = pc(P); }
  P = 0; PE[0] = 0; for (int b : E) { P |= b; PE[pc(P)] = P; }
  for (int k = 0; k <= md; k++) if (PD[k] >= 0) {
    bool ok = (PE[k] >= 0 && galeLit(PD[k], PE[k])) || (PE[k + 1] >= 0 && galeLit(PE[k + 1], PD[k] | nb));
    if (!ok) { if (falla) *falla = PD[k]; return false; }
  }
  return true;
}

// ===================== §1: reglas en toda transición C -> B =====================
// Para cada pareja {a,b} de B (a < b <= n): V es el prefijo de B anterior al bloque, h = |V|, x = letra de C en el lugar h+1.
// Livianas: letras < a. Pesadas de C: a..m-1. V_H = V sin livianas. C_H = C_h sin livianas. El nivel es t = |C_H|.
enum { R_A1, R_PROPIO, R_LUGAR_A, R_PRIMERO, R_VC, R_ADY_PRIMERO, R_ADY_PROPIO, R_PESOVEC_PROPIO, NR };
static const char* nombreRegla[NR] = {"A1", "propio", "lugar_a", "primero", "V=C_h", "vecC_primero", "vecC_propio", "vecPeso_propio"};
struct Stat { u64 tri = 0, viol[NR] = {0}, apl[NR] = {0}, tHist[16] = {0}, nivelesPorLista[17] = {0}, listasCont = 0; int k = 0; };
static map<string, Stat> ST;
static string clave(int i, int m, int a, int b, const char* extra) {
  int n = m; char t[96];
  snprintf(t, 96, "i=%d pareja {n-%d,%s}%s", i, n - a, b == n ? "n" : ("n-" + to_string(n - b)).c_str(), extra);
  return t;
}
static void medirPalabra(int c, const Par& W1, int i, bool marcarPesada) {
  Enum E; E.poner(c, W1); int m = c - 2, n = m, np = W1.size();
  vector<int> L(m); for (int z = 0; z < m; z++) L[z] = z;
  int ipes = 0; for (int k = 1; k < np; k++) if (W1[k].first > W1[ipes].first) ipes = k;  // la más pesada: mayor letra menor
  vector<Stat*> S(np);
  for (int k = 0; k < np; k++)
    S[k] = &ST[clave(i, m, W1[k].first, W1[k].second, (marcarPesada && np > 1) ? (k == ipes ? " (la mas pesada)" : " (no la mas pesada)") : "")];
  do {
    E.lista(L);
    int pos[16]; for (int t = 0; t < m; t++) pos[L[t]] = t + 1;
    vector<int> niveles(np, 0); bool alguna = false;
    E.todas([&](const int* seq, int ns) {
      alguna = true; int h = 0, V = 0;
      for (int q = 0; q < ns; q++) {
        int b = seq[q];
        if (pc(b) == 2) {
          int a = __builtin_ctz(b), bb = 31 - __builtin_clz(b);
          int k = 0; while (!(W1[k].first == a && W1[k].second == bb)) k++;
          Stat& st = *S[k]; st.tri++;
          int x = L[h];
          int Ch = E.Cp[h], liv = (1 << a) - 1, pes = ((1 << m) - 1) & ~liv, VH = V & ~liv, CH = Ch & pes;
          bool a1 = x >= a && (V & liv) == (Ch & liv) && galeLit(CH, VH) && galeLit(VH | 1 << a | 1 << bb, CH | 1 << x | 1 << n);
          int ra = pos[a], rb = bb < n ? pos[bb] : 99, prim = min(ra, rb);
          bool ady = bb < n && abs(ra - rb) == 1, propio = x == a || x == bb;
          bool res[NR] = {a1, propio, h + 1 == ra, h + 1 == prim, V == Ch, !ady || h + 1 == prim, !ady || propio, bb != a + 1 || propio};
          bool aplica[NR] = {true, true, true, true, true, ady, ady, bb == a + 1};
          for (int r = 0; r < NR; r++) if (aplica[r]) { st.apl[r]++; st.viol[r] += !res[r]; }
          int t = pc(CH); st.tHist[t]++; niveles[k] |= 1 << t; st.k = m - a;
        }
        h += pc(b); V |= b;
      }
    });
    if (alguna) for (int k = 0; k < np; k++) { S[k]->listasCont++; S[k]->nivelesPorLista[pc(niveles[k])]++; }
  } while (next_permutation(L.begin(), L.end()));
}
static void imprimir() {
  for (auto& [key, st] : ST) {
    printf("%s: ternas=%llu listas=%llu k=%d |", key.c_str(), st.tri, st.listasCont, st.k);
    for (int r = 0; r < NR; r++) if (st.apl[r]) printf(" %s %llu/%llu", nombreRegla[r], st.viol[r], st.apl[r]);
    printf(" | t:"); for (int t = 0; t < 16; t++) if (st.tHist[t]) printf(" %d:%llu", t, st.tHist[t]);
    printf(" | niveles usados:"); for (int t = 0; t < 17; t++) if (st.nivelesPorLista[t]) printf(" %d:%llu", t, st.nivelesPorLista[t]);
    printf("\n");
  }
  ST.clear();
}

// ===================== §2: canje de c-3 y c-2 en B =====================
// sigma cambia las letras m-1 y m (= n). Compara el conjunto de continuaciones de C en W, pasado por sigma,
// con el conjunto de continuaciones de C en sigma(W). Lo hace para toda palabra W con i parejas y toda lista C.
static int sigmaMask(int X, int m) { int a = X >> (m - 1) & 1, b = X >> m & 1; X &= ~(3 << (m - 1)); return X | a << m | b << (m - 1); }
static void canje(int c, int i) {
  int m = c - 2; vector<Par> Ws; empar(m + 1, i, Ws); u64 listas = 0, conts = 0, malas = 0; string ej;
  for (auto& w : Ws) {
    Par ws;
    for (auto& p : w) { int x = __builtin_ctz(sigmaMask(1 << p.first, m)), y = __builtin_ctz(sigmaMask(1 << p.second, m)); ws.push_back({min(x, y), max(x, y)}); }
    Enum E, F; E.poner(c, w); F.poner(c, ws);
    vector<int> L(m); for (int z = 0; z < m; z++) L[z] = z;
    do {
      E.lista(L); F.lista(L); vector<u64> A, B;
      E.todas([&](const int* seq, int ns) { int s2[18]; for (int q = 0; q < ns; q++) s2[q] = sigmaMask(seq[q], m); A.push_back(codB(s2, ns)); });
      F.todas([&](const int* seq, int ns) { B.push_back(codB(seq, ns)); });
      sort(A.begin(), A.end()); sort(B.begin(), B.end()); listas++; conts += A.size();
      if (A != B) { malas++; if (ej.empty()) ej = " ; ejemplo W=" + str(w) + " C=" + strL(L); }
    } while (next_permutation(L.begin(), L.end()));
  }
  printf("canje c=%d i=%d: palabras=%zu listas=%llu continuaciones=%llu listas con conjuntos distintos=%llu%s\n", c, i, Ws.size(), listas, conts, malas, ej.c_str());
}
// El canje en el segundo paso B -> E, con c = 5: B de W_4 y E de W_5, sin parejas. La letra nueva es g = 4.
static void canjeSegundoPaso() {
  auto sig = [](vector<int> v) { for (int& b : v) { int x = __builtin_ctz(b); b = 1 << (x == 2 ? 3 : x == 3 ? 2 : x); } return v; };
  vector<int> C = leerB("0 2 1"), B = leerB("0 2 1 3"), E = leerB("1 3 2 0 4");
  int f = -1;
  bool cb = transLit(C, B, 1 << 3), csb = transLit(C, sig(B), 1 << 3), be = transLit(B, E, 1 << 4), sbse = transLit(sig(B), sig(E), 1 << 4, &f);
  printf("segundo paso, c=5, sigma cambia 2 y 3: C=%s B=%s E=%s sigma(B)=%s sigma(E)=%s\n",
         strB(C).c_str(), strB(B).c_str(), strB(E).c_str(), strB(sig(B)).c_str(), strB(sig(E)).c_str());
  printf("   C -> B: %s ; C -> sigma(B): %s ; B -> E: %s ; sigma(B) -> sigma(E): %s%s\n", cb ? "vale" : "no vale", csb ? "vale" : "no vale",
         be ? "vale" : "no vale", sbse ? "vale" : "no vale", sbse ? "" : (" ; prefijo sin servidor " + strS(f)).c_str());
}

// ===================== §3: familias con las pesadas juntas =====================
// Una sola pareja {a,b}. Livianas 0..a-1. Pesadas de C: a..m-1, k = m-a letras. S: pesadas sueltas de B.
// Familia (T, pi, T'): listas con T primero (en cualquier orden), las pesadas juntas en el orden pi, y T' al final.
// Representante: R = T creciente, pi, T' decreciente. Mide:
//  (a) cont(C) contenido en cont(R) para toda C de la familia;
//  (b) |cont(R)| igual al tamaño de la forma explícita: X [a b] Y, con X un orden de T u V_H, Y un orden del resto,
//      y V_H de t letras de S con H_t <= V_H y V_H u {a,b} <= H_{t+1} u {n};
//  (c) cont(R) igual para todo pi, y si algún pi da la unión de todos.
static void bloque(int c, int a, int b) {
  int m = c - 2, n = m, k = m - a; Enum E; E.poner(c, Par{{a, b}});
  int S = 0; for (int z = a; z <= n; z++) if (z != a && z != b) S |= 1 << z;
  u64 fams = 0, famsNoMax = 0, famsPrevistoMal = 0, parts = 0, partsDep = 0, partsDomina = 0, listas = 0;
  string ejNoMax, ejPrev, ejDep;
  auto contDe = [&](const vector<int>& l) { vector<u64> v; E.lista(l); E.todas([&](const int* seq, int ns) { v.push_back(codB(seq, ns)); }); sort(v.begin(), v.end()); return v; };
  for (int T = 0; T < (1 << a); T++) {
    vector<int> tA, tB; for (int z = 0; z < a; z++) (T >> z & 1 ? tA : tB).push_back(z);
    vector<int> pi; for (int z = a; z < m; z++) pi.push_back(z);
    vector<vector<u64>> reps; vector<string> repNom;
    do {
      fams++;
      vector<int> R = tA; for (int z : pi) R.push_back(z); for (int i = (int)tB.size() - 1; i >= 0; i--) R.push_back(tB[i]);
      vector<u64> cR = contDe(R); reps.push_back(cR); repNom.push_back(strL(R));
      bool rMax = true; vector<int> px = tA;
      do { vector<int> py = tB; do {
        vector<int> l = px; for (int z : pi) l.push_back(z); for (int z : py) l.push_back(z);
        listas++; vector<u64> cl = contDe(l);
        if (!includes(cR.begin(), cR.end(), cl.begin(), cl.end())) { rMax = false; if (ejNoMax.empty()) ejNoMax = " C=" + strL(l) + " R=" + strL(R); }
      } while (next_permutation(py.begin(), py.end())); } while (next_permutation(px.begin(), px.end()));
      famsNoMax += !rMax;
      u64 prev = 0; int Ht = 0;
      for (int t = 0; t < k; t++) {
        for (int VH = S;; VH = (VH - 1) & S) {
          if (pc(VH) == t && galeLit(Ht, VH) && galeLit(VH | 1 << a | 1 << b, Ht | 1 << pi[t] | 1 << n)) prev += fact((int)tA.size() + t) * fact((int)tB.size() + k - 1 - t);
          if (VH == 0) break;
        }
        Ht |= 1 << pi[t];
      }
      if (prev != cR.size()) { famsPrevistoMal++; if (ejPrev.empty()) ejPrev = " R=" + strL(R) + " previsto=" + to_string(prev) + " real=" + to_string(cR.size()); }
    } while (next_permutation(pi.begin(), pi.end()));
    parts++; bool igual = true; for (auto& v : reps) igual &= v == reps[0];
    if (!igual) { partsDep++; if (ejDep.empty()) ejDep = " ; ejemplo T=" + strS(T) + ": " + repNom[0] + " (" + to_string(reps[0].size()) + ") y " + repNom.back() + " (" + to_string(reps.back().size()) + ")"; }
    vector<u64> Un; for (auto& v : reps) { vector<u64> w; set_union(Un.begin(), Un.end(), v.begin(), v.end(), back_inserter(w)); Un.swap(w); }
    bool dom = false; for (auto& v : reps) dom |= v.size() == Un.size(); partsDomina += dom;
  }
  printf("bloque c=%d W_%d={%d,%d}: k=%d ; listas=%llu ; familias=%llu ; familias sin R maxima=%llu%s\n", c, c - 1, a, b, k, listas, fams, famsNoMax, ejNoMax.c_str());
  printf("   familias con |cont(R)| distinto de la forma explicita: %llu%s\n", famsPrevistoMal, ejPrev.c_str());
  printf("   particiones=%llu ; cont(R) depende de pi en %llu%s ; algun pi da la union en %llu\n", parts, partsDep, ejDep.c_str(), partsDomina);
}

// ===================== §4: listas máximas por clase =====================
// Una sola pareja {a,b}. Clase de una lista: el orden de sus pesadas y el tramo de cada liviana (pesadas anteriores).
// Una lista es máxima en su clase si sus continuaciones contienen las de toda lista de la clase.
// Un patrón fija el orden de cada tramo: creciente o decreciente. Mide en cuántas clases el mejor patrón da una lista máxima.
static void clases(int c, int a, int b, bool detalle) {
  int m = c - 2, nH = m - a; Enum E; E.poner(c, Par{{a, b}});
  vector<int> L(m); for (int z = 0; z < m; z++) L[z] = z;
  struct Lst { vector<int> l; vector<vector<u64>> cont; };  // cont[t]: continuaciones con nivel t, ordenadas
  map<u64, vector<Lst>> K;
  do {
    E.lista(L); Lst x; x.l = L; x.cont.assign(nH, {});
    E.todas([&](const int* seq, int ns) {
      int h = 0; for (int q = 0; q < ns; q++) { if (pc(seq[q]) == 2) break; h += pc(seq[q]); }
      int t = 0; for (int u = 0; u < h; u++) t += L[u] >= a;
      x.cont[t].push_back(codB(seq, ns)); });
    for (auto& v : x.cont) sort(v.begin(), v.end());
    u64 key = 0; int k = 0; for (int u = 0; u < m; u++) if (L[u] >= a) key |= (u64)L[u] << (4 * k++);
    for (int z = 0; z < a; z++) { int s = 0; for (int u = 0; u < m && L[u] != z; u++) s += L[u] >= a; key |= (u64)s << (4 * (nH + z)); }
    K[key].push_back(x);
  } while (next_permutation(L.begin(), L.end()));
  int npat = 1 << (nH + 1); vector<u64> patMax(npat, 0);
  u64 nclases = 0, conMax = 0, conMaxPorNivel = 0; string det;
  for (auto& [key, lst] : K) {
    nclases++;
    vector<vector<u64>> U(nH);
    for (int t = 0; t < nH; t++) for (auto& x : lst) { vector<u64> w; set_union(U[t].begin(), U[t].end(), x.cont[t].begin(), x.cont[t].end(), back_inserter(w)); U[t].swap(w); }
    bool alguna = false; vector<char> okT(nH, 0);
    for (auto& x : lst) { bool tot = true; for (int t = 0; t < nH; t++) { bool e = x.cont[t].size() == U[t].size(); tot &= e; okT[t] |= e; } alguna |= tot; }
    conMax += alguna; bool porN = true; for (int t = 0; t < nH; t++) porN &= okT[t]; conMaxPorNivel += porN;
    for (int pat = 0; pat < npat; pat++) {
      const vector<int>& l0 = lst[0].l; vector<vector<int>> tramo(nH + 1); vector<int> pes; int s = 0;
      for (int u = 0; u < m; u++) { if (l0[u] >= a) { pes.push_back(l0[u]); s++; } else tramo[s].push_back(l0[u]); }
      for (int i = 0; i <= nH; i++) { sort(tramo[i].begin(), tramo[i].end()); if (pat >> i & 1) reverse(tramo[i].begin(), tramo[i].end()); }
      vector<int> lp; for (int i = 0; i <= nH; i++) { for (int z : tramo[i]) lp.push_back(z); if (i < nH) lp.push_back(pes[i]); }
      const Lst* y = nullptr; for (auto& x : lst) if (x.l == lp) { y = &x; break; }
      bool tot = true; for (int t = 0; t < nH; t++) tot &= y->cont[t].size() == U[t].size();
      patMax[pat] += tot;
    }
    if (detalle && !alguna) {
      det += "   clase sin lista maxima: ejemplo " + strL(lst[0].l) + " ; listas de la clase=" + to_string(lst.size()) + "\n";
      for (int t = 0; t < nH; t++) {
        string s; int k = 0;
        for (auto& x : lst) if (x.cont[t].size() == U[t].size()) { k++; if (k <= 6) s += " [" + strL(x.l) + "]"; }
        det += "      nivel " + to_string(t) + ": continuaciones de la clase=" + to_string(U[t].size()) + " ; listas maximas=" + to_string(k) + ":" + s + (k > 6 ? " ..." : "") + "\n";
      }
    }
  }
  u64 mejor = 0; for (int pat = 0; pat < npat; pat++) mejor = max(mejor, patMax[pat]);
  printf("clases c=%d W_%d={%d,%d}: k=%d ; clases=%llu ; con lista maxima=%llu ; con lista maxima en cada nivel=%llu ; el mejor patron de tramos da lista maxima en %llu\n",
         c, c - 1, a, b, nH, nclases, conMax, conMaxPorNivel, mejor);
  printf("%s", det.c_str());
}

// ===================== §5: aceleración en las ventanas finales (1,4) =====================
// Forma explícita de las continuaciones de R (Corolario de las pesadas juntas, parte 4; vale con k <= 3).
// Recorre las X [a b] Y y mira si alguna sigue en W_c (vivaB). Devuelve true si alguna sigue.
static bool algunaViva(int c, int a, int b, const vector<int>& T, const vector<int>& pi, const vector<int>& Tp, const vector<int>& bE, u64& probadas) {
  int m = c - 2, n = m, k = m - a, S = 0, Ht = 0;
  for (int z = a; z <= n; z++) if (z != a && z != b) S |= 1 << z;
  for (int t = 0; t < k; t++) {
    int x = pi[t];
    for (int VH = S;; VH = (VH - 1) & S) {
      if (pc(VH) == t && galeLit(Ht, VH) && galeLit(VH | 1 << a | 1 << b, Ht | 1 << x | 1 << n)) {
        vector<int> X = T, Y = Tp;
        for (int z = a; z <= n; z++) if (S >> z & 1) (VH >> z & 1 ? X : Y).push_back(z);
        sort(X.begin(), X.end()); sort(Y.begin(), Y.end());
        do { do {
          vector<int> B; for (int z : X) B.push_back(1 << z); B.push_back(1 << a | 1 << b); for (int z : Y) B.push_back(1 << z);
          probadas++; if (vivaB(B, c, bE)) return true;
        } while (next_permutation(Y.begin(), Y.end())); } while (next_permutation(X.begin(), X.end()));
      }
      if (VH == 0) break;
    }
    Ht |= 1 << x;
  }
  return false;
}
// Recorre las ventanas finales (1,4) compatibles con W_{c-1} = {a,b}. Para cada familia decide si R es cerrada.
// Método de un paso: la forma explícita y vivaB. Con "literal": decide R también con el motor de dos pasos.
// Con "motor": el motor enumera todas las cerradas de la ventana. Las de pesadas juntas se comparan
// con la suma de |T|! |T'|! sobre las R cerradas, familia por familia.
static void familia(int c, int a, int b, bool motor, bool literal) {
  int m = c - 2, k = m - a;
  vector<Ventana> V;
  for (auto& w : ventanas(c, 1, 4, true, true)) if (w.p.size() == 1 && w.p[0].first == a && w.p[0].second == b) V.push_back(w);
  double tRep = 0, tLit = 0, tMot = 0; u64 probadas = 0;
  u64 ventCer = 0, famCer = 0, predic = 0, motTot = 0, motBloque = 0, malLit = 0, ventDist = 0, fueraR = 0, ventConCer = 0;
  M2 M; vector<int> pi0; for (int z = a; z < m; z++) pi0.push_back(z);
  string ej, ejDist;
  for (auto& w : V) {
    vector<int> bE = bloq(w.q, c);
    M.poner2(c, w.p, w.q);
    map<pair<int, u64>, bool> cerR; u64 pred = 0, fc = 0;
    for (int T = 0; T < (1 << a); T++) {
      vector<int> tA, tB; for (int z = 0; z < a; z++) (T >> z & 1 ? tA : tB).push_back(z);
      vector<int> pi = pi0;
      do {
        vector<int> R; for (int z : tA) R.push_back(1 << z); for (int z : pi) R.push_back(1 << z);
        for (int i = (int)tB.size() - 1; i >= 0; i--) R.push_back(1 << tB[i]);
        double t0 = cpu(); bool cer;
        if (k <= 3) cer = !algunaViva(c, a, b, tA, pi, tB, bE, probadas);
        else cer = M.estado(R) != 2;
        tRep += cpu() - t0;
        if (literal) { double t1 = cpu(); bool c2 = M.estado(R) != 2; tLit += cpu() - t1; malLit += c2 != cer; }
        u64 cod = 0; for (int i = 0; i < k; i++) cod |= (u64)pi[i] << (4 * i);
        cerR[{T, cod}] = cer;
        if (cer) {
          fc++; pred += fact(tA.size()) * fact(tB.size());
          if (ej.empty()) { vector<int> Rl; for (int x : R) Rl.push_back(__builtin_ctz(x)); ej = " ; ejemplo W_c=" + str(w.q) + " R=" + strL(Rl); }
        }
      } while (next_permutation(pi.begin(), pi.end()));
    }
    famCer += fc; predic += pred; ventCer += fc > 0;
    if (motor) {
      double t1 = cpu(); M.poner(c, w.p, w.q); vector<string> o; string s; M.lista(0, vector<u32>{0}, s, o, ~size_t(0)); tMot += cpu() - t1;
      motTot += o.size(); ventConCer += !o.empty(); u64 mb = 0;
      for (auto& Ls : o) {
        int lo = 99, hi = -1; for (int i = 0; i < m; i++) if (Ls[i] - '0' >= a) { lo = min(lo, i); hi = max(hi, i); }
        if (hi - lo + 1 != k) continue;  // pesadas separadas
        mb++; int T = 0; for (int i = 0; i < lo; i++) T |= 1 << (Ls[i] - '0');
        u64 cod = 0; for (int i = 0; i < k; i++) cod |= (u64)(Ls[lo + i] - '0') << (4 * i);
        if (!cerR[{T, cod}]) fueraR++;
      }
      motBloque += mb; if (mb != pred) { ventDist++; if (ejDist.empty()) ejDist = " ; ejemplo W_c=" + str(w.q); }
    }
  }
  printf("familia c=%d W_%d={%d,%d} k=%d: ventanas=%zu ; con alguna R cerrada=%llu ; R cerradas=%llu ; suma de |T|!|T'|!=%llu%s\n",
         c, c - 1, a, b, k, V.size(), ventCer, famCer, predic, ej.c_str());
  printf("   por ventana: representantes R=2^%d*%d!=%llu ; listas=%d!=%llu\n", a, k, (1ull << a) * fact(k), m, fact(m));
  if (literal) printf("   R decidida por el motor distinta del metodo de un paso: %llu\n", malLit);
  if (motor) printf("   motor completo: ventanas con cerradas=%llu ; cerradas=%llu ; con las pesadas juntas=%llu ; ventanas con cuentas distintas=%llu%s ; cerradas con las pesadas juntas y R abierta=%llu\n",
                    ventConCer, motTot, motBloque, ventDist, ejDist.c_str(), fueraR);
  printf("   procesador: un paso %.2f s (B probadas=%llu)", tRep, probadas);
  if (literal) printf(" ; motor sobre cada R %.2f s", tLit);
  if (motor) printf(" ; motor completo %.2f s", tMot);
  printf("\n");
}

// ===================== §6: fuerza bruta literal, sin poda =====================
// Recorre todas las disposiciones de W_{c-1} y aplica la definición de transición. Para cada B pedida, dice si es
// continuación y da, para cada pareja: h = |V|, x = letra de C en el lugar h+1, y si V = C_h.
static void literalVer(int c, const Par& P, const string& Ls, const vector<string>& objetivos) {
  int m = c - 2; vector<int> L = leerL(Ls), D; for (int x : L) D.push_back(1 << x);
  vector<int> b = bloq(P, m + 1); sort(b.begin(), b.end()); u64 disp = 0, cont = 0;
  do { disp++; cont += transLit(D, b, 1 << m); } while (next_permutation(b.begin(), b.end()));
  printf("literal c=%d W_%d=%s C=%s: disposiciones=%llu ; continuaciones=%llu\n", c, c - 1, str(P).c_str(), strL(L).c_str(), disp, cont);
  for (auto& s : objetivos) {
    vector<int> B = leerB(s); bool es = transLit(D, B, 1 << m); string info; int h = 0, V = 0;
    for (int bl : B) {
      if (pc(bl) == 2) { int Ch = 0; for (int u = 0; u < h; u++) Ch |= 1 << L[u];
        info += " ; pareja " + strB(vector<int>{bl}) + ": h=" + to_string(h) + " x=" + to_string(L[h]) + (V == Ch ? " V=C_h" : " V!=C_h"); }
      h += pc(bl); V |= bl;
    }
    printf("   B=%s: %s%s\n", strB(B).c_str(), es ? "es continuacion" : "no es continuacion", info.c_str());
  }
}
// Dos pasos C -> B -> E por fuerza bruta: toda disposición B de W_{c-1}, y para cada continuación, toda E de W_c.
static void cadena(int c, const Par& P1, const Par& P2, const string& Ls) {
  int m = c - 2; vector<int> L = leerL(Ls), D; for (int x : L) D.push_back(1 << x);
  vector<vector<int>> Es; { vector<int> e = bloq(P2, m + 2); sort(e.begin(), e.end()); do Es.push_back(e); while (next_permutation(e.begin(), e.end())); }
  vector<int> B = bloq(P1, m + 1); sort(B.begin(), B.end()); u64 disp = 0, cont = 0, conCadena = 0; string ej;
  do {
    disp++;
    if (!transLit(D, B, 1 << m)) continue;
    cont++;
    for (auto& E : Es) if (transLit(B, E, 1 << (m + 1))) { conCadena++; if (ej.empty()) ej = strB(B) + " -> " + strB(E); break; }
  } while (next_permutation(B.begin(), B.end()));
  printf("cadena c=%d W_%d=%s W_%d=%s C=%s: disposiciones de W_%d=%llu, de W_%d=%zu ; continuaciones=%llu ; con continuacion en W_%d=%llu ; %s\n",
         c, c - 1, str(P1).c_str(), c, str(P2).c_str(), strL(L).c_str(), c - 1, disp, c, Es.size(), cont, c, conCadena,
         conCadena ? ("ejemplo " + ej).c_str() : (cont ? "C es una falla" : "C no tiene continuacion"));
}

int main(int argc, char** argv) {
  iniciar(); setvbuf(stdout, nullptr, _IOLBF, 0);
  bool rapido = argc > 1 && string(argv[1]) == "rapido";
  int cmax = rapido ? 8 : 12;
  double t0 = cpu(), ts;
  printf("control_anclaje: control de ANCLAJE_GENERAL.md%s\n", rapido ? " (corrida rapida de prueba, hasta c=8)" : "");

  ts = cpu();
  printf("\n== 1. Lema del anclaje general y Proposicion de cada nivel: toda transicion C -> B ==\n");
  printf("   Cada renglon junta las palabras W_{c-1} con esa pareja. Con i >= 2 separa la pareja mas pesada:\n");
  printf("   la de letra menor mas pesada. ternas: tripletas (C, B, pareja) con C -> B. listas: pares (W, C) con continuacion.\n");
  printf("   Reglas, como violaciones/casos. A1: Lema del anclaje general. propio: x es a o b. lugar_a: el bloque empieza\n");
  printf("   en el lugar de a. primero: el bloque empieza en el primer lugar de a o b. V=C_h: V es C_h. vecC_primero: si a y b\n");
  printf("   son vecinas en C, el bloque empieza en el primer lugar de las dos. vecC_propio: si son vecinas en C, x es a o b.\n");
  printf("   vecPeso_propio: si b = a+1, x es a o b. t: ternas por nivel t. niveles usados: pares (W, C) por cantidad de niveles.\n");
  for (int i = 1; i <= 3; i++) for (int c = 6; c <= min(9, cmax); c++) {
    if (i == 3 && c == 9) continue;
    int m = c - 2; vector<Par> Ws; empar(m + 1, i, Ws); if (Ws.empty()) continue;
    printf("-- c=%d, i=%d: %zu palabras W_%d, %d! = %llu listas --\n", c, i, Ws.size(), c - 1, m, fact(m));
    for (auto& w : Ws) medirPalabra(c, w, i, true);
    imprimir();
  }
  if (!rapido) {
    int pr[3][2] = {{6, 8}, {5, 6}, {2, 8}};
    for (auto& p : pr) { printf("-- c=10, W_9={%d,%d}: 8! = %llu listas --\n", p[0], p[1], fact(8)); medirPalabra(10, Par{{p[0], p[1]}}, 1, false); imprimir(); }
  }
  printf("procesador de la seccion 1: %.1f s\n", cpu() - ts);

  ts = cpu();
  printf("\n== 2. Lema del canje ==\n");
  printf("   listas: pares (W, C). continuaciones: las de C en W. Compara cada conjunto, pasado por sigma, con el de C en sigma(W).\n");
  for (int c = 6; c <= min(9, cmax); c++) for (int i = 1; i <= 2; i++) canje(c, i);
  canje(8, 3);
  canjeSegundoPaso();
  printf("procesador de la seccion 2: %.1f s\n", cpu() - ts);

  ts = cpu();
  printf("\n== 3. Corolario de las pesadas juntas ==\n");
  printf("   Una sola pareja {a,b} en W_{c-1}. listas: las de las familias (pesadas juntas). R: representante de la familia.\n");
  for (int c = 6; c <= min(9, cmax); c++) for (int a = 0; a <= c - 2; a++) for (int b = a + 1; b <= c - 2; b++) bloque(c, a, b);
  if (!rapido) { int pr[6][2] = {{5, 6}, {5, 7}, {5, 8}, {6, 7}, {6, 8}, {4, 5}}; for (auto& p : pr) bloque(10, p[0], p[1]); }
  printf("ejemplo de dependencia de pi, c=8, W_7={3,5}, T vacio:\n");
  literalVer(8, Par{{3, 5}}, "3 4 5 2 1 0", {"4 [3 5] 6 2 1 0"});
  literalVer(8, Par{{3, 5}}, "5 4 3 2 1 0", {"4 [3 5] 6 2 1 0"});
  printf("procesador de la seccion 3: %.1f s\n", cpu() - ts);

  ts = cpu();
  printf("\n== 4. Pesadas separadas: listas maximas por clase ==\n");
  for (int c = 6; c <= min(9, cmax); c++) for (int a = 0; a <= c - 2; a++) for (int b = a + 1; b <= c - 2; b++) clases(c, a, b, c == 8 && a == 4 && b == 5);
  printf("procesador de la seccion 4: %.1f s\n", cpu() - ts);

  ts = cpu();
  printf("\n== 5. Aceleracion: ventanas finales (1,4) con una pareja {a,b} en W_{c-1} ==\n");
  printf("   R cerradas: familias (T, pi, T') con R cerrada. suma de |T|!|T'|!: listas cerradas que da la parte 3.\n");
  printf("   metodo de un paso: recorre la forma explicita de la parte 4, sin busqueda. Hace el segundo paso con vivaB.\n");
  {
    int p8[6][2] = {{5, 6}, {4, 5}, {4, 6}, {3, 4}, {3, 5}, {3, 6}};
    for (auto& p : p8) familia(8, p[0], p[1], true, true);
    if (!rapido) {
      int p9[6][2] = {{6, 7}, {5, 6}, {5, 7}, {4, 5}, {4, 6}, {4, 7}};
      for (auto& p : p9) familia(9, p[0], p[1], true, true);
      int p10[6][2] = {{7, 8}, {6, 7}, {6, 8}, {5, 6}, {5, 7}, {5, 8}};
      for (int j = 0; j < 6; j++) familia(10, p10[j][0], p10[j][1], true, j < 3);
      int p11[6][2] = {{8, 9}, {7, 8}, {7, 9}, {6, 7}, {6, 8}, {6, 9}};
      for (auto& p : p11) { bool mot = p[1] == 9 && p[0] <= 7; familia(11, p[0], p[1], mot, mot); }
      int p12[3][2] = {{8, 9}, {7, 8}, {7, 9}};
      for (auto& p : p12) familia(12, p[0], p[1], false, false);
    }
  }
  printf("procesador de la seccion 5: %.1f s\n", cpu() - ts);

  ts = cpu();
  printf("\n== 6. Fuerza bruta literal, sin poda ==\n");
  printf("   literal: toda disposicion de W_{c-1} contra la definicion de transicion. cadena: lo mismo en los dos pasos.\n");
  literalVer(8, Par{{4, 6}}, "0 1 2 3 4 5", {"0 1 2 3 5 [4 6]"});
  literalVer(8, Par{{3, 4}}, "0 1 2 3 4 5", {"0 1 2 5 6 [3 4]"});
  literalVer(8, Par{{2, 3}}, "0 1 2 3 4 5", {"0 1 4 5 [2 3] 6"});
  literalVer(8, Par{{1, 2}}, "0 1 2 3 4 5", {"0 3 4 [1 2] 5 6"});
  literalVer(8, Par{{3, 5}}, "0 1 2 3 5 4", {"0 1 2 4 6 [3 5]", "0 1 2 4 [3 5] 6"});
  literalVer(9, Par{{0, 1}, {5, 7}}, "0 1 2 3 4 5 6", {"[0 1] 2 3 4 6 [5 7]"});
  if (!rapido) {
    cadena(10, Par{{6, 8}}, Par{{0, 3}, {1, 4}, {2, 5}, {6, 7}}, "0 1 2 6 7 5 4 3");
    cadena(10, Par{{6, 8}}, Par{{0, 3}, {1, 4}, {2, 5}, {6, 7}}, "2 0 1 7 6 3 5 4");
    cadena(11, Par{{6, 9}}, Par{{0, 3}, {1, 4}, {2, 5}, {7, 8}}, "0 1 2 6 7 8 5 4 3");
    cadena(11, Par{{6, 9}}, Par{{0, 3}, {1, 4}, {2, 5}, {7, 8}}, "2 1 0 8 6 7 3 5 4");
    cadena(11, Par{{6, 7}}, Par{{0, 3}, {1, 4}, {2, 5}, {6, 8}}, "0 1 2 6 7 8 5 4 3");
    cadena(11, Par{{6, 7}}, Par{{0, 3}, {1, 4}, {2, 5}, {6, 8}}, "2 1 0 8 6 7 3 5 4");
    cadena(12, Par{{7, 8}}, Par{{0, 3}, {1, 4}, {2, 5}, {6, 9}}, "0 1 2 7 8 9 6 5 4 3");
  }
  printf("procesador de la seccion 6: %.1f s\n", cpu() - ts);

  printf("\nprocesador total: %.1f s\n", cpu() - t0);
  return 0;
}
