// Control de CIMA_TRES_TERNAS.md: un paso y dos pasos con tres parejas o mas en W_c.
// Claude Opus (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este programa.
//
// Que hace. Modelo: orden por peso puro y pila de un lado. "Servir" es la definicion
// literal del puente (DOMINANCIA_DE_UN_LADO.md, seccion 3). Partes:
//   1  un paso: toda B, toda W_c compatible, con j = 0 a 3. Prueba el Lema P y el Lema P3.
//   2  nucleos: criterio de puntas contra la busqueda, con j = 3. Cuentas con j = 2 y 4.
//   3  lista creciente, y el contraejemplo de c = 7 por fuerza bruta.
//   4  casos finales de dos pasos: Lemas S3, S4 y S3', y los casos con falla.
//   5  casos minimos con j = 2 y j = 3.
//   6  dos pasos con tres palabras compatibles, c = 7 y 8, por separacion.
//   7  listas universales con j = 3.
// Compilar: c++ -O2 -std=c++17 -o control_cima_tres_ternas control_cima_tres_ternas.cpp
// Usar:     ./control_cima_tres_ternas            corre las siete partes
//           ./control_cima_tres_ternas 2 4        corre solo las partes 2 y 4
// Es determinista. Usa un solo hilo.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
typedef unsigned long long u64;
typedef vector<pair<int,int>> Pares;
typedef array<int,13> Pref;  // Pref[k] = mascara del prefijo de k letras, o -1

static int C_;               // c: W_c tiene las letras 0..c-1
static u64 ALTO, CUENTA[1 << 11];
static void preparar(int c) {
  C_ = c; ALTO = 0;
  for (int i = 0; i < c; i++) ALTO |= 1ull << (6 * i + 5);
  for (int m = 0; m < 1 << c; m++) {
    CUENTA[m] = 0;
    for (int t = 0; t < c; t++) CUENTA[m] |= (u64)__builtin_popcount(m >> t) << (6 * t);
  }
}
// X <= Y en el orden de Gale: para todo umbral t, #{x en X: x>=t} <= #{y en Y: y>=t}
static inline bool gale(int X, int Y) { return (((CUENTA[Y] | ALTO) - CUENTA[X]) & ALTO) == ALTO; }
// La misma relacion, umbral por umbral, sin la tabla.
static bool galeLenta(int X, int Y) {
  for (int t = 0; t < 12; t++) if (__builtin_popcount(X >> t) > __builtin_popcount(Y >> t)) return false;
  return true;
}
// Transicion literal, sin tabla: todo prefijo viejo tiene un servidor nuevo.
static bool transicionLenta(const Pref& V, const Pref& N, int m, int g) {
  for (int k = 0; k <= m; k++) if (V[k] >= 0) {
    bool ok = (N[k] >= 0 && galeLenta(V[k], N[k])) || (N[k + 1] >= 0 && galeLenta(N[k + 1], V[k] | g));
    if (!ok) return false;
  }
  return true;
}
static bool transicion(const Pref& V, const Pref& N, int m, int g) {
  for (int k = 1; k < m; k++) if (V[k] >= 0)
    if (!((N[k] >= 0 && gale(V[k], N[k])) || (N[k + 1] >= 0 && gale(N[k + 1], V[k] | g)))) return false;
  return true;
}
// Continuacion: recorre las mascaras alcanzables. V: prefijos viejos, m letras, g: mascara de la letra nueva.
// bl: bloques de la palabra nueva. Si E no es nulo, deja ahi los prefijos de una continuacion.
static bool continua(const Pref& V, int m, int g, const int* bl, int nb, Pref* E = nullptr) {
  static int cola[13][2048], visto[2048], padre[2048], sello = 0;
  int n[14]; memset(n, 0, sizeof n); sello++; cola[0][0] = 0; n[0] = 1;
  for (int s = 0; s <= m; s++) for (int q = 0; q < n[s]; q++) {
    int X = cola[s][q];
    bool porI = V[s] < 0 || gale(V[s], X);
    for (int i = 0; i < nb; i++) {
      if (X & bl[i]) continue;
      int Y = X | bl[i]; if (visto[Y] == sello) continue;
      int s2; bool ok;
      if (!(bl[i] & (bl[i] - 1))) { s2 = s + 1; ok = porI || gale(Y, V[s] | g); }
      else { s2 = s + 2; ok = porI && (V[s + 1] < 0 || gale(Y, V[s + 1] | g)); }
      if (!ok) continue;
      visto[Y] = sello; padre[Y] = X;
      if (s2 == m + 1) {
        if (E) { E->fill(-1); for (int Z = Y; ; Z = padre[Z]) { (*E)[__builtin_popcount(Z)] = Z; if (!Z) break; } }
        return true;
      }
      cola[s2][n[s2]++] = Y;
    }
  }
  return false;
}
static Pref prefijos(const int* B, int n) {
  Pref p; p.fill(-1); p[0] = 0; int P = 0, k = 0;
  for (int i = 0; i < n; i++) { P |= B[i]; k += __builtin_popcount(B[i]); p[k] = P; }
  return p;
}
static void emparejamientos(int m, int j, vector<Pares>& o, Pares e = Pares(), int us = 0, int des = 0) {
  if ((int)e.size() == j) { o.push_back(e); return; }
  for (int x = des; x < m; x++) if (!(us >> x & 1)) for (int y = x + 1; y < m; y++) if (!(us >> y & 1)) {
    e.push_back({x, y}); emparejamientos(m, j, o, e, us | 1 << x | 1 << y, x + 1); e.pop_back();
  }
}
static int separados(const Pares& p) { int s = 0; for (auto& a : p) for (auto& b : p) if (a.second < b.first) s++; return s; }
static int letras(const Pares& p) { int m = 0; for (auto& a : p) m |= 1 << a.first | 1 << a.second; return m; }
static vector<int> bloques(const Pares& p, int m) {
  vector<int> b; int us = letras(p);
  for (auto& a : p) b.push_back(1 << a.first | 1 << a.second);
  for (int i = 0; i < m; i++) if (!(us >> i & 1)) b.push_back(1 << i);
  return b;
}
static void escribir(const Pares& p) { for (auto& a : p) printf("{%d,%d}", a.first, a.second); if (p.empty()) printf("sin parejas"); }
// Ternas {a,b,cv} de la palabra de cv y {x,y,cw} de una palabra posterior: a lo sumo un punto comun.
static bool compatibles(const Pares& v, int cv, const Pares& w) {
  for (auto& a : v) for (auto& b : w)
    if (__builtin_popcount((1 << a.first | 1 << a.second | 1 << cv) & (1 << b.first | 1 << b.second)) > 1) return false;
  return true;
}
static bool fuerte(int x, int y, int a, int b) { return min(a, b) <= x && x <= a && y >= max(a, b); }
static bool debil(int x, int y, int a, int b, int d) {
  if (fuerte(x, y, a, b)) return true;
  int s[3] = {a, b, d}; sort(s, s + 3);
  return x <= min(a, b) && y <= max(a, b) && x >= s[0] && y >= s[1];
}
// Criterio del Lema P3 en una lista L de n letras (n = 6 con g suelta, n = 5 con g en pareja).
static bool criterio(const Pares& p, const int* L, int n) {
  for (int i = 0; i < 3; i++) for (int k = 0; k < 3; k++) if (i != k) {
    bool a = fuerte(p[i].first, p[i].second, L[0], L[1]), b = fuerte(p[k].first, p[k].second, L[n - 1], L[n - 2]);
    if (n == 5) { if (a && b) return true; continue; }
    if (a && debil(p[k].first, p[k].second, L[5], L[4], L[3])) return true;
    if (b && debil(p[i].first, p[i].second, L[0], L[1], L[2])) return true;
  }
  return false;
}

// ---------- Parte 1 ----------
namespace p1 {
int J, B[11], nB; vector<Pares> top; vector<vector<int>> bl; vector<int> sp, us;
u64 tot[8], sin[8], exc[8], viol;
bool lema(size_t t) {  // true: el lema asegura continuacion
  const Pares& p = top[t];
  if (J < 2) return true;
  if (J == 2) {
    if (!sp[t]) return true;
    pair<int,int> l = p[0], h = p[1]; if (l.first > h.first) swap(l, h);
    int a = -1, b = -1;
    for (int q = 0; q < nB; q++) { if (B[q] >> l.first & 1) a = q; if (B[q] >> l.second & 1) b = q; }
    if (a > b) swap(a, b);
    for (int q = 0; q < nB; q++) for (int z = h.first; z <= h.second; z++)
      if ((B[q] >> z & 1) && !(a < q && q < b)) return true;
    return false;
  }
  int R[11], n = 0, d[6], nd = 0;
  for (int q = 0; q < nB; q++) {
    int m = B[q] & us[t]; if (!m) continue;
    R[n++] = __builtin_ctz(m); m &= m - 1;
    if (m) { d[nd++] = n - 1; R[n++] = __builtin_ctz(m); }
  }
  for (int s = 0; s < 1 << nd; s++) {
    int L[11]; memcpy(L, R, sizeof L);
    for (int i = 0; i < nd; i++) if (s >> i & 1) swap(L[d[i]], L[d[i] + 1]);
    if (criterio(p, L, n)) return true;
  }
  return false;
}
void rec(int u) {
  int c = C_;
  if (u == (1 << (c - 1)) - 1) {
    Pref V = prefijos(B, nB); int enp = 0;
    for (int q = 0; q < nB; q++) if (B[q] & (B[q] - 1)) enp |= B[q];
    for (size_t t = 0; t < top.size(); t++) {
      bool ok = true;
      for (int i = 0; i < J && ok; i++) {
        int m = bl[t][i];
        if (m >> (c - 1) & 1) ok = !(m & enp); else for (int q = 0; q < nB; q++) if (B[q] == m) ok = false;
      }
      if (!ok) continue;
      bool l = lema(t), v = continua(V, c - 1, 1 << (c - 1), bl[t].data(), bl[t].size());
      tot[sp[t]]++; sin[sp[t]] += !v; exc[sp[t]] += !l; viol += l && !v;
    }
    return;
  }
  for (int x = 0; x < c - 1; x++) if (!(u >> x & 1)) {
    B[nB++] = 1 << x; rec(u | 1 << x); nB--;
    for (int y = x + 1; y < c - 1; y++) if (!(u >> y & 1)) { B[nB++] = 1 << x | 1 << y; rec(u | 1 << x | 1 << y); nB--; }
  }
}
void caso(int c, int j) {
  preparar(c); J = j; top.clear(); bl.clear(); sp.clear(); us.clear(); nB = 0; viol = 0;
  memset(tot, 0, sizeof tot); memset(sin, 0, sizeof sin); memset(exc, 0, sizeof exc);
  emparejamientos(c, j, top);
  for (auto& p : top) { bl.push_back(bloques(p, c)); sp.push_back(separados(p)); us.push_back(letras(p)); }
  rec(0); u64 a = 0, b = 0, e = 0;
  for (int s = 0; s < 8; s++) { a += tot[s]; b += sin[s]; e += exc[s]; }
  printf("c=%d j=%d casos=%llu sin_salida=%llu excepcion_del_lema=%llu violaciones=%llu\n", c, j, a, b, e, viol);
  if (j >= 2) for (int s = 0; s < 8; s++) if (tot[s])
    printf("   pares_separados=%d casos=%llu sin_salida=%llu excepcion=%llu\n", s, tot[s], sin[s], exc[s]);
  fflush(stdout);
}
void correr() {
  printf("PARTE 1. Un paso. Toda B y toda W_c compatible con B.\n");
  for (int c = 4; c <= 8; c++) for (int j = 0; j <= 2; j++) if (2 * j < c) caso(c, j);
  for (int c = 6; c <= 9; c++) caso(c, 3);
}
}
// ---------- Parte 2 ----------
static void parte2() {
  printf("PARTE 2. Nucleos: B es una lista de las letras de las parejas de W_c.\n");
  u64 suma = 0;
  for (int j = 2; j <= 4; j++) for (int gs = 1; gs >= 0; gs--) {
    int c = 2 * j + gs, n = c - 1; preparar(c); vector<Pares> T; emparejamientos(2 * j, j, T);
    u64 tot = 0, sin = 0, dis = 0, cz = 0, czs = 0;
    for (auto& p : T) {
      vector<int> b = bloques(p, c), L(n); iota(L.begin(), L.end(), 0); bool cr = !separados(p);
      do {
        int B[11]; for (int i = 0; i < n; i++) B[i] = 1 << L[i];
        bool v = continua(prefijos(B, n), n, 1 << (c - 1), b.data(), b.size());
        tot++; sin += !v; if (cr) { cz++; czs += !v; }
        if (j == 3 && v != criterio(p, L.data(), n)) dis++;
      } while (next_permutation(L.begin(), L.end()));
    }
    printf("j=%d g_%s nucleos=%llu sin_salida=%llu ; con parejas cruzadas: nucleos=%llu sin_salida=%llu", j, gs ? "suelta" : "en_pareja", tot, sin, cz, czs);
    if (j == 3) { printf(" ; discrepancias con el criterio de puntas=%llu", dis); suma += tot; }
    printf("\n");
  }
  printf("j=3 nucleos comparados con el criterio en total=%llu\n", suma);
}
// ---------- Parte 3 ----------
static void parte3() {
  printf("PARTE 3. Lista creciente B = 0,1,...,c-2.\n");
  for (int c = 6; c <= 10; c++) for (int j = 3; j <= 4; j++) if (2 * j <= c) {
    preparar(c); vector<Pares> T; emparejamientos(c, j, T); int B[11]; for (int i = 0; i < c - 1; i++) B[i] = 1 << i;
    Pref V = prefijos(B, c - 1); u64 r[2][2] = {{0, 0}, {0, 0}};
    for (auto& p : T) {
      int en[3] = {-1, -1, -2};
      for (int i = 0; i < j; i++) for (int z = 0; z < 3; z++) if (p[i].first == z || p[i].second == z) en[z] = i;
      bool h = en[0] >= 0 && en[1] >= 0 && en[2] >= 0 && en[0] != en[1] && en[0] != en[2] && en[1] != en[2];
      vector<int> b = bloques(p, c); r[h][continua(V, c - 1, 1 << (c - 1), b.data(), b.size())]++;
    }
    printf("c=%d j=%d W_c con 0,1,2 en tres parejas distintas: %llu sin salida, %llu con continuacion ; las demas: %llu y %llu\n", c, j, r[1][0], r[1][1], r[0][0], r[0][1]);
  }
  preparar(7); Pares p = {{0, 3}, {1, 4}, {2, 5}}; vector<int> b = bloques(p, 7); sort(b.begin(), b.end());
  int B[6] = {1, 2, 4, 8, 16, 32}; Pref V = prefijos(B, 6); u64 n = 0, s = 0;
  do { n++; s += transicionLenta(V, prefijos(b.data(), b.size()), 6, 1 << 6); } while (next_permutation(b.begin(), b.end()));
  printf("contraejemplo c=7, W_7 con {0,3}{1,4}{2,5}, B=0 1 2 3 4 5: disposiciones E=%llu, continuaciones=%llu\n", n, s);
}
// ---------- Parte 4 ----------
// Casos finales: toda letra menor que c-2 esta en una pareja de W_{c-1} o de W_c. C es una lista.
// Cada cadena hallada se verifica con transicionLenta, que no usa la tabla ni la busqueda.
static u64 otraCuenta(int c, int ja, int jb, bool sep) {  // cuenta las ventanas recorriendo conjuntos de pares
  vector<int> P; for (int x = 0; x < c; x++) for (int y = x + 1; y < c; y++) P.push_back(1 << x | 1 << y);
  u64 r = 0; int n = P.size(), viejo = 1 << (c - 1), todo = (1 << (c - 2)) - 1; vector<int> ab;
  if (ja == 0) ab.push_back(0); else for (int m : P) if (!(m & viejo)) ab.push_back(m);
  vector<int> id(jb); iota(id.begin(), id.end(), 0);
  while (true) {
    int u = 0; bool ok = true; for (int i : id) { if (u & P[i]) ok = false; u |= P[i]; }
    if (ok) {
      bool s = false;
      for (int i : id) for (int k : id) if (31 - __builtin_clz(P[i]) < __builtin_ctz(P[k])) s = true;
      if (s == sep) for (int m : ab) {
        bool co = (((u | m) & todo) == todo);
        if (m) for (int i : id) if (P[i] == m || ((P[i] & viejo) && (P[i] & m))) co = false;
        r += co;
      }
    }
    int i = jb - 1; while (i >= 0 && id[i] == n - jb + i) i--;
    if (i < 0) break;
    id[i]++; for (int k = i + 1; k < jb; k++) id[k] = id[k - 1] + 1;
  }
  return r;
}
static void finales(const char* nombre, int ja, int jb, int c0, int c1, bool listar) {
  printf("%s: %d parejas en W_{c-1}, %d en W_c, c de %d a %d\n", nombre, ja, jb, c0, c1);
  u64 T[2][4]; memset(T, 0, sizeof T); u64 testigos = 0, malos = 0;
  for (int c = c0; c <= c1; c++) {
    preparar(c); vector<Pares> A, Z; emparejamientos(c - 1, ja, A); emparejamientos(c, jb, Z);
    int n = 1 << (c - 2), g = 1 << (c - 1), m = c - 2; u64 R[2][4]; memset(R, 0, sizeof R);
    vector<Pref> Cs; vector<vector<int>> Cl; vector<int> L(m); iota(L.begin(), L.end(), 0);
    do { int B[11]; for (int i = 0; i < m; i++) B[i] = 1 << L[i]; Cs.push_back(prefijos(B, m)); Cl.push_back(L); } while (next_permutation(L.begin(), L.end()));
    for (auto& a : A) {
      vector<Pref> Bs; vector<int> ba = bloques(a, c - 1); sort(ba.begin(), ba.end());
      for (auto& z : Z) {
        if (!compatibles(a, c - 1, z) || (((letras(a) | letras(z)) & (n - 1)) != n - 1)) continue;
        if (Bs.empty()) do Bs.push_back(prefijos(ba.data(), ba.size())); while (next_permutation(ba.begin(), ba.end()));
        int s = separados(z) > 0; vector<int> bz = bloques(z, c); vector<int> viv;
        for (size_t i = 0; i < Bs.size(); i++) {
          Pref E; if (!continua(Bs[i], c - 1, g, bz.data(), bz.size(), &E)) continue;
          viv.push_back(i); if (!transicionLenta(Bs[i], E, c - 1, g)) malos++;
        }
        u64 f = 0; int ej = -1;
        for (size_t q = 0; q < Cs.size(); q++) {
          bool ok = false;
          for (size_t i = 0; i < viv.size() && !ok; i++) if (transicion(Cs[q], Bs[viv[i]], m, n)) {
            ok = true; testigos++; if (!transicionLenta(Cs[q], Bs[viv[i]], m, n)) malos++;
            swap(viv[i], viv[i / 2]);
          }
          if (!ok) { f++; if (ej < 0) ej = q; }
        }
        R[s][0]++; R[s][1] += f > 0; R[s][2] += Cs.size(); R[s][3] += f;
        if (f && listar) {
          printf("   falla c=%d W_%d=", c, c - 1); escribir(a); printf(" W_%d=", c); escribir(z);
          printf(" %s listas_sin_cadena=%llu primera C=", s ? "separadas" : "cruzadas", f);
          for (size_t i = 0; i < Cl[ej].size(); i++) printf(i ? " %d" : "%d", Cl[ej][i]); printf("\n");
        }
      }
    }
    for (int s = 0; s < 2; s++) {
      printf("  c=%d %s ventanas=%llu (otra cuenta %llu) con_falla=%llu listas=%llu sin_cadena=%llu\n", c, s ? "con dos parejas separadas" : "parejas cruzadas", R[s][0], otraCuenta(c, ja, jb, s), R[s][1], R[s][2], R[s][3]);
      for (int i = 0; i < 4; i++) T[s][i] += R[s][i];
    }
    fflush(stdout);
  }
  for (int s = 0; s < 2; s++) printf("  TOTAL %s ventanas=%llu con_falla=%llu listas=%llu sin_cadena=%llu\n", s ? "con dos parejas separadas" : "parejas cruzadas", T[s][0], T[s][1], T[s][2], T[s][3]);
  printf("  TOTAL ventanas=%llu listas=%llu ; cadenas verificadas=%llu verificaciones fallidas=%llu\n", T[0][0] + T[1][0], T[0][2] + T[1][2], testigos, malos);
}
static void parte4() {
  printf("PARTE 4. Casos finales de dos pasos.\n");
  finales("Lema S3", 0, 3, 6, 8, true);
  finales("Lema S4", 0, 4, 8, 10, true);
  finales("Lema S3' (separadas) y caso cruzado", 1, 3, 6, 10, true);
  finales("Intento fallido: cuatro parejas en W_c", 1, 4, 8, 8, true);
  // Fuerza bruta de las listas sin cadena de c=6, sin tabla ni busqueda.
  preparar(6); vector<Pares> A, Z; emparejamientos(5, 1, A); emparejamientos(6, 3, Z); u64 w = 0, l = 0;
  for (auto& a : A) for (auto& z : Z) if (compatibles(a, 5, z) && !separados(z)) {
    vector<int> ba = bloques(a, 5), bz = bloques(z, 6); sort(ba.begin(), ba.end()); sort(bz.begin(), bz.end());
    vector<int> L = {0, 1, 2, 3}; u64 f = 0;
    do {
      int B[4]; for (int i = 0; i < 4; i++) B[i] = 1 << L[i]; Pref V = prefijos(B, 4); bool ok = false;
      vector<int> x = ba;
      do { Pref M = prefijos(x.data(), x.size()); if (!transicionLenta(V, M, 4, 16)) continue;
        vector<int> y = bz; do ok = ok || transicionLenta(M, prefijos(y.data(), y.size()), 5, 32); while (next_permutation(y.begin(), y.end()));
      } while (next_permutation(x.begin(), x.end()));
      f += !ok;
    } while (next_permutation(L.begin(), L.end()));
    w += f > 0; l += f;
  }
  printf("Fuerza bruta con c=6, una pareja en W_5 y tres cruzadas en W_6: ventanas con falla=%llu listas sin cadena=%llu\n", w, l);
}
// ---------- Parte 5 ----------
namespace p5 {
int J, B[11], nB, enp; Pares p; u64 tot[5], sin[5], mini[5];
bool viva(const int* X, int n) {
  int g = 1 << (C_ - 1), P = 0, bl[11], nb = 0; for (int i = 0; i < n; i++) P |= X[i];
  for (auto& a : p) bl[nb++] = 1 << a.first | 1 << a.second;
  for (int z = 0; z < C_; z++) if (((P | g) >> z & 1) && !(enp >> z & 1)) bl[nb++] = 1 << z;
  return continua(prefijos(X, n), __builtin_popcount(P), g, bl, nb);
}
void caso(int np) {
  tot[np]++; if (!viva(B, nB)) { sin[np]++; return; }
  int R[12];
  for (int q = 0; q < nB; q++) {
    if (B[q] & (B[q] - 1)) {
      int x = B[q] & -B[q], y = B[q] ^ x;
      for (int o = 0; o < 2; o++) { int n = 0; for (int i = 0; i < nB; i++) if (i != q) R[n++] = B[i]; else { R[n++] = o ? y : x; R[n++] = o ? x : y; } if (viva(R, n)) return; }
    } else if (!(B[q] & enp)) { int n = 0; for (int i = 0; i < nB; i++) if (i != q) R[n++] = B[i]; if (viva(R, n)) return; }
  }
  mini[np]++;
}
bool adm(int u, int z) { return (enp >> z & 1) || z == 0 || (enp >> (z - 1) & 1) || (u >> (z - 1) & 1); }
void rec(int u, int np) {
  int c = C_; if (u == (1 << (c - 1)) - 1) { caso(np); return; }
  for (int x = 0; x < c - 1; x++) if (!(u >> x & 1) && adm(u, x)) {
    B[nB++] = 1 << x; rec(u | 1 << x, np); nB--;
    if (np < 3) for (int y = x + 1; y < c - 1; y++) if (!(u >> y & 1) && adm(u | 1 << x, y)) {
      int m = 1 << x | 1 << y; bool ok = true;
      for (auto& a : p) if ((1 << a.first | 1 << a.second) == m || (a.second == c - 1 && (m >> a.first & 1))) ok = false;
      if (ok) { B[nB++] = m; rec(u | m, np + 1); nB--; }
    }
  }
}
void corrida(int c, int j, bool gp, bool soloSep) {
  preparar(c); J = j; memset(tot, 0, sizeof tot); memset(sin, 0, sizeof sin); memset(mini, 0, sizeof mini);
  vector<Pares> T; emparejamientos(c, j, T);
  for (auto& q : T) if ((letras(q) >> (c - 1) & 1) == gp && (!soloSep || separados(q))) { p = q; enp = letras(q); nB = 0; rec(0, 0); }
  u64 s = 0; for (int i = 0; i < 4; i++) s += mini[i];
  printf("j=%d g_%s%s letras_de_mas=%d minimos=%llu ; con 0,1,2,3 parejas en B: %llu %llu %llu %llu\n", j, gp ? "en_pareja" : "suelta", soloSep ? " separadas" : "", c - 2 * j - (gp ? 0 : 1), s, mini[0], mini[1], mini[2], mini[3]);
  fflush(stdout);
}
void correr() {
  printf("PARTE 5. Casos minimos, con a lo sumo tres parejas en B. Letras de mas de una clase, en orden creciente.\n");
  for (int c = 5; c <= 9; c++) corrida(c, 2, false, true);
  for (int c = 7; c <= 9; c++) corrida(c, 3, false, false);
  for (int c = 6; c <= 9; c++) corrida(c, 3, true, false);
}
}
// ---------- Parte 6 ----------
static void generar(const vector<int>& bl, int m, int V, int k, Pref& d, vector<Pref>& o) {
  if (k == m) { o.push_back(d); return; }
  for (int b : bl) if (!(V & b)) { int s = k + __builtin_popcount(b); d[s] = V | b; generar(bl, m, V | b, s, d, o); d[s] = -1; }
}
static void parte6() {
  printf("PARTE 6. Dos pasos: tres palabras compatibles y C con alguna continuacion en W_{c-1}.\n");
  for (int c = 7; c <= 8; c++) for (int j = 2; j <= 3; j++) {
    preparar(c); vector<Pares> E2, E1, E0;
    for (int i = 0; 2 * i <= c - 2; i++) emparejamientos(c - 2, i, E2);
    for (int i = 0; 2 * i <= c - 1; i++) emparejamientos(c - 1, i, E1);
    emparejamientos(c, j, E0); vector<vector<Pref>> D2;
    for (auto& e : E2) { vector<Pref> o; Pref d; d.fill(-1); d[0] = 0; generar(bloques(e, c - 2), c - 2, 0, 0, d, o); D2.push_back(o); }
    map<array<int,2>, array<u64,2>> R;
    for (auto& m : E1) {
      vector<Pref> Bs; Pref d; d.fill(-1); d[0] = 0; generar(bloques(m, c - 1), c - 1, 0, 0, d, Bs);
      size_t w = (Bs.size() + 63) / 64; vector<pair<int,vector<vector<u64>>>> Ad;
      for (size_t q = 0; q < E2.size(); q++) if (compatibles(E2[q], c - 2, m)) {
        vector<vector<u64>> a;
        for (auto& Cc : D2[q]) { vector<u64> s(w, 0); bool al = false; for (size_t i = 0; i < Bs.size(); i++) if (transicion(Cc, Bs[i], c - 2, 1 << (c - 2))) { s[i >> 6] |= 1ull << (i & 63); al = true; } if (al) a.push_back(s); }
        Ad.push_back(make_pair((int)q, a));
      }
      for (auto& t : E0) if (compatibles(m, c - 1, t)) {
        vector<int> bt = bloques(t, c); vector<u64> L(w, 0);
        for (size_t i = 0; i < Bs.size(); i++) if (continua(Bs[i], c - 1, 1 << (c - 1), bt.data(), bt.size())) L[i >> 6] |= 1ull << (i & 63);
        for (auto& x : Ad) if (compatibles(E2[x.first], c - 2, t)) {
          auto& r = R[{separados(t), (int)m.size()}];
          for (auto& s : x.second) { r[0]++; bool ok = false; for (size_t i = 0; i < w && !ok; i++) ok = s[i] & L[i]; r[1] += !ok; }
        }
      }
    }
    u64 a = 0, f = 0; map<int,u64> S; for (auto& x : R) { a += x.second[0]; f += x.second[1]; S[x.first[0]] += x.second[1]; }
    printf("c=%d j=%d casos=%llu fallas=%llu\n", c, j, a, f);
    for (auto& x : S) {
      printf("   pares_separados=%d fallas=%llu ; por parejas en W_{c-1} (cantidad:fallas):", x.first, x.second);
      for (auto& y : R) if (y.first[0] == x.first) printf(" %d:%llu", y.first[1], y.second[1]); printf("\n");
    }
    fflush(stdout);
  }
}
// ---------- Parte 7 ----------
static void parte7() {
  printf("PARTE 7. Listas universales U_i: letras 0..5 crecientes con la letra 6 en el lugar i. c=8, tres parejas en las letras 0..5.\n");
  preparar(8); vector<Pares> T; emparejamientos(6, 3, T);
  for (auto& p : T) {
    vector<int> b = bloques(p, 8); int v = 0;
    for (int i = 0; i <= 6; i++) { int B[7], n = 0; for (int z = 0; z <= 6; z++) { if (z == i) B[n++] = 1 << 6; if (z < 6) B[n++] = 1 << z; } v += continua(prefijos(B, 7), 7, 1 << 7, b.data(), b.size()); }
    printf("   "); escribir(p); printf(" %s: listas con continuacion=%d de 7\n", separados(p) ? "separadas" : "cruzadas", v);
  }
}
int main(int n, char** v) {
  bool c[8]; for (int i = 0; i < 8; i++) c[i] = n == 1;
  for (int i = 1; i < n; i++) { int p = atoi(v[i]); if (p >= 1 && p <= 7) c[p] = true; }
  if (c[1]) p1::correr();
  if (c[2]) parte2();
  if (c[3]) parte3();
  if (c[4]) parte4();
  if (c[5]) p5::correr();
  if (c[6]) parte6();
  if (c[7]) parte7();
  printf("FIN\n");
}
