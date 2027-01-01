// Revisión independiente de la nota «El caso A del caso cruzado».
// Programa propio del revisor. Sale de las definiciones de las notas publicadas.
// No usa el control del autor ni su registro.
//
// Compilar: c++ -O2 -std=c++17 -o revisor revisor_caso_a.cpp
// Modos:
//   ./revisor autoprueba
//       compara las piezas rápidas con la definición literal en casos chicos.
//   ./revisor ejemplos
//       comprueba los ejemplos de la nota por fuerza bruta literal.
//   ./revisor recorrido c [k K [s [v [d]]]]
//       recorre el caso A con cima c. Con k y K, solo las W_{c-2} de índice ≡ k mod K.
//       s: prueba la cadena de uno de cada s pares decididos por (F6); 0 no prueba.
//       v=1: compara A_D con el programa dinámico directo de D-z.
//       d=1: verifica D->C literal en toda continuación que decide por (F6).
//   ./revisor lemaA3 c s [S o]
//       controla el Lema A3 con cima c, con definiciones literales.
//       Toma las D de la excepción de índice ≡ o mod S, y uno de cada s pares bajables.
//   ./revisor directo c s [S]
//       sin el Lema A3 ni (F6): busca una cadena de tres pasos en uno de cada s pares.
//       Toma una de cada S D de la excepción.
//   ./revisor lemaP c
//       cuentas de la parte 7 del caso cruzado y del control del Lema P, con vida literal.
//   ./revisor lemaPdp c
//       población del control del Lema P (Once puntos, §7), con vida por programa dinámico.
//   ./revisor parte7dp c
//       población de la parte 7 del caso cruzado con t=2, con vida por programa dinámico.
//
// Notación: W_{c-3}=W3, W_{c-2}=W2, W_{c-1}=W1, W_c=W0. m=c-3, n=c-2, g=c-1.

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
#include <unordered_map>
#include <unordered_set>
#include <sys/resource.h>

using std::vector;
typedef uint32_t Mask;
typedef unsigned long long u64;

static inline int pc(Mask x) { return __builtin_popcount(x); }
static double cpuSeg() {
  struct rusage ru;
  getrusage(RUSAGE_SELF, &ru);
  return ru.ru_utime.tv_sec + ru.ru_utime.tv_usec * 1e-6 + ru.ru_stime.tv_sec + ru.ru_stime.tv_usec * 1e-6;
}

// ======================= Definiciones literales =======================
// Orden de Gale: X ⪯ Y si, para todo umbral t, X tiene a lo sumo tantas letras >= t como Y.
static bool galeLit(Mask X, Mask Y) {
  for (int t = 0; t < 32; ++t) {
    Mask hi = ~((1u << t) - 1u);
    if (pc(X & hi) > pc(Y & hi)) return false;
  }
  return true;
}
// Misma definición, para letras menores que 16 (cuenta acumulada desde arriba).
static inline bool gale(Mask X, Mask Y) {
  int d = 0;
  for (int t = 15; t >= 0; --t) {
    d += (int)((Y >> t) & 1u) - (int)((X >> t) & 1u);
    if (d < 0) return false;
  }
  return true;
}
// V sirve a P con letra nueva h: (i) |V|=|P| y P⪯V, o (ii) |V|=|P|+1 y V⪯P∪{h}.
static bool sirveLit(Mask P, Mask V, int h) {
  int a = pc(P), b = pc(V);
  if (b == a && galeLit(P, V)) return true;
  if (b == a + 1 && galeLit(V, P | (1u << h))) return true;
  return false;
}
typedef vector<Mask> Disp;  // disposición: lista de bloques
// D→E: cada prefijo de D (vacío y total incluidos) tiene un prefijo de E que lo sirve.
static bool transLit(const Disp& D, const Disp& E, int h) {
  vector<Mask> pe;
  Mask acc = 0;
  pe.push_back(0);
  for (Mask b : E) { acc |= b; pe.push_back(acc); }
  Mask P = 0;
  for (size_t i = 0; i <= D.size(); ++i) {
    if (i) P |= D[i - 1];
    bool ok = false;
    for (Mask V : pe) if (sirveLit(P, V, h)) { ok = true; break; }
    if (!ok) return false;
  }
  return true;
}
// Versión con prefijos j>=1 solamente (Diez puntos, §1), para comparar.
static bool transLitSinVacio(const Disp& D, const Disp& E, int h) {
  vector<Mask> pe;
  Mask acc = 0;
  for (Mask b : E) { acc |= b; pe.push_back(acc); }
  Mask P = 0;
  for (size_t i = 0; i < D.size(); ++i) {
    P |= D[i];
    bool ok = false;
    for (Mask V : pe) if (sirveLit(P, V, h)) { ok = true; break; }
    if (!ok) return false;
  }
  return true;
}

struct Palabra { int L; int par[16]; };
static Palabra palabra(int L) { Palabra W; W.L = L; for (int i = 0; i < 16; ++i) W.par[i] = -1; return W; }
static void unir(Palabra& W, int a, int b) { W.par[a] = b; W.par[b] = a; }
static vector<Mask> bloques(const Palabra& W) {
  vector<Mask> v;
  for (int i = 0; i < W.L; ++i) {
    if (W.par[i] < 0) v.push_back(1u << i);
    else if (W.par[i] > i) v.push_back((1u << i) | (1u << W.par[i]));
  }
  return v;
}
static int nParejas(const Palabra& W) { int r = 0; for (int i = 0; i < W.L; ++i) if (W.par[i] > i) ++r; return r; }
static bool esDispDe(const Disp& D, const Palabra& W) {
  vector<Mask> a = D, b = bloques(W);
  std::sort(a.begin(), a.end());
  std::sort(b.begin(), b.end());
  return a == b;
}
static vector<Disp> todasDisp(const Palabra& W) {
  vector<Mask> b = bloques(W);
  std::sort(b.begin(), b.end());
  vector<Disp> r;
  do { r.push_back(b); } while (std::next_permutation(b.begin(), b.end()));
  return r;
}
static bool vivaLit(const Disp& D, const Palabra& Wn) {
  for (auto& C : todasDisp(Wn)) if (transLit(D, C, Wn.L - 1)) return true;
  return false;
}
static std::string txt(const Disp& D) {
  std::string s;
  for (size_t i = 0; i < D.size(); ++i) {
    if (i) s += " ";
    Mask b = D[i];
    if (pc(b) == 1) s += std::to_string(__builtin_ctz(b));
    else {
      int a = __builtin_ctz(b), c = 31 - __builtin_clz(b);
      s += "[" + std::to_string(a) + " " + std::to_string(c) + "]";
    }
  }
  return s;
}
// Compatibilidad literal: las ternas de las palabras comparten de a dos a lo sumo un punto.
// Cada palabra W_k da las ternas {a,b,k} de sus parejas.
static bool compatiblesLit(const vector<const Palabra*>& ws) {
  vector<Mask> T;
  for (const Palabra* W : ws) {
    int k = W->L;
    for (int i = 0; i < W->L; ++i) if (W->par[i] > i) T.push_back((1u << i) | (1u << W->par[i]) | (1u << k));
  }
  for (size_t i = 0; i < T.size(); ++i)
    for (size_t j = i + 1; j < T.size(); ++j)
      if (pc(T[i] & T[j]) > 1) return false;
  return true;
}
// Excepción del Lema P, literal, para D con las parejas {a1,b1},{a2,b2} de W_{c-2}.
static bool enExcepcionLit(const Disp& D, int a1, int b1, int a2, int b2) {
  int pa = -1, pb = -1;
  for (int i = 0; i < (int)D.size(); ++i) {
    if (D[i] >> a1 & 1) pa = i;
    if (D[i] >> b1 & 1) pb = i;
  }
  if (pa < 0 || pb < 0) return false;
  int lo = std::min(pa, pb), hi = std::max(pa, pb);
  for (int i = 0; i < (int)D.size(); ++i)
    for (int u = 0; u < 16; ++u)
      if ((D[i] >> u & 1) && a2 <= u && u <= b2 && !(lo < i && i < hi)) return false;
  return true;
}
// Quitar una letra z: renumera las demás sin cambiar el orden.
static inline Mask quitarLetra(Mask X, int z) {
  Mask lo = X & ((1u << z) - 1u), hi = X >> (z + 1);
  return lo | (hi << z);
}
static inline Mask ponerLetra(Mask X, int z) {  // inversa: abre el lugar z
  Mask lo = X & ((1u << z) - 1u), hi = X >> z;
  return lo | (hi << (z + 1));
}
static Palabra quitarDePalabra(const Palabra& W, int z) {
  Palabra R = palabra(W.L - 1);
  for (int i = 0; i < W.L; ++i) if (W.par[i] > i) {
    int a = i, b = W.par[i];
    if (a == z || b == z) { fprintf(stderr, "quitar una letra emparejada\n"); exit(1); }
    unir(R, a > z ? a - 1 : a, b > z ? b - 1 : b);
  }
  return R;
}

// ======================= Conjuntos de bits =======================
template <int NW> struct Bits { u64 w[NW]; };
template <int NW> static inline void bz(Bits<NW>& a) { for (int i = 0; i < NW; ++i) a.w[i] = 0; }
template <int NW> static inline bool bany(const Bits<NW>& a) { u64 r = 0; for (int i = 0; i < NW; ++i) r |= a.w[i]; return r != 0; }
template <int NW> static inline bool bt(const Bits<NW>& a, int i) { return (a.w[i >> 6] >> (i & 63)) & 1ull; }
template <int NW> static inline void bs(Bits<NW>& a, int i) { a.w[i >> 6] |= 1ull << (i & 63); }
template <int NW> static inline Bits<NW> band(const Bits<NW>& a, const Bits<NW>& b) { Bits<NW> r; for (int i = 0; i < NW; ++i) r.w[i] = a.w[i] & b.w[i]; return r; }
template <int NW> static inline Bits<NW> bor(const Bits<NW>& a, const Bits<NW>& b) { Bits<NW> r; for (int i = 0; i < NW; ++i) r.w[i] = a.w[i] | b.w[i]; return r; }
template <int NW> static inline Bits<NW> bshl(const Bits<NW>& a, int B) {
  Bits<NW> r;
  int ws = B >> 6, s = B & 63;
  for (int i = NW - 1; i >= 0; --i) {
    int j = i - ws;
    u64 v = 0;
    if (j >= 0) { v = a.w[j] << s; if (s && j > 0) v |= a.w[j - 1] >> (64 - s); }
    r.w[i] = v;
  }
  return r;
}
template <int NW> static inline Bits<NW> bshr(const Bits<NW>& a, int B) {
  Bits<NW> r;
  int ws = B >> 6, s = B & 63;
  for (int i = 0; i < NW; ++i) {
    int j = i + ws;
    u64 v = 0;
    if (j < NW) { v = a.w[j] >> s; if (s && j + 1 < NW) v |= a.w[j + 1] << (64 - s); }
    r.w[i] = v;
  }
  return r;
}
typedef Bits<4> B4;
typedef Bits<8> B8;

// ======================= Estructura de una palabra destino =======================
struct Estr {
  int L, h, nb, ns, full;
  vector<Mask> blk;
  vector<char> par;
  vector<Mask> lm;
  vector<unsigned char> sz;
  int bloqueDe[16];
};
static Estr hacerEstr(const Palabra& W) {
  Estr e;
  e.L = W.L; e.h = W.L - 1;
  e.blk = bloques(W);
  e.nb = (int)e.blk.size(); e.ns = 1 << e.nb; e.full = e.ns - 1;
  for (Mask b : e.blk) e.par.push_back(pc(b) == 2);
  for (int i = 0; i < 16; ++i) e.bloqueDe[i] = -1;
  for (int b = 0; b < e.nb; ++b) for (int u = 0; u < 16; ++u) if (e.blk[b] >> u & 1) e.bloqueDe[u] = b;
  e.lm.resize(e.ns); e.sz.resize(e.ns);
  for (int s = 0; s < e.ns; ++s) {
    Mask m = 0;
    for (int b = 0; b < e.nb; ++b) if (s >> b & 1) m |= e.blk[b];
    e.lm[s] = m; e.sz[s] = (unsigned char)pc(m);
  }
  return e;
}

// Ventana de la familia 6: W1={p,n}, W0={x,n}{y,g}{p,w}, p>x, p>y.
struct Ventana { int p, w, x, y; Mask M4; bool pw; };
static Palabra palabraW1(int c, int p) { Palabra W = palabra(c - 1); unir(W, p, c - 2); return W; }
static Palabra palabraW0(int c, const Ventana& q) {
  Palabra W = palabra(c);
  unir(W, q.x, c - 2); unir(W, q.y, c - 1); unir(W, q.p, q.w);
  return W;
}
// (F6) para una disposición C de W2, dada por la posición de bloque de cada letra.
static inline bool cumpleF6(const int* pos, const Ventana& q) {
  int P = pos[q.p], Wp = pos[q.w], X = pos[q.x], Y = pos[q.y];
  if (q.pw) {
    int mn = std::min(Wp, std::min(X, Y)), mx = std::max(Wp, std::max(X, Y));
    return P < mn || P > mx;
  }
  int lo = std::min(P, Wp), hi = std::max(P, Wp);
  return lo < X && X < hi && lo < Y && Y < hi;
}

// ======================= Motor de dos pasos: ¿C es abierta para q? =======================
struct ClaveFalla {
  int sb; B8 f0, f1;
  bool operator==(const ClaveFalla& o) const {
    if (sb != o.sb) return false;
    for (int i = 0; i < 8; ++i) if (f0.w[i] != o.f0.w[i] || f1.w[i] != o.f1.w[i]) return false;
    return true;
  }
};
struct HashFalla {
  size_t operator()(const ClaveFalla& k) const {
    u64 h = (u64)k.sb * 0x9E3779B97F4A7C15ull;
    for (int i = 0; i < 8; ++i) { h ^= k.f0.w[i] + 0x9E3779B97F4A7C15ull + (h << 6) + (h >> 2); h ^= k.f1.w[i] * 0xC2B2AE3D27D4EB4Full + (h << 6) + (h >> 2); }
    return (size_t)h;
  }
};
struct Motor2 {
  int c, n, g;
  const Estr* E1;  // W1
  const Estr* E0;  // W0
  // cadena de C
  int PSC[20]; Mask PC[20];
  vector<char> reach1, K1, nbc;
  vector<uint16_t> valid1;
  // cadena de B durante la búsqueda
  int PSB[20]; Mask PB[20];
  B8 ER[20];
  int camino[20];
  std::unordered_set<ClaveFalla, HashFalla> fallas;
  u64 nodos = 0;

  bool A1(int s) { int k = E1->sz[s]; return !PSC[k] || gale(PC[k], E1->lm[s]); }
  bool NB1(int s) { int k = E1->sz[s]; return !PSC[k - 1] || gale(E1->lm[s], PC[k - 1] | (1u << n)); }
  bool A0(int T) { int k = E0->sz[T]; return !PSB[k] || gale(PB[k], E0->lm[T]); }
  bool NB0(int T) { int k = E0->sz[T]; return !PSB[k - 1] || gale(E0->lm[T], PB[k - 1] | (1u << g)); }

  void capaE(int t) {
    B8 r; bz(r);
    for (int wi = 0; wi < 8; ++wi) {
      u64 w = ER[t - 1].w[wi];
      while (w) {
        int T = wi * 64 + __builtin_ctzll(w); w &= w - 1;
        bool a = A0(T);
        for (int e = 0; e < E0->nb; ++e) {
          if (E0->par[e] || (T >> e & 1)) continue;
          int T2 = T | (1 << e);
          if (a || NB0(T2)) bs(r, T2);
        }
      }
    }
    if (t >= 2) {
      for (int wi = 0; wi < 8; ++wi) {
        u64 w = ER[t - 2].w[wi];
        while (w) {
          int T = wi * 64 + __builtin_ctzll(w); w &= w - 1;
          if (!A0(T)) continue;
          for (int e = 0; e < E0->nb; ++e) {
            if (!E0->par[e] || (T >> e & 1)) continue;
            int T2 = T | (1 << e);
            if (NB0(T2)) bs(r, T2);
          }
        }
      }
    }
    ER[t] = r;
  }
  bool dfsB(int sb, int k, int prof) {
    ++nodos;
    if (sb == E1->full) return bt(ER[c], E0->full);
    ClaveFalla key; key.sb = sb; key.f0 = ER[k]; key.f1 = ER[k + 1];
    if (fallas.count(key)) return false;
    uint16_t vm = valid1[sb];
    for (int b = 0; b < E1->nb; ++b) {
      if (!(vm >> b & 1)) continue;
      int sb2 = sb | (1 << b);
      if (!K1[sb2]) continue;
      int tb = E1->par[b] ? 2 : 1, k2 = k + tb;
      PSB[k2] = 1; PB[k2] = E1->lm[sb2];
      if (tb == 2) PSB[k + 1] = 0;
      for (int t = k + 2; t <= k2 + 1; ++t) capaE(t);
      if (bany(ER[k2]) || bany(ER[k2 + 1])) {
        camino[prof] = b;
        if (dfsB(sb2, k2, prof + 1)) return true;
      }
    }
    fallas.insert(key);
    return false;
  }
  // Devuelve 1 si C es abierta. Si lo es, da B y E.
  int decidir(const Disp& C, Disp* Bo, Disp* Eo) {
    for (int i = 0; i < 20; ++i) { PSC[i] = 0; PC[i] = 0; }
    Mask acc = 0; PSC[0] = 1;
    for (Mask b : C) { acc |= b; PSC[pc(acc)] = 1; PC[pc(acc)] = acc; }
    int ns = E1->ns;
    reach1.assign(ns, 0); K1.assign(ns, 0); valid1.assign(ns, 0); nbc.assign(ns, -1);
    reach1[0] = 1;
    for (int s = 0; s < ns; ++s) {
      if (!reach1[s]) continue;
      bool a = A1(s);
      for (int b = 0; b < E1->nb; ++b) {
        if (s >> b & 1) continue;
        int s2 = s | (1 << b);
        if (nbc[s2] < 0) nbc[s2] = NB1(s2) ? 1 : 0;
        bool ok = E1->par[b] ? (a && nbc[s2]) : (a || nbc[s2]);
        if (ok) { valid1[s] |= (uint16_t)(1u << b); reach1[s2] = 1; }
      }
    }
    for (int s = ns - 1; s >= 0; --s) {
      if (!reach1[s]) continue;
      if (s == E1->full) { K1[s] = 1; continue; }
      for (int b = 0; b < E1->nb; ++b) if ((valid1[s] >> b & 1) && K1[s | (1 << b)]) { K1[s] = 1; break; }
    }
    if (!K1[0]) return 0;  // C no tiene continuación
    for (int i = 0; i < 20; ++i) { PSB[i] = 0; PB[i] = 0; bz(ER[i]); }
    PSB[0] = 1; PB[0] = 0;
    bs(ER[0], 0);
    capaE(1);
    fallas.clear();
    bool ok = dfsB(0, 0, 0);
    if (!ok) return 0;
    if (Bo || Eo) {
      Disp B;
      int sb = 0;
      for (int i = 0; sb != E1->full; ++i) { B.push_back(E1->blk[camino[i]]); sb |= 1 << camino[i]; }
      // E: se reconstruye hacia atrás con las capas del camino exitoso
      vector<int> est;
      int T = E0->full;
      while (T != 0) {
        bool hallado = false;
        for (int e = 0; e < E0->nb && !hallado; ++e) {
          if (!(T >> e & 1)) continue;
          int T0 = T & ~(1 << e);
          int t0 = E0->sz[T0];
          if (!bt(ER[t0], T0)) continue;
          bool val = E0->par[e] ? (A0(T0) && NB0(T)) : (A0(T0) || NB0(T));
          if (val) { est.push_back(e); T = T0; hallado = true; }
        }
        if (!hallado) { fprintf(stderr, "reconstruccion de E fallida\n"); exit(1); }
      }
      Disp E;
      for (int i = (int)est.size() - 1; i >= 0; --i) E.push_back(E0->blk[est[i]]);
      if (Bo) *Bo = B;
      if (Eo) *Eo = E;
    }
    return 1;
  }
};

// Caches de estructuras por cima.
struct CacheVentanas {
  int c;
  std::unordered_map<int, Estr*> w1;   // por p
  std::unordered_map<int, Estr*> w0;   // por (p,w,x,y)
  const Estr* E1(int p) {
    auto it = w1.find(p);
    if (it != w1.end()) return it->second;
    Estr* e = new Estr(hacerEstr(palabraW1(c, p)));
    w1[p] = e; return e;
  }
  const Estr* E0(const Ventana& q) {
    int key = ((q.p * 16 + q.w) * 16 + q.x) * 16 + q.y;
    auto it = w0.find(key);
    if (it != w0.end()) return it->second;
    Estr* e = new Estr(hacerEstr(palabraW0(c, q)));
    w0[key] = e; return e;
  }
};
// Decide con el motor y verifica la cadena hallada con la definición literal.
struct Decisor {
  int c;
  CacheVentanas cache;
  Motor2 M;
  u64 decisiones = 0, abiertas = 0, cadenasVerificadas = 0, fallasLiterales = 0;
  void init(int c_) { c = c_; cache.c = c; M.c = c; M.n = c - 2; M.g = c - 1; }
  int abierta(const Ventana& q, const Disp& C, bool verificar, Disp* Bo = nullptr, Disp* Eo = nullptr) {
    M.E1 = cache.E1(q.p);
    M.E0 = cache.E0(q);
    Disp B, E;
    int r = M.decidir(C, &B, &E);
    ++decisiones;
    if (r) {
      ++abiertas;
      if (verificar) {
        Palabra W1 = palabraW1(c, q.p), W0 = palabraW0(c, q);
        bool ok = esDispDe(B, W1) && esDispDe(E, W0) && transLit(C, B, c - 2) && transLit(B, E, c - 1);
        if (ok) ++cadenasVerificadas; else ++fallasLiterales;
      }
      if (Bo) *Bo = B;
      if (Eo) *Eo = E;
    }
    return r;
  }
};

// ======================= W_{c-2} con dos parejas separadas =======================
struct ObjW2 {
  int c, m, a1, b1, a2, b2;
  Palabra W;
  Estr E;
  B4 sizeMask[20];
  B4 noB[8];
  vector<B4> domI, domII;  // por subconjunto P de las letras 0..m-1
  vector<Ventana> ventanas;
};
static void prepararW2(ObjW2& o, int c, int a1, int b1, int a2, int b2) {
  // Sirve para dos parejas cualesquiera. Si a1<b1<a2<b2, están separadas.
  o.c = c; o.m = c - 3; o.a1 = a1; o.b1 = b1; o.a2 = a2; o.b2 = b2;
  o.W = palabra(c - 2);
  unir(o.W, a1, b1); unir(o.W, a2, b2);
  o.E = hacerEstr(o.W);
  if (o.E.ns > 256) { fprintf(stderr, "demasiados estados\n"); exit(1); }
  for (int k = 0; k < 20; ++k) bz(o.sizeMask[k]);
  for (int s = 0; s < o.E.ns; ++s) bs(o.sizeMask[o.E.sz[s]], s);
  for (int b = 0; b < o.E.nb; ++b) { bz(o.noB[b]); for (int s = 0; s < o.E.ns; ++s) if (!(s >> b & 1)) bs(o.noB[b], s); }
  int m = o.m;
  o.domI.assign(1u << m, B4());
  o.domII.assign(1u << m, B4());
  for (Mask P = 0; P < (1u << m); ++P) {
    B4 a, b; bz(a); bz(b);
    int k = pc(P);
    for (int s = 0; s < o.E.ns; ++s) {
      if (o.E.sz[s] == k && gale(P, o.E.lm[s])) bs(a, s);
      if (o.E.sz[s] == k + 1 && gale(o.E.lm[s], P | (1u << m))) bs(b, s);
    }
    o.domI[P] = a; o.domII[P] = b;
  }
  // ventanas de la familia 6 con p y x sueltas en W2
  o.ventanas.clear();
  for (int p = 0; p <= m; ++p) {
    if (o.W.par[p] >= 0) continue;
    for (int x = 0; x < p; ++x) {
      if (o.W.par[x] >= 0) continue;
      for (int y = 0; y < p; ++y) {
        if (y == x) continue;
        for (int w = 0; w <= m; ++w) {
          if (w == p || w == x || w == y) continue;
          Ventana q; q.p = p; q.w = w; q.x = x; q.y = y;
          q.M4 = (1u << p) | (1u << w) | (1u << x) | (1u << y); q.pw = p > w;
          o.ventanas.push_back(q);
        }
      }
    }
  }
}

// Programa dinámico directo: ¿D (o D-z, si zSkip>=0) tiene continuación en W2 (o W2-z)?
// Acumula las máscaras desde la lista de bloques de D. No usa hilos.
static bool vivaDP(const ObjW2& o, const Disp& D, int zSkip) {
  int bzk = zSkip >= 0 ? o.E.bloqueDe[zSkip] : -1;
  B4 aA = o.domI[0], aN = o.domII[0];
  Mask P = 0; int k = 0;
  for (Mask b : D) {
    if (zSkip >= 0 && b == (1u << zSkip)) continue;
    int tb = pc(b), k2 = k + tb;
    Mask P2 = P | b;
    if (tb == 2) { aA = bor(aA, o.sizeMask[k + 1]); aN = bor(aN, o.sizeMask[k + 2]); }
    aA = bor(aA, o.domI[P2]); aN = bor(aN, o.domII[P2]);
    P = P2; k = k2;
  }
  aA = bor(aA, o.sizeMask[k + 1]);  // el estado final no es tamaño de prefijo del origen
  int nb = o.E.nb, fin = o.E.full;
  if (bzk >= 0) fin &= ~(1 << bzk);
  B4 V[8];
  for (int b = 0; b < nb; ++b) {
    if (b == bzk) { bz(V[b]); continue; }
    B4 t = bshr(aN, 1 << b);
    V[b] = band(o.E.par[b] ? band(aA, t) : bor(aA, t), o.noB[b]);
  }
  B4 R; bz(R); bs(R, 0);
  B4 capa = R;
  for (int j = 1; j <= nb; ++j) {
    B4 nl; bz(nl);
    for (int b = 0; b < nb; ++b) { B4 x = band(capa, V[b]); if (bany(x)) nl = bor(nl, bshl(x, 1 << b)); }
    capa = nl; R = bor(R, nl);
  }
  return bt(R, fin);
}

// Todas las palabras (emparejamientos parciales) sobre L letras.
static void emparejamientos(int L, int i, Palabra& W, vector<Palabra>& out) {
  while (i < L && W.par[i] >= 0) ++i;
  if (i >= L) { out.push_back(W); return; }
  emparejamientos(L, i + 1, W, out);  // i suelta
  for (int j = i + 1; j < L; ++j) {
    if (W.par[j] >= 0) continue;
    unir(W, i, j);
    emparejamientos(L, i + 1, W, out);
    W.par[i] = -1; W.par[j] = -1;
  }
}
static bool compatW3W2(const Palabra& W3, const ObjW2& o) {
  for (int i = 0; i < W3.L; ++i) {
    int j = W3.par[i];
    if (j <= i) continue;
    if ((i == o.a1 && j == o.b1) || (i == o.a2 && j == o.b2)) return false;  // pareja común
    if (o.b2 == o.m && (i == o.a2 || j == o.a2)) return false;               // letra emparejada con m
  }
  return true;
}
// Versión general, para W2 con parejas cualesquiera.
static bool compatW3W2gen(const Palabra& W3, const ObjW2& o) {
  int pm = o.W.par[o.m];
  for (int i = 0; i < W3.L; ++i) {
    int j = W3.par[i];
    if (j <= i) continue;
    if (o.W.par[i] == j) return false;                 // pareja común
    if (pm >= 0 && (i == pm || j == pm)) return false;  // letra emparejada con m
  }
  return true;
}
static bool compatW3Ventana(const Palabra& W3, const Ventana& q, int m) {
  if (q.p < W3.L && W3.par[q.p] == q.w) return false;              // {p,w} pareja de W3
  if (q.p == m && W3.par[q.w] >= 0) return false;                   // m=p y w emparejada en W3
  if (q.w == m && W3.par[q.p] >= 0) return false;                   // m=w y p emparejada en W3
  return true;
}

// ======================= Recorrido del caso A =======================
struct Cuentas {
  u64 W2 = 0, W3 = 0, D = 0, muertas = 0, vivas = 0;
  u64 pares = 0, bajables = 0, noBajables = 0, porF6 = 0, busquedas = 0, excepciones = 0;
  u64 noBajGen = 0;
  u64 hist[10] = {0};
  u64 decisiones = 0, abiertas = 0, memo = 0, cadenas = 0, fallasLit = 0;
  u64 contC = 0;  // continuaciones generadas
  u64 f6Probados = 0, f6Abiertos = 0;
  u64 adVerif = 0, adDifiere = 0;
  u64 dcVerif = 0, dcFallas = 0;
  u64 f6dcVerif = 0, f6dcFallas = 0;     // D->C literal en las continuaciones que deciden por (F6)
  u64 enumD = 0, enumDif = 0;            // enumeración completa de continuaciones contra la literal
};

struct Recorrido {
  int c, m;
  Cuentas K;
  Decisor dec;
  ObjW2 o;
  bool validarAD = false;  // compara A_D con el programa dinámico directo de D-z
  bool validarLit = false; // compara vida y A_D con la definición literal (casos chicos)
  bool todasLasD = false;  // genera toda D, en la excepción o no (solo para validar)
  u64 litD = 0, litVidaDif = 0, litZ = 0, litADdif = 0, litDirDif = 0, hechoC = 0, hechoCfalla = 0, litExc = 0, accDif = 0;
  vector<Disp> todasC;
  u64 sF6 = 0;             // control de (F6): uno de cada sF6 pares decididos por (F6)
  bool verDC = false;      // verifica D->C literal en toda continuación que decide por (F6)
  u64 contadorF6 = 0;
  vector<Palabra> matchings;
  // por (W2,W3)
  Palabra W3;
  vector<Mask> b3;
  int nb3, idxA, idxB;
  unsigned Jmask;
  Mask cands;
  vector<int> vent;                    // índices de ventanas compatibles
  vector<vector<int>> nbCache;         // por subconjunto de cands comprimido
  vector<char> nbHecho;
  int candLet[16], nCand;
  // estado de la generación de D
  int orden3[16];
  Mask Qz[16];
  // memoria de decisiones por W2
  std::unordered_map<u64, char> memo;
  vector<u64> codigos;
  vector<int> pend;

  int comprimir(Mask A) { int r = 0; for (int i = 0; i < nCand; ++i) if (A >> candLet[i] & 1) r |= 1 << i; return r; }
  const vector<int>& nbList(Mask A) {
    int k = comprimir(A);
    if (!nbHecho[k]) {
      nbHecho[k] = 1;
      vector<int>& v = nbCache[k];
      v.clear();
      for (int qi : vent) if ((o.ventanas[qi].M4 & A) == A) v.push_back(qi);
    }
    return nbCache[k];
  }
  Disp dispD() { Disp D; for (int i = 0; i < nb3; ++i) D.push_back(b3[orden3[i]]); return D; }
  Disp dispC(u64 code) { Disp C; for (int i = 0; i < o.E.nb; ++i) C.push_back(o.E.blk[(code >> (4 * i)) & 15]); return C; }

  void procesarD(B4 accA, const B4& accNB) {
    accA = bor(accA, o.sizeMask[m + 1]);
    bool exc = true;
    if (todasLasD) exc = enExcepcionLit(dispD(), o.a1, o.b1, o.a2, o.b2);
    if (exc) K.D++;
    int nb = o.E.nb, full = o.E.full;
    B4 V[8];
    for (int b = 0; b < nb; ++b) {
      B4 t = bshr(accNB, 1 << b);
      V[b] = band(o.E.par[b] ? band(accA, t) : bor(accA, t), o.noB[b]);
    }
    B4 R; bz(R); bs(R, 0);
    B4 capa = R;
    for (int j = 1; j <= nb; ++j) {
      B4 nl; bz(nl);
      for (int b = 0; b < nb; ++b) { B4 x = band(capa, V[b]); if (bany(x)) nl = bor(nl, bshl(x, 1 << b)); }
      capa = nl; R = bor(R, nl);
      if (!bany(capa)) break;
    }
    bool viva = bt(R, full);
    if (!validarLit && !viva) { K.muertas++; return; }
    B4 Kb; bz(Kb); bs(Kb, full);
    capa = Kb;
    for (int j = nb - 1; j >= 0; --j) {
      B4 nl; bz(nl);
      for (int b = 0; b < nb; ++b) nl = bor(nl, band(bshr(capa, 1 << b), V[b]));
      capa = nl; Kb = bor(Kb, nl);
    }
    // A_D: z está en A_D si alguna continuación pone z justo después de un prefijo que sirve al prefijo de D anterior a z
    Mask AD = 0;
    for (int i = 0; i < nCand; ++i) {
      int z = candLet[i], bzk = o.E.bloqueDe[z];
      B4 t = band(band(bshr(Kb, 1 << bzk), V[bzk]), band(R, bor(o.domI[Qz[z]], o.domII[Qz[z]])));
      if (bany(t)) AD |= 1u << z;
    }
    if (validarAD || validarLit) {
      Disp Dd = dispD();
      for (int i = 0; i < nCand; ++i) {
        int z = candLet[i];
        bool d = vivaDP(o, Dd, z);
        K.adVerif++;
        if (d != (bool)(AD >> z & 1)) K.adDifiere++;
      }
    }
    if (validarLit) {
      Disp Dd = dispD();
      ++litD; if (exc) ++litExc;
      bool vl = false;
      for (auto& C : todasC) if (transLit(Dd, C, m)) { vl = true; break; }
      if (vl != viva) ++litVidaDif;
      if (vivaDP(o, Dd, -1) != viva) ++accDif;
      bool algun = false;
      for (int i = 0; i < nCand; ++i) {
        int z = candLet[i];
        ++litZ;
        Disp Dz; for (Mask b : Dd) if (b != (1u << z)) Dz.push_back(quitarLetra(b, z));
        bool l = vivaLit(Dz, quitarDePalabra(o.W, z));
        if (l != (bool)(AD >> z & 1)) ++litADdif;
        if (l != vivaDP(o, Dd, z)) ++litDirDif;
        if (l) algun = true;
      }
      if (algun) { ++hechoC; if (!vl) ++hechoCfalla; }
      if (viva) {
        // enumeración completa de continuaciones por los estados, contra la lista literal
        vector<Disp> gen;
        int st[10], nx[10], ord[10]; int d = 0; st[0] = 0; nx[0] = 0;
        while (d >= 0) {
          if (st[d] == full) { Disp C; for (int i = 0; i < d; ++i) C.push_back(o.E.blk[ord[i]]); gen.push_back(C); --d; continue; }
          bool av = false;
          while (nx[d] < nb) {
            int b = nx[d]++; int s2 = st[d] | (1 << b);
            if ((st[d] >> b & 1) || !bt(V[b], st[d]) || !bt(Kb, s2)) continue;
            ord[d] = b; st[d + 1] = s2; nx[d + 1] = 0; ++d; av = true; break;
          }
          if (!av) --d;
        }
        vector<Disp> lit;
        for (auto& C : todasC) if (transLit(Dd, C, m)) lit.push_back(C);
        std::sort(gen.begin(), gen.end()); std::sort(lit.begin(), lit.end());
        ++K.enumD; if (gen != lit) ++K.enumDif;
      }
      if (todasLasD || !exc) return;
    }
    if (!exc) return;
    if (!viva) { K.muertas++; return; }
    K.vivas++;
    K.hist[pc(AD)]++;
    u64 nW = vent.size();
    K.pares += nW;
    const vector<int>& nbl = nbList(AD);
    u64 nn = nbl.size();
    K.noBajables += nn; K.bajables += nW - nn;
    K.noBajGen += nn - nbList(cands).size();
    if (nn == 0) return;
    // Etapa (F6): recorre continuaciones hasta decidir cada ventana no bajable.
    pend.assign(nbl.begin(), nbl.end());
    codigos.clear();
    int st[10], nx[10], ord[10];
    int d = 0; st[0] = 0; nx[0] = 0;
    int pos[16];
    while (d >= 0 && !pend.empty()) {
      if (st[d] == full) {
        K.contC++;
        u64 code = 0;
        for (int i = 0; i < d; ++i) {
          code |= (u64)ord[i] << (4 * i);
          Mask b = o.E.blk[ord[i]];
          for (int u = 0; u <= m; ++u) if (b >> u & 1) pos[u] = i;
        }
        codigos.push_back(code);
        for (size_t i = 0; i < pend.size();) {
          const Ventana& q = o.ventanas[pend[i]];
          if (!cumpleF6(pos, q)) {
            K.porF6++;
            bool probar = sF6 && (contadorF6++ % sF6) == 0;
            if (verDC || probar) {
              Disp C = dispC(code);
              K.f6dcVerif++;
              if (!(esDispDe(C, o.W) && transLit(dispD(), C, m))) K.f6dcFallas++;
            }
            if (probar) {
              K.f6Probados++;
              Disp C = dispC(code);
              if (dec.abierta(q, C, true)) K.f6Abiertos++;
            }
            pend[i] = pend.back(); pend.pop_back();
          } else ++i;
        }
        --d;
        continue;
      }
      bool av = false;
      while (nx[d] < nb) {
        int b = nx[d]++;
        int s2 = st[d] | (1 << b);
        if ((st[d] >> b & 1) || !bt(V[b], st[d]) || !bt(Kb, s2)) continue;
        ord[d] = b; st[d + 1] = s2; nx[d + 1] = 0; ++d; av = true; break;
      }
      if (!av) --d;
    }
    if (pend.empty()) return;
    // Búsquedas completas: toda continuación cumple (F6) para estas ventanas.
    Disp D = dispD();
    for (int qi : pend) {
      K.busquedas++;
      const Ventana& q = o.ventanas[qi];
      bool hallada = false;
      for (u64 code : codigos) {
        u64 key = ((u64)qi << 32) | code;
        auto it = memo.find(key);
        int r;
        if (it != memo.end()) { r = it->second; K.memo++; }
        else { Disp C = dispC(code); r = dec.abierta(q, C, true); memo[key] = (char)r; }
        if (r) {
          hallada = true;
          Disp C = dispC(code);
          K.dcVerif++;
          if (!(esDispDe(C, o.W) && transLit(D, C, m))) K.dcFallas++;
          break;
        }
      }
      if (!hallada) {
        K.excepciones++;
        printf("  EXCEPCION DE TRES PASOS: W2={%d,%d}{%d,%d} D=%s q=(%d,%d,%d,%d)\n", o.a1, o.b1, o.a2, o.b2, txt(D).c_str(), q.p, q.w, q.x, q.y);
      }
    }
  }

  void dfsD(int prof, unsigned puestos, Mask P, int k, const B4& accA, const B4& accNB, int nAB, int nJ) {
    if (prof == nb3) { procesarD(accA, accNB); return; }
    for (int i = 0; i < nb3; ++i) {
      if (puestos >> i & 1) continue;
      bool esAB = (i == idxA || i == idxB);
      bool esJ = (Jmask >> i) & 1;
      if (!todasLasD && esJ && nAB != 1) continue;
      if (!todasLasD && esAB && nAB == 1 && nJ > 0) continue;
      Mask b = b3[i];
      int tb = pc(b), k2 = k + tb;
      Mask P2 = P | b;
      B4 nA = accA, nN = accNB;
      if (tb == 2) { nA = bor(nA, o.sizeMask[k + 1]); nN = bor(nN, o.sizeMask[k + 2]); }
      nA = bor(nA, o.domI[P2]); nN = bor(nN, o.domII[P2]);
      if (tb == 1) Qz[__builtin_ctz(b)] = P;
      orden3[prof] = i;
      dfsD(prof + 1, puestos | (1u << i), P2, k2, nA, nN, nAB + (esAB ? 1 : 0), nJ - (esJ ? 1 : 0));
    }
  }

  void correr(int c_, int parte, int partes) {
    c = c_; m = c - 3;
    dec.init(c);
    matchings.clear();
    Palabra W = palabra(m);
    emparejamientos(m, 0, W, matchings);
    int idxW2 = -1;
    for (int a1 = 0; a1 <= m; ++a1) for (int b1 = a1 + 1; b1 <= m; ++b1)
    for (int a2 = b1 + 1; a2 <= m; ++a2) for (int b2 = a2 + 1; b2 <= m; ++b2) {
      ++idxW2;
      if (idxW2 % partes != parte) continue;
      prepararW2(o, c, a1, b1, a2, b2);
      if (o.ventanas.empty()) continue;
      K.W2++;
      memo.clear();
      if (validarLit) todasC = todasDisp(o.W);
      for (const Palabra& w3 : matchings) {
        if (!compatW3W2(w3, o)) continue;
        vent.clear();
        for (int qi = 0; qi < (int)o.ventanas.size(); ++qi) if (compatW3Ventana(w3, o.ventanas[qi], m)) vent.push_back(qi);
        if (vent.empty()) continue;
        K.W3++;
        W3 = w3;
        b3 = bloques(W3); nb3 = (int)b3.size();
        idxA = idxB = -1; Jmask = 0;
        for (int i = 0; i < nb3; ++i) {
          if (b3[i] >> a1 & 1) idxA = i;
          if (b3[i] >> b1 & 1) idxB = i;
          for (int u = a2; u <= b2 && u < m; ++u) if (b3[i] >> u & 1) Jmask |= 1u << i;
        }
        cands = 0; nCand = 0;
        for (int z = 0; z <= m - 1; ++z) if (W3.par[z] < 0 && o.W.par[z] < 0) { cands |= 1u << z; candLet[nCand++] = z; }
        nbCache.assign(1 << nCand, vector<int>());
        nbHecho.assign(1 << nCand, 0);
        if (!todasLasD && (idxA == idxB || (Jmask >> idxA & 1) || (Jmask >> idxB & 1))) continue;
        int nJ = pc(Jmask);
        dfsD(0, 0u, 0u, 0, o.domI[0], o.domII[0], 0, nJ);
      }
    }
    K.decisiones = dec.decisiones; K.abiertas = dec.abiertas; K.cadenas = dec.cadenasVerificadas; K.fallasLit = dec.fallasLiterales;
  }
};

static void imprimirCuentas(int c, const Cuentas& K, double seg) {
  printf("c=%d W2=%llu W3=%llu D_excepcion=%llu muertas=%llu vivas=%llu\n", c, K.W2, K.W3, K.D, K.muertas, K.vivas);
  printf("c=%d pares=%llu bajables=%llu no_bajables=%llu por_F6=%llu busquedas_completas=%llu excepciones_de_tres_pasos=%llu\n",
         c, K.pares, K.bajables, K.noBajables, K.porF6, K.busquedas, K.excepciones);
  printf("c=%d no_bajables_con_letra_generica_suelta_en_W3=%llu\n", c, K.noBajGen);
  if (K.f6dcVerif) printf("c=%d D_C_literal_en_continuaciones_que_deciden_por_F6=%llu fallas=%llu\n", c, K.f6dcVerif, K.f6dcFallas);
  printf("c=%d vivas_por_|A_D|=", c);
  for (int i = 0; i < 8; ++i) printf("%s%llu", i ? "," : "", K.hist[i]);
  printf("\n");
  printf("c=%d decisiones=%llu abiertas=%llu respuestas_de_memoria=%llu cadenas_verificadas=%llu fallas_literales=%llu D_C_verificadas=%llu D_C_fallas=%llu continuaciones_generadas=%llu\n",
         c, K.decisiones, K.abiertas, K.memo, K.cadenas, K.fallasLit, K.dcVerif, K.dcFallas, K.contC);
  printf("c=%d control_F6_probados=%llu abiertos=%llu\n", c, K.f6Probados, K.f6Abiertos);
  if (K.adVerif) printf("c=%d A_D_comparadas_con_DP_directo=%llu diferencias=%llu\n", c, K.adVerif, K.adDifiere);
  printf("c=%d procesador_s=%.1f\n", c, seg);
  fflush(stdout);
}

// ======================= Autopruebas =======================
static void autoprueba() {
  printf("AUTOPRUEBA 1. Orden de Gale rapido contra literal, todas las parejas de conjuntos de 10 letras.\n");
  u64 dif = 0, tot = 0;
  for (Mask X = 0; X < 1024; ++X) for (Mask Y = 0; Y < 1024; ++Y) { ++tot; if (gale(X, Y) != galeLit(X, Y)) ++dif; }
  printf(" pares=%llu diferencias=%llu\n", tot, dif);

  printf("AUTOPRUEBA 2. Prefijo vacio y total: transicion con y sin ellos, palabras de hasta 4 letras viejas.\n");
  {
    u64 casos = 0, d2 = 0;
    for (int L = 1; L <= 4; ++L) {
      vector<Palabra> ws, wn;
      Palabra a = palabra(L); emparejamientos(L, 0, a, ws);
      Palabra b = palabra(L + 1); emparejamientos(L + 1, 0, b, wn);
      for (auto& W : ws) for (auto& Wn : wn) {
        auto DD = todasDisp(W), EE = todasDisp(Wn);
        for (auto& D : DD) for (auto& E : EE) { ++casos; if (transLit(D, E, L) != transLitSinVacio(D, E, L)) ++d2; }
      }
    }
    printf(" transiciones=%llu diferencias=%llu\n", casos, d2);
  }

  printf("AUTOPRUEBA 3. Vida de D y A_D en el camino del recorrido, contra la definicion literal.\n");
  for (int c = 8; c <= 9; ++c) {
    Recorrido* R = new Recorrido();
    R->validarLit = true;
    R->todasLasD = (c == 8);
    R->correr(c, 0, 1);
    printf(" c=%d D_vivas_con_enumeracion_comparada=%llu enumeraciones_distintas_de_la_literal=%llu\n", c, R->K.enumD, R->K.enumDif);
    printf(" c=%d D=%llu (%s; en la excepcion %llu) vida_diferencias=%llu acumulacion_diferencias=%llu letras_z=%llu A_D_hilos_vs_literal=%llu A_D_directo_vs_literal=%llu hecho_c: con_A_D_no_vacio=%llu muertas_entre_ellas=%llu\n",
           c, R->litD, c == 8 ? "toda D de toda W3 con ventana" : "solo en la excepcion", R->litExc, R->litVidaDif, R->accDif, R->litZ, R->litADdif, R->litDirDif, R->hechoC, R->hechoCfalla);
    delete R;
  }

  printf("AUTOPRUEBA 4. Motor de dos pasos contra fuerza bruta literal.\n");
  for (int c = 8; c <= 9; ++c) {
    int m = c - 3;
    u64 nq = 0, nC = 0, dif = 0, abiertasL = 0;
    int cuenta = 0;
    Decisor de; de.init(c);
    for (int a1 = 0; a1 <= m; ++a1) for (int b1 = a1 + 1; b1 <= m; ++b1)
    for (int a2 = b1 + 1; a2 <= m; ++a2) for (int b2 = a2 + 1; b2 <= m; ++b2) {
      ObjW2 o; prepararW2(o, c, a1, b1, a2, b2);
      vector<Disp> CC = todasDisp(o.W);
      for (size_t qi = 0; qi < o.ventanas.size(); ++qi) {
        // con c=9 se toma una ventana de cada 300 (la fuerza bruta literal es lenta)
        ++cuenta;
        if (c == 9 && cuenta % 300 != 1) continue;
        const Ventana& q = o.ventanas[qi];
        Palabra W1 = palabraW1(c, q.p), W0 = palabraW0(c, q);
        vector<Disp> BB = todasDisp(W1), EE = todasDisp(W0);
        vector<char> vivaB(BB.size(), 0);
        for (size_t i = 0; i < BB.size(); ++i) for (auto& E : EE) if (transLit(BB[i], E, c - 1)) { vivaB[i] = 1; break; }
        ++nq;
        for (auto& C : CC) {
          bool lit = false;
          for (size_t i = 0; i < BB.size() && !lit; ++i) if (vivaB[i] && transLit(C, BB[i], c - 2)) lit = true;
          bool mot = de.abierta(q, C, true);
          ++nC; if (lit) ++abiertasL;
          if (lit != mot) ++dif;
        }
      }
    }
    printf(" c=%d ventanas=%llu decisiones=%llu abiertas_literal=%llu diferencias=%llu cadenas_del_motor_verificadas=%llu fallas=%llu\n",
           c, nq, nC, abiertasL, dif, de.cadenasVerificadas, de.fallasLiterales);
  }

  printf("AUTOPRUEBA 5. Compatibilidad: condiciones del recorrido contra la definicion literal por ternas.\n");
  for (int c = 8; c <= 10; ++c) {
    int m = c - 3;
    vector<Palabra> mats; Palabra W = palabra(m); emparejamientos(m, 0, W, mats);
    u64 casos = 0, dif = 0;
    // todas las W2 con dos parejas separadas y toda ventana de la familia 6 sobre 0..m (sin exigir p, x sueltas)
    for (int a1 = 0; a1 <= m; ++a1) for (int b1 = a1 + 1; b1 <= m; ++b1)
    for (int a2 = b1 + 1; a2 <= m; ++a2) for (int b2 = a2 + 1; b2 <= m; ++b2) {
      ObjW2 o; prepararW2(o, c, a1, b1, a2, b2);
      for (int p = 0; p <= m; ++p) for (int x = 0; x < p; ++x) for (int y = 0; y < p; ++y) {
        if (y == x) continue;
        for (int w = 0; w <= m; ++w) {
          if (w == p || w == x || w == y) continue;
          Ventana q; q.p = p; q.w = w; q.x = x; q.y = y;
          bool ventanaOk = o.W.par[p] < 0 && o.W.par[x] < 0;
          Palabra W1 = palabraW1(c, p), W0 = palabraW0(c, q);
          for (auto& w3 : mats) {
            ++casos;
            bool rap = ventanaOk && compatW3W2(w3, o) && compatW3Ventana(w3, q, m);
            vector<const Palabra*> ws = {&w3, &o.W, &W1, &W0};
            bool lit = compatiblesLit(ws);
            if (rap != lit) ++dif;
          }
        }
      }
    }
    printf(" c=%d cuaternas=%llu diferencias=%llu\n", c, casos, dif);
  }
}

// ======================= Ejemplos de la nota =======================
static Disp leerDisp(const char* s) {
  Disp D; const char* p = s;
  while (*p) {
    if (*p == ' ') { ++p; continue; }
    if (*p == '[') { ++p; int a = strtol(p, (char**)&p, 10); int b = strtol(p, (char**)&p, 10); while (*p != ']') ++p; ++p; D.push_back((1u << a) | (1u << b)); }
    else { int a = strtol(p, (char**)&p, 10); D.push_back(1u << a); }
  }
  return D;
}
static void ejemplos() {
  printf("EJEMPLOS DE LA NOTA, por fuerza bruta literal.\n");
  // §5.1 y §5.2, c=9
  {
    int c = 9, m = 6;
    Palabra W3 = palabra(6); unir(W3, 0, 4);
    Palabra W2 = palabra(7); unir(W2, 0, 1); unir(W2, 2, 3);
    Ventana q; q.p = 6; q.w = 1; q.x = 4; q.y = 0;
    Palabra W1 = palabraW1(c, q.p), W0 = palabraW0(c, q);
    Disp D = leerDisp("1 2 3 [0 4] 5");
    vector<const Palabra*> ws = {&W3, &W2, &W1, &W0};
    bool comp = compatiblesLit(ws);
    bool exc = enExcepcionLit(D, 0, 1, 2, 3);
    bool viva = vivaLit(D, W2);
    bool suelta5 = W3.par[5] < 0 && W2.par[5] < 0 && W1.par[5] < 0 && W0.par[5] < 0;
    printf(" c=9 D=%s: disposicion=%d compatibles=%d excepcion=%d viva=%d letra5_suelta_en_las_cuatro=%d\n", txt(D).c_str(), esDispDe(D, W3), comp, exc, viva, suelta5);
    Mask AD = 0;
    for (int z = 0; z <= m - 1; ++z) {
      if (W3.par[z] >= 0 || W2.par[z] >= 0) continue;
      Disp Dz; for (Mask b : D) if (b != (1u << z)) Dz.push_back(quitarLetra(b, z));
      bool v = vivaLit(Dz, quitarDePalabra(W2, z));
      printf("  z=%d: D-z %s\n", z, v ? "viva" : "muerta");
      if (v) AD |= 1u << z;
    }
    printf("  A_D=%s ; bajable=%d\n", AD ? "no vacio" : "vacio", (AD & ~((1u << q.p) | (1u << q.w) | (1u << q.x) | (1u << q.y))) != 0);
  }
  // §5.2, c=12
  {
    int c = 12, m = 9;
    Palabra W3 = palabra(9); unir(W3, 4, 5); unir(W3, 6, 7);
    Palabra W2 = palabra(10); unir(W2, 0, 1); unir(W2, 2, 3);
    Disp D = leerDisp("[4 5] 0 2 3 1 [6 7] 8");
    bool exc = enExcepcionLit(D, 0, 1, 2, 3);
    bool viva = vivaLit(D, W2);
    printf(" c=12 D=%s: disposicion=%d excepcion=%d viva=%d compatW3W2=%d\n", txt(D).c_str(), esDispDe(D, W3), exc, viva, compatiblesLit({&W3, &W2}));
    for (int z = 0; z <= m - 1; ++z) {
      if (W3.par[z] >= 0 || W2.par[z] >= 0) continue;
      Disp Dz; for (Mask b : D) if (b != (1u << z)) Dz.push_back(quitarLetra(b, z));
      bool v = vivaLit(Dz, quitarDePalabra(W2, z));
      printf("  z=%d: D-z %s\n", z, v ? "viva" : "muerta");
    }
  }
  // §5.3, c=8
  {
    int c = 8, m = 5;
    Palabra W3 = palabra(5); unir(W3, 0, 2);
    Palabra W2 = palabra(6); unir(W2, 0, 1); unir(W2, 4, 5);
    Ventana q; q.p = 3; q.w = 0; q.x = 2; q.y = 1; q.pw = true;
    Palabra W1 = palabraW1(c, q.p), W0 = palabraW0(c, q);
    printf(" c=8: W1 tiene la pareja {%d,%d}; W0 tiene {%d,%d}{%d,%d}{%d,%d}\n", q.p, c - 2, q.x, c - 2, q.y, c - 1, q.p, q.w);
    Disp D = leerDisp("1 4 [0 2] 3");
    vector<const Palabra*> ws = {&W3, &W2, &W1, &W0};
    printf("  D=%s disposicion=%d compatibles=%d excepcion=%d\n", txt(D).c_str(), esDispDe(D, W3), compatiblesLit(ws), enExcepcionLit(D, 0, 1, 4, 5));
    auto CC = todasDisp(W2);
    for (auto& C : CC) if (transLit(D, C, m)) {
      int pos[16];
      for (int i = 0; i < (int)C.size(); ++i) for (int u = 0; u <= m; ++u) if (C[i] >> u & 1) pos[u] = i;
      auto BB = todasDisp(W1);
      bool abierta = false;
      for (auto& B : BB) { if (!transLit(C, B, c - 2)) continue; if (vivaLit(B, W0)) { abierta = true; break; } }
      printf("  continuacion C=%s cumpleF6=%d abierta=%d\n", txt(C).c_str(), cumpleF6(pos, q), abierta);
    }
    Disp B = leerDisp("0 1 2 [3 6] 4 5"), E = leerDisp("[0 3] 4 [1 7] [2 6] 5");
    for (const char* cs : {"[0 1] 2 [4 5] 3", "2 [0 1] [4 5] 3"}) {
      Disp C = leerDisp(cs);
      printf("  C=%s: D->C=%d C->B=%d B->E=%d (B de W1=%d, E de W0=%d)\n", cs, transLit(D, C, m), transLit(C, B, c - 2), transLit(B, E, c - 1), esDispDe(B, W1), esDispDe(E, W0));
    }
  }
}

// ======================= Control del Lema A3 =======================
// Para pares bajables: punto 1 con definiciones literales; punto 2 sube una cadena de D-z por un hilo de servidores.
struct ControlA3 {
  int c, m;
  u64 s;          // uno de cada s pares bajables
  u64 contador = 0;
  u64 pares = 0, letras = 0, p1ok = 0, p1falla = 0, conCadena = 0, sinCadena = 0, subidasOk = 0, subidasFalla = 0, cadenasBajasOk = 0, cadenasBajasFalla = 0;
  Decisor decBajo;  // motor en el nivel c-1
  std::unordered_map<std::string, int> memoBajo;
  void init(int c_, u64 s_) { c = c_; m = c - 3; s = s_; decBajo.init(c - 1); }
};
// Servidor de Q en la disposición E con letra nueva h: primero por (i), si no por (ii).
static int servidor(Mask Q, const Disp& E, int h, Mask* V) {
  Mask acc = 0; vector<Mask> pe; pe.push_back(0);
  for (Mask b : E) { acc |= b; pe.push_back(acc); }
  for (Mask v : pe) if (pc(v) == pc(Q) && galeLit(Q, v)) { *V = v; return 1; }
  for (Mask v : pe) if (pc(v) == pc(Q) + 1 && galeLit(v, Q | (1u << h))) { *V = v; return 2; }
  return 0;
}
static Disp insertarDespues(const Disp& E, Mask Q, int z) {
  Disp r; Mask acc = 0;
  if (Q == 0) r.push_back(1u << z);
  for (Mask b : E) { r.push_back(b); acc |= b; if (acc == Q) r.push_back(1u << z); }
  return r;
}
static void controlLemaA3(int c, u64 s, u64 sD, u64 oD) {
  printf("CONTROL DEL LEMA A3 con c=%d, las D de la excepcion con indice %llu modulo %llu y uno de cada %llu pares bajables.\n", c, oD, sD, s);
  u64 contD = 0, dProbadas = 0;
  double t0 = cpuSeg();
  ControlA3 A; A.init(c, s);
  int m = c - 3;
  vector<Palabra> mats; Palabra W = palabra(m); emparejamientos(m, 0, W, mats);
  // cache de vida literal de D-z por (W2, W3, D, z)
  for (int a1 = 0; a1 <= m; ++a1) for (int b1 = a1 + 1; b1 <= m; ++b1)
  for (int a2 = b1 + 1; a2 <= m; ++a2) for (int b2 = a2 + 1; b2 <= m; ++b2) {
    ObjW2 o; prepararW2(o, c, a1, b1, a2, b2);
    if (o.ventanas.empty()) continue;
    vector<Disp> todasC = todasDisp(o.W);
    for (auto& w3 : mats) {
      if (!compatW3W2(w3, o)) continue;
      vector<int> vent;
      for (int qi = 0; qi < (int)o.ventanas.size(); ++qi) if (compatW3Ventana(w3, o.ventanas[qi], m)) vent.push_back(qi);
      if (vent.empty()) continue;
      auto DD = todasDisp(w3);
      for (auto& D : DD) {
        if (!enExcepcionLit(D, a1, b1, a2, b2)) continue;
        if ((contD++ % sD) != oD) continue;
        ++dProbadas;
        // vida literal de D
        bool viva = false;
        for (auto& C : todasC) if (transLit(D, C, m)) { viva = true; break; }
        if (!viva) continue;
        // A_D literal
        Mask AD = 0;
        vector<Disp> Dz(16); vector<Palabra> W2z(16, palabra(1));
        for (int z = 0; z <= m - 1; ++z) {
          if (w3.par[z] >= 0 || o.W.par[z] >= 0) continue;
          Disp dz; for (Mask b : D) if (b != (1u << z)) dz.push_back(quitarLetra(b, z));
          Palabra wz = quitarDePalabra(o.W, z);
          if (vivaLit(dz, wz)) { AD |= 1u << z; Dz[z] = dz; W2z[z] = wz; }
        }
        for (int qi : vent) {
          const Ventana& q = o.ventanas[qi];
          Mask fuera = AD & ~q.M4;
          if (!fuera) continue;  // no bajable
          if ((A.contador++ % s) != 0) continue;
          A.pares++;
          Palabra W1 = palabraW1(c, q.p), W0 = palabraW0(c, q);
          // Punto 1, con toda z de A_D fuera de {p,w,x,y}
          for (int z = 0; z <= m - 1; ++z) {
            if (!(fuera >> z & 1)) continue;
            A.letras++;
            Palabra w3z = quitarDePalabra(w3, z), w2z = W2z[z], w1z = quitarDePalabra(W1, z), w0z = quitarDePalabra(W0, z);
            auto rl = [&](int u) { return u > z ? u - 1 : u; };
            int cz = c - 1, mz = cz - 3, nz = cz - 2, gz = cz - 1;
            Ventana qz; qz.p = rl(q.p); qz.w = rl(q.w); qz.x = rl(q.x); qz.y = rl(q.y);
            qz.M4 = (1u << qz.p) | (1u << qz.w) | (1u << qz.x) | (1u << qz.y); qz.pw = qz.p > qz.w;
            bool ok = true;
            vector<const Palabra*> ws = {&w3z, &w2z, &w1z, &w0z};
            ok = ok && compatiblesLit(ws);
            // familia 6
            ok = ok && nParejas(w1z) == 1 && w1z.par[qz.p] == nz;
            ok = ok && nParejas(w0z) == 3 && w0z.par[qz.x] == nz && w0z.par[qz.y] == gz && w0z.par[qz.p] == qz.w && qz.p > qz.x && qz.p > qz.y;
            // dos parejas separadas en W2-z
            int A1 = rl(a1), B1 = rl(b1), A2 = rl(a2), B2 = rl(b2);
            ok = ok && nParejas(w2z) == 2 && w2z.par[A1] == B1 && w2z.par[A2] == B2 && A1 < B1 && B1 < A2 && A2 < B2;
            ok = ok && esDispDe(Dz[z], w3z) && enExcepcionLit(Dz[z], A1, B1, A2, B2);
            ok = ok && vivaLit(Dz[z], w2z);
            ok = ok && (mz == m - 1);
            if (ok) A.p1ok++; else A.p1falla++;
          }
          // Punto 2 con la menor z de A_D fuera de {p,w,x,y}
          int z = __builtin_ctz(fuera);
          int cz = c - 1, mz = cz - 3, nz = cz - 2, gz = cz - 1;
          auto rl = [&](int u) { return u > z ? u - 1 : u; };
          Ventana qz; qz.p = rl(q.p); qz.w = rl(q.w); qz.x = rl(q.x); qz.y = rl(q.y);
          qz.M4 = (1u << qz.p) | (1u << qz.w) | (1u << qz.x) | (1u << qz.y); qz.pw = qz.p > qz.w;
          Palabra w2z = W2z[z];
          Palabra w1z = palabraW1(cz, qz.p), w0z = palabraW0(cz, qz);
          // cadena de D-z: continuaciones literales de D-z y el motor de dos pasos en el nivel c-1
          Disp Cb, Bb, Eb; bool hay = false;
          for (auto& C : todasDisp(w2z)) {
            if (!transLit(Dz[z], C, mz)) continue;
            std::string key = std::to_string(a1) + "," + std::to_string(b1) + "," + std::to_string(a2) + "," + std::to_string(b2) + "|" + std::to_string(z) + "|" +
                              std::to_string(qz.p) + "," + std::to_string(qz.w) + "," + std::to_string(qz.x) + "," + std::to_string(qz.y) + "|" + txt(C);
            auto it = A.memoBajo.find(key);
            if (it != A.memoBajo.end() && it->second == 0) continue;
            Disp B, E;
            int r = A.decBajo.abierta(qz, C, false, &B, &E);
            A.memoBajo[key] = r;
            if (r) { Cb = C; Bb = B; Eb = E; hay = true; break; }
          }
          if (!hay) { A.sinCadena++; continue; }
          A.conCadena++;
          bool bajaOk = transLit(Dz[z], Cb, mz) && transLit(Cb, Bb, nz) && transLit(Bb, Eb, gz) && esDispDe(Cb, w2z) && esDispDe(Bb, w1z) && esDispDe(Eb, w0z);
          if (bajaOk) A.cadenasBajasOk++; else A.cadenasBajasFalla++;
          // subir: rótulos de partida y z por un hilo de servidores
          auto subir = [&](const Disp& X) { Disp r; for (Mask b : X) r.push_back(ponerLetra(b, z)); return r; };
          Disp D0 = subir(Dz[z]), C0 = subir(Cb), B0 = subir(Bb), E0 = subir(Eb);
          Mask Q0 = 0;
          for (Mask b : D) { if (b == (1u << z)) break; Q0 |= b; }
          Mask Q1, Q2, Q3;
          bool hilo = servidor(Q0, C0, m, &Q1) && servidor(Q1, B0, c - 2, &Q2) && servidor(Q2, E0, c - 1, &Q3);
          bool subOk = false;
          if (hilo) {
            Disp Dd = insertarDespues(D0, Q0, z), Cc = insertarDespues(C0, Q1, z), Bc = insertarDespues(B0, Q2, z), Ec = insertarDespues(E0, Q3, z);
            subOk = Dd == D && esDispDe(Cc, o.W) && esDispDe(Bc, W1) && esDispDe(Ec, W0) &&
                    transLit(Dd, Cc, m) && transLit(Cc, Bc, c - 2) && transLit(Bc, Ec, c - 1);
          }
          if (subOk) A.subidasOk++; else A.subidasFalla++;
        }
      }
    }
  }
  printf(" c=%d D_de_la_excepcion_probadas=%llu pares_bajables_probados=%llu letras_z_probadas=%llu punto1_ok=%llu punto1_fallas=%llu\n", c, dProbadas, A.pares, A.letras, A.p1ok, A.p1falla);
  printf(" c=%d D-z_con_cadena=%llu sin_cadena=%llu cadenas_de_D-z_verificadas=%llu fallas=%llu subidas_verificadas=%llu subidas_fallidas=%llu\n",
         c, A.conCadena, A.sinCadena, A.cadenasBajasOk, A.cadenasBajasFalla, A.subidasOk, A.subidasFalla);
  printf(" c=%d procesador_s=%.1f\n", c, cpuSeg() - t0);
  fflush(stdout);
}

// ======================= Verificación directa, sin Lema A3 ni (F6) =======================
static void directo(int c, u64 s, u64 sD) {
  printf("VERIFICACION DIRECTA con c=%d, sin Lema A3 ni (F6): una de cada %llu D de la excepcion y uno de cada %llu pares, bajables o no.\n", c, sD, s);
  u64 contD = 0, dProbadas = 0;
  double t0 = cpuSeg();
  int m = c - 3;
  vector<Palabra> mats; Palabra W = palabra(m); emparejamientos(m, 0, W, mats);
  Decisor de; de.init(c);
  u64 cont = 0, probados = 0, conCadena = 0, sinCadena = 0, dcOk = 0, dcFalla = 0, memoHits = 0;
  for (int a1 = 0; a1 <= m; ++a1) for (int b1 = a1 + 1; b1 <= m; ++b1)
  for (int a2 = b1 + 1; a2 <= m; ++a2) for (int b2 = a2 + 1; b2 <= m; ++b2) {
    ObjW2 o; prepararW2(o, c, a1, b1, a2, b2);
    if (o.ventanas.empty()) continue;
    vector<Disp> todasC = todasDisp(o.W);
    std::unordered_map<u64, char> memo;
    for (auto& w3 : mats) {
      if (!compatW3W2(w3, o)) continue;
      vector<int> vent;
      for (int qi = 0; qi < (int)o.ventanas.size(); ++qi) if (compatW3Ventana(w3, o.ventanas[qi], m)) vent.push_back(qi);
      if (vent.empty()) continue;
      auto DD = todasDisp(w3);
      for (auto& D : DD) {
        if (!enExcepcionLit(D, a1, b1, a2, b2)) continue;
        if ((contD++ % sD) != 0) continue;
        ++dProbadas;
        vector<int> conts;
        for (int i = 0; i < (int)todasC.size(); ++i) if (transLit(D, todasC[i], m)) conts.push_back(i);
        if (conts.empty()) continue;
        for (int qi : vent) {
          if ((cont++ % s) != 0) continue;
          ++probados;
          const Ventana& q = o.ventanas[qi];
          bool ok = false;
          for (int ci : conts) {
            u64 key = ((u64)qi << 32) | (u64)ci;
            auto it = memo.find(key);
            int r;
            if (it != memo.end()) { r = it->second; ++memoHits; }
            else { r = de.abierta(q, todasC[ci], true); memo[key] = (char)r; }
            if (r) { ok = true; if (transLit(D, todasC[ci], m)) ++dcOk; else ++dcFalla; break; }
          }
          if (ok) ++conCadena; else { ++sinCadena; printf("  SIN CADENA: D=%s\n", txt(D).c_str()); }
        }
      }
    }
  }
  printf(" c=%d D_de_la_excepcion_probadas=%llu\n", c, dProbadas);
  printf(" c=%d pares_probados=%llu con_cadena=%llu sin_cadena=%llu decisiones=%llu abiertas=%llu respuestas_de_memoria=%llu cadenas_C_B_E_verificadas=%llu fallas=%llu D_C_verificadas=%llu fallas=%llu\n",
         c, probados, conCadena, sinCadena, de.decisiones, de.abiertas, memoHits, de.cadenasVerificadas, de.fallasLiterales, dcOk, dcFalla);
  printf(" c=%d procesador_s=%.1f\n", c, cpuSeg() - t0);
  fflush(stdout);
}

// ======================= Cuentas de la parte 7 del caso cruzado y del Lema P =======================
// Toda W2 con exactamente dos parejas (separadas o no) y alguna ventana; toda W3 compatible con W2 y con alguna ventana; toda D.
static void lemaP(int c) {
  printf("CUENTAS PUBLICADAS con c=%d: toda W2 con dos parejas, toda D.\n", c);
  double t0 = cpuSeg();
  int m = c - 3;
  vector<Palabra> mats; Palabra W = palabra(m); emparejamientos(m, 0, W, mats);
  u64 paresDW2 = 0, sinCont = 0, sinContFueraExc = 0, sinContNoSep = 0;
  u64 sepCasos = 0, sepExc = 0, sepExcVivas = 0, sepExcMuertas = 0;  // W2 separada, toda W3 compatible con W2 (sin pedir ventana)
  u64 sepCasosV = 0;
  vector<int> letras(m + 1);
  for (int i = 0; i <= m; ++i) letras[i] = i;
  // todas las W2 con exactamente dos parejas
  for (int a = 0; a <= m; ++a) for (int b = a + 1; b <= m; ++b) for (int cc = a + 1; cc <= m; ++cc) for (int d = cc + 1; d <= m; ++d) {
    if (cc == b || d == b) continue;
    // parejas {a,b} y {cc,d}, con a<cc para no repetir
    Palabra W2 = palabra(m + 1); unir(W2, a, b); unir(W2, cc, d);
    bool separadas = (b < cc) || (d < a);
    Estr E = hacerEstr(W2);
    vector<Disp> todasC = todasDisp(W2);
    // ventanas
    vector<Ventana> vs;
    for (int p = 0; p <= m; ++p) { if (W2.par[p] >= 0) continue;
      for (int x = 0; x < p; ++x) { if (W2.par[x] >= 0) continue;
        for (int y = 0; y < p; ++y) { if (y == x) continue;
          for (int w = 0; w <= m; ++w) { if (w == p || w == x || w == y) continue;
            Ventana q; q.p = p; q.w = w; q.x = x; q.y = y; vs.push_back(q); } } } }
    for (auto& w3 : mats) {
      // compatibilidad literal de W3 con W2
      bool cW2 = compatiblesLit({&w3, &W2});
      if (!cW2) continue;
      bool algunaV = false;
      for (auto& q : vs) { Palabra W1 = palabraW1(c, q.p), W0 = palabraW0(c, q); if (compatiblesLit({&w3, &W2, &W1, &W0})) { algunaV = true; break; } }
      auto DD = todasDisp(w3);
      int A1 = a, B1 = b, A2 = cc, B2 = d;
      if (separadas && d < a) { A1 = cc; B1 = d; A2 = a; B2 = b; }
      for (auto& D : DD) {
        bool viva = false;
        for (auto& C : todasC) if (transLit(D, C, m)) { viva = true; break; }
        bool exc = separadas && enExcepcionLit(D, A1, B1, A2, B2);
        if (separadas) { ++sepCasos; if (algunaV) ++sepCasosV; if (exc) { ++sepExc; if (viva) ++sepExcVivas; else ++sepExcMuertas; } }
        if (!algunaV) continue;
        ++paresDW2;
        if (!viva) { ++sinCont; if (!separadas) ++sinContNoSep; else if (!exc) ++sinContFueraExc; }
      }
    }
  }
  printf(" c=%d (parte 7 del caso cruzado, t=2) pares(D,W2)=%llu sin_continuacion=%llu ; sin continuacion con parejas no separadas=%llu ; separadas fuera de la excepcion=%llu\n",
         c, paresDW2, sinCont, sinContNoSep, sinContFueraExc);
  printf(" c=%d (control del Lema P, W2 separada, W3 compatible con W2) casos=%llu en_excepcion=%llu con_continuacion=%llu sin_continuacion=%llu ; casos con alguna ventana=%llu\n",
         c, sepCasos, sepExc, sepExcVivas, sepExcMuertas, sepCasosV);
  printf(" c=%d procesador_s=%.1f\n", c, cpuSeg() - t0);
  fflush(stdout);
}


// Población del control del Lema P (Once puntos, §7) con c dado: W2 con dos parejas separadas,
// toda W3 compatible con W2 (sin pedir ventana), toda D. Vida por el programa dinámico directo.
static void lemaPdp(int c) {
  printf("CONTROL DEL LEMA P con c=%d (W2 con dos parejas separadas, W3 compatible con W2, toda D; vida por programa dinamico).\n", c);
  double t0 = cpuSeg();
  int m = c - 3;
  vector<Palabra> mats; Palabra W = palabra(m); emparejamientos(m, 0, W, mats);
  u64 casos = 0, exc = 0, excV = 0, excM = 0, casosSinV = 0, excSinV = 0, fueraMuertas = 0;
  for (int a1 = 0; a1 <= m; ++a1) for (int b1 = a1 + 1; b1 <= m; ++b1)
  for (int a2 = b1 + 1; a2 <= m; ++a2) for (int b2 = a2 + 1; b2 <= m; ++b2) {
    ObjW2 o; prepararW2(o, c, a1, b1, a2, b2);
    for (auto& w3 : mats) {
      if (!compatW3W2(w3, o)) continue;
      bool algunaV = false;
      for (int qi = 0; qi < (int)o.ventanas.size(); ++qi) if (compatW3Ventana(w3, o.ventanas[qi], m)) { algunaV = true; break; }
      auto DD = todasDisp(w3);
      for (auto& D : DD) {
        ++casos; if (!algunaV) ++casosSinV;
        bool e = enExcepcionLit(D, a1, b1, a2, b2);
        bool v = vivaDP(o, D, -1);
        if (e) { ++exc; if (!algunaV) ++excSinV; if (v) ++excV; else ++excM; }
        else if (!v) ++fueraMuertas;
      }
    }
  }
  printf(" c=%d casos=%llu en_la_excepcion=%llu con_continuacion=%llu sin_continuacion=%llu ; fuera_de_la_excepcion_sin_continuacion=%llu\n", c, casos, exc, excV, excM, fueraMuertas);
  printf(" c=%d casos_sin_ventana_compatible=%llu de_ellos_en_la_excepcion=%llu\n", c, casosSinV, excSinV);
  printf(" c=%d procesador_s=%.1f\n", c, cpuSeg() - t0);
  fflush(stdout);
}

// Población de la parte 7 del caso cruzado con t=2: toda W2 con exactamente dos parejas (separadas o no),
// toda W3 compatible con W2 y con alguna ventana, toda D. Vida por el programa dinámico directo.
static void parte7dp(int c) {
  printf("PARTE 7 DEL CASO CRUZADO con c=%d y t=2 (vida por programa dinamico).\n", c);
  double t0 = cpuSeg();
  int m = c - 3;
  vector<Palabra> mats; Palabra W = palabra(m); emparejamientos(m, 0, W, mats);
  u64 pares = 0, sinCont = 0, sinNoSep = 0, sinSepFuera = 0, sinSepExc = 0;
  for (int a = 0; a <= m; ++a) for (int b = a + 1; b <= m; ++b) for (int cc = a + 1; cc <= m; ++cc) for (int d = cc + 1; d <= m; ++d) {
    if (cc == b || d == b) continue;
    bool sep = (b < cc);
    ObjW2 o; prepararW2(o, c, a, b, cc, d);
    if (o.ventanas.empty()) continue;
    for (auto& w3 : mats) {
      if (!compatW3W2gen(w3, o)) continue;
      bool algunaV = false;
      for (int qi = 0; qi < (int)o.ventanas.size(); ++qi) if (compatW3Ventana(w3, o.ventanas[qi], m)) { algunaV = true; break; }
      if (!algunaV) continue;
      auto DD = todasDisp(w3);
      for (auto& D : DD) {
        ++pares;
        if (vivaDP(o, D, -1)) continue;
        ++sinCont;
        if (!sep) ++sinNoSep;
        else if (enExcepcionLit(D, a, b, cc, d)) ++sinSepExc;
        else ++sinSepFuera;
      }
    }
  }
  printf(" c=%d pares(D,W2)=%llu sin_continuacion=%llu ; parejas_no_separadas=%llu separadas_fuera_de_la_excepcion=%llu separadas_en_la_excepcion=%llu\n",
         c, pares, sinCont, sinNoSep, sinSepFuera, sinSepExc);
  printf(" c=%d procesador_s=%.1f\n", c, cpuSeg() - t0);
  fflush(stdout);
}

int main(int argc, char** argv) {
  if (argc < 2) { fprintf(stderr, "uso: ver el encabezado\n"); return 1; }
  std::string modo = argv[1];
  setvbuf(stdout, nullptr, _IOLBF, 0);
  if (modo == "autoprueba") { double t0 = cpuSeg(); autoprueba(); printf("procesador_s=%.1f\n", cpuSeg() - t0); return 0; }
  if (modo == "ejemplos") { double t0 = cpuSeg(); ejemplos(); printf("procesador_s=%.1f\n", cpuSeg() - t0); return 0; }
  if (modo == "recorrido") {
    int c = atoi(argv[2]);
    int parte = argc > 4 ? atoi(argv[3]) : 0, partes = argc > 4 ? atoi(argv[4]) : 1;
    u64 sF6 = argc > 5 ? strtoull(argv[5], nullptr, 10) : 0;
    bool valAD = argc > 6 ? atoi(argv[6]) != 0 : false;
    bool verDC = argc > 7 ? atoi(argv[7]) != 0 : false;
    double t0 = cpuSeg();
    Recorrido* R = new Recorrido();
    R->sF6 = sF6; R->validarAD = valAD; R->verDC = verDC;
    R->correr(c, parte, partes);
    printf("RECORRIDO c=%d parte %d de %d (control de F6: uno de cada %llu; validar A_D: %d)\n", c, parte, partes, sF6, (int)valAD);
    imprimirCuentas(c, R->K, cpuSeg() - t0);
    return 0;
  }
  if (modo == "lemaA3") { controlLemaA3(atoi(argv[2]), strtoull(argv[3], nullptr, 10), argc > 4 ? strtoull(argv[4], nullptr, 10) : 1, argc > 5 ? strtoull(argv[5], nullptr, 10) : 0); return 0; }
  if (modo == "directo") { directo(atoi(argv[2]), strtoull(argv[3], nullptr, 10), argc > 4 ? strtoull(argv[4], nullptr, 10) : 1); return 0; }
  if (modo == "lemaP") { lemaP(atoi(argv[2])); return 0; }
  if (modo == "lemaPdp") { lemaPdp(atoi(argv[2])); return 0; }
  if (modo == "parte7dp") { parte7dp(atoi(argv[2])); return 0; }
  fprintf(stderr, "modo desconocido\n");
  return 1;
}
