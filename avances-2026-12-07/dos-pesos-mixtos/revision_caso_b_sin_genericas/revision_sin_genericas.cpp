// revision_sin_genericas.cpp
//
// Revisión independiente de «La familia sin genéricas del caso B».
// 24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente,
// a pedido de Alan Daitch. Ningún humano revisó este texto.
//
// Programa propio. Sale de las definiciones de las notas publicadas:
// Diez puntos por capas §1; Tres pasos con dos parejas §1; el puente §§3 y 4;
// el caso cruzado §§1 y 2; el caso A §1; el caso B §1; la nota revisada §1.
// No usa el programa del autor ni su registro.
//
// Compilar: c++ -O2 -std=c++17 -o rev revision_sin_genericas.cpp
// Uso:      ./rev 1 2 3 4 5 6     (partes, en cualquier orden)
//           ./rev 6 A B ...       (parte 6 con los pares de muestra elegidos)
//
// Partes:
//  1. Autopruebas: Gale, transición, Lema de las letras vecinas, programa dinámico.
//  2. Base del Lema de la forma: c=8 y c=10, todo par, toda C. Recíproca con c<=10.
//  3. c=12: los 90 pares con lista y una muestra de pares sin lista.
//  4. Recorrido completo con c=10 y fuerza bruta de los enumeradores.
//  5. Ejemplos de los intentos fallidos.
//  6. Recorrido con c=12 en una muestra de pares, con fuerza bruta parcial.

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
#include <numeric>
#include <unordered_map>
#include <unordered_set>
#include <set>
#include <map>
#include <random>
#include <functional>
#include <sys/resource.h>

typedef uint32_t M;
static inline int pc(M x) { return __builtin_popcount(x); }
static double cpu() {
  struct rusage r; getrusage(RUSAGE_SELF, &r);
  return r.ru_utime.tv_sec + 1e-6 * r.ru_utime.tv_usec + r.ru_stime.tv_sec + 1e-6 * r.ru_stime.tv_usec;
}
static long long FALLAS = 0;   // toda falla de verificación suma acá
#define CHEQUEO(cond, ...) do { if (!(cond)) { FALLAS++; printf("FALLA: "); printf(__VA_ARGS__); printf("\n"); } } while (0)

// ---------------------------------------------------------------- Gale y servir
// N_X(t): cantidad de letras de X mayores o iguales que t.
static int Nlit(M X, int t) { int n = 0; for (int a = t; a < 32; a++) if (X >> a & 1u) n++; return n; }
// Literal: X ⪯ Y si N_X(t) <= N_Y(t) para todo umbral t.
static bool galeLit(M X, M Y) { for (int t = 0; t < 32; t++) if (Nlit(X, t) > Nlit(Y, t)) return false; return true; }
// Rápido: la misma cuenta, con desplazamientos. La parte 1 la compara con la literal.
static inline bool gale(M X, M Y) { while (X) { if (pc(X) > pc(Y)) return false; X >>= 1; Y >>= 1; } return true; }
// Q sirve a P con letra nueva h: (i) |Q|=|P| y P⪯Q; (ii) |Q|=|P|+1 y Q⪯P∪{h}.
static bool sirveLit(M Q, M P, int h) {
  if (pc(Q) == pc(P) && galeLit(P, Q)) return true;
  if (pc(Q) == pc(P) + 1 && galeLit(Q, P | (1u << h))) return true;
  return false;
}
static inline bool sirve(M Q, M P, int h) {
  int a = pc(Q), b = pc(P);
  if (a == b) return gale(P, Q);
  if (a == b + 1) return gale(Q, P | (1u << h));
  return false;
}

// ---------------------------------------------------------------- disposiciones
struct Disp { int nb = 0; M b[16]; M letras() const { M s = 0; for (int i = 0; i < nb; i++) s |= b[i]; return s; } };
static void prefijos(const Disp& D, M* pre) { pre[0] = 0; for (int i = 0; i < D.nb; i++) pre[i + 1] = pre[i] | D.b[i]; }
// Transición literal D -> E: cada prefijo de D, vacío y total incluidos, tiene un servidor en E.
// La letra nueva es la única letra de E fuera de D. Debe ser la mayor.
static bool trans(const Disp& D, const Disp& E, bool pura = false) {
  M LD = D.letras(), LE = E.letras(), d = LE & ~LD;
  if ((LD & ~LE) || pc(d) != 1) return false;
  int h = __builtin_ctz(d);
  if (LE >> (h + 1)) return false;
  M pd[17], pe[17]; prefijos(D, pd); prefijos(E, pe);
  for (int i = 0; i <= D.nb; i++) {
    bool ok = false;
    for (int j = 0; j <= E.nb && !ok; j++) ok = pura ? sirveLit(pe[j], pd[i], h) : sirve(pe[j], pd[i], h);
    if (!ok) return false;
  }
  return true;
}
static std::string str(const Disp& D) {
  std::string s;
  for (int i = 0; i < D.nb; i++) {
    if (i) s += ' ';
    M b = D.b[i];
    if (pc(b) == 1) s += std::to_string(__builtin_ctz(b));
    else s += "[" + std::to_string(__builtin_ctz(b)) + " " + std::to_string(31 - __builtin_clz(b)) + "]";
  }
  return s;
}
static Disp parse(const char* s0) {
  Disp D; std::string s(s0); size_t i = 0;
  while (i < s.size()) {
    if (s[i] == ' ') { i++; continue; }
    if (s[i] == '[') { i++; int a = 0, b = 0; while (s[i] == ' ') i++;
      while (isdigit(s[i])) a = 10 * a + (s[i++] - '0'); while (s[i] == ' ') i++;
      while (isdigit(s[i])) b = 10 * b + (s[i++] - '0'); while (s[i] != ']') i++; i++;
      D.b[D.nb++] = (1u << a) | (1u << b); }
    else { int a = 0; while (i < s.size() && isdigit(s[i])) a = 10 * a + (s[i++] - '0'); D.b[D.nb++] = 1u << a; }
  }
  return D;
}
// Código de una disposición dentro de una palabra fija: la menor letra de cada bloque.
static uint64_t codigo(const Disp& D) { uint64_t x = 0; for (int i = 0; i < D.nb; i++) x |= (uint64_t)(__builtin_ctz(D.b[i]) + 1) << (4 * i); return x; }
static Disp reves(const Disp& D) { Disp E; E.nb = D.nb; for (int i = 0; i < D.nb; i++) E.b[i] = D.b[D.nb - 1 - i]; return E; }

// ---------------------------------------------------------------- palabras
typedef std::vector<std::pair<int, int>> Parejas;
struct Word { int k; Parejas pr; };   // letras 0..k-1; la pareja {a,b} da la terna {a,b,k}
static std::vector<M> bloques(const Word& w) {
  std::vector<int> part(w.k, -1);
  for (auto& p : w.pr) { part[p.first] = p.second; part[p.second] = p.first; }
  std::vector<M> bl;
  for (int a = 0; a < w.k; a++) { if (part[a] < 0) bl.push_back(1u << a); else if (part[a] > a) bl.push_back((1u << a) | (1u << part[a])); }
  return bl;
}
// Compatibles: dos ternas distintas comparten a lo sumo un punto.
static bool compatibles(const std::vector<const Word*>& ws) {
  std::vector<M> tr;
  for (auto w : ws) for (auto& p : w->pr) tr.push_back((1u << p.first) | (1u << p.second) | (1u << w->k));
  for (size_t i = 0; i < tr.size(); i++) for (size_t j = i + 1; j < tr.size(); j++) if (pc(tr[i] & tr[j]) >= 2) return false;
  return true;
}
static void emparejamientos(int k, std::vector<Parejas>& out, int exactas = -1) {
  Parejas cur; std::vector<char> usado(k, 0);
  std::function<void(int)> rec = [&](int a) {
    while (a < k && usado[a]) a++;
    if (a == k) { if (exactas < 0 || (int)cur.size() == exactas) out.push_back(cur); return; }
    usado[a] = 1; rec(a + 1);
    for (int b = a + 1; b < k; b++) if (!usado[b]) { usado[b] = 1; cur.push_back({a, b}); rec(a + 1); cur.pop_back(); usado[b] = 0; }
    usado[a] = 0;
  };
  rec(0);
}
static const std::vector<Parejas>& todosEmp(int k) {
  static std::map<int, std::vector<Parejas>> cache;
  auto it = cache.find(k); if (it != cache.end()) return it->second;
  std::vector<Parejas> v; emparejamientos(k, v); return cache[k] = v;
}
static void disposiciones(const std::vector<M>& bl, std::vector<Disp>& out) {
  std::vector<int> idx(bl.size()); std::iota(idx.begin(), idx.end(), 0);
  do { Disp d; d.nb = bl.size(); for (size_t i = 0; i < bl.size(); i++) d.b[i] = bl[idx[i]]; out.push_back(d); }
  while (std::next_permutation(idx.begin(), idx.end()));
}
// ¿Es D una disposición de la palabra w? Mismos bloques.
static bool esDe(const Disp& D, const Word& w) {
  auto bl = bloques(w); if ((int)bl.size() != D.nb) return false;
  std::vector<M> a(D.b, D.b + D.nb); std::sort(a.begin(), a.end()); std::sort(bl.begin(), bl.end()); return a == bl;
}
static std::string strW(const Word& w) {
  std::string s; Parejas q = w.pr;
  for (auto& p : q) if (p.first > p.second) std::swap(p.first, p.second);
  std::sort(q.begin(), q.end());
  for (auto& p : q) s += "{" + std::to_string(p.first) + "," + std::to_string(p.second) + "}";
  return s.empty() ? std::string("sin parejas") : s;
}
static uint64_t claveW(const Word& w) {  // compañera de cada letra
  std::vector<int> part(w.k, 15); for (auto& p : w.pr) { part[p.first] = p.second; part[p.second] = p.first; }
  uint64_t x = 0; for (int a = 0; a < w.k; a++) x |= (uint64_t)part[a] << (4 * a); return x;
}
static Word wordDeDisp(const Disp& D, int k) { Word w{k, {}}; for (int i = 0; i < D.nb; i++) if (pc(D.b[i]) == 2) w.pr.push_back({__builtin_ctz(D.b[i]), 31 - __builtin_clz(D.b[i])}); return w; }

// ---------------------------------------------------------------- pares de la familia
struct ParF { int c; Word W0; int p, w, x, y; };
static Word W1de(const ParF& P) { return Word{P.c - 1, {{P.p, P.c - 2}}}; }
static Word W2de(const ParF& P) { return Word{P.c, {{P.x, P.c - 2}, {P.y, P.c - 1}, {P.p, P.w}}}; }
static std::string strP(const ParF& P) {
  char b[128]; snprintf(b, sizeof b, "W%d=%s q=(%d,%d,%d,%d)", P.c - 2, strW(P.W0).c_str(), P.p, P.w, P.x, P.y); return b;
}
// Familia sin genéricas: c par, W_{c-2} con (c-4)/2 parejas, ventana de la familia 6, palabras compatibles.
static std::vector<M> ternas(const Word& w) { std::vector<M> t; for (auto& p : w.pr) t.push_back((1u << p.first) | (1u << p.second) | (1u << w.k)); return t; }
static const std::vector<ParF>& paresFamilia(int c) {
  static std::map<int, std::vector<ParF>> cache;
  auto it = cache.find(c); if (it != cache.end()) return it->second;
  std::vector<ParF> res; std::vector<Parejas> ms; emparejamientos(c - 2, ms, (c - 4) / 2);
  for (auto& m : ms) {
    Word W0{c - 2, m}; auto t0 = ternas(W0);
    for (int p = 0; p <= c - 3; p++) for (int w = 0; w <= c - 3; w++) for (int x = 0; x <= c - 3; x++) for (int y = 0; y <= c - 3; y++) {
      if (p == w || p == x || p == y || w == x || w == y || x == y) continue;
      if (!(p > x && p > y)) continue;
      ParF P{c, W0, p, w, x, y}; Word W1 = W1de(P), W2 = W2de(P);
      std::vector<M> t = t0; for (M a : ternas(W1)) t.push_back(a); for (M a : ternas(W2)) t.push_back(a);
      bool ok = true;
      for (size_t i = 0; i < t.size() && ok; i++) for (size_t j = i + 1; j < t.size(); j++) if (pc(t[i] & t[j]) >= 2) { ok = false; break; }
      if (ok) res.push_back(P);
    }
  }
  return cache[c] = res;
}
static bool ventanaAlta(const ParF& P) {
  int c = P.c; if (P.p != c - 3) return false;
  M s = (1u << P.x) | (1u << P.w) | (1u << P.y);
  return s == ((1u << (c - 6)) | (1u << (c - 5)) | (1u << (c - 4)));
}
static bool wyPareja(const ParF& P) { for (auto& pr : P.W0.pr) if ((pr.first == P.w && pr.second == P.y) || (pr.first == P.y && pr.second == P.w)) return true; return false; }
// Lista predicha: [w y] x P1..Pk p y [w y] x P1..P(k-1) p Pk, para todo orden, y al revés.
static std::vector<Disp> listaPredicha(const ParF& P) {
  std::vector<Disp> L; if (!ventanaAlta(P) || !wyPareja(P)) return L;
  M win = (1u << P.p) | (1u << P.w) | (1u << P.x) | (1u << P.y);
  std::vector<M> fuera; for (auto& pr : P.W0.pr) { M b = (1u << pr.first) | (1u << pr.second); if (!(b & win)) fuera.push_back(b); }
  int k = fuera.size(); std::vector<int> idx(k); std::iota(idx.begin(), idx.end(), 0);
  M wy = (1u << P.w) | (1u << P.y), bx = 1u << P.x, bp = 1u << P.p;
  std::set<std::vector<M>> vistos;
  do {
    std::vector<M> a = {wy, bx}; for (int i = 0; i < k; i++) a.push_back(fuera[idx[i]]); a.push_back(bp);
    std::vector<M> b = {wy, bx}; for (int i = 0; i < k - 1; i++) b.push_back(fuera[idx[i]]); b.push_back(bp); b.push_back(fuera[idx[k - 1]]);
    for (auto v : {a, b}) { vistos.insert(v); std::reverse(v.begin(), v.end()); vistos.insert(v); }
  } while (std::next_permutation(idx.begin(), idx.end()));
  for (auto& v : vistos) { Disp d; d.nb = v.size(); for (size_t i = 0; i < v.size(); i++) d.b[i] = v[i]; L.push_back(d); }
  return L;
}

// ---------------------------------------------------------------- motor de cadenas C -> B -> E
// Recorre B en profundidad. Poda por la transición C -> B, prefijo a prefijo.
// Lleva además un programa dinámico sobre los subconjuntos de bloques de E:
// f(S) dice si algún camino de prefijos de E llega a S sirviendo a todo prefijo de B de tamaño < |S|.
// Con B completa, hay E con B -> E si y solo si f(todo).
struct Clave { uint64_t w[9]; bool operator==(const Clave& o) const { for (int i = 0; i < 9; i++) if (w[i] != o.w[i]) return false; return true; } };
struct HashClave { size_t operator()(const Clave& k) const { uint64_t h = 1469598103934665603ull; for (int i = 0; i < 9; i++) { h ^= k.w[i]; h *= 1099511628211ull; h ^= h >> 29; } return h; } };
struct Motor {
  std::unordered_set<Clave, HashClave> fallidos; long long memoHits = 0;
  int c = 0, n = 0, g = 0, nE = 0, NS = 0, full = 0;
  std::vector<M> bB, bE, eL; std::vector<std::vector<int>> eBy;
  std::vector<uint8_t> GI, GII, fila_ok;
  uint8_t f[1 << 10];
  M cpre[20]; bool chas[20]; M bpre[20]; bool bhas[20];
  int ordB[20], nOrd = 0, rank[20]; long long nodos = 0;
  void init(int c_, const Word& W1, const Word& W2) {
    c = c_; n = c - 2; g = c - 1; bB = bloques(W1); bE = bloques(W2); nE = bE.size(); NS = 1 << nE; full = NS - 1;
    eL.assign(NS, 0); eBy.assign(c + 2, {});
    for (int S = 0; S < NS; S++) { M s = 0; for (int i = 0; i < nE; i++) if (S >> i & 1) s |= bE[i]; eL[S] = s; eBy[pc(s)].push_back(S); }
    GI.assign((size_t)(1u << (c - 1)) * NS, 0); GII.assign((size_t)(1u << (c - 1)) * NS, 0); fila_ok.assign(1u << (c - 1), 0);
  }
  inline void fila(M P) {
    if (fila_ok[P]) return; fila_ok[P] = 1;
    for (int S = 0; S < NS; S++) { GI[(size_t)P * NS + S] = gale(P, eL[S]); GII[(size_t)P * NS + S] = gale(eL[S], P | (1u << g)); }
  }
  inline bool cond(int S0, int S, int i, int k) {  // paso S0 -> S = S0 + bloque i, con |S| = k
    if (pc(bE[i]) == 1) {
      if (bhas[k - 1]) { M P = bpre[k - 1]; fila(P); if (!(GI[(size_t)P * NS + S0] || GII[(size_t)P * NS + S])) return false; }
    } else {
      if (k >= 2 && bhas[k - 2]) { M P = bpre[k - 2]; fila(P); if (!GI[(size_t)P * NS + S0]) return false; }
      if (bhas[k - 1]) { M P2 = bpre[k - 1]; fila(P2); if (!GII[(size_t)P2 * NS + S]) return false; }
    }
    return true;
  }
  void calc(int k) {
    for (int S : eBy[k]) {
      uint8_t v = 0;
      for (int i = 0; i < nE && !v; i++) if (S >> i & 1) { int S0 = S & ~(1 << i); if (f[S0] && cond(S0, S, i, k)) v = 1; }
      f[S] = v;
    }
  }
  bool dfs(int usado, M VB, int t) {
    nodos++;
    if (t == c - 1) return f[full];
    for (int r = 0; r < (int)bB.size(); r++) {
      int i = rank[r]; if (usado >> i & 1) continue;
      M b = bB[i], VB2 = VB | b; int t2 = t + pc(b);
      if (pc(b) == 1) { if (chas[t]) { M P = cpre[t]; if (!(gale(P, VB) || gale(VB2, P | (1u << n)))) continue; } }
      else { if (chas[t] && !gale(cpre[t], VB)) continue; if (chas[t + 1] && !gale(VB2, cpre[t + 1] | (1u << n))) continue; }
      bpre[t2] = VB2; bhas[t2] = true; if (pc(b) == 2) bhas[t + 1] = false;
      for (int k = t + 2; k <= t2 + 1 && k <= c; k++) calc(k);
      // Frontera: f en los tamaños t2 y t2+1. El futuro depende solo de ella y de los bloques usados.
      Clave k; k.w[0] = (uint64_t)(usado | (1 << i)); for (int z = 1; z < 9; z++) k.w[z] = 0; bool alguna = false;
      for (int S : eBy[t2]) if (f[S]) { alguna = true; k.w[1 + (S >> 6)] |= 1ull << (S & 63); }
      if (t2 + 1 <= c) for (int S : eBy[t2 + 1]) if (f[S]) { alguna = true; k.w[1 + (S >> 6)] |= 1ull << (S & 63); }
      if (!alguna) continue;
      if (fallidos.count(k)) { memoHits++; continue; }
      ordB[nOrd++] = i;
      if (dfs(usado | (1 << i), VB2, t2)) return true;
      nOrd--;
      fallidos.insert(k);
    }
    return false;
  }
  // Decide C. Si halla cadena, da B y E.
  bool abierta(const Disp& C, Disp* B, Disp* E) {
    for (int s = 0; s < 20; s++) { chas[s] = false; bhas[s] = false; }
    M pre[17]; prefijos(C, pre);
    for (int i = 0; i <= C.nb; i++) { cpre[pc(pre[i])] = pre[i]; chas[pc(pre[i])] = true; }
    int pos[32]; for (int a = 0; a < 32; a++) pos[a] = 99;
    for (int i = 0; i < C.nb; i++) for (int a = 0; a < 32; a++) if (C.b[i] >> a & 1u) pos[a] = i;
    std::vector<std::pair<int, int>> rk;
    for (int i = 0; i < (int)bB.size(); i++) { int best = 99; for (int a = 0; a < 32; a++) if (bB[i] >> a & 1u) best = std::min(best, pos[a]); rk.push_back({best, i}); }
    std::sort(rk.begin(), rk.end()); for (size_t r = 0; r < rk.size(); r++) rank[r] = rk[r].second;
    bpre[0] = 0; bhas[0] = true; f[0] = 1; calc(1);
    nOrd = 0; fallidos.clear();
    bool r = dfs(0, 0, 0);
    if (r && B) {
      B->nb = nOrd; for (int i = 0; i < nOrd; i++) B->b[i] = bB[ordB[i]];
      std::vector<M> seq; int S = full;
      while (S) {
        int k = pc(eL[S]); bool hallado = false;
        for (int i = 0; i < nE && !hallado; i++) if (S >> i & 1) { int S0 = S & ~(1 << i); if (f[S0] && cond(S0, S, i, k)) { seq.push_back(bE[i]); S = S0; hallado = true; } }
        if (!hallado) { FALLAS++; printf("FALLA: reconstruccion de E\n"); break; }
      }
      std::reverse(seq.begin(), seq.end()); E->nb = seq.size(); for (size_t i = 0; i < seq.size(); i++) E->b[i] = seq[i];
    }
    return r;
  }
};

// Programa dinámico de un paso: ¿tiene B una continuación en la palabra de bloques bE? (letra nueva g)
struct ContDP {
  std::vector<M> bE, eL; std::vector<int> ord; int nE = 0, NS = 0, g = 0; std::vector<uint8_t> f;
  void init(const std::vector<M>& bE_, int g_) {
    bE = bE_; g = g_; nE = bE.size(); NS = 1 << nE; eL.assign(NS, 0); f.assign(NS, 0);
    for (int S = 0; S < NS; S++) for (int i = 0; i < nE; i++) if (S >> i & 1) eL[S] |= bE[i];
    ord.resize(NS); std::iota(ord.begin(), ord.end(), 0);
    std::stable_sort(ord.begin(), ord.end(), [&](int a, int b) { return pc(eL[a]) < pc(eL[b]); });
  }
  bool tiene(const Disp& B) {
    M pre[17]; prefijos(B, pre); M bpre[20]; bool bhas[20] = {false};
    for (int i = 0; i <= B.nb; i++) { bpre[pc(pre[i])] = pre[i]; bhas[pc(pre[i])] = true; }
    f[0] = 1;
    for (int S : ord) {
      if (S == 0) continue; int k = pc(eL[S]); uint8_t v = 0;
      for (int i = 0; i < nE && !v; i++) if (S >> i & 1) {
        int S0 = S & ~(1 << i); if (!f[S0]) continue; bool ok = true;
        if (pc(bE[i]) == 1) { if (bhas[k - 1]) { M P = bpre[k - 1]; ok = gale(P, eL[S0]) || gale(eL[S], P | (1u << g)); } }
        else { if (k >= 2 && bhas[k - 2] && !gale(bpre[k - 2], eL[S0])) ok = false; if (ok && bhas[k - 1] && !gale(eL[S], bpre[k - 1] | (1u << g))) ok = false; }
        if (ok) v = 1;
      }
      f[S] = v;
    }
    return f[NS - 1];
  }
};
static bool tieneCont(const Disp& B, const std::vector<M>& bE, int g) { ContDP d; d.init(bE, g); return d.tiene(B); }

// ---------------------------------------------------------------- utilidades de bitsets
static inline bool vacio(const uint64_t* a, int nw) { for (int i = 0; i < nw; i++) if (a[i]) return false; return true; }
static inline bool cruza(const uint64_t* a, const uint64_t* b, int nw) { for (int i = 0; i < nw; i++) if (a[i] & b[i]) return true; return false; }
static inline bool fueraDe(const uint64_t* a, const uint64_t* L, int nw) { for (int i = 0; i < nw; i++) if (a[i] & ~L[i]) return true; return false; }
static inline int primero(const uint64_t* a, int nw) { for (int i = 0; i < nw; i++) if (a[i]) return 64 * i + __builtin_ctzll(a[i]); return -1; }
static inline int primeroFuera(const uint64_t* a, const uint64_t* L, int nw) { for (int i = 0; i < nw; i++) if (a[i] & ~L[i]) return 64 * i + __builtin_ctzll(a[i] & ~L[i]); return -1; }
static inline int cuenta(const uint64_t* a, int nw) { int s = 0; for (int i = 0; i < nw; i++) s += __builtin_popcountll(a[i]); return s; }

// Condición de la transición O -> X, con O fija y X en construcción, al pasar de |X|=t a |X|=t2.
struct PrefPorTam { M p[20]; bool h[20]; void de(const Disp& D) { for (int s = 0; s < 20; s++) h[s] = false; M pre[17]; prefijos(D, pre); for (int i = 0; i <= D.nb; i++) { p[pc(pre[i])] = pre[i]; h[pc(pre[i])] = true; } } };
static inline bool pasoOK(const PrefPorTam& O, M VX, M VX2, int t, int t2, int hnueva) {
  if (t2 == t + 1) { if (O.h[t]) { M P = O.p[t]; if (!(gale(P, VX) || gale(VX2, P | (1u << hnueva)))) return false; } }
  else { if (O.h[t] && !gale(O.p[t], VX)) return false; if (O.h[t + 1] && !gale(VX2, O.p[t + 1] | (1u << hnueva))) return false; }
  return true;
}

// ---------------------------------------------------------------- recorrido de un par con lista
struct Cuat { Word V; std::vector<Disp> exc; std::vector<std::vector<uint64_t>> excCont; };
struct Atas { Word U; int iV; std::vector<Disp> at; };
struct Recorrido {
  ParF P; int c = 0; Word W0, W1, W2;
  std::vector<Disp> allC; std::unordered_map<uint64_t, int> idxC; int NC = 0, NW = 0;
  std::vector<uint64_t> lista, SB;   // SB: fila por prefijo P ⊆ {0..c-4}, NW palabras
  std::vector<Cuat> cuats; std::vector<Atas> atass;
  // cifras
  long long nV = 0, predRev = 0, excep = 0, cuatExc = 0, cuatExcU = 0, cuatExcUconD = 0, Drev = 0, atasc = 0, cuatAt = 0, cuatAtT = 0, cuatAtTconD = 0, D2rev = 0, at5 = 0;
  long long verDC = 0, verTestPred = 0, verTestDp = 0, verSal = 0, inconsist = 0, salSimple = 0, sinSalSimple = 0, c5pareja = 0, verAtasc = 0;
  long long nodosTest = 0;
  // registros opcionales para la fuerza bruta
  bool registrar = false; std::vector<uint64_t> regCodigos;
  std::set<std::pair<uint64_t, uint64_t>> excSet;   // (palabra V, código de D)
  std::set<std::pair<uint64_t, uint64_t>> atSet;    // (palabra U ^ palabra V, código de D')
  std::map<std::pair<uint64_t, uint64_t>, int> atPorUV;
  std::vector<std::pair<Disp, int>> salidasSinSimple; // ejemplos
  uint64_t* sb(M P) { return &SB[(size_t)P * NW]; }
  void clonarBase(const Recorrido& o) { P = o.P; c = o.c; W0 = o.W0; W1 = o.W1; W2 = o.W2; allC = o.allC; idxC = o.idxC; NC = o.NC; NW = o.NW; lista = o.lista; SB = o.SB; }

  void init(const ParF& P_) {
    P = P_; c = P.c; W0 = P.W0; W1 = W1de(P); W2 = W2de(P);
    disposiciones(bloques(W0), allC); NC = allC.size(); NW = (NC + 63) / 64;
    for (int j = 0; j < NC; j++) idxC[codigo(allC[j])] = j;
    lista.assign(NW, 0);
    for (auto& L : listaPredicha(P)) { int j = idxC.at(codigo(L)); lista[j / 64] |= 1ull << (j % 64); }
    int nl = c - 3; SB.assign((size_t)(1u << nl) * NW, 0);
    for (int j = 0; j < NC; j++) {
      M pre[17]; prefijos(allC[j], pre);
      for (M Pm = 0; Pm < (1u << nl); Pm++) {
        bool ok = false; for (int i = 0; i <= allC[j].nb && !ok; i++) ok = sirve(pre[i], Pm, c - 3);
        if (ok) sb(Pm)[j / 64] |= 1ull << (j % 64);
      }
    }
  }
  // ---- nivel 1: W_{c-3}
  uint64_t acc1[20][12]; Disp Dcur; std::vector<M> blV;
  std::vector<Disp>* excOut; std::vector<std::vector<uint64_t>>* contOut;
  void dfs1(int usado, M VD, int prof) {
    if (usado == (1 << blV.size()) - 1) {
      predRev++; uint64_t* a = acc1[prof];
      if (registrar) regCodigos.push_back(codigo(Dcur));
      int j = primeroFuera(a, lista.data(), NW);
      if (j >= 0) { verTestPred++; CHEQUEO(trans(Dcur, allC[j]), "testigo de predecesor %s", str(Dcur).c_str()); }
      else {
        excep++; excOut->push_back(Dcur); contOut->push_back(std::vector<uint64_t>(a, a + NW));
        for (int jj = 0; jj < NC; jj++) if (a[jj / 64] >> (jj % 64) & 1) { verDC++; CHEQUEO(trans(Dcur, allC[jj]), "D->C de excepcion"); }
      }
      return;
    }
    for (int i = 0; i < (int)blV.size(); i++) if (!(usado >> i & 1)) {
      M VD2 = VD | blV[i]; uint64_t* a = acc1[prof + 1]; const uint64_t* s = sb(VD2);
      for (int w = 0; w < NW; w++) a[w] = acc1[prof][w] & s[w];
      if (!cruza(a, lista.data(), NW)) continue;
      Dcur.b[prof] = blV[i]; Dcur.nb = prof + 1;
      dfs1(usado | (1 << i), VD2, prof + 1);
    }
  }
  void nivel1(bool conCuats = true) {
    std::vector<Parejas> ms; emparejamientos(c - 3, ms);
    for (auto& m : ms) {
      Word V{c - 3, m}; if (!compatibles({&V, &W0, &W1, &W2})) continue; nV++;
      blV = bloques(V); std::vector<Disp> ex; std::vector<std::vector<uint64_t>> co; excOut = &ex; contOut = &co;
      for (int w = 0; w < NW; w++) acc1[0][w] = sb(0)[w];
      Dcur.nb = 0; dfs1(0, 0, 0);
      if (!ex.empty()) {
        cuatExc++;
        for (auto& d : ex) excSet.insert({claveW(V), codigo(d)});
        if (conCuats) cuats.push_back(Cuat{V, ex, co});
      }
    }
  }
  // ---- testigo: D~ de V con D' -> D~ y alguna continuación de D~ fuera de la lista
  std::vector<M> tBl; PrefPorTam tO; uint64_t accT[20][12]; Disp tCur; int tJ;
  bool dfsT(int usado, M VD, int t, int prof) {
    nodosTest++;
    if (usado == (1 << tBl.size()) - 1) { tJ = primeroFuera(accT[prof], lista.data(), NW); return tJ >= 0; }
    for (int r = 0; r < (int)tBl.size(); r++) if (!(usado >> r & 1)) {
      M VD2 = VD | tBl[r]; int t2 = t + pc(tBl[r]);
      if (!pasoOK(tO, VD, VD2, t, t2, c - 4)) continue;
      uint64_t* a = accT[prof + 1]; const uint64_t* s = sb(VD2);
      for (int w = 0; w < NW; w++) a[w] = accT[prof][w] & s[w];
      if (!fueraDe(a, lista.data(), NW)) continue;
      tCur.b[prof] = tBl[r]; tCur.nb = prof + 1;
      if (dfsT(usado | (1 << r), VD2, t2, prof + 1)) return true;
    }
    return false;
  }
  bool testigo(const Disp& Dp, const Word& V, Disp* Dt, int* jC) {
    tO.de(Dp);
    int pos[32]; for (int a = 0; a < 32; a++) pos[a] = 50;
    for (int i = 0; i < Dp.nb; i++) for (int a = 0; a < 32; a++) if (Dp.b[i] >> a & 1u) pos[a] = i;
    auto bl = bloques(V); std::vector<std::pair<int, int>> rk;
    for (int i = 0; i < (int)bl.size(); i++) { int best = 50; for (int a = 0; a < 32; a++) if (bl[i] >> a & 1u) best = std::min(best, pos[a]); rk.push_back({best, i}); }
    std::sort(rk.begin(), rk.end()); tBl.clear(); for (auto& x : rk) tBl.push_back(bl[x.second]);
    for (int w = 0; w < NW; w++) accT[0][w] = sb(0)[w];
    tCur.nb = 0; bool r = dfsT(0, 0, 0, 0);
    if (r) { if (Dt) *Dt = tCur; if (jC) *jC = tJ; }
    return r;
  }
  // ---- nivel 2: W_{c-4}
  std::vector<M> blU; int nwE = 0; std::vector<uint64_t> SE; uint64_t accE[20][64]; Disp D1cur;
  const Word* Vact; std::vector<Disp>* atOut; std::vector<std::vector<uint64_t>>* atSuc; long long drevEsteU = 0;
  void dfs2(int usado, M VD, int prof) {
    if (usado == (1 << blU.size()) - 1) {
      Drev++; drevEsteU++; if (registrar) regCodigos.push_back(codigo(D1cur));
      Disp Dt; int j;
      if (testigo(D1cur, *Vact, &Dt, &j)) {
        verTestDp++;
        CHEQUEO(trans(D1cur, Dt) && trans(Dt, allC[j]) && !(lista[j / 64] >> (j % 64) & 1), "testigo D'->D~->C~");
      } else { atOut->push_back(D1cur); atSuc->push_back(std::vector<uint64_t>(accE[prof], accE[prof] + nwE)); }
      return;
    }
    for (int i = 0; i < (int)blU.size(); i++) if (!(usado >> i & 1)) {
      M VD2 = VD | blU[i]; uint64_t* a = accE[prof + 1]; const uint64_t* s = &SE[(size_t)VD2 * nwE];
      bool algo = false; for (int w = 0; w < nwE; w++) { a[w] = accE[prof][w] & s[w]; if (a[w]) algo = true; }
      if (!algo) continue;
      D1cur.b[prof] = blU[i]; D1cur.nb = prof + 1;
      dfs2(usado | (1 << i), VD2, prof + 1);
    }
  }
  void nivel2(int iV, bool conAtas = true, const Word* soloU = nullptr) {
    Cuat& Q = cuats[iV]; int r = Q.exc.size(); nwE = (r + 63) / 64; int nl = c - 4;
    if (nwE > 64) { printf("demasiadas excepciones\n"); exit(1); }
    SE.assign((size_t)(1u << nl) * nwE, 0);
    for (int e = 0; e < r; e++) { M pre[17]; prefijos(Q.exc[e], pre);
      for (M Pm = 0; Pm < (1u << nl); Pm++) { bool ok = false; for (int i = 0; i <= Q.exc[e].nb && !ok; i++) ok = sirve(pre[i], Pm, c - 4); if (ok) SE[(size_t)Pm * nwE + e / 64] |= 1ull << (e % 64); } }
    std::vector<Parejas> ms; emparejamientos(c - 4, ms);
    for (auto& m : ms) {
      Word U{c - 4, m}; if (soloU && claveW(U) != claveW(*soloU)) continue;
      if (!compatibles({&U, &Q.V, &W0, &W1, &W2})) continue; cuatExcU++;
      blU = bloques(U); Vact = &Q.V; std::vector<Disp> at; std::vector<std::vector<uint64_t>> suc; atOut = &at; atSuc = &suc; drevEsteU = 0;
      for (int w = 0; w < nwE; w++) accE[0][w] = SE[0 * nwE + w];
      D1cur.nb = 0; dfs2(0, 0, 0);
      if (drevEsteU) cuatExcUconD++;
      if (!at.empty()) {
        cuatAt++; atasc += at.size();
        for (size_t a = 0; a < at.size(); a++) {
          atSet.insert({claveW(U) * 1000003ull ^ claveW(Q.V), codigo(at[a])});
          // la cadena D' -> D -> C existe: se verifica
          int e = primero(suc[a].data(), nwE); int j = primero(Q.excCont[e].data(), NW);
          verAtasc++; CHEQUEO(trans(at[a], Q.exc[e]) && trans(Q.exc[e], allC[j]), "cadena de atascada");
        }
        atPorUV[{claveW(U), claveW(Q.V)}] = at.size();
        if (conAtas) atass.push_back(Atas{U, iV, at});
      }
    }
  }
  // ---- nivel 3: W_{c-5}
  std::unordered_map<uint64_t, int8_t> memo; const Word* Uact; std::vector<M> blT; int nwA = 0; std::vector<uint64_t> SA; uint64_t accA[20][64]; Disp D2cur;
  const std::vector<Disp>* atAct; long long d2EsteT = 0;
  bool testigoMemo(const Disp& Dt1) {
    uint64_t k = codigo(Dt1); auto it = memo.find(k); if (it != memo.end()) return it->second;
    bool r = testigo(Dt1, *Vact, nullptr, nullptr); memo[k] = r; return r;
  }
  std::vector<M> sBl; PrefPorTam sO; Disp sCur;
  bool dfsS(int usado, M VD, int t, int prof) {
    if (usado == (1 << sBl.size()) - 1) return testigoMemo(sCur);
    for (int r = 0; r < (int)sBl.size(); r++) if (!(usado >> r & 1)) {
      M VD2 = VD | sBl[r]; int t2 = t + pc(sBl[r]);
      if (!pasoOK(sO, VD, VD2, t, t2, c - 5)) continue;
      sCur.b[prof] = sBl[r]; sCur.nb = prof + 1;
      if (dfsS(usado | (1 << r), VD2, t2, prof + 1)) return true;
    }
    return false;
  }
  void dfs3(int usado, M VD, int prof) {
    if (usado == (1 << blT.size()) - 1) {
      D2rev++; d2EsteT++; if (registrar) regCodigos.push_back(codigo(D2cur));
      // salidas simples: mover c-5 en una atascada sucesora
      bool simple = false; M c5 = 1u << (c - 5); Disp sal;
      for (int a = 0; a < (int)atAct->size() && !simple; a++) {
        if (!(accA[prof][a / 64] >> (a % 64) & 1)) continue;
        const Disp& Dp = (*atAct)[a]; int ip = -1; for (int i = 0; i < Dp.nb; i++) if (Dp.b[i] & c5) ip = i;
        if (ip < 0 || pc(Dp.b[ip]) != 1) { c5pareja++; continue; }
        Disp base; base.nb = 0; for (int i = 0; i < Dp.nb; i++) if (i != ip) base.b[base.nb++] = Dp.b[i];
        for (int q = 0; q <= base.nb && !simple; q++) {
          if (q == ip) continue;
          Disp X; X.nb = 0; for (int i = 0; i < q; i++) X.b[X.nb++] = base.b[i]; X.b[X.nb++] = c5; for (int i = q; i < base.nb; i++) X.b[X.nb++] = base.b[i];
          if (trans(D2cur, X) && testigoMemo(X)) { simple = true; sal = X; }
        }
      }
      if (simple) salSimple++; else sinSalSimple++;
      if (!simple) {
        sO.de(D2cur); sBl = bloques(*Uact); sCur.nb = 0;
        if (dfsS(0, 0, 0, 0)) sal = sCur;
        else { at5++; printf("ATASCADA DE CINCO PASOS: %s\n", str(D2cur).c_str()); return; }
        if (salidasSinSimple.size() < 3) salidasSinSimple.push_back({D2cur, 0});
      }
      Disp Dt; int j; bool ok = testigo(sal, *Vact, &Dt, &j);
      verSal++; CHEQUEO(ok && trans(D2cur, sal) && trans(sal, Dt) && trans(Dt, allC[j]) && !(lista[j / 64] >> (j % 64) & 1), "salida de D''");
      return;
    }
    for (int i = 0; i < (int)blT.size(); i++) if (!(usado >> i & 1)) {
      M VD2 = VD | blT[i]; uint64_t* a = accA[prof + 1]; const uint64_t* s = &SA[(size_t)VD2 * nwA];
      bool algo = false; for (int w = 0; w < nwA; w++) { a[w] = accA[prof][w] & s[w]; if (a[w]) algo = true; }
      if (!algo) continue;
      D2cur.b[prof] = blT[i]; D2cur.nb = prof + 1;
      dfs3(usado | (1 << i), VD2, prof + 1);
    }
  }
  void nivel3(int iA, const Word* soloT = nullptr) {
    Atas& A = atass[iA]; Cuat& Q = cuats[A.iV]; int r = A.at.size(); nwA = (r + 63) / 64; int nl = c - 5;
    if (nwA > 64) { printf("demasiadas atascadas\n"); exit(1); }
    SA.assign((size_t)(1u << nl) * nwA, 0);
    for (int e = 0; e < r; e++) { M pre[17]; prefijos(A.at[e], pre);
      for (M Pm = 0; Pm < (1u << nl); Pm++) { bool ok = false; for (int i = 0; i <= A.at[e].nb && !ok; i++) ok = sirve(pre[i], Pm, c - 5); if (ok) SA[(size_t)Pm * nwA + e / 64] |= 1ull << (e % 64); } }
    memo.clear(); Uact = &A.U; Vact = &Q.V; atAct = &A.at;
    std::vector<Parejas> ms; emparejamientos(c - 5, ms);
    for (auto& m : ms) {
      Word T{c - 5, m}; if (soloT && claveW(T) != claveW(*soloT)) continue;
      if (!compatibles({&T, &A.U, &Q.V, &W0, &W1, &W2})) continue; cuatAtT++;
      blT = bloques(T); d2EsteT = 0;
      for (int w = 0; w < nwA; w++) accA[0][w] = SA[0 * nwA + w];
      D2cur.nb = 0; dfs3(0, 0, 0);
      if (d2EsteT) cuatAtTconD++;
    }
  }
  void todo(bool niv3 = true) {
    nivel1();
    for (int i = 0; i < (int)cuats.size(); i++) nivel2(i);
    if (niv3) for (int i = 0; i < (int)atass.size(); i++) nivel3(i);
  }
  void imprimir(const char* rot) {
    printf("%s par %s | V=%lld pred=%lld exc=%lld cuatExc=%lld cuatExcU=%lld (con D' %lld) Drev=%lld atasc=%lld cuatAt=%lld cuatAtT=%lld (con D'' %lld) D2rev=%lld at5=%lld | verDC=%lld testPred=%lld testDp=%lld verAt=%lld sal=%lld simple=%lld sinSimple=%lld c5pareja=%lld\n",
      rot, strP(P).c_str(), nV, predRev, excep, cuatExc, cuatExcU, cuatExcUconD, Drev, atasc, cuatAt, cuatAtT, cuatAtTconD, D2rev, at5, verDC, verTestPred, verTestDp, verAtasc, verSal, salSimple, sinSalSimple, c5pareja);
  }
};

// ---------------------------------------------------------------- utilidades de reducción
// Quita las letras de Z de una disposición y renumera sin cambiar el orden.
static int renum(int a, M Z) { return a - pc(Z & ((1u << a) - 1)); }
static Disp quitar(const Disp& D, M Z) {
  Disp E; E.nb = 0;
  for (int i = 0; i < D.nb; i++) { M b = D.b[i] & ~Z; if (!b) continue; M nb = 0; for (int a = 0; a < 32; a++) if (b >> a & 1u) nb |= 1u << renum(a, Z); E.b[E.nb++] = nb; }
  return E;
}
static Word quitarW(const Word& w, M Z) {
  Word v{w.k - pc(Z & ((1u << w.k) - 1)), {}};
  for (auto& p : w.pr) if (!(Z >> p.first & 1u) && !(Z >> p.second & 1u)) v.pr.push_back({renum(p.first, Z), renum(p.second, Z)});
  return v;
}
static ParF quitarPar(const ParF& P, M Z) {
  ParF Q{P.c - pc(Z), quitarW(P.W0, Z), renum(P.p, Z), renum(P.w, Z), renum(P.x, Z), renum(P.y, Z)}; return Q;
}
static Disp intercambiar(const Disp& D, int a, int b) {
  Disp E = D; M ma = 1u << a, mb = 1u << b;
  for (int i = 0; i < E.nb; i++) { M x = E.b[i]; bool ha = x & ma, hb = x & mb; x &= ~(ma | mb); if (ha) x |= mb; if (hb) x |= ma; E.b[i] = x; }
  return E;
}
static Word intercambiarW(const Word& w, int a, int b) {
  Word v = w; for (auto& p : v.pr) { if (p.first == a) p.first = b; else if (p.first == b) p.first = a; if (p.second == a) p.second = b; else if (p.second == b) p.second = a; }
  return v;
}

// ---------------------------------------------------------------- continuaciones por búsqueda exacta
// Busca X con bloques bl y O -> X (letra nueva h). Poda prefijo a prefijo con la definición de servir.
// La poda es exacta: un prefijo de O sin servidor entre los prefijos de X de su tamaño o uno más no lo tendrá después.
// Si todas=true, cuenta todas; si no, para en la primera. Cada X hallada se verifica con trans.
static long long contDFS(const Disp& O, const std::vector<M>& bl, int h, bool todas, Disp* primera, std::vector<Disp>* lista = nullptr) {
  PrefPorTam OP; OP.de(O); Disp cur; long long n = 0; int nb = bl.size();
  std::function<bool(int, M, int, int)> rec = [&](int usado, M V, int t, int prof) -> bool {
    if (usado == (1 << nb) - 1) {
      // el prefijo total de O (y los de tamaño t-1 si el último bloque fue suelto) ya se revisaron; verificación literal
      if (!trans(O, cur)) { FALLAS++; printf("FALLA: contDFS %s -> %s\n", str(O).c_str(), str(cur).c_str()); return false; }
      n++; if (primera && n == 1) *primera = cur; if (lista) lista->push_back(cur); return !todas;
    }
    for (int i = 0; i < nb; i++) if (!(usado >> i & 1)) {
      M V2 = V | bl[i]; int t2 = t + pc(bl[i]);
      if (!pasoOK(OP, V, V2, t, t2, h)) continue;
      cur.b[prof] = bl[i]; cur.nb = prof + 1;
      if (rec(usado | (1 << i), V2, t2, prof + 1)) return true;
    }
    return false;
  };
  rec(0, 0, 0, 0); return n;
}

// ================================================================ PARTE 1
static void todasDisp(int h, std::vector<Disp>& out) { std::vector<Parejas> ms; emparejamientos(h, ms); for (auto& m : ms) { Word w{h, m}; disposiciones(bloques(w), out); } }
static bool tieneBloque(const Disp& D, M b) { for (int i = 0; i < D.nb; i++) if (D.b[i] == b) return true; return false; }
static void parte1() {
  printf("\n== Parte 1: autopruebas ==\n"); double t0 = cpu();
  // Gale rápido contra literal: todo par de subconjuntos de 10 letras, más azar en 13 letras.
  long long n = 0, d = 0;
  for (M X = 0; X < 1024; X++) for (M Y = 0; Y < 1024; Y++) { n++; if (gale(X, Y) != galeLit(X, Y)) d++; }
  std::mt19937_64 rng(20261224);
  for (int i = 0; i < 2000000; i++) { M X = rng() & 0x1FFF, Y = rng() & 0x1FFF; n++; if (gale(X, Y) != galeLit(X, Y)) d++; }
  printf("gale_rapido_contra_literal pares=%lld diferencias=%lld\n", n, d); CHEQUEO(d == 0, "gale");
  { long long esperado[10] = {1, 1, 2, 4, 10, 26, 76, 232, 764, 2620}; std::string l; bool ok = true;
    for (int k = 0; k <= 9; k++) { std::vector<Parejas> ms; emparejamientos(k, ms); l += " " + std::to_string(ms.size()); if ((long long)ms.size() != esperado[k]) ok = false; }
    printf("emparejamientos_k=0..9%s (numeros de involuciones)\n", l.c_str()); CHEQUEO(ok, "emparejamientos"); }
  // Transición rápida contra literal pura: todas las disposiciones con h<=4.
  n = 0; d = 0; long long si = 0;
  for (int h = 1; h <= 4; h++) { std::vector<Disp> Ds, Cs; todasDisp(h, Ds); todasDisp(h + 1, Cs);
    for (auto& D : Ds) for (auto& C : Cs) { n++; bool x = trans(D, C), y = trans(D, C, true); if (x) si++; if (x != y) d++; } }
  printf("transicion_rapida_contra_pura h<=4 pares=%lld con_transicion=%lld diferencias=%lld\n", n, si, d); CHEQUEO(d == 0, "transicion");
  // Lema de las letras vecinas: exhaustivo con h<=5; con h=6, una de cada 5 disposiciones fijas.
  for (int h = 2; h <= 6; h++) {
    std::vector<Disp> Ds, Cs; todasDisp(h, Ds); todasDisp(h + 1, Cs);
    int paso = 1;
    long long n1 = 0, s1 = 0, d1 = 0, n2 = 0, s2 = 0, d2 = 0;
    for (int u = 0; u + 1 < h; u++) {
      M uu = (1u << u) | (1u << (u + 1));
      long long k = 0;
      for (auto& C : Cs) { if (!tieneBloque(C, uu)) continue; if (k++ % paso) continue;
        for (auto& D : Ds) { n1++; bool x = trans(D, C), y = trans(intercambiar(D, u, u + 1), C); if (x) s1++; if (x != y) d1++; } }
      k = 0;
      for (auto& D : Ds) { if (!tieneBloque(D, uu)) continue; if (k++ % paso) continue;
        for (auto& C : Cs) { n2++; bool x = trans(D, C), y = trans(D, intercambiar(C, u, u + 1)); if (x) s2++; if (x != y) d2++; } }
    }
    printf("letras_vecinas h=%d %s punto1 pares=%lld con_transicion=%lld diferencias=%lld | punto2 pares=%lld con_transicion=%lld diferencias=%lld\n",
      h, paso == 1 ? "exhaustivo" : "uno_de_cada_5", n1, s1, d1, n2, s2, d2);
    CHEQUEO(d1 == 0 && d2 == 0, "letras vecinas h=%d", h);
  }
  // Letras vecinas al azar, h de 7 a 11. C sale de D con cambios locales, para que haya transiciones.
  {
    long long n1 = 0, s1 = 0, d1 = 0, n2 = 0, s2 = 0, d2 = 0;
    for (int it = 0; it < 600000; it++) {
      int h = 7 + rng() % 5; int u = rng() % (h - 1); bool punto1 = it & 1; M uu = (1u << u) | (1u << (u + 1));
      std::vector<int> perm(h); std::iota(perm.begin(), perm.end(), 0);
      for (int i = h - 1; i > 0; i--) std::swap(perm[i], perm[rng() % (i + 1)]);
      std::vector<M> bl; std::vector<char> usado(h + 1, 0);
      if (!punto1) { bl.push_back(uu); usado[u] = usado[u + 1] = 1; }
      int npar = rng() % 3;
      for (int i = 0; i < h; i++) { int x = perm[i]; if (usado[x]) continue; usado[x] = 1;
        if (npar > 0 && rng() % 3 == 0) { int y = -1; for (int j = i + 1; j < h; j++) if (!usado[perm[j]]) { y = perm[j]; break; }
          if (y >= 0) { usado[y] = 1; npar--; bl.push_back((1u << x) | (1u << y)); continue; } }
        bl.push_back(1u << x); }
      for (int i = (int)bl.size() - 1; i > 0; i--) std::swap(bl[i], bl[rng() % (i + 1)]);
      Disp D; D.nb = bl.size(); for (size_t i = 0; i < bl.size(); i++) D.b[i] = bl[i];
      // C: bloques de D, con algunas parejas partidas
      std::vector<M> cb;
      for (int i = 0; i < D.nb; i++) { M b = D.b[i];
        if (pc(b) == 2 && rng() % 2) { M lo = b & (~b + 1), hi = b ^ lo; if (rng() % 2) { cb.push_back(lo); cb.push_back(hi); } else { cb.push_back(hi); cb.push_back(lo); } }
        else cb.push_back(b); }
      if (punto1) {  // u y u+1 en un bloque de C, en el lugar de la primera de las dos
        std::vector<M> nb2; bool puesto = false;
        for (M b : cb) { if (b & uu) { if (!puesto) { nb2.push_back(uu); puesto = true; } M r = b & ~uu; if (r) nb2.push_back(r); } else nb2.push_back(b); }
        cb = nb2;
      }
      // letra nueva h: suelta en un lugar al azar, o con una suelta ajena a u y u+1
      std::vector<int> sueltas; for (size_t i = 0; i < cb.size(); i++) if (pc(cb[i]) == 1 && !(cb[i] & uu)) sueltas.push_back(i);
      if (!sueltas.empty() && rng() % 4 == 0) cb[sueltas[rng() % sueltas.size()]] |= 1u << h;
      else cb.insert(cb.begin() + rng() % (cb.size() + 1), 1u << h);
      for (int k = 0; k < 2; k++) if (cb.size() > 1 && rng() % 2) { int q = rng() % (cb.size() - 1); std::swap(cb[q], cb[q + 1]); }
      Disp C; C.nb = cb.size(); for (size_t i = 0; i < cb.size(); i++) C.b[i] = cb[i];
      if (punto1) { if (!tieneBloque(C, uu)) continue; n1++; bool x = trans(D, C), y = trans(intercambiar(D, u, u + 1), C); if (x) s1++; if (x != y) d1++; }
      else { if (!tieneBloque(D, uu)) continue; n2++; bool x = trans(D, C), y = trans(D, intercambiar(C, u, u + 1)); if (x) s2++; if (x != y) d2++; }
    }
    printf("letras_vecinas_azar h=7..11 punto1 pares=%lld con_transicion=%lld diferencias=%lld | punto2 pares=%lld con_transicion=%lld diferencias=%lld\n", n1, s1, d1, n2, s2, d2);
    CHEQUEO(d1 == 0 && d2 == 0, "letras vecinas al azar");
  }
  // Programa dinámico de continuación contra enumeración literal de toda E.
  {
    long long nb = 0, dd = 0, si2 = 0;
    for (int c : {8, 10}) {
      const auto& pares = paresFamilia(c);
      for (int it = 0; it < (c == 8 ? 300 : 40); it++) {
        const ParF& P = pares[rng() % pares.size()]; Word W1 = W1de(P), W2 = W2de(P);
        std::vector<Disp> Bs, Es; disposiciones(bloques(W1), Bs); disposiciones(bloques(W2), Es); auto bE = bloques(W2);
        ContDP dp; dp.init(bE, c - 1);
        for (int k = 0; k < 25; k++) {
          Disp B = Bs[rng() % Bs.size()];
          if (k % 2) {  // B cercana a una E al azar: sin g, con las parejas de E partidas y {p,n} junta
            const Disp& E = Es[rng() % Es.size()]; std::vector<M> v; M pn = (1u << P.p) | (1u << (c - 2)); bool puesto = false;
            for (int i = 0; i < E.nb; i++) { M b = E.b[i] & ~(1u << (c - 1)); if (!b) continue;
              for (int a = 0; a < 32; a++) if (b >> a & 1u) { if ((1u << a) & pn) { if (!puesto) { v.push_back(pn); puesto = true; } } else v.push_back(1u << a); } }
            B.nb = v.size(); for (size_t i = 0; i < v.size(); i++) B.b[i] = v[i];
            if (!esDe(B, W1)) { FALLAS++; printf("FALLA: B cercana\n"); }
          }
          bool lit = false; for (auto& E : Es) if (trans(B, E)) { lit = true; break; }
          bool v = dp.tiene(B); nb++; if (lit) si2++; if (lit != v) dd++; }
      }
    }
    printf("continuacion_dinamica_contra_literal B=%lld con_continuacion=%lld diferencias=%lld\n", nb, si2, dd); CHEQUEO(dd == 0, "programa dinamico");
  }
  printf("parte1_procesador_s %.1f\n", cpu() - t0);
}

// ================================================================ PARTE 2
// Decide toda C de todo par con c=8 y c=10. Toda «abierta» trae una cadena verificada.
static std::map<std::string, Motor*> motores;
static Motor* motorDe(const ParF& P) {
  char k[64]; snprintf(k, sizeof k, "%d:%d,%d,%d,%d", P.c, P.p, P.w, P.x, P.y);
  auto it = motores.find(k); if (it != motores.end()) return it->second;
  Motor* m = new Motor(); m->init(P.c, W1de(P), W2de(P)); motores[k] = m; return m;
}
static void liberarMotores() { for (auto& kv : motores) delete kv.second; motores.clear(); }

struct ResBase { long long pares = 0, conLista = 0, C = 0, fuera = 0, abiertasFuera = 0, deLista = 0, abiertasLista = 0, cadenas = 0; long long nodosCerradas = 0; };
static ResBase basePara(int c, bool imprimirEj) {
  ResBase R; const auto& pares = paresFamilia(c); R.pares = pares.size();
  long long cerradasFueraLista = 0, paresConCerradaSinLista = 0;
  for (auto& P : pares) {
    auto L = listaPredicha(P); if (!L.empty()) R.conLista++;
    std::set<uint64_t> enLista; for (auto& d : L) enLista.insert(codigo(d));
    std::vector<Disp> Cs; disposiciones(bloques(P.W0), Cs); Motor* m = motorDe(P);
    bool algunaCerrada = false;
    for (auto& C : Cs) {
      R.C++; bool dl = enLista.count(codigo(C)); Disp B, E;
      long long n0 = m->nodos; bool ab = m->abierta(C, &B, &E);
      if (ab) { R.cadenas++; CHEQUEO(trans(C, B) && trans(B, E) && esDe(B, W1de(P)) && esDe(E, W2de(P)), "cadena c=%d %s", c, str(C).c_str()); }
      else { algunaCerrada = true; if (!dl) cerradasFueraLista++; R.nodosCerradas += m->nodos - n0; }
      if (dl) { R.deLista++; if (ab) R.abiertasLista++; } else { R.fuera++; if (ab) R.abiertasFuera++; }
    }
    if (algunaCerrada && L.empty()) paresConCerradaSinLista++;
  }
  printf("base c=%d pares=%lld con_lista=%lld C_decididas=%lld fuera_de_lista=%lld abiertas_fuera=%lld de_la_lista=%lld abiertas_de_la_lista=%lld cadenas_verificadas=%lld cerradas_fuera_de_lista=%lld pares_sin_lista_con_cerrada=%lld\n",
    c, R.pares, R.conLista, R.C, R.fuera, R.abiertasFuera, R.deLista, R.abiertasLista, R.cadenas, cerradasFueraLista, paresConCerradaSinLista);
  return R;
}
// Decisión sin motor de una C.
// Modo literal: recorre toda B de W_{c-1} y prueba C -> B con la transición literal.
// Modo exacto: halla toda B con C -> B por búsqueda exacta prefijo a prefijo.
// Para cada B con C -> B busca una E con B -> E: con c=8, entre toda E con trans; si no, por búsqueda exacta.
static bool cerradaSinMotor(const ParF& P, const Disp& C, long long* nB, long long* nCont, bool Bliteral, bool Eliteral) {
  Word W1 = W1de(P), W2 = W2de(P); auto bB = bloques(W1), bE = bloques(W2);
  std::vector<Disp> Es; if (Eliteral) disposiciones(bE, Es); ContDP dp; dp.init(bE, P.c - 1);
  std::vector<Disp> Bs;
  if (Bliteral) { std::vector<Disp> todas; disposiciones(bB, todas); for (auto& B : todas) if (trans(C, B)) Bs.push_back(B); }
  else contDFS(C, bB, P.c - 2, true, nullptr, &Bs);
  long long nc = 0;
  for (auto& B : Bs) {
    bool cont = false;
    if (Eliteral) { for (auto& E : Es) if (trans(B, E)) { cont = true; break; } }
    else if (P.c <= 10) cont = contDFS(B, bE, P.c - 1, false, nullptr) > 0;
    else { Disp E; cont = dp.tiene(B); if (cont) { cont = contDFS(B, bE, P.c - 1, false, &E) > 0; if (!cont) { FALLAS++; printf("FALLA: dinamico sin E\n"); } } }
    if (cont) nc++;
  }
  if (nB) *nB = Bs.size(); if (nCont) *nCont = nc; return nc == 0;
}
static void parte2() {
  printf("\n== Parte 2: base del Lema de la forma ==\n"); double t0 = cpu();
  basePara(8, true); printf("parte2_c8_procesador_s %.1f\n", cpu() - t0);
  double t1 = cpu(); basePara(10, true); printf("parte2_c10_procesador_s %.1f\n", cpu() - t1);
  // Base 10 dicha así: [w y] x p P P' es abierta, y al revés.
  { long long n = 0, ab = 0; for (auto& P : paresFamilia(10)) { if (listaPredicha(P).empty()) continue;
      M win = (1u << P.p) | (1u << P.w) | (1u << P.x) | (1u << P.y); std::vector<M> fu; for (auto& pr : P.W0.pr) { M b = (1u << pr.first) | (1u << pr.second); if (!(b & win)) fu.push_back(b); }
      for (int o = 0; o < 2; o++) { Disp C; C.nb = 5; C.b[0] = (1u << P.w) | (1u << P.y); C.b[1] = 1u << P.x; C.b[2] = 1u << P.p; C.b[3] = fu[o]; C.b[4] = fu[1 - o];
        for (int r = 0; r < 2; r++) { Disp X = r ? reves(C) : C; Disp B, E; n++; if (motorDe(P)->abierta(X, &B, &E) && trans(X, B) && trans(B, E)) ab++; } } }
    printf("base10_forma_wy_x_p_P_P' disposiciones=%lld abiertas_con_cadena_verificada=%lld\n", n, ab); CHEQUEO(n == ab, "base 10"); }
  // Recíproca con c=8: decisión literal de las 24 C de la lista, con toda B y toda E.
  { double t2 = cpu(); long long n = 0, cer = 0, nb = 0; for (auto& P : paresFamilia(8)) for (auto& C : listaPredicha(P)) { long long b, cc; n++; if (cerradaSinMotor(P, C, &b, &cc, true, true)) cer++; nb += b; }
    printf("reciproca_c8_literal C=%lld cerradas=%lld B_con_C->B=%lld procesador_s=%.1f\n", n, cer, nb, cpu() - t2); }
  // Recíproca con c=10: toda B literal, continuación por el programa dinámico.
  { double t2 = cpu(); long long n = 0, cer = 0, nb = 0; for (auto& P : paresFamilia(10)) for (auto& C : listaPredicha(P)) { long long b, cc; n++; if (cerradaSinMotor(P, C, &b, &cc, true, false)) cer++; nb += b; }
    printf("reciproca_c10_B_literal_E_exacta C=%lld cerradas=%lld B_con_C->B=%lld procesador_s=%.1f\n", n, cer, nb, cpu() - t2); }
  // Motor contra fuerza bruta literal: toda C de todo par con c=8, con toda B y toda E.
  { double t2 = cpu(); long long n = 0, dif = 0; std::map<std::string, std::vector<char>> contDe;
    for (auto& P : paresFamilia(8)) {
      Word W1 = W1de(P), W2 = W2de(P); std::vector<Disp> Bs, Es; disposiciones(bloques(W1), Bs); disposiciones(bloques(W2), Es);
      char k[32]; snprintf(k, sizeof k, "%d,%d,%d,%d", P.p, P.w, P.x, P.y);
      if (!contDe.count(k)) { std::vector<char> v(Bs.size()); for (size_t i = 0; i < Bs.size(); i++) { v[i] = 0; for (auto& E : Es) if (trans(Bs[i], E)) { v[i] = 1; break; } } contDe[k] = v; }
      auto& v = contDe[k]; std::vector<Disp> Cs; disposiciones(bloques(P.W0), Cs);
      for (auto& C : Cs) { bool lit = false; for (size_t i = 0; i < Bs.size() && !lit; i++) if (v[i] && trans(C, Bs[i])) lit = true;
        n++; if (lit != motorDe(P)->abierta(C, nullptr, nullptr)) dif++; }
    }
    printf("motor_contra_fuerza_bruta_literal_c8 C=%lld diferencias=%lld procesador_s=%.1f\n", n, dif, cpu() - t2); CHEQUEO(dif == 0, "motor c=8"); }
  liberarMotores();
  printf("parte2_procesador_s %.1f\n", cpu() - t0);
}

// ================================================================ PARTE 3
static std::string claveMotor(const ParF& P) { char k[64]; snprintf(k, sizeof k, "%d:%d,%d,%d,%d", P.c, P.p, P.w, P.x, P.y); return k; }
static void parte3(int muestraCada, int resto, int soloPares) {
  printf("\n== Parte 3: c=12, pares con lista y muestra sin lista ==\n"); double t0 = cpu();
  const auto& pares = paresFamilia(12); long long conLista = 0, sinLista = 0, porX[13] = {0};
  std::vector<ParF> conL; for (auto& P : pares) { if (!listaPredicha(P).empty()) { conLista++; porX[P.x]++; conL.push_back(P); } else sinLista++; }
  printf("c12 pares=%zu con_lista=%lld (x=6:%lld x=7:%lld x=8:%lld) sin_lista=%lld\n", pares.size(), conLista, porX[6], porX[7], porX[8], sinLista);
  long long C = 0, fuera = 0, abiertasFuera = 0, deLista = 0, abiertasLista = 0, cadenas = 0; long long nodosLista = 0, nodosFuera = 0; double tCer = 0, tAb = 0;
  int np = 0;
  for (auto& P : conL) {
    if (soloPares < 0 || (soloPares > 0 && np >= soloPares)) break; np++;
    auto L = listaPredicha(P); std::set<uint64_t> enL; for (auto& d : L) enL.insert(codigo(d));
    std::vector<Disp> Cs; disposiciones(bloques(P.W0), Cs); Motor* m = motorDe(P);
    for (auto& X : Cs) { C++; bool dl = enL.count(codigo(X)); Disp B, E; long long n0 = m->nodos; double t1 = cpu(); bool ab = m->abierta(X, &B, &E); double dt = cpu() - t1;
      if (ab) { cadenas++; CHEQUEO(trans(X, B) && trans(B, E) && esDe(B, W1de(P)) && esDe(E, W2de(P)), "cadena c=12"); nodosFuera += m->nodos - n0; tAb += dt; }
      else { nodosLista += m->nodos - n0; tCer += dt; }
      if (dl) { deLista++; if (ab) abiertasLista++; } else { fuera++; if (ab) abiertasFuera++; } }
  }
  printf("c12_pares_con_lista pares=%d C=%lld fuera_de_lista=%lld abiertas_fuera=%lld de_la_lista=%lld abiertas_de_la_lista=%lld cadenas_verificadas=%lld nodos_abiertas=%lld nodos_cerradas=%lld s_abiertas=%.1f s_cerradas=%.1f procesador_s=%.1f\n",
    np, C, fuera, abiertasFuera, deLista, abiertasLista, cadenas, nodosFuera, nodosLista, tAb, tCer, cpu() - t0);
  liberarMotores();
  if (muestraCada <= 0) return;
  // Muestra de pares sin lista: uno de cada muestraCada, con otro resto que el del autor. Se agrupa por ventana.
  double t1 = cpu(); long long idx = 0, CC = 0, ab = 0; std::vector<ParF> mu;
  for (auto& P : pares) { if (!listaPredicha(P).empty()) continue; if (idx++ % muestraCada != resto) continue; mu.push_back(P); }
  std::stable_sort(mu.begin(), mu.end(), [](const ParF& a, const ParF& b) { return claveMotor(a) < claveMotor(b); });
  std::string ult;
  for (auto& P : mu) {
    if (claveMotor(P) != ult) { liberarMotores(); ult = claveMotor(P); }
    std::vector<Disp> Cs; disposiciones(bloques(P.W0), Cs); Motor* m = motorDe(P); Word W1 = W1de(P), W2 = W2de(P);
    for (auto& X : Cs) { CC++; Disp B, E; if (m->abierta(X, &B, &E)) { CHEQUEO(trans(X, B) && trans(B, E) && esDe(B, W1) && esDe(E, W2), "cadena muestra c=12"); ab++; } else printf("CERRADA SIN LISTA: %s C=%s\n", strP(P).c_str(), str(X).c_str()); }
  }
  liberarMotores();
  printf("c12_muestra_sin_lista uno_de_cada=%d resto=%d pares=%zu C=%lld abiertas_con_cadena=%lld procesador_s=%.1f\n", muestraCada, resto, mu.size(), CC, ab, cpu() - t1);
}

// ================================================================ PARTE 4
// Fuerza bruta del nivel 1 en un par: toda D de toda W_{c-3} compatible, con la transición literal.
// Compara el conjunto de predecesores y el de excepciones con los del enumerador.
struct BF1 { long long V = 0, D = 0, pred = 0, exc = 0, difPred = 0, difExc = 0; };
static BF1 fuerzaBruta1(Recorrido* r) {
  BF1 R; std::vector<int> li; for (int j = 0; j < r->NC; j++) if (r->lista[j / 64] >> (j % 64) & 1) li.push_back(j);
  std::vector<Parejas> ms; emparejamientos(r->c - 3, ms);
  for (auto& m : ms) { Word V{r->c - 3, m}; if (!compatibles({&V, &r->W0, &r->W1, &r->W2})) continue; R.V++;
    std::vector<Disp> Ds; disposiciones(bloques(V), Ds); std::set<uint64_t> bfP, bfE;
    for (auto& D : Ds) { R.D++; bool enL = false; for (int j : li) if (trans(D, r->allC[j])) { enL = true; break; }
      if (!enL) continue; R.pred++; bfP.insert(codigo(D));
      bool fueraL = false; for (int j = 0; j < r->NC && !fueraL; j++) if (!(r->lista[j / 64] >> (j % 64) & 1) && trans(D, r->allC[j])) fueraL = true;
      if (!fueraL) { R.exc++; bfE.insert(codigo(D)); } }
    Recorrido q; q.clonarBase(*r); q.registrar = true; q.blV = bloques(V); std::vector<Disp> ex; std::vector<std::vector<uint64_t>> co; q.excOut = &ex; q.contOut = &co;
    for (int w = 0; w < q.NW; w++) q.acc1[0][w] = q.sb(0)[w]; q.Dcur.nb = 0; q.dfs1(0, 0, 0);
    std::set<uint64_t> enuP(q.regCodigos.begin(), q.regCodigos.end()), enuE; for (auto& d : ex) enuE.insert(codigo(d));
    if (enuP != bfP) R.difPred++; if (enuE != bfE) R.difExc++;
  }
  return R;
}
// Fuerza bruta del nivel 2 en una (U,V): toda D' de U contra las excepciones de V.
static bool fuerzaBruta2(Recorrido* r, int iV, const Word& U, long long* nD, long long* nP) {
  auto& Q = r->cuats[iV]; std::vector<Disp> Ds; disposiciones(bloques(U), Ds); std::set<uint64_t> bf;
  for (auto& D : Ds) { (*nD)++; for (auto& e : Q.exc) if (trans(D, e)) { (*nP)++; bf.insert(codigo(D)); break; } }
  Recorrido q; q.clonarBase(*r); q.registrar = true; q.cuats.push_back(Q); q.nivel2(0, false, &U);
  std::set<uint64_t> enu(q.regCodigos.begin(), q.regCodigos.end()); return enu == bf;
}
// Fuerza bruta del nivel 3 en una (T,U,V): toda D'' de T contra las atascadas de (U,V).
static bool fuerzaBruta3(Recorrido* r, int iA, const Word& T, long long* nD, long long* nP) {
  auto& A = r->atass[iA]; auto& Q = r->cuats[A.iV]; std::vector<Disp> Ds; disposiciones(bloques(T), Ds); std::set<uint64_t> bf;
  for (auto& D : Ds) { (*nD)++; for (auto& a : A.at) if (trans(D, a)) { (*nP)++; bf.insert(codigo(D)); break; } }
  Recorrido q; q.clonarBase(*r); q.registrar = true; q.cuats.push_back(Q); q.atass.push_back(Atas{A.U, 0, A.at}); q.nivel3(0, &T);
  std::set<uint64_t> enu(q.regCodigos.begin(), q.regCodigos.end()); return enu == bf;
}
static void parte4() {
  printf("\n== Parte 4: recorrido con c=10 ==\n"); double t0 = cpu();
  const auto& pares = paresFamilia(10);
  std::vector<Recorrido*> R;
  for (auto& P : pares) if (!listaPredicha(P).empty()) {
    Recorrido* r = new Recorrido(); r->init(P); r->todo(true); r->imprimir("c10"); R.push_back(r);
  }
  long long pred = 0, exc = 0, cuat = 0, cuatU = 0, cuatUD = 0, drev = 0, at = 0, verDC = 0, tp = 0, td = 0;
  for (auto r : R) { pred += r->predRev; exc += r->excep; cuat += r->cuatExc; cuatU += r->cuatExcU; cuatUD += r->cuatExcUconD; drev += r->Drev; at += r->atasc; verDC += r->verDC; tp += r->verTestPred; td += r->verTestDp; }
  printf("c10_total pares=%zu pred=%lld exc=%lld cuatExc=%lld cuatExcU=%lld (con D' %lld) Drev=%lld atasc=%lld verDC=%lld testPred=%lld testDp=%lld procesador_s=%.1f\n", R.size(), pred, exc, cuat, cuatU, cuatUD, drev, at, verDC, tp, td, cpu() - t0);
  { long long porx[12] = {0}, pm = 0; for (auto r : R) { porx[r->P.x] += r->excep; if (r->P.p == 7) pm += r->excep; }
    printf("c10_excepciones_por_x x=4:%lld x=5:%lld x=6:%lld con_p=m:%lld\n", porx[4], porx[5], porx[6], pm); }
  // Simetría: cada excepción con x=c-6 pasa, por el cambio de c-5 y c-4, a una excepción del par compañero.
  { long long n = 0, pasan = 0, paresIguales = 0, paresComp = 0;
    for (auto r : R) { if (r->P.x != 4) continue; Recorrido* comp = nullptr;
      for (auto s : R) if (s->P.x == 4 && claveW(s->P.W0) == claveW(r->P.W0) && s->P.w == r->P.y) comp = s;
      if (comp) { paresComp++; if (comp->excep == r->excep) paresIguales++; }
      for (auto& Q : r->cuats) for (auto& d : Q.exc) { n++; if (comp && comp->excSet.count({claveW(intercambiarW(Q.V, 5, 6)), codigo(intercambiar(d, 5, 6))})) pasan++; } }
    printf("c10_simetria excepciones_x4=%lld pasan_a_excepcion_del_companero=%lld pares_con_companero=%lld con_igual_numero=%lld\n", n, pasan, paresComp, paresIguales); }
  // Fuerza bruta de los enumeradores: nivel 1 (toda D de toda W_7) y nivel 2 (toda D' de toda W_6).
  { double t1 = cpu(); BF1 T; for (auto r : R) { BF1 b = fuerzaBruta1(r); T.V += b.V; T.D += b.D; T.pred += b.pred; T.exc += b.exc; T.difPred += b.difPred; T.difExc += b.difExc; }
    printf("c10_fuerza_bruta_nivel1 V=%lld D_total=%lld predecesores=%lld excepciones=%lld V_con_diferencia_pred=%lld V_con_diferencia_exc=%lld procesador_s=%.1f\n", T.V, T.D, T.pred, T.exc, T.difPred, T.difExc, cpu() - t1);
    CHEQUEO(T.difPred == 0 && T.difExc == 0 && T.pred == pred && T.exc == exc, "enumerador nivel 1 c=10"); }
  { double t1 = cpu(); long long nD = 0, nP = 0, nUV = 0, dif = 0;
    for (auto r : R) for (size_t iV = 0; iV < r->cuats.size(); iV++) { auto& Q = r->cuats[iV]; std::vector<Parejas> ms; emparejamientos(6, ms);
      for (auto& m : ms) { Word U{6, m}; if (!compatibles({&U, &Q.V, &r->W0, &r->W1, &r->W2})) continue; nUV++; if (!fuerzaBruta2(r, iV, U, &nD, &nP)) dif++; } }
    printf("c10_fuerza_bruta_nivel2 UV=%lld Dp_total=%lld predecesores_de_excepciones=%lld UV_con_diferencia=%lld procesador_s=%.1f\n", nUV, nD, nP, dif, cpu() - t1);
    CHEQUEO(dif == 0 && nP == drev, "enumerador nivel 2 c=10"); }
  // Intento 7.2 con c=10: bajar cada excepción por cada pareja de afuera.
  { long long n = 0, muertas = 0, excs = 0, cad = 0;
    for (auto r : R) { M win = (1u << r->P.p) | (1u << r->P.w) | (1u << r->P.x) | (1u << r->P.y);
      for (auto& Q : r->cuats) for (auto& d : Q.exc) for (auto& pr : r->W0.pr) { M Z = (1u << pr.first) | (1u << pr.second); if (Z & win) continue; n++;
        ParF Pr = quitarPar(r->P, Z); Disp dr = quitar(d, Z);
        auto L = listaPredicha(Pr); std::set<uint64_t> enL; for (auto& x : L) enL.insert(codigo(x));
        std::vector<Disp> Cs; disposiciones(bloques(Pr.W0), Cs); bool alguna = false, fueraL = false;
        for (auto& C : Cs) if (trans(dr, C)) { alguna = true; if (!enL.count(codigo(C))) fueraL = true; }
        if (!alguna) muertas++; else if (fueraL) cad++; else excs++; } }
    printf("c10_intento_7_2 pares_excepcion_pareja=%lld muertas=%lld excepciones=%lld con_cadena=%lld\n", n, muertas, excs, cad); }
  for (auto r : R) delete r;
  printf("parte4_procesador_s %.1f\n", cpu() - t0);
}

// ================================================================ PARTE 5
static ParF parDe(int c, const char* w0, int p, int w, int x, int y) {
  ParF P; P.c = c; P.W0.k = c - 2; P.p = p; P.w = w; P.x = x; P.y = y;
  std::string s(w0); size_t i = 0; while (i < s.size()) { int a = 0, b = 0; while (isdigit(s[i])) a = 10 * a + (s[i++] - '0'); i++; while (i < s.size() && isdigit(s[i])) b = 10 * b + (s[i++] - '0'); P.W0.pr.push_back({a, b}); if (i < s.size()) i++; }
  return P;
}
static Word wordDe(int k, const char* s0) {
  Word W{k, {}}; std::string s(s0); size_t i = 0; while (i < s.size()) { int a = 0, b = 0; while (isdigit(s[i])) a = 10 * a + (s[i++] - '0'); i++; while (i < s.size() && isdigit(s[i])) b = 10 * b + (s[i++] - '0'); W.pr.push_back({a, b}); if (i < s.size()) i++; } return W;
}
static bool enListaDe(const ParF& P, const Disp& C) { for (auto& L : listaPredicha(P)) if (codigo(L) == codigo(C)) return true; return false; }
static int contsLiteral(const Disp& D, const Word& W, std::vector<Disp>* out) { std::vector<Disp> Cs; disposiciones(bloques(W), Cs); int n = 0; for (auto& C : Cs) if (trans(D, C)) { n++; if (out) out->push_back(C); } return n; }
// Verifica una cadena dada: cada disposición es de su palabra, cada paso con la transición literal.
static bool cadenaDada(const std::vector<std::pair<Disp, Word>>& ch) {
  for (size_t i = 0; i < ch.size(); i++) { if (!esDe(ch[i].first, ch[i].second)) return false; if (i && !trans(ch[i - 1].first, ch[i].first)) return false; }
  return true;
}
static bool SIN_MOTOR_C12 = false;
// Decide sin motor una C de la lista con c=12: toda B con C -> B por búsqueda exacta; E por el programa dinámico.
static void sinMotorUna() {
  ParF P = parDe(12, "0,1;2,3;4,5;6,8", 9, 6, 7, 8); auto L = listaPredicha(P); double t = cpu(); long long nb, nc;
  bool ce = cerradaSinMotor(P, L[0], &nb, &nc, false, false);
  printf("sin_motor_c12 par=%s C=%s cerrada=%d B_con_C->B=%lld con_continuacion=%lld procesador_s=%.1f\n", strP(P).c_str(), str(L[0]).c_str(), ce, nb, nc, cpu() - t);
}
static void parte5() {
  printf("\n== Parte 5: ejemplos de los intentos fallidos ==\n"); double t0 = cpu();
  // 7.1, c=10
  { ParF P = parDe(10, "0,1;2,3;5,6", 7, 5, 4, 6); Disp C = parse("[5 6] 4 [0 1] [2 3] 7"); Word W1 = W1de(P), W2 = W2de(P);
    bool fam = false; for (auto& Q : paresFamilia(10)) if (claveW(Q.W0) == claveW(P.W0) && Q.p == P.p && Q.w == P.w && Q.x == P.x && Q.y == P.y) fam = true;
    long long nb, nc; bool cer = cerradaSinMotor(P, C, &nb, &nc, true, false);
    Word Wp{9, {{4, 8}, {7, 5}}}; Disp X = parse("[5 7] 6 [4 8] 0 1 2 3");
    printf("7.1 par_de_la_familia=%d C_de_W8=%d en_lista=%d cerrada_sin_motor=%d B_con_C->B=%lld B_con_continuacion=%lld continuaciones_en_Wprima=%d dada_valida=%d\n",
      fam, esDe(C, P.W0), enListaDe(P, C), cer, nb, nc, contsLiteral(C, Wp, nullptr), (int)(esDe(X, Wp) && trans(C, X)));
    long long n10 = 0, s10 = 0; for (auto& Q : paresFamilia(10)) for (auto& L : listaPredicha(Q)) { Word W{9, {{Q.x, 8}, {Q.p, Q.w}}}; n10++; Disp Y; if (contDFS(L, bloques(W), 8, false, &Y) > 0 && esDe(Y, W)) s10++; }
    long long n12 = 0, s12 = 0; for (auto& Q : paresFamilia(12)) for (auto& L : listaPredicha(Q)) { Word W{11, {{Q.x, 10}, {Q.p, Q.w}}}; n12++; Disp Y; if (contDFS(L, bloques(W), 10, false, &Y) > 0 && esDe(Y, W)) s12++; }
    printf("7.1 lista_con_continuacion_en_Wprima c10=%lld/%lld c12=%lld/%lld (verificadas)\n", s10, n10, s12, n12); }
  // 7.2, excepción con c=12
  { ParF P = parDe(12, "0,1;2,3;4,5;6,8", 9, 6, 7, 8); Word V = wordDe(9, "0,4;1,7"); Word W1 = W1de(P), W2 = W2de(P);
    Disp D = parse("[0 4] 2 [1 7] 6 3 8 5"); bool compat = compatibles({&V, &P.W0, &W1, &W2});
    std::vector<Disp> conts; int k = contsLiteral(D, P.W0, &conts); int enL = 0, cer = 0; double t1 = cpu();
    for (auto& C : conts) { if (enListaDe(P, C)) enL++; long long nb = -1, nc = -1; bool ce;
      if (SIN_MOTOR_C12) ce = cerradaSinMotor(P, C, &nb, &nc, false, false); else ce = !motorDe(P)->abierta(C, nullptr, nullptr);
      if (ce) cer++; printf("7.2   continuacion %s en_lista=%d cerrada=%d (%s) B_con_C->B=%lld con_continuacion=%lld\n", str(C).c_str(), enListaDe(P, C), ce, SIN_MOTOR_C12 ? "sin motor" : "motor propio", nb, nc); }
    printf("7.2 compat=%d D_de_V=%d continuaciones=%d en_lista=%d cerradas_sin_motor=%d procesador_s=%.1f\n", compat, esDe(D, V), k, enL, cer, cpu() - t1);
    struct Q_ { M Z; const char* nom; const char* esperado; const char* C; const char* B; const char* E; } qs[3] = {
      {0x3, "{0,1}", "2 0 5 4 1 6 3", nullptr, nullptr, nullptr},
      {0xC, "{2,3}", "[0 2] [1 5] 4 6 3", "[2 3] [4 6] [0 1] 5 7", "2 3 4 6 [7 8] 0 1 5", "2 3 [4 7] 0 [6 9] 1 [5 8]"},
      {0x30, "{4,5}", "0 2 [1 5] 4 3 6", "[0 1] 5 [2 3] 7 [4 6]", "0 1 2 3 5 [7 8] 4 6", "0 1 2 3 [4 7] [5 8] [6 9]"}};
    for (auto& q : qs) { Disp dr = quitar(D, q.Z); ParF Pr = quitarPar(P, q.Z); Word Vr = quitarW(V, q.Z); Word W1r = W1de(Pr), W2r = W2de(Pr);
      bool igual = str(dr) == std::string(q.esperado); int nc = contsLiteral(dr, Pr.W0, nullptr); int ok = -1, fueraL = -1;
      if (q.C) { Disp C = parse(q.C), B = parse(q.B), E = parse(q.E); ok = cadenaDada({{dr, Vr}, {C, Pr.W0}, {B, W1r}, {E, W2r}}) && compatibles({&Vr, &Pr.W0, &W1r, &W2r}); fueraL = !enListaDe(Pr, C); }
      printf("7.2 sin %s: queda %s (igual=%d) par_reducido=%s continuaciones=%d cadena_dada_valida=%d C_fuera_de_lista=%d\n", q.nom, str(dr).c_str(), igual, strP(Pr).c_str(), nc, ok, fueraL); } }
  // 7.2, atascada con c=12
  { ParF P = parDe(12, "0,5;1,2;3,4;6,8", 9, 6, 7, 8); Word V = wordDe(9, "0,8;2,5;3,7"), U{8, {}}; Word W1 = W1de(P), W2 = W2de(P);
    Disp Dp = parse("2 3 4 5 1 0 6 7"); bool compat = compatibles({&U, &V, &P.W0, &W1, &W2});
    std::vector<Disp> conts; int k = contsLiteral(Dp, V, &conts); int vivas = 0; std::string viva; int nC = 0, cer = 0, enL = 0; double t1 = cpu();
    for (auto& D : conts) { std::vector<Disp> cs; int kk = contsLiteral(D, P.W0, &cs); if (kk) { vivas++; viva = str(D); nC = kk;
        for (auto& C : cs) { long long nb = -1, nc = -1; bool ce;
          if (SIN_MOTOR_C12) ce = cerradaSinMotor(P, C, &nb, &nc, false, false); else ce = !motorDe(P)->abierta(C, nullptr, nullptr);
          if (ce) cer++; if (enListaDe(P, C)) enL++; printf("7.2b   continuacion %s en_lista=%d cerrada=%d (%s) B_con_C->B=%lld con_continuacion=%lld\n", str(C).c_str(), enListaDe(P, C), ce, SIN_MOTOR_C12 ? "sin motor" : "motor propio", nb, nc); } } }
    printf("7.2b compat=%d D'=%s continuaciones=%d vivas=%d viva=%s sus_continuaciones=%d en_lista=%d cerradas_sin_motor=%d procesador_s=%.1f\n", compat, str(Dp).c_str(), k, vivas, viva.c_str(), nC, enL, cer, cpu() - t1);
    M Z = 0x21; Disp dr = quitar(Dp, Z); ParF Pr = quitarPar(P, Z); Word Vr = quitarW(V, Z), Ur = quitarW(U, Z); Word W1r = W1de(Pr), W2r = W2de(Pr);
    Disp X = parse("0 1 3 4 [2 5] 6"), C = parse("[0 1] [2 3] 5 [4 6] 7"), B = parse("0 1 2 3 5 [7 8] 4 6"), E = parse("0 1 2 3 [4 7] [5 8] [6 9]");
    printf("7.2b sin {0,5}: queda %s W6=%s W7=%s W8=%s q=(%d,%d,%d,%d) cadena_dada_valida=%d C_fuera_de_lista=%d\n", str(dr).c_str(), strW(Ur).c_str(), strW(Vr).c_str(), strW(Pr.W0).c_str(), Pr.p, Pr.w, Pr.x, Pr.y,
      (int)(cadenaDada({{dr, Ur}, {X, Vr}, {C, Pr.W0}, {B, W1r}, {E, W2r}}) && compatibles({&Ur, &Vr, &Pr.W0, &W1r, &W2r})), (int)!enListaDe(Pr, C)); }
  // 7.3
  { ParF P = parDe(12, "0,1;2,3;4,5;6,8", 9, 8, 7, 6); Word V = wordDe(9, "0,4;1,7"); Word W1 = W1de(P), W2 = W2de(P);
    Disp D = parse("[0 4] 2 [1 7] 8 3 6 5"), C = parse("[6 8] 9 [0 1] [2 3] [4 5] 7"), B = parse("0 1 2 3 4 5 6 7 [9 10] 8"), E = parse("0 1 2 3 4 5 [6 11] [7 10] [8 9]");
    printf("7.3 sigma_D=%s es_intercambio=%d cadena_dada_valida=%d compat=%d C_fuera_de_lista=%d\n", str(D).c_str(), (int)(codigo(intercambiar(parse("[0 4] 2 [1 7] 6 3 8 5"), 6, 8)) == codigo(D)),
      (int)cadenaDada({{D, V}, {C, P.W0}, {B, W1}, {E, W2}}), (int)compatibles({&V, &P.W0, &W1, &W2}), (int)!enListaDe(P, C)); }
  // 7.4
  { ParF P = parDe(12, "0,1;2,3;4,5;7,8", 9, 7, 6, 8); Word T{7, {}}, U{8, {}}, V = wordDe(9, "1,3;2,6;5,8"); Word W1 = W1de(P), W2 = W2de(P);
    Disp D2 = parse("0 3 4 1 6 2 5"); Disp S = parse("0 1 2 3 4 5 6 7"), D = parse("0 [1 3] 4 [2 6] 7 [5 8]"), C = parse("[0 1] [2 3] 6 [4 5] 9 [7 8]"), B = parse("0 1 2 3 4 5 6 [9 10] 7 8"), E = parse("0 1 2 3 4 5 [6 10] [7 9] [8 11]");
    printf("7.4 compat=%d salida_dada_valida=%d C_fuera_de_lista=%d\n", (int)compatibles({&T, &U, &V, &P.W0, &W1, &W2}),
      (int)cadenaDada({{D2, T}, {S, U}, {D, V}, {C, P.W0}, {B, W1}, {E, W2}}), (int)!enListaDe(P, C));
    for (const char* a : {"7 1 6 2 4 0 3 5", "7 1 6 2 3 0 4 5"}) printf("7.4 D''->%s : %d\n", a, (int)trans(D2, parse(a))); }
  printf("parte5_procesador_s %.1f\n", cpu() - t0);
}

// Intento 7.2: bajar cada excepción y cada atascada por cada pareja de afuera.
struct Est72 {
  long long n = 0, mu = 0, ex = 0, cad = 0, noBaja = 0, bajaUna = 0, bajaMas = 0, na = 0, sin2 = 0, con4 = 0, atr = 0;
  void sumar(const Est72& o) { n += o.n; mu += o.mu; ex += o.ex; cad += o.cad; noBaja += o.noBaja; bajaUna += o.bajaUna; bajaMas += o.bajaMas; na += o.na; sin2 += o.sin2; con4 += o.con4; atr += o.atr; }
  void imprimir(const char* rot) const {
    printf("%s intento_7_2 excepcion_y_pareja=%lld muertas=%lld excepciones=%lld con_cadena=%lld | excepciones_que_no_bajan=%lld bajan_por_una=%lld por_mas=%lld | atascada_y_pareja=%lld sin_cadena_de_dos=%lld con_cadena_de_cuatro=%lld atascadas=%lld\n",
      rot, n, mu, ex, cad, noBaja, bajaUna, bajaMas, na, sin2, con4, atr); }
};
static void intento72(Recorrido* r, Est72& E) {
  M win = (1u << r->P.p) | (1u << r->P.w) | (1u << r->P.x) | (1u << r->P.y);
  std::map<M, Recorrido*> red;
  for (auto& pr : r->W0.pr) { M Z = (1u << pr.first) | (1u << pr.second); if (Z & win) continue; Recorrido* q = new Recorrido(); q->init(quitarPar(r->P, Z)); red[Z] = q; }
  for (auto& Q : r->cuats) for (auto& d : Q.exc) { int baja = 0;
    for (auto& z : red) { E.n++; Disp dr = quitar(d, z.first); Recorrido* q = z.second;
      M pre[17]; prefijos(dr, pre); uint64_t a[12]; for (int w = 0; w < q->NW; w++) a[w] = ~0ull;
      for (int i = 0; i <= dr.nb; i++) { const uint64_t* sb = q->sb(pre[i]); for (int w = 0; w < q->NW; w++) a[w] &= sb[w]; }
      bool alguna = false; for (int j = 0; j < q->NC; j++) if (a[j / 64] >> (j % 64) & 1) alguna = true;
      if (!alguna) E.mu++;
      else if (fueraDe(a, q->lista.data(), q->NW)) { E.cad++; int j = primeroFuera(a, q->lista.data(), q->NW); CHEQUEO(trans(dr, q->allC[j]), "testigo 7.2"); }
      else { E.ex++; baja++; } }
    if (baja == 0) E.noBaja++; else if (baja == 1) E.bajaUna++; else E.bajaMas++; }
  for (auto& A : r->atass) for (auto& Dp : A.at) for (auto& z : red) { E.na++; Recorrido* q = z.second; Disp dr = quitar(Dp, z.first); Word Vr = quitarW(r->cuats[A.iV].V, z.first);
      std::vector<Disp> conts; contDFS(dr, bloques(Vr), r->c - 6, true, nullptr, &conts); bool dos = false, cuatro = false;
      for (auto& Dt : conts) { M pre[17]; prefijos(Dt, pre); uint64_t a[12]; for (int w = 0; w < q->NW; w++) a[w] = ~0ull;
        for (int i = 0; i <= Dt.nb; i++) { const uint64_t* sb = q->sb(pre[i]); for (int w = 0; w < q->NW; w++) a[w] &= sb[w]; }
        if (!vacio(a, q->NW)) dos = true;
        if (fueraDe(a, q->lista.data(), q->NW)) { cuatro = true; int j = primeroFuera(a, q->lista.data(), q->NW); CHEQUEO(trans(Dt, q->allC[j]), "testigo 7.2 atascada"); } }
      if (cuatro) E.con4++; else if (!dos) E.sin2++; else E.atr++; }
  for (auto& z : red) delete z.second;
}

// ================================================================ PARTE 6
static std::map<std::string, ParF> muestraC12() {
  return {
    {"A", parDe(12, "0,5;1,2;3,4;6,8", 9, 6, 7, 8)},   // par del caso B, §8 (x=7)
    {"B", parDe(12, "0,5;1,2;3,4;6,8", 9, 8, 7, 6)},   // su compañero
    {"C", parDe(12, "0,1;2,3;4,5;6,8", 9, 6, 7, 8)},   // par del §7.2 (x=7)
    {"D", parDe(12, "0,2;1,3;4,5;7,8", 9, 7, 6, 8)},   // §7.3, x=6
    {"E", parDe(12, "0,2;1,3;4,5;7,8", 9, 8, 6, 7)},   // su compañero
    {"F", parDe(12, "0,1;2,3;4,5;7,8", 9, 7, 6, 8)},   // §7.4, x=6
    {"G", parDe(12, "0,1;2,3;4,5;6,7", 9, 6, 8, 7)},   // x=8
    {"H", parDe(12, "0,4;1,5;2,3;6,7", 9, 7, 8, 6)},   // x=8
    {"I", parDe(12, "0,3;1,4;2,5;6,8", 9, 8, 7, 6)},   // x=7
    {"J", parDe(12, "0,3;1,4;2,5;7,8", 9, 8, 6, 7)}};  // x=6
}
static void parte6(const std::vector<std::string>& sel) {
  printf("\n== Parte 6: recorrido con c=12 en una muestra ==\n"); double t0 = cpu();
  auto muestra = muestraC12();
  for (auto& kv : muestra) { bool ok = false; for (auto& Q : paresFamilia(12)) if (claveW(Q.W0) == claveW(kv.second.W0) && Q.p == kv.second.p && Q.w == kv.second.w && Q.x == kv.second.x && Q.y == kv.second.y) ok = true;
    CHEQUEO(ok && !listaPredicha(kv.second).empty(), "par de muestra %s fuera de los pares con lista", kv.first.c_str()); }
  std::map<std::string, Recorrido*> hechos;
  for (auto& s : sel) {
    auto it = muestra.find(s); if (it == muestra.end()) continue;
    double t1 = cpu(); Recorrido* r = new Recorrido(); r->init(it->second); r->todo(true);
    char rot[32]; snprintf(rot, sizeof rot, "c12[%s]", s.c_str()); r->imprimir(rot);
    printf("c12[%s] nodos_de_testigo=%lld procesador_s=%.1f\n", s.c_str(), r->nodosTest, cpu() - t1);
    for (auto& e : r->salidasSinSimple) printf("c12[%s] ejemplo_sin_salida_simple D''=%s\n", s.c_str(), str(e.first).c_str());
    hechos[s] = r;
  }
  // Simetría y compañeros.
  auto comparar = [&](const char* a, const char* b, int u, int v) {
    if (!hechos.count(a) || !hechos.count(b)) return; Recorrido* r = hechos[a]; Recorrido* s = hechos[b]; long long n = 0, pasan = 0;
    for (auto& Q : r->cuats) for (auto& d : Q.exc) { n++; if (s->excSet.count({claveW(intercambiarW(Q.V, u, v)), codigo(intercambiar(d, u, v))})) pasan++; }
    printf("simetria %s->%s cambio %d<->%d excepciones=%lld pasan=%lld | atascadas %lld y %lld\n", a, b, u, v, n, pasan, r->atasc, s->atasc); };
  comparar("A", "B", 6, 8); comparar("B", "A", 6, 8); comparar("D", "E", 7, 8); comparar("E", "D", 7, 8);
  // Intento 7.2 en la muestra: bajar excepciones y atascadas por cada pareja de afuera.
  for (auto& kv : hechos) { Est72 e; intento72(kv.second, e); e.imprimir(("c12[" + kv.first + "]").c_str()); }
  // Fuerza bruta de los enumeradores. Nivel 1 completo en los pares pedidos con «bfX».
  // Niveles 2 y 3: muestras repartidas en el par.
  for (auto& s : sel) {
    if (s.rfind("bf", 0) != 0) continue; std::string k = s.substr(2); if (!hechos.count(k)) continue; Recorrido* r = hechos[k]; double t1 = cpu();
    BF1 b = fuerzaBruta1(r);
    printf("c12[%s] fuerza_bruta_nivel1 V=%lld D_total=%lld predecesores=%lld excepciones=%lld V_con_diferencia_pred=%lld V_con_diferencia_exc=%lld procesador_s=%.1f\n", k.c_str(), b.V, b.D, b.pred, b.exc, b.difPred, b.difExc, cpu() - t1);
    CHEQUEO(b.difPred == 0 && b.difExc == 0 && b.pred == r->predRev && b.exc == r->excep, "enumerador nivel 1 c=12");
    // nivel 2: hasta 40 (U,V) repartidas
    t1 = cpu(); std::vector<std::pair<int, Word>> uvs;
    for (size_t iV = 0; iV < r->cuats.size(); iV++) { auto& Q = r->cuats[iV]; std::vector<Parejas> ms2; emparejamientos(8, ms2);
      for (auto& m : ms2) { Word U{8, m}; if (compatibles({&U, &Q.V, &r->W0, &r->W1, &r->W2})) uvs.push_back({(int)iV, U}); } }
    long long nD = 0, nP = 0, dif = 0, hechas = 0; size_t paso = std::max<size_t>(1, uvs.size() / 40);
    for (size_t i = 0; i < uvs.size(); i += paso) { hechas++; if (!fuerzaBruta2(r, uvs[i].first, uvs[i].second, &nD, &nP)) dif++; }
    printf("c12[%s] fuerza_bruta_nivel2 UV_total=%zu UV_revisadas=%lld Dp_total=%lld predecesores=%lld UV_con_diferencia=%lld procesador_s=%.1f\n", k.c_str(), uvs.size(), hechas, nD, nP, dif, cpu() - t1);
    CHEQUEO(dif == 0, "enumerador nivel 2 c=12");
    // nivel 3: hasta 40 (T,U,V) repartidas
    t1 = cpu(); std::vector<std::pair<int, Word>> tuv;
    for (size_t iA = 0; iA < r->atass.size(); iA++) { auto& A = r->atass[iA]; auto& Q = r->cuats[A.iV]; std::vector<Parejas> ms3; emparejamientos(7, ms3);
      for (auto& m : ms3) { Word T{7, m}; if (compatibles({&T, &A.U, &Q.V, &r->W0, &r->W1, &r->W2})) tuv.push_back({(int)iA, T}); } }
    nD = 0; nP = 0; dif = 0; hechas = 0; paso = std::max<size_t>(1, tuv.size() / 40);
    for (size_t i = 0; i < tuv.size(); i += paso) { hechas++; if (!fuerzaBruta3(r, tuv[i].first, tuv[i].second, &nD, &nP)) dif++; }
    printf("c12[%s] fuerza_bruta_nivel3 TUV_total=%zu TUV_revisadas=%lld D2_total=%lld predecesores=%lld TUV_con_diferencia=%lld procesador_s=%.1f\n", k.c_str(), tuv.size(), hechas, nD, nP, dif, cpu() - t1);
    CHEQUEO(dif == 0, "enumerador nivel 3 c=12");
  }
  // 7.4: atascadas sucesoras de la D'' del ejemplo
  if (hechos.count("F")) { Recorrido* r = hechos["F"]; Disp D2 = parse("0 3 4 1 6 2 5"); Word U{8, {}}, V = wordDe(9, "1,3;2,6;5,8"); int n = 0; std::string l;
    for (auto& A : r->atass) if (claveW(A.U) == claveW(U) && claveW(r->cuats[A.iV].V) == claveW(V)) for (auto& a : A.at) if (trans(D2, a)) { n++; l += " | " + str(a); }
    printf("7.4 atascadas_con_D''->D' n=%d%s\n", n, l.c_str()); }
  for (auto& kv : hechos) delete kv.second;
  printf("parte6_procesador_s %.1f\n", cpu() - t0);
}

// Parte 6 completa: recorre los 90 pares con lista de c=12, uno por vez.
struct Fila { long long pares = 0, pred = 0, exc = 0, cuatExc = 0, cuatExcU = 0, Drev = 0, atasc = 0, cuatAt = 0, cuatAtT = 0, D2rev = 0, at5 = 0,
  verDC = 0, testPred = 0, testDp = 0, verAt = 0, sal = 0, simple = 0, sinSimple = 0, c5pareja = 0, paresConSinSimple = 0;
  void sumar(const Recorrido* r) { pares++; pred += r->predRev; exc += r->excep; cuatExc += r->cuatExc; cuatExcU += r->cuatExcU; Drev += r->Drev; atasc += r->atasc; cuatAt += r->cuatAt;
    cuatAtT += r->cuatAtT; D2rev += r->D2rev; at5 += r->at5; verDC += r->verDC; testPred += r->verTestPred; testDp += r->verTestDp; verAt += r->verAtasc; sal += r->verSal;
    simple += r->salSimple; sinSimple += r->sinSalSimple; c5pareja += r->c5pareja; if (r->sinSalSimple) paresConSinSimple++; }
  void sumarF(const Fila& o) { pares += o.pares; pred += o.pred; exc += o.exc; cuatExc += o.cuatExc; cuatExcU += o.cuatExcU; Drev += o.Drev; atasc += o.atasc; cuatAt += o.cuatAt;
    cuatAtT += o.cuatAtT; D2rev += o.D2rev; at5 += o.at5; verDC += o.verDC; testPred += o.testPred; testDp += o.testDp; verAt += o.verAt; sal += o.sal; simple += o.simple;
    sinSimple += o.sinSimple; c5pareja += o.c5pareja; paresConSinSimple += o.paresConSinSimple; }
  void imprimir(const char* rot) const {
    printf("%s pares=%lld predecesores=%lld excepciones=%lld cuaternas_con_excepcion=%lld con_W8=%lld Dp_revisadas=%lld atascadas=%lld cuaternas_con_atascada=%lld con_W7=%lld D2_revisadas=%lld atascadas_de_cinco_pasos=%lld\n",
      rot, pares, pred, exc, cuatExc, cuatExcU, Drev, atasc, cuatAt, cuatAtT, D2rev, at5);
    printf("%s verificadas: DC_de_excepciones=%lld testigos_de_predecesores=%lld testigos_Dp=%lld cadenas_de_atascadas=%lld salidas=%lld | salida_simple=%lld sin_salida_simple=%lld pares_con_D2_sin_salida_simple=%lld c5_en_pareja=%lld\n",
      rot, verDC, testPred, testDp, verAt, sal, simple, sinSimple, paresConSinSimple, c5pareja); }
};
struct ResumenPar { ParF P; long long exc = 0, atasc = 0; std::set<std::pair<uint64_t, uint64_t>> excSet; std::vector<std::pair<Word, Disp>> excs; };
static void parte6todos(int desde, int hasta) {
  printf("\n== Parte 6 completa: los pares con lista de c=12 ==\n"); double t0 = cpu();
  std::vector<ParF> conL; for (auto& P : paresFamilia(12)) if (!listaPredicha(P).empty()) conL.push_back(P);
  Fila porX[13]; Est72 e72[13]; std::vector<ResumenPar> res;
  for (int i = desde; i < hasta && i < (int)conL.size(); i++) {
    double t1 = cpu(); Recorrido* r = new Recorrido(); r->init(conL[i]); r->todo(true);
    char rot[32]; snprintf(rot, sizeof rot, "c12 par %d", i); r->imprimir(rot); printf("c12 par %d procesador_s=%.1f\n", i, cpu() - t1);
    porX[r->P.x].sumar(r); Est72 e; intento72(r, e); e72[r->P.x].sumar(e);
    ResumenPar R; R.P = r->P; R.exc = r->excep; R.atasc = r->atasc; R.excSet = r->excSet; for (auto& Q : r->cuats) for (auto& d : Q.exc) R.excs.push_back({Q.V, d});
    res.push_back(R); delete r;
  }
  Fila tot; Est72 t72;
  for (int x = 6; x <= 8; x++) { char rot[16]; snprintf(rot, sizeof rot, "c12_x=%d", x); porX[x].imprimir(rot); e72[x].imprimir(rot); tot.sumarF(porX[x]); t72.sumar(e72[x]); }
  tot.imprimir("c12_total"); t72.imprimir("c12_total");
  // Simetría entre pares compañeros: mismo W0, q=(p,w,x,y) y q_sigma=(p,y,x,w). sigma cambia w por y.
  for (int x = 6; x <= 7; x++) {
    long long n = 0, pasan = 0, parejas = 0, igualesExc = 0, difAt = 0; long long atQ[2] = {0, 0};
    for (auto& R : res) { if (R.P.x != x) continue; const ResumenPar* S = nullptr;
      for (auto& T : res) if (T.P.x == x && claveW(T.P.W0) == claveW(R.P.W0) && T.P.w == R.P.y && T.P.y == R.P.w) S = &T;
      if (!S) continue; parejas++; if (S->exc == R.exc) igualesExc++; if (S->atasc != R.atasc) difAt++;
      atQ[R.P.w < R.P.y ? 0 : 1] += R.atasc;
      for (auto& e : R.excs) { n++; if (S->excSet.count({claveW(intercambiarW(e.first, R.P.w, R.P.y)), codigo(intercambiar(e.second, R.P.w, R.P.y))})) pasan++; } }
    printf("c12_simetria x=%d pares_con_companero=%lld (parejas_de_pares=%lld) con_igual_numero_de_excepciones=%lld con_distintas_atascadas=%lld (parejas=%lld) excepciones=%lld pasan_a_excepcion_del_companero=%lld atascadas_con_w<y=%lld con_w>y=%lld\n",
      x, parejas, parejas / 2, igualesExc, difAt, difAt / 2, n, pasan, atQ[0], atQ[1]);
  }
  printf("parte6_completa_procesador_s %.1f\n", cpu() - t0);
}

int main(int argc, char** argv) {
  setvbuf(stdout, nullptr, _IOLBF, 0);
  printf("revision_sin_genericas: revisor independiente, 24 de diciembre de 2026\n");
  std::vector<std::string> args; for (int i = 1; i < argc; i++) args.push_back(argv[i]);
  bool p6 = false; std::vector<std::string> sel;
  for (size_t i = 0; i < args.size(); i++) {
    if (args[i] == "1") parte1();
    else if (args[i] == "2") parte2();
    else if (args[i] == "3") parte3(1000, 557, 0);
    else if (args[i] == "3a") parte3(0, 0, 1);
    else if (args[i] == "3m") parte3(200, 57, -1);
    else if (args[i] == "4") parte4();
    else if (args[i] == "5") parte5();
    else if (args[i] == "5x") { SIN_MOTOR_C12 = true; parte5(); }
    else if (args[i] == "5t") sinMotorUna();
    else if (args[i] == "6") p6 = true;
    else if (args[i] == "6todos") parte6todos(0, 1000);
    else if (args[i] == "6rango" && i + 2 < args.size()) { parte6todos(atoi(args[i + 1].c_str()), atoi(args[i + 2].c_str())); i += 2; }
    else sel.push_back(args[i]);
  }
  if (p6) parte6(sel);
  printf("\nFALLAS=%lld procesador_total_s=%.1f\n", FALLAS, cpu());
  return 0;
}
