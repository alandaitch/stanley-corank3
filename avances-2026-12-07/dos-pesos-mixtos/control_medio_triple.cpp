// Control de TRES_TERNAS_TRES_EN_EL_MEDIO.md: tres parejas en W_{c-1} y tres en W_c.
// 24 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningún humano revisó este programa.
//
// Modelo: orden por peso puro y pila de un lado. "Servir" y "transición" son los del puente.
// Una lista C es una disposición sin parejas. "Falla": C tiene continuación en W_{c-1} y no tiene
// cadena C -> B -> E. "Cerrada": C no tiene cadena. Las letras nuevas son n = c-2 y g = c-1.
//
// Partes:
//   1  autopruebas: cifras de la vigésima nota, §2 (c = 7 y 8), y la definición literal (c = 7).
//   2  cota y cantidad de ventanas finales compatibles, c = 7 a 14, también con (b) y con (c).
//   3  casos finales con c = 7, 8 y 9; forma de las fallas con c = 7.
//   4  rasgos de las ventanas con falla.
//   5  partir una pareja del medio.
//   6  letras genéricas agregadas en un mismo hueco.
//   7  condición (b): base del Lema K3(b), fallas revividas y un paso.
//   8  Proposición J3: controles por la definición literal y por búsqueda.
//   9  tres y cuatro pasos, c = 7 y 8.
//  10  condición (b) con c = 10: base del Lema K3(b) con |L| <= 8.
// Compilar: clang++ -O2 -std=c++17 -o control_medio_triple control_medio_triple.cpp
// Usar:     ./control_medio_triple            todas las partes (tiempos en medio_triple.log)
//           ./control_medio_triple prueba     omite los casos finales de c = 9 (partes 3 a 5 y base de la 7), las revividas con c = 9 y los tres pasos con c = 8;
//                                             en la parte 10 recorre una ventana de cada 100
// Es determinista. Usa 2 hilos; cada ventana deja su resultado en su lugar y la salida sigue el
// orden de las ventanas. Solo cambian entre corridas las líneas "fin de la parte" (tiempos).
//
// Las líneas que siguen, hasta "Fin de la copia", son las líneas 25 a 226 de control_medio_doble.cpp
// (vigésima nota), sin cambios: el motor de búsqueda, las utilidades y la definición literal.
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

// ================= Utilidades =================
static bool PARTE[12];
static double cpu0; static chrono::steady_clock::time_point pared0;
static void abrir(int k, const char* t) {
  cpu0 = double(clock()) / CLOCKS_PER_SEC; pared0 = chrono::steady_clock::now();
  printf("\n==== PARTE %d. %s\n", k, t); fflush(stdout);
}
static void cerrar(int k) {
  double cpu = double(clock()) / CLOCKS_PER_SEC - cpu0;
  double pa = chrono::duration<double>(chrono::steady_clock::now() - pared0).count();
  printf("---- fin de la parte %d: procesador %.1f s, reloj %.1f s\n", k, cpu, pa); fflush(stdout);
}
static int nsep(const Par& p) { return separ(p); }
static bool fin_ok(bool b, const char* s) { printf("   %s: %s\n", s, b ? "OK" : "DISCREPANCIA"); return b; }
// Ventanas: pares (W_{c-1}, W_c) con i y j parejas. final: toda letra <= c-3 en una pareja.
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
// Reparto en 4 hilos. f(i, motor) deja su resultado en la posición i.
static void paralelo(size_t n, const function<void(size_t, M2&)>& f) {
  atomic<size_t> sig(0); vector<thread> h;
  for (int t = 0; t < 4; t++) h.emplace_back([&]() { M2 M; for (;;) { size_t i = sig++; if (i >= n) break; f(i, M); } });
  for (auto& x : h) x.join();
}
static u64 fallasDe(M2& M, const Ventana& w) { M.poner2(w.c, w.p, w.q); return M.raiz() ? 0 : M.fallas(0, {0}, {0}); }

// ================= Definición literal =================
// Prefijos de una disposición: mascara por tamaño, -1 si no hay.
typedef array<int, 16> Pref;
static bool galeLit(int X, int Y) {
  for (int t = 0; t < 16; t++) if (__builtin_popcount(X >> t) > __builtin_popcount(Y >> t)) return false;
  return true;
}
static bool transLit(const Pref& D, const Pref& E, int m, int g) {
  for (int k = 0; k <= m; k++) if (D[k] >= 0) {
    bool ok = (E[k] >= 0 && galeLit(D[k], E[k])) || (E[k + 1] >= 0 && galeLit(E[k + 1], D[k] | g));
    if (!ok) return false;
  }
  return true;
}
static void disposLit(const vector<int>& bl, vector<int>& w, int us, vector<vector<int>>& o) {
  if (w.size() == bl.size()) { o.push_back(w); return; }
  for (size_t i = 0; i < bl.size(); i++) if (!(us >> i & 1)) { w.push_back(bl[i]); disposLit(bl, w, us | 1 << i, o); w.pop_back(); }
}
static vector<vector<int>> dispos(const Par& p, int m) { vector<vector<int>> o; vector<int> w; disposLit(bloq(p, m), w, 0, o); return o; }
static Pref prefLit(const vector<int>& D) { Pref p; p.fill(-1); p[0] = 0; int P = 0; for (int b : D) { P |= b; p[pc(P)] = P; } return p; }
// ================= Fin de la copia. Lo que sigue es de esta nota. =================
#include <set>

static bool PRUEBA = false, TODO_OK = true;
static void control(bool b, const char* s) { printf("   control: %s: %s\n", s, b ? "OK" : "FALLA"); TODO_OK = TODO_OK && b; }
// Reparto en 2 hilos. f(i, motor) deja su resultado en la posición i.
static void paralelo2(size_t n, const function<void(size_t, M2&)>& f) {
  atomic<size_t> sig(0); vector<thread> h;
  for (int t = 0; t < 2; t++) h.emplace_back([&]() { M2 M; for (;;) { size_t i = sig++; if (i >= n) break; f(i, M); } });
  for (auto& x : h) x.join();
}
static string sd(const vector<int>& D) { // [x,y] es una pareja; x, una suelta
  string s; for (int b : D) { int x = __builtin_ctz(b); if (b & (b - 1)) s += "[" + to_string(x) + "," + to_string(31 - __builtin_clz(b)) + "]"; else s += to_string(x); s += " "; }
  if (!s.empty()) s.pop_back(); return s;
}
static vector<int> deLista(const string& L) { vector<int> D; for (char ch : L) D.push_back(1 << (ch - '0')); return D; }
static string espaciada(const string& L) { string s; for (char ch : L) { if (!s.empty()) s += ' '; s += ch; } return s; }
static bool trLit(const vector<int>& D, const vector<int>& C, int m) { return transLit(prefLit(D), prefLit(C), m, 1 << m); }

// Casos finales: ventanas, fallas por ventana y sus listas; cerradas solo con c <= 8.
struct Fin { int c = 0; vector<Ventana> V; vector<u64> F, K; vector<vector<string>> L; };
static Fin FIN[10];
static void recorrer(Fin& R, int c, bool cerradas) {
  R.c = c; R.V = ventanas(c, 3, 3, true, true); size_t N = R.V.size();
  R.F.assign(N, 0); R.K.assign(N, 0); R.L.assign(N, {});
  paralelo2(N, [&](size_t k, M2& M) {
    R.F[k] = fallasDe(M, R.V[k]); // deja el motor puesto en la ventana, con las cuentas guardadas
    if (R.F[k]) { string s; M.listaF(0, {0}, {0}, s, R.L[k], ~size_t(0)); }
    if (cerradas) { M.poner(c, R.V[k].p, R.V[k].q); R.K[k] = M.cerradas(); }
  });
}

// Condiciones de la vigésima nota, §3. mu: letra más pesada de las parejas del medio.
struct Rasgo { bool a, b, c, d, nM, nC, gC; int sm, sc; };
static Rasgo rasgos(int c, const Par& P, const Par& Q) {
  Rasgo r; int lp = letras(P), lq = letras(Q), n = c - 2, g = c - 1;
  int mu = 31 - __builtin_clz(lp), t = lq & ((1 << (c - 2)) - 1), minq = __builtin_ctz(lq);
  r.a = t && 31 - __builtin_clz(t) > mu;
  r.b = false; for (auto& x : Q) if (x.first > mu) r.b = true;
  r.c = (lp & lq) == 0;
  r.d = false; for (auto& x : P) if (x.second < minq) r.d = true;
  r.nM = lp >> n & 1; r.nC = lq >> n & 1; r.gC = lq >> g & 1; r.sm = separ(P); r.sc = separ(Q);
  return r;
}
static bool condB(const Par& p, const Par& q) { int mu = 31 - __builtin_clz(letras(p)); for (auto& b : q) if (b.first > mu) return true; return false; }

// ================= Parte 1 =================
static void parte1() {
  abrir(1, "Autopruebas: vigésima nota, §2, y definición literal");
  struct Esp { int c; u64 v, vf, f, cer; } esp[] = {{7, 120, 9, 316, 6620}, {8, 9570, 195, 7340, 2567468}};
  for (auto& e : esp) {
    Fin& R = FIN[e.c]; recorrer(R, e.c, true);
    u64 vf = 0, f = 0, cer = 0, vcer = 0, dis = 0;
    for (size_t k = 0; k < R.V.size(); k++) { vf += R.F[k] > 0; f += R.F[k]; cer += R.K[k]; vcer += R.K[k] > 0; dis += R.L[k].size() != R.F[k]; }
    printf("c=%d: ventanas finales=%zu ; con falla=%llu ; fallas=%llu ; con cerradas=%llu ; cerradas=%llu ; muertas=%llu\n",
           e.c, R.V.size(), vf, f, vcer, cer, cer - f);
    control(R.V.size() == e.v && vf == e.vf && f == e.f && cer == e.cer, "coincide con la vigésima nota, §2");
    control(dis == 0, "cada ventana enumera tantas listas falla como cuenta");
  }
  { // c = 7: toda palabra W_5 y toda disposición, contra la definición literal
    int c = 7, m = c - 2; u64 nv = 0, nd = 0, dis = 0, disCuenta = 0; M2 M;
    vector<Par> W2; for (int t = 0; 2 * t <= m; t++) empar(m, t, W2);
    for (auto& w : ventanas(c, 3, 3, true, true)) {
      nv++; M.poner2(c, w.p, w.q);
      auto Bs = dispos(w.p, c - 1), Es = dispos(w.q, c);
      vector<Pref> PB, PE; for (auto& b : Bs) PB.push_back(prefLit(b)); for (auto& x : Es) PE.push_back(prefLit(x));
      vector<char> viva(PB.size());
      for (size_t b = 0; b < PB.size(); b++) for (auto& x : PE) if (transLit(PB[b], x, c - 1, 1 << (c - 1))) { viva[b] = 1; break; }
      u64 fl = 0;
      for (auto& p2 : W2) for (auto& C : dispos(p2, m)) {
        Pref PC = prefLit(C); bool cont = false, cad = false;
        for (size_t b = 0; b < PB.size(); b++) if (transLit(PC, PB[b], m, 1 << m)) { cont = true; if (viva[b]) { cad = true; break; } }
        int lit = cad ? 2 : cont ? 1 : 0; nd++;
        if (lit != M.estado(C)) dis++;
        if (p2.empty()) fl += lit == 1;
      }
      if (fallasDe(M, w) != fl) disCuenta++;
    }
    printf("literal, c=7: ventanas=%llu ; disposiciones de W_5, con y sin parejas=%llu ; estados distintos=%llu ; cuentas distintas=%llu\n", nv, nd, dis, disCuenta);
    control(dis == 0 && disCuenta == 0, "la búsqueda coincide con la definición literal");
  }
  cerrar(1);
}

// ================= Parte 2 =================
static u64 VB[15]; // ventanas finales compatibles con (b), por c
static void parte2() {
  abrir(2, "Cota y cantidad de ventanas finales compatibles, también con (b) y con (c)");
  printf("cota de la decimoctava nota, §5: c-2 <= 2(i+j) = 12 con i = j = 3; entonces c <= 14\n");
  for (int c = 7; c <= 14; c++) {
    vector<Par> A, B; empar(c - 1, 3, A); empar(c, 3, B); u64 v = 0, vb = 0, vc = 0; int lo = (1 << (c - 2)) - 1;
    for (auto& p : A) for (auto& q : B) {
      if (((letras(p) | letras(q)) & lo) != lo) continue; if (!compat(p, c - 1, q)) continue;
      v++; Rasgo r = rasgos(c, p, q); vb += r.b; vc += r.c;
    }
    printf("c=%d: ventanas finales compatibles=%llu ; con (b)=%llu ; con (c)=%llu\n", c, v, vb, vc); fflush(stdout); VB[c] = vb;
  }
  cerrar(2);
}

// ================= Parte 3 =================
static void parte3() {
  abrir(3, "Casos finales con c = 7, 8 y 9");
  if (!PRUEBA) recorrer(FIN[9], 9, false);
  for (int c = 7; c <= 9; c++) {
    Fin& R = FIN[c]; if (R.c != c) continue;
    u64 vf = 0, f = 0, dis = 0; for (size_t k = 0; k < R.V.size(); k++) { vf += R.F[k] > 0; f += R.F[k]; dis += R.L[k].size() != R.F[k]; }
    printf("c=%d: ventanas finales=%zu ; con falla=%llu ; fallas=%llu\n", c, R.V.size(), vf, f);
    if (c == 9) control(dis == 0, "cada ventana enumera tantas listas falla como cuenta");
  }
  // forma de las fallas con c = 7
  set<string> forma; { string s = "01234"; do { if (s[0] > '1' && s[4] > '1') forma.insert(s); } while (next_permutation(s.begin(), s.end())); }
  printf("c=7: listas de 0..4 sin 0 ni 1 en las puntas=%zu\n", forma.size());
  Fin& R = FIN[7]; int iguales = 0, con01 = 0;
  for (size_t k = 0; k < R.V.size(); k++) if (R.F[k]) {
    set<string> s(R.L[k].begin(), R.L[k].end()); bool igual = s == forma; bool tiene01 = false;
    for (auto& x : R.V[k].p) if (x.first == 0 && x.second == 1) tiene01 = true;
    iguales += igual; con01 += tiene01;
    printf("   W_6=%s W_7=%s: fallas=%zu ; %s\n", str(R.V[k].p).c_str(), str(R.V[k].q).c_str(), R.L[k].size(), igual ? "son las listas sin 0 ni 1 en las puntas" : "otra forma");
  }
  printf("c=7: ventanas con falla y {0,1} en el medio=%d ; ventanas cuyas fallas son las listas sin 0 ni 1 en las puntas=%d\n", con01, iguales);
  cerrar(3);
}

// ================= Parte 4 =================
static void parte4() {
  abrir(4, "Rasgos de las ventanas con falla");
  for (int c = 7; c <= 9; c++) {
    Fin& R = FIN[c]; if (R.c != c) continue;
    const char* nom[] = {"(a)", "(b)", "(c)", "(d)", "cima con separación 3", "separaciones que suman 5 o 6", "n en el medio", "n en la cima", "g en la cima", "todas"};
    u64 tot[10] = {0}, con[10] = {0};
    for (size_t k = 0; k < R.V.size(); k++) {
      Rasgo r = rasgos(c, R.V[k].p, R.V[k].q); bool f = R.F[k] > 0;
      bool v[10] = {r.a, r.b, r.c, r.d, r.sc == 3, r.sm + r.sc >= 5, r.nM, r.nC, r.gC, true};
      for (int i = 0; i < 10; i++) if (v[i]) { tot[i]++; con[i] += f; }
    }
    printf("c=%d (ventanas con falla / ventanas con el rasgo):\n", c);
    for (int i = 0; i < 10; i++) printf("   %s: %llu / %llu\n", nom[i], con[i], tot[i]);
    for (size_t k = 0; k < R.V.size(); k++) if (R.F[k] && rasgos(c, R.V[k].p, R.V[k].q).sc == 3) {
      printf("   primera ventana con falla y cima con separación 3: W_%d=%s W_%d=%s ; primera falla C=%s\n", c - 1, str(R.V[k].p).c_str(), c, str(R.V[k].q).c_str(), espaciada(R.L[k][0]).c_str());
      break;
    }
  }
  cerrar(4);
}

// ================= Parte 5 =================
static void parte5() {
  abrir(5, "Partir una pareja del medio");
  printf("Partimos cada pareja del medio por separado. Estado después de partir: 0 muerta, 1 falla, 2 con cadena.\n");
  for (int c = 7; c <= 9; c++) {
    Fin& R = FIN[c]; if (R.c != c) continue;
    vector<size_t> idx; for (size_t k = 0; k < R.V.size(); k++) if (R.F[k]) idx.push_back(k);
    struct S { u64 h[4] = {0, 0, 0, 0}, muertas = 0; long ej = -1; int est[3] = {0, 0, 0}; };
    vector<S> res(idx.size());
    paralelo2(idx.size(), [&](size_t i, M2& M) {
      size_t k = idx[i]; auto& w = R.V[k]; auto& Ls = R.L[k]; S& s = res[i];
      vector<array<int, 3>> est(Ls.size());
      for (int j = 0; j < 3; j++) {
        Par P2; for (int t = 0; t < 3; t++) if (t != j) P2.push_back(w.p[t]);
        M.poner2(c, P2, w.q); for (size_t x = 0; x < Ls.size(); x++) est[x][j] = M.estado(deLista(Ls[x]));
      }
      for (size_t x = 0; x < Ls.size(); x++) {
        int cf = 0; for (int j = 0; j < 3; j++) { if (est[x][j] == 0) s.muertas++; cf += est[x][j] == 1; }
        s.h[cf]++; if (cf == 0 && s.ej < 0) { s.ej = (long)x; for (int j = 0; j < 3; j++) s.est[j] = est[x][j]; }
      }
    });
    u64 h[4] = {0, 0, 0, 0}, mu = 0, nf = 0; for (auto& s : res) { for (int j = 0; j < 4; j++) h[j] += s.h[j]; mu += s.muertas; }
    for (int j = 0; j < 4; j++) nf += h[j];
    printf("c=%d: fallas=%llu ; parejas que, partidas, la dejan falla: ninguna=%llu, una=%llu, dos=%llu, tres=%llu ; estados muertos=%llu\n", c, nf, h[0], h[1], h[2], h[3], mu);
    control(mu == 0, "partir no deja estados muertos");
    for (size_t i = 0; i < res.size(); i++) if (res[i].ej >= 0) {
      auto& w = R.V[idx[i]];
      printf("   primer ejemplo sin pareja que, partida, deje falla: W_%d=%s W_%d=%s C=%s ; estados después de partir cada pareja: %d %d %d\n", c - 1, str(w.p).c_str(), c, str(w.q).c_str(), espaciada(R.L[idx[i]][res[i].ej]).c_str(), res[i].est[0], res[i].est[1], res[i].est[2]);
      break;
    }
  }
  cerrar(5);
}

// ================= Parte 6 =================
static Par corrida(Par x, int h, int e) { for (auto& y : x) { if (y.first >= h) y.first += e; if (y.second >= h) y.second += e; } return x; }
static void parte6() {
  abrir(6, "Genéricas en un mismo hueco");
  printf("El hueco h deja h letras más livianas que las genéricas.\n");
  { // desde c = 7: e = 1, 2, 3 genéricas
    Fin& R = FIN[7]; M2 M; int c0 = 7;
    printf("Desde c=7. Cada cifra es la cantidad de fallas con c = 8, 9, 10; se detiene en el primer cero.\n");
    for (size_t k = 0; k < R.V.size(); k++) if (R.F[k]) {
      printf("   %s %s fallas=%llu", str(R.V[k].p).c_str(), str(R.V[k].q).c_str(), R.F[k]);
      for (int h = 0; h <= c0 - 2; h++) {
        printf(" | h=%d:", h);
        for (int e = 1; e <= 3; e++) { int c = c0 + e; M.poner2(c, corrida(R.V[k].p, h, e), corrida(R.V[k].q, h, e)); u64 r = M.raiz() ? 0 : M.fallas(0, {0}, {0}); printf(" %llu", r); if (!r) break; }
      }
      printf("\n");
    }
  }
  { // desde c = 8: una genérica
    Fin& R = FIN[8]; int c0 = 8; vector<size_t> idx; for (size_t k = 0; k < R.V.size(); k++) if (R.F[k]) idx.push_back(k);
    vector<array<char, 7>> sigue(idx.size());
    paralelo2(idx.size(), [&](size_t i, M2& M) {
      auto& w = R.V[idx[i]];
      for (int h = 0; h <= c0 - 2; h++) { M.poner2(c0 + 1, corrida(w.p, h, 1), corrida(w.q, h, 1)); sigue[i][h] = (M.raiz() ? 0 : M.fallas(0, {0}, {0})) > 0; }
    });
    printf("Desde c=8, una genérica (c = 9): ventanas con falla=%zu ; conservan fallas según el hueco:", idx.size());
    for (int h = 0; h <= c0 - 2; h++) { int s = 0; for (auto& x : sigue) s += x[h]; printf(" h=%d: %d%s", h, s, h < c0 - 2 ? " ;" : "\n"); }
  }
  cerrar(6);
}

// ================= Parte 7 =================
struct Red { int c2; Par p2, q2; vector<int> mapa; };
static Red reducir(int c, const Par& p, const Par& q) { // quita las genéricas; n y g quedan
  int lo = (1 << (c - 2)) - 1, en = (letras(p) | letras(q)) & lo; Red r; r.mapa.assign(c, -1); int k = 0;
  for (int x = 0; x < c; x++) if (x >= c - 2 || (en >> x & 1)) r.mapa[x] = k++;
  r.c2 = k; for (auto& a : p) r.p2.push_back({r.mapa[a.first], r.mapa[a.second]}); for (auto& a : q) r.q2.push_back({r.mapa[a.first], r.mapa[a.second]});
  return r;
}
static void revivir(int c, bool conPareja, bool soloB) {
  vector<Par> A, B; empar(c - 1, 3, A); empar(c, 3, B); int lo = (1 << (c - 2)) - 1; u64 conB = 0;
  vector<Ventana> V;
  for (auto& p : A) for (auto& q : B) {
    if (((letras(p) | letras(q)) & lo) == lo || !compat(p, c - 1, q)) continue;
    conB += condB(p, q); if (soloB && !condB(p, q)) continue; V.push_back({c, p, q});
  }
  struct S { u64 fl = 0, flRev = 0, fp = 0, fpRev = 0, herencia = 0; string ej; };
  vector<S> res(V.size());
  paralelo2(V.size(), [&](size_t k, M2& M) {
    auto& w = V[k]; S& r = res[k]; Red rd = reducir(c, w.p, w.q); M2 Mr; Mr.poner2(rd.c2, rd.p2, rd.q2);
    auto mejor = [&](const vector<int>& D) { // mejor estado entre las reducciones: todo orden de cada pareja partida
      int np = 0; for (int b : D) np += (b & (b - 1)) != 0; int mj = 0;
      for (int s = 0; s < (1 << np) && mj < 2; s++) {
        vector<int> L; int j = 0;
        for (int b : D) { if (b & (b - 1)) { int x = __builtin_ctz(b), y = 31 - __builtin_clz(b); if (s >> j & 1) swap(x, y); j++; L.push_back(x); L.push_back(y); } else L.push_back(__builtin_ctz(b)); }
        vector<int> L2; for (int x : L) if (rd.mapa[x] >= 0) L2.push_back(1 << rd.mapa[x]);
        mj = max(mj, Mr.estado(L2));
      }
      return mj;
    };
    auto anotar = [&](const vector<int>& D, const Par& p2) {
      int mj = mejor(D); if (mj == 2) r.herencia++; bool rev = mj == 0;
      if (p2.empty()) { r.fl++; r.flRev += rev; } else { r.fp++; r.fpRev += rev; }
      if (rev && r.ej.empty()) r.ej = "W_" + to_string(c - 2) + "=" + str(p2) + " W_" + to_string(c - 1) + "=" + str(w.p) + " W_" + to_string(c) + "=" + str(w.q) + " C=" + sd(D);
    };
    u64 F = fallasDe(M, w);
    if (F) { vector<string> o; string s; M.listaF(0, {0}, {0}, s, o, ~size_t(0)); for (auto& L : o) anotar(deLista(L), Par()); }
    if (conPareja) { M.poner2(c, w.p, w.q); vector<Par> W1; empar(c - 2, 1, W1);
      for (auto& p2 : W1) { if (!compat(p2, c - 2, w.p) || !compat(p2, c - 2, w.q)) continue; for (auto& D : dispos(p2, c - 2)) if (M.estado(D) == 1) anotar(D, p2); } }
  });
  u64 fl = 0, flR = 0, fp = 0, fpR = 0, vent = 0, ventR = 0, her = 0; string ej;
  for (auto& r : res) { her += r.herencia; fl += r.fl; flR += r.flRev; fp += r.fp; fpR += r.fpRev; vent += (r.fl + r.fp) > 0; ventR += (r.flRev + r.fpRev) > 0; if (ej.empty()) ej = r.ej; }
  printf("c=%d, ventanas no finales compatibles%s=%zu (con (b): %llu) ; con falla=%llu ; con falla revivida=%llu\n", c, soloB ? " con (b)" : "", V.size(), conB, vent, ventR);
  printf("   listas falla=%llu, revividas=%llu", fl, flR);
  if (conPareja) printf(" ; disposiciones falla con una pareja en W_%d=%llu, revividas=%llu\n", c - 2, fp, fpR); else printf(" ; disposiciones con parejas: no recorridas\n");
  if (!ej.empty()) printf("   primera falla revivida: %s\n", ej.c_str());
  printf("   reducciones con cadena (deben ser 0)=%llu\n", her);
  control(her == 0, "ninguna falla tiene una reducción con cadena");
}
struct UnPaso { // ¿B -> E para alguna E? Búsqueda sobre los prefijos de E.
  vector<int> P, bE; int g = 0, total = 0; unordered_map<u64, char> memo;
  bool rec(int V, int j) {
    while (j < (int)P.size()) {
      int s = pc(P[j]), v = pc(V); if (v > s + 1) return false;
      bool srv = (v == s && galeLit(P[j], V)) || (v == s + 1 && galeLit(V, P[j] | g));
      if (srv) { j++; continue; } break;
    }
    if (j == (int)P.size()) return true; // el total de E sirve al total de B por (ii)
    if (V == total) return false;
    u64 key = ((u64)V << 8) | j; auto it = memo.find(key); if (it != memo.end()) return it->second;
    bool r = false; for (int b : bE) if (!(V & b)) { if (rec(V | b, j)) { r = true; break; } }
    memo[key] = r; return r;
  }
  void poner(const Par& q, int c) { bE = bloq(q, c); g = 1 << (c - 1); total = (1 << c) - 1; }
  bool cont(const vector<int>& B) { P.clear(); int X = 0; for (int b : B) { X |= b; P.push_back(X); } P.pop_back(); memo.clear(); return rec(0, 0); }
};
static bool contLit(const vector<int>& B, const vector<vector<int>>& Es, int c) {
  Pref PB = prefLit(B); for (auto& e : Es) if (transLit(PB, prefLit(e), c - 1, 1 << (c - 1))) return true; return false;
}
static void unPasoB(int c) {
  vector<Par> A, Bm; empar(c - 1, 3, A); empar(c, 3, Bm); UnPaso U;
  u64 nv = 0, nb = 0, muertas = 0, ventMuertas = 0, disLit = 0; string ej;
  for (auto& p : A) for (auto& q : Bm) {
    if (!compat(p, c - 1, q) || !condB(p, q)) continue;
    nv++; U.poner(q, c); auto Bs = dispos(p, c - 1); vector<vector<int>> Es; if (c <= 8) Es = dispos(q, c); u64 mu = 0;
    for (auto& B : Bs) { nb++; bool r = U.cont(B); if (c <= 8 && r != contLit(B, Es, c)) disLit++; if (!r) { mu++; if (ej.empty()) ej = "W_" + to_string(c - 1) + "=" + str(p) + " W_" + to_string(c) + "=" + str(q) + " B=" + sd(B); } }
    muertas += mu; ventMuertas += mu > 0;
  }
  printf("un paso, c=%d, ventanas compatibles con (b), finales o no=%llu ; disposiciones B de W_%d=%llu ; sin continuación=%llu (en %llu ventanas)\n", c, nv, c - 1, nb, muertas, ventMuertas);
  if (c <= 8) control(disLit == 0, "la búsqueda de un paso coincide con la fuerza bruta literal");
  if (!ej.empty()) printf("   primera B sin continuación: %s\n", ej.c_str());
}
static void parte7() {
  abrir(7, "Condición (b): base del Lema K3(b), fallas revividas y un paso");
  for (int c = 7; c <= 9; c++) {
    Fin& R = FIN[c]; if (R.c != c) continue; u64 v = 0, vf = 0, f = 0;
    for (size_t k = 0; k < R.V.size(); k++) if (condB(R.V[k].p, R.V[k].q)) { v++; vf += R.F[k] > 0; f += R.F[k]; }
    printf("base del Lema K3(b), c=%d: ventanas finales con (b)=%llu ; con falla=%llu ; fallas=%llu\n", c, v, vf, f);
  }
  revivir(8, true, false);
  if (!PRUEBA) revivir(9, false, true);
  unPasoB(8); unPasoB(9);
  cerrar(7);
}

// ================= Parte 8 =================
static void familia(int c, Par& P, Par& Q, vector<int>& C) {
  int n = c - 2, k = c - 3; P = {{0, 1}, {2, 4}, {3, n}}; Q = {{0, 4}, {1, n}, {2, 3}};
  C = {1 << 2, 1 << 0, 1 << 3, 1 << 4}; for (int z = 5; z <= k - 1; z++) C.push_back(1 << z); C.push_back(1 << 1); C.push_back(1 << k);
}
static vector<int> UMB;
static bool galeU(int X, int Y) { for (int t : UMB) if (pc(X >> t) > pc(Y >> t)) return false; return true; }
static bool transU(const Pref& D, const Pref& E, int m, int g) {
  for (int k = 0; k <= m; k++) if (D[k] >= 0) { bool ok = (E[k] >= 0 && galeU(D[k], E[k])) || (E[k + 1] >= 0 && galeU(E[k + 1], D[k] | g)); if (!ok) return false; }
  return true;
}
static vector<vector<int>> bordes(int c) { // disposiciones de W_{c-1} que empiezan con [2,4] y terminan con [3,n]
  int n = c - 2; vector<int> medio{1 << 0 | 1 << 1}; for (int z = 5; z <= c - 3; z++) medio.push_back(1 << z);
  sort(medio.begin(), medio.end()); vector<vector<int>> o;
  do { vector<int> B{1 << 2 | 1 << 4}; for (int b : medio) B.push_back(b); B.push_back(1 << 3 | 1 << n); o.push_back(B); } while (next_permutation(medio.begin(), medio.end()));
  return o;
}
static void parte8() {
  abrir(8, "Proposición J3: controles");
  printf("W_{c-1}: {0,1}{2,4}{3,n} ; W_c: {0,4}{1,n}{2,3} ; C = 2,0,3,4,5,...,c-4,1,c-3 ; sueltas de W_{c-1}: 5..c-3\n");
  for (int c = 8; c <= 13; c++) {
    Par P, Q; vector<int> C; familia(c, P, Q, C); Rasgo r = rasgos(c, P, Q); int lo = (1 << (c - 2)) - 1, gen = lo & ~(letras(P) | letras(Q));
    printf("c=%d: C=%s ; compatibles=%s ; genéricas=%d, de la %d a la %d ; (a)=%d (b)=%d (c)=%d (d)=%d\n", c, sd(C).c_str(), compat(P, c - 1, Q) ? "sí" : "no",
           pc(gen), gen ? __builtin_ctz(gen) : -1, gen ? 31 - __builtin_clz(gen) : -1, r.a, r.b, r.c, r.d);
  }
  printf("Definición literal, c = 8 a 10:\n");
  for (int c = 8; c <= 10; c++) {
    int n = c - 2, g = c - 1, k = c - 3; Par P, Q; vector<int> C; familia(c, P, Q, C); Pref PC = prefLit(C);
    int b24 = 1 << 2 | 1 << 4, b3n = 1 << 3 | 1 << n, b01 = 1 << 0 | 1 << 1;
    vector<int> B0{b24, b01}; for (int z = 5; z <= k; z++) B0.push_back(1 << z); B0.push_back(b3n);
    bool c1 = transLit(PC, prefLit(B0), c - 2, 1 << n);
    auto Bs = dispos(P, c - 1), Es = dispos(Q, c); vector<Pref> PE; for (auto& e : Es) PE.push_back(prefLit(e));
    u64 conts = 0, forma = 0, nb = 0, nbViva = 0, cadenas = 0;
    for (auto& B : Bs) {
      Pref PB = prefLit(B); bool esC = transLit(PC, PB, c - 2, 1 << n), borde = B.front() == b24 && B.back() == b3n, viva = false;
      if (esC || borde) for (auto& e : PE) if (transLit(PB, e, c - 1, 1 << g)) { viva = true; break; }
      if (esC) { conts++; forma += borde; cadenas += viva; }
      if (borde) { nb++; nbViva += viva; }
    }
    printf("   c=%d: B0=%s es continuación=%s ; continuaciones de C=%llu, con la forma [2,4]...[3,n]=%llu ; B con la forma=%llu, con continuación=%llu ; cadenas de C=%llu\n",
           c, sd(B0).c_str(), c1 ? "sí" : "no", conts, forma, nb, nbViva, cadenas);
    control(c1 && conts == forma && nbViva == 0 && cadenas == 0, "C es falla por la definición literal");
  }
  printf("Búsqueda de un paso (continuaciones de C por la definición literal), c = 8 a 13:\n");
  for (int c = 8; c <= 13; c++) {
    int n = c - 2; Par P, Q; vector<int> C; familia(c, P, Q, C); Pref PC = prefLit(C); UnPaso U; U.poner(Q, c);
    int b24 = 1 << 2 | 1 << 4, b3n = 1 << 3 | 1 << n; u64 conts = 0, forma = 0, vivas = 0, nb = 0, nbViva = 0;
    for (auto& B : dispos(P, c - 1)) if (transLit(PC, prefLit(B), c - 2, 1 << n)) { conts++; forma += B.front() == b24 && B.back() == b3n; vivas += U.cont(B); }
    for (auto& B : bordes(c)) { nb++; nbViva += U.cont(B); }
    printf("   c=%d: continuaciones de C=%llu, con la forma=%llu, con continuación en W_c=%llu ; B con la forma=%llu, con continuación=%llu\n", c, conts, forma, vivas, nb, nbViva);
    control(conts > 0 && conts == forma && vivas == 0 && nbViva == 0, "C es falla y ninguna B con la forma sigue");
  }
  printf("Motor de la vigésima nota, c = 8 a 11 (estado: 0 muerta, 1 falla, 2 con cadena):");
  for (int c = 8; c <= 11; c++) { Par P, Q; vector<int> C; familia(c, P, Q, C); M2 M; M.poner2(c, P, Q); printf(" c=%d: %d%s", c, M.estado(C), c < 11 ? " ;" : "\n"); }
  printf("Afirmación J3.2 con solo los umbrales 2 y 3, c = 8 a 13:\n");
  for (int c = 8; c <= 13; c++) {
    int n = c - 2; Par P, Q; vector<int> C; familia(c, P, Q, C); Pref PC = prefLit(C); UMB = {2, 3};
    int b24 = 1 << 2 | 1 << 4, b3n = 1 << 3 | 1 << n; u64 cont = 0, malas = 0;
    for (auto& B : dispos(P, c - 1)) if (transU(PC, prefLit(B), c - 2, 1 << n)) { cont++; malas += !(B.front() == b24 && B.back() == b3n); }
    printf("   c=%d: B que pasan los umbrales 2 y 3=%llu ; sin la forma=%llu\n", c, cont, malas);
    control(malas == 0, "los umbrales 2 y 3 dan la forma");
  }
  printf("Afirmación J3.3 (Lema de los bordes) con solo los umbrales 2 y 4, c = 8 a 11:\n");
  for (int c = 8; c <= 11; c++) {
    Par P, Q; vector<int> C; familia(c, P, Q, C); auto Es = dispos(Q, c); vector<Pref> PE; for (auto& e : Es) PE.push_back(prefLit(e));
    u64 pares = 0, vivosU = 0, vivosL = 0; UMB = {2, 4};
    for (auto& B : bordes(c)) { Pref PB = prefLit(B); for (auto& e : PE) { pares++; vivosU += transU(PB, e, c - 1, 1 << (c - 1)); vivosL += transLit(PB, e, c - 1, 1 << (c - 1)); } }
    printf("   c=%d: pares (B,E)=%llu ; pasan los umbrales 2 y 4=%llu ; pasan todos los umbrales=%llu\n", c, pares, vivosU, vivosL);
    control(vivosU == 0 && vivosL == 0, "ningún par (B,E) pasa");
  }
  { // la reducción: c = 7, sin genéricas
    int c = 7; Par P{{0, 1}, {2, 4}, {3, 5}}; vector<int> C{1 << 2, 1 << 0, 1 << 3, 1 << 4, 1 << 1}; Pref PC = prefLit(C); u64 k = 0;
    for (auto& B : dispos(P, c - 1)) k += transLit(PC, prefLit(B), c - 2, 1 << (c - 2));
    printf("Reducción: c=7, W_6=%s, C=%s: continuaciones por la definición literal=%llu\n", str(P).c_str(), sd(C).c_str(), k);
    control(k == 0, "la reducción está muerta");
  }
  printf("Intento fallido: Afirmación J3.3 con cuatro prefijos propios de B (el primero, el anterior a [0,1], el que termina en [0,1] y el último) y todos los umbrales, c = 8 a 10:\n");
  for (int c = 8; c <= 10; c++) {
    Par P, Q; vector<int> C; familia(c, P, Q, C); int g = c - 1, b01 = 1 << 0 | 1 << 1; auto Es = dispos(Q, c); vector<Pref> PE; for (auto& e : Es) PE.push_back(prefLit(e));
    u64 pares = 0, vivos = 0, escapan = 0;
    for (auto& B : bordes(c)) {
      size_t i01 = 0; for (size_t i = 0; i < B.size(); i++) if (B[i] == b01) i01 = i;
      vector<int> masc; vector<char> clave; int X = 0;
      for (size_t i = 0; i + 1 < B.size(); i++) { X |= B[i]; masc.push_back(X); clave.push_back(i == 0 || i + 1 == i01 || i == i01 || i + 2 == B.size()); }
      for (auto& E : PE) {
        pares++; bool muere = false, enCuatro = false;
        for (size_t s = 0; s < masc.size(); s++) { int Y = masc[s], k = pc(Y); bool ok = (E[k] >= 0 && galeLit(Y, E[k])) || (E[k + 1] >= 0 && galeLit(E[k + 1], Y | 1 << g)); if (!ok) { muere = true; if (clave[s]) enCuatro = true; } }
        if (!muere) vivos++; else if (!enCuatro) escapan++;
      }
    }
    printf("   c=%d: pares (B,E)=%llu ; vivos=%llu ; sin prefijo que falle entre los cuatro=%llu\n", c, pares, vivos, escapan);
  }
  cerrar(8);
}

// ================= Parte 9 =================
struct Excep { string ventana; Par P3, P2, P1, Q; string D; };
static void tres(int c, vector<Excep>& EX) {
  vector<Par> A, B; empar(c - 1, 3, A); empar(c, 3, B);
  struct W { Par p; vector<vector<int>> d; }; vector<W> w2, w3;
  for (int t = 0; 2 * t <= c - 2; t++) { vector<Par> o; empar(c - 2, t, o); for (auto& p : o) w2.push_back({p, dispos(p, c - 2)}); }
  for (int t = 0; 2 * t <= c - 3; t++) { vector<Par> o; empar(c - 3, t, o); for (auto& p : o) w3.push_back({p, dispos(p, c - 3)}); }
  vector<Ventana> V; for (auto& p : A) for (auto& q : B) if (compat(p, c - 1, q)) V.push_back({c, p, q});
  struct R { u64 viC[8] = {0}, faC[8] = {0}, casD[8] = {0}, exD[8] = {0}; vector<Excep> ex; };
  vector<R> res(V.size());
  paralelo2(V.size(), [&](size_t k, M2& M) {
    auto& p = V[k].p; auto& q = V[k].q; R& r = res[k]; M.poner2(c, p, q);
    for (auto& w : w2) {
      int t = w.p.size(); if (!compat(w.p, c - 2, p) || !compat(w.p, c - 2, q)) continue;
      vector<char> e(w.d.size()); bool hf = false;
      for (size_t x = 0; x < w.d.size(); x++) { e[x] = M.estado(w.d[x]); r.viC[t] += e[x] > 0; if (e[x] == 1) { r.faC[t]++; hf = true; } }
      if (!hf) continue;
      for (auto& u : w3) {
        if (!compat(u.p, c - 3, w.p) || !compat(u.p, c - 3, p) || !compat(u.p, c - 3, q)) continue;
        for (size_t x = 0; x < u.d.size(); x++) {
          bool f = false, ok = false;
          for (size_t y = 0; y < w.d.size(); y++) if (e[y] && !(ok && f)) if (trLit(u.d[x], w.d[y], c - 3)) { if (e[y] == 2) ok = true; else f = true; }
          if (f) { r.casD[t]++; if (!ok) { r.exD[t]++;
            string ven = "W_" + to_string(c - 3) + "=" + str(u.p) + " W_" + to_string(c - 2) + "=" + str(w.p) + " W_" + to_string(c - 1) + "=" + str(p) + " W_" + to_string(c) + "=" + str(q);
            r.ex.push_back({ven, u.p, w.p, p, q, sd(u.d[x])}); } }
        }
      }
    }
  });
  u64 viC[8] = {0}, faC[8] = {0}, casD[8] = {0}, exD[8] = {0};
  for (auto& r : res) { for (int t = 0; t < 8; t++) { viC[t] += r.viC[t]; faC[t] += r.faC[t]; casD[t] += r.casD[t]; exD[t] += r.exD[t]; } for (auto& x : r.ex) EX.push_back(x); }
  printf("c=%d: ventanas compatibles con tres parejas en W_%d y tres en W_%d=%zu\n", c, c - 1, c, V.size());
  for (int t = 0; t < 8; t++) if (viC[t]) printf("   parejas de W_%d=%d: C con continuación=%llu ; fallas=%llu ; D con una continuación falla=%llu ; excepciones=%llu\n", c - 2, t, viC[t], faC[t], casD[t], exD[t]);
  for (auto& x : EX) printf("   excepción: %s D=%s\n", x.ventana.c_str(), x.D.c_str());
}
static void cuatro(int c, const vector<Excep>& EX) {
  map<string, const Excep*> ven; map<string, int> cuenta; for (auto& x : EX) { ven[x.ventana] = &x; cuenta[x.ventana]++; }
  printf("c=%d: ventanas de cuatro palabras con excepciones=%zu\n", c, ven.size());
  for (auto& [v, k] : cuenta) printf("   %s: excepciones=%d\n", v.c_str(), k);
  u64 casF = 0, exF = 0;
  for (auto& [clave, x] : ven) {
    M2 M; M.poner2(c, x->P1, x->Q);
    auto C2 = dispos(x->P2, c - 2); vector<char> e2(C2.size()); for (size_t y = 0; y < C2.size(); y++) e2[y] = M.estado(C2[y]);
    auto D3 = dispos(x->P3, c - 3); vector<char> tiene3(D3.size()), excep(D3.size());
    for (size_t i = 0; i < D3.size(); i++) { bool f = false, ok = false; for (size_t y = 0; y < C2.size(); y++) if (e2[y] && trLit(D3[i], C2[y], c - 3)) { if (e2[y] == 2) ok = true; else f = true; } tiene3[i] = ok; excep[i] = f && !ok; }
    for (int t = 0; 2 * t <= c - 4; t++) { vector<Par> o; empar(c - 4, t, o);
      for (auto& P4 : o) { if (!compat(P4, c - 4, x->P3) || !compat(P4, c - 4, x->P2) || !compat(P4, c - 4, x->P1) || !compat(P4, c - 4, x->Q)) continue;
        for (auto& F : dispos(P4, c - 4)) { bool aEx = false, ok = false;
          for (size_t i = 0; i < D3.size(); i++) if (trLit(F, D3[i], c - 4)) { if (tiene3[i]) ok = true; if (excep[i]) aEx = true; }
          if (aEx) { casF++; if (!ok) { exF++; printf("   F sin cadena de cuatro pasos: W_%d=%s %s F=%s\n", c - 4, str(P4).c_str(), clave.c_str(), sd(F).c_str()); } } } } }
  }
  printf("cuatro pasos, c=%d: F de W_%d con una continuación excepción=%llu ; sin cadena de cuatro pasos=%llu\n", c, c - 4, casF, exF);
}
static void parte9() {
  abrir(9, "Tres y cuatro pasos");
  vector<Excep> E7, E8; tres(7, E7);
  if (!PRUEBA) {
    tres(8, E8); cuatro(8, E8);
    Par P, Q; vector<int> C; familia(8, P, Q, C); int k = 0; for (auto& x : E8) k += x.P1 == P && x.Q == Q;
    printf("excepciones en la ventana de la Proposición J3 con c=8 (W_7=%s, W_8=%s)=%d\n", str(P).c_str(), str(Q).c_str(), k);
  }
  cerrar(9);
}

// ================= Parte 10 =================
// Base del Lema K3(b) con c = 10. Una falla pide una continuación B sin continuación en W_c.
// Si toda B de W_{c-1} tiene continuación, ninguna lista es falla. Las demás ventanas pasan por el motor.
static void parte10() {
  abrir(10, "Condición (b) con c = 10: base del Lema K3(b) con |L| <= 8");
  int c = 10, m = c - 2; vector<Ventana> V; u64 conB = 0;
  for (auto& w : ventanas(c, 3, 3, true, true)) if (condB(w.p, w.q)) { if (!PRUEBA || conB % 100 == 0) V.push_back(w); conB++; }
  printf("c=%d: ventanas finales compatibles con (b)=%llu ; recorridas=%zu\n", c, conB, V.size());
  control(conB == VB[c], "coincide con la parte 2");
  struct S { u64 nb = 0, muertas = 0, fallas = 0, litB = 0, disLit = 0; };
  vector<S> res(V.size());
  paralelo2(V.size(), [&](size_t k, M2& M) {
    auto& w = V[k]; S& s = res[k]; UnPaso U; U.poner(w.q, c); bool lit = k % 100 == 0;
    vector<vector<int>> Es; if (lit) Es = dispos(w.q, c);
    for (auto& B : dispos(w.p, c - 1)) { s.nb++; bool r = U.cont(B); s.muertas += !r; if (lit) { s.litB++; s.disLit += r != contLit(B, Es, c); } }
    if (s.muertas) s.fallas = fallasDe(M, w);
  });
  u64 nb = 0, mu = 0, vmu = 0, vf = 0, f = 0, litV = 0, litB = 0, disLit = 0;
  for (auto& s : res) { nb += s.nb; mu += s.muertas; vmu += s.muertas > 0; vf += s.fallas > 0; f += s.fallas; litV += s.litB > 0; litB += s.litB; disLit += s.disLit; }
  printf("   disposiciones B de W_%d=%llu ; sin continuación=%llu, en %llu ventanas\n", c - 1, nb, mu, vmu);
  printf("   en las demás ventanas toda B sigue: no hay fallas. Ventanas que pasan por el motor=%llu ; con falla=%llu ; fallas=%llu\n", vmu, vf, f);
  printf("   definición literal, una ventana recorrida de cada 100: ventanas=%llu ; disposiciones B=%llu ; distintas=%llu\n", litV, litB, disLit);
  control(disLit == 0, "la búsqueda de un paso coincide con la definición literal");
  { // las listas de las tres primeras ventanas con alguna B sin continuación, por la definición literal
    int hechas = 0; u64 dis = 0;
    for (size_t k = 0; k < V.size() && hechas < 3; k++) if (res[k].muertas) {
      hechas++; auto& w = V[k]; auto Bs = dispos(w.p, c - 1), Es = dispos(w.q, c);
      vector<Pref> PB; vector<char> viva; u64 muL = 0;
      for (auto& B : Bs) { PB.push_back(prefLit(B)); viva.push_back(contLit(B, Es, c)); muL += !viva.back(); }
      string s = "01234567"; u64 fl = 0, nl = 0;
      do {
        Pref PC = prefLit(deLista(s)); bool cont = false, cad = false;
        for (size_t b = 0; b < PB.size() && !cad; b++) if (transLit(PC, PB[b], m, 1 << m)) { cont = true; cad = viva[b]; }
        fl += cont && !cad; nl++;
      } while (next_permutation(s.begin(), s.end()));
      dis += fl != res[k].fallas || muL != res[k].muertas;
      printf("   definición literal: W_%d=%s W_%d=%s ; B sin continuación=%llu (búsqueda: %llu) ; listas=%llu ; listas falla=%llu (motor: %llu)\n",
             c - 1, str(w.p).c_str(), c, str(w.q).c_str(), muL, res[k].muertas, nl, fl, res[k].fallas);
    }
    control(dis == 0, "la búsqueda y el motor coinciden con la definición literal en esas ventanas");
  }
  cerrar(10);
}

int main(int argc, char** argv) {
  iniciar(); PRUEBA = argc > 1 && string(argv[1]) == "prueba";
  printf("Control de TRES_TERNAS_TRES_EN_EL_MEDIO.md%s\n", PRUEBA ? " (prueba rápida: sin c = 9 ni tres pasos con c = 8; parte 10 con una ventana de cada 100)" : "");
  parte1(); parte2(); parte3(); parte4(); parte5(); parte6(); parte7(); parte8(); parte9(); parte10();
  printf("\nRESULTADO: %s\n", TODO_OK ? "todos los controles dan OK" : "HAY CONTROLES QUE FALLAN");
  return TODO_OK ? 0 : 1;
}
