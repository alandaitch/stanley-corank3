// control_amalgama.cpp: control de AMALGAMA_CASOS_CHICOS.md.
// Claude Opus 5.5, 24 de diciembre de 2026, a pedido de Alan Daitch.
// Tiene revisión independiente. Esta versión aplica sus hallazgos.
// Modelo: orden por peso puro y pila de un lado (LG1_ALINEACION.md, §2).
// Cada transición se comprueba con la definición literal: reglas (i) y (ii).
// El programa es determinista. Recorre todos los casos en un orden fijo.
// Compilar: clang++ -O2 -std=c++17 -o control_amalgama control_amalgama.cpp
// Correr:   ./control_amalgama > amalgama.log
// La última línea da el tiempo de procesador. Es la única que cambia entre corridas.
//
// Notación: c es la cima, n=c-2 y z=n+1=c-1.
// W_{c-1} tiene las letras 0..n y las parejas nu. W_c tiene las letras 0..n+1 y las parejas mu.
//
// Partes, en el orden de la salida:
//   P  Proposición AF: I -> M -> E. Con c de 4 a 10.
//   S  Corolario AF: sistemas enteros. Con c de 4 a 7.
//   L  Lema TA y otras tres construcciones de M -> E. Con c de 3 a 10.
//   T  Corolario TA: sistemas enteros. Con c de 4 a 7.
//   A  Observación de varias parejas: el Corolario AL. Con c de 4 a 7, y c=8 con dos parejas o más.
//   F  Límite: z en una pareja de W_c. Con c=6, c=7, y c=8 con |mu|=4. Aparta los incompatibles.
//   K  Fila 11 de LG1_ALINEACION.md, §8: dos parejas, I sin cadena.
//   U  Listas universales, por (|nu|,|mu|). Con c de 5 a 9. Un ejemplo con c=8.
//   V  Una pareja: hipótesis de LG1, vecinas y jugada desde las U_j. Con c de 5 a 8.
//   J  Tirar y empujar desde I, con n en cualquier lugar. Con c de 5 a 9.
//   C  Listas comunes desde las U_j. Con c de 5 a 9. Un ejemplo con c=7.
//   Z  z al final de E, en el caso 4 de AF. Con c de 5 a 8. Recorre los órdenes de phi.
//      Dos ejemplos a mano con c=5. Un ejemplo con c=7 de cada orden de phi.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <functional>
#include <map>
#include <string>
#include <vector>
using namespace std;
typedef uint16_t u16;
typedef uint32_t u32;

// ---------------------------------------------------------------- Modelo
// Las letras son rangos de peso. La letra 0 es la más liviana.
// Un conjunto de letras es una máscara de bits.
static const u16 NADA = 0xFFFF;
static const int NM = 1024;  // máscaras de las letras 0..9
static vector<unsigned char> DOM;
// X ⪯ Y es el orden de Gale.
// Para cada umbral w, X tiene a lo sumo tantas letras >= w como Y.
static inline bool dom(u32 x, u32 y) { return DOM[x * NM + y]; }
static void ini_dom() {
  DOM.assign(NM * NM, 0);
  for (u32 x = 0; x < NM; x++)
    for (u32 y = 0; y < NM; y++) {
      bool b = true;
      for (int w = 0; w < 10 && b; w++)
        if (__builtin_popcount(x >> w) > __builtin_popcount(y >> w)) b = false;
      DOM[x * NM + y] = b;
    }
}
typedef vector<pair<int, int>> Mat;  // parejas de una palabra, con first<second
struct Disp { u16 k[11]; };          // k[j]: prefijo de j letras, o NADA

// Todos los emparejamientos de las letras 0..m-1. Incluye el vacío.
static vector<Mat> matchings(int m) {
  vector<Mat> r;
  Mat a;
  function<void(int, u32)> f = [&](int x, u32 t) {
    while (x < m && (t >> x & 1)) x++;
    if (x >= m) { r.push_back(a); return; }
    f(x + 1, t | 1u << x);
    for (int y = x + 1; y < m; y++)
      if (!(t >> y & 1)) { a.push_back({x, y}); f(x + 1, t | 1u << x | 1u << y); a.pop_back(); }
  };
  f(0, 0);
  return r;
}
// La disposición con estos bloques, en este orden.
static Disp bloques(const vector<u32>& b) {
  Disp d;
  for (auto& q : d.k) q = NADA;
  d.k[0] = 0;
  u32 P = 0;
  for (u32 x : b) { P |= x; d.k[__builtin_popcount(P)] = P; }
  return d;
}
// Todas las disposiciones de las letras de 'letras', con las parejas mu.
static vector<Disp> disps(u32 letras, const Mat& mu) {
  vector<u32> b;
  u32 u = 0;
  for (auto& p : mu) { u32 x = 1u << p.first | 1u << p.second; b.push_back(x); u |= x; }
  for (int x = 0; x < 10; x++)
    if ((letras & ~u) >> x & 1) b.push_back(1u << x);
  sort(b.begin(), b.end());
  vector<Disp> r;
  do r.push_back(bloques(b));
  while (next_permutation(b.begin(), b.end()));
  return r;
}
// Transición D -> E. D tiene m letras. g es la letra nueva.
// Cada prefijo P de D pide un prefijo V de E:
// (i) |V|=|P| y P ⪯ V, o (ii) |V|=|P|+1 y V ⪯ P+g.
static inline bool tr(const Disp& D, const Disp& E, int m, int g) {
  for (int k = 1; k <= m; k++) {
    u32 P = D.k[k];
    if (P == NADA) continue;
    if (E.k[k] != NADA && dom(P, E.k[k])) continue;
    if (E.k[k + 1] != NADA && dom(E.k[k + 1], P | 1u << g)) continue;
    return false;
  }
  return true;
}
// Primer prefijo de D sin servidor en E, como texto. Vacío si D -> E.
static string sinServidor(const Disp& D, const Disp& E, int m, int g) {
  for (int k = 1; k <= m; k++) {
    u32 P = D.k[k];
    if (P == NADA) continue;
    if (E.k[k] != NADA && dom(P, E.k[k])) continue;
    if (E.k[k + 1] != NADA && dom(E.k[k + 1], P | 1u << g)) continue;
    string s;
    for (int x = 0; x < 32; x++)
      if (P >> x & 1) { s += s.empty() ? "{" : ","; s += to_string(x); }
    return s + "}";
  }
  return "";
}
// Cantidad de letras antes del bloque de z en D, que tiene m letras.
static int lugar(const Disp& D, int m, int z) {
  int u = 0;
  for (int k = 1; k <= m; k++)
    if (D.k[k] != NADA) { if (D.k[k] >> z & 1) return u; u = k; }
  return -1;
}
// D sin la letra z. Si z está en una pareja, su compañera queda suelta en ese lugar.
static Disp quita(const Disp& D, int m, int z) {
  Disp r;
  for (auto& q : r.k) q = NADA;
  for (int k = 0; k <= m; k++)
    if (D.k[k] != NADA) { u32 P = D.k[k] & ~(1u << z); r.k[__builtin_popcount(P)] = P; }
  return r;
}
// Texto de una disposición: bloques en orden; las parejas van entre corchetes.
static string txt(const Disp& D, int m) {
  string s;
  u32 a = 0;
  for (int k = 1; k <= m; k++)
    if (D.k[k] != NADA) {
      u32 b = D.k[k] & ~a;
      a = D.k[k];
      if (!s.empty()) s += ' ';
      if (__builtin_popcount(b) == 2) s += '[';
      for (int x = 0; x < 10; x++)
        if (b >> x & 1) s += char('0' + x);
      if (__builtin_popcount(b) == 2) s += ']';
    }
  return s;
}
static string mtxt(const Mat& m) {
  string s;
  for (auto& p : m) { if (!s.empty()) s += ' '; s += char('0' + p.first); s += char('0' + p.second); }
  return s.empty() ? "-" : s;
}
// p[x]: compañera de x en m, o -1. Cubre las letras 0..n+1.
static void compa(int n, const Mat& m, int* p) {
  for (int x = 0; x <= n + 1; x++) p[x] = -1;
  for (auto& q : m) { p[q.first] = q.second; p[q.second] = q.first; }
}
static bool disjuntos(const Mat& a, const Mat& b) {
  for (auto& p : a)
    for (auto& q : b)
      if (p == q) return false;
  return true;
}
static bool tiene(const Mat& m, int a, int b) {
  for (auto& p : m)
    if (p.first == a && p.second == b) return true;
  return false;
}
// Lista de letras sueltas, en el orden dado.
static Disp lista(const vector<int>& o) {
  vector<u32> b;
  for (int x : o) b.push_back(1u << x);
  return bloques(b);
}
// I: la lista creciente 0 1 ... n-1.
static Disp creciente(int n) {
  vector<int> o;
  for (int x = 0; x < n; x++) o.push_back(x);
  return lista(o);
}
// Orden de U_j (Proposición U de ONCE_PUNTOS_POR_CAPAS.md, §7):
// las letras 0..n-2 en orden creciente, con n-1 en el lugar j. U_{n-1} es I.
static vector<vector<int>> ordenesU(int n) {
  vector<vector<int>> r;
  for (int j = 0; j < n; j++) {
    vector<int> o;
    for (int x = 0; x < n - 1; x++) o.push_back(x);
    o.insert(o.begin() + j, n - 1);
    r.push_back(o);
  }
  return r;
}

// ---------------------------------------------------------------- Sistemas
struct Sis { vector<Mat> mu; int n; };  // puntos 0..n-1; mu[k]: parejas de W_k
static string txts(const Sis& S) {
  string s;
  for (int c = 0; c < S.n; c++)
    for (auto& p : S.mu[c]) {
      if (!s.empty()) s += ' ';
      s += char('0' + p.first); s += char('0' + p.second); s += char('0' + c);
    }
  return s;
}
struct Pares {
  u16 v[10];
  Pares() { memset(v, 0, sizeof v); }
  void pon(int a, int b) { v[a] |= 1u << b; v[b] |= 1u << a; }
  void terna(int a, int b, int c) { pon(a, b); pon(a, c); pon(b, c); }
  bool usa(int a, int b) const { return v[a] >> b & 1; }
};
static Pares pares(const Sis& S) {
  Pares p;
  for (int c = 0; c < S.n; c++)
    for (auto& q : S.mu[c]) p.terna(q.first, q.second, c);
  return p;
}
// Las ternas {x,y,k} nuevas tienen k mayor que todo punto anterior.
// Son compatibles si cada par {x,y} está libre.
static bool cabe(const Pares& p, const Mat& m) {
  for (auto& q : m)
    if (p.usa(q.first, q.second)) return false;
  return true;
}
// S es bueno si tiene pila: disposiciones D_k de cada W_k con D_{k-1} -> D_k.
static bool buena(const Sis& S) {
  if (S.n < 2) return true;
  vector<Disp> r = disps(1, Mat());  // W_1 tiene solo la letra 0
  for (int k = 2; k < S.n; k++) {
    vector<Disp> q;
    for (auto& E : disps((1u << k) - 1, S.mu[k]))
      for (auto& D : r)
        if (tr(D, E, k - 1, k - 1)) { q.push_back(E); break; }
    if (q.empty()) return false;
    r.swap(q);
  }
  return true;
}

// ---------------------------------------------------------------- Construcciones
// Proposición AF. nu={a,b}, con a<b<=n. mu: parejas de W_c, sin z.
// Caso 0: sin compañeras. Caso 1: solo a'. Caso 2: solo b'.
// Caso 3: las dos, con b'<a. Caso 4: las dos, con b'>a.
static void construyeAF(int n, int a, int b, const Mat& mu, Disp& M, Disp& E, int& caso) {
  int pm[16];
  compa(n, mu, pm);
  int ap = pm[a], bp = pm[b];
  vector<int> us(n + 1, 0);
  us[a] = us[b] = 1;
  if (ap >= 0) us[ap] = 1;
  if (bp >= 0) us[bp] = 1;
  vector<u32> F;  // bloques de mu dentro de F, por su letra menor
  for (int x = 0; x <= n; x++)
    if (!us[x]) {
      if (pm[x] >= 0) { F.push_back(1u << x | 1u << pm[x]); us[pm[x]] = 1; }
      else F.push_back(1u << x);
      us[x] = 1;
    }
  vector<u32> Rm, Re = F;  // M empieza con las letras de F sueltas; E con los bloques de F
  for (u32 f : F)
    for (int x = 0; x <= n; x++)
      if (f >> x & 1) Rm.push_back(1u << x);
  u32 z = 1u << (n + 1);
  u32 Ba = ap >= 0 ? (1u << a | 1u << ap) : (1u << a);
  u32 Bb = bp >= 0 ? (1u << b | 1u << bp) : (1u << b);
  if (ap >= 0 && bp >= 0) {
    Rm.push_back(1u << ap); Rm.push_back(1u << bp);
    if (bp < a) { caso = 3; Re.push_back(Ba); Re.push_back(Bb); Re.push_back(z); }
    else { caso = 4; Re.push_back(Ba); Re.push_back(z); Re.push_back(Bb); }
  } else if (ap >= 0) { caso = 1; Rm.push_back(1u << ap); Re.push_back(Ba); Re.push_back(Bb); Re.push_back(z); }
  else if (bp >= 0) { caso = 2; Rm.push_back(1u << bp); Re.push_back(Bb); Re.push_back(Ba); Re.push_back(z); }
  else { caso = 0; Re.push_back(Ba); Re.push_back(Bb); Re.push_back(z); }
  Rm.push_back(1u << a | 1u << b);
  M = bloques(Rm);
  E = bloques(Re);
}
// Lema TA y otras tres construcciones (parte L). Los caminos van en su orden en las cuatro.
// Cambian el orden de cada ciclo y el lugar de z.
//   modo 0, la de la nota: x_{2k} es el máximo y {x_1,x_{2k}} está en mu. z va al final.
//   modo 1, mínimo al final: igual, con x_{2k} el mínimo. z va al final.
//   modo 2, mínimo al principio: v_1 es el mínimo y {v_1,v_2} está en nu. z va al final.
//   modo 3, z primero: y_1 es el mínimo y {y_1,y_2} está en mu. z va al principio.
// El modo 2 es la condición 1 del Lema B de ULTIMO_PUNTO_LIBRE.md, §3.
// El modo 3 es el Lema T de rectas-de-tres/RESULTADO.md, §4.
// Devuelve la cantidad de ciclos.
static int construyeTA(int n, const Mat& nu, const Mat& mu, Disp& M, Disp& E, int modo) {
  int pn[16], pm[16];
  compa(n, nu, pn);
  compa(n, mu, pm);
  vector<int> vis(n + 1, 0);
  vector<u32> bm, be;
  int ciclos = 0;
  auto par = [](int x, int y) { return 1u << x | 1u << y; };
  auto grado = [&](int x) { return (pn[x] >= 0) + (pm[x] >= 0); };
  auto agrupa = [&](const vector<int>& L, int* p, vector<u32>& out) {
    for (size_t i = 0; i < L.size();) {
      if (i + 1 < L.size() && p[L[i]] == L[i + 1]) { out.push_back(par(L[i], L[i + 1])); i += 2; }
      else { out.push_back(1u << L[i]); i++; }
    }
  };
  for (int s = 0; s <= n; s++)
    if (!vis[s]) {
      vector<int> C, st = {s};
      vis[s] = 1;
      while (!st.empty()) {
        int x = st.back(); st.pop_back(); C.push_back(x);
        for (int y : {pn[x], pm[x]})
          if (y >= 0 && !vis[y]) { vis[y] = 1; st.push_back(y); }
      }
      int e = -1;
      for (int x : C)
        if (grado(x) < 2) { e = x; break; }
      if (e >= 0) {  // camino desde el extremo e
        vector<int> L = {e};
        int prev = -1, x = e;
        while (true) {
          int y = -1;
          for (int t : {pn[x], pm[x]})
            if (t >= 0 && t != prev) { y = t; break; }
          if (y < 0 || y == e) break;
          L.push_back(y); prev = x; x = y;
        }
        agrupa(L, pn, bm);
        agrupa(L, pm, be);
        continue;
      }
      ciclos++;
      int mn = *min_element(C.begin(), C.end()), mx = *max_element(C.begin(), C.end());
      if (modo <= 1) {  // x_1 ... x_{2k}, con x_{2k}=m y x_1 su compañera en mu
        int m = modo == 0 ? mx : mn;
        vector<int> X = {pm[m]};
        while (X.back() != m) { int x = X.back(); X.push_back(X.size() % 2 ? pn[x] : pm[x]); }
        for (size_t i = 0; i < X.size(); i += 2) bm.push_back(par(X[i], X[i + 1]));
        be.push_back(par(X[0], m));
        for (size_t i = 1; i + 2 < X.size(); i += 2) be.push_back(par(X[i], X[i + 1]));
      } else {  // X_0 es el mínimo. Modo 2: {X_0,X_1} en nu. Modo 3: {X_0,X_1} en mu.
        int* p1 = modo == 2 ? pn : pm;
        int* p2 = modo == 2 ? pm : pn;
        vector<int> X = {mn};
        while (true) {
          int x = X.back(), y = X.size() % 2 ? p1[x] : p2[x];
          if (y == mn) break;
          X.push_back(y);
        }
        vector<u32>& A = modo == 2 ? bm : be;  // tramo [X_0 X_1] [X_2 X_3] ...
        vector<u32>& B = modo == 2 ? be : bm;  // tramo [X_1 X_2] ... [X_{2k-1} X_0]
        for (size_t i = 0; i < X.size(); i += 2) A.push_back(par(X[i], X[i + 1]));
        for (size_t i = 1; i + 1 < X.size(); i += 2) B.push_back(par(X[i], X[i + 1]));
        B.push_back(par(X.back(), X[0]));
      }
    }
  u32 z = 1u << (n + 1);
  if (modo == 3) be.insert(be.begin(), z);
  else be.push_back(z);
  M = bloques(bm);
  E = bloques(be);
  return ciclos;
}

// ---------------------------------------------------------------- Cuentas
struct Cuenta {
  map<string, long> cu;
  map<string, string> ej;
  void operator()(const string& k, const string& e) { if (!cu[k]++) ej[k] = e; }
  long val(const string& k) const { auto it = cu.find(k); return it == cu.end() ? 0 : it->second; }
  void imprime() const {
    for (auto& x : cu) printf("  %-62s %10ld   %s\n", x.first.c_str(), x.second, ej.at(x.first).c_str());
  }
};
static long FALLAS = 0;  // fallas de enunciados que la nota da por probados
static long totP = 0, totS = 0, totSpb = 0, totL = 0, totLctl = 0, totT = 0, totTpb = 0;
static long totA = 0, totA2 = 0, totSinQ = 0, totCic = 0, totDisc = 0;
static string ab(int a, int b, const Mat& mu) { return "a=" + to_string(a) + " b=" + to_string(b) + " mu=" + mtxt(mu); }

// ---------------------------------------------------------------- P: Proposición AF
static void parteP(int c) {
  int n = c - 2;
  printf("\n### P: Proposicion AF, c=%d\n", c);
  Disp I = creciente(n);
  auto Ms = matchings(n + 1);
  Cuenta cu;
  long t = 0;
  for (int a = 0; a <= n; a++)
    for (int b = a + 1; b <= n; b++)
      for (auto& mu : Ms) {
        if (tiene(mu, a, b)) continue;
        Disp M, E;
        int caso;
        construyeAF(n, a, b, mu, M, E, caso);
        string s = ab(a, b, mu), k = " caso " + to_string(caso) + (b == n ? ", b=n" : ", b<n");
        cu("ternas (a,b,mu)" + k, s);
        t++;
        if (!tr(I, M, n, n)) { cu("FALLA I->M" + k, s); FALLAS++; }
        if (!tr(M, E, n + 1, n + 1)) { cu("FALLA M->E" + k, s); FALLAS++; }
        if (c == 7 && a == 0 && b == 1 && mtxt(mu) == "03 14 25")
          printf("  ejemplo: %s, caso %d: I=%s  M=%s  E=%s\n", s.c_str(), caso, txt(I, n).c_str(),
                 txt(M, n + 1).c_str(), txt(E, n + 2).c_str());
      }
  printf("  ternas (a,b,mu) con c=%d: %ld\n", c, t);
  cu.imprime();
  totP += t;
}

// ---------------------------------------------------------------- S: Corolario AF
// Sistemas en 0..c: W_{c-2} sin parejas, W_{c-1}={ab}, W_c sin z. El prefijo 0..c-3 es cualquiera.
static void parteS(int c) {
  int n = c - 2;
  printf("\n### S: sistemas del Corolario AF, c=%d\n", c);
  Sis S;
  S.n = c + 1;
  S.mu.assign(c + 1, Mat());
  long ns = 0, pb = 0;
  Cuenta cu;
  auto Mc = matchings(c - 1);  // parejas de W_c sin z: letras 0..c-2
  function<void(int)> rec = [&](int k) {
    if (k == c - 2) {
      Sis P;
      P.n = c - 2;
      P.mu.assign(S.mu.begin(), S.mu.begin() + (c - 2));
      bool bueno = buena(P);
      Pares pp = pares(P);
      for (int a = 0; a <= n; a++)
        for (int b = a + 1; b <= n; b++) {
          if (pp.usa(a, b)) continue;
          Pares p2 = pp;
          p2.terna(a, b, c - 1);
          for (auto& mu : Mc) {
            if (!cabe(p2, mu)) continue;
            S.mu[c - 2].clear();
            S.mu[c - 1] = {{a, b}};
            S.mu[c] = mu;
            ns++;
            if (!bueno) continue;
            pb++;
            if (!buena(S)) { cu("FALLA: prefijo 0..c-3 bueno y S malo", txts(S)); FALLAS++; }
          }
        }
      S.mu[c - 1].clear();
      S.mu[c].clear();
      return;
    }
    Pares pp = pares(S);
    for (auto& m : matchings(k)) {
      if (!cabe(pp, m)) continue;
      S.mu[k] = m; rec(k + 1); S.mu[k].clear();
    }
  };
  rec(2);
  printf("  sistemas: %ld; con prefijo 0..c-3 bueno: %ld\n", ns, pb);
  cu.imprime();
  totS += ns; totSpb += pb;
}

// ---------------------------------------------------------------- L: Lema TA y otras tres construcciones
// Las fallas de los modos 0, 2 y 3 cuentan como fallas de enunciados probados.
// El modo 1 es el control negativo. Debe fallar si y solo si el par tiene un ciclo.
static const char* NOMTA[4] = {"la de la nota (maximo al final, z al final)", "minimo al final, z al final",
                               "minimo al principio, z al final", "z primero"};
static void parteL(int c) {
  int n = c - 2;
  printf("\n### L: Lema TA y otras tres construcciones, c=%d\n", c);
  auto Ms = matchings(n + 1);
  Cuenta cu;
  long t = 0, cic = 0, disc = 0, f[4] = {0, 0, 0, 0};
  for (auto& nu : Ms)
    for (auto& mu : Ms) {
      if (!disjuntos(nu, mu)) continue;
      t++;
      string k = " |nu|=" + to_string(nu.size()) + " |mu|=" + to_string(mu.size());
      string s = "nu=" + mtxt(nu) + "  mu=" + mtxt(mu);
      bool ej = c == 5 && mtxt(nu) == "01 23" && mtxt(mu) == "02 13";
      if (ej) printf("  ejemplo: %s\n", s.c_str());
      int nc = 0;
      bool falla1 = false;
      for (int md = 0; md < 4; md++) {
        Disp M, E;
        int q = construyeTA(n, nu, mu, M, E, md);
        if (md == 0) nc = q;
        bool ok = tr(M, E, n + 1, n + 1);
        if (ej) {
          string p = sinServidor(M, E, n + 1, n + 1);
          printf("    %s: M=%s  E=%s  M->E: %d%s\n", NOMTA[md], txt(M, n + 1).c_str(), txt(E, n + 2).c_str(), (int)ok,
                 p.empty() ? "" : ("; prefijo sin servidor " + p).c_str());
        }
        if (ok) continue;
        f[md]++;
        string d = s + "  M=" + txt(M, n + 1) + "  E=" + txt(E, n + 2);
        if (md == 1) { cu("control: minimo al final con z al final falla" + k, d); falla1 = true; }
        else { cu(string("FALLA ") + NOMTA[md] + k, d); FALLAS++; }
      }
      if (ej) printf("    ciclos del ejemplo: %d\n", nc);
      if (nc > 0) cic++;
      if (falla1 != (nc > 0)) disc++;
    }
  printf("  pares (nu,mu) con c=%d: %ld; con algun ciclo: %ld\n", c, t, cic);
  for (int md = 0; md < 4; md++) printf("  fallas, %s: %ld\n", NOMTA[md], f[md]);
  printf("  pares donde la falla del control negativo no coincide con tener un ciclo: %ld\n", disc);
  cu.imprime();
  totL += t; totLctl += f[1]; totCic += cic; totDisc += disc;
}

// ---------------------------------------------------------------- T: Corolario TA
// Sistemas en 0..c: W_{c-3} y W_{c-2} sin parejas, W_{c-1} cualquiera, W_c sin z. Prefijo 0..c-4 cualquiera.
static void parteT(int c) {
  printf("\n### T: sistemas del Corolario TA, c=%d\n", c);
  Sis S;
  S.n = c + 1;
  S.mu.assign(c + 1, Mat());
  long ns = 0, pb = 0;
  Cuenta cu;
  auto Mc = matchings(c - 1);
  function<void(int)> rec = [&](int k) {
    if (k == c - 3) {
      Sis P;
      P.n = c - 3;
      P.mu.assign(S.mu.begin(), S.mu.begin() + (c - 3));
      bool bueno = buena(P);
      Pares pp = pares(P);
      for (auto& nu : Mc) {
        if (!cabe(pp, nu)) continue;
        Pares p2 = pp;
        for (auto& q : nu) p2.terna(q.first, q.second, c - 1);
        for (auto& mu : Mc) {
          if (!cabe(p2, mu)) continue;
          S.mu[c - 3].clear(); S.mu[c - 2].clear();
          S.mu[c - 1] = nu; S.mu[c] = mu;
          ns++;
          if (!bueno) continue;
          pb++;
          if (!buena(S)) { cu("FALLA: prefijo 0..c-4 bueno y S malo", txts(S)); FALLAS++; }
        }
      }
      S.mu[c - 1].clear();
      S.mu[c].clear();
      return;
    }
    Pares pp = pares(S);
    for (auto& m : matchings(k)) {
      if (!cabe(pp, m)) continue;
      S.mu[k] = m; rec(k + 1); S.mu[k].clear();
    }
  };
  rec(c - 3 < 2 ? c - 3 : 2);  // con c=4 el prefijo 0..c-4 tiene un solo punto
  printf("  sistemas: %ld; con prefijo 0..c-4 bueno: %ld\n", ns, pb);
  cu.imprime();
  totT += ns; totTpb += pb;
}

// ---------------------------------------------------------------- A: Observación de varias parejas
// Recorre toda M de W_{c-1} y toda E0 de W'_c con M-n -> E0.
// R son las letras antes de n en M. Si n está en una pareja, R incluye a su compañera.
// Q recorre los prefijos de E0 con R ▷ Q. Si R es el total de M-n, Q es E0 entera, como en el lema.
// E es E0 con z justo después de Q. Se pide M -> E.
static void parteA(int c, int kmin) {
  int n = c - 2;
  printf("\n### A: Observacion de varias parejas, c=%d, |nu|>=%d\n", c, kmin);
  u32 L = (1u << (n + 1)) - 1;
  auto Ms = matchings(n + 1);
  Cuenta cu;
  map<int, long> porNu;
  for (auto& nu : Ms) {
    if ((int)nu.size() < kmin) continue;
    int pn[16];
    compa(n, nu, pn);
    auto MD = disps(L, nu);
    for (auto& mu : Ms) {
      if (!disjuntos(nu, mu)) continue;
      auto E0s = disps(L, mu);
      for (auto& M : MD) {
        Disp D2 = quita(M, n + 1, n);
        int l = lugar(M, n + 1, n);
        u32 R = M.k[l];
        if (pn[n] >= 0) R |= 1u << pn[n];
        int r = __builtin_popcount(R);
        for (auto& E0 : E0s) {
          if (!tr(D2, E0, n, n)) continue;
          vector<int> qs;
          if (r == n) qs.push_back(n + 1);  // R es el total de M-n: Q es E0 entera
          else {
            if (E0.k[r] != NADA && dom(R, E0.k[r])) qs.push_back(r);
            if (E0.k[r + 1] != NADA && dom(E0.k[r + 1], R | 1u << n)) qs.push_back(r + 1);
          }
          if (qs.empty()) { cu("SIN Q", "nu=" + mtxt(nu) + " mu=" + mtxt(mu)); totSinQ++; FALLAS++; }
          for (int q : qs) {
            Disp E;
            for (auto& x : E.k) x = NADA;
            for (int j = 0; j <= n + 1; j++)
              if (E0.k[j] != NADA) {
                if (j <= q) E.k[j] = E0.k[j];
                if (j >= q) E.k[j + 1] = E0.k[j] | 1u << (n + 1);
              }
            porNu[nu.size()]++;
            if (!tr(M, E, n + 1, n + 1)) {
              cu("FALLA M->E |nu|=" + to_string(nu.size()), "nu=" + mtxt(nu) + " mu=" + mtxt(mu) + " M=" + txt(M, n + 1) + " E=" + txt(E, n + 2));
              FALLAS++;
            }
          }
        }
      }
    }
  }
  long t = 0;
  for (auto& x : porNu) {
    printf("  ternas (M,E0,Q) con |nu|=%d: %ld\n", x.first, x.second);
    t += x.second;
    if (x.first >= 2) totA2 += x.second;
  }
  printf("  ternas (M,E0,Q) con c=%d: %ld\n", c, t);
  cu.imprime();
  totA += t;
}

// ---------------------------------------------------------------- F: límite, z en una pareja de W_c
// Sea z' la compañera de z en mu. Si z' es a o b, el caso es incompatible.
// Ahí la terna {a,b,z} comparte dos puntos con {z,z',c}. La parte cuenta esos casos aparte.
static void parteF(int c, int kmin) {
  int n = c - 2;
  printf("\n### F: z en una pareja de W_c, c=%d, |mu|>=%d\n", c, kmin);
  u32 L1 = (1u << (n + 1)) - 1, L = (1u << (n + 2)) - 1;
  Disp I = creciente(n);
  Cuenta cu;
  auto Ms = matchings(n + 2);
  for (int a = 0; a <= n; a++)
    for (int b = a + 1; b <= n; b++) {
      Mat nu = {{a, b}};
      vector<Disp> MD;
      for (auto& M : disps(L1, nu))
        if (tr(I, M, n, n)) MD.push_back(M);
      for (auto& mu : Ms) {
        int pz = -1;
        for (auto& p : mu)
          if (p.second == n + 1) pz = p.first;
        if (pz < 0 || tiene(mu, a, b) || (int)mu.size() < kmin) continue;
        string t = " |mu|=" + to_string(mu.size()), s = ab(a, b, mu);
        if (pz == a || pz == b) { cu("incompatibles: z en pareja con a o con b" + t, s); continue; }
        cu("compatibles" + t, s);
        auto ED = disps(L, mu);
        bool hay = false;
        for (auto& M : MD) {
          for (auto& E : ED)
            if (tr(M, E, n + 1, n + 1)) { hay = true; break; }
          if (hay) break;
        }
        if (!hay) cu("compatibles con I sin cadena" + t, s);
      }
    }
  cu.imprime();
}

// ---------------------------------------------------------------- K: fila 11 de LG1, §8
static void parteK() {
  printf("\n### K: fila 11 de LG1_ALINEACION.md, 8: sistema 046 156 017 237 457, D=I\n");
  int n = 5;
  u32 L1 = (1u << (n + 1)) - 1, L = (1u << (n + 2)) - 1;
  Disp I = creciente(n);
  Mat nu = {{0, 4}, {1, 5}}, mu = {{0, 1}, {2, 3}, {4, 5}};
  int nM = 0, nC = 0;
  for (auto& M : disps(L1, nu)) {
    if (!tr(I, M, n, n)) continue;
    nM++;
    int k = 0, k2 = 0;
    for (auto& E : disps(L, mu))
      if (tr(M, E, n + 1, n + 1)) k++;
    Disp B = quita(M, n + 1, n);  // M-n
    for (auto& E0 : disps(L1, mu))
      if (tr(B, E0, n, n)) k2++;
    printf("  M=%s con I->M; continuaciones en W_7: %d; continuaciones de M-n en W'_7: %d\n", txt(M, n + 1).c_str(), k, k2);
    nC += k;
  }
  printf("  M con I->M: %d; cadenas desde I: %d\n", nM, nC);
}

// ---------------------------------------------------------------- U: listas universales
// Recorre todo par (nu,mu) de emparejamientos disjuntos de 0..n.
// Supone W_{c-2} sin parejas y z suelta en W_c. Cuenta estos pares:
//   sinU:  ninguna U_j tiene cadena U_j -> M -> E;
//   sinAL: ninguna U_j tiene M con U_j -> M y M-n con continuación en W'_c;
//   sinU0: U_0 no tiene cadena; sinI: I=U_{n-1} no tiene cadena;
//   sinM:  ninguna U_j tiene cadena y ninguna M tiene continuación. Un guion dice «no calculado».
static void parteU(int c, bool libre) {
  int n = c - 2;
  printf("\n### U: listas universales, c=%d\n", c);
  u32 L1 = (1u << (n + 1)) - 1, L = (1u << (n + 2)) - 1;
  vector<Disp> U;
  for (auto& o : ordenesU(n)) U.push_back(lista(o));
  auto Ms = matchings(n + 1);
  vector<vector<Disp>> MD(Ms.size()), ED(Ms.size()), E0(Ms.size());
  vector<vector<u32>> desde(Ms.size());  // máscara de las j con U_j -> M
  for (size_t i = 0; i < Ms.size(); i++) {
    MD[i] = disps(L1, Ms[i]); ED[i] = disps(L, Ms[i]); E0[i] = disps(L1, Ms[i]);
    desde[i].assign(MD[i].size(), 0);
    for (size_t x = 0; x < MD[i].size(); x++)
      for (int j = 0; j < n; j++)
        if (tr(U[j], MD[i][x], n, n)) desde[i][x] |= 1u << j;
  }
  map<pair<int, int>, array<long, 6>> cu;
  map<string, string> ej;
  for (size_t a = 0; a < Ms.size(); a++)
    for (size_t b = 0; b < Ms.size(); b++) {
      const Mat &nu = Ms[a], &mu = Ms[b];
      if (!disjuntos(nu, mu)) continue;
      auto& C = cu[{(int)nu.size(), (int)mu.size()}];
      C[0]++;
      u32 conj = 0;
      bool al = false;
      for (size_t x = 0; x < MD[a].size(); x++) {
        u32 m = desde[a][x];
        if (!m) continue;
        if (m & ~conj)
          for (auto& E : ED[b])
            if (tr(MD[a][x], E, n + 1, n + 1)) { conj |= m; break; }
        if (!al) {
          Disp B = quita(MD[a][x], n + 1, n);
          for (auto& E : E0[b])
            if (tr(B, E, n, n)) { al = true; break; }
        }
      }
      string s = "nu=" + mtxt(nu) + "  mu=" + mtxt(mu), kk = to_string(nu.size()) + "," + to_string(mu.size());
      if (!conj) { C[1]++; if (!ej.count("sinU " + kk)) ej["sinU " + kk] = s; }
      if (!al) { C[2]++; if (!ej.count("sinAL " + kk)) ej["sinAL " + kk] = s; }
      if (!(conj & 1)) C[3]++;
      if (!(conj >> (n - 1) & 1)) C[4]++;
      if (libre && !conj) {
        bool lb = false;
        for (auto& M : MD[a]) {
          for (auto& E : ED[b])
            if (tr(M, E, n + 1, n + 1)) { lb = true; break; }
          if (lb) break;
        }
        if (!lb) { C[5]++; if (!ej.count("sinM " + kk)) ej["sinM " + kk] = s; }
      }
    }
  printf("  |nu| |mu|      pares    sinU   sinAL   sinU0    sinI    sinM\n");
  map<int, array<long, 6>> porNu;
  for (auto& x : cu) {
    auto& v = x.second;
    printf("  %4d %4d %10ld %7ld %7ld %7ld %7ld %7s\n", x.first.first, x.first.second, v[0], v[1], v[2], v[3], v[4],
           libre ? to_string(v[5]).c_str() : "-");
    for (int i = 0; i < 6; i++) porNu[x.first.first][i] += v[i];
  }
  for (auto& x : porNu) {
    auto& v = x.second;
    printf("  suma |nu|=%d: pares %ld, sinU %ld, sinAL %ld, sinU0 %ld, sinI %ld, sinM %s\n", x.first, v[0], v[1], v[2], v[3], v[4],
           libre ? to_string(v[5]).c_str() : "-");
  }
  for (auto& x : ej) printf("  primer ejemplo %s: %s\n", x.first.c_str(), x.second.c_str());
}

// Ejemplo de la parte U: c=8 y nu=03 14 25. Cuenta las M de W_7 con U_j -> M.
static void ejemploU() {
  int c = 8, n = c - 2;
  printf("\n### U: ejemplo c=8, nu=03 14 25\n");
  u32 L1 = (1u << (n + 1)) - 1;
  Mat nu = {{0, 3}, {1, 4}, {2, 5}};
  auto MD = disps(L1, nu);
  auto UO = ordenesU(n);
  for (int j = 0; j < n; j++) {
    Disp U = lista(UO[j]);
    int k = 0;
    for (auto& M : MD)
      if (tr(U, M, n, n)) k++;
    printf("  U_%d = %s: %d continuaciones en W_7\n", j, txt(U, n).c_str(), k);
  }
}

// ---------------------------------------------------------------- V: una pareja, b<n
// Por (a,b,mu) mira las listas U_j. Cuenta tres cosas.
//   cont: alguna U_j tiene continuación en W'_c. Es la hipótesis de LG1.
//   vec:  alguna U_j tiene a y b vecinas, y continuación. Es la Observación de las vecinas (LG1, §5.3).
//   jug:  alguna U_j cumple (a) o (b) del Lema de la jugada (LG1, §5.4).
static void parteV(int c) {
  int n = c - 2;
  printf("\n### V: una pareja, hipotesis de LG1, vecinas y jugada desde las U_j, c=%d\n", c);
  u32 L1 = (1u << (n + 1)) - 1;
  auto UO = ordenesU(n);
  auto Ms = matchings(n + 1);
  Cuenta cu;
  for (int a = 0; a <= n; a++)
    for (int b = a + 1; b < n; b++)
      for (auto& mu : Ms) {
        if (tiene(mu, a, b)) continue;
        auto E0 = disps(L1, mu);
        u32 suel = L1;
        for (auto& p : mu) suel &= ~(1u << p.first | 1u << p.second);
        auto cont = [&](const Disp& D) -> bool {
          for (auto& e : E0)
            if (tr(D, e, n, n)) return true;
          return false;
        };
        // ¿D sin la letra x continúa en W'_c sin x? La letra x es suelta en mu.
        // La letra nueva es n.
        auto sinx = [&](const Disp& D, int x) -> bool {
          Disp Dq = quita(D, n, x);
          for (auto& e : disps(L1 & ~(1u << x), mu))
            if (tr(Dq, e, n - 1, n)) return true;
          return false;
        };
        u32 Jcont = 0, Jvec = 0, Jjug = 0;
        for (int j = 0; j < n; j++) {
          auto& o = UO[j];
          Disp D = lista(o);
          bool cj = cont(D);
          if (cj) Jcont |= 1u << j;
          int ia = find(o.begin(), o.end(), a) - o.begin(), ib = find(o.begin(), o.end(), b) - o.begin();
          if (cj && abs(ia - ib) == 1) Jvec |= 1u << j;
          int p = ia < ib ? a : b, q = ia < ib ? b : a;  // p y q: a y b en el orden de U_j
          if ((suel >> q & 1) && sinx(D, q)) Jjug |= 1u << j;
          else if ((suel >> p & 1) && sinx(D, p)) Jjug |= 1u << j;
        }
        string s = ab(a, b, mu), t = " |mu|=" + to_string(mu.size());
        cu("total" + t, s);
        if (!Jcont) cu("ninguna U_j continua en W'_c" + t, s);
        if (!Jvec && !Jjug) cu("ninguna U_j con vecinas ni jugada" + t, s);
      }
  cu.imprime();
}

// ---------------------------------------------------------------- J: tirar y empujar desde I
// LG1, §5.4: tirar mueve b junto a a; empujar mueve a junto a b. La letra n va en cualquier lugar.
// Se pide: alguna de esas M cumple I -> M y tiene continuación en W_c.
static void parteJ(int c) {
  int n = c - 2;
  printf("\n### J: tirar y empujar desde I, n en cualquier lugar, c=%d\n", c);
  u32 L = (1u << (n + 2)) - 1;
  Disp I = creciente(n);
  auto Ms = matchings(n + 1);
  Cuenta cu;
  for (int a = 0; a < n; a++)
    for (int b = a + 1; b < n; b++) {
      vector<Disp> fam;
      for (int f = 0; f < 2; f++) {
        vector<u32> bl;
        for (int x = 0; x < n; x++) {
          if (x == (f == 0 ? b : a)) continue;
          if (x == (f == 0 ? a : b)) bl.push_back(1u << a | 1u << b);
          else bl.push_back(1u << x);
        }
        for (size_t p = 0; p <= bl.size(); p++) {
          auto r = bl;
          r.insert(r.begin() + p, 1u << n);
          Disp M = bloques(r);
          if (tr(I, M, n, n)) fam.push_back(M);
          else cu(string("M sin I->M (") + (f == 0 ? "tirar" : "empujar") + ")", "a=" + to_string(a) + " b=" + to_string(b) + " M=" + txt(M, n + 1));
        }
      }
      for (auto& mu : Ms) {
        if (tiene(mu, a, b)) continue;
        auto E = disps(L, mu);
        string s = ab(a, b, mu), t = " |mu|=" + to_string(mu.size());
        cu("total" + t, s);
        bool alguna = false;
        for (auto& M : fam) {
          for (auto& e : E)
            if (tr(M, e, n + 1, n + 1)) { alguna = true; break; }
          if (alguna) break;
        }
        if (!alguna) cu("ninguna M de tirar o empujar continua" + t, s);
      }
    }
  cu.imprime();
}

// ---------------------------------------------------------------- C: listas comunes
// Una lista común tiene a y b vecinas y cada pareja de mu vecina.
// M_L une [a b]. E_L une las parejas de mu y termina en z. Se pide U_j -> M_L para alguna j.
static void parteC(int c) {
  int n = c - 2;
  printf("\n### C: listas comunes desde las U_j, c=%d\n", c);
  vector<Disp> U;
  for (auto& o : ordenesU(n)) U.push_back(lista(o));
  auto Ms = matchings(n + 1);
  Cuenta cu;
  for (int a = 0; a < n; a++)
    for (int b = a + 1; b < n; b++)
      for (auto& mu : Ms) {
        if (tiene(mu, a, b)) continue;
        int pm[16];
        compa(n, mu, pm);
        // El camino a'-a-b-b' es un bloque de la lista.
        // Las demás componentes son parejas de mu o letras sueltas.
        vector<int> P1;
        if (pm[a] >= 0) P1.push_back(pm[a]);
        P1.push_back(a); P1.push_back(b);
        if (pm[b] >= 0) P1.push_back(pm[b]);
        vector<vector<int>> comp;
        vector<int> usado(n + 1, 0);
        for (int x : P1) usado[x] = 1;
        for (int x = 0; x <= n; x++)
          if (!usado[x]) {
            if (pm[x] >= 0) { comp.push_back({x, pm[x]}); usado[pm[x]] = 1; }
            else comp.push_back({x});
            usado[x] = 1;
          }
        int K = comp.size();
        vector<int> ord(K + 1);
        for (int i = 0; i <= K; i++) ord[i] = i;  // la componente K es el camino
        u32 jbuenos = 0;
        do {
          for (int ori = 0; ori < 2; ori++)
            for (int msk = 0; msk < (1 << K); msk++) {
              vector<int> Lst;
              for (int i : ord) {
                if (i == K) {
                  if (ori == 0) for (int x : P1) Lst.push_back(x);
                  else for (int q = (int)P1.size() - 1; q >= 0; q--) Lst.push_back(P1[q]);
                } else {
                  auto v = comp[i];
                  if (v.size() == 2 && (msk >> i & 1)) swap(v[0], v[1]);
                  for (int x : v) Lst.push_back(x);
                }
              }
              vector<u32> bm, be;
              for (size_t i = 0; i < Lst.size(); i++) {
                int x = Lst[i];
                if (x == a || x == b) {
                  if (bm.empty() || !((bm.back() >> a & 1) || (bm.back() >> b & 1))) bm.push_back(1u << a | 1u << b);
                } else bm.push_back(1u << x);
                if (pm[x] >= 0) {
                  if (be.empty() || !(be.back() >> x & 1)) be.push_back(1u << x | 1u << pm[x]);
                } else be.push_back(1u << x);
              }
              be.push_back(1u << (n + 1));
              Disp M = bloques(bm), E = bloques(be);
              if (!tr(M, E, n + 1, n + 1)) { cu("FALLA M_L -> E_L", ab(a, b, mu)); FALLAS++; }
              for (int j = 0; j < n; j++)
                if (tr(U[j], M, n, n)) jbuenos |= 1u << j;
            }
        } while (next_permutation(ord.begin(), ord.end()));
        string s = ab(a, b, mu), t = " |mu|=" + to_string(mu.size());
        cu("total" + t, s);
        if (!jbuenos) cu("sin lista comun desde las U_j" + t, s);
      }
  cu.imprime();
}
// Ejemplo de la parte C. Cuenta las cadenas desde las U_j.
// Cuenta también las continuaciones de cada U_j en W'_c.
static void ejemploC() {
  int c = 7, n = c - 2;
  printf("\n### C: ejemplo c=7, nu=34, mu=05 13 24\n");
  u32 L1 = (1u << (n + 1)) - 1, L = (1u << (n + 2)) - 1;
  Mat nu = {{3, 4}}, mu = {{0, 5}, {1, 3}, {2, 4}};
  vector<Disp> U;
  for (auto& o : ordenesU(n)) U.push_back(lista(o));
  auto MD = disps(L1, nu), ED = disps(L, mu), E0 = disps(L1, mu);
  long cad = 0;
  for (auto& M : MD) {
    u32 js = 0;
    for (int j = 0; j < n; j++)
      if (tr(U[j], M, n, n)) js |= 1u << j;
    if (!js) continue;
    for (auto& E : ED)
      if (tr(M, E, n + 1, n + 1)) cad++;
  }
  printf("  pares (M,E) con U_j -> M -> E para alguna j: %ld\n", cad);
  for (int j = 0; j < n; j++) {
    int k = 0;
    for (auto& e : E0)
      if (tr(U[j], e, n, n)) k++;
    printf("  U_%d = %s: %d continuaciones en W'_c\n", j, txt(U[j], n).c_str(), k);
  }
}

// ---------------------------------------------------------------- Z: z al final de E
// Recorre el caso 4 de AF. Cuenta tres cosas.
//   La M de AF sin ninguna E con z al final y M -> E. Usa el orden de construyeAF.
//   Lo mismo con cada orden de phi. Cambia el orden de los bloques y la vuelta de las parejas.
//   Los casos sin cadena desde I con z al final de E.
// E con z al final: e0 es una disposición de W_c sin z.
static Disp conZ(const Disp& e0, int n) {
  Disp e = e0;
  e.k[n + 2] = e0.k[n + 1] | 1u << (n + 1);
  return e;
}
// Bloques de mu dentro de F, por su letra menor, como en construyeAF.
static vector<u32> bloquesF(int n, int a, int b, const int* pm) {
  vector<int> us(n + 1, 0);
  us[a] = us[b] = 1;
  if (pm[a] >= 0) us[pm[a]] = 1;
  if (pm[b] >= 0) us[pm[b]] = 1;
  vector<u32> F;
  for (int x = 0; x <= n; x++)
    if (!us[x]) {
      if (pm[x] >= 0) { F.push_back(1u << x | 1u << pm[x]); us[pm[x]] = 1; }
      else F.push_back(1u << x);
      us[x] = 1;
    }
  return F;
}
// M de AF del caso 4 con otro orden de phi.
// o da el orden de los bloques. El bit i de s da vuelta la pareja F[i].
// Con o creciente y s=0 es la M de construyeAF.
static Disp mAF(const vector<u32>& F, const vector<int>& o, int s, int a, int b, int ap, int bp) {
  vector<u32> R;
  for (int i : o) {
    vector<int> L;
    for (int x = 0; x < 32; x++)
      if (F[i] >> x & 1) L.push_back(x);
    if (L.size() == 2 && (s >> i & 1)) swap(L[0], L[1]);
    for (int x : L) R.push_back(1u << x);
  }
  R.push_back(1u << ap);
  R.push_back(1u << bp);
  R.push_back(1u << a | 1u << b);
  return bloques(R);
}
// Recorre cada orden de phi. Llama a f con cada M.
static void ordenesPhi(const vector<u32>& F, int a, int b, int ap, int bp, const function<void(const Disp&)>& f) {
  int parejas = 0;
  for (size_t i = 0; i < F.size(); i++)
    if (__builtin_popcount(F[i]) == 2) parejas |= 1 << i;
  vector<int> o;
  for (size_t i = 0; i < F.size(); i++) o.push_back((int)i);
  do
    for (int s = 0; s < 1 << F.size(); s++)
      if (!(s & ~parejas)) f(mAF(F, o, s, a, b, ap, bp));
  while (next_permutation(o.begin(), o.end()));
}
static void parteZ(int c) {
  int n = c - 2;
  printf("\n### Z: caso 4 de AF, z al final de E, c=%d\n", c);
  Disp I = creciente(n);
  u32 L = (1u << (n + 1)) - 1;
  auto Ms = matchings(n + 1);
  Cuenta cu;
  long tot = 0, totx = 0, sinAF = 0, sinAFx = 0, sinM = 0, alguno = 0, algunox = 0, difAF = 0, sinIM = 0;
  for (int a = 0; a <= n; a++)
    for (int b = a + 1; b <= n; b++)
      for (auto& mu : Ms) {
        if (tiene(mu, a, b)) continue;
        Disp Maf, Eaf;
        int caso;
        construyeAF(n, a, b, mu, Maf, Eaf, caso);
        if (caso != 4) continue;
        int pm[16];
        compa(n, mu, pm);
        bool cruz = pm[a] > b;  // en el caso 4 vale b'>a; es cruzado si además a'>b
        string u = cruz ? " cruzado (a'>b)" : " no cruzado (a'<b)", s = ab(a, b, mu);
        cu("total caso 4" + u, s);
        tot++;
        if (cruz) totx++;
        auto E0 = disps(L, mu);
        auto admite = [&](const Disp& M) {
          for (auto& e0 : E0)
            if (tr(M, conZ(e0, n), n + 1, n + 1)) return true;
          return false;
        };
        if (!admite(Maf)) {
          cu("orden del control, sin E con z al final" + u, s);
          sinAF++;
          if (cruz) sinAFx++;
        }
        vector<u32> Fb = bloquesF(n, a, b, pm);
        vector<int> id;
        for (size_t i = 0; i < Fb.size(); i++) id.push_back((int)i);
        Disp M0 = mAF(Fb, id, 0, a, b, pm[a], pm[b]);
        if (memcmp(&M0, &Maf, sizeof(Disp)) != 0) difAF++;
        int ord = 0, adm = 0;
        ordenesPhi(Fb, a, b, pm[a], pm[b], [&](const Disp& M) {
          ord++;
          if (!tr(I, M, n, n)) sinIM++;
          if (admite(M)) adm++;
        });
        if (adm == 0) cu("ordenes de phi: fallan todos" + u, s);
        else if (adm < ord) cu("ordenes de phi: fallan solo algunos" + u, s);
        else cu("ordenes de phi: no falla ninguno" + u, s);
        if (adm > 0) { alguno++; if (cruz) algunox++; }
        Mat nu = {{a, b}};
        bool hay = false;
        for (auto& Md : disps(L, nu)) {
          if (!tr(I, Md, n, n)) continue;
          if (admite(Md)) { hay = true; break; }
        }
        if (!hay) { cu("sin M con I->M y E con z al final" + u, s); sinM++; }
      }
  cu.imprime();
  printf("  casos 4: %ld; la M de AF no tiene E con z al final en %ld, de ellos %ld cruzados\n", tot, sinAF, sinAFx);
  printf("  casos 4 con algun orden de phi que admite z al final: cruzados %ld de %ld; no cruzados %ld de %ld\n",
         algunox, totx, alguno - algunox, tot - totx);
  printf("  M de otros ordenes sin I->M: %ld; diferencias entre mAF y construyeAF: %ld\n", sinIM, difAF);
  printf("  casos 4 sin M con I->M y E con z al final: %ld\n", sinM);
}
// Ejemplos a mano con c=5. Para cada E con z al final, da el primer prefijo de M sin servidor.
static void ejemploZ(int a, int b, const Mat& mu) {
  int n = 3;
  printf("\n### Z: ejemplo c=5, a=%d, b=%d, mu=%s\n", a, b, mtxt(mu).c_str());
  u32 L = (1u << (n + 1)) - 1;
  Disp M, E;
  int caso;
  construyeAF(n, a, b, mu, M, E, caso);
  int k = 0, tot = 0;
  printf("  caso %d: M=%s\n", caso, txt(M, n + 1).c_str());
  for (auto& e0 : disps(L, mu)) {
    Disp e = conZ(e0, n);
    tot++;
    string p = sinServidor(M, e, n + 1, n + 1);
    if (p.empty()) k++;
    printf("    E=%s: %s\n", txt(e, n + 2).c_str(), p.empty() ? "M->E" : ("prefijo sin servidor " + p).c_str());
  }
  printf("  disposiciones E con z al final: %d; con M->E: %d\n", tot, k);
  printf("  E de AF: %s; M->E: %d\n", txt(E, n + 2).c_str(), (int)tr(M, E, n + 1, n + 1));
}
// Ejemplo con c=7: la M de AF depende del orden de phi.
// Para cada orden, da las E con z al final y M -> E.
static void ejemploZorden() {
  int n = 5, a = 0, b = 2;
  Mat mu = {{0, 3}, {2, 5}};
  printf("\n### Z: ejemplo c=7, a=%d, b=%d, mu=%s, cada orden de phi\n", a, b, mtxt(mu).c_str());
  int pm[16];
  compa(n, mu, pm);
  u32 L = (1u << (n + 1)) - 1;
  auto E0 = disps(L, mu);
  Disp I = creciente(n);
  ordenesPhi(bloquesF(n, a, b, pm), a, b, pm[a], pm[b], [&](const Disp& M) {
    vector<string> buenas;
    for (auto& e0 : E0) {
      Disp e = conZ(e0, n);
      if (tr(M, e, n + 1, n + 1)) buenas.push_back(txt(e, n + 2));
    }
    printf("  M=%s; I->M: %d; E con z al final y M->E: %zu\n", txt(M, n + 1).c_str(), (int)tr(I, M, n, n), buenas.size());
    for (auto& t : buenas) printf("    E=%s\n", t.c_str());
  });
}

// ---------------------------------------------------------------- Principal
int main() {
  ini_dom();
  printf("control_amalgama: control de AMALGAMA_CASOS_CHICOS.md\n");
  for (int c = 4; c <= 10; c++) parteP(c);
  for (int c = 4; c <= 7; c++) parteS(c);
  for (int c = 3; c <= 10; c++) parteL(c);
  for (int c = 4; c <= 7; c++) parteT(c);
  for (int c = 4; c <= 7; c++) parteA(c, 0);
  parteA(8, 2);
  parteF(6, 0);
  parteF(7, 0);
  parteF(8, 4);
  parteK();
  for (int c = 5; c <= 8; c++) parteU(c, true);
  parteU(9, false);
  ejemploU();
  for (int c = 5; c <= 8; c++) parteV(c);
  for (int c = 5; c <= 9; c++) parteJ(c);
  for (int c = 5; c <= 9; c++) parteC(c);
  ejemploC();
  for (int c = 5; c <= 8; c++) parteZ(c);
  ejemploZ(0, 1, {{0, 2}, {1, 3}});
  ejemploZ(0, 2, {{0, 1}, {2, 3}});
  ejemploZorden();
  printf("\n### Resumen\n");
  printf("  P: ternas (a,b,mu) con c de 4 a 10: %ld\n", totP);
  printf("  S: sistemas con c de 4 a 7: %ld; con prefijo 0..c-3 bueno: %ld\n", totS, totSpb);
  printf("  L: pares (nu,mu) con c de 3 a 10: %ld; con algun ciclo: %ld\n", totL, totCic);
  printf("  L: el control negativo falla en %ld pares; discrepancias con tener un ciclo: %ld\n", totLctl, totDisc);
  printf("  T: sistemas con c de 4 a 7: %ld; con prefijo 0..c-4 bueno: %ld\n", totT, totTpb);
  printf("  A: ternas (M,E0,Q): %ld; con dos parejas o mas: %ld; sin Q: %ld\n", totA, totA2, totSinQ);
  printf("  fallas de los enunciados probados (P, S, L sin el control negativo, T, A y M_L -> E_L): %ld\n", FALLAS);
  printf("  tiempo de procesador: %.1f s\n", (double)clock() / CLOCKS_PER_SEC);
  return 0;
}
