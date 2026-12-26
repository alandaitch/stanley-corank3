// control_cima_cuatro_ternas.cpp: control de CIMA_CUATRO_TERNAS.md.
// 24 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch. Ningun humano reviso este programa.
//
// Modelo: orden por peso puro y pila de un lado. W_{c-1} tiene i parejas y W_c tiene exactamente 4.
// "Cerrada": la lista C no tiene cadena C -> B -> E. "Falla": cerrada y con continuacion en W_{c-1}.
// El motor (Motor, M2 y el orden de Gale) es copia literal de las lineas 24 a 172 de control_medio_doble.cpp.
// Las demas funciones son nuevas.
//
// Compilar: clang++ -O2 -std=c++17 -o control_cima_cuatro_ternas control_cima_cuatro_ternas.cpp
// Correr en la carpeta de la nota, porque lee control_capas_minimos9.txt:
//           ./control_cima_cuatro_ternas > cima_cuatro_ternas.log
// No tiene argumentos. Usa 2 hilos; con NHILOS=1 usa uno. El resultado no depende de los hilos.
// La salida es determinista. El tiempo de procesador sale por la salida de error.
//
// Secciones de la salida:
//   1 autopruebas contra cuentas de la decimoctava nota      8 Lema de anclaje, fuerza bruta literal
//   2 motor contra la definicion literal, c = 8              9 Corolario A, familia W_{c-1} = {c-3,c-2}
//   3 sistemas malos minimos de 9 puntos                    10 Lema de anclaje doble, fuerza bruta literal
//   4 ventanas finales (i,4)                                11 Corolario B, familia W_{c-1} = {c-4,c-3}
//   5 "cuatro a tres"                                       12 listas universales U_j
//   6 Proposicion I mas una pareja                          13 letras genericas agregadas
//   7 Proposicion J mas una pareja                          14 fuerza bruta literal de listas
//
// ================= motor: copia literal =================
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
// Grafo de separacion de las parejas de W_c: vertices = parejas, arista = separadas.
// Tipo = secuencia de grados ordenada de mayor a menor (con 4 vertices identifica la clase).
static string tipoSep(const Par& q) {
  int k = q.size(); vector<int> d(k, 0);
  for (int a = 0; a < k; a++) for (int b = 0; b < k; b++) if (a != b && (q[a].second < q[b].first || q[b].second < q[a].first)) d[a]++;
  sort(d.rbegin(), d.rend()); string s; for (int x : d) s += char('0' + x); return s;
}
static bool enPareja(const Par& q, int x) { for (auto& a : q) if (a.first == x || a.second == x) return true; return false; }
static string str2(const vector<int>& L) { string s; for (size_t i = 0; i < L.size(); i++) { if (i) s += ' '; s += to_string(L[i]); } return s; }

// ================= autopruebas =================
static bool autopruebas() {
  bool ok = true; M2 M;
  u64 vs = 0, cs = 0, vx = 0, fx = 0, lx = 0;
  for (int c = 6; c <= 10; c++) for (auto& w : ventanas(c, 1, 3, true, true)) {
    M.poner(c, w.p, w.q); u64 r = M.cerradas();
    if (separ(w.q) >= 1) { vs++; cs += r; } else { vx++; fx += r > 0; lx += r; }
  }
  printf("S3' (una pareja en W_{c-1}, dos de W_c separadas, c = 6 a 10): ventanas=%llu sin_cadena=%llu\n", vs, cs);
  ok &= vs == 2358 && cs == 0;
  printf("caso cruzado (1,3): ventanas=%llu con_cerradas=%llu cerradas=%llu\n", vx, fx, lx);
  ok &= vx == 1572 && fx == 20 && lx == 1808;
  u64 v4 = 0, l4 = 0, c4 = 0;
  for (int c = 8; c <= 10; c++) for (auto& w : ventanas(c, 0, 4, true, true)) { M.poner(c, w.p, w.q); v4++; l4 += Motor::fac(c - 2); c4 += M.cerradas(); }
  printf("S4 (W_{c-1} sin parejas, cuatro en W_c, c = 8 a 10): ventanas=%llu listas=%llu sin_cadena=%llu\n", v4, l4, c4);
  ok &= v4 == 420 && l4 == 5367600 && c4 == 0;
  u64 a[2][3] = {{0}};
  for (auto& w : ventanas(8, 1, 4, true, true)) { M.poner(8, w.p, w.q); u64 r = M.cerradas(); int s = separ(w.q) > 0; a[s][0]++; a[s][1] += r > 0; a[s][2] += r; }
  printf("(1,4) con c = 8: cruzadas ventanas=%llu con_falla=%llu sin_cadena=%llu ; separadas ventanas=%llu con_falla=%llu sin_cadena=%llu\n",
         a[0][0], a[0][1], a[0][2], a[1][0], a[1][1], a[1][2]);
  ok &= a[0][0] == 288 && a[0][1] == 86 && a[0][2] == 22896 && a[1][0] == 972 && a[1][1] == 58 && a[1][2] == 12160;
  printf("   %s: esperado 2358/0, 1572/20/1808, 420/5367600/0, 288/86/22896 y 972/58/12160 (decimoctava nota)\n", ok ? "OK" : "DISCREPANCIA");
  return ok;
}

// ================= comparacionLiteral =================
typedef array<int, 16> Pref;
static bool galeLit(int X, int Y) { for (int t = 0; t < 16; t++) if (__builtin_popcount(X >> t) > __builtin_popcount(Y >> t)) return false; return true; }
static bool transLit(const Pref& D, const Pref& E, int m, int g) {
  for (int k = 0; k <= m; k++) if (D[k] >= 0) {
    bool ok = (E[k] >= 0 && galeLit(D[k], E[k])) || (E[k + 1] >= 0 && galeLit(E[k + 1], D[k] | g));
    if (!ok) return false;
  }
  return true;
}
static Pref prefLit(const vector<int>& D) { Pref p; p.fill(-1); p[0] = 0; int P = 0; for (int b : D) { P |= b; p[pc(P)] = P; } return p; }
static vector<vector<int>> dispos(const Par& p, int m) {
  vector<int> b = bloq(p, m); sort(b.begin(), b.end()); vector<vector<int>> o;
  do o.push_back(b); while (next_permutation(b.begin(), b.end()));
  return o;
}
static bool comparacionLiteral() {
  bool ok = true; M2 M;
  for (int i = 1; i <= 3; i++) {
    int c = 8, m = c - 2; auto V = ventanas(c, i, 4, true, true); u64 nv = 0, nl = 0, dis = 0, dc = 0, fl = 0, cl = 0;
    for (size_t k = 0; k < V.size(); k += 13) {
      auto& w = V[k]; nv++; M.poner2(c, w.p, w.q);
      auto Bs = dispos(w.p, c - 1), Es = dispos(w.q, c);
      vector<Pref> PB, PE; for (auto& b : Bs) PB.push_back(prefLit(b)); for (auto& e : Es) PE.push_back(prefLit(e));
      vector<char> viva(PB.size(), 0);
      for (size_t b = 0; b < PB.size(); b++) for (auto& e : PE) if (transLit(PB[b], e, c - 1, 1 << (c - 1))) { viva[b] = 1; break; }
      vector<int> L(m); for (int x = 0; x < m; x++) L[x] = x; u64 f0 = 0, c0 = 0;
      do {
        vector<int> D; for (int x : L) D.push_back(1 << x); Pref PC = prefLit(D); bool cont = false, cad = false;
        for (size_t b = 0; b < PB.size() && !cad; b++) if (transLit(PC, PB[b], m, 1 << m)) { cont = true; if (viva[b]) cad = true; }
        int lit = cad ? 2 : cont ? 1 : 0; nl++; if (lit != M.estado(D)) dis++;
        f0 += lit == 1; c0 += lit != 2;
      } while (next_permutation(L.begin(), L.end()));
      u64 f2 = M.raiz() ? 0 : M.fallas(0, {0}, {0}); M.poner(c, w.p, w.q); u64 c2 = M.cerradas();
      if (f2 != f0 || c2 != c0) dc++;
      fl += f0; cl += c0;
    }
    printf("i=%d c=8: ventanas de la muestra=%llu (una de cada 13) listas=%llu discrepancias de estado=%llu ; cuentas distintas=%llu ; fallas=%llu cerradas=%llu\n", i, nv, nl, dis, dc, fl, cl);
    ok &= dis == 0 && dc == 0;
  }
  printf("   %s: la busqueda coincide con la definicion literal\n", ok ? "OK" : "DISCREPANCIA");
  return ok;
}

// ================= ventanasFinales =================
struct Res { u64 f = 0, cer = 0; string ej; };
static void ventanasFinales(int i, int c0, int c1, bool conCer, const char* archivo) {
  FILE* out = archivo ? fopen(archivo, "a") : nullptr;
  for (int c = c0; c <= c1; c++) {
    double t0 = cpu(); auto V = ventanas(c, i, 4, true, true);
    vector<Res> R(V.size());
    paralelo(V.size(), [&](size_t k, M2& M) {
      auto& w = V[k]; Res& r = R[k]; M.poner2(c, w.p, w.q); r.f = M.raiz() ? 0 : M.fallas(0, {0}, {0});
      if (r.f) { vector<string> o; string s; M.listaF(0, {0}, {0}, s, o, 1); r.ej = o[0]; }
      if (conCer) { M.poner(c, w.p, w.q); r.cer = M.cerradas(); }
    });
    u64 vf = 0, lf = 0, vc = 0, lc = 0;
    map<string, array<u64, 3>> T; map<string, array<u64, 3>> G; map<string, array<u64, 2>> P1;
    for (size_t k = 0; k < V.size(); k++) {
      auto& w = V[k]; auto& r = R[k]; vf += r.f > 0; lf += r.f; vc += r.cer > 0; lc += r.cer;
      string t = tipoSep(w.q); auto& z = T[t]; z[0]++; z[1] += r.f > 0; z[2] += r.f;
      int n = c - 2, g = c - 1; bool en = enPareja(w.q, n), eg = enPareja(w.q, g);
      bool ng = false; for (auto& a : w.q) if (a.first == n && a.second == g) ng = true;
      string gl = ng ? "{n,g} pareja" : (string(en ? "n en pareja" : "n suelta") + ", " + (eg ? "g en pareja" : "g suelta"));
      auto& y = G[gl]; y[0]++; y[1] += r.f > 0; y[2] += r.f;
      auto& u = P1[str(w.p)]; u[0]++; u[1] += r.f > 0;
      if (out && r.f) {
        string s; for (char ch : r.ej) { if (!s.empty()) s += ' '; s += to_string(ch - '0'); }
        fprintf(out, "i=%d c=%d W_c-1=%s W_c=%s tipo=%s fallas=%llu", i, c, str(w.p).c_str(), str(w.q).c_str(), t.c_str(), (unsigned long long)r.f);
        if (conCer) fprintf(out, " cerradas=%llu", (unsigned long long)r.cer);
        fprintf(out, " ejemplo C=%s\n", s.c_str());
      }
    }
    printf("i=%d c=%d: ventanas=%zu con_falla=%llu fallas=%llu listas=%llu", i, c, V.size(), vf, lf, (u64)V.size() * Motor::fac(c - 2));
    if (conCer) printf(" ; con_cerradas=%llu cerradas=%llu", vc, lc);
    printf("\n");
    for (auto& z : T) printf("   grados de separacion %s: con_falla/ventanas=%llu/%llu fallas=%llu\n", z.first.c_str(), z.second[1], z.second[0], z.second[2]);
    for (auto& y : G) printf("   %s: con_falla/ventanas=%llu/%llu fallas=%llu\n", y.first.c_str(), y.second[1], y.second[0], y.second[2]);
    if (i == 1) for (auto& u : P1) if (u.second[1]) printf("   W_%d=%s: con_falla/ventanas=%llu/%llu\n", c - 1, u.first.c_str(), u.second[1], u.second[0]);
    fflush(stdout);
  }
  if (out) fclose(out);
}

// ================= cuatroATres =================
// Para cada falla C de una ventana (i,4): se busca una pareja pi de W_c tal que C no tenga cadena
// en (W_{c-1}, W_c sin pi). Cuenta las fallas sin ninguna pi.
static void cuatroATres(int i, int c0, int c1) {
  for (int c = c0; c <= c1; c++) {
    double t0 = cpu(); auto V = ventanas(c, i, 4, true, true);
    vector<array<u64, 3>> R(V.size()); vector<string> ej(V.size());
    paralelo(V.size(), [&](size_t k, M2& M) {
      auto& w = V[k]; M.poner2(c, w.p, w.q); if (M.raiz()) return;
      vector<string> o; string s; M.listaF(0, {0}, {0}, s, o, ~size_t(0));
      if (o.empty()) return;
      M2 N[4]; for (int t = 0; t < 4; t++) { Par q3; for (int u = 0; u < 4; u++) if (u != t) q3.push_back(w.q[u]); N[t].poner2(c, w.p, q3); }
      for (auto& L : o) {
        vector<int> D; for (char ch : L) D.push_back(1 << (ch - '0'));
        bool hay = false; for (int t = 0; t < 4 && !hay; t++) if (N[t].estado(D) != 2) hay = true;
        R[k][0]++; if (!hay) { R[k][1]++; if (ej[k].empty()) ej[k] = L; }
      }
    });
    u64 tf = 0, sin = 0, vs = 0; size_t primero = V.size();
    for (size_t k = 0; k < V.size(); k++) { tf += R[k][0]; sin += R[k][1]; if (R[k][1]) { vs++; if (primero == V.size()) primero = k; } }
    printf("i=%d c=%d: fallas=%llu ; fallas sin ninguna pareja que quitar=%llu en %llu ventanas\n", i, c, tf, sin, vs);
    if (primero < V.size()) {
      string s; for (char ch : ej[primero]) { if (!s.empty()) s += ' '; s += to_string(ch - '0'); }
      printf("   ejemplo: W_%d=%s W_%d=%s C=%s\n", c - 1, str(V[primero].p).c_str(), c, str(V[primero].q).c_str(), s.c_str());
    }
    fflush(stdout);
  }
}

// ================= proposicionImas =================
// Proposicion I con cuatro parejas: W_{c-1} = {c-3,c-2}; W_c = {w,c-3}{x,c-2}{y,c-1}{u,v}, con w,x,y,u,v <= c-4 distintas.
// Toda lista con c-3 en una punta debe ser cerrada.
static bool proposicionImas() {
  M2 M; bool ok = true;
  for (int c = 8; c <= 9; c++) {
    int p = c - 3, n = c - 2, g = c - 1; u64 nv = 0, nl = 0, mal = 0, otras = 0, otrasCer = 0;
    for (int w = 0; w <= c - 4; w++) for (int x = 0; x <= c - 4; x++) for (int y = 0; y <= c - 4; y++) for (int u = 0; u <= c - 4; u++) for (int v = u + 1; v <= c - 4; v++) {
      set<int> S{w, x, y, u, v}; if (S.size() < 5) continue;
      Par P{{p, n}}, Q{{w, p}, {x, n}, {y, g}, {u, v}}; nv++; M.poner2(c, P, Q);
      vector<int> L(c - 2); for (int z = 0; z < c - 2; z++) L[z] = z;
      do {
        vector<int> D; for (int z : L) D.push_back(1 << z); int e = M.estado(D);
        if (L.front() == p || L.back() == p) { nl++; if (e == 2) mal++; }
        else { otras++; if (e != 2) otrasCer++; }
      } while (next_permutation(L.begin(), L.end()));
    }
    printf("c=%d: ventanas=%llu listas con c-3 en una punta=%llu con cadena=%llu ; otras listas=%llu cerradas=%llu\n", c, nv, nl, mal, otras, otrasCer);
    ok &= mal == 0;
  }
  return ok;
}

// ================= leerPares =================
static Par leerPares(const char* s) { Par p; vector<int> v; int x; const char* t = s; int k;
  while (sscanf(t, "%d%n", &x, &k) == 1) { v.push_back(x); t += k; }
  for (size_t i = 0; i + 1 < v.size(); i += 2) p.push_back({min(v[i], v[i + 1]), max(v[i], v[i + 1])}); return p; }

// ================= anclajeLiteral =================
// Lema de anclaje, por fuerza bruta literal. W_{c-1} contiene la pareja {c-3, c-2}. Para toda lista C y toda
// continuacion B de C: la pareja [c-3 c-2] ocupa en B los lugares r y r+1 (r = lugar de c-3 en C) y las letras
// de B antes de ella son las de C antes de c-3.
static bool anclajeLiteral() {
  bool ok = true;
  struct G { int c, extra; } gr[] = {{6, 0}, {7, 0}, {7, 1}, {8, 0}, {8, 1}, {9, 0}};
  for (auto& x : gr) {
    int c = x.c, p = c - 3, n = c - 2, m = c - 2; vector<Par> W;
    if (!x.extra) W.push_back({{p, n}}); else for (int a = 0; a < p; a++) for (int b = a + 1; b < p; b++) W.push_back({{a, b}, {p, n}});
    u64 pares = 0, viol = 0, listas = 0, sinCont = 0;
    for (auto& P : W) {
      auto Bs = dispos(P, c - 1); vector<Pref> PB; for (auto& b : Bs) PB.push_back(prefLit(b));
      vector<int> L(m); for (int z = 0; z < m; z++) L[z] = z;
      do {
        vector<int> D; for (int z : L) D.push_back(1 << z); Pref PC = prefLit(D); listas++;
        int r = 0, antes = 0; while (L[r] != p) antes |= 1 << L[r++]; r++;  // r: lugar de p, desde 1
        bool alguna = false;
        for (size_t b = 0; b < PB.size(); b++) if (transLit(PC, PB[b], m, 1 << m)) {
          pares++; alguna = true; int h = 0, V = 0;
          for (int blk : Bs[b]) { if (blk == ((1 << p) | (1 << n))) break; h += pc(blk); V |= blk; }
          if (h + 1 != r || V != antes) viol++;
        }
        sinCont += !alguna;
      } while (next_permutation(L.begin(), L.end()));
    }
    printf("c=%d W_{c-1} = {c-3,c-2}%s: palabras=%zu listas=%llu pares (C,B) con C->B=%llu violaciones=%llu listas sin continuacion=%llu\n",
           c, x.extra ? " mas otra pareja" : "", W.size(), listas, pares, viol, sinCont);
    ok &= viol == 0;
  }
  printf("   %s: Lema de anclaje en los casos recorridos\n", ok ? "OK" : "DISCREPANCIA");
  return ok;
}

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
// Ventanas con W_{c-1} = {c-3, c-2} (una sola pareja). Para cada particion (T, T') de las letras 0..c-4:
//   C0 = T creciente, c-3, T' decreciente ; Bst = T decreciente, [c-3 c-2], T' creciente.
// Cuenta las particiones con C0 cerrada. Tres comprobaciones:
//   (a) parte 3 del Corolario A: C0 cerrada <=> ninguna X[p n]Y tiene continuacion en W_c (solo si todas=1).
//   (b) independencia del orden: la suma de |T|!|T'|! sobre las particiones con C0 cerrada contra las cerradas
//       del motor (solo si contar=1). Si C0 es cerrada, toda T p T' lo es (parte 4). Cuentas iguales dan (b).
//   (c) pregunta del 5.2 de la nota: particiones con alguna X[p n]Y viva y Bst sin continuacion (solo si todas=1).
// Devuelve falso si (a) o (b) fallan. La cuenta (c) no es una comprobacion: puede no ser cero.
static bool familiaAnclada(int c, bool todas, bool contar) {
  int p = c - 3, n = c - 2, m = c - 2, k = c - 3;  // k letras fuera de p
  vector<Ventana> V; for (auto& w : ventanas(c, 1, 4, true, true)) if (w.p[0].first == p && w.p[0].second == n) V.push_back(w);
  struct R8 { u64 cerr = 0, predic = 0, motor = 0, malA = 0, malC = 0; vector<int> cerradas; };
  vector<R8> R(V.size());
  paralelo(V.size(), [&](size_t t, M2& M) {
    auto& w = V[t]; R8& r = R[t]; M.poner2(c, w.p, w.q); vector<int> bE = bloq(w.q, c);
    for (int S = 0; S < 1 << k; S++) {  // S: conjunto T (mascara sobre 0..k-1)
      vector<int> Tl, Tp; for (int z = 0; z < k; z++) (S >> z & 1 ? Tl : Tp).push_back(z);
      vector<int> C0; for (int z : Tl) C0.push_back(1 << z); C0.push_back(1 << p); for (int i = Tp.size() - 1; i >= 0; i--) C0.push_back(1 << Tp[i]);
      bool cer = M.estado(C0) != 2;
      vector<int> Bst; for (int i = Tl.size() - 1; i >= 0; i--) Bst.push_back(1 << Tl[i]); Bst.push_back((1 << p) | (1 << n)); for (int z : Tp) Bst.push_back(1 << z);
      bool vst = vivaB(Bst, c, bE);
      if (todas) {
        u64 vivas = 0; vector<int> a = Tl, b = Tp;
        do { do { vector<int> B; for (int z : a) B.push_back(1 << z); B.push_back((1 << p) | (1 << n)); for (int z : b) B.push_back(1 << z); vivas += vivaB(B, c, bE); } while (next_permutation(b.begin(), b.end())); } while (next_permutation(a.begin(), a.end()));
        if (cer != (vivas == 0)) r.malA++;
        if (vst != (vivas > 0)) r.malC++;
      }
      if (cer) { r.cerr++; r.predic += Motor::fac(Tl.size()) * Motor::fac(Tp.size()); r.cerradas.push_back(S); }
    }
    if (contar && r.cerr) { M.poner(c, w.p, w.q); r.motor = M.cerradas(); }
  });
  u64 vc = 0, pc_ = 0, pr = 0, mo = 0, a = 0, cc = 0, dif = 0;
  for (size_t t = 0; t < V.size(); t++) {
    auto& r = R[t]; vc += r.cerr > 0; pc_ += r.cerr; pr += r.predic; mo += r.motor; a += r.malA; cc += r.malC;
    if (contar && r.cerr && r.motor != r.predic) dif++;
  }
  printf("c=%d W_%d={%d,%d}: ventanas=%zu con particiones cerradas=%llu particiones cerradas=%llu listas predichas=%llu", c, c - 1, p, n, V.size(), vc, pc_, pr);
  if (todas) printf(" ; (a) discrepancias=%llu", a);
  if (contar) printf(" ; (b) cerradas por el motor=%llu ventanas con cuentas distintas=%llu", mo, dif);
  if (todas) printf(" ; (c) particiones en contra=%llu", cc);
  printf("\n");
  // Forma: tamaños de T en las particiones cerradas, por ventana
  map<string, u64> forma;
  for (size_t t = 0; t < V.size(); t++) if (R[t].cerr) {
    string s; vector<int> tam; for (int S : R[t].cerradas) tam.push_back(pc(S)); sort(tam.begin(), tam.end());
    for (int x : tam) s += to_string(x); forma[s]++;
  }
  for (auto& f : forma) printf("   tamaños de T en las particiones cerradas = %s : ventanas=%llu\n", f.first.c_str(), f.second);
  return a == 0 && dif == 0;
}

// ================= genericasAgregadas =================
// Letras genericas agregadas a las ventanas finales con falla de c = 8: e letras nuevas en el hueco h de peso
// (h letras viejas quedan debajo). Cuenta las ventanas que conservan alguna falla. Con e = 1 cuenta tambien por
// listas: inserta la letra nueva en cada uno de los c-1 lugares de cada falla vieja y mira si queda una falla.
static void genericasAgregadas(int i, int e) {
  int c0 = 8; vector<Ventana> V; vector<vector<string>> F;  // F: las fallas de cada ventana de V
  { auto T = ventanas(c0, i, 4, true, true); vector<vector<string>> FT(T.size());
    paralelo(T.size(), [&](size_t k, M2& M) { M.poner2(c0, T[k].p, T[k].q); if (M.raiz()) return; string s; M.listaF(0, {0}, {0}, s, FT[k], ~size_t(0)); });
    for (size_t k = 0; k < T.size(); k++) if (!FT[k].empty()) { V.push_back(T[k]); F.push_back(FT[k]); } }
  for (int h : {0, c0 - 2}) {
    auto mover = [&](const Par& P) { Par Q; for (auto& a : P) Q.push_back({a.first >= h ? a.first + e : a.first, a.second >= h ? a.second + e : a.second}); return Q; };
    vector<char> f(V.size()); vector<array<u64, 3>> P(V.size());
    paralelo(V.size(), [&](size_t k, M2& M) {
      M.poner2(c0 + e, mover(V[k].p), mover(V[k].q)); f[k] = M.raiz() ? 0 : M.fallas(0, {0}, {0}) > 0;
      if (e != 1) return;
      for (auto& L : F[k]) {
        int en = 0, m0 = L.size();
        for (int t = 0; t <= m0; t++) {  // t letras viejas antes de la letra nueva h
          vector<int> D;
          for (int u = 0; u < m0; u++) { if (u == t) D.push_back(1 << h); int z = L[u] - '0'; D.push_back(1 << (z >= h ? z + 1 : z)); }
          if (t == m0) D.push_back(1 << h);
          en += M.estado(D) == 1;
        }
        P[k][0]++; P[k][1] += en > 0; P[k][2] += en == m0 + 1;
      }
    });
    u64 s = 0, nf = 0, alg = 0, tod = 0;
    for (size_t k = 0; k < V.size(); k++) { s += f[k]; nf += P[k][0]; alg += P[k][1]; tod += P[k][2]; }
    printf("i=%d: ventanas con falla de c=8=%zu ; con %d genericas en el hueco %d (c=%d) conservan falla=%llu", i, V.size(), e, h, c0 + e, s);
    if (e == 1) printf(" ; fallas de c=8=%llu ; siguen fallas en algun lugar=%llu ; en los %d lugares=%llu", nf, alg, c0 - 1, tod);
    printf("\n");
  }
}

// ================= anclajeDobleLiteral =================
// Lema de anclaje doble, por fuerza bruta literal. W_{c-1} = {c-4, c-3}; n = c-2 suelta. Sea C una lista; x e y las
// letras c-4 y c-3 en el orden de C, en los lugares r1 < r2. Toda continuacion B tiene [c-4 c-3] desde el lugar r1,
// con n despues y las letras de C antes de r1 delante (forma 1); o desde el lugar r2, con n delante y, delante, las
// letras de C antes de r2 sin x, mas n (forma 2).
// Inversion: para cada par (C, B) con C -> B, invierte C y B. Comprueba que el par invertido es una transicion y
// que tiene la otra forma.
static bool anclajeDobleLiteral() {
  bool ok = true;
  for (int c = 6; c <= 9; c++) {
    int p = c - 4, q = c - 3, n = c - 2, m = c - 2; Par P{{p, q}};
    auto Bs = dispos(P, c - 1); vector<Pref> PB; for (auto& b : Bs) PB.push_back(prefLit(b));
    auto forma = [&](const vector<int>& L, const vector<int>& B) {  // 1 o 2; 0 si no cumple ninguna
      int r1 = -1, r2 = -1, x = -1;
      for (int t = 0; t < m; t++) if (L[t] == p || L[t] == q) { if (r1 < 0) { r1 = t + 1; x = L[t]; } else r2 = t + 1; }
      int antes1 = 0, antes2 = 0; for (int t = 0; t < r1 - 1; t++) antes1 |= 1 << L[t]; for (int t = 0; t < r2 - 1; t++) antes2 |= 1 << L[t];
      antes2 = (antes2 & ~(1 << x)) | (1 << n);
      int h = 0, V = 0; for (int blk : B) { if (blk == ((1 << p) | (1 << q))) break; h += pc(blk); V |= blk; }
      return (h + 1 == r1 && V == antes1) ? 1 : (h + 1 == r2 && V == antes2) ? 2 : 0;
    };
    vector<int> L(m); for (int z = 0; z < m; z++) L[z] = z; u64 pares = 0, viol = 0, uno = 0, dos = 0, inv = 0;
    do {
      vector<int> D; for (int z : L) D.push_back(1 << z); Pref PC = prefLit(D);
      vector<int> Lr(L.rbegin(), L.rend()), Dr(D.rbegin(), D.rend()); Pref PCr = prefLit(Dr);
      for (size_t b = 0; b < PB.size(); b++) if (transLit(PC, PB[b], m, 1 << m)) {
        pares++; int f = forma(L, Bs[b]);
        if (f == 0) viol++; uno += f == 1; dos += f == 2;
        vector<int> Br(Bs[b].rbegin(), Bs[b].rend());
        if (!transLit(PCr, prefLit(Br), m, 1 << m) || f == 0 || forma(Lr, Br) != 3 - f) inv++;
      }
    } while (next_permutation(L.begin(), L.end()));
    printf("c=%d W_{c-1}={%d,%d}: pares (C,B) con C->B=%llu ; forma 1=%llu forma 2=%llu ; violaciones=%llu ; pares cuyo invertido no es transicion de la otra forma=%llu\n",
           c, p, q, pares, uno, dos, viol, inv);
    ok &= viol == 0 && inv == 0;
  }
  printf("   %s: Lema de anclaje doble en los casos recorridos; la inversion cambia una forma por la otra\n", ok ? "OK" : "DISCREPANCIA");
  return ok;
}

// ================= familiaAnclajeDoble =================
// Ventanas con W_{c-1} = {c-4, c-3}. Listas con c-4 y c-3 vecinas: C00 = T creciente, x y, T' decreciente.
// Por el Corolario doble, C00 cerrada <=> toda T x y T' cerrada. Cuenta esas listas cerradas. Con contar=1 compara
// con las cerradas del motor que tienen c-4 y c-3 vecinas.
static void familiaAnclajeDoble(int c, bool contar) {
  double t0 = cpu(); int p = c - 4, q = c - 3, m = c - 2, k = c - 4;  // letras 0..c-5 fuera de p, q
  vector<Ventana> V; for (auto& w : ventanas(c, 1, 4, true, true)) if (w.p[0].first == p && w.p[0].second == q) V.push_back(w);
  vector<array<u64, 3>> R(V.size()); vector<string> ej(V.size());
  paralelo(V.size(), [&](size_t t, M2& M) {
    auto& w = V[t]; M.poner2(c, w.p, w.q);
    for (int S = 0; S < 1 << k; S++) for (int o = 0; o < 2; o++) {
      vector<int> Tl, Tp; for (int z = 0; z < k; z++) (S >> z & 1 ? Tl : Tp).push_back(z);
      vector<int> C; for (int z : Tl) C.push_back(1 << z); C.push_back(1 << (o ? q : p)); C.push_back(1 << (o ? p : q));
      for (int i = Tp.size() - 1; i >= 0; i--) C.push_back(1 << Tp[i]);
      if (M.estado(C) != 2) { R[t][0]++; R[t][1] += Motor::fac(Tl.size()) * Motor::fac(Tp.size());
        if (ej[t].empty()) { for (int b : C) { if (!ej[t].empty()) ej[t] += ' '; ej[t] += to_string(__builtin_ctz(b)); } } }
    }
    if (contar && R[t][0]) { M.poner(c, w.p, w.q); vector<string> o; string s; M.lista(0, vector<u32>{0}, s, o, ~size_t(0));
      for (auto& L : o) { int a = L.find(char('0' + p)), b = L.find(char('0' + q)); if (abs(a - b) == 1) R[t][2]++; } }
  });
  u64 vc = 0, lc = 0, pr = 0, mo = 0, dif = 0;
  for (size_t t = 0; t < V.size(); t++) { vc += R[t][0] > 0; lc += R[t][0]; pr += R[t][1]; mo += R[t][2]; if (contar && R[t][0] && R[t][1] != R[t][2]) dif++; }
  printf("c=%d W_%d={%d,%d}: ventanas=%zu con C00 cerrada=%llu C00 cerradas=%llu listas con p,q vecinas predichas=%llu", c, c - 1, p, q, V.size(), vc, lc, pr);
  if (contar) printf(" ; del motor=%llu ventanas distintas=%llu", mo, dif);
  printf("\n");
  for (size_t t = 0; t < V.size(); t++) if (R[t][0]) printf("   W_c=%s tipo=%s C00 cerradas=%llu ejemplo C=%s\n", str(V[t].q).c_str(), tipoSep(V[t].q).c_str(), (unsigned long long)R[t][0], ej[t].c_str());
}

// ================= fuerzaBrutaLista =================
// Fuerza bruta literal para una lista C, con c, W_{c-1} y W_c dados como texto. Recorre toda disposicion B de
// W_{c-1} y toda disposicion E de W_c. No usa el motor ni vivaB.
static void fuerzaBrutaLista(int c, const char* a, const char* b, const char* l) {
  double t0 = cpu(); Par P = leerPares(a), Q = leerPares(b); vector<int> L; { int x, k; const char* t = l; while (sscanf(t, "%d%n", &x, &k) == 1) { L.push_back(x); t += k; } }
  int m = c - 2; vector<int> D; for (int x : L) D.push_back(1 << x); Pref PC = prefLit(D);
  auto Bs = dispos(P, c - 1), Es = dispos(Q, c); vector<Pref> PE; for (auto& e : Es) PE.push_back(prefLit(e));
  u64 cont = 0, vivas = 0;
  for (auto& B : Bs) { Pref PB = prefLit(B); if (!transLit(PC, PB, m, 1 << m)) continue; cont++;
    for (auto& e : PE) if (transLit(PB, e, c - 1, 1 << (c - 1))) { vivas++; break; } }
  printf("literal c=%d W_%d=%s W_%d=%s C=%s: disposiciones de W_%d=%zu de W_%d=%zu ; continuaciones de C=%llu ; con continuacion en W_%d=%llu ; %s\n",
         c, c - 1, str(P).c_str(), c, str(Q).c_str(), l, c - 1, Bs.size(), c, Es.size(), cont, c, vivas, vivas ? "C tiene cadena" : (cont ? "C es una falla" : "C sin continuacion"));
}

// ================= listasUniversales =================
// Listas universales (Once puntos, Proposicion U): U_j = letras 0..c-4 crecientes, con j letras antes de c-3,
// para 0 <= j <= c-3. U_{c-3} es la lista creciente. Ventanas finales (i, 4) compatibles. Cuenta las ventanas
// donde ninguna U_j tiene cadena. Cuenta tambien las ventanas donde la lista creciente no tiene cadena.
static void listasUniversales(int i, int c) {
  auto V = ventanas(c, i, 4, true, true);
  vector<int> R(V.size());  // 0: alguna U_j con cadena; 1: ninguna, alguna U_j falla; 2: ninguna U_j con continuacion
  vector<char> crec(V.size());  // 1: la lista creciente no tiene cadena
  paralelo(V.size(), [&](size_t t, M2& M) {
    M.poner2(c, V[t].p, V[t].q); bool cad = false, fal = false;
    for (int j = c - 3; j >= 0 && !cad; j--) {  // primero la lista creciente
      vector<int> U; for (int z = 0; z < c - 3; z++) { if (z == j) U.push_back(1 << (c - 3)); U.push_back(1 << z); }
      if (j == c - 3) U.push_back(1 << (c - 3));
      int e = M.estado(U); cad |= e == 2; fal |= e == 1;
      if (j == c - 3) crec[t] = e != 2;
    }
    R[t] = cad ? 0 : (fal ? 1 : 2);
  });
  map<string, array<int, 3>> porTipo, porW; array<int, 3> tot{0, 0, 0}; int nc = 0, ncOtra = 0;
  for (size_t t = 0; t < V.size(); t++) { tot[R[t]]++; porTipo[tipoSep(V[t].q)][R[t]]++; porW[str(V[t].p)][R[t]]++; nc += crec[t]; ncOtra += crec[t] && R[t] == 0; }
  printf("i=%d c=%d: ventanas=%zu ; alguna U_j con cadena=%d ; ninguna, con alguna U_j falla=%d ; ninguna U_j con continuacion=%d\n",
         i, c, V.size(), tot[0], tot[1], tot[2]);
  printf("   lista creciente sin cadena=%d ; de ellas, con cadena desde otra U_j=%d\n", nc, ncOtra);
  for (auto& [k, a] : porTipo) if (a[1] + a[2]) printf("   tipo %s: ventanas=%d sin cadena desde U_j: falla=%d sin continuacion=%d\n", k.c_str(), a[0] + a[1] + a[2], a[1], a[2]);
  int imp = 0; for (auto& [k, a] : porW) if (a[1] + a[2]) { if (imp++ < 40) printf("   W_%d=%s: ventanas=%d sin cadena desde U_j: falla=%d sin continuacion=%d\n", c - 1, k.c_str(), a[0] + a[1] + a[2], a[1], a[2]); }
  printf("   palabras W_%d con alguna ventana sin cadena desde U_j: %d\n", c - 1, imp);
  int ej = 0; for (size_t t = 0; t < V.size() && ej < 3; t++) if (R[t] == 1) { ej++; printf("   ejemplo con falla: W_%d=%s W_%d=%s\n", c - 1, str(V[t].p).c_str(), c, str(V[t].q).c_str()); }
}

// ================= sistemas9 =================
// Lee control_capas_minimos9.txt: cada linea MINIMO da un sistema malo minimo de 9 puntos por sus ternas.
// Cuenta las parejas de W_8, W_7 y W_6, y el tipo de separacion de W_8.
static bool sistemas9() {
  FILE* f = fopen("control_capas_minimos9.txt", "r");
  if (!f) { printf("no se encontro control_capas_minimos9.txt: corra el control en la carpeta de la nota\n"); return false; }
  char linea[4096]; u64 n = 0; map<string, u64> par, tipo, w6;
  while (fgets(linea, sizeof linea, f)) {
    char* tok = strtok(linea, " \t\r\n"); if (!tok || strcmp(tok, "MINIMO")) continue;
    Par W[16];
    while ((tok = strtok(nullptr, " \t\r\n"))) {
      int v[3] = {tok[0] - '0', tok[1] - '0', tok[2] - '0'}; sort(v, v + 3); W[v[2]].push_back({v[0], v[1]});
    }
    n++; sort(W[8].begin(), W[8].end());
    par["(" + to_string(W[8].size()) + "," + to_string(W[7].size()) + ")"]++; tipo[tipoSep(W[8])]++; w6[to_string(W[6].size())]++;
  }
  fclose(f);
  printf("sistemas=%llu (esperado 1674)\n", n);
  for (auto& x : par) printf("   (parejas de W_8, parejas de W_7)=%s: %llu\n", x.first.c_str(), x.second);
  for (auto& x : tipo) printf("   tipo de separacion de W_8=%s: %llu\n", x.first.c_str(), x.second);
  for (auto& x : w6) printf("   parejas de W_6=%s: %llu\n", x.first.c_str(), x.second);
  return n == 1674;
}

// ================= proposicionJmas =================
// c = 8, y=2, a=3, b=4, m=5. W_8 = {0,1}{2,7}{3,4}{5,6}. W_7 = {3,5}{4,6} o {3,6}{4,5}.
// Hipotesis: entre 2, 3, 4 y 5, la letra 2 no es la primera ni la ultima de C. Toda C de la hipotesis debe ser falla.
static bool proposicionJmas() {
  int c = 8; Par Q{{0, 1}, {2, 7}, {3, 4}, {5, 6}}; bool ok = true;
  for (Par P : {Par{{3, 5}, {4, 6}}, Par{{3, 6}, {4, 5}}}) {
    M2 M; M.poner2(c, P, Q); vector<int> L{0, 1, 2, 3, 4, 5}; u64 hip = 0, fal = 0, cer = 0, malJ = 0, otras = 0;
    do {
      vector<int> D; for (int z : L) D.push_back(1 << z); int e = M.estado(D);
      vector<int> s; for (int z : L) if (z >= 2) s.push_back(z);
      bool h = s.front() != 2 && s.back() != 2;
      hip += h; fal += e == 1; cer += e != 2; malJ += h && e != 1; otras += !h && e != 2;
    } while (next_permutation(L.begin(), L.end()));
    printf("W_7=%s W_8=%s: listas de la hipotesis=%llu cerradas=%llu fallas=%llu ; de la hipotesis sin ser falla=%llu ; cerradas fuera de la hipotesis=%llu\n",
           str(P).c_str(), str(Q).c_str(), hip, cer, fal, malJ, otras);
    ok &= malJ == 0;
  }
  printf("   %s: Proposicion J con la pareja {0,1} agregada, c = 8\n", ok ? "OK" : "DISCREPANCIA");
  return ok;
}

// ================= limiteAnclajeDoble =================
// Ventanas finales (1,4) con W_{c-1} = {c-4,c-3}. Cuenta las ventanas con falla. En las que no tienen ninguna C00
// cerrada, lista las cerradas y cuenta las que tienen c-4 y c-3 vecinas.
static void limiteAnclajeDoble(int c) {
  int p = c - 4, q = c - 3, k = c - 4;
  vector<Ventana> V; for (auto& w : ventanas(c, 1, 4, true, true)) if (w.p[0].first == p && w.p[0].second == q) V.push_back(w);
  vector<array<u64, 4>> R(V.size()); vector<string> ej(V.size());
  paralelo(V.size(), [&](size_t t, M2& M) {
    auto& w = V[t]; M.poner2(c, w.p, w.q); R[t][0] = M.raiz() ? 0 : M.fallas(0, {0}, {0});
    if (!R[t][0]) return;
    for (int S = 0; S < 1 << k; S++) for (int o = 0; o < 2; o++) {
      vector<int> Tl, Tp; for (int z = 0; z < k; z++) (S >> z & 1 ? Tl : Tp).push_back(z);
      vector<int> C; for (int z : Tl) C.push_back(1 << z); C.push_back(1 << (o ? q : p)); C.push_back(1 << (o ? p : q));
      for (int i = Tp.size() - 1; i >= 0; i--) C.push_back(1 << Tp[i]);
      if (M.estado(C) != 2) R[t][1]++;
    }
    if (R[t][1]) return;
    M.poner(c, w.p, w.q); vector<string> L; string s; M.lista(0, vector<u32>{0}, s, L, ~size_t(0));
    R[t][2] = L.size();
    for (auto& x : L) { int a = x.find(char('0' + p)), b = x.find(char('0' + q)); if (abs(a - b) == 1) R[t][3]++; }
    if (!L.empty()) for (char ch : L[0]) { if (!ej[t].empty()) ej[t] += ' '; ej[t] += to_string(ch - '0'); }
  });
  u64 vf = 0, v00 = 0, otras = 0;
  for (size_t t = 0; t < V.size(); t++) { vf += R[t][0] > 0; v00 += R[t][1] > 0; otras += R[t][0] > 0 && R[t][1] == 0; }
  printf("c=%d W_%d={%d,%d}: ventanas=%zu con falla=%llu con alguna C00 cerrada=%llu con falla y sin C00 cerrada=%llu\n", c, c - 1, p, q, V.size(), vf, v00, otras);
  for (size_t t = 0; t < V.size(); t++) if (R[t][0] && !R[t][1])
    printf("   W_c=%s fallas=%llu cerradas=%llu con %d y %d vecinas=%llu ejemplo C=%s\n", str(V[t].q).c_str(), (unsigned long long)R[t][0],
           (unsigned long long)R[t][2], p, q, (unsigned long long)R[t][3], ej[t].c_str());
}

static void titulo(const char* s) { printf("\n== %s ==\n", s); fflush(stdout); }

int main() {
  iniciar(); setvbuf(stdout, nullptr, _IOLBF, 0);
  if (getenv("NHILOS")) NHILOS = max(1, min(2, atoi(getenv("NHILOS"))));
  double t0 = cpu(); bool ok = true;
  printf("control_cima_cuatro_ternas: la cima en exactamente cuatro ternas\n");
  titulo("1. Autopruebas: cuentas de la decimoctava nota"); ok &= autopruebas();
  titulo("2. Motor contra la definicion literal, c = 8"); ok &= comparacionLiteral();
  titulo("3. Sistemas malos minimos de 9 puntos"); ok &= sistemas9();
  titulo("4. Ventanas finales (i,4)");
  for (int i = 1; i <= 3; i++) ventanasFinales(i, 8, 8, true, nullptr);
  ventanasFinales(1, 9, 9, true, nullptr); ventanasFinales(4, 9, 9, true, nullptr);
  titulo("5. Cuatro a tres"); for (int i = 1; i <= 3; i++) cuatroATres(i, 8, 8);
  titulo("6. Proposicion I mas una pareja"); ok &= proposicionImas();
  titulo("7. Proposicion J mas una pareja"); ok &= proposicionJmas();
  titulo("8. Lema de anclaje: fuerza bruta literal"); ok &= anclajeLiteral();
  titulo("9. Corolario A: familia W_{c-1} = {c-3,c-2}");
  for (int c = 8; c <= 10; c++) ok &= familiaAnclada(c, true, true);
  familiaAnclada(11, false, false);
  titulo("10. Lema de anclaje doble: fuerza bruta literal"); ok &= anclajeDobleLiteral();
  titulo("11. Corolario B: familia W_{c-1} = {c-4,c-3}"); familiaAnclajeDoble(10, true); limiteAnclajeDoble(10);
  titulo("12. Listas universales U_j");
  for (int c = 8; c <= 9; c++) listasUniversales(1, c);
  for (int c = 8; c <= 10; c++) listasUniversales(2, c);
  for (int c = 8; c <= 10; c++) listasUniversales(3, c);
  listasUniversales(4, 9);
  titulo("13. Letras genericas agregadas"); genericasAgregadas(1, 1); genericasAgregadas(3, 1);
  titulo("14. Fuerza bruta literal de listas");
  fuerzaBrutaLista(8, "3 5", "0 5 1 6 2 7 3 4", "0 1 2 3 4 5");
  for (const char* W : {"1 6 2 7 3 4", "0 5 2 7 3 4", "0 5 1 6 3 4", "0 5 1 6 2 7"}) fuerzaBrutaLista(8, "3 5", W, "0 1 2 3 4 5");
  fuerzaBrutaLista(9, "6 7", "0 1 2 5 3 6 4 7", "0 2 3 4 6 1 5");
  fuerzaBrutaLista(10, "6 7", "0 1 2 6 3 7 4 5", "0 4 6 2 3 7 1 5");
  fuerzaBrutaLista(10, "6 7", "0 1 2 7 3 6 4 5", "0 4 6 2 3 7 1 5");
  fuerzaBrutaLista(11, "8 9", "0 1 2 5 3 6 4 7", "0 1 2 3 4 8 7 6 5");
  fuerzaBrutaLista(12, "8 9", "0 3 1 6 2 5 4 7", "0 1 2 8 9 7 6 5 4 3");
  fuerzaBrutaLista(8, "3 5 4 6", "0 1 2 7 3 4 5 6", "3 2 4 5 0 1");
  // Hallazgo M1 de la revision: una falla con la letra generica 0; su caso final, sin la 0, no tiene continuacion.
  fuerzaBrutaLista(9, "1 2 3 4", "1 3 2 4 5 6 7 8", "1 0 3 4 2 5 6");
  fuerzaBrutaLista(8, "0 1 2 3", "0 2 1 3 4 5 6 7", "0 2 3 1 4 5");
  // Hallazgo M2 de la revision: una falla en una ventana final con cinco parejas en W_{c-1}.
  fuerzaBrutaLista(11, "0 3 1 4 2 7 5 6 8 9", "0 9 1 5 2 6 3 4", "0 3 5 6 8 7 2 1 4");
  printf("\nFIN: %s\n", ok ? "OK" : "DISCREPANCIA");
  fprintf(stderr, "procesador %.1f s\n", cpu() - t0);
  return ok ? 0 : 1;
}
