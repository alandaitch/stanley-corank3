// Control de TRES_TERNAS_DOS_EN_EL_MEDIO.md: dos parejas en W_{c-1} y tres en W_c.
// Claude Opus (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este programa.
//
// Modelo: orden por peso puro y pila de un lado. "Servir" y "transición" son los del puente.
// Una lista C es una disposición sin parejas. "Falla": C tiene continuación en W_{c-1} y no tiene
// cadena C -> B -> E. "Cerrada": C no tiene cadena. Las letras nuevas son n = c-2 y g = c-1.
//
// Partes:
//   1  autopruebas: bases de S3, S3' y del caso cruzado (nota CIMA_TRES_TERNAS.md).
//   2  comparación con la definición literal, c <= 7.
//   3  casos finales con dos y tres parejas en W_{c-1}; bases de los Lemas K, K' y Q.
//   4  Lema Q con un testigo genérico.
//   5  Proposición J.
//   6  dos ejemplos de c = 10, por fuerza bruta literal.
//   7  letras genéricas agregadas a las ventanas con falla de c = 6.
//   8  tres pasos.
//   9  intento fallido: la Proposición I con otra pareja en el medio.
//  10  (solo con el argumento 10) Lema K (b) con c = 11.
//  11  (solo con el argumento 11) fallas de c = 10 con la hipótesis del Lema Q, fuera de la excepción.
// Compilar: clang++ -O2 -std=c++17 -o control_medio_doble control_medio_doble.cpp
// Usar:     ./control_medio_doble            partes 1 a 9
//           ./control_medio_doble 3 8        solo las partes 3 y 8
//           ./control_medio_doble 10         y ./control_medio_doble 11: partes largas o tardías
// Es determinista. Las partes 3, 4 y 10 usan 4 hilos; el resultado no depende del reparto.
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

// ================= Parte 1 =================
static bool parte1() {
  bool ok = true; M2 M;
  u64 v3 = 0, l3 = 0, c3 = 0;
  for (int c = 6; c <= 8; c++) for (auto& w : ventanas(c, 0, 3, true, true)) { M.poner(c, w.p, w.q); v3++; l3 += Motor::fac(c - 2); c3 += M.cerradas(); }
  printf("S3 (W_{c-1} sin parejas, tres en W_c, c = 6 a 8): ventanas=%llu listas=%llu sin_cadena=%llu\n", v3, l3, c3);
  ok &= fin_ok(v3 == 60 && l3 == 14760 && c3 == 0, "esperado 60, 14 760, 0");
  u64 vs = 0, cs = 0, vx = 0, fx = 0, lx = 0;
  for (int c = 6; c <= 10; c++) for (auto& w : ventanas(c, 1, 3, true, true)) {
    M.poner(c, w.p, w.q); u64 r = M.cerradas();
    if (nsep(w.q) >= 1) { vs++; cs += r; } else { vx++; fx += r > 0; lx += r; }
  }
  printf("S3' (una pareja en W_{c-1}, dos de W_c separadas, c = 6 a 10): ventanas=%llu sin_cadena=%llu\n", vs, cs);
  ok &= fin_ok(vs == 2358 && cs == 0, "esperado 2358, 0");
  printf("caso cruzado (una pareja en W_{c-1}, tres cruzadas en W_c): ventanas=%llu con_cerradas=%llu cerradas=%llu\n", vx, fx, lx);
  ok &= fin_ok(vx == 1572 && fx == 20 && lx == 1808, "esperado 1572, 20, 1808");
  return ok;
}

// ================= Parte 2 =================
static bool parte2() {
  bool ok = true; M2 M;
  struct Gr { int i, c; } gr[] = {{0, 6}, {0, 7}, {1, 6}, {1, 7}, {2, 6}, {2, 7}, {3, 7}};
  for (auto& G : gr) {
    int c = G.c, m = c - 2; u64 nv = 0, nd = 0, dis = 0, disCuenta = 0;
    vector<Par> W2; for (int t = 0; 2 * t <= m; t++) empar(m, t, W2);
    for (auto& w : ventanas(c, G.i, 3, true, G.i > 0)) {
      nv++; M.poner2(c, w.p, w.q);
      auto Bs = dispos(w.p, c - 1), Es = dispos(w.q, c);
      vector<Pref> PB, PE; for (auto& b : Bs) PB.push_back(prefLit(b)); for (auto& e : Es) PE.push_back(prefLit(e));
      vector<char> viva(PB.size());
      for (size_t b = 0; b < PB.size(); b++) for (auto& e : PE) if (transLit(PB[b], e, c - 1, 1 << (c - 1))) { viva[b] = 1; break; }
      u64 fl = 0, cl = 0;
      for (auto& p2 : W2) for (auto& C : dispos(p2, m)) {
        Pref PC = prefLit(C); bool cont = false, cad = false;
        for (size_t b = 0; b < PB.size(); b++) if (transLit(PC, PB[b], m, 1 << m)) { cont = true; if (viva[b]) { cad = true; break; } }
        int lit = cad ? 2 : cont ? 1 : 0; nd++;
        if (lit != M.estado(C)) dis++;
        if (p2.empty()) { fl += lit == 1; cl += lit != 2; }
      }
      // Las cuentas con poda deben coincidir con la cuenta literal.
      u64 f2 = fallasDe(M, w); M.poner(c, w.p, w.q); u64 c2 = M.cerradas();
      if (f2 != fl || c2 != cl) disCuenta++;
    }
    printf("i=%d c=%d: ventanas=%llu disposiciones de toda W_{c-2} comparadas=%llu discrepancias=%llu ; cuentas de listas distintas=%llu\n", G.i, c, nv, nd, dis, disCuenta);
    ok &= dis == 0 && disCuenta == 0;
  }
  fin_ok(ok, "la búsqueda coincide con la definición literal");
  return ok;
}

// ================= Parte 3 =================
struct Res { u64 f = 0, cer = 0; int kp = 0; u64 kpMal = 0; string ej; };
static bool condK(const Ventana& w, char x) {  // condiciones (a), (b), (c), (d) del Lema K
  int c = w.c; int lp = letras(w.p), lq = letras(w.q);
  int maxp = 31 - __builtin_clz(lp), minq = __builtin_ctz(lq);
  if (x == 'a') { int t = lq & ((1 << (c - 2)) - 1); return t && 31 - __builtin_clz(t) > maxp; }
  if (x == 'b') { for (auto& b : w.q) if (b.first > maxp) return true; return false; }
  if (x == 'c') return !(lp & lq);
  for (auto& a : w.p) if (a.second < minq) return true; return false;
}
static bool parte3() {
  bool ok = true;
  // base de K y K' (medio no separado, c <= 10); base de Q sin testigo (medio separado, c <= 8)
  u64 Kv[5] = {0}, Kf[5] = {0}, KPv = 0, KPf = 0, KPl = 0, KPmal = 0, Qv[11] = {0}, Qf[11] = {0}, Ql[11] = {0};
  u64 cerDist = 0, cerVent = 0;
  struct Gr { int i, c; } gr[] = {{2, 6}, {2, 7}, {2, 8}, {2, 9}, {2, 10}, {3, 7}, {3, 8}};
  for (auto& G : gr) {
    int c = G.c; double t0 = double(clock()) / CLOCKS_PER_SEC;
    auto V = ventanas(c, G.i, 3, true, true); vector<Res> R(V.size());
    bool conCer = c <= 8;
    paralelo(V.size(), [&](size_t k, M2& M) {
      auto& w = V[k]; Res& r = R[k]; r.f = fallasDe(M, w);
      if (G.i == 2 && r.f && !nsep(w.p) && !(letras(w.p) >> (c - 2) & 1)) {
        // Lema K': en cada falla, las dos parejas del medio no van una antes que la otra.
        M.poner2(c, w.p, w.q); vector<string> o; string s; M.listaF(0, {0}, {0}, s, o, ~size_t(0));
        for (auto& L : o) {
          int pos[16]; for (size_t i = 0; i < L.size(); i++) pos[L[i] - '0'] = i;
          int a0 = min(pos[w.p[0].first], pos[w.p[0].second]), a1 = max(pos[w.p[0].first], pos[w.p[0].second]);
          int b0 = min(pos[w.p[1].first], pos[w.p[1].second]), b1 = max(pos[w.p[1].first], pos[w.p[1].second]);
          if (a1 < b0 || b1 < a0) r.kpMal++;
        }
        if (o.size() != r.f) r.kpMal += 1000000;
      }
      if (r.f && G.i == 2 && nsep(w.p)) { M.poner2(c, w.p, w.q); vector<string> o; string s; M.listaF(0, {0}, {0}, s, o, 1); r.ej = o[0]; }
      if (conCer) { M.poner(c, w.p, w.q); r.cer = M.cerradas(); }
    });
    // Tablas
    u64 nv = V.size(), vf = 0, lf = 0, vc = 0, lc = 0; map<pair<int,int>, array<u64,3>> T;
    for (size_t k = 0; k < V.size(); k++) {
      auto& w = V[k]; auto& r = R[k]; vf += r.f > 0; lf += r.f; vc += r.cer > 0; lc += r.cer;
      auto& z = T[{min(nsep(w.p), 1), nsep(w.q)}]; z[0]++; z[1] += r.f > 0; z[2] += r.f;
      if (G.i != 2) continue;
      if (!nsep(w.p)) {
        if (conCer) { cerVent++; cerDist += r.cer != r.f; }
        bool alguna = false;
        for (int x = 0; x < 4; x++) if (condK(w, "abcd"[x])) { Kv[x]++; Kf[x] += r.f; alguna = true; }
        if (alguna) { Kv[4]++; Kf[4] += r.f; }
        if (!(letras(w.p) >> (c - 2) & 1)) { KPv++; KPf += r.f > 0; KPl += r.f; KPmal += r.kpMal; }
      } else if (nsep(w.q) >= 2 || condK(w, 'b')) {
        Qv[c]++; Qf[c] += r.f > 0; Ql[c] += r.f;
        if (r.f) printf("   falla con medio separado e hipotesis de Q: c=%d W_{c-1}=%s W_c=%s listas=%llu ejemplo C=%s\n",
                        c, str(w.p).c_str(), str(w.q).c_str(), (unsigned long long)r.f, r.ej.c_str());
      }
    }
    printf("i=%d c=%d: ventanas=%llu con_falla=%llu fallas=%llu listas=%llu", G.i, c, nv, vf, lf, nv * Motor::fac(c - 2));
    if (conCer) printf(" ; con_cerradas=%llu cerradas=%llu", vc, lc);
    printf(" ; procesador %.1f s\n", double(clock()) / CLOCKS_PER_SEC - t0);
    for (auto& z : T) printf("   medio %s, pares separados en W_c=%d: con_falla/ventanas=%llu/%llu fallas=%llu\n",
                             z.first.first ? "separado" : "no separado", z.first.second, z.second[1], z.second[0], z.second[2]);
    fflush(stdout);
  }
  printf("Medio no separado, c <= 8: ventanas=%llu ; ventanas con cerradas distintas de fallas=%llu\n", cerVent, cerDist);
  ok &= fin_ok(cerDist == 0, "con medio no separado, cerrada equivale a falla (Lema P, punto 1)");
  printf("Base del Lema K (medio no separado, c = 6 a 10):\n");
  for (int x = 0; x < 5; x++) printf("   condicion %s: ventanas=%llu fallas=%llu\n", x < 4 ? string(1, "abcd"[x]).c_str() : "alguna", Kv[x], Kf[x]);
  ok &= fin_ok(Kf[4] == 0, "base del Lema K sin fallas");
  printf("Base del Lema K' (medio no separado, n fuera del medio, c = 6 a 10): ventanas=%llu con_falla=%llu fallas=%llu ; fallas con una pareja del medio antes que la otra=%llu\n", KPv, KPf, KPl, KPmal);
  ok &= fin_ok(KPmal == 0, "base del Lema K'");
  printf("Lema Q sin testigo (medio separado; dos pares separados en W_c o condicion b):\n");
  u64 q8 = 0; for (int c = 6; c <= 10; c++) { printf("   c=%d: ventanas=%llu con_falla=%llu fallas=%llu\n", c, Qv[c], Qf[c], Ql[c]); if (c <= 8) q8 += Ql[c]; }
  ok &= fin_ok(q8 == 0, "base del Lema Q, c <= 8, sin fallas");
  return ok;
}

// ================= Parte 4 =================
static bool parte4() {
  bool ok = true;
  for (int c = 7; c <= 9; c++) {
    vector<Ventana> V; vector<Par> A, B; empar(c - 1, 2, A); empar(c, 3, B); int lo = (1 << (c - 2)) - 1;
    for (auto p : A) {
      sort(p.begin(), p.end()); if (!nsep(p)) continue;
      for (auto& q : B) {
        int f = lo & ~(letras(p) | letras(q)); if (pc(f) != 1) continue;
        int z = __builtin_ctz(f); if (!(p[1].first < z && z < p[1].second)) continue;
        Ventana w{c, p, q}; if (!(nsep(q) >= 2 || condK(w, 'b'))) continue;
        if (!compat(p, c - 1, q)) continue; V.push_back(w);
      }
    }
    vector<u64> R(V.size()); paralelo(V.size(), [&](size_t k, M2& M) { R[k] = fallasDe(M, V[k]); });
    u64 f = 0; for (auto x : R) f += x;
    printf("c=%d: ventanas con un testigo genérico z0, a2 < z0 < b2: %zu ; fallas=%llu\n", c, V.size(), f);
    ok &= f == 0;
  }
  fin_ok(ok, "base del Lema Q con testigo, sin fallas");
  return ok;
}

// ================= Parte 5 =================
static bool parte5() {
  bool ok = true; M2 M;
  for (int c = 6; c <= 9; c++) for (int v = 0; v < 2; v++) {
    int y = c - 6, A = c - 5, B = c - 4, m = c - 3, n = c - 2, g = c - 1;
    Par P = v ? Par{{A, n}, {B, m}} : Par{{A, m}, {B, n}}, Q{{y, g}, {A, B}, {m, n}}; M.poner2(c, P, Q);
    vector<int> C(c - 2); for (int i = 0; i < c - 2; i++) C[i] = i; u64 t = 0, f = 0, d = 0;
    do {
      vector<int> D, K; for (int x : C) { D.push_back(1 << x); if (x >= y) K.push_back(x); }
      bool h = K[0] != y && K[3] != y; int e = M.estado(D); t++; f += e == 1; d += (e == 1) != h;
    } while (next_permutation(C.begin(), C.end()));
    printf("c=%d W_{c-1}=%s W_c=%s: listas=%llu fallas=%llu ; discrepancias con la condición=%llu\n", c, str(P).c_str(), str(Q).c_str(), t, f, d);
    ok &= d == 0;
  }
  fin_ok(ok, "las fallas son exactamente las listas de la Proposición J");
  return ok;
}

// ================= Parte 6 =================
static bool ejemplo10(Par P, Par Q, vector<int> C, const char* nombre) {
  int c = 10; vector<int> D; for (int x : C) D.push_back(1 << x); Pref PC = prefLit(D);
  auto Bs = dispos(P, c - 1), Es = dispos(Q, c); vector<Pref> PE; for (auto& e : Es) PE.push_back(prefLit(e));
  u64 cont = 0, cad = 0;
  for (auto& b : Bs) { Pref PB = prefLit(b); if (!transLit(PC, PB, c - 2, 1 << (c - 2))) continue; cont++;
    for (auto& e : PE) if (transLit(PB, e, c - 1, 1 << (c - 1))) { cad++; break; } }
  printf("W_9=%s W_10=%s C=%s: disposiciones de W_9=%zu, de W_10=%zu ; continuaciones de C=%llu ; con continuación en W_10=%llu\n",
         str(P).c_str(), str(Q).c_str(), nombre, Bs.size(), Es.size(), cont, cad);
  M2 M; M.poner2(c, P, Q); int e = M.estado(D); printf("   estado por la búsqueda: %d (1 = falla)\n", e);
  return fin_ok(cont > 0 && cad == 0 && e == 1, "C es una falla, por fuerza bruta literal");
}
static bool parte6() {
  bool a = ejemplo10({{0, 4}, {5, 6}}, {{0, 1}, {2, 3}, {7, 8}}, {0, 2, 5, 6, 3, 4, 1, 7}, "02563417");
  bool b = ejemplo10({{0, 6}, {7, 8}}, {{0, 1}, {2, 3}, {4, 5}}, {1, 2, 7, 0, 3, 4, 5, 6}, "12703456");
  return a && b;
}

// ================= Parte 7 =================
static void parte7() {
  int c0 = 6; M2 M;
  printf("Ventanas finales con falla de c=6. Agregamos e = 1, 2, 3 genéricas, todas en el hueco h de peso.\n");
  printf("El hueco h deja h letras más livianas. Cada cifra es la cantidad de fallas con c = 6+e.\n");
  for (auto& w : ventanas(c0, 2, 3, true, true)) {
    M.poner2(c0, w.p, w.q); u64 r0 = M.fallas(0, {0}, {0}); if (!r0) continue;
    printf("   %s %s fallas=%llu", str(w.p).c_str(), str(w.q).c_str(), (unsigned long long)r0);
    for (int h = 0; h <= c0 - 2; h++) {
      printf(" | h=%d:", h);
      for (int c = c0 + 1; c <= 9; c++) {
        int e = c - c0; auto f = [&](Par x) { for (auto& y : x) { if (y.first >= h) y.first += e; if (y.second >= h) y.second += e; } return x; };
        M.poner2(c, f(w.p), f(w.q)); u64 r = M.fallas(0, {0}, {0}); printf(" %llu", (unsigned long long)r); if (!r) break;
      }
    }
    printf("\n");
  }
}

// ================= Parte 8 =================
static bool trLit(const vector<int>& D, const vector<int>& C, int m) { return transLit(prefLit(D), prefLit(C), m, 1 << m); }
static string sd(const vector<int>& D) {
  string s; for (int b : D) { int x = __builtin_ctz(b); if (b & (b - 1)) { s += "["; s += char('0' + x); s += char('0' + 31 - __builtin_clz(b)); s += "]"; } else s += char('0' + x); }
  return s;
}
// modo 0: todas; 1: medio no separado y ventana con falla; 2: medio separado, muestra: cada ventana entra
// si el número sorteado por mt19937 (semilla 7) es múltiplo de N. Entra con probabilidad cercana a 1/N.
static void tres(int c, int modo, int N) {
  M2 M; vector<Par> A, B; empar(c - 1, 2, A); empar(c, 3, B);
  struct W { Par p; vector<vector<int>> d; }; vector<W> w2, w3;
  for (int t = 0; 2 * t <= c - 2; t++) { vector<Par> o; empar(c - 2, t, o); for (auto& p : o) w2.push_back({p, dispos(p, c - 2)}); }
  for (int t = 0; 2 * t <= c - 3; t++) { vector<Par> o; empar(c - 3, t, o); for (auto& p : o) w3.push_back({p, dispos(p, c - 3)}); }
  mt19937 R(7); u64 nv = 0, casD[8] = {0}, exD[8] = {0}, viC[8] = {0}, faC[8] = {0};
  map<pair<int,int>, vector<vector<char>>> tm;
  for (auto& p : A) for (auto& q : B) {
    if (!compat(p, c - 1, q)) continue;
    if (modo == 1 && nsep(p)) continue;
    if (modo == 2) { if (!nsep(p)) continue; if (R() % N) continue; }
    M.poner2(c, p, q);
    if (modo == 1) { M.poner(c, p, q); if (!M.cerradas()) continue; M.poner2(c, p, q); }
    nv++;
    for (int i = 0; i < (int)w2.size(); i++) {
      auto& w = w2[i]; int t = w.p.size(); if (!compat(w.p, c - 2, p) || !compat(w.p, c - 2, q)) continue;
      vector<char> e(w.d.size()); bool hf = false;
      for (size_t k = 0; k < w.d.size(); k++) { e[k] = M.estado(w.d[k]); viC[t] += e[k] > 0; if (e[k] == 1) { faC[t]++; hf = true; } }
      if (!hf) continue;
      for (int h = 0; h < (int)w3.size(); h++) {
        auto& u = w3[h]; if (!compat(u.p, c - 3, w.p) || !compat(u.p, c - 3, p) || !compat(u.p, c - 3, q)) continue;
        auto& T = tm[{h, i}];
        if (T.empty()) { T.resize(u.d.size()); for (size_t x = 0; x < u.d.size(); x++) { T[x].resize(w.d.size()); for (size_t y = 0; y < w.d.size(); y++) T[x][y] = trLit(u.d[x], w.d[y], c - 3); } }
        for (size_t x = 0; x < u.d.size(); x++) {
          bool f = false, okk = false;
          for (size_t y = 0; y < w.d.size(); y++) if (e[y] && T[x][y]) { if (e[y] == 2) okk = true; else f = true; }
          if (f) { casD[t]++; if (!okk) { exD[t]++;
            printf("   excepción: W_%d=%s W_%d=%s W_%d=%s W_%d=%s D=%s\n", c - 3, str(u.p).c_str(), c - 2, str(w.p).c_str(), c - 1, str(p).c_str(), c, str(q).c_str(), sd(u.d[x]).c_str()); } }
        }
      }
    }
  }
  const char* mm[] = {"todas", "medio no separado, ventanas con falla", "medio separado, muestra"};
  printf("c=%d, %s: ventanas=%llu\n", c, mm[modo], nv);
  if (modo == 2) printf("   regla de la muestra: generador mt19937 con semilla 7; una ventana entra si el número sorteado es múltiplo de %d.\n", N);
  for (int t = 0; t < 8; t++) if (viC[t])
    printf("   parejas de W_{c-2}=%d: C con continuacion=%llu fallas=%llu ; D con una continuacion falla=%llu excepciones=%llu\n", t, viC[t], faC[t], casD[t], exD[t]);
  fflush(stdout);
}
static void parte8() {
  printf("Una excepción es una D con alguna continuación falla y sin cadena hasta W_c.\n");
  printf("Las cuatro palabras son compatibles. Las ventanas no son finales.\n");
  tres(6, 0, 1); tres(7, 0, 1); tres(8, 1, 1); tres(8, 2, 12);
}

// ================= Parte 9 =================
static void parte9() {
  printf("W_{c-1}={a,b}{c-3,c-2}, W_c={w,c-3}{x,c-2}{y,c-1}, compatibles. Listas C con c-3 al final.\n");
  M2 M;
  for (int c = 6; c <= 8; c++) {
    int p = c - 3; u64 V = 0, nada = 0, F = 0, K = 0;
    for (int a = 0; a < p; a++) for (int b = a + 1; b < p; b++) for (int w = 0; w < p; w++) for (int x = 0; x < p; x++) for (int y = 0; y < p; y++) {
      if (w == x || x == y || w == y) continue;
      Par P{{a, b}, {p, c - 2}}, Q{{w, p}, {x, c - 2}, {y, c - 1}}; if (!compat(P, c - 1, Q)) continue; M.poner2(c, P, Q);
      vector<int> C(p); for (int i = 0; i < p; i++) C[i] = i; u64 z = 0;
      do { vector<int> D; for (int l : C) D.push_back(1 << l); D.push_back(1 << p); int e = M.estado(D); F += e == 1; z += e == 2; } while (next_permutation(C.begin(), C.end()));
      V++; nada += z == 0; K += z;
    }
    printf("c=%d: ventanas=%llu ; ventanas sin ninguna lista con cadena=%llu ; fallas=%llu ; con cadena=%llu\n", c, V, nada, F, K);
  }
}

// ================= Parte 10 =================
static void parte10() {
  int c = 11; vector<Ventana> V;
  for (auto& w : ventanas(c, 2, 3, true, true)) if (!nsep(w.p) && condK(w, 'b')) V.push_back(w);
  vector<u64> R(V.size()); paralelo(V.size(), [&](size_t k, M2& M) { R[k] = fallasDe(M, V[k]); });
  u64 f = 0; for (auto x : R) f += x;
  printf("c=11, medio no separado, condicion b: ventanas=%zu fallas=%llu\n", V.size(), f);
  fin_ok(f == 0, "Lema K (b) con |L| = 9");
}

// ================= Parte 11 =================
// Las 24 ventanas de c = 10 con fallas de la parte 3 (medio separado, hipotesis del Lema Q).
// Cuenta sus fallas fuera de la excepción del Lema P.
static Par leerPar(const char* s) { Par p; int a, b; while ((s = strchr(s, '{'))) { sscanf(s, "{%d,%d}", &a, &b); p.push_back({a, b}); s++; } return p; }
static void parte11() {
  const char* V[][2] = {
  {"{0,2}{5,6}", "{1,2}{3,4}{7,8}"},
  {"{0,2}{5,6}", "{1,2}{3,4}{7,9}"},
  {"{0,4}{5,6}", "{0,1}{2,3}{4,7}"},
  {"{0,4}{5,6}", "{0,1}{2,3}{5,7}"},
  {"{0,4}{5,6}", "{0,1}{2,3}{6,7}"},
  {"{0,4}{5,6}", "{0,1}{2,3}{7,8}"},
  {"{0,4}{5,6}", "{0,1}{2,3}{7,9}"},
  {"{0,6}{7,8}", "{0,1}{2,3}{4,5}"},
  {"{0,6}{7,8}", "{0,1}{2,4}{3,5}"},
  {"{0,6}{7,8}", "{0,1}{2,5}{3,4}"},
  {"{0,6}{7,8}", "{0,2}{1,3}{4,5}"},
  {"{1,4}{5,6}", "{0,1}{2,3}{4,7}"},
  {"{1,4}{5,6}", "{0,1}{2,3}{5,7}"},
  {"{1,4}{5,6}", "{0,1}{2,3}{6,7}"},
  {"{1,4}{5,6}", "{0,1}{2,3}{7,8}"},
  {"{1,4}{5,6}", "{0,1}{2,3}{7,9}"},
  {"{1,6}{7,8}", "{0,1}{2,3}{4,5}"},
  {"{1,6}{7,8}", "{0,1}{2,4}{3,5}"},
  {"{1,6}{7,8}", "{0,1}{2,5}{3,4}"},
  {"{1,6}{7,8}", "{0,3}{1,2}{4,5}"},
  {"{2,6}{7,8}", "{0,2}{1,3}{4,5}"},
  {"{2,6}{7,8}", "{0,3}{1,2}{4,5}"},
  {"{3,6}{7,8}", "{0,2}{1,3}{4,5}"},
  {"{3,6}{7,8}", "{0,3}{1,2}{4,5}"},
  };
  M2 M; u64 tot = 0, fuera = 0; int c = 10;
  for (auto& x : V) {
    Par p = leerPar(x[0]), q = leerPar(x[1]); sort(p.begin(), p.end());
    M.poner2(c, p, q); vector<string> o; string s; M.listaF(0, {0}, {0}, s, o, ~size_t(0)); u64 f = 0;
    for (auto& L : o) {
      int pos[16]; for (int i = 0; i < 16; i++) pos[i] = -1; for (size_t i = 0; i < L.size(); i++) pos[L[i] - '0'] = i;
      int lo = min(pos[p[0].first], pos[p[0].second]), hi = max(pos[p[0].first], pos[p[0].second]); bool exc = true;
      for (int z = p[1].first; z <= p[1].second && z <= c - 3; z++) if (!(lo < pos[z] && pos[z] < hi)) exc = false;
      if (!exc) { f++; if (f == 1) printf("   ejemplo fuera de la excepción: W_9=%s W_10=%s C=%s\n", str(p).c_str(), str(q).c_str(), L.c_str()); }
    }
    tot += o.size(); fuera += f;
  }
  printf("c=10: ventanas=%zu fallas=%llu ; fallas fuera de la excepción=%llu\n", sizeof(V) / sizeof(V[0]), tot, fuera);
}

int main(int argc, char** argv) {
  iniciar();
  if (argc == 1) for (int k = 1; k <= 9; k++) PARTE[k] = true;
  for (int i = 1; i < argc; i++) { int k = atoi(argv[i]); if (k >= 1 && k <= 11) PARTE[k] = true; }
  printf("control_medio_doble. Partes:"); for (int k = 1; k <= 11; k++) if (PARTE[k]) printf(" %d", k); printf("\n");
  bool ok = true;
  if (PARTE[1]) { abrir(1, "Autopruebas: S3, S3' y caso cruzado."); ok &= parte1(); cerrar(1); }
  if (PARTE[2]) { abrir(2, "Comparación con la definición literal, c <= 7."); ok &= parte2(); cerrar(2); }
  if (PARTE[3]) { abrir(3, "Casos finales; bases de los Lemas K, K' y Q."); ok &= parte3(); cerrar(3); }
  if (PARTE[4]) { abrir(4, "Lema Q con un testigo genérico."); ok &= parte4(); cerrar(4); }
  if (PARTE[5]) { abrir(5, "Proposición J."); ok &= parte5(); cerrar(5); }
  if (PARTE[6]) { abrir(6, "Ejemplos de c = 10."); ok &= parte6(); cerrar(6); }
  if (PARTE[7]) { abrir(7, "Letras genéricas."); parte7(); cerrar(7); }
  if (PARTE[8]) { abrir(8, "Tres pasos."); parte8(); cerrar(8); }
  if (PARTE[9]) { abrir(9, "Intento fallido: Proposición I con otra pareja en el medio."); parte9(); cerrar(9); }
  if (PARTE[10]) { abrir(10, "Lema K (b) con c = 11."); parte10(); cerrar(10); }
  if (PARTE[11]) { abrir(11, "Las fallas de c = 10 con la hipótesis del Lema Q, y la excepción."); parte11(); cerrar(11); }
  printf("\nRESULTADO: %s. Procesador total %.1f s.\n", ok ? "todas las comprobaciones dieron OK" : "HAY DISCREPANCIAS", double(clock()) / CLOCKS_PER_SEC);
  return ok ? 0 : 1;
}
