// Programa del revisor de CASO_CRUZADO_TRES_TERNAS.md.
// Escrito desde el texto de la nota. No usa codigo del autor.
// Una letra es un bit. Un prefijo es una mascara. Una disposicion es una lista de bloques.
// "Servir" se decide con cuentas empaquetadas; el modo literal usa otra funcion, sin tablas.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <functional>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef uint64_t u64;
typedef vector<int> Disp;               // bloques en orden, como mascaras
typedef vector<pair<int,int>> Match;    // parejas (a<b)

static u64 pk[1 << 13], GU;             // umbrales 1..12: alcanza si los tamanos son iguales
static void init() {
  for (int t = 0; t < 12; t++) GU |= 16ull << (5 * t);
  for (int x = 0; x < (1 << 13); x++)
    for (int t = 1; t <= 12; t++) pk[x] |= (u64)__builtin_popcount(x >> t) << (5 * (t - 1));
}
static inline bool gale(int x, int y) { return ((((pk[y] | GU) - pk[x])) & GU) == GU; }

// ---------- version literal, sin tablas ----------
static bool galeLit(int x, int y) {
  for (int t = 0; t < 14; t++) {
    int a = 0, b = 0;
    for (int i = t; i < 14; i++) { a += x >> i & 1; b += y >> i & 1; }
    if (a > b) return false;
  }
  return true;
}
static bool transLit(const Disp& D, const Disp& E, int g) {
  int P = 0;
  for (int b : D) {
    P |= b;
    int V = 0; bool ok = false;
    for (int e : E) {
      V |= e;
      int sv = __builtin_popcount(V), sp = __builtin_popcount(P);
      if (sv == sp && galeLit(P, V)) ok = true;
      if (sv == sp + 1 && galeLit(V, P | 1 << g)) ok = true;
    }
    if (!ok) return false;
  }
  return true;
}

// ---------- palabras ----------
static vector<int> bloques(int m, const Match& M) {
  vector<int> r; int u = 0;
  for (auto& p : M) { r.push_back(1 << p.first | 1 << p.second); u |= r.back(); }
  for (int i = 0; i < m; i++) if (!(u >> i & 1)) r.push_back(1 << i);
  sort(r.begin(), r.end());
  return r;
}
static void matchings(int m, int maxp, vector<Match>& out) {
  Match cur;
  function<void(int, int)> rec = [&](int i, int used) {
    if (i == m) { out.push_back(cur); return; }
    rec(i + 1, used);
    if (used >> i & 1 || (int)cur.size() >= maxp) return;
    for (int j = i + 1; j < m; j++) if (!(used >> j & 1)) {
      cur.push_back({i, j}); rec(i + 1, used | 1 << i | 1 << j); cur.pop_back();
    }
  };
  rec(0, 0);
}
static bool compat(const Match& A, int ca, const Match& B, int cb) {
  for (auto& p : A) for (auto& q : B) {
    int x = 1 << p.first | 1 << p.second | 1 << ca, y = 1 << q.first | 1 << q.second | 1 << cb;
    if (__builtin_popcount(x & y) > 1) return false;
  }
  return true;
}
static bool separadas(pair<int,int> p, pair<int,int> q) { return p.second < q.first || q.second < p.first; }
static bool cruzadas(const Match& M) {
  for (size_t i = 0; i < M.size(); i++) for (size_t j = 0; j < i; j++) if (separadas(M[i], M[j])) return false;
  return true;
}

// ---------- prefijos por tamano ----------
struct Pre { int p[15]; int m; };
static Pre prefijos(const Disp& D) {
  Pre r; memset(r.p, -1, sizeof r.p); int V = 0, s = 0;
  for (int b : D) { V |= b; s += __builtin_popcount(b); r.p[s] = V; }
  r.m = s; return r;
}
// Agrega el bloque b a (V,s,ok). ok: el prefijo viejo de tamano s ya esta servido.
static inline bool paso(const Pre& P, int V, int s, bool ok, int b, int& V2, int& s2, bool& ok2) {
  int g = 1 << P.m; V2 = V | b;
  if (b & (b - 1)) {
    if (!ok) return false;
    s2 = s + 2;
    if (s + 1 <= P.m && P.p[s + 1] >= 0 && !gale(V2, P.p[s + 1] | g)) return false;
  } else {
    s2 = s + 1;
    if (!ok && !gale(V2, P.p[s] | g)) return false;
  }
  ok2 = s2 > P.m || P.p[s2] < 0 || gale(P.p[s2], V2);
  return true;
}
// Hay continuacion de P en la palabra de bloques w. Con marcas de estados muertos.
static uint32_t marca[1 << 14]; static uint32_t sello = 0;
static bool viveRec(const Pre& P, const vector<int>& w, int V, int s, bool ok) {
  if (s == P.m + 1) return true;
  uint32_t& k = marca[V << 1 | (int)ok];
  if (k == sello) return false;
  for (int b : w) if (!(V & b)) {
    int V2, s2; bool o2;
    if (paso(P, V, s, ok, b, V2, s2, o2) && viveRec(P, w, V2, s2, o2)) return true;
  }
  k = sello; return false;
}
static bool viva(const Pre& P, const vector<int>& w, int c) {
  (void)c; sello++; return viveRec(P, w, 0, 0, true);
}
// Recorre las continuaciones. f devuelve true para cortar.
template <class F> static bool conts(const Pre& P, const vector<int>& w, Pre& Q, int V, int s, bool ok, Disp& st, F& f) {
  if (s == P.m + 1) return f(st, Q);
  for (int b : w) if (!(V & b)) {
    int V2, s2; bool o2;
    if (!paso(P, V, s, ok, b, V2, s2, o2)) continue;
    if (s2 == s + 2) Q.p[s + 1] = -1;
    Q.p[s2] = V2; st.push_back(b);
    bool r = conts(P, w, Q, V2, s2, o2, st, f);
    st.pop_back(); if (r) return true;
  }
  return false;
}
template <class F> static bool continuaciones(const Pre& P, const vector<int>& w, F f) {
  Pre Q; memset(Q.p, -1, sizeof Q.p); Q.m = P.m + 1; Disp st;
  return conts(P, w, Q, 0, 0, true, st, f);
}
// 1 abierta, 0 cerrada, -1 sin decidir con ese tope de B.
static int abierta(const Pre& C, const vector<int>& w1, const vector<int>& w2, long tope, Disp* tB = nullptr) {
  long n = 0; bool lleno = false;
  bool r = continuaciones(C, w1, [&](const Disp& B, const Pre& PB) {
    if (viva(PB, w2, 0)) { if (tB) *tB = B; return true; }
    if (tope && ++n >= tope) { lleno = true; return true; }
    return false;
  });
  if (lleno) return -1;
  return r;
}
// La misma decision, sin tope, armando B y E a la vez. Guarda los estados muertos.
// E va atrasada: agrega un bloque solo cuando se conocen los prefijos de B que mira.
struct Conj {
  const Pre& C; const vector<int>&w1, &w2; Pre B; vector<uint32_t> tab; size_t n = 0;
  Conj(const Pre& c, const vector<int>& a, const vector<int>& b) : C(c), w1(a), w2(b), tab(1024, 0) { memset(B.p, -1, sizeof B.p); B.m = C.m + 1; }
  size_t lugar(const vector<uint32_t>& t, uint32_t k) { size_t i = (k * 2654435761u) >> 7 & (t.size() - 1); while (t[i] && t[i] != k) i = (i + 1) & (t.size() - 1); return i; }
  void pon(uint32_t k) {
    if (2 * ++n > tab.size()) { vector<uint32_t> v(tab.size() * 4, 0); for (uint32_t x : tab) if (x) v[lugar(v, x)] = x; tab.swap(v); }
    tab[lugar(tab, k)] = k;
  }
  // VE<2^13 y VB<2^12; la marca final evita la clave 0
  bool rec(int VB, int sB, bool oB, int VE, int sE, bool oE) {
    if (sE == B.m + 1) return true;
    if (sE + 2 <= sB || sB == B.m) {
      for (int b : w2) if (!(VE & b)) { int V, t; bool o; if (paso(B, VE, sE, oE, b, V, t, o) && rec(VB, sB, oB, V, t, o)) return true; }
      return false;
    }
    int ult = sB && B.p[sB - 1] >= 0 ? __builtin_ctz(VB ^ B.p[sB - 1]) : 15;
    if (sB == 1) ult = __builtin_ctz(VB);
    uint32_t k = (uint32_t)VE | (uint32_t)VB << 13 | (uint32_t)ult << 25 | (uint32_t)oB << 29 | (uint32_t)oE << 30 | 1u << 31;
    if (tab[lugar(tab, k)]) return false;
    for (int b : w1) if (!(VB & b)) {
      int V, t; bool o; if (!paso(C, VB, sB, oB, b, V, t, o)) continue;
      if (t == sB + 2) B.p[sB + 1] = -1;
      B.p[t] = V; bool r = rec(V, t, o, VE, sE, oE);
      if (r) return true;
    }
    pon(k); return false;
  }
};
static bool abiertaConj(const Pre& C, const vector<int>& w1, const vector<int>& w2) { Conj J(C, w1, w2); return J.rec(0, 0, true, 0, 0, true); }
static string str(const Disp& D) {
  string s;
  for (int b : D) {
    if (!s.empty()) s += ' ';
    if (b & (b - 1)) { s += '['; s += to_string(__builtin_ctz(b)); s += ' '; s += to_string(31 - __builtin_clz(b)); s += ']'; }
    else s += to_string(__builtin_ctz(b));
  }
  return s;
}
static string str(const Match& M) { string s; for (auto& p : M) s += "{" + to_string(p.first) + "," + to_string(p.second) + "}"; return s.empty() ? "-" : s; }
static double seg() { return (double)clock() / CLOCKS_PER_SEC; }
static pair<int,int> par(int a, int b) { return {min(a, b), max(a, b)}; }

// ---------- familia 6: parametros p,w,x,y ----------
struct Ven { int p, w, x, y; Match m1, m2; vector<int> b1, b2; };
static vector<Ven> familia6(int c) {
  vector<Ven> r; int n = c - 2, g = c - 1;
  for (int p = 0; p <= c - 3; p++) for (int w = 0; w <= c - 3; w++) for (int x = 0; x < p; x++) for (int y = 0; y < p; y++) {
    if (w == p || w == x || w == y || x == y) continue;
    Ven v{p, w, x, y, {par(p, n)}, {par(x, n), par(y, g), par(p, w)}, {}, {}};
    sort(v.m2.begin(), v.m2.end());
    v.b1 = bloques(c - 1, v.m1); v.b2 = bloques(c, v.m2);
    r.push_back(v);
  }
  return r;
}

// ---------- motor de tres pasos ----------
// Para una palabra W_{c-2} y un conjunto de ventanas, decide cada D.
struct Motor {
  int c; vector<int> b0; vector<Ven> vs; int nw; size_t nd;
  vector<u64> ab, ce, du; long exh = 0;
  Motor(int c_, const Match& M0, const vector<Ven>& v) : c(c_), b0(bloques(c_ - 2, M0)), vs(v) {
    nw = (vs.size() + 63) / 64; nd = 1;
    for (size_t i = 2; i <= b0.size(); i++) nd *= i;
    ab.assign(nd * nw, 0); ce.assign(nd * nw, 0); du.assign(nd * nw, 0);
  }
  size_t rango(const Disp& C) const {
    size_t r = 0; int us = 0, n = b0.size();
    for (int i = 0; i < n; i++) {
      int k = 0;
      for (int j = 0; j < n; j++) { if (b0[j] == C[i]) break; if (!(us & b0[j])) k++; }
      us |= C[i]; r = r * (n - i) + k;
    }
    return r;
  }
  // pend: ventanas a resolver; al volver quedan las que no tienen cadena. Devuelve si hay continuacion.
  bool decide(const Pre& D, vector<u64>& pend) {
    bool hay = false;
    for (int vuelta = 0; vuelta < 2; vuelta++) {
      continuaciones(D, b0, [&](const Disp& C, const Pre& PC) {
        hay = true; size_t i = rango(C) * nw; bool queda = false;
        for (int k = 0; k < nw; k++) {
          pend[k] &= ~ab[i + k];
          u64 q = pend[k] & ~ce[i + k]; if (!vuelta) q &= ~du[i + k];
          while (q) {
            int j = __builtin_ctzll(q); q &= q - 1; const Ven& v = vs[k * 64 + j];
            int r = abierta(PC, v.b1, v.b2, vuelta ? 0 : 60);
            if (r == 1) { ab[i + k] |= 1ull << j; pend[k] &= ~(1ull << j); }
            else if (r == 0) ce[i + k] |= 1ull << j;
            else du[i + k] |= 1ull << j;
            if (vuelta) exh++;
          }
          if (pend[k]) queda = true;
        }
        return !queda;
      });
      bool q = false; for (u64 x : pend) if (x) q = true;
      if (!q) break;
    }
    return hay;
  }
};

// ---------- modo 1: ventanas finales del caso cruzado ----------
static set<string> esperadas;  // patron
static bool patron(int c, const Match& m1, const Match& m2, const Disp& C) {
  auto pos = [&](int l) { for (size_t i = 0; i < C.size(); i++) if (C[i] >> l & 1) return (int)i; return -1; };
  bool t23 = false; for (auto& p : m2) if (p == make_pair(2, 3)) t23 = true;
  int u = (int)C.size() - 1;
  if (c == 6 && m1[0] == make_pair(3, 4)) return pos(3) == 0 || pos(3) == u;
  if (c == 6 && m1[0] == make_pair(2, 4) && t23) return (pos(2) == 0 && pos(3) == u) || (pos(3) == 0 && pos(2) == u);
  if ((c == 9 || c == 10) && m1[0] == make_pair(6, 7)) {
    for (auto& p : m2) if (p.second > 5) return false;
    int T = C[0] | C[1] | C[2], T2 = C[u] | C[u - 1] | C[u - 2];
    if (T > T2) swap(T, T2);
    if (T == 7 && T2 == 56) return true;
    if (t23 && T == (1 | 2 | 8) && T2 == (4 | 16 | 32)) return true;
  }
  return false;
}
static void modoFinales() {
  long nv = 0, nmal = 0, ntot = 0, listas = 0, dis = 0; map<string, pair<int,int>> tab;
  for (int c = 6; c <= 10; c++) {
    vector<Match> a, b; matchings(c - 1, 1, a); matchings(c, 3, b);
    for (auto& m1 : a) if (m1.size() == 1) for (auto& m2 : b) if (m2.size() == 3 && cruzadas(m2) && compat(m1, c - 1, m2, c)) {
      int u = 0; for (auto& p : m1) u |= 1 << p.first | 1 << p.second; for (auto& p : m2) u |= 1 << p.first | 1 << p.second;
      if ((u | 3 << (c - 2)) != (1 << c) - 1) continue;
      nv++; auto w1 = bloques(c - 1, m1), w2 = bloques(c, m2);
      Disp C = bloques(c - 2, {}); int k = 0;
      do {
        listas++; bool cer = abierta(prefijos(C), w1, w2, 0) == 0;
        if (cer) k++;
        if (cer != patron(c, m1, m2, C)) dis++;
        if (c <= 8 && cer == abiertaConj(prefijos(C), w1, w2)) dis++; // segunda busqueda
      } while (next_permutation(C.begin(), C.end()));
      if (k) { nmal++; ntot += k; auto& t = tab["c=" + to_string(c) + " " + str(m1)]; t.first++; t.second += k; printf("  c=%d %s %s cerradas %d\n", c, str(m1).c_str(), str(m2).c_str(), k); }
    }
  }
  printf("finales: ventanas %ld listas %ld; con cerradas %ld; cerradas %ld; discrepancias con el patron %ld\n", nv, listas, nmal, ntot, dis);
  for (auto& t : tab) printf("  %s ventanas %d cerradas %d\n", t.first.c_str(), t.second.first, t.second.second);
}
// ---------- modo 2: cerradas con c<=8, busqueda literal ----------
static void modoLiteral(int c, bool lit) {
  vector<Match> z, a, b; matchings(c - 2, 9, z); matchings(c - 1, 1, a); matchings(c, 3, b);
  long casos = 0, dis = 0; map<int, long> rep;
  for (auto& m1 : a) if (m1.size() == 1) for (auto& m2 : b) if (m2.size() == 3 && cruzadas(m2) && compat(m1, c - 1, m2, c)) {
    auto w1 = bloques(c - 1, m1), w2 = bloques(c, m2);
    vector<Disp> vivas;
    if (lit) {
      vector<Disp> Es; Disp E = w2; do Es.push_back(E); while (next_permutation(E.begin(), E.end()));
      Disp B = w1; do { for (auto& e : Es) if (transLit(B, e, c - 1)) { vivas.push_back(B); break; } } while (next_permutation(B.begin(), B.end()));
    }
    for (auto& m0 : z) if (compat(m0, c - 2, m1, c - 1) && compat(m0, c - 2, m2, c)) {
      Disp C = bloques(c - 2, m0);
      do {
        casos++; bool cer = abierta(prefijos(C), w1, w2, 0) == 0;
        if (cer) rep[m0.size()]++;
        if (c <= 8 && cer == abiertaConj(prefijos(C), w1, w2)) dis++; // segunda busqueda
        if (lit) { bool x = true; for (auto& B : vivas) if (transLit(C, B, c - 2)) { x = false; break; } if (x != cer) dis++; }
      } while (next_permutation(C.begin(), C.end()));
    }
  }
  long t = 0; for (auto& r : rep) t += r.second;
  printf("c=%d casos %ld cerradas %ld", c, casos, t);
  for (auto& r : rep) printf(" [%d parejas: %ld]", r.first, r.second);
  printf(" ; %s: discrepancias %ld", lit ? "fuerza bruta literal en todos" : "dos busquedas", dis);
  printf("\n");
}
// ---------- modo 3: Proposicion I ----------
static void modoPropI(int cmax) {
  for (int c = 6; c <= cmax; c++) {
    long n = 0, mal = 0; int p = c - 3;
    for (int w = 0; w < p; w++) for (int x = 0; x < p; x++) for (int y = 0; y < p; y++) if (w != x && w != y && x != y) {
      Match m1{{c - 3, c - 2}}, m2{{w, c - 3}, {x, c - 2}, {y, c - 1}};
      auto w1 = bloques(c - 1, m1), w2 = bloques(c, m2); Disp T = bloques(c - 3, {});
      do for (int l = 0; l < 2; l++) {
        Disp C = T; if (l) C.push_back(1 << p); else C.insert(C.begin(), 1 << p);
        n++; if (abierta(prefijos(C), w1, w2, 0)) mal++;
      } while (next_permutation(T.begin(), T.end()));
    }
    printf("Prop I c=%d listas %ld abiertas %ld\n", c, n, mal);
  }
}
// ---------- modo 4: base del Lema C, sin (F6) ----------
static void modoBase(int c, int t, int parte, int partes) {
  auto F = familia6(c); vector<Match> z; matchings(c - 2, t, z);
  long ven = 0, casos = 0, pares = 0, mal = 0, exh = 0; int idx = 0; vector<Match> dw;
  for (auto& m0 : z) if ((int)m0.size() == t) {
    bool sep = t == 2 && separadas(m0[0], m0[1]);
    pair<int,int> L = m0[0], H = m0[0]; if (t == 2) { L = min(m0[0], m0[1]); H = max(m0[0], m0[1]); }
    vector<Ven> vs;
    for (auto& v : F) if (compat(m0, c - 2, v.m1, c - 1) && compat(m0, c - 2, v.m2, c)) {
      int K = 1 << v.p | 1 << v.w | 1 << v.x | 1 << v.y; for (auto& q : m0) K |= 1 << q.first | 1 << q.second;
      int R = ((1 << (c - 3)) - 1) & ~K;
      if (R && !(sep && !(R & (R - 1)) && __builtin_ctz(R) > H.first && __builtin_ctz(R) < H.second)) continue;
      vs.push_back(v);
    }
    if (vs.empty()) continue;
    if (idx++ % partes != parte) continue;
    ven += vs.size(); Motor M(c, m0, vs); Disp D = bloques(c - 3, {});
    do {
      if (sep) {
        int pa = -1, pb = -1; for (int i = 0; i < c - 3; i++) { if (D[i] == 1 << L.first) pa = i; if (D[i] == 1 << L.second) pb = i; }
        if (pa > pb) swap(pa, pb);
        bool exc = true;
        for (int i = 0; i < c - 3; i++) { int l = __builtin_ctz(D[i]); if (l >= H.first && l <= H.second && !(pa < i && i < pb)) exc = false; }
        if (exc) continue;
      }
      vector<u64> pend(M.nw, 0); for (size_t i = 0; i < vs.size(); i++) pend[i / 64] |= 1ull << (i % 64);
      pares++; casos += vs.size(); M.decide(prefijos(D), pend);
      for (u64 q : pend) if (q) { mal += __builtin_popcountll(q); printf("SIN CADENA c=%d W=%s D=%s\n", c, str(m0).c_str(), str(D).c_str()); }
    } while (next_permutation(D.begin(), D.end()));
    exh += M.exh;
  }
  printf("base c=%d parejas=%d parte %d/%d ventanas %ld pares(D,W) %ld casos(D,ventana) %ld sin cadena %ld (busquedas completas %ld) %.0fs\n", c, t, parte, partes, ven, pares, casos, mal, exh, seg()); fflush(stdout);
}
// ---------- modo 5: familia 6 completa, toda D ----------
static void modoTres(int c, int parte, int partes, bool lista) {
  auto F = familia6(c); vector<Match> z, z3; matchings(c - 2, 9, z); matchings(c - 3, 9, z3);
  map<int, array<long, 4>> R; int idx = 0; set<string> cuat;
  for (auto& m0 : z) if (!m0.empty()) {
    vector<Ven> vs; for (auto& v : F) if (compat(m0, c - 2, v.m1, c - 1) && compat(m0, c - 2, v.m2, c)) vs.push_back(v);
    if (vs.empty()) continue;
    if (idx++ % partes != parte) continue;
    Motor M(c, m0, vs); auto& r = R[m0.size()]; r[0] += vs.size();
    for (auto& m3 : z3) if (compat(m3, c - 3, m0, c - 2)) {
      vector<u64> ini(M.nw, 0); int k = 0;
      for (size_t i = 0; i < vs.size(); i++) if (compat(m3, c - 3, vs[i].m1, c - 1) && compat(m3, c - 3, vs[i].m2, c)) { ini[i / 64] |= 1ull << (i % 64); k++; }
      if (!k) continue;
      Disp D = bloques(c - 3, m3);
      do {
        auto pend = ini; r[1] += k;
        bool hay = M.decide(prefijos(D), pend);
        if (!hay) { r[3] += k; continue; }
        for (int q = 0; q < M.nw; q++) for (u64 x = pend[q]; x; x &= x - 1) {
          r[2]++; const Ven& v = vs[q * 64 + __builtin_ctzll(x)];
          string s = str(m3) + " " + str(m0) + " " + str(v.m1) + " " + str(v.m2); cuat.insert(s);
          if (lista) printf("EXC %s D= %s\n", s.c_str(), str(D).c_str());
        }
      } while (next_permutation(D.begin(), D.end()));
    }
  }
  for (auto& r : R) printf("tres pasos c=%d parejas %d parte %d/%d ternas de palabras %ld casos %ld sin continuacion %ld excepciones %ld\n", c, r.first, parte, partes, r.second[0], r.second[1], r.second[3], r.second[2]);
  printf("  cuaternas con excepcion %zu  %.0fs\n", cuat.size(), seg()); fflush(stdout);
}
// ---------- modo 6: Lema A ----------
struct Caso { int c; Match m0, m1, m2; Disp C; };
static string clave(const Caso& k) { return to_string(k.c) + "|" + str(k.m0) + "|" + str(k.m1) + "|" + str(k.m2) + "|" + str(k.C); }
static int sube(int mask, int z) { return (mask & ((1 << z) - 1)) | (mask >> z) << (z + 1); }
static Match subeM(Match M, int z) { for (auto& p : M) { if (p.first >= z) p.first++; if (p.second >= z) p.second++; } return M; }
static Caso sinLetra(const Caso& k, int z) { // inserta el rango z en las tres palabras, sin ponerlo en C
  Caso r = k; r.c++; r.m0 = subeM(k.m0, z); r.m1 = subeM(k.m1, z); r.m2 = subeM(k.m2, z);
  for (int& b : r.C) b = sube(b, z);
  return r;
}
static bool compatC(const Caso& k) { return compat(k.m0, k.c - 2, k.m1, k.c - 1) && compat(k.m0, k.c - 2, k.m2, k.c); }
static bool cerradaMix(const Pre& C, const vector<int>& w1, const vector<int>& w2) { // corta primero, completa despues
  static int T = getenv("TOPE") ? atoi(getenv("TOPE")) : 300; // cambia el tiempo, no la respuesta
  vector<int> v1 = w1, v2 = w2; reverse(v1.begin(), v1.end()); reverse(v2.begin(), v2.end());
  int r = T ? abierta(C, w1, w2, T) : -1; if (r < 0 && T) r = abierta(C, v1, v2, T);
  return r < 0 ? !abiertaConj(C, w1, v2) : r == 0;
}
static bool cerradaC(const Caso& k) { return cerradaMix(prefijos(k.C), bloques(k.c - 1, k.m1), bloques(k.c, k.m2)); }
static int baja(int mask, int z) { return (mask & ((1 << z) - 1)) | (mask >> (z + 1)) << z; }
// Parte la pareja i de C, en el orden o, y quita todas las genericas.
static Caso parteYReduce(Caso k, int i, int o) {
  auto q = k.m0[i]; k.m0.erase(k.m0.begin() + i); int b = 1 << q.first | 1 << q.second;
  for (size_t j = 0; j < k.C.size(); j++) if (k.C[j] == b) { k.C[j] = 1 << (o ? q.second : q.first); k.C.insert(k.C.begin() + j + 1, 1 << (o ? q.first : q.second)); break; }
  for (int z = k.c - 3; z >= 0; z--) {
    bool gen = true; for (auto* M : {&k.m0, &k.m1, &k.m2}) for (auto& p : *M) if (p.first == z || p.second == z) gen = false;
    if (!gen) continue;
    k.C.erase(find(k.C.begin(), k.C.end(), 1 << z)); for (int& x : k.C) x = baja(x, z);
    for (auto* M : {&k.m0, &k.m1, &k.m2}) for (auto& p : *M) { p.first -= p.first > z; p.second -= p.second > z; }
    k.c--;
  }
  return k;
}
// Los tres modos de agregar una pareja. Con filtro, descarta por herencia: toda partida reducida debe estar en "in". probados cuenta los casos compatibles distintos.
static map<string, Caso> modos(const map<string, Caso>& in, long& probados, long cuenta[3], bool filtro, long& pasan, int salto = 1) {
  map<string, Caso> todos, out; map<string, int> tipo;
  auto pon = [&](Caso k, int t) { sort(k.m0.begin(), k.m0.end()); if (!compatC(k)) return; string s = clave(k); if (todos.emplace(s, k).second) tipo[s] = t; };
  auto suelta = [](int b) { return !(b & (b - 1)); };
  for (auto& e : in) {
    const Caso& k = e.second; int L = k.c - 2;
    for (size_t i = 0; i + 1 < k.C.size(); i++) if (suelta(k.C[i]) && suelta(k.C[i + 1])) {
      Caso r = k; int b = r.C[i] | r.C[i + 1]; r.C[i] = b; r.C.erase(r.C.begin() + i + 1);
      r.m0.push_back({__builtin_ctz(b), 31 - __builtin_clz(b)}); pon(r, 0);
    }
    for (int z = 0; z <= L; z++) { Caso h = sinLetra(k, z);
      for (size_t i = 0; i < h.C.size(); i++) if (suelta(h.C[i])) {
        Caso r = h; r.C[i] |= 1 << z; int b = r.C[i]; r.m0.push_back({__builtin_ctz(b), 31 - __builtin_clz(b)}); pon(r, 1);
      }
      for (int y = z + 1; y <= L + 1; y++) { Caso h2 = sinLetra(h, y);
        for (size_t i = 0; i <= h2.C.size(); i++) { Caso r = h2; r.C.insert(r.C.begin() + i, 1 << z | 1 << y); r.m0.push_back({z, y}); pon(r, 2); }
      }
    }
  }
  probados = todos.size();
  pasan = 0; long orden = 0; // salto > 1: de los insertar-dos busca uno de cada salto
  for (auto& e : todos) {
    if (tipo[e.first] == 2 ? orden++ % abs(salto) != 0 : salto < 0) continue; // salto < 0: solo insertar-dos
    bool ok = true;
    if (filtro) for (size_t i = 0; i < e.second.m0.size() && ok; i++) for (int o = 0; o < 2 && ok; o++) ok = in.count(clave(parteYReduce(e.second, i, o)));
    if (!ok) continue;
    pasan++;
    if (!cerradaC(e.second)) continue; out.insert(e); cuenta[tipo[e.first]]++;
  }
  return out;
}
static vector<Match> gama() { vector<Match> a, r; matchings(6, 3, a); for (auto& m : a) if (m.size() == 3 && cruzadas(m)) r.push_back(m); return r; }
static void modoLemaA(bool filtro1, int f0, int f1, int salto) {
  for (int fam = f0; fam <= f1; fam++) {
    map<string, Caso> base;
    for (auto& m2 : gama()) { Match m1{{6, 7}}; Disp C = bloques(fam - 2, {});
      do { Caso k{fam, {}, m1, m2, C}; if (cerradaC(k)) base.emplace(clave(k), k); } while (next_permutation(C.begin(), C.end())); }
    long pr, ps, cu[3] = {0, 0, 0}; auto uno = modos(base, pr, cu, filtro1, ps, salto);
    printf("familia %d base %zu; una pareja por los tres modos: compatibles %ld, buscadas %ld, cerradas %zu (unir %ld, insertar una %ld, insertar dos %ld)\n", fam, base.size(), pr, ps, uno.size(), cu[0], cu[1], cu[2]);
    map<string, int> f; for (auto& e : uno) f["c=" + to_string(e.second.c) + " W_{c-1}=" + str(e.second.m1) + " W_{c-2}=" + str(e.second.m0)]++;
    for (auto& e : f) printf("  %s: %d\n", e.first.c_str(), e.second);
    long c2[3] = {0, 0, 0}; fflush(stdout); auto dos = modos(uno, pr, c2, true, ps);
    if (getenv("DOS")) { // control del filtro: una muestra de dos parejas, buscada sin herencia
      long q; long c3[3] = {0, 0, 0}; map<string, Caso> pocos; size_t i = 0; int d = atoi(getenv("DOS"));
      for (auto& e : uno) if (i++ % d == 0) pocos.insert(e);
      long p2; auto m = modos(pocos, q, c3, false, p2, d); printf("  muestra sin herencia: buscadas %ld cerradas %zu\n", p2, m.size());
    }
    printf("  dos parejas desde esas: compatibles %ld, quedan por herencia %ld, cerradas %zu  %.0fs\n", pr, ps, dos.size(), seg()); fflush(stdout);
  }
}
// Recorrido directo, sin los tres modos: toda C con una pareja y sin genericas.
static void modoLemaADirecto(int fam, int cmax, int parte, int partes) {
  int nuc = fam - 2; auto G = gama(); int idx = 0;
  for (int c = fam; c <= cmax; c++) {
    long n = 0, cer = 0, ven = 0; int L = c - 2;
    for (int S = 0; S < (1 << L); S++) if (__builtin_popcount(S) == nuc) {
      vector<int> l; for (int i = 0; i < L; i++) if (S >> i & 1) l.push_back(i);
      int ext = ((1 << L) - 1) & ~S;
      for (auto& g : G) for (int a = 0; a < L; a++) for (int b = a + 1; b < L; b++) {
        if (ext & ~(1 << a | 1 << b)) continue;
        Match m2; for (auto& p : g) m2.push_back({l[p.first], l[p.second]});
        Match m1{{l[6], fam == 9 ? c - 2 : l[7]}}; Caso k{c, {{a, b}}, m1, m2, {}};
        if (!compatC(k)) continue;
        if (idx++ % partes != parte) continue;
        ven++; Disp C = bloques(L, k.m0); auto w1 = bloques(c - 1, m1), w2 = bloques(c, m2);
        do { n++; if (cerradaMix(prefijos(C), w1, w2)) cer++; } while (next_permutation(C.begin(), C.end()));
      }
    }
    printf("directo familia %d c=%d parte %d/%d ventanas %ld C %ld cerradas %ld %.0fs\n", fam, c, parte, partes, ven, n, cer, seg()); fflush(stdout);
  }
}
// Listas ordenadas en las familias 9 y 10
static void modoOrdenadas() {
  for (int fam = 9; fam <= 10; fam++) {
    int nuc = fam - 2; long n = 0, cer = 0;
    for (int c = fam; c <= fam + 2; c++) { int L = c - 2;
      for (int S = 0; S < (1 << L); S++) if (__builtin_popcount(S) == nuc) {
        vector<int> l; for (int i = 0; i < L; i++) if (S >> i & 1) l.push_back(i);
        int ext = ((1 << L) - 1) & ~S;
        for (auto& g : gama()) for (int a = 0; a < L; a++) for (int b = a + 1; b < L; b++) {
          if (ext & ~(1 << a | 1 << b)) continue;
          Match m2; for (auto& p : g) m2.push_back({l[p.first], l[p.second]});
          Match m1{{l[6], fam == 9 ? c - 2 : l[7]}}; Caso k{c, {{a, b}}, m1, m2, {}};
          if (!compatC(k)) continue;
          for (int s = 0; s < (1 << a); s++) {
            k.C.clear(); for (int i = 0; i < a; i++) if (s >> i & 1) k.C.push_back(1 << i);
            k.C.push_back(1 << a | 1 << b);
            for (int i = 0; i < L; i++) if (i != a && i != b && !(i < a && s >> i & 1)) k.C.push_back(1 << i);
            n++; if (cerradaC(k)) cer++;
          }
        }
      }
    }
    printf("listas ordenadas familia %d: %ld cerradas %ld\n", fam, n, cer);
  }
}
// ---------- modo 7: ejemplos por fuerza bruta literal ----------
static vector<Disp> todasLit(const Disp& D, int m, const Match& M) { // continuaciones en W_m
  vector<Disp> r; Disp E = bloques(m, M); do if (transLit(D, E, m - 1)) r.push_back(E); while (next_permutation(E.begin(), E.end())); return r;
}
static bool cadenaLit(const Disp& C, int c, const Match& m1, const Match& m2, long& nB) {
  auto Bs = todasLit(C, c - 1, m1); nB = Bs.size(); Disp E0 = bloques(c, m2);
  for (auto& B : Bs) { Disp E = E0; do if (transLit(B, E, c - 1)) return true; while (next_permutation(E.begin(), E.end())); }
  return false;
}
static Disp lee(const char* s) { Disp r; bool in = false; int b = 0; for (; *s; s++) { if (*s == '[') { in = true; b = 0; } else if (*s == ']') { r.push_back(b); in = false; } else if (*s >= '0' && *s <= '9') { if (in) b |= 1 << (*s - '0'); else r.push_back(1 << (*s - '0')); } } return r; }
static void modoEjemplos() {
  long n; Match a9{{7, 8}}, a10{{4, 8}, {5, 7}, {6, 9}};
  auto Cs = todasLit(lee("[04]25163"), 8, {{0, 1}, {2, 3}, {5, 6}});
  printf("ejemplo 4.2: continuaciones de D en W_8: %zu\n", Cs.size());
  for (auto& C : Cs) { bool r = cadenaLit(C, 10, a9, a10, n); printf("  C= %s continuaciones en W_9 %ld cadena %d\n", str(C).c_str(), n, r); }
  bool r = cadenaLit(lee("01234"), 7, {{4, 5}}, {{0, 4}, {1, 5}, {2, 6}}, n); printf("ejemplo c=7: B %ld cadena %d\n", n, r);
  r = cadenaLit(lee("0123456"), 9, {{6, 7}}, {{0, 6}, {1, 7}, {2, 8}}, n); printf("7, primero (c=9): B %ld cadena %d\n", n, r);
  r = cadenaLit(lee("[01]54[23]"), 8, {{5, 6}}, {{2, 7}, {3, 5}, {4, 6}}, n); printf("7, segundo (c=8): B %ld cadena %d\n", n, r);
  r = cadenaLit(lee("[01]23"), 6, {{3, 4}}, {{0, 3}, {1, 5}, {2, 4}}, n); printf("7, tercero, L vacia: B %ld cadena %d\n", n, r);
  r = cadenaLit(lee("23[01]"), 6, {{3, 4}}, {{0, 3}, {1, 5}, {2, 4}}, n); printf("7, tercero, C=23[01]: B %ld cadena %d\n", n, r);
}
// Muestra literal de "no hay cadena" y de cadenas halladas, c hasta 10
static void modoMuestra(int c, int cuantos) {
  auto F = familia6(c); vector<Match> z; matchings(c - 2, 3, z); srand(20261223); long cer = 0, ab = 0, dis = 0;
  while (cer < cuantos || ab < cuantos) {
    auto& v = F[rand() % F.size()]; auto& m0 = z[rand() % z.size()];
    if (!compat(m0, c - 2, v.m1, c - 1) || !compat(m0, c - 2, v.m2, c)) continue;
    Disp C = bloques(c - 2, m0); for (size_t i = C.size() - 1; i; i--) swap(C[i], C[rand() % (i + 1)]);
    bool a = abierta(prefijos(C), v.b1, v.b2, 0); if ((a ? ab : cer) >= cuantos) continue;
    long n; (a ? ab : cer)++; if (cadenaLit(C, c, v.m1, v.m2, n) != a) dis++;
  }
  printf("muestra literal c=%d: cerradas %ld abiertas %ld discrepancias %ld %.0fs\n", c, cer, ab, dis, seg()); fflush(stdout);
}
// ---------- modo 8: sistemas de 11 puntos con excepciones ----------
static void modoSistemas(const char* arch) {
  map<string, set<string>> ex; map<string, vector<Match>> cu; char ln[400]; FILE* f = fopen(arch, "r");
  auto pm = [](string s) { Match M; for (size_t i = 0; i < s.size(); i++) if (s[i] == '{') M.push_back({s[i + 1] - '0', s[i + 3] - '0'}); return M; };
  while (fgets(ln, 400, f)) { char a[4][80]; if (sscanf(ln, "EXC %79s %79s %79s %79s", a[0], a[1], a[2], a[3]) != 4) continue;
    string k = string(a[0]) + " " + a[1] + " " + a[2] + " " + a[3], d = strstr(ln, "D= ") + 3; while (d.back() == '\n') d.pop_back();
    ex[k].insert(d); cu[k] = {pm(a[0]), pm(a[1]), pm(a[2]), pm(a[3])}; }
  fclose(f);
  // sistemas de 7 puntos: palabras W_2..W_6 con sus disposiciones alcanzables
  struct S { vector<Match> w; vector<Pre> al; }; vector<S> sis{{{{}, {}}, {prefijos({1})}}};
  for (int c = 2; c <= 6; c++) { vector<S> nu; vector<Match> z; matchings(c, 9, z);
    for (auto& s : sis) for (auto& m : z) { bool ok = true; for (int i = 2; i < c && ok; i++) ok = compat(s.w[i], i, m, c); if (!ok) continue;
      S t; t.w = s.w; t.w.push_back(m); Disp E = bloques(c, m);
      do { Pre Q = prefijos(E); bool al = false; for (auto& P : s.al) { Disp d; int v = 0; for (int k = 1; k <= P.m; k++) if (P.p[k] >= 0) { d.push_back(P.p[k] ^ v); v = P.p[k]; } if (transLit(d, E, c - 1)) { al = true; break; } } if (al) t.al.push_back(Q); } while (next_permutation(E.begin(), E.end()));
      nu.push_back(t); }
    sis.swap(nu); }
  long tot = 0, conEx = 0, conNo = 0, malos = 0, nex = 0;
  for (auto& e : ex) { nex += e.second.size(); auto& q = cu[e.first]; auto w8 = bloques(8, q[1]), w9 = bloques(9, q[2]), w10 = bloques(10, q[3]);
    vector<Pre> Ds; vector<int> cl; Disp D = bloques(7, q[0]);
    do { Pre P = prefijos(D); bool x = ex[e.first].count(str(D)); bool cad = !x && continuaciones(P, w8, [&](const Disp&, const Pre& C) { return abierta(C, w9, w10, 0) == 1; }); Ds.push_back(P); cl.push_back(x ? 2 : cad); } while (next_permutation(D.begin(), D.end()));
    for (auto& s : sis) { bool ok = true; for (int i = 2; i <= 6 && ok; i++) for (int j = 0; j < 4 && ok; j++) ok = compat(s.w[i], i, q[j], 7 + j); if (!ok) continue;
      tot++; bool a = false, b = false, g = false; Disp st;
      map<vector<int>, int> id; for (size_t i = 0; i < Ds.size(); i++) id[vector<int>(Ds[i].p, Ds[i].p + 8)] = cl[i];
      auto bl = bloques(7, q[0]);
      for (auto& P : s.al) { if (a && b && g) break; continuaciones(P, bl, [&](const Disp&, const Pre& Q) { int k = id.at(vector<int>(Q.p, Q.p + 8)); if (k == 2) a = true; else b = true; if (k == 1) g = true; return a && b && g; }); }
      conEx += a; conNo += b; malos += !g; }
  }
  printf("sistemas de 7 puntos %zu; excepciones %ld en %zu cuaternas; sistemas de 11 puntos %ld; alcanzan una excepcion %ld; alcanzan otra D %ld; malos %ld %.0fs\n", sis.size(), nex, ex.size(), tot, conEx, conNo, malos, seg());
}
int main(int n, char** a) {
  init(); string m = n > 1 ? a[1] : ""; auto I = [&](int i, int d) { return n > i ? atoi(a[i]) : d; };
  if (m == "finales") modoFinales();
  else if (m == "literal") modoLiteral(I(2, 6), I(3, 1));
  else if (m == "propI") modoPropI(I(2, 8));
  else if (m == "base") modoBase(I(2, 6), I(3, 1), I(4, 0), I(5, 1));
  else if (m == "tres") modoTres(I(2, 6), I(3, 0), I(4, 1), I(5, 0));
  else if (m == "lemaA") modoLemaA(I(2, 1), I(3, 9), I(4, 10), I(5, 1));
  else if (m == "directo") modoLemaADirecto(I(2, 9), I(3, 11), I(4, 0), I(5, 1));
  else if (m == "ordenadas") modoOrdenadas();
  else if (m == "ejemplos") modoEjemplos();
  else if (m == "muestra") modoMuestra(I(2, 9), I(3, 50));
  else if (m == "sistemas") modoSistemas(a[2]);
  else puts("modos: finales literal propI base tres lemaA directo ordenadas ejemplos muestra sistemas");
}
