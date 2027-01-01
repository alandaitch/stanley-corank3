// revisor.cpp
// Programa del revisor independiente de la nota
// «La cima en tres ternas con dos parejas en el medio».
// Sale de las definiciones de la nota y del puente (§3 y §4).
// No usa el control del autor ni su registro.
//
// Compilar: clang++ -O2 -std=c++17 -pthread -o revisor revisor.cpp
// Uso: ./revisor MODO [argumentos]
//   valida [T]          compara el método rápido con la definición literal
//   previas [T] [cmax]  repite bases publicadas: S3, S3' y caso cruzado
//   casos C I [T]       cuentas de las ventanas finales con I parejas en el medio;
//                       separación, bases de los Lemas K, K' y Q, ventanas con falla
//   c11b [T] [paso]     base de (b) con c = 11
//   testigos [T]        ventanas con testigo genérico del Lema Q
//   propj               Proposición J con c de 6 a 9
//   ejemplos [T]        ejemplos del §7, por fuerza bruta literal
//   litfallas F C [T]   relee las ventanas con falla que escribió «casos» y
//                       confirma una falla y una cadena por ventana, literal
//   kpn [T]             el Lema K' sin la hipótesis «n fuera del medio»
//   huecos [T]          §4, otras ventanas: genéricas en un mismo hueco
//   tres C I [1]        §6, tres pasos, por definición literal; 1 lista las excepciones
// T es la cantidad de hilos (4 por omisión).
// Con los mismos argumentos, la salida es la misma, salvo los tiempos.

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cstdarg>
#include <cassert>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <string>
#include <map>
#include <functional>
#include <thread>
#include <mutex>
#include <ctime>
#include <sys/resource.h>

using namespace std;
typedef uint64_t u64;
typedef uint32_t u32;

static inline int pc(u32 x) { return __builtin_popcount(x); }

// Orden de Gale. X ⪯ Y si, en todo umbral, X tiene a lo sumo tantas letras arriba como Y.
// Versión rápida: recorre los umbrales de arriba hacia abajo.
static inline bool gale(u32 X, u32 Y) {
  int cx = 0, cy = 0;
  for (int t = 15; t >= 0; --t) {
    cx += (X >> t) & 1;
    cy += (Y >> t) & 1;
    if (cx > cy) return false;
  }
  return true;
}
// Versión literal: cuenta las letras en cada umbral.
static bool gale_lit(u32 X, u32 Y) {
  for (int t = 0; t < 32; t++)
    if (pc(X >> t) > pc(Y >> t)) return false;
  return true;
}

static double cpu_seconds() {
  struct rusage ru;
  getrusage(RUSAGE_SELF, &ru);
  return ru.ru_utime.tv_sec + ru.ru_utime.tv_usec * 1e-6 + ru.ru_stime.tv_sec + ru.ru_stime.tv_usec * 1e-6;
}

// ---------------------------------------------------------------
// Conjuntos de 256 bits, indexados por subconjuntos de bloques de E.
struct S256 { u64 w[4]; };
static inline S256 z256() { S256 r; r.w[0] = r.w[1] = r.w[2] = r.w[3] = 0; return r; }
static inline S256 and256(const S256& a, const S256& b) {
  S256 r; for (int i = 0; i < 4; i++) r.w[i] = a.w[i] & b.w[i]; return r;
}
static inline void or256(S256& a, const S256& b) { for (int i = 0; i < 4; i++) a.w[i] |= b.w[i]; }
static inline bool any256(const S256& a) { return (a.w[0] | a.w[1] | a.w[2] | a.w[3]) != 0; }
static inline S256 shl256(const S256& a, int k) {
  S256 r = z256();
  int q = k >> 6, s = k & 63;
  for (int i = 3; i >= q; --i) {
    u64 v = a.w[i - q] << s;
    if (s && i - q - 1 >= 0) v |= a.w[i - q - 1] >> (64 - s);
    r.w[i] = v;
  }
  return r;
}
static inline bool test256(const S256& a, int i) { return (a.w[i >> 6] >> (i & 63)) & 1ULL; }
static inline void set256(S256& a, int i) { a.w[i >> 6] |= 1ULL << (i & 63); }

// ---------------------------------------------------------------
// Ventanas.
typedef pair<int, int> PR;
struct Win { int c; vector<PR> mid, top; };

static void gen_matchings(int N, int k, vector<vector<PR>>& out) {
  vector<PR> cur;
  vector<char> used(N, 0);
  function<void(int)> rec = [&](int start) {
    if ((int)cur.size() == k) { out.push_back(cur); return; }
    for (int a = start; a < N; a++) {
      if (used[a]) continue;
      used[a] = 1;
      for (int b = a + 1; b < N; b++) {
        if (used[b]) continue;
        used[b] = 1; cur.push_back({a, b});
        rec(a + 1);
        cur.pop_back(); used[b] = 0;
      }
      used[a] = 0;
    }
  };
  rec(0);
}
static u32 letters_of(const vector<PR>& M) {
  u32 r = 0;
  for (auto& p : M) r |= (1u << p.first) | (1u << p.second);
  return r;
}
// Compatibles: ninguna pareja de W_c es pareja de W_{c-1};
// ninguna pareja de W_c es {x, c-1} con x en una pareja de W_{c-1}.
static bool compat(int c, const vector<PR>& mid, const vector<PR>& top) {
  u32 inMid = letters_of(mid);
  for (auto& t : top) {
    for (auto& m : mid) if (t == m) return false;
    if (t.second == c - 1 && ((inMid >> t.first) & 1)) return false;
  }
  return true;
}
// Las ternas de dos palabras comparten a lo sumo un punto (versión literal de la compatibilidad).
static bool compat_lit(int c, const vector<PR>& mid, const vector<PR>& top) {
  vector<u32> T;
  for (auto& p : mid) T.push_back((1u << p.first) | (1u << p.second) | (1u << (c - 1)));
  for (auto& p : top) T.push_back((1u << p.first) | (1u << p.second) | (1u << c));
  for (size_t a = 0; a < T.size(); a++)
    for (size_t b = a + 1; b < T.size(); b++)
      if (pc(T[a] & T[b]) > 1) return false;
  return true;
}
static u32 Lset(int c, const Win& w) {  // letras z <= c-3 en una pareja del medio o de la cima
  u32 in = letters_of(w.mid) | letters_of(w.top);
  return in & ((1u << (c - 2)) - 1);
}
static void gen_windows(int c, int i, vector<Win>& out, int generics = 0) {
  vector<vector<PR>> M1, M2;
  gen_matchings(c - 1, i, M1);
  gen_matchings(c, 3, M2);
  for (auto& a : M1)
    for (auto& b : M2) {
      if (!compat(c, a, b)) continue;
      Win w{c, a, b};
      int miss = (c - 2) - pc(Lset(c, w));
      if (miss != generics) continue;
      out.push_back(w);
    }
}
static string fmt_pairs(const vector<PR>& M) {
  string s;
  for (auto& p : M) { char buf[32]; snprintf(buf, sizeof buf, "{%d,%d}", p.first, p.second); s += buf; }
  return s;
}
static bool separated(PR p, PR q) {
  return max(p.first, p.second) < min(q.first, q.second) || max(q.first, q.second) < min(p.first, p.second);
}

// Datos de la ventana que usan los lemas.
struct Cat {
  bool sepMid = false; int nTopSep = 0; int mu = -1;
  bool a = false, b = false, cc = false, d = false;
  bool nInMid = false;
  int a1, b1, a2, b2;  // parejas del medio ordenadas, si hay dos
};
static Cat categorize(const Win& w) {
  Cat k; int c = w.c;
  for (int x = 0; x < 3; x++)
    for (int y = x + 1; y < 3; y++)
      if (separated(w.top[x], w.top[y])) k.nTopSep++;
  u32 mid = letters_of(w.mid), top = letters_of(w.top);
  k.mu = mid ? 31 - __builtin_clz(mid) : -1;
  for (int z = 0; z <= c - 3; z++) if (((top >> z) & 1) && z > k.mu) k.a = true;
  for (auto& p : w.top) if (p.first > k.mu && p.second > k.mu) k.b = true;
  k.cc = (mid & top) == 0;
  int mintop = top ? __builtin_ctz(top) : 31;
  for (auto& p : w.mid) if (p.second < mintop) k.d = true;
  k.nInMid = (mid >> (c - 2)) & 1;
  if (w.mid.size() == 2) {
    k.sepMid = separated(w.mid[0], w.mid[1]);
    PR p = w.mid[0], q = w.mid[1];
    if (p.second > q.second) swap(p, q);
    k.a1 = p.first; k.b1 = p.second; k.a2 = q.first; k.b2 = q.second;
  }
  return k;
}

// ---------------------------------------------------------------
// Forma: disposiciones de W_{c-1} y subconjuntos de bloques de W_c.
// Bloques de B: 0..i-1 son parejas; el resto, sueltas.
// Bloques de E: 0..2 son parejas; el resto, sueltas.
struct Shape {
  int c, i, NB, NE, L;
  vector<array<int16_t, 16>> cut;  // cut[s]: subconjunto de bloques del prefijo de s letras, o -1
  vector<int8_t> from;             // tamaño de corte desde el que cambia respecto de la anterior
  int esz[256];
  S256 notHas[8];
};
static void build_shape(Shape& sh, int c, int i) {
  sh.c = c; sh.i = i; sh.NB = (c - 1) - i; sh.NE = c - 3; sh.L = c - 2;
  vector<int> idx(sh.NB), prev;
  iota(idx.begin(), idx.end(), 0);
  sh.cut.clear(); sh.from.clear();
  do {
    array<int16_t, 16> cut; cut.fill(-1);
    int s = 0, beta = 0; cut[0] = 0;
    for (int j = 0; j < sh.NB; j++) {
      int b = idx[j];
      beta |= 1 << b; s += (b < i ? 2 : 1); cut[s] = beta;
    }
    int fr = 0;
    if (!prev.empty()) {
      int j = 0;
      while (idx[j] == prev[j]) { fr += (idx[j] < i ? 2 : 1); j++; }
    }
    sh.cut.push_back(cut); sh.from.push_back(fr);
    prev = idx;
  } while (next_permutation(idx.begin(), idx.end()));
  for (int sg = 0; sg < (1 << sh.NE); sg++) {
    int s = 0;
    for (int b = 0; b < sh.NE; b++) if ((sg >> b) & 1) s += (b < 3 ? 2 : 1);
    sh.esz[sg] = s;
  }
  for (int b = 0; b < sh.NE; b++) {
    sh.notHas[b] = z256();
    for (int sg = 0; sg < (1 << sh.NE); sg++) if (!((sg >> b) & 1)) set256(sh.notHas[b], sg);
  }
}

// ---------------------------------------------------------------
// Cálculo por ventana.
struct Engine {
  const Shape* sh;
  Win w;
  u32 blkB[16], blkE[16];
  vector<u32> Bset, Eset;
  vector<S256> okS, okP1, okP2;
  vector<uint8_t> live;  // por disposición B: tiene continuación en W_c
  // Universo de disposiciones B para los conjuntos de bits.
  bool useAll = true;
  vector<int> uni;  // disposiciones del universo
  int nw = 0;
  vector<u64> A, X, U, LB;  // A[S], X[S], U[S]: bits sobre el universo
  vector<array<u64, 8>> Dset;  // por subconjunto de bloques de B: listas S que sirve

  void prep(const Shape& s, const Win& ww) {
    sh = &s; w = ww;
    int c = s.c, NB = s.NB, NE = s.NE;
    u32 inMid = letters_of(w.mid), inTop = letters_of(w.top);
    int k = 0;
    for (auto& p : w.mid) blkB[k++] = (1u << p.first) | (1u << p.second);
    for (int z = 0; z <= c - 2; z++) if (!((inMid >> z) & 1)) blkB[k++] = 1u << z;
    assert(k == NB);
    k = 0;
    for (auto& p : w.top) blkE[k++] = (1u << p.first) | (1u << p.second);
    for (int z = 0; z <= c - 1; z++) if (!((inTop >> z) & 1)) blkE[k++] = 1u << z;
    assert(k == NE);
    Bset.assign(1 << NB, 0);
    for (int b = 1; b < (1 << NB); b++) Bset[b] = Bset[b & (b - 1)] | blkB[__builtin_ctz(b)];
    Eset.assign(1 << NE, 0);
    for (int b = 1; b < (1 << NE); b++) Eset[b] = Eset[b & (b - 1)] | blkE[__builtin_ctz(b)];
    u32 gbit = 1u << (c - 1);
    okS.assign((size_t)(1 << NB) * NE, z256());
    okP1.assign(1 << NB, z256());
    okP2.assign((size_t)(1 << NB) * NE, z256());
    for (int beta = 0; beta < (1 << NB); beta++) {
      u32 Bs = Bset[beta]; int sz = pc(Bs);
      for (int sg = 0; sg < (1 << NE); sg++) {
        int es = s.esz[sg];
        if (es == sz) {
          u32 Es = Eset[sg];
          bool g1 = gale(Bs, Es);
          if (g1) set256(okP1[beta], sg);
          for (int b = 3; b < NE; b++)
            if (!((sg >> b) & 1))
              if (g1 || gale(Es | blkE[b], Bs | gbit)) set256(okS[(size_t)beta * NE + b], sg);
        } else if (es == sz - 1) {
          u32 Es = Eset[sg];
          for (int b = 0; b < 3; b++)
            if (!((sg >> b) & 1))
              if (gale(Es | blkE[b], Bs | gbit)) set256(okP2[(size_t)beta * NE + b], sg);
        }
      }
    }
  }

  // Programación dinámica sobre prefijos de E, para cada B. Reusa niveles entre B vecinas.
  void compute_live() {
    const Shape& s = *sh;
    int c = s.c, NE = s.NE, NP = (int)s.cut.size();
    live.assign(NP, 0);
    S256 Vs[18], Vp[18];
    int fullSig = (1 << NE) - 1;
    for (int p = 0; p < NP; p++) {
      const auto& cut = s.cut[p];
      int t = (p == 0) ? 0 : s.from[p];
      if (p == 0) {
        for (int q = 0; q <= c + 1; q++) { Vs[q] = z256(); Vp[q] = z256(); }
        set256(Vs[0], 0);
      } else {
        for (int q = t + 1; q <= c + 1; q++) Vs[q] = z256();
        for (int q = t + 2; q <= c + 1; q++) Vp[q] = z256();
      }
      for (int q = t; q < c; q++) {
        S256 V = Vs[q]; or256(V, Vp[q]);
        if (!any256(V)) continue;
        int bs = cut[q];
        for (int b = 3; b < NE; b++) {  // sueltas de E
          S256 m = and256(V, s.notHas[b]);
          if (bs >= 0) m = and256(m, okS[(size_t)bs * NE + b]);
          or256(Vs[q + 1], shl256(m, 1 << b));
        }
        if (q + 2 <= c) {  // parejas de E
          int bs1 = cut[q + 1];
          for (int b = 0; b < 3; b++) {
            S256 m = and256(V, s.notHas[b]);
            if (bs >= 0) m = and256(m, okP1[bs]);
            if (bs1 >= 0) m = and256(m, okP2[(size_t)bs1 * NE + b]);
            or256(Vp[q + 2], shl256(m, 1 << b));
          }
        }
      }
      S256 Vc = Vs[c]; or256(Vc, Vp[c]);
      live[p] = test256(Vc, fullSig);
    }
  }

  // Para cada subconjunto de bloques beta de B: las listas S servidas por ese prefijo.
  // S de tamaño |beta| con S ⪯ beta (regla i); S de tamaño |beta|-1 con beta ⪯ S+n (regla ii).
  void compute_D() {
    const Shape& s = *sh;
    int NB = s.NB, Lc = s.L;
    u32 nbit = 1u << (s.c - 2);
    Dset.assign(1 << NB, array<u64, 8>());
    for (auto& d : Dset) d.fill(0);
    for (int beta = 0; beta < (1 << NB); beta++) {
      u32 Bs = Bset[beta]; int sz = pc(Bs);
      for (u32 S = 0; S < (1u << Lc); S++) {
        int k = pc(S);
        bool ok = false;
        if (k == sz) ok = gale(S, Bs);
        else if (k == sz - 1) ok = gale(Bs, S | nbit);
        if (ok) Dset[beta][S >> 6] |= 1ULL << (S & 63);
      }
    }
  }

  void build_sets(bool all) {
    const Shape& s = *sh;
    int NP = (int)s.cut.size(), Lc = s.L, c = s.c;
    useAll = all;
    uni.clear();
    for (int p = 0; p < NP; p++) if (all || live[p]) uni.push_back(p);
    int nu = (int)uni.size();
    nw = (nu + 63) / 64; if (nw == 0) nw = 1;
    size_t NS = (size_t)1 << Lc;
    A.assign(NS * nw, 0);
    LB.assign(nw, 0);
    int nwS = (int)((NS + 63) / 64);
    for (int u = 0; u < nu; u++) {
      int p = uni[u];
      if (live[p]) LB[u >> 6] |= 1ULL << (u & 63);
      u64 al[8] = {0, 0, 0, 0, 0, 0, 0, 0};
      const auto& cut = s.cut[p];
      for (int q = 0; q <= c - 1; q++)
        if (cut[q] >= 0) { const auto& d = Dset[cut[q]]; for (int j = 0; j < nwS; j++) al[j] |= d[j]; }
      for (int j = 0; j < nwS; j++) {
        u64 x = al[j];
        while (x) {
          int bt = __builtin_ctzll(x); x &= x - 1;
          size_t S = (size_t)j * 64 + bt;
          A[S * nw + (u >> 6)] |= 1ULL << (u & 63);
        }
      }
    }
    X = A; U = A;
    size_t full = NS - 1;
    vector<u64> orA(nw), andA(nw);
    for (long S = (long)full - 1; S >= 0; --S) {
      fill(orA.begin(), orA.end(), 0);
      fill(andA.begin(), andA.end(), ~0ULL);
      for (int x = 0; x < Lc; x++)
        if (!((S >> x) & 1)) {
          size_t T = (size_t)S | (1u << x);
          for (int j = 0; j < nw; j++) { orA[j] |= X[T * nw + j]; andA[j] &= U[T * nw + j]; }
        }
      for (int j = 0; j < nw; j++) { X[S * nw + j] &= orA[j]; U[S * nw + j] &= andA[j]; }
    }
  }

  // Estado de una lista C (orden de letras), sin poda: 2 = cadena, 1 = falla, 0 = muerta.
  int eval_list(const int* C) const {
    vector<u64> cur(nw, ~0ULL);
    u32 S = 0;
    for (int j = 0; j < sh->L; j++) {
      S |= 1u << C[j];
      for (int q = 0; q < nw; q++) cur[q] &= A[(size_t)S * nw + q];
    }
    bool ch = false, co = false;
    for (int q = 0; q < nw; q++) { if (cur[q] & LB[q]) ch = true; if (cur[q]) co = true; }
    return ch ? 2 : (co ? 1 : 0);
  }
};

// ---------------------------------------------------------------
// Recorrido de todas las listas C con poda.
struct Counts {
  u64 lists = 0, chain = 0, closed = 0, fallas = 0, dead = 0;
  void add(const Counts& o) { lists += o.lists; chain += o.chain; closed += o.closed; fallas += o.fallas; dead += o.dead; }
};
struct DFS {
  const Engine* E;
  int L, nw;
  u64 fact[16];
  Counts cnt;
  int perm[16];
  vector<u64> stack;
  function<void(const int*)> onFalla;
  void enum_rest(int k, u32 S) {
    if (k == L) { onFalla(perm); return; }
    for (int x = 0; x < L; x++) if (!((S >> x) & 1)) { perm[k] = x; enum_rest(k + 1, S | (1u << x)); }
  }
  void rec(int k, u32 S, bool closed) {
    const u64* cur = &stack[(size_t)k * nw];
    const u64* Us = &E->U[(size_t)S * nw];
    const u64* Xs = &E->X[(size_t)S * nw];
    const u64* LBm = E->LB.data();
    int rem = L - k;
    if (!closed) {
      bool win = false;
      for (int q = 0; q < nw; q++) if (cur[q] & Us[q] & LBm[q]) { win = true; break; }
      if (win) { cnt.chain += fact[rem]; return; }
      bool poss = false;
      for (int q = 0; q < nw; q++) if (cur[q] & Xs[q] & LBm[q]) { poss = true; break; }
      if (!poss) closed = true;
    }
    if (closed) {
      bool allc = false;
      for (int q = 0; q < nw; q++) if (cur[q] & Us[q]) { allc = true; break; }
      if (allc) {
        cnt.fallas += fact[rem]; cnt.closed += fact[rem];
        if (onFalla) enum_rest(k, S);
        return;
      }
      bool somec = false;
      for (int q = 0; q < nw; q++) if (cur[q] & Xs[q]) { somec = true; break; }
      if (!somec) { cnt.dead += fact[rem]; cnt.closed += fact[rem]; return; }
    }
    u64* nxt = &stack[(size_t)(k + 1) * nw];
    for (int x = 0; x < L; x++)
      if (!((S >> x) & 1)) {
        const u64* Ax = &E->A[(size_t)(S | (1u << x)) * nw];
        for (int q = 0; q < nw; q++) nxt[q] = cur[q] & Ax[q];
        perm[k] = x;
        rec(k + 1, S | (1u << x), closed);
      }
  }
  void run(const Engine& eng, function<void(const int*)> cb) {
    E = &eng; L = eng.sh->L; nw = eng.nw;
    fact[0] = 1; for (int j = 1; j < 16; j++) fact[j] = fact[j - 1] * j;
    cnt = Counts(); cnt.lists = fact[L];
    stack.assign((size_t)(L + 1) * nw, 0);
    for (int q = 0; q < nw; q++) stack[q] = ~0ULL;
    onFalla = cb;
    rec(0, 0, false);
    assert(cnt.chain + cnt.closed == cnt.lists);
  }
};

// ---------------------------------------------------------------
// Definición literal: disposiciones como listas de bloques.
static bool trans_lit(const vector<u32>& D, const vector<u32>& E, int g) {
  vector<u32> PD(1, 0), PE(1, 0);
  for (u32 b : D) PD.push_back(PD.back() | b);
  for (u32 b : E) PE.push_back(PE.back() | b);
  for (u32 P : PD) {
    bool ok = false;
    for (u32 V : PE) {
      int p = pc(P), v = pc(V);
      if (v == p && gale_lit(P, V)) { ok = true; break; }
      if (v == p + 1 && gale_lit(V, P | (1u << g))) { ok = true; break; }
    }
    if (!ok) return false;
  }
  return true;
}
static vector<u32> word_blocks(int m, const vector<PR>& M) {  // bloques de W_m
  vector<u32> bl; u32 in = letters_of(M);
  for (auto& p : M) bl.push_back((1u << p.first) | (1u << p.second));
  for (int z = 0; z < m; z++) if (!((in >> z) & 1)) bl.push_back(1u << z);
  return bl;
}
static vector<vector<u32>> all_disp(const vector<u32>& bl) {
  vector<int> idx(bl.size()); iota(idx.begin(), idx.end(), 0);
  vector<vector<u32>> out;
  do { vector<u32> d; for (int j : idx) d.push_back(bl[j]); out.push_back(d); } while (next_permutation(idx.begin(), idx.end()));
  return out;
}
struct Literal {
  int c; vector<vector<u32>> Bs, Es; vector<int8_t> liveMemo;
  void init(const Win& w) {
    c = w.c;
    Bs = all_disp(word_blocks(c - 1, w.mid));
    Es = all_disp(word_blocks(c, w.top));
    liveMemo.assign(Bs.size(), -1);
  }
  bool liveB(int b) {
    if (liveMemo[b] < 0) {
      bool ok = false;
      for (auto& E : Es) if (trans_lit(Bs[b], E, c - 1)) { ok = true; break; }
      liveMemo[b] = ok;
    }
    return liveMemo[b];
  }
  // 2 = cadena, 1 = falla, 0 = muerta. C: disposición de W_{c-2} como bloques.
  int eval(const vector<u32>& C, int* nCont = nullptr) {
    bool co = false, ch = false; int nc = 0;
    for (size_t b = 0; b < Bs.size(); b++)
      if (trans_lit(C, Bs[b], c - 2)) {
        co = true; nc++;
        if (!ch && liveB(b)) { ch = true; if (!nCont) break; }
      }
    if (nCont) *nCont = nc;
    return ch ? 2 : (co ? 1 : 0);
  }
};

// ---------------------------------------------------------------
// Utilidades de salida.
static mutex outMu;
static void say(const char* fmt, ...) __attribute__((format(printf, 1, 2)));
static void say(const char* fmt, ...) {
  va_list ap; va_start(ap, fmt);
  lock_guard<mutex> lk(outMu);
  vprintf(fmt, ap); fflush(stdout);
  va_end(ap);
}
static string list_str(const int* C, int L) {
  string s;
  for (int j = 0; j < L; j++) { if (j) s += ' '; s += to_string(C[j]); }
  return s;
}

// Recorre ventanas en paralelo.
template <class F>
static void par_for(int n, int T, F f) {
  vector<thread> th;
  for (int t = 0; t < T; t++) th.emplace_back([&, t]() { for (int k = t; k < n; k += T) f(t, k); });
  for (auto& x : th) x.join();
}

// ---------------------------------------------------------------
// Modo «casos»: todas las ventanas finales con c e i dados.
struct Agg {
  u64 win = 0, winF = 0, winC = 0;
  Counts cnt;
  // por separación: [medio separado][pares separados de la cima]
  u64 sepWin[2][4] = {}, sepWinF[2][4] = {}, sepF[2][4] = {};
  // Lema K: medio no separado; índice 0..3 = (a)..(d), 4 = alguna
  u64 kWin[5] = {}, kWinF[5] = {}, kF[5] = {};
  // Lema K′: medio no separado, n fuera del medio
  u64 kpWin = 0, kpWinF = 0, kpF = 0, kpFbefore = 0;
  // Lema Q: medio separado y (dos pares separados o (b))
  u64 qWin = 0, qWinF = 0, qF = 0, qFout = 0, qWinFout = 0;
  // Muertas con medio no separado (deben ser 0 por el Lema P, punto 1).
  u64 nsWin = 0, nsDead = 0, nsClosed = 0;
  u64 sClosed = 0, sFallas = 0, sDead = 0;
  void add(const Agg& o) {
    win += o.win; winF += o.winF; winC += o.winC; cnt.add(o.cnt);
    for (int a = 0; a < 2; a++) for (int b = 0; b < 4; b++) { sepWin[a][b] += o.sepWin[a][b]; sepWinF[a][b] += o.sepWinF[a][b]; sepF[a][b] += o.sepF[a][b]; }
    for (int j = 0; j < 5; j++) { kWin[j] += o.kWin[j]; kWinF[j] += o.kWinF[j]; kF[j] += o.kF[j]; }
    kpWin += o.kpWin; kpWinF += o.kpWinF; kpF += o.kpF; kpFbefore += o.kpFbefore;
    qWin += o.qWin; qWinF += o.qWinF; qF += o.qF; qFout += o.qFout; qWinFout += o.qWinFout;
    nsWin += o.nsWin; nsDead += o.nsDead; nsClosed += o.nsClosed;
    sClosed += o.sClosed; sFallas += o.sFallas; sDead += o.sDead;
  }
};

static void mode_casos(int c, int i, int T) {
  double t0 = cpu_seconds();
  Shape sh; build_shape(sh, c, i);
  vector<Win> W; gen_windows(c, i, W);
  int n = (int)W.size();
  vector<Agg> part(T);
  vector<string> lines(n);
  par_for(n, T, [&](int t, int k) {
    const Win& w = W[k];
    Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
    Cat ct = categorize(w);
    int L = sh.L;
    u64 fBefore = 0, fOut = 0;
    DFS D;
    D.run(E, [&](const int* C) {
      int pos[16];
      for (int j = 0; j < L; j++) pos[C[j]] = j;
      if (i == 2 && !ct.nInMid) {
        int p1a = pos[w.mid[0].first], p1b = pos[w.mid[0].second], p2a = pos[w.mid[1].first], p2b = pos[w.mid[1].second];
        if (max(p1a, p1b) < min(p2a, p2b) || max(p2a, p2b) < min(p1a, p1b)) fBefore++;
      }
      if (i == 2 && ct.sepMid) {
        int lo = min(pos[ct.a1], pos[ct.b1]), hi = max(pos[ct.a1], pos[ct.b1]);
        bool inExc = true;
        for (int z = ct.a2; z <= ct.b2 && z <= c - 3; z++) if (!(pos[z] > lo && pos[z] < hi)) inExc = false;
        if (!inExc) fOut++;
      }
    });
    Agg& g = part[t];
    const Counts& q = D.cnt;
    g.win++; g.cnt.add(q);
    if (q.fallas) g.winF++;
    if (q.closed) g.winC++;
    if (i == 2) {
      int sm = ct.sepMid ? 1 : 0;
      g.sepWin[sm][ct.nTopSep]++; if (q.fallas) g.sepWinF[sm][ct.nTopSep]++; g.sepF[sm][ct.nTopSep] += q.fallas;
      if (!ct.sepMid) {
        bool cond[5] = {ct.a, ct.b, ct.cc, ct.d, ct.a || ct.b || ct.cc || ct.d};
        for (int j = 0; j < 5; j++) if (cond[j]) { g.kWin[j]++; if (q.fallas) g.kWinF[j]++; g.kF[j] += q.fallas; }
        if (!ct.nInMid) { g.kpWin++; if (q.fallas) g.kpWinF++; g.kpF += q.fallas; g.kpFbefore += fBefore; }
        g.nsWin++; g.nsDead += q.dead; g.nsClosed += q.closed;
      } else {
        if (ct.nTopSep >= 2 || ct.b) { g.qWin++; if (q.fallas) g.qWinF++; g.qF += q.fallas; g.qFout += fOut; if (fOut) g.qWinFout++; }
        g.sClosed += q.closed; g.sFallas += q.fallas; g.sDead += q.dead;
      }
    }
    if (q.fallas) {
      char buf[512];
      snprintf(buf, sizeof buf, "  ventana %s %s: fallas %llu, cerradas %llu, medio %s, pares separados arriba %d%s%s\n",
               fmt_pairs(w.mid).c_str(), fmt_pairs(w.top).c_str(), (unsigned long long)q.fallas, (unsigned long long)q.closed,
               i == 2 ? (ct.sepMid ? "separado" : "no separado") : "-", ct.nTopSep,
               (i == 2 && ct.sepMid) ? (string(", fuera de la excepción ") + to_string(fOut)).c_str() : "",
               (i == 2 && !ct.sepMid && !ct.nInMid) ? (string(", una pareja antes que la otra ") + to_string(fBefore)).c_str() : "");
      lines[k] = buf;
    }
  });
  Agg g; for (auto& p : part) g.add(p);
  say("== casos: c = %d, %d parejas en el medio, 3 arriba, ventanas finales compatibles ==\n", c, i);
  say("ventanas %llu; con falla %llu; fallas %llu; con cerradas %llu; cerradas %llu; listas %llu; con cadena %llu; muertas %llu\n",
      (unsigned long long)g.win, (unsigned long long)g.winF, (unsigned long long)g.cnt.fallas, (unsigned long long)g.winC,
      (unsigned long long)g.cnt.closed, (unsigned long long)g.cnt.lists, (unsigned long long)g.cnt.chain, (unsigned long long)g.cnt.dead);
  if (i == 2) {
    for (int sm = 0; sm < 2; sm++)
      for (int b = 0; b < 4; b++)
        say("  medio %s, pares separados arriba %d: ventanas %llu, con falla %llu, fallas %llu\n", sm ? "separado" : "no separado", b,
            (unsigned long long)g.sepWin[sm][b], (unsigned long long)g.sepWinF[sm][b], (unsigned long long)g.sepF[sm][b]);
    const char* nm[5] = {"(a)", "(b)", "(c)", "(d)", "alguna"};
    for (int j = 0; j < 5; j++)
      say("  Lema K %s, medio no separado: ventanas %llu, con falla %llu, fallas %llu\n", nm[j], (unsigned long long)g.kWin[j],
          (unsigned long long)g.kWinF[j], (unsigned long long)g.kF[j]);
    say("  Lema K', medio no separado, n fuera del medio: ventanas %llu, con falla %llu, fallas %llu, fallas con una pareja antes que la otra %llu\n",
        (unsigned long long)g.kpWin, (unsigned long long)g.kpWinF, (unsigned long long)g.kpF, (unsigned long long)g.kpFbefore);
    say("  Lema Q, medio separado y (dos pares separados arriba o (b)): ventanas %llu, con falla %llu, fallas %llu, fuera de la excepción %llu en %llu ventanas\n",
        (unsigned long long)g.qWin, (unsigned long long)g.qWinF, (unsigned long long)g.qF, (unsigned long long)g.qFout, (unsigned long long)g.qWinFout);
    say("  medio no separado: ventanas %llu, cerradas %llu, muertas %llu\n", (unsigned long long)g.nsWin, (unsigned long long)g.nsClosed, (unsigned long long)g.nsDead);
    say("  medio separado: cerradas %llu, fallas %llu, muertas %llu\n", (unsigned long long)g.sClosed, (unsigned long long)g.sFallas, (unsigned long long)g.sDead);
  }
  say("  ventanas con falla:\n");
  for (auto& s : lines) if (!s.empty()) say("%s", s.c_str());
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

// ---------------------------------------------------------------
// Modo «c11b»: base de la condición (b) con c = 11 y medio no separado.
// El universo son las B vivas. Con medio no separado toda C continúa (Lema P, punto 1).
static void mode_c11b(int T, int every) {
  double t0 = cpu_seconds();
  int c = 11;
  Shape sh; build_shape(sh, c, 2);
  vector<Win> W0; gen_windows(c, 2, W0);
  vector<Win> W;
  for (auto& w : W0) { Cat ct = categorize(w); if (!ct.sepMid && ct.b) W.push_back(w); }
  vector<Win> Wr;
  for (size_t k = 0; k < W.size(); k += every) Wr.push_back(W[k]);
  int n = (int)Wr.size();
  vector<Counts> part(T);
  vector<u64> liveTot(T, 0);
  par_for(n, T, [&](int t, int k) {
    Engine E; E.prep(sh, Wr[k]); E.compute_live(); E.compute_D(); E.build_sets(false);
    DFS D; D.run(E, nullptr);
    part[t].add(D.cnt);
    liveTot[t] += E.uni.size();
  });
  Counts g; for (auto& p : part) g.add(p);
  u64 lv = 0; for (auto x : liveTot) lv += x;
  say("== c11b: c = 11, medio no separado, condición (b) ==\n");
  say("ventanas finales compatibles con c = 11 y dos parejas en el medio: %zu\n", W0.size());
  say("ventanas con medio no separado y (b): %zu; recorridas: %d (una de cada %d)\n", W.size(), n, every);
  say("listas %llu; con cadena %llu; cerradas %llu; B vivas en total %llu\n", (unsigned long long)g.lists, (unsigned long long)g.chain,
      (unsigned long long)g.closed, (unsigned long long)lv);
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

// ---------------------------------------------------------------
// Modo «testigos»: ventanas del Lema Q con una sola letra genérica z0, a2 < z0 < b2.
static void mode_testigos(int T) {
  double t0 = cpu_seconds();
  say("== testigos: Lema Q, ventanas con una sola letra fuera de L ==\n");
  for (int c = 7; c <= 9; c++) {
    Shape sh; build_shape(sh, c, 2);
    vector<Win> W0; gen_windows(c, 2, W0, 1);
    vector<Win> W; vector<int> z0s;
    for (auto& w : W0) {
      Cat ct = categorize(w);
      if (!ct.sepMid) continue;
      if (!(ct.nTopSep >= 2 || ct.b)) continue;
      u32 Ls = Lset(c, w);
      int z0 = __builtin_ctz(~Ls & ((1u << (c - 2)) - 1));
      if (!(ct.a2 < z0 && z0 < ct.b2)) continue;
      W.push_back(w); z0s.push_back(z0);
    }
    int n = (int)W.size();
    vector<Counts> part(T);
    vector<u64> fw(T, 0), winF(T, 0);
    par_for(n, T, [&](int t, int k) {
      const Win& w = W[k]; Cat ct = categorize(w); int z0 = z0s[k];
      Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
      DFS D; int L = sh.L;
      D.run(E, [&](const int* C) {
        int pos[16]; for (int j = 0; j < L; j++) pos[C[j]] = j;
        int lo = min(pos[ct.a1], pos[ct.b1]), hi = max(pos[ct.a1], pos[ct.b1]);
        if (!(pos[z0] > lo && pos[z0] < hi)) fw[t]++;
      });
      part[t].add(D.cnt);
      if (D.cnt.fallas) winF[t]++;
    });
    Counts g; for (auto& p : part) g.add(p);
    u64 f2 = 0, wf = 0; for (int t = 0; t < T; t++) { f2 += fw[t]; wf += winF[t]; }
    say("c = %d: ventanas %d; con falla %llu; fallas %llu; fallas con z0 fuera del tramo de a1 y b1 %llu; muertas %llu; listas %llu\n", c, n,
        (unsigned long long)wf, (unsigned long long)g.fallas, (unsigned long long)f2, (unsigned long long)g.dead, (unsigned long long)g.lists);
  }
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

// ---------------------------------------------------------------
// Modo «propj»: Proposición J.
static void mode_propj() {
  double t0 = cpu_seconds();
  say("== propj: Proposición J ==\n");
  for (int c = 6; c <= 9; c++) {
    int y = c - 6, a = c - 5, b = c - 4, m = c - 3, nn = c - 2, g = c - 1;
    vector<PR> top = {{y, g}, {a, b}, {m, nn}};
    vector<vector<PR>> mids = {{{a, m}, {b, nn}}, {{a, nn}, {b, m}}};
    Shape sh; build_shape(sh, c, 2);
    for (auto& mid : mids) {
      sort(top.begin(), top.end());
      Win w{c, mid, top};
      bool cp = compat(c, mid, top) && compat_lit(c, mid, top);
      Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
      int L = sh.L;
      // recorrido sin poda: estado de cada lista
      vector<int> C(L); iota(C.begin(), C.end(), 0);
      u64 nF = 0, nPat = 0, both = 0, fNotPat = 0, patNotF = 0, chain = 0, dead = 0;
      do {
        int st = E.eval_list(C.data());
        int pos[16]; for (int j = 0; j < L; j++) pos[C[j]] = j;
        int py = pos[y], mn = min({pos[a], pos[b], pos[m]}), mx = max({pos[a], pos[b], pos[m]});
        bool pat = (py > mn && py < mx);
        if (st == 1) nF++; if (st == 2) chain++; if (st == 0) dead++;
        if (pat) nPat++;
        if (pat && st == 1) both++;
        if (st == 1 && !pat) fNotPat++;
        if (pat && st != 1) patNotF++;
      } while (next_permutation(C.begin(), C.end()));
      DFS D; D.run(E, nullptr);
      say("c = %d, medio %s, cima %s, compatibles %s: fallas %llu, listas del enunciado %llu, en ambas %llu, falla fuera del enunciado %llu, enunciado sin falla %llu, con cadena %llu, muertas %llu; recorrido con poda: fallas %llu\n",
          c, fmt_pairs(mid).c_str(), fmt_pairs(top).c_str(), cp ? "sí" : "no", (unsigned long long)nF, (unsigned long long)nPat,
          (unsigned long long)both, (unsigned long long)fNotPat, (unsigned long long)patNotF, (unsigned long long)chain, (unsigned long long)dead,
          (unsigned long long)D.cnt.fallas);
      if (c == 6) {  // c = 6 también con la definición literal
        Literal Lt; Lt.init(w);
        vector<int> C2(L); iota(C2.begin(), C2.end(), 0);
        u64 disc = 0;
        do {
          vector<u32> Cb; for (int x : C2) Cb.push_back(1u << x);
          if (Lt.eval(Cb) != E.eval_list(C2.data())) disc++;
        } while (next_permutation(C2.begin(), C2.end()));
        say("  c = 6, comparación con la definición literal: %llu discrepancias\n", (unsigned long long)disc);
      }
    }
  }
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

// ---------------------------------------------------------------
// Modo «ejemplos»: ejemplos de la nota con la definición literal.
static void example(int c, vector<PR> mid, vector<PR> top, vector<int> Cl, const char* name) {
  sort(mid.begin(), mid.end()); sort(top.begin(), top.end());
  Win w{c, mid, top};
  Literal Lt; Lt.init(w);
  vector<u32> Cb; for (int x : Cl) Cb.push_back(1u << x);
  // continuaciones de C y cuántas siguen
  int nCont = 0, nFollow = 0;
  for (size_t b = 0; b < Lt.Bs.size(); b++)
    if (trans_lit(Cb, Lt.Bs[b], c - 2)) { nCont++; if (Lt.liveB(b)) nFollow++; }
  Cat ct = categorize(w);
  int pos[16]; for (size_t j = 0; j < Cl.size(); j++) pos[Cl[j]] = j;
  bool inExc = true;
  if (ct.sepMid) {
    int lo = min(pos[ct.a1], pos[ct.b1]), hi = max(pos[ct.a1], pos[ct.b1]);
    for (int z = ct.a2; z <= ct.b2 && z <= c - 3; z++) if (!(pos[z] > lo && pos[z] < hi)) inExc = false;
  }
  // con el método rápido
  Shape sh; build_shape(sh, c, (int)mid.size());
  Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
  int st = E.eval_list(Cl.data());
  say("%s: c = %d, medio %s, cima %s, C = %s; compatibles %s; medio separado %s; en la excepción %s; pares separados arriba %d; (b) %s\n", name, c,
      fmt_pairs(mid).c_str(), fmt_pairs(top).c_str(), list_str(Cl.data(), Cl.size()).c_str(), compat_lit(c, mid, top) ? "sí" : "no",
      ct.sepMid ? "sí" : "no", ct.sepMid ? (inExc ? "sí" : "no") : "-", ct.nTopSep, ct.b ? "sí" : "no");
  say("  literal: %d continuaciones de C en W_%d; %d de ellas siguen a W_%d. Método rápido: %s\n", nCont, c - 1, nFollow, c,
      st == 2 ? "cadena" : (st == 1 ? "falla" : "muerta"));
}

static void mode_ejemplos(int T) {
  double t0 = cpu_seconds();
  say("== ejemplos: definición literal ==\n");
  example(10, {{0, 6}, {7, 8}}, {{0, 1}, {2, 3}, {4, 5}}, {1, 2, 7, 0, 3, 4, 5, 6}, "§7, primer ejemplo");
  example(10, {{0, 4}, {5, 6}}, {{0, 1}, {2, 3}, {7, 8}}, {0, 2, 5, 6, 3, 4, 1, 7}, "§7, segundo ejemplo");
  // §7, cuarto punto: W_{c-1} = {a,b}{c-3,c-2}, W_c = {w,c-3}{x,c-2}{y,c-1}; listas con c-3 al final.
  for (int c = 6; c <= 7; c++) {
    Shape sh; build_shape(sh, c, 2);
    u64 nWin = 0, nList = 0, nChain = 0, nF = 0, nDead = 0, litDisc = 0;
    int p = c - 3;
    for (int wv = 0; wv <= c - 4; wv++)
      for (int xv = 0; xv <= c - 4; xv++)
        for (int yv = 0; yv <= c - 4; yv++) {
          if (wv == xv || wv == yv || xv == yv) continue;
          for (int av = 0; av <= c - 4; av++)
            for (int bv = av + 1; bv <= c - 4; bv++) {
              vector<PR> mid = {{av, bv}, {c - 3, c - 2}};
              vector<PR> top = {{wv, c - 3}, {xv, c - 2}, {yv, c - 1}};
              sort(mid.begin(), mid.end()); sort(top.begin(), top.end());
              if (!compat(c, mid, top)) continue;
              nWin++;
              Win w{c, mid, top};
              Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
              Literal Lt; if (c == 6) Lt.init(w);
              vector<int> rest; for (int z = 0; z <= c - 4; z++) rest.push_back(z);
              do {
                vector<int> Cl = rest; Cl.push_back(p);
                int st = E.eval_list(Cl.data());
                nList++; if (st == 2) nChain++; else if (st == 1) nF++; else nDead++;
                if (c == 6) { vector<u32> Cb; for (int x : Cl) Cb.push_back(1u << x); if (Lt.eval(Cb) != st) litDisc++; }
              } while (next_permutation(rest.begin(), rest.end()));
            }
        }
    say("§7, cuarto punto, c = %d: ventanas %llu; listas con %d al final %llu; con cadena %llu; fallas %llu; muertas %llu%s\n", c,
        (unsigned long long)nWin, p, (unsigned long long)nList, (unsigned long long)nChain, (unsigned long long)nF, (unsigned long long)nDead,
        c == 6 ? (string("; discrepancias con la definición literal ") + to_string(litDisc)).c_str() : "");
  }
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

// ---------------------------------------------------------------
// Modo «valida»: método rápido contra la definición literal.
static void validate_windows(int c, int i, int every, int T, int listEvery) {
  Shape sh; build_shape(sh, c, i);
  vector<Win> W0; gen_windows(c, i, W0);
  vector<Win> W; for (size_t k = 0; k < W0.size(); k += every) W.push_back(W0[k]);
  int n = (int)W.size();
  vector<u64> nLists(T, 0), disc(T, 0), discLive(T, 0), nB(T, 0), dfsDisc(T, 0), compDisc(T, 0);
  par_for(n, T, [&](int t, int k) {
    const Win& w = W[k];
    if (compat(c, w.mid, w.top) != compat_lit(c, w.mid, w.top)) compDisc[t]++;
    Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
    Literal Lt; Lt.init(w);
    // Las B del método rápido y las del literal se enumeran en el mismo orden de bloques.
    for (size_t b = 0; b < Lt.Bs.size(); b++) { nB[t]++; if ((bool)E.live[b] != Lt.liveB(b)) discLive[t]++; }
    int L = sh.L; vector<int> C(L); iota(C.begin(), C.end(), 0);
    Counts byEval; long idx = 0;
    do {
      int st = E.eval_list(C.data());
      byEval.lists++; if (st == 2) byEval.chain++; else if (st == 1) byEval.fallas++; else byEval.dead++;
      if (idx++ % listEvery == 0) {
        vector<u32> Cb; for (int x : C) Cb.push_back(1u << x);
        nLists[t]++;
        if (Lt.eval(Cb) != st) disc[t]++;
      }
    } while (next_permutation(C.begin(), C.end()));
    DFS D; D.run(E, nullptr);
    if (D.cnt.chain != byEval.chain || D.cnt.fallas != byEval.fallas || D.cnt.dead != byEval.dead) dfsDisc[t]++;
  });
  u64 a = 0, b = 0, cL = 0, nb = 0, dd = 0, cd = 0;
  for (int t = 0; t < T; t++) { a += nLists[t]; b += disc[t]; cL += discLive[t]; nb += nB[t]; dd += dfsDisc[t]; cd += compDisc[t]; }
  say("valida c = %d, %d parejas en el medio: ventanas %d (una de cada %d de %zu); B comparadas %llu, discrepancias de continuación de B %llu; "
      "listas comparadas %llu, discrepancias %llu; ventanas donde la poda difiere del recorrido sin poda %llu; discrepancias de compatibilidad %llu\n",
      c, i, n, every, W0.size(), (unsigned long long)nb, (unsigned long long)cL, (unsigned long long)a, (unsigned long long)b,
      (unsigned long long)dd, (unsigned long long)cd);
}

// Con c = 9 y 10: B al azar contra la definición literal, y pares (C, B) al azar.
static void validate_random(int c, int i, int nWin, int nBper, int nPairs, unsigned seed) {
  Shape sh; build_shape(sh, c, i);
  vector<Win> W0; gen_windows(c, i, W0);
  srand(seed);
  u64 discL = 0, nbL = 0, discP = 0, nP = 0, discE = 0, nE = 0;
  for (int r = 0; r < nWin; r++) {
    const Win& w = W0[rand() % W0.size()];
    Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
    vector<u32> Bbl = word_blocks(c - 1, w.mid), Ebl = word_blocks(c, w.top);
    vector<vector<u32>> Es = all_disp(Ebl);
    // B: la disposición número p del método rápido sigue el orden de next_permutation de los bloques.
    vector<vector<u32>> Bs = all_disp(Bbl);
    for (int q = 0; q < nBper; q++) {
      int p = rand() % Bs.size();
      bool lit = false; for (auto& Ed : Es) if (trans_lit(Bs[p], Ed, c - 1)) { lit = true; break; }
      nbL++; if (lit != (bool)E.live[p]) discL++;
    }
    // pares (C, B): C → B literal contra la tabla A.
    int L = sh.L;
    for (int q = 0; q < nPairs; q++) {
      vector<int> C(L); iota(C.begin(), C.end(), 0);
      for (int j = L - 1; j > 0; j--) swap(C[j], C[rand() % (j + 1)]);
      int p = rand() % Bs.size();
      vector<u32> Cb; for (int x : C) Cb.push_back(1u << x);
      bool lit = trans_lit(Cb, Bs[p], c - 2);
      bool fast = true; u32 S = 0;
      int u = p;  // universo completo: índice igual a p
      for (int j = 0; j < L; j++) { S |= 1u << C[j]; if (!((E.A[(size_t)S * E.nw + (u >> 6)] >> (u & 63)) & 1)) fast = false; }
      nP++; if (lit != fast) discP++;
    }
    // listas al azar: estado completo, literal contra rápido
    for (int q = 0; q < 3; q++) {
      vector<int> C(L); iota(C.begin(), C.end(), 0);
      for (int j = L - 1; j > 0; j--) swap(C[j], C[rand() % (j + 1)]);
      int st = E.eval_list(C.data());
      // literal: buscar B con C → B y B viva, con corte temprano
      vector<u32> Cb; for (int x : C) Cb.push_back(1u << x);
      int lit = 0;
      for (size_t p = 0; p < Bs.size(); p++)
        if (trans_lit(Cb, Bs[p], c - 2)) {
          if (lit < 1) lit = 1;
          bool lv = false; for (auto& Ed : Es) if (trans_lit(Bs[p], Ed, c - 1)) { lv = true; break; }
          if (lv) { lit = 2; break; }
        }
      nE++; if (lit != st) discE++;
    }
  }
  say("valida al azar c = %d, %d parejas en el medio: %d ventanas; B %llu, discrepancias %llu; pares (C,B) %llu, discrepancias %llu; listas %llu, discrepancias %llu\n",
      c, i, nWin, (unsigned long long)nbL, (unsigned long long)discL, (unsigned long long)nP, (unsigned long long)discP, (unsigned long long)nE,
      (unsigned long long)discE);
}

// Listas al azar en ventanas al azar: estado literal contra estado rápido.
// Con soloKb, solo ventanas con medio no separado y (b); el universo son las B vivas.
static void validate_lists(int c, int nWin, int nLists, int nBper, unsigned seed, bool soloKb, int T) {
  Shape sh; build_shape(sh, c, 2);
  vector<Win> W0; gen_windows(c, 2, W0);
  vector<Win> W;
  for (auto& w : W0) { Cat ct = categorize(w); if (!soloKb || (!ct.sepMid && ct.b)) W.push_back(w); }
  vector<int> pick(nWin);
  srand(seed);
  for (int r = 0; r < nWin; r++) pick[r] = rand() % W.size();
  vector<u64> nl(T, 0), dl(T, 0), nb(T, 0), db(T, 0), st2(T, 0);
  par_for(nWin, T, [&](int t, int r) {
    const Win& w = W[pick[r]];
    unsigned sd = seed * 1000 + r;
    Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(!soloKb);
    vector<vector<u32>> Bs = all_disp(word_blocks(c - 1, w.mid)), Es = all_disp(word_blocks(c, w.top));
    for (int q = 0; q < nBper; q++) {
      int p = rand_r(&sd) % Bs.size();
      bool lit = false; for (auto& Ed : Es) if (trans_lit(Bs[p], Ed, c - 1)) { lit = true; break; }
      nb[t]++; if (lit != (bool)E.live[p]) db[t]++;
    }
    int L = sh.L;
    for (int q = 0; q < nLists; q++) {
      vector<int> C(L); iota(C.begin(), C.end(), 0);
      for (int j = L - 1; j > 0; j--) swap(C[j], C[rand_r(&sd) % (j + 1)]);
      int st = E.eval_list(C.data());
      if (soloKb && st != 2) st = 0;  // universo de B vivas: sin cadena no distingue falla de muerta
      vector<u32> Cb; for (int x : C) Cb.push_back(1u << x);
      int lit = 0;
      for (size_t p = 0; p < Bs.size(); p++)
        if (trans_lit(Cb, Bs[p], c - 2)) {
          if (lit < 1) lit = 1;
          bool lv = false; for (auto& Ed : Es) if (trans_lit(Bs[p], Ed, c - 1)) { lv = true; break; }
          if (lv) { lit = 2; break; }
        }
      if (soloKb && lit != 2) lit = 0;
      nl[t]++; if (lit != st) dl[t]++; if (lit == 2) st2[t]++;
    }
  });
  u64 a = 0, b = 0, cB = 0, dB = 0, ch = 0;
  for (int t = 0; t < T; t++) { a += nl[t]; b += dl[t]; cB += nb[t]; dB += db[t]; ch += st2[t]; }
  say("listas al azar c = %d%s: %d ventanas; B %llu, discrepancias %llu; listas %llu (con cadena %llu), discrepancias %llu\n", c,
      soloKb ? " (medio no separado y (b))" : "", nWin, (unsigned long long)cB, (unsigned long long)dB, (unsigned long long)a,
      (unsigned long long)ch, (unsigned long long)b);
}

static void mode_valida(int T) {
  double t0 = cpu_seconds();
  say("== valida: método rápido contra la definición literal ==\n");
  validate_windows(6, 2, 1, T, 1);
  validate_windows(7, 2, 1, T, 1);
  validate_windows(8, 2, 5, T, 1);
  validate_windows(7, 3, 1, T, 1);
  validate_windows(8, 3, 10, T, 1);
  validate_windows(6, 1, 1, T, 1);
  validate_windows(7, 1, 4, T, 1);
  validate_windows(6, 0, 1, T, 1);
  validate_windows(9, 2, 100, T, 3);
  validate_random(9, 2, 12, 60, 400, 11);
  validate_random(10, 2, 6, 25, 400, 12);
  validate_lists(10, 60, 6, 10, 21, false, T);
  validate_lists(11, 12, 3, 4, 22, true, T);
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

// ---------------------------------------------------------------
// Modo «litfallas»: lee la lista de ventanas con falla que escribió el modo «casos».
// En cada ventana repite la cuenta de fallas y comprueba con la definición literal
// una falla y una lista con cadena.
static bool parse_pairs(const char*& s, vector<PR>& out, int k) {
  out.clear();
  for (int j = 0; j < k; j++) {
    int a, b, n = 0;
    if (sscanf(s, " {%d,%d}%n", &a, &b, &n) != 2) return false;
    out.push_back({a, b}); s += n;
  }
  return true;
}
static void mode_litfallas(const char* file, int c, int T) {
  double t0 = cpu_seconds();
  FILE* f = fopen(file, "r");
  if (!f) { say("no se pudo abrir el archivo\n"); return; }
  vector<Win> W; vector<u64> fexp;
  char line[1024];
  while (fgets(line, sizeof line, f)) {
    const char* s = strstr(line, "ventana ");
    if (!s) continue;
    s += 8;
    vector<PR> mid, top;
    if (!parse_pairs(s, mid, 2) || !parse_pairs(s, top, 3)) continue;
    const char* q = strstr(s, "fallas ");
    unsigned long long fx = 0;
    if (q) sscanf(q, "fallas %llu", &fx);
    W.push_back({c, mid, top}); fexp.push_back(fx);
  }
  fclose(f);
  Shape sh; build_shape(sh, c, 2);
  int n = (int)W.size();
  vector<u64> okF(T, 0), okC(T, 0), badCount(T, 0), nC(T, 0), notFinal(T, 0);
  par_for(n, T, [&](int t, int k) {
    const Win& w = W[k];
    if (!compat(c, w.mid, w.top) || pc(Lset(c, w)) != c - 2) notFinal[t]++;
    Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
    int L = sh.L;
    vector<int> firstF;
    DFS D; D.run(E, [&](const int* C) { if (firstF.empty()) firstF.assign(C, C + L); });
    if (D.cnt.fallas != fexp[k]) badCount[t]++;
    Literal Lt; Lt.init(w);
    if (!firstF.empty()) {
      vector<u32> Cb; for (int x : firstF) Cb.push_back(1u << x);
      int nCont = 0;
      if (Lt.eval(Cb, &nCont) == 1) okF[t]++;
    }
    // una lista con cadena: la primera en orden creciente
    vector<int> C(L); iota(C.begin(), C.end(), 0);
    do { if (E.eval_list(C.data()) == 2) break; } while (next_permutation(C.begin(), C.end()));
    if (E.eval_list(C.data()) == 2) {
      nC[t]++;
      vector<u32> Cb; for (int x : C) Cb.push_back(1u << x);
      if (Lt.eval(Cb) == 2) okC[t]++;
    }
  });
  u64 a = 0, b = 0, d = 0, e = 0, nf = 0;
  for (int t = 0; t < T; t++) { a += okF[t]; b += okC[t]; d += badCount[t]; e += nC[t]; nf += notFinal[t]; }
  say("== litfallas: c = %d, %d ventanas con falla leídas ==\n", c, n);
  say("ventanas no finales o no compatibles %llu; cuenta de fallas distinta %llu; primera falla confirmada por la definición literal en %llu de %d; lista con cadena confirmada en %llu de %llu\n",
      (unsigned long long)nf, (unsigned long long)d, (unsigned long long)a, n, (unsigned long long)b, (unsigned long long)e);
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

// ---------------------------------------------------------------
// Modo «kpn»: el Lema K′ sin la hipótesis «n fuera del medio».
// Medio no separado con n en una pareja {x,n}. Cuenta las fallas donde x va antes
// o después de las dos letras de la otra pareja.
static void mode_kpn(int T) {
  double t0 = cpu_seconds();
  say("== kpn: Lema K' con n en una pareja del medio ==\n");
  for (int c = 6; c <= 10; c++) {
    Shape sh; build_shape(sh, c, 2);
    vector<Win> W0; gen_windows(c, 2, W0);
    vector<Win> W;
    for (auto& w : W0) { Cat ct = categorize(w); if (!ct.sepMid && ct.nInMid) W.push_back(w); }
    int n = (int)W.size();
    vector<u64> fw(T, 0), fl(T, 0), fp(T, 0), wp(T, 0);
    vector<string> ex(T);
    par_for(n, T, [&](int t, int k) {
      const Win& w = W[k];
      PR P = w.mid[0], Q = w.mid[1];
      if (Q.second == c - 2) swap(P, Q);  // P = {x, n}
      int x = P.first, L = sh.L;
      Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
      u64 here = 0;
      DFS D;
      D.run(E, [&](const int* C) {
        int pos[16]; for (int j = 0; j < L; j++) pos[C[j]] = j;
        int lo = min(pos[Q.first], pos[Q.second]), hi = max(pos[Q.first], pos[Q.second]);
        if (pos[x] < lo || pos[x] > hi) {
          here++;
          if (ex[t].empty()) ex[t] = fmt_pairs(w.mid) + " " + fmt_pairs(w.top) + ", C = " + list_str(C, L);
        }
      });
      if (D.cnt.fallas) fw[t]++;
      fl[t] += D.cnt.fallas; fp[t] += here; if (here) wp[t]++;
    });
    u64 a = 0, b = 0, cc = 0, d = 0; string e;
    for (int t = 0; t < T; t++) { a += fw[t]; b += fl[t]; cc += fp[t]; d += wp[t]; if (e.empty()) e = ex[t]; }
    say("c = %d: ventanas %d; con falla %llu; fallas %llu; fallas con la forma de K' %llu en %llu ventanas%s%s\n", c, n, (unsigned long long)a,
        (unsigned long long)b, (unsigned long long)cc, (unsigned long long)d, e.empty() ? "" : "; ejemplo ", e.c_str());
  }
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

// ---------------------------------------------------------------
// Modo «huecos»: §4, «Otras ventanas». Las 11 ventanas con falla de c = 6,
// con 1, 2 o 3 letras genéricas en un mismo hueco de peso h (h letras de L debajo).
static void mode_huecos(int T) {
  double t0 = cpu_seconds();
  say("== huecos: §4, otras ventanas ==\n");
  vector<Win> W6; gen_windows(6, 2, W6);
  Shape sh6; build_shape(sh6, 6, 2);
  vector<Win> F;
  for (auto& w : W6) {
    Engine E; E.prep(sh6, w); E.compute_live(); E.compute_D(); E.build_sets(true);
    DFS D; D.run(E, nullptr);
    if (D.cnt.fallas) F.push_back(w);
  }
  say("ventanas con falla de c = 6: %zu\n", F.size());
  vector<array<array<u64, 4>, 5>> cnt(F.size());  // cnt[r][h][k]
  vector<u64> f6(F.size(), 0);
  for (size_t r = 0; r < F.size(); r++) {
    Engine E; E.prep(sh6, F[r]); E.compute_live(); E.compute_D(); E.build_sets(true);
    DFS D; D.run(E, nullptr); f6[r] = D.cnt.fallas;
  }
  for (int k = 1; k <= 3; k++) {
    int c = 6 + k;
    Shape sh; build_shape(sh, c, 2);
    for (int h = 0; h <= 4; h++) {
      int keep = 0; string which;
      for (size_t r = 0; r < F.size(); r++) {
        auto rel = [&](int z) { return z < h ? z : z + k; };
        Win w; w.c = c;
        for (auto& p : F[r].mid) w.mid.push_back({rel(p.first), rel(p.second)});
        for (auto& p : F[r].top) w.top.push_back({rel(p.first), rel(p.second)});
        Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
        DFS D; D.run(E, nullptr);
        cnt[r][h][k] = D.cnt.fallas;
        if (D.cnt.fallas) { keep++; which += " " + to_string(r); }
      }
      say("k = %d genéricas en el hueco h = %d (c = %d): conservan fallas %d de %zu;%s\n", k, h, c, keep, F.size(), which.c_str());
    }
  }
  say("fallas por ventana; en cada hueco h, con 1, 2 y 3 genéricas:\n");
  for (size_t r = 0; r < F.size(); r++) {
    string s = "  " + fmt_pairs(F[r].mid) + " " + fmt_pairs(F[r].top) + " fallas=" + to_string(f6[r]);
    for (int h = 0; h <= 4; h++) {
      s += " | h=" + to_string(h) + ":";
      for (int k = 1; k <= 3; k++) s += " " + to_string(cnt[r][h][k]);
    }
    say("%s\n", s.c_str());
  }
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

// ---------------------------------------------------------------
// Modo «tres6»: §6 de la nota con c = 6, por definición literal.
// Cuatro palabras compatibles: W_3, W_4, W_5 (dos parejas), W_6 (tres parejas).
static bool compat4(const vector<vector<PR>>& Ws, const vector<int>& centers) {
  vector<u32> T;
  for (size_t j = 0; j < Ws.size(); j++)
    for (auto& p : Ws[j]) T.push_back((1u << p.first) | (1u << p.second) | (1u << centers[j]));
  for (size_t a = 0; a < T.size(); a++)
    for (size_t b = a + 1; b < T.size(); b++)
      if (pc(T[a] & T[b]) > 1) return false;
  return true;
}
// Recorre todas las ventanas compatibles (finales o no) con imid parejas en el medio.
// Cuenta, por cantidad de parejas de W_{c-2}: fallas C, D con una continuación falla,
// y excepciones (D sin cadena de tres pasos). Solo definición literal.
static void mode_tres(int c, int imid, bool listar) {
  double t0 = cpu_seconds();
  say("== tres: §6 con c = %d y %d parejas en el medio, definición literal ==\n", c, imid);
  vector<Win> W;
  for (int g = 0; g <= c - 2; g++) gen_windows(c, imid, W, g);
  const int K = 3;
  u64 fallasC[K] = {0}, dConF[K] = {0}, exc[K] = {0}, wcnt[K] = {0};
  vector<string> excList;
  for (auto& w : W) {
    Literal Lt; Lt.init(w);
    for (int k4 = 0; k4 < K; k4++) {
      vector<vector<PR>> M4; gen_matchings(c - 2, k4, M4);
      for (auto& m4 : M4) {
        if (!compat4({m4, w.mid, w.top}, {c - 2, c - 1, c})) continue;
        wcnt[k4]++;
        vector<vector<u32>> Cs = all_disp(word_blocks(c - 2, m4));
        vector<int> stC(Cs.size());
        bool any = false;
        for (size_t j = 0; j < Cs.size(); j++) { stC[j] = Lt.eval(Cs[j]); if (stC[j] == 1) { fallasC[k4]++; any = true; } }
        if (!any) continue;  // sin fallas C no hay D con una continuación falla
        for (int k3 = 0; 2 * k3 <= c - 3; k3++) {
          vector<vector<PR>> M3; gen_matchings(c - 3, k3, M3);
          for (auto& m3 : M3) {
            if (!compat4({m3, m4, w.mid, w.top}, {c - 3, c - 2, c - 1, c})) continue;
            vector<vector<u32>> Ds = all_disp(word_blocks(c - 3, m3));
            for (auto& Dd : Ds) {
              bool hasF = false, ch3 = false;
              for (size_t j = 0; j < Cs.size(); j++)
                if (trans_lit(Dd, Cs[j], c - 3)) { if (stC[j] == 1) hasF = true; if (stC[j] == 2) ch3 = true; }
              if (hasF) {
                dConF[k4]++;
                if (!ch3) {
                  exc[k4]++;
                  string s = "W_" + to_string(c - 3) + " " + fmt_pairs(m3) + " W_" + to_string(c - 2) + " " + fmt_pairs(m4) + " W_" + to_string(c - 1) +
                             " " + fmt_pairs(w.mid) + " W_" + to_string(c) + " " + fmt_pairs(w.top) + " D =";
                  for (u32 b : Dd) { s += " "; if (pc(b) == 2) s += "[" + to_string(__builtin_ctz(b)) + " " + to_string(31 - __builtin_clz(b)) + "]"; else s += to_string(__builtin_ctz(b)); }
                  excList.push_back(s);
                }
              }
            }
          }
        }
      }
    }
  }
  say("ventanas compatibles, finales o no: %zu\n", W.size());
  for (int k4 = 0; k4 < K; k4++)
    say("parejas de W_%d %d: palabras W_%d compatibles %llu (sumadas sobre las ventanas); fallas C %llu; D con una continuación falla %llu; excepciones %llu\n", c - 2,
        k4, c - 2, (unsigned long long)wcnt[k4], (unsigned long long)fallasC[k4], (unsigned long long)dConF[k4], (unsigned long long)exc[k4]);
  if (listar) for (auto& s : excList) say("  excepción: %s\n", s.c_str());
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

// ---------------------------------------------------------------
// Modo «previas»: bases publicadas de S3 y del caso cruzado (decimoctava nota, §5).
static void mode_previas(int T, int cmax1) {
  double t0 = cpu_seconds();
  say("== previas: bases de la decimoctava nota ==\n");
  // S3: sin parejas en el medio, tres arriba.
  {
    u64 win = 0, lists = 0, closed = 0;
    for (int c = 6; c <= 9; c++) {
      Shape sh; build_shape(sh, c, 0);
      vector<Win> W; gen_windows(c, 0, W);
      for (auto& w : W) {
        Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
        DFS D; D.run(E, nullptr);
        win++; lists += D.cnt.lists; closed += D.cnt.closed;
      }
    }
    say("S3: ventanas %llu, listas %llu, sin cadena %llu\n", (unsigned long long)win, (unsigned long long)lists, (unsigned long long)closed);
  }
  // Una pareja en el medio: S3' (algún par separado arriba) y caso cruzado (ninguno).
  u64 tw[2] = {0, 0}, tl[2] = {0, 0}, tc[2] = {0, 0}, twc[2] = {0, 0};
  for (int c = 6; c <= cmax1; c++) {
    Shape sh; build_shape(sh, c, 1);
    vector<Win> W; gen_windows(c, 1, W);
    int n = (int)W.size();
    vector<array<u64, 8>> part(T);
    for (auto& a : part) a.fill(0);
    par_for(n, T, [&](int t, int k) {
      const Win& w = W[k]; Cat ct = categorize(w);
      int cr = ct.nTopSep == 0 ? 1 : 0;
      Engine E; E.prep(sh, w); E.compute_live(); E.compute_D(); E.build_sets(true);
      DFS D; D.run(E, nullptr);
      part[t][cr * 4 + 0]++; part[t][cr * 4 + 1] += D.cnt.lists; part[t][cr * 4 + 2] += D.cnt.closed; if (D.cnt.closed) part[t][cr * 4 + 3]++;
    });
    u64 s[8] = {0}; for (auto& a : part) for (int j = 0; j < 8; j++) s[j] += a[j];
    say("una pareja en el medio, c = %d: S3' ventanas %llu, listas %llu, sin cadena %llu; cruzado: ventanas %llu, con cerradas %llu, cerradas %llu\n", c,
        (unsigned long long)s[0], (unsigned long long)s[1], (unsigned long long)s[2], (unsigned long long)s[4], (unsigned long long)s[7],
        (unsigned long long)s[6]);
    for (int r = 0; r < 2; r++) { tw[r] += s[r * 4]; tl[r] += s[r * 4 + 1]; tc[r] += s[r * 4 + 2]; twc[r] += s[r * 4 + 3]; }
  }
  say("totales c de 6 a %d: S3' ventanas %llu, listas %llu, sin cadena %llu; cruzado: ventanas %llu, con cerradas %llu, cerradas %llu\n", cmax1,
      (unsigned long long)tw[0], (unsigned long long)tl[0], (unsigned long long)tc[0], (unsigned long long)tw[1], (unsigned long long)twc[1],
      (unsigned long long)tc[1]);
  say("  tiempo de procesador del modo: %.1f s\n\n", cpu_seconds() - t0);
}

int main(int argc, char** argv) {
  if (argc < 2) { fprintf(stderr, "uso: revisor modo [args]\n"); return 1; }
  string m = argv[1];
  if (m == "valida") mode_valida(argc > 2 ? atoi(argv[2]) : 4);
  else if (m == "previas") mode_previas(argc > 2 ? atoi(argv[2]) : 4, argc > 3 ? atoi(argv[3]) : 10);
  else if (m == "casos") mode_casos(atoi(argv[2]), atoi(argv[3]), argc > 4 ? atoi(argv[4]) : 4);
  else if (m == "c11b") mode_c11b(argc > 2 ? atoi(argv[2]) : 4, argc > 3 ? atoi(argv[3]) : 1);
  else if (m == "testigos") mode_testigos(argc > 2 ? atoi(argv[2]) : 4);
  else if (m == "propj") mode_propj();
  else if (m == "ejemplos") mode_ejemplos(argc > 2 ? atoi(argv[2]) : 4);
  else if (m == "litfallas") mode_litfallas(argv[2], atoi(argv[3]), argc > 4 ? atoi(argv[4]) : 4);
  else if (m == "kpn") mode_kpn(argc > 2 ? atoi(argv[2]) : 4);
  else if (m == "tres") mode_tres(atoi(argv[2]), atoi(argv[3]), argc > 4 && atoi(argv[4]) == 1);
  else if (m == "huecos") mode_huecos(argc > 2 ? atoi(argv[2]) : 4);
  else { fprintf(stderr, "modo desconocido\n"); return 1; }
  return 0;
}
