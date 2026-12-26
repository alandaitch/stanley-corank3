// nucleo.h: definiciones literales del paso abstracto (PASO_POR_CLASES.md, §1).
// Escrito por el revisor, desde el texto de la nota.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
typedef uint32_t u32;
typedef uint64_t u64;
static inline int pc(u32 x) { return __builtin_popcount(x); }

// Una disposición: bloques como máscaras. La letra i pesa i.
struct Disp { int nb; u32 b[14]; };

// Orden de Gale literal: compara las letras ordenadas, una a una.
static inline bool gale(u32 X, u32 Y) {
  while (X) {
    if (__builtin_ctz(X) > __builtin_ctz(Y)) return false;
    X &= X - 1; Y &= Y - 1;
  }
  return true;
}
// V sirve a P, con letra nueva g. Reglas (i) y (ii).
static inline bool sirve(u32 P, u32 V, int g) {
  int p = pc(P), v = pc(V);
  if (v == p) return gale(P, V);
  if (v == p + 1) return gale(V, P | (1u << g));
  return false;
}
// Y continúa a S: todo prefijo propio de S tiene un prefijo propio de Y que lo sirve.
static bool continua(const Disp& S, const Disp& Y, int g) {
  u32 pv[14]; u32 a = 0;
  for (int i = 0; i < Y.nb; i++) { a |= Y.b[i]; pv[i] = a; }
  u32 P = 0;
  for (int j = 0; j + 1 < S.nb; j++) {
    P |= S.b[j];
    bool ok = false;
    for (int i = 0; i + 1 < Y.nb && !ok; i++) ok = sirve(P, pv[i], g);
    if (!ok) return false;
  }
  return true;
}
static u64 huella(const Disp& D) { u64 s = 0; for (int i = 0; i < D.nb; i++) s += (u64)(i + 1) * D.b[i]; return s; }
static void imprime(const Disp& D, int g) {
  for (int i = 0; i < D.nb; i++) {
    if (pc(D.b[i]) == 2) printf("[");
    bool pri = true;
    for (u32 r = D.b[i]; r; r &= r - 1) {
      int x = __builtin_ctz(r);
      if (!pri) printf(" ");
      pri = false;
      if (x == g) printf("g"); else printf("%d", x);
    }
    if (pc(D.b[i]) == 2) printf("]");
    printf(i + 1 < D.nb ? " " : "");
  }
}

// Búsqueda de destinos por bloques. Poda exacta: un prefijo de S de tamaño s
// solo lo sirve un prefijo de Y de tamaño s (regla i) o s+1 (regla ii).
// Estado: V = prefijo actual de Y; fl = el prefijo de S de tamaño |V| ya está servido, o no existe.
struct Busca {
  int g = 0, ny = 0, prof = 0;
  u32 yb[40]; u32 full = 0;
  u32 pre[20]; bool need[20];
  int pila[20];
  std::vector<u32> sello; std::vector<unsigned char> val; u32 gen = 0;
  bool (*hoja)(Busca&, void*) = nullptr; void* ctx = nullptr;
  Busca() : sello(1 << 15, 0), val(1 << 15, 0) {}
  void origen(const Disp& S) {
    for (int i = 0; i < 20; i++) need[i] = false;
    u32 P = 0;
    for (int j = 0; j + 1 < S.nb; j++) { P |= S.b[j]; int s = pc(P); pre[s] = P; need[s] = true; }
    gen++;
  }
  void destino(const u32* bl, int n, int g_) {
    ny = n; g = g_; full = 0;
    for (int i = 0; i < n; i++) { yb[i] = bl[i]; full |= bl[i]; }
    gen++;
  }
  bool paso(u32 V, bool fl, u32 B, u32& W, bool& f2) const {
    int v = pc(V), d = pc(B);
    W = V | B;
    if (d == 1) {
      if (!fl && (W == full || !gale(W, pre[v] | (1u << g)))) return false;
    } else {
      if (!fl) return false;
      if (need[v + 1] && (W == full || !gale(W, pre[v + 1] | (1u << g)))) return false;
    }
    int w = v + d;
    f2 = !need[w] || (W != full && gale(pre[w], W));
    return true;
  }
  bool existe(u32 V, bool fl) {
    if (V == full) return true;
    u32 key = (V << 1) | (fl ? 1 : 0);
    if (sello[key] == gen) return val[key];
    bool res = false;
    for (int i = 0; i < ny && !res; i++) {
      u32 B = yb[i], W; bool f2;
      if (V & B) continue;
      if (!paso(V, fl, B, W, f2)) continue;
      res = existe(W, f2);
    }
    sello[key] = gen; val[key] = res;
    return res;
  }
  // Recorre todo destino que continúa al origen. La hoja devuelve true para cortar.
  bool enumera(u32 V, bool fl) {
    if (V == full) return hoja(*this, ctx);
    for (int i = 0; i < ny; i++) {
      u32 B = yb[i], W; bool f2;
      if (V & B) continue;
      if (!paso(V, fl, B, W, f2)) continue;
      if (!existe(W, f2)) continue;
      pila[prof++] = i;
      bool c = enumera(W, f2);
      prof--;
      if (c) return true;
    }
    return false;
  }
};

// Todas las disposiciones de las letras de `resto`, con a lo sumo maxp parejas.
static void todas(u32 resto, Disp& D, int parejas, int maxp, std::vector<Disp>& out) {
  if (!resto) { out.push_back(D); return; }
  for (u32 r = resto; r; r &= r - 1) {
    u32 x = r & -r;
    D.b[D.nb++] = x; todas(resto ^ x, D, parejas, maxp, out); D.nb--;
    if (parejas < maxp)
      for (u32 q = r & (r - 1); q; q &= q - 1) {
        u32 y = q & -q;
        D.b[D.nb++] = x | y; todas(resto ^ x ^ y, D, parejas + 1, maxp, out); D.nb--;
      }
  }
}
static u64 rng_s = 88172645463325252ull;
static u64 rnd() { rng_s ^= rng_s << 13; rng_s ^= rng_s >> 7; rng_s ^= rng_s << 17; return rng_s; }
