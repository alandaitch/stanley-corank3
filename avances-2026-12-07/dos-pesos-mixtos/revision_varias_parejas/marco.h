// Marco comun de los programas del revisor. Sale del texto de VARIAS_PAREJAS.md.
// Rangos: 1,3,5,7 especiales; 0,2,4,6,8 letras de mas; 9 la letra nueva.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <map>
#include <random>
#include <string>
#include <vector>
typedef uint64_t V;                       // nueve cuentas L_1..L_9, de 7 bits
static V UNO[10], GUARDA = 0;
static void inicia() {
  for (int t = 1; t <= 9; t++) GUARDA |= V(64) << (7 * (t - 1));
  for (int c = 0; c < 10; c++) { UNO[c] = 0; for (int t = 1; t <= 9; t++) if (c < t) UNO[c] |= V(1) << (7 * (t - 1)); }
}
static inline bool ge(V a, V b) { return (((a | GUARDA) - b) & GUARDA) == GUARDA; }
const int MX = 16;
struct Origen {
  int N = 0; int s[MX]; bool fr[MX]; V L[MX];
  int np = 0; int j[MX];
  int cnt[10];                            // letras de mas por rango
  void cierra() {                         // s[1..N] y fr[0..N] ya puestos
    L[0] = 0; np = 0; memset(cnt, 0, sizeof cnt);
    for (int m = 1; m <= N; m++) { L[m] = L[m - 1] + UNO[s[m]]; if (s[m] % 2 == 0) cnt[s[m]]++; if (!fr[m]) j[np++] = m; }
  }
  bool pide(int m) const { return m >= 1 && m < N && fr[m]; }
  Origen partida(int i, int orden) const { // parte la pareja i
    Origen o = *this; int q = j[i]; if (orden) std::swap(o.s[q], o.s[q + 1]); o.fr[q] = true; o.cierra(); return o;
  }
  Origen inserta(int m0, int z) const {
    Origen o; o.N = N + 1;
    for (int m = 1; m <= m0; m++) o.s[m] = s[m];
    o.s[m0 + 1] = z; for (int m = m0 + 1; m <= N; m++) o.s[m + 1] = s[m];
    for (int m = 0; m <= m0; m++) o.fr[m] = fr[m];
    for (int m = m0; m <= N; m++) o.fr[m + 1] = fr[m];
    o.cierra(); return o;
  }
  std::string txt() const {
    std::string r; for (int m = 1; m <= N; m++) { if (!fr[m]) r += '['; r += char('0' + s[m]); if (!fr[m - 1]) r += ']'; } return r;
  }
};
struct Destino {
  int M = 0; int e[MX]; int h1 = 0, h2 = 0; V L[MX];
  void cierra() { L[0] = 0; for (int m = 1; m <= M; m++) L[m] = L[m - 1] + UNO[e[m]]; }
  bool fr(int m) const { return m >= 0 && m <= M && m != h1 && m != h2; }
  bool suelta(int m) const { return m >= 1 && m <= M && m != h1 && m != h1 + 1 && m != h2 && m != h2 + 1; }
};
static inline bool sI(const Origen& S, const Destino& Y, int m) { return Y.fr(m) && ge(S.L[m], Y.L[m]); }
static inline bool sII(const Origen& S, const Destino& Y, int m) { return Y.fr(m + 1) && ge(Y.L[m + 1], S.L[m]); }
static inline bool continua(const Origen& S, const Destino& Y) {
  if (Y.M != S.N + 1) return false;
  for (int m = 1; m < S.N; m++) if (S.fr[m] && !sI(S, Y, m) && !sII(S, Y, m)) return false;
  return true;
}
// Busqueda: arma Y bloque por bloque. El conjunto usado fija el estado.
struct Buscador {
  const Origen* S; int rem[10]; int base[10]; uint32_t vis[8192]; uint32_t sello = 0;
  std::vector<char> muerto; Destino Y; std::function<void(const Destino&)> f;
  Buscador() { memset(vis, 0, sizeof vis); }
  int prep(const Origen& o) {
    S = &o; int b = 1; memset(rem, 0, sizeof rem);
    for (int c = 0; c < 10; c += 2) { if (c < 9) rem[c] = o.cnt[c]; base[c] = b; b *= rem[c] + 1; }
    rem[9] = 1; base[9] = b; b *= 2; rem[1] = 1; base[1] = b; b *= 2; rem[5] = 1; base[5] = b; b *= 2; return b;
  }
  bool dfs(int v, V L, int id) {
    if (v == S->N + 1) return true;
    if (vis[id] == sello) return false;
    vis[id] = sello;
    bool pend = S->pide(v) && !ge(S->L[v], L);
    static const int su[6] = {0, 2, 4, 6, 8, 9};
    for (int c : su) if (rem[c]) {
      V n = L + UNO[c]; if (pend && !ge(n, S->L[v])) continue;
      rem[c]--; bool r = dfs(v + 1, n, id + base[c]); rem[c]++; if (r) return true;
    }
    if (!pend) for (int c = 1; c <= 5; c += 4) if (rem[c]) {
      V n = L + UNO[c] + UNO[c + 2]; if (S->pide(v + 1) && !ge(n, S->L[v + 1])) continue;
      rem[c]--; bool r = dfs(v + 2, n, id + base[c]); rem[c]++; if (r) return true;
    }
    return false;
  }
  bool tiene(const Origen& o) { prep(o); sello++; return dfs(0, 0, 0); }
  bool todas(int v, V L, int id) {
    if (v == S->N + 1) { Destino Z = Y; Z.M = v; if (Z.h1 > Z.h2) std::swap(Z.h1, Z.h2); Z.cierra(); f(Z); return true; }
    if (muerto[id]) return false;
    bool alg = false, pend = S->pide(v) && !ge(S->L[v], L);
    static const int su[6] = {0, 2, 4, 6, 8, 9};
    for (int c : su) if (rem[c]) {
      V n = L + UNO[c]; if (pend && !ge(n, S->L[v])) continue;
      rem[c]--; Y.e[v + 1] = c; alg |= todas(v + 1, n, id + base[c]); rem[c]++;
    }
    if (!pend) for (int c = 1; c <= 5; c += 4) if (rem[c]) {
      V n = L + UNO[c] + UNO[c + 2]; if (S->pide(v + 1) && !ge(n, S->L[v + 1])) continue;
      rem[c]--; Y.e[v + 1] = c; Y.e[v + 2] = c + 2; int g1 = Y.h1, g2 = Y.h2; (c == 1 ? Y.h1 : Y.h2) = v + 1;
      alg |= todas(v + 2, n, id + base[c]); Y.h1 = g1; Y.h2 = g2; rem[c]++;
    }
    if (!alg) muerto[id] = 1;
    return alg;
  }
  void recorre(const Origen& o, std::function<void(const Destino&)> g) { int b = prep(o); muerto.assign(b, 0); f = g; todas(0, 0, 0); }
};
// Todos los origenes con K letras de mas y entre pmin y pmax parejas.
struct Enumera {
  int K, pmin, pmax; Origen o; int rem[10]; std::function<void(Origen&)> f;
  void bloque(int m, int np, int quedan) {
    if (np > pmax || np + quedan / 2 < pmin) return;
    if (!quedan) { o.N = m; o.cierra(); f(o); return; }
    for (int c = 0; c < 9; c++) if (rem[c]) {
      rem[c]--; o.s[m + 1] = c; o.fr[m + 1] = true; bloque(m + 1, np, quedan - 1);
      for (int d = c; d < 9; d++) if (rem[d] && !(c == 1 && d == 3) && !(c == 5 && d == 7)) {
        rem[d]--; o.s[m + 1] = c; o.s[m + 2] = d; o.fr[m + 1] = false; o.fr[m + 2] = true; bloque(m + 2, np + 1, quedan - 2); rem[d]++;
      }
      rem[c]++;
    }
  }
  void multi(int c, int q) {
    if (c == 8) { rem[8] = q; o.fr[0] = true; bloque(0, 0, K + 4); return; }
    for (int x = 0; x <= q; x++) { rem[c] = x; multi(c + 2, q - x); }
  }
  void corre(int k, int a, int b, std::function<void(Origen&)> g) { K = k; pmin = a; pmax = b; f = g; memset(rem, 0, sizeof rem); rem[1] = rem[3] = rem[5] = rem[7] = 1; multi(0, k); }
};
// Origen al azar con np parejas exactas: letras barajadas, bloques barajados.
static bool azar(std::mt19937_64& g, int K, int np, Origen& o) {
  int N = K + 4; if (2 * np > N) return false;
  for (;;) {
    std::vector<int> l = {1, 3, 5, 7}; for (int i = 0; i < K; i++) l.push_back(2 * int(g() % 5));
    std::shuffle(l.begin(), l.end(), g);
    std::vector<int> b(N - np, 1); for (int i = 0; i < np; i++) b[i] = 2; std::shuffle(b.begin(), b.end(), g);
    o.N = N; o.fr[0] = true; int m = 0; bool mal = false;
    for (int x : b) {
      if (x == 2) { int c = l[m], d = l[m + 1]; if (c > d) std::swap(c, d); if ((c == 1 && d == 3) || (c == 5 && d == 7)) mal = true; o.s[m + 1] = c; o.s[m + 2] = d; o.fr[m + 1] = false; o.fr[m + 2] = true; m += 2; }
      else { o.s[m + 1] = l[m]; o.fr[m + 1] = true; m++; }
    }
    if (mal) continue; o.cierra(); return true;
  }
}
