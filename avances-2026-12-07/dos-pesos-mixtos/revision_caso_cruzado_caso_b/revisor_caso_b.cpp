// =====================================================================
// revisor_caso_b.cpp
// Programa del revisor independiente de «El caso B del caso cruzado».
// 24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor
// independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.
//
// Sale de las definiciones de las notas: el caso cruzado (§1, §2, §4),
// el caso A (§1), Tres pasos con dos parejas (§1, §2) y el puente (§3, §4).
// No usa el programa del autor ni su registro.
//
// Compilar: c++ -O2 -std=c++17 -o revisor_caso_b revisor_caso_b.cpp
// Correr:   ./revisor_caso_b        corre todo (registro.txt); unos 3 minutos.
//           ./revisor_caso_b base   solo la parte 0 (núcleo contra la literal).
// Otros modos: clases10, clases11, clases, c10, c11 [pares] [verif], c12 [1],
//           muestra11 <mod> <resto>, p4, p5, c12b [pares].
// El modo c12b recorre la clase (12,4) entera a cuatro pasos. No entra en el
// tope de procesador de la revisión: lo corté en el par 36 de 90.
//
// Partes: 0 núcleo; 1 clases de cerradas; 2 recorridos con c=10 y c=11;
// 3 c=12 con cuatro parejas (§8); 4 intentos del §9; 5 lemas en casos chicos.
// =====================================================================
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <map>
#include <set>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

typedef uint32_t Mask;
static inline int pc(uint64_t x) { return __builtin_popcountll(x); }
static double cpu() { return (double)clock() / CLOCKS_PER_SEC; }
static int FACT[13];

#define CHECK(cond, msg)                                              \
  do {                                                                \
    if (!(cond)) {                                                    \
      printf("ERROR: %s (linea %d)\n", msg, __LINE__);                \
      fflush(stdout);                                                 \
      exit(1);                                                        \
    }                                                                 \
  } while (0)

// ---------------------------------------------------------------------
// Orden de Gale. X ⪯ Y si, para todo umbral, X tiene a lo sumo tantas
// letras sobre el umbral como Y.
// ---------------------------------------------------------------------
static bool gale_lit(Mask X, Mask Y) {
  for (int th = 0; th < 32; th++)
    if (pc(X >> th) > pc(Y >> th)) return false;
  return true;
}
// Versión rápida, solo con |X| = |Y| y letras menores que 12.
static uint64_t GV[1 << 12], GUARD;
static void init_gale() {
  GUARD = 0;
  for (int f = 0; f < 12; f++) GUARD |= (uint64_t)16 << (5 * f);
  for (int m = 0; m < (1 << 12); m++) {
    uint64_t v = 0;
    for (int th = 1; th <= 12; th++) v |= (uint64_t)pc((unsigned)m >> th) << (5 * (th - 1));
    GV[m] = v;
  }
}
static inline bool gle(Mask X, Mask Y) {
  return ((((GV[Y] | GUARD) - GV[X]) & GUARD) == GUARD);
}

// ---------------------------------------------------------------------
// Transición literal. D -> E si cada prefijo de D (con el vacío y el
// total) tiene un servidor en E: (i) |V|=|P| y P ⪯ V, o
// (ii) |V|=|P|+1 y V ⪯ P ∪ {h}. h es la letra nueva.
// ---------------------------------------------------------------------
static long long NLIT = 0;
static bool trans_lit(const vector<Mask>& D, const vector<Mask>& E, int h) {
  NLIT++;
  Mask LD = 0, LE = 0;
  for (Mask b : D) {
    if ((LD & b) || pc(b) < 1 || pc(b) > 2) return false;
    LD |= b;
  }
  for (Mask b : E) {
    if ((LE & b) || pc(b) < 1 || pc(b) > 2) return false;
    LE |= b;
  }
  if (LE != (LD | (1u << h)) || (LD >> h)) return false;
  vector<Mask> PD{0}, PE{0};
  for (Mask b : D) PD.push_back(PD.back() | b);
  for (Mask b : E) PE.push_back(PE.back() | b);
  for (Mask P : PD) {
    bool ok = false;
    for (Mask V : PE) {
      if (pc(V) == pc(P) && gale_lit(P, V)) { ok = true; break; }
      if (pc(V) == pc(P) + 1 && gale_lit(V, P | (1u << h))) { ok = true; break; }
    }
    if (!ok) return false;
  }
  return true;
}

// ---------------------------------------------------------------------
// Palabras: W_k tiene las letras 0..k-1 y un emparejamiento parcial.
// ---------------------------------------------------------------------
struct Word {
  int L;
  int8_t m[16];
};
static Word wempty(int L) {
  Word w;
  w.L = L;
  memset(w.m, -1, sizeof w.m);
  return w;
}
static void wpair(Word& w, int a, int b) { w.m[a] = (int8_t)b; w.m[b] = (int8_t)a; }
static int wpairs(const Word& w) {
  int t = 0;
  for (int i = 0; i < w.L; i++)
    if (w.m[i] > i) t++;
  return t;
}
static vector<Mask> wblocks(const Word& w) {
  vector<Mask> r;
  for (int i = 0; i < w.L; i++) {
    if (w.m[i] < 0) r.push_back(1u << i);
    else if (w.m[i] > i) r.push_back((1u << i) | (1u << w.m[i]));
  }
  return r;
}
static void match_rec(Word& w, int i, int t, int cur, vector<Word>& out) {
  while (i < w.L && w.m[i] >= 0) i++;
  if (t >= 0 && cur > t) return;
  if (i >= w.L) {
    if (t < 0 || cur == t) out.push_back(w);
    return;
  }
  match_rec(w, i + 1, t, cur, out);
  for (int j = i + 1; j < w.L; j++)
    if (w.m[j] < 0) {
      wpair(w, i, j);
      match_rec(w, i + 1, t, cur + 1, out);
      w.m[i] = w.m[j] = -1;
    }
}
static vector<Word> matchings(int L, int t) {
  vector<Word> out;
  Word w = wempty(L);
  match_rec(w, 0, t, 0, out);
  return out;
}
static string wstr(const Word& w) {
  string s;
  for (int i = 0; i < w.L; i++)
    if (w.m[i] > i) s += "{" + to_string(i) + "," + to_string(w.m[i]) + "}";
  return s.empty() ? string("sin parejas") : s;
}
static string dstr(const vector<Mask>& D) {
  string s;
  for (Mask b : D) {
    if (!s.empty()) s += " ";
    if (pc(b) == 1) s += to_string(__builtin_ctz(b));
    else s += "[" + to_string(__builtin_ctz(b)) + " " + to_string(31 - __builtin_clz(b)) + "]";
  }
  return s;
}

// ---------------------------------------------------------------------
// Ventana de la familia 6: W_{c-1}={p,n}, W_c={x,n}{y,g}{p,w}, p>x, p>y.
// ---------------------------------------------------------------------
struct Win {
  int c, p, w, x, y;
  bool operator==(const Win& o) const { return c == o.c && p == o.p && w == o.w && x == o.x && y == o.y; }
};
static Word wW1(const Win& q) {
  Word r = wempty(q.c - 1);
  wpair(r, q.p, q.c - 2);
  return r;
}
static Word wW2(const Win& q) {
  Word r = wempty(q.c);
  wpair(r, q.x, q.c - 2);
  wpair(r, q.y, q.c - 1);
  wpair(r, q.p, q.w);
  return r;
}
static vector<Win> windows(int c) {
  vector<Win> out;
  for (int p = 0; p <= c - 3; p++)
    for (int x = 0; x < p; x++)
      for (int y = 0; y < p; y++) {
        if (y == x) continue;
        for (int w = 0; w <= c - 3; w++) {
          if (w == p || w == x || w == y) continue;
          out.push_back({c, p, w, x, y});
        }
      }
  return out;
}
static Mask winmask(const Win& q) { return (1u << q.p) | (1u << q.w) | (1u << q.x) | (1u << q.y); }

// Compatibilidad: la pareja {a,b} de W_k da la terna {a,b,k}.
// Dos ternas distintas comparten a lo sumo un punto.
static void add_triples(int k, const Word& w, vector<Mask>& T) {
  CHECK(w.L == k, "palabra con largo distinto de su centro");
  for (int a = 0; a < w.L; a++)
    if (w.m[a] > a) T.push_back((1u << a) | (1u << w.m[a]) | (1u << k));
}
static bool compat(const vector<Mask>& T) {
  for (size_t i = 0; i < T.size(); i++)
    for (size_t j = i + 1; j < T.size(); j++)
      if (pc(T[i] & T[j]) > 1) return false;
  return true;
}
static vector<Mask> window_triples(const Win& q) {
  vector<Mask> T;
  add_triples(q.c - 1, wW1(q), T);
  add_triples(q.c, wW2(q), T);
  return T;
}

// ---------------------------------------------------------------------
// Prefijos de una disposición dada como lista de bloques.
// ---------------------------------------------------------------------
struct Pref {
  Mask p[24];
  bool h[24];
  int size;
};
static void make_pref(const vector<Mask>& D, Pref& P) {
  for (int i = 0; i < 24; i++) { P.h[i] = false; P.p[i] = 0; }
  P.h[0] = true;
  Mask m = 0;
  int s = 0;
  for (Mask b : D) {
    m |= b;
    s += pc(b);
    P.p[s] = m;
    P.h[s] = true;
  }
  P.size = s;
}
static void make_pref_seq(const vector<Mask>& blocks, const int* seq, int k, Pref& P) {
  for (int i = 0; i < 24; i++) { P.h[i] = false; P.p[i] = 0; }
  P.h[0] = true;
  Mask m = 0;
  int s = 0;
  for (int i = 0; i < k; i++) {
    m |= blocks[seq[i]];
    s += pc(blocks[seq[i]]);
    P.p[s] = m;
    P.h[s] = true;
  }
  P.size = s;
}
static vector<Mask> seq2disp(const vector<Mask>& blocks, const int* seq, int k) {
  vector<Mask> r;
  for (int i = 0; i < k; i++) r.push_back(blocks[seq[i]]);
  return r;
}

// Continuaciones de X: disposiciones Y (bloques Yb) con X -> Y. Letra nueva h.
// Recorrido por prefijos de Y. Lleva el rango de Lehmer de Y.
template <class CB>
static bool enum_cont(const vector<Mask>& Yb, const Pref& X, Mask bh, uint32_t S, Mask P, int s,
                      int dep, int rank, int* seq, CB& cb) {
  int k = (int)Yb.size();
  if (dep == k) return cb(seq, rank);
  for (int b = 0; b < k; b++) {
    if (S >> b & 1) continue;
    Mask blk = Yb[b];
    int bs = pc(blk);
    Mask P2 = P | blk;
    if (bs == 1) {
      if (X.h[s] && !(gle(X.p[s], P) || gle(P2, X.p[s] | bh))) continue;
    } else {
      if (X.h[s] && !gle(X.p[s], P)) continue;
      if (X.h[s + 1] && !gle(P2, X.p[s + 1] | bh)) continue;
    }
    seq[dep] = b;
    int r2 = rank + pc(((1u << b) - 1) & ~S) * FACT[k - 1 - dep];
    if (enum_cont(Yb, X, bh, S | (1u << b), P2, s + bs, dep + 1, r2, seq, cb)) return true;
  }
  return false;
}
// Predecesores de Y: disposiciones X (bloques Xb) con X -> Y. Letra nueva h.
template <class CB>
static bool enum_pred(const vector<Mask>& Xb, const Pref& Y, Mask bh, uint32_t S, Mask P, int s,
                      int dep, int rank, int* seq, CB& cb) {
  int k = (int)Xb.size();
  if (dep == k) return cb(seq, rank);
  for (int b = 0; b < k; b++) {
    if (S >> b & 1) continue;
    Mask P2 = P | Xb[b];
    int s2 = s + pc(Xb[b]);
    bool ok = (Y.h[s2] && gle(P2, Y.p[s2])) || (Y.h[s2 + 1] && gle(Y.p[s2 + 1], P2 | bh));
    if (!ok) continue;
    seq[dep] = b;
    int r2 = rank + pc(((1u << b) - 1) & ~S) * FACT[k - 1 - dep];
    if (enum_pred(Xb, Y, bh, S | (1u << b), P2, s2, dep + 1, r2, seq, cb)) return true;
  }
  return false;
}
static int perm_rank(const int* seq, int k) {
  uint32_t used = 0;
  int r = 0;
  for (int i = 0; i < k; i++) {
    r += pc(((1u << seq[i]) - 1) & ~used) * FACT[k - 1 - i];
    used |= 1u << seq[i];
  }
  return r;
}
static int disp_rank(const vector<Mask>& blocks, const vector<Mask>& D) {
  int seq[16];
  CHECK(D.size() == blocks.size(), "disposicion con otra cantidad de bloques");
  for (size_t i = 0; i < D.size(); i++) {
    int f = -1;
    for (size_t j = 0; j < blocks.size(); j++)
      if (blocks[j] == D[i]) f = (int)j;
    CHECK(f >= 0, "bloque ajeno a la palabra");
    seq[i] = f;
  }
  return perm_rank(seq, (int)D.size());
}

// ---------------------------------------------------------------------
// Programación dinámica literal de un paso: ¿hay E con B -> E?
// reach(T): hay un camino de prefijos de E hasta T que sirve a todo
// prefijo de B de tamaño menor que |T|. Usa gale_lit.
// ---------------------------------------------------------------------
static bool find_E(const vector<Mask>& B, const vector<Mask>& Eb, int h, vector<Mask>* Eout) {
  int kE = (int)Eb.size();
  uint32_t full = (1u << kE) - 1;
  Pref BP;
  make_pref(B, BP);
  vector<int> par(1u << kE, -2);
  vector<Mask> Em(1u << kE, 0);
  for (uint32_t T = 1; T <= full; T++) {
    int j = __builtin_ctz(T);
    Em[T] = Em[T & (T - 1)] | Eb[j];
  }
  par[0] = -1;
  for (uint32_t T = 0; T <= full; T++) {
    if (par[T] == -2) continue;
    int e = pc(Em[T]);
    for (int j = 0; j < kE; j++) {
      if (T >> j & 1) continue;
      uint32_t T2 = T | (1u << j);
      if (par[T2] != -2) continue;
      int e2 = pc(Em[T2]);
      bool ok = true;
      if (BP.h[e]) ok = gale_lit(BP.p[e], Em[T]) || (e2 == e + 1 && gale_lit(Em[T2], BP.p[e] | (1u << h)));
      if (ok && e2 == e + 2 && BP.h[e + 1]) ok = gale_lit(Em[T2], BP.p[e + 1] | (1u << h));
      if (ok) par[T2] = (int)T;
    }
  }
  if (par[full] == -2) return false;
  if (Eout) {
    vector<uint32_t> chain;
    for (int T = (int)full; T != -1; T = par[T]) chain.push_back((uint32_t)T);
    reverse(chain.begin(), chain.end());
    Eout->clear();
    for (size_t i = 1; i < chain.size(); i++) Eout->push_back(Em[chain[i]] & ~Em[chain[i - 1]]);
  }
  return true;
}

// ---------------------------------------------------------------------
// Motor de cadenas de dos pasos. chain(C) dice si hay C -> B -> E.
// Recorre B por prefijos. Junto con cada prefijo de B lleva el conjunto
// de prefijos de E alcanzables en los dos tamaños de la frontera.
// La memoria por conjunto de bloques de B junta fronteras: la
// alcanzabilidad es una unión, así que una frontera ya explorada no
// agrega nada.
// ---------------------------------------------------------------------
template <int NW>
struct Motor {
  typedef array<uint64_t, NW> BS;
  int c, n, g;
  Mask bn, bg;
  vector<Mask> Bb;
  int kB;
  uint32_t fullB;
  vector<Mask> Eb;
  vector<int8_t> Ebs;
  int kE;
  uint32_t fullE;
  vector<Mask> Em;
  vector<int8_t> Es;
  vector<BS> ex;
  vector<uint32_t> st;
  uint32_t cur;
  Pref CP;
  int path[24];
  int dep;
  long long nodos = 0;

  void init(const Win& q) {
    c = q.c;
    n = c - 2;
    g = c - 1;
    bn = 1u << n;
    bg = 1u << g;
    Bb = wblocks(wW1(q));
    kB = (int)Bb.size();
    fullB = (1u << kB) - 1;
    Eb = wblocks(wW2(q));
    kE = (int)Eb.size();
    CHECK((1 << kE) <= 64 * NW, "motor: palabra de arriba muy grande");
    fullE = (1u << kE) - 1;
    Ebs.assign(kE, 0);
    for (int j = 0; j < kE; j++) Ebs[j] = (int8_t)pc(Eb[j]);
    Em.assign(1u << kE, 0);
    Es.assign(1u << kE, 0);
    for (uint32_t T = 1; T <= fullE; T++) {
      Em[T] = Em[T & (T - 1)] | Eb[__builtin_ctz(T)];
      Es[T] = (int8_t)pc(Em[T]);
    }
    ex.assign(1u << kB, BS());
    st.assign(1u << kB, 0);
    cur = 0;
  }
  static inline void setb(BS& a, uint32_t T) { a[T >> 6] |= 1ull << (T & 63); }
  bool dfs(uint32_t SB, Mask Pb, int be, const BS& F) {
    nodos++;
    if (SB == fullB) return (F[fullE >> 6] >> (fullE & 63)) & 1;
    if (st[SB] != cur) {
      st[SB] = cur;
      ex[SB].fill(0);
    }
    BS Fn;
    bool any = false;
    for (int i = 0; i < NW; i++) {
      Fn[i] = F[i] & ~ex[SB][i];
      ex[SB][i] |= F[i];
      any |= Fn[i] != 0;
    }
    if (!any) return false;
    for (int b = 0; b < kB; b++) {
      if (SB >> b & 1) continue;
      Mask blk = Bb[b];
      int bs = pc(blk);
      Mask Pb2 = Pb | blk;
      // C -> B en los tamaños que deja atrás este bloque.
      if (bs == 1) {
        if (CP.h[be] && !(gle(CP.p[be], Pb) || gle(Pb2, CP.p[be] | bn))) continue;
      } else {
        if (CP.h[be] && !gle(CP.p[be], Pb)) continue;
        if (CP.h[be + 1] && !gle(Pb2, CP.p[be + 1] | bn)) continue;
      }
      BS NF;
      NF.fill(0);
      bool nany = false;
      if (bs == 1) {
        for (int wi = 0; wi < NW; wi++) {
          uint64_t bits = Fn[wi];
          while (bits) {
            int tb = __builtin_ctzll(bits);
            bits &= bits - 1;
            uint32_t T = (uint32_t)(wi * 64 + tb);
            Mask ET = Em[T];
            if (Es[T] == be + 1) {
              NF[wi] |= 1ull << tb;
              nany = true;
              bool i1 = gle(Pb2, ET);
              for (int j = 0; j < kE; j++)
                if (!(T >> j & 1) && Ebs[j] == 1) {
                  uint32_t T2 = T | (1u << j);
                  if (i1 || gle(Em[T2], Pb2 | bg)) setb(NF, T2);
                }
            } else {
              if (!gle(Pb, ET)) continue;
              for (int j = 0; j < kE; j++)
                if (!(T >> j & 1) && Ebs[j] == 2) {
                  uint32_t T2 = T | (1u << j);
                  if (gle(Em[T2], Pb2 | bg)) { setb(NF, T2); nany = true; }
                }
            }
          }
        }
      } else {
        BS L2;
        L2.fill(0);
        bool l2any = false;
        for (int wi = 0; wi < NW; wi++) {
          uint64_t bits = Fn[wi];
          while (bits) {
            int tb = __builtin_ctzll(bits);
            bits &= bits - 1;
            uint32_t T = (uint32_t)(wi * 64 + tb);
            if (Es[T] == be + 1) {
              for (int j = 0; j < kE; j++) {
                if (T >> j & 1) continue;
                uint32_t T2 = T | (1u << j);
                if (Ebs[j] == 1) { setb(L2, T2); l2any = true; }
                else if (gle(Em[T2], Pb2 | bg)) { setb(NF, T2); nany = true; }
              }
            } else {
              if (!gle(Pb, Em[T])) continue;
              for (int j = 0; j < kE; j++)
                if (!(T >> j & 1) && Ebs[j] == 2) { setb(L2, T | (1u << j)); l2any = true; }
            }
          }
        }
        if (l2any)
          for (int wi = 0; wi < NW; wi++) {
            uint64_t bits = L2[wi];
            while (bits) {
              int tb = __builtin_ctzll(bits);
              bits &= bits - 1;
              uint32_t T = (uint32_t)(wi * 64 + tb);
              NF[wi] |= 1ull << tb;
              nany = true;
              bool i1 = gle(Pb2, Em[T]);
              for (int j = 0; j < kE; j++)
                if (!(T >> j & 1) && Ebs[j] == 1) {
                  uint32_t T2 = T | (1u << j);
                  if (i1 || gle(Em[T2], Pb2 | bg)) setb(NF, T2);
                }
            }
          }
      }
      if (!nany) continue;
      path[dep++] = b;
      if (dfs(SB | (1u << b), Pb2, be + bs, NF)) return true;
      dep--;
    }
    return false;
  }
  bool chain(const vector<Mask>& C) {
    make_pref(C, CP);
    cur++;
    if (cur == 0) {
      fill(st.begin(), st.end(), 0);
      cur = 1;
    }
    dep = 0;
    BS F;
    F.fill(0);
    F[0] |= 1;
    for (int j = 0; j < kE; j++)
      if (Ebs[j] == 1) setb(F, 1u << j);
    return dfs(0, 0, 0, F);
  }
  vector<Mask> witnessB() const {
    vector<Mask> B;
    for (int i = 0; i < dep; i++) B.push_back(Bb[path[i]]);
    return B;
  }
};

struct MotorX {
  Motor<1> m1;
  Motor<2> m2;
  Motor<4> m4;
  Motor<8> m8;
  int nw = 0;
  Win q{-1, 0, 0, 0, 0};
  long long llamadas = 0, verificadas = 0;
  void set(const Win& w) {
    if (nw && w == q) return;
    q = w;
    int kE = w.c - 3;
    if (kE <= 6) { nw = 1; m1.init(w); }
    else if (kE == 7) { nw = 2; m2.init(w); }
    else if (kE == 8) { nw = 4; m4.init(w); }
    else { nw = 8; m8.init(w); }
  }
  bool chain(const vector<Mask>& C) {
    llamadas++;
    switch (nw) {
      case 1: return m1.chain(C);
      case 2: return m2.chain(C);
      case 4: return m4.chain(C);
      default: return m8.chain(C);
    }
  }
  vector<Mask> witnessB() const {
    switch (nw) {
      case 1: return m1.witnessB();
      case 2: return m2.witnessB();
      case 4: return m4.witnessB();
      default: return m8.witnessB();
    }
  }
  long long nodos() const { return m1.nodos + m2.nodos + m4.nodos + m8.nodos; }
  // Decide C. Si hay cadena, la verifica con la transición literal.
  bool open_verified(const vector<Mask>& C) {
    bool r = chain(C);
    if (r) {
      vector<Mask> B = witnessB(), E;
      bool okE = find_E(B, wblocks(wW2(q)), q.c - 1, &E);
      CHECK(okE, "motor: B sin continuacion en la verificacion");
      CHECK(trans_lit(C, B, q.c - 2), "motor: C->B falla la literal");
      CHECK(trans_lit(B, E, q.c - 1), "motor: B->E falla la literal");
      verificadas++;
    }
    return r;
  }
};

// Fuerza bruta literal de dos pasos, para controlar el motor en casos chicos.
struct Bruto {
  vector<vector<Mask>> Bs, Es;
  vector<int8_t> alive;
  Win q;
  void init(const Win& w) {
    q = w;
    Bs.clear();
    Es.clear();
    vector<Mask> b1 = wblocks(wW1(w)), b2 = wblocks(wW2(w));
    vector<int> id(b1.size());
    for (size_t i = 0; i < id.size(); i++) id[i] = (int)i;
    do {
      vector<Mask> B;
      for (int i : id) B.push_back(b1[i]);
      Bs.push_back(B);
    } while (next_permutation(id.begin(), id.end()));
    id.resize(b2.size());
    for (size_t i = 0; i < id.size(); i++) id[i] = (int)i;
    do {
      vector<Mask> E;
      for (int i : id) E.push_back(b2[i]);
      Es.push_back(E);
    } while (next_permutation(id.begin(), id.end()));
    alive.assign(Bs.size(), 0);
    for (size_t i = 0; i < Bs.size(); i++)
      for (auto& E : Es)
        if (trans_lit(Bs[i], E, w.c - 1)) { alive[i] = 1; break; }
  }
  bool chain(const vector<Mask>& C) {
    for (size_t i = 0; i < Bs.size(); i++)
      if (alive[i] && trans_lit(C, Bs[i], q.c - 2)) return true;
    return false;
  }
};

static vector<vector<Mask>> all_disps(const Word& W) {
  vector<Mask> b = wblocks(W);
  vector<int> id(b.size());
  for (size_t i = 0; i < id.size(); i++) id[i] = (int)i;
  vector<vector<Mask>> out;
  do {
    vector<Mask> D;
    for (int i : id) D.push_back(b[i]);
    out.push_back(D);
  } while (next_permutation(id.begin(), id.end()));
  return out;
}

// =====================================================================
// Parte 0: controles del núcleo.
// =====================================================================
static MotorX MOT;

static void parte0() {
  double t0 = cpu();
  printf("\n== Parte 0. Controles del nucleo ==\n");
  // Gale rápido contra literal, todo par de conjuntos del mismo tamaño en 12 letras.
  long long pares = 0, dif = 0;
  for (Mask X = 0; X < (1u << 12); X++)
    for (Mask Y = 0; Y < (1u << 12); Y++) {
      if (pc(X) != pc(Y)) continue;
      pares++;
      if (gle(X, Y) != gale_lit(X, Y)) dif++;
    }
  printf("gale_rapido_contra_literal: pares=%lld diferencias=%lld\n", pares, dif);
  CHECK(dif == 0, "gale rapido distinto");

  // Motor contra fuerza bruta literal: c=6 y c=7 con toda W_{c-2} compatible;
  // c=8 con dos parejas en W_{c-2} (clase (8,2)).
  for (int c = 6; c <= 8; c++) {
    long long casos = 0, cerr = 0, dif2 = 0;
    for (const Win& q : windows(c)) {
      Bruto br;
      br.init(q);
      MOT.set(q);
      vector<Mask> T0 = window_triples(q);
      for (const Word& W0 : matchings(c - 2, -1)) {
        int t = wpairs(W0);
        if (c == 8 && t != 2) continue;
        vector<Mask> T = T0;
        add_triples(c - 2, W0, T);
        if (!compat(T)) continue;
        for (auto& C : all_disps(W0)) {
          casos++;
          bool a = MOT.open_verified(C), b = br.chain(C);
          if (!a) cerr++;
          if (a != b) dif2++;
        }
      }
    }
    printf("motor_contra_fuerza_bruta: c=%d casos=%lld cerradas=%lld diferencias=%lld\n", c, casos, cerr, dif2);
    CHECK(dif2 == 0, "motor distinto de la fuerza bruta");
  }

  // Enumeradores de continuaciones y predecesores contra la literal.
  // Palabras al azar de 4 a 6 letras viejas.
  srand(12345);
  long long pruebas = 0, difc = 0, difp = 0;
  for (int it = 0; it < 60; it++) {
    int k = 4 + it % 3;  // letras de X: 0..k-1; Y tiene 0..k
    Word WX = wempty(k), WY = wempty(k + 1);
    // parejas al azar
    for (int a = 0; a < k; a++)
      if (WX.m[a] < 0 && rand() % 3 == 0) {
        int b = rand() % k;
        if (b != a && WX.m[b] < 0) wpair(WX, a, b);
      }
    for (int a = 0; a <= k; a++)
      if (WY.m[a] < 0 && rand() % 3 == 0) {
        int b = rand() % (k + 1);
        if (b != a && WY.m[b] < 0) wpair(WY, a, b);
      }
    auto DX = all_disps(WX), DY = all_disps(WY);
    vector<Mask> Yb = wblocks(WY), Xb = wblocks(WX);
    // continuaciones de cada X
    for (size_t i = 0; i < DX.size(); i += 17) {
      Pref XP;
      make_pref(DX[i], XP);
      set<int> got;
      int seq[16];
      auto cb = [&](int* s, int r) {
        (void)s;
        got.insert(r);
        return false;
      };
      enum_cont(Yb, XP, 1u << k, 0, 0, 0, 0, 0, seq, cb);
      set<int> lit;
      for (auto& Y : DY)
        if (trans_lit(DX[i], Y, k)) lit.insert(disp_rank(Yb, Y));
      pruebas++;
      if (got != lit) difc++;
    }
    // predecesores de cada Y
    for (size_t i = 0; i < DY.size(); i += 29) {
      Pref YP;
      make_pref(DY[i], YP);
      set<int> got;
      int seq[16];
      auto cb = [&](int* s, int r) {
        (void)s;
        got.insert(r);
        return false;
      };
      enum_pred(Xb, YP, 1u << k, 0, 0, 0, 0, 0, seq, cb);
      set<int> lit;
      for (auto& X : DX)
        if (trans_lit(X, DY[i], k)) lit.insert(disp_rank(Xb, X));
      pruebas++;
      if (got != lit) difp++;
    }
  }
  printf("enumeradores_contra_literal: pruebas=%lld dif_continuaciones=%lld dif_predecesores=%lld\n", pruebas,
         difc, difp);
  CHECK(difc == 0 && difp == 0, "enumeradores distintos de la literal");

  // find_E contra la literal: B al azar de c=7 y c=8 con su ventana.
  long long pr = 0, df = 0;
  for (int c = 7; c <= 8; c++)
    for (const Win& q : windows(c)) {
      Bruto br;
      br.init(q);
      vector<Mask> Eb = wblocks(wW2(q));
      for (size_t i = 0; i < br.Bs.size(); i += 13) {
        pr++;
        if (find_E(br.Bs[i], Eb, c - 1, nullptr) != (bool)br.alive[i]) df++;
      }
    }
  printf("dp_de_un_paso_contra_literal: pruebas=%lld diferencias=%lld\n", pr, df);
  CHECK(df == 0, "find_E distinto");
  printf("parte0_procesador_s=%.1f\n", cpu() - t0);
}


// =====================================================================
// Parte 1: clases de cerradas. Clase (c,t): las C cerradas de todo par
// (W_{c-2}, q), con q de la familia 6 y t parejas en W_{c-2}.
// =====================================================================
struct Ent {
  Win q;
  Word W0;
  vector<Mask> C;
};
static string ckey(const Win& q, const vector<Mask>& C) {
  string s;
  s.push_back((char)q.c);
  s.push_back((char)q.p);
  s.push_back((char)q.w);
  s.push_back((char)q.x);
  s.push_back((char)q.y);
  for (Mask b : C) {
    int lo = __builtin_ctz(b);
    int hi = pc(b) == 2 ? 31 - __builtin_clz(b) : 15;
    s.push_back((char)(lo | (hi << 4)));
  }
  return s;
}
static string pkey(const Win& q, const Word& W0) {
  string s;
  s.push_back((char)q.c);
  s.push_back((char)q.p);
  s.push_back((char)q.w);
  s.push_back((char)q.x);
  s.push_back((char)q.y);
  for (int i = 0; i < W0.L; i++) s.push_back((char)W0.m[i]);
  return s;
}
// Quita las letras de R (sueltas o parejas enteras de W0, fuera de la ventana) y renumera.
static Ent remove_letters(const Ent& e, Mask R) {
  auto f = [&](int a) { return a - pc(R & ((1u << a) - 1)); };
  CHECK((R & winmask(e.q)) == 0, "quitar una letra de la ventana");
  Ent r;
  r.q = {e.q.c - pc(R), f(e.q.p), f(e.q.w), f(e.q.x), f(e.q.y)};
  r.W0 = wempty(e.W0.L - pc(R));
  for (int a = 0; a < e.W0.L; a++) {
    if (R >> a & 1) {
      if (e.W0.m[a] >= 0) CHECK(R >> e.W0.m[a] & 1, "quitar media pareja");
      continue;
    }
    if (e.W0.m[a] > a) wpair(r.W0, f(a), f(e.W0.m[a]));
  }
  for (Mask b : e.C) {
    if (b & R) {
      CHECK((b & R) == b, "bloque partido al quitar");
      continue;
    }
    Mask nb = 0;
    for (Mask t = b; t; t &= t - 1) nb |= 1u << f(__builtin_ctz(t));
    r.C.push_back(nb);
  }
  return r;
}
// Inserta un bloque nuevo con los rótulos de Rn (uno o dos), en todo lugar.
static void insert_block(const Ent& e, Mask Rn, vector<Ent>& out) {
  int c = e.q.c + pc(Rn);
  int g[16], j = 0;
  for (int lab = 0; lab <= c - 3; lab++)
    if (!(Rn >> lab & 1)) g[j++] = lab;
  CHECK(j == e.q.c - 2, "insertar: rotulos");
  Ent base;
  base.q = {c, g[e.q.p], g[e.q.w], g[e.q.x], g[e.q.y]};
  base.W0 = wempty(c - 2);
  for (int a = 0; a < e.W0.L; a++)
    if (e.W0.m[a] > a) wpair(base.W0, g[a], g[e.W0.m[a]]);
  if (pc(Rn) == 2) wpair(base.W0, __builtin_ctz(Rn), 31 - __builtin_clz(Rn));
  vector<Mask> Cr;
  for (Mask b : e.C) {
    Mask nb = 0;
    for (Mask t = b; t; t &= t - 1) nb |= 1u << g[__builtin_ctz(t)];
    Cr.push_back(nb);
  }
  for (size_t pos = 0; pos <= Cr.size(); pos++) {
    Ent x = base;
    x.C = Cr;
    x.C.insert(x.C.begin() + pos, Rn);
    out.push_back(x);
  }
}
static bool pair_compatible(const Win& q, const Word& W0) {
  vector<Mask> T = window_triples(q);
  add_triples(q.c - 2, W0, T);
  return compat(T);
}

struct Clase {
  int c, t;
  vector<Ent> L;
  unordered_set<string> K;
  long long pares_con_cerradas = 0;
  void build_keys() {
    K.clear();
    set<string> ps;
    for (auto& e : L) {
      K.insert(ckey(e.q, e.C));
      ps.insert(pkey(e.q, e.W0));
    }
    pares_con_cerradas = (long long)ps.size();
  }
};

// Decide toda C de todo par de la clase (c,t). Con mod>1, solo los pares
// con índice ≡ rem (mod mod), en el orden de este programa.
static Clase direct_class(int c, int t, int mod, int rem, long long& npares, long long& ndisp) {
  Clase K;
  K.c = c;
  K.t = t;
  npares = ndisp = 0;
  long long idx = 0;
  for (const Win& q : windows(c)) {
    for (const Word& W0 : matchings(c - 2, t)) {
      if (W0.m[q.p] >= 0 || W0.m[q.x] >= 0) continue;  // hecho (a); la compatibilidad lo exige
      if (!pair_compatible(q, W0)) continue;
      long long my = idx++;
      if (mod > 1 && my % mod != rem) continue;
      npares++;
      MOT.set(q);
      for (auto& C : all_disps(W0)) {
        ndisp++;
        if (!MOT.open_verified(C)) K.L.push_back({q, W0, C});
      }
    }
  }
  // control: la compatibilidad pide p y x sueltas (hecho (a))
  K.build_keys();
  return K;
}
static long long count_pairs_all(int c, int t) {
  long long n = 0, sinA = 0;
  for (const Win& q : windows(c))
    for (const Word& W0 : matchings(c - 2, t)) {
      bool compa = pair_compatible(q, W0);
      bool a = W0.m[q.p] < 0 && W0.m[q.x] < 0;
      if (compa) n++;
      if (compa && !a) sinA++;
    }
  CHECK(sinA == 0, "hecho (a) falla");
  return n;
}

// Herencia como filtro: toda genérica y todo bloque de afuera dejan una cerrada.
static bool herencia_ok(const Ent& e, const Clase* K1, const Clase* K2) {
  Mask win = winmask(e.q);
  for (int z = 0; z <= e.q.c - 3; z++) {
    if (win >> z & 1) continue;
    if (e.W0.m[z] < 0) {
      Ent r = remove_letters(e, 1u << z);
      if (!K1 || !K1->K.count(ckey(r.q, r.C))) return false;
    } else if (e.W0.m[z] > z && !(win >> e.W0.m[z] & 1)) {
      Ent r = remove_letters(e, (1u << z) | (1u << e.W0.m[z]));
      if (!K2 || !K2->K.count(ckey(r.q, r.C))) return false;
    }
  }
  return true;
}
static Clase gen_class(int c, int t, const Clase* K1, const Clase* K2, long long& ncand, long long& ndec,
                       const set<string>* only_pairs = nullptr) {
  Clase K;
  K.c = c;
  K.t = t;
  map<string, Ent> cand;
  vector<Ent> tmp;
  if (K1)
    for (auto& e : K1->L)
      for (int r = 0; r <= c - 3; r++) {
        tmp.clear();
        insert_block(e, 1u << r, tmp);
        for (auto& x : tmp) cand.emplace(ckey(x.q, x.C), x);
      }
  if (K2)
    for (auto& e : K2->L)
      for (int r1 = 0; r1 <= c - 3; r1++)
        for (int r2 = r1 + 1; r2 <= c - 3; r2++) {
          tmp.clear();
          insert_block(e, (1u << r1) | (1u << r2), tmp);
          for (auto& x : tmp) cand.emplace(ckey(x.q, x.C), x);
        }
  ncand = (long long)cand.size();
  ndec = 0;
  // agrupa por ventana para reusar el motor
  vector<const Ent*> pass;
  for (auto& kv : cand) {
    const Ent& e = kv.second;
    CHECK(wpairs(e.W0) == t && pair_compatible(e.q, e.W0), "candidata fuera de la clase");
    if (only_pairs && !only_pairs->count(pkey(e.q, e.W0))) continue;
    if (!herencia_ok(e, K1, K2)) continue;
    pass.push_back(&e);
  }
  sort(pass.begin(), pass.end(), [](const Ent* a, const Ent* b) {
    auto ka = make_tuple(a->q.p, a->q.w, a->q.x, a->q.y), kb = make_tuple(b->q.p, b->q.w, b->q.x, b->q.y);
    if (ka != kb) return ka < kb;
    return ckey(a->q, a->C) < ckey(b->q, b->C);
  });
  for (const Ent* e : pass) {
    ndec++;
    MOT.set(e->q);
    if (!MOT.open_verified(e->C)) K.L.push_back(*e);
  }
  K.build_keys();
  return K;
}
// ¿Cumple cada cerrada lo que dice el Lema de generación?
static long long check_generation_lemma(const Clase& K, const Clase* K1, const Clase* K2) {
  long long fallan = 0;
  for (auto& e : K.L) {
    bool ok = false;
    Mask win = winmask(e.q);
    for (int z = 0; z <= e.q.c - 3 && !ok; z++) {
      if (win >> z & 1) continue;
      if (e.W0.m[z] < 0) {
        Ent r = remove_letters(e, 1u << z);
        if (K1 && K1->K.count(ckey(r.q, r.C))) ok = true;
      } else if (e.W0.m[z] > z && !(win >> e.W0.m[z] & 1)) {
        Ent r = remove_letters(e, (1u << z) | (1u << e.W0.m[z]));
        if (K2 && K2->K.count(ckey(r.q, r.C))) ok = true;
      }
    }
    if (!ok) fallan++;
  }
  return fallan;
}
// Herencia completa en una clase: partir cada pareja (dos órdenes) deja una cerrada.
static long long check_split(const Clase& K, long long& probadas) {
  long long fallan = 0;
  probadas = 0;
  for (auto& e : K.L) {
    MOT.set(e.q);
    for (size_t i = 0; i < e.C.size(); i++) {
      if (pc(e.C[i]) != 2) continue;
      Mask a = e.C[i] & (0u - e.C[i]), b = e.C[i] ^ a;
      for (int o = 0; o < 2; o++) {
        vector<Mask> C2 = e.C;
        C2[i] = o ? b : a;
        C2.insert(C2.begin() + i + 1, o ? a : b);
        probadas++;
        if (MOT.open_verified(C2)) fallan++;
      }
    }
  }
  return fallan;
}

static Clase CL[13][6];
static bool HAVE[13][6];
// Herencia completa: toda genérica de una cerrada deja una cerrada de la clase de abajo.
static long long check_remove_generic(const Clase& K, const Clase& K1, long long& probadas) {
  long long fallan = 0;
  probadas = 0;
  for (auto& e : K.L) {
    Mask win = winmask(e.q);
    for (int z = 0; z <= e.q.c - 3; z++) {
      if ((win >> z & 1) || e.W0.m[z] >= 0) continue;
      probadas++;
      Ent r = remove_letters(e, 1u << z);
      if (!K1.K.count(ckey(r.q, r.C))) fallan++;
    }
  }
  return fallan;
}

static void print_class(const char* modo, const Clase& K, long long cand, long long dec) {
  printf("clase (%d,%d) %s: pares_con_cerradas=%lld cerradas=%zu candidatas=%lld decisiones=%lld\n", K.c, K.t, modo,
         K.pares_con_cerradas, K.L.size(), cand, dec);
}
static bool same_set(const Clase& A, const Clase& B, long long& faltan, long long& sobran) {
  faltan = sobran = 0;
  for (auto& k : A.K)
    if (!B.K.count(k)) faltan++;
  for (auto& k : B.K)
    if (!A.K.count(k)) sobran++;
  return faltan == 0 && sobran == 0;
}

static void parte1(bool hasta11, bool con12) {
  double t0 = cpu();
  printf("\n== Parte 1. Clases de cerradas ==\n");
  long long np, nd, cand, dec, f, s;
  // pares por clase, con el hecho (a) controlado
  int cls[][2] = {{7, 1}, {8, 2}, {9, 2}, {10, 3}, {11, 3}, {12, 4}};
  for (auto& ct : cls) {
    if (ct[0] == 12 && !con12) continue;
    printf("pares_de_la_clase (%d,%d): %lld (hecho (a) sin fallas: p y x sueltas en W_{c-2})\n", ct[0], ct[1],
           count_pairs_all(ct[0], ct[1]));
  }
  // directas
  CL[7][1] = direct_class(7, 1, 1, 0, np, nd);
  HAVE[7][1] = true;
  print_class("directa", CL[7][1], 0, nd);
  CL[8][2] = direct_class(8, 2, 1, 0, np, nd);
  HAVE[8][2] = true;
  print_class("directa", CL[8][2], 0, nd);
  // (9,2): generación y validación directa completa
  CL[9][2] = gen_class(9, 2, &CL[8][2], &CL[7][1], cand, dec);
  HAVE[9][2] = true;
  print_class("generacion", CL[9][2], cand, dec);
  double t1 = cpu();
  Clase D92 = direct_class(9, 2, 1, 0, np, nd);
  bool eq = same_set(D92, CL[9][2], f, s);
  printf("validacion (9,2): pares=%lld disposiciones=%lld cerradas_directas=%zu faltan=%lld sobran=%lld iguales=%d procesador_s=%.1f\n",
         np, nd, D92.L.size(), f, s, (int)eq, cpu() - t1);
  CHECK(eq, "(9,2) distinta");
  // (10,3)
  CL[10][3] = gen_class(10, 3, nullptr, &CL[8][2], cand, dec);
  HAVE[10][3] = true;
  print_class("generacion", CL[10][3], cand, dec);
  t1 = cpu();
  Clase D103 = direct_class(10, 3, 1, 0, np, nd);
  eq = same_set(D103, CL[10][3], f, s);
  printf("validacion (10,3): pares=%lld disposiciones=%lld cerradas_directas=%zu faltan=%lld sobran=%lld iguales=%d procesador_s=%.1f\n",
         np, nd, D103.L.size(), f, s, (int)eq, cpu() - t1);
  CHECK(eq, "(10,3) distinta");
  // Lema de generación y herencia sobre las listas directas
  printf("lema_de_generacion_sobre_directas: (9,2) fallan=%lld; (10,3) fallan=%lld\n",
         check_generation_lemma(D92, &CL[8][2], &CL[7][1]), check_generation_lemma(D103, nullptr, &CL[8][2]));
  long long pr1, pr2;
  long long f1 = check_split(D92, pr1), f2 = check_split(D103, pr2);
  printf("herencia_partir_parejas: (9,2) probadas=%lld abiertas=%lld; (10,3) probadas=%lld abiertas=%lld\n", pr1, f1,
         pr2, f2);
  long long pg, fg = check_remove_generic(D92, CL[8][2], pg);
  printf("herencia_quitar_genericas: (9,2) probadas=%lld fuera_de_(8,2)=%lld; (10,3) no tiene genericas\n", pg, fg);
  if (hasta11) {
    t1 = cpu();
    CL[11][3] = gen_class(11, 3, &CL[10][3], &CL[9][2], cand, dec);
    HAVE[11][3] = true;
    print_class("generacion", CL[11][3], cand, dec);
    printf("procesador_generacion_11_s=%.1f\n", cpu() - t1);
  }
  if (con12) {
    t1 = cpu();
    CL[12][4] = gen_class(12, 4, nullptr, &CL[10][3], cand, dec);
    HAVE[12][4] = true;
    print_class("generacion", CL[12][4], cand, dec);
    printf("procesador_generacion_12_s=%.1f\n", cpu() - t1);
  }
  printf("motor: llamadas=%lld cadenas_verificadas=%lld\n", MOT.llamadas, MOT.verificadas);
  printf("parte1_procesador_s=%.1f\n", cpu() - t0);
}

// Muestra directa de (11,3): pares con índice ≡ rem (mod mod).
static void muestra11(int mod, int rem) {
  double t1 = cpu();
  long long np, nd;
  Clase D = direct_class(11, 3, mod, rem, np, nd);
  long long faltan = 0;
  set<string> ps;
  for (auto& e : D.L) {
    ps.insert(pkey(e.q, e.W0));
    if (!CL[11][3].K.count(ckey(e.q, e.C))) faltan++;
  }
  // y al revés, en los pares de la muestra
  set<string> muestra_pares;
  {
    long long idx = 0;
    for (const Win& q : windows(11))
      for (const Word& W0 : matchings(9, 3)) {
        if (W0.m[q.p] >= 0 || W0.m[q.x] >= 0) continue;
        if (!pair_compatible(q, W0)) continue;
        long long my = idx++;
        if (my % mod == rem) muestra_pares.insert(pkey(q, W0));
      }
  }
  long long sobran = 0, gen_en_muestra = 0;
  for (auto& e : CL[11][3].L)
    if (muestra_pares.count(pkey(e.q, e.W0))) {
      gen_en_muestra++;
      if (!D.K.count(ckey(e.q, e.C))) sobran++;
    }
  printf("validacion (11,3) muestra uno de cada %d (resto %d): pares=%lld disposiciones=%lld cerradas_directas=%zu "
         "pares_con_cerradas=%zu generadas_en_esos_pares=%lld faltan_en_generacion=%lld sobran_en_generacion=%lld procesador_s=%.1f\n",
         mod, rem, np, nd, D.L.size(), ps.size(), gen_en_muestra, faltan, sobran, cpu() - t1);
  CHECK(faltan == 0, "falta una cerrada de (11,3) en la generacion");
}

// =====================================================================
// Parte 2: el recorrido de cuatro palabras y de cinco palabras.
// Excepción: D de W_{c-3} viva, sin cadena de tres pasos.
// D' atascada: tiene D' -> D -> C y ninguna continuación suya tiene
// cadena de tres pasos.
// =====================================================================
static void perm_unrank(int r, int k, int* seq) {
  uint32_t used = 0;
  for (int i = 0; i < k; i++) {
    int d = r / FACT[k - 1 - i];
    r %= FACT[k - 1 - i];
    for (int b = 0; b < k; b++)
      if (!(used >> b & 1)) {
        if (d == 0) {
          seq[i] = b;
          used |= 1u << b;
          break;
        }
        d--;
      }
  }
}
struct ParD {
  Win q;
  Word W0;
  vector<Mask> W0b;
  int k0;
  vector<uint8_t> closed;
  vector<vector<int>> closedSeq;
  vector<uint8_t> openv;
};
static vector<ParD> build_pairs(const vector<Ent>& L) {
  map<string, ParD> mp;
  for (auto& e : L) {
    string k = pkey(e.q, e.W0);
    auto it = mp.find(k);
    if (it == mp.end()) {
      ParD P;
      P.q = e.q;
      P.W0 = e.W0;
      P.W0b = wblocks(e.W0);
      P.k0 = (int)P.W0b.size();
      P.closed.assign(FACT[P.k0], 0);
      P.openv.assign(FACT[P.k0], 0);
      it = mp.emplace(k, P).first;
    }
    ParD& P = it->second;
    int seq[16];
    for (int i = 0; i < P.k0; i++) {
      seq[i] = -1;
      for (int j = 0; j < P.k0; j++)
        if (P.W0b[j] == e.C[i]) seq[i] = j;
      CHECK(seq[i] >= 0, "bloque de C ajeno");
    }
    int r = perm_rank(seq, P.k0);
    CHECK(!P.closed[r], "cerrada repetida");
    P.closed[r] = 1;
    P.closedSeq.push_back(vector<int>(seq, seq + P.k0));
  }
  vector<ParD> out;
  for (auto& kv : mp) out.push_back(kv.second);
  return out;
}
struct TStats {
  long long pares = 0, cerradas = 0, Vcompat = 0, preds = 0, exc = 0, cuat = 0, pm = 0, cuatU = 0, dprime = 0,
            stuck = 0, dc_ver = 0, wit = 0, wit_ver = 0, good = 0, good_ver = 0, open_dec = 0;
  long long G = 0, Vv = 0, Pp = 0, Xx = 0, Mm = 0, sin_z0 = 0, BE_exc = 0, BE_otro = 0;
  // modo completo
  long long fD = 0, fpreds = 0, fexc = 0, fdead = 0, fDp = 0, fDp_two = 0, fDp_predexc = 0, fstuck = 0,
            f_mismatch = 0;
  double tiempo = 0;
};
struct ExcRec {
  int par;
  Word V;
  vector<Mask> D;
};
static void print_stats(int c, const TStats& S) {
  printf("recorrido c=%d: pares_con_cerradas=%lld cerradas=%lld W_{c-3}_compatibles=%lld predecesores=%lld "
         "excepciones=%lld cuaternas_con_excepcion=%lld excepciones_reducibles=%lld excepciones_con_p=m=%lld "
         "cuaternas_con_W_{c-4}=%lld D'_revisadas=%lld D'_atascadas=%lld\n",
         c, S.pares, S.cerradas, S.Vcompat, S.preds, S.exc, S.cuat, S.G, S.pm, S.cuatU, S.dprime, S.stuck);
  printf("recorrido c=%d: clasificacion_z0 G=%lld V=%lld P=%lld X=%lld M=%lld sin_z0=%lld; Lema_BE: "
         "excepcion=%lld otro=%lld\n",
         c, S.G, S.Vv, S.Pp, S.Xx, S.Mm, S.sin_z0, S.BE_exc, S.BE_otro);
  printf("recorrido c=%d: D->C_de_excepciones_verificadas=%lld testigos=%lld testigos_verificados_literal=%lld "
         "no_excepciones=%lld su_continuacion_abierta_verificada=%lld abiertas_decididas_con_cadena=%lld procesador_s=%.1f\n",
         c, S.dc_ver, S.wit, S.wit_ver, S.good, S.good_ver, S.open_dec, S.tiempo);
}

static int PRINT_STUCK = 3;
static vector<uint8_t> DCLS;
static vector<uint32_t> DST;
static vector<int> DOPEN;
static uint32_t VSTAMP = 0;
static vector<uint32_t> UST;
static uint32_t USTAMP = 0;

// verif: verificar con la literal uno de cada 'verif' no excepciones y testigos (1 = todos).
static void traverse(int c, vector<ParD>& pares, bool full, int verif, TStats& S, vector<ExcRec>* recs) {
  double t0 = cpu();
  int m = c - 3, l = c - 4;
  Mask bm = 1u << m, bl = 1u << l;
  vector<Word> Vs = matchings(c - 3, -1), Us = matchings(c - 4, -1);
  DCLS.assign(FACT[c - 3], 0);
  DST.assign(FACT[c - 3], 0);
  DOPEN.assign(FACT[c - 3], -1);
  UST.assign(FACT[c - 4], 0);
  long long gcount = 0, wcount = 0;
  for (size_t pi = 0; pi < pares.size(); pi++) {
    ParD& P = pares[pi];
    S.pares++;
    S.cerradas += (long long)P.closedSeq.size();
    vector<Mask> T0 = window_triples(P.q);
    add_triples(c - 2, P.W0, T0);
    for (const Word& V : Vs) {
      vector<Mask> T1 = T0;
      add_triples(c - 3, V, T1);
      if (!compat(T1)) continue;
      S.Vcompat++;
      vector<Mask> Vb = wblocks(V);
      int kV = (int)Vb.size();
      VSTAMP++;
      // Clasifica D: 0 muerta, 1 excepción, 2 con cadena (una continuación abierta).
      auto open_check = [&](int r) {
        if (P.openv[r] == 0) {
          int cs[16];
          perm_unrank(r, P.k0, cs);
          MOT.set(P.q);
          bool op = MOT.open_verified(seq2disp(P.W0b, cs, P.k0));
          CHECK(op, "una continuacion fuera de la lista no tiene cadena");
          P.openv[r] = 1;
          S.open_dec++;
        }
      };
      auto classify = [&](const int* dseq, int drank) -> int {
        if (DST[drank] == VSTAMP) return DCLS[drank];
        Pref DP;
        make_pref_seq(Vb, dseq, kV, DP);
        int ncl = 0, openr = -1;
        int cseq[16];
        auto cb = [&](int* s, int r) {
          (void)s;
          if (P.closed[r]) {
            ncl++;
            return false;
          }
          openr = r;
          return true;
        };
        enum_cont(P.W0b, DP, bm, 0, 0, 0, 0, 0, cseq, cb);
        int cl = openr >= 0 ? 2 : (ncl ? 1 : 0);
        if (cl == 2) {
          S.good++;
          if (++gcount % verif == 0) {
            int cs[16];
            perm_unrank(openr, P.k0, cs);
            CHECK(trans_lit(seq2disp(Vb, dseq, kV), seq2disp(P.W0b, cs, P.k0), m), "D->C abierta falla la literal");
            open_check(openr);
            S.good_ver++;
          }
        }
        DST[drank] = VSTAMP;
        DCLS[drank] = (uint8_t)cl;
        DOPEN[drank] = openr;
        return cl;
      };
      vector<vector<int>> excs;
      if (full) {
        // todas las D de V, con todas sus continuaciones
        vector<int> id(kV);
        for (int i = 0; i < kV; i++) id[i] = i;
        do {
          S.fD++;
          int drank = perm_rank(id.data(), kV);
          Pref DP;
          make_pref_seq(Vb, id.data(), kV, DP);
          int ncl = 0, nop = 0;
          int cseq[16];
          auto cb = [&](int* s, int r) {
            (void)s;
            if (P.closed[r]) ncl++;
            else nop++;
            return false;
          };
          enum_cont(P.W0b, DP, bm, 0, 0, 0, 0, 0, cseq, cb);
          if (ncl) S.fpreds++;
          if (ncl && !nop) S.fexc++;
          if (!ncl && !nop) S.fdead++;
          int cl = classify(id.data(), drank);
          int cl2 = nop ? 2 : (ncl ? 1 : 0);
          if (cl != cl2) S.f_mismatch++;
        } while (next_permutation(id.begin(), id.end()));
      }
      // predecesores de las cerradas
      long long preds_here = 0;
      for (auto& cs : P.closedSeq) {
        Pref CP;
        make_pref_seq(P.W0b, cs.data(), P.k0, CP);
        int dseq[16];
        auto cb = [&](int* s, int r) {
          if (DST[r] == VSTAMP && (DCLS[r] & 4)) return false;  // ya visto como predecesor
          int cl = classify(s, r);
          DCLS[r] = (uint8_t)(cl | 4);
          preds_here++;
          if (cl == 1) excs.push_back(vector<int>(s, s + kV));
          return false;
        };
        enum_pred(Vb, CP, bm, 0, 0, 0, 0, 0, dseq, cb);
      }
      // DCLS lleva la marca 4 de predecesor; la saco para los usos siguientes
      S.preds += preds_here;
      if (excs.empty()) {
        continue;
      }
      S.cuat++;
      sort(excs.begin(), excs.end());
      for (auto& ds : excs) {
        S.exc++;
        vector<Mask> D = seq2disp(Vb, ds.data(), kV);
        if (recs) recs->push_back({(int)pi, V, D});
        if (P.q.p == m) S.pm++;
        // D -> C literal en toda continuación; todas cerradas
        Pref DP;
        make_pref(D, DP);
        int cseq[16];
        long long nc = 0;
        auto cb = [&](int* s, int r) {
          CHECK(P.closed[r], "excepcion con continuacion abierta");
          CHECK(trans_lit(D, seq2disp(P.W0b, s, P.k0), m), "D->C de excepcion falla la literal");
          nc++;
          return false;
        };
        enum_cont(P.W0b, DP, bm, 0, 0, 0, 0, 0, cseq, cb);
        CHECK(nc > 0, "excepcion sin continuacion");
        S.dc_ver += nc;
        // clasificación de z0: la letra suelta de W0 fuera de p y x
        int z0 = -1;
        for (int a = 0; a <= c - 3; a++)
          if (P.W0.m[a] < 0 && a != P.q.p && a != P.q.x) z0 = a;
        if (z0 < 0) { S.sin_z0++; continue; }
        if (z0 == P.q.w || z0 == P.q.y) { S.Vv++; continue; }
        if (z0 == m) { S.Mm++; continue; }
        if (V.m[z0] >= 0) { S.Pp++; continue; }
        // D - z0 en W0 - z0
        Ent e0{P.q, P.W0, {}};
        Ent r0 = remove_letters(e0, 1u << z0);
        auto f = [&](int a) { return a - (a > z0); };
        vector<Mask> Dz;
        for (Mask b : D) {
          if (b == (1u << z0)) continue;
          Mask nb = 0;
          for (Mask t = b; t; t &= t - 1) nb |= 1u << f(__builtin_ctz(t));
          Dz.push_back(nb);
        }
        Pref DZ;
        make_pref(Dz, DZ);
        vector<Mask> W0zb = wblocks(r0.W0);
        long long ncz = 0, nclz = 0;
        int sq[16];
        auto cbz = [&](int* s, int r) {
          (void)r;
          ncz++;
          vector<Mask> Cz = seq2disp(W0zb, s, (int)W0zb.size());
          if (HAVE[c - 1][3] && CL[c - 1][3].K.count(ckey(r0.q, Cz))) nclz++;
          return false;
        };
        enum_cont(W0zb, DZ, 1u << (m - 1), 0, 0, 0, 0, 0, sq, cbz);
        if (ncz == 0) { S.Xx++; continue; }
        S.G++;
        // Lema BE: D - z0 es una excepción con cima c-1
        Word Vz = wempty(c - 4);
        for (int a = 0; a < c - 3; a++)
          if (a != z0 && V.m[a] > a) wpair(Vz, f(a), f(V.m[a]));
        vector<Mask> Tz = window_triples(r0.q);
        add_triples(c - 3, r0.W0, Tz);
        add_triples(c - 4, Vz, Tz);
        CHECK(compat(Tz), "Lema BE: cuaterna bajada incompatible");
        if (nclz == ncz) S.BE_exc++;
        else S.BE_otro++;
      }
      // cinco palabras
      for (const Word& U : Us) {
        vector<Mask> T2 = T1;
        add_triples(c - 4, U, T2);
        if (!compat(T2)) continue;
        S.cuatU++;
        vector<Mask> Ub = wblocks(U);
        int kU = (int)Ub.size();
        USTAMP++;
        auto stuck_check = [&](const int* dpseq, int dprank) -> int {
          // 1 = atascada, 0 = tiene testigo
          (void)dprank;
          Pref DPp;
          make_pref_seq(Ub, dpseq, kU, DPp);
          int vseq[16], wr = -1;
          int wseq[16];
          auto cb = [&](int* s, int r) {
            int cl = classify(s, r) & 3;
            if (cl == 2) {
              wr = r;
              memcpy(wseq, s, sizeof(int) * kV);
              return true;
            }
            return false;
          };
          enum_cont(Vb, DPp, bl, 0, 0, 0, 0, 0, vseq, cb);
          if (wr < 0) return 1;
          S.wit++;
          if (++wcount % verif == 0) {
            vector<Mask> Dp = seq2disp(Ub, dpseq, kU), Dt = seq2disp(Vb, wseq, kV);
            int cs[16];
            perm_unrank(DOPEN[wr], P.k0, cs);
            vector<Mask> Ct = seq2disp(P.W0b, cs, P.k0);
            CHECK(trans_lit(Dp, Dt, l), "testigo D'->D falla la literal");
            CHECK(trans_lit(Dt, Ct, m), "testigo D->C falla la literal");
            CHECK(!P.closed[DOPEN[wr]], "testigo con C cerrada");
            open_check(DOPEN[wr]);
            S.wit_ver++;
          }
          return 0;
        };
        for (auto& ds : excs) {
          vector<Mask> D = seq2disp(Vb, ds.data(), kV);
          Pref DP;
          make_pref(D, DP);
          int us[16];
          auto cb = [&](int* s, int r) {
            if (UST[r] == USTAMP) return false;
            UST[r] = USTAMP;
            S.dprime++;
            if (stuck_check(s, r)) {
              S.stuck++;
              string dps = dstr(seq2disp(Ub, s, kU));
              bool ej = wstr(P.W0) == "{0,5}{1,2}{3,4}{6,8}" &&
                        ((wstr(V) == "{0,7}{2,5}{3,8}" && dps == "5 4 1 3 0 2 6 7") ||
                         (wstr(V) == "{0,8}{1,5}{2,7}" && dps == "1 2 3 5 4 6 0 7"));
              if (PRINT_STUCK-- > 0 || ej) printf("ATASCADA c=%d q=(%d,%d,%d,%d) W0=%s V=%s U=%s D'=%s\n", c, P.q.p, P.q.w, P.q.x, P.q.y,
                     wstr(P.W0).c_str(), wstr(V).c_str(), wstr(U).c_str(), dstr(seq2disp(Ub, s, kU)).c_str());
            }
            return false;
          };
          enum_pred(Ub, DP, bl, 0, 0, 0, 0, 0, us, cb);
        }
        if (full) {
          // toda D' de U, por la definición
          vector<int> id(kU);
          for (int i = 0; i < kU; i++) id[i] = i;
          do {
            S.fDp++;
            int r = perm_rank(id.data(), kU);
            Pref DPp;
            make_pref_seq(Ub, id.data(), kU, DPp);
            bool alive = false, good = false, pexc = false;
            int vseq[16];
            auto cb = [&](int* s, int rr) {
              int cl = classify(s, rr) & 3;
              if (cl) alive = true;
              if (cl == 2) good = true;
              if (cl == 1) pexc = true;
              return false;
            };
            enum_cont(Vb, DPp, bl, 0, 0, 0, 0, 0, vseq, cb);
            if (alive) S.fDp_two++;
            if (pexc) S.fDp_predexc++;
            if (alive && !good) S.fstuck++;
            if (pexc != (UST[r] == USTAMP)) S.f_mismatch++;
          } while (next_permutation(id.begin(), id.end()));
        }
      }
    }
  }
  S.tiempo = cpu() - t0;
}

// =====================================================================
// Parte 3: c=12 con cuatro parejas (§8 de la nota).
// =====================================================================
// Transición literal sin memoria dinámica, con prefijos ya armados.
static bool trans_lit_pref(const Mask* PD, int nD, const Mask* PE, int nE, int h) {
  for (int i = 0; i < nD; i++) {
    Mask P = PD[i];
    int sp = pc(P);
    bool ok = false;
    for (int j = 0; j < nE && !ok; j++) {
      Mask V = PE[j];
      int sv = pc(V);
      if (sv == sp && gale_lit(P, V)) ok = true;
      else if (sv == sp + 1 && gale_lit(V, P | (1u << h))) ok = true;
    }
    if (!ok) return false;
  }
  return true;
}
// Decisión semiliteral de C: toda B (todas las disposiciones de W_{c-1}) con C -> B literal;
// para cada una, la programación dinámica literal de un paso (find_E).
static map<string, array<long long, 3>> SLCACHE;
static void decide_semiliteral_raw(const Win& q, const vector<Mask>& C, long long& nB, long long& nCont, long long& nViva);
static void decide_semiliteral(const Win& q, const vector<Mask>& C, long long& nB, long long& nCont, long long& nViva) {
  string k = to_string(q.c) + to_string(q.p) + to_string(q.w) + to_string(q.x) + to_string(q.y) + ":" + dstr(C);
  auto it = SLCACHE.find(k);
  if (it == SLCACHE.end()) {
    decide_semiliteral_raw(q, C, nB, nCont, nViva);
    SLCACHE[k] = {nB, nCont, nViva};
  } else {
    nB = it->second[0];
    nCont = it->second[1];
    nViva = it->second[2];
  }
}
static void decide_semiliteral_raw(const Win& q, const vector<Mask>& C, long long& nB, long long& nCont, long long& nViva) {
  vector<Mask> Bb = wblocks(wW1(q)), Eb = wblocks(wW2(q));
  int k = (int)Bb.size();
  Mask PC[24];
  int nC = 0;
  PC[nC++] = 0;
  for (Mask b : C) { PC[nC] = PC[nC - 1] | b; nC++; }
  vector<int> id(k);
  for (int i = 0; i < k; i++) id[i] = i;
  nB = nCont = nViva = 0;
  Mask PB[24];
  do {
    nB++;
    PB[0] = 0;
    for (int i = 0; i < k; i++) PB[i + 1] = PB[i] | Bb[id[i]];
    if (!trans_lit_pref(PC, nC, PB, k + 1, q.c - 2)) continue;
    nCont++;
    vector<Mask> B;
    for (int i = 0; i < k; i++) B.push_back(Bb[id[i]]);
    if (find_E(B, Eb, q.c - 1, nullptr)) nViva++;
  } while (next_permutation(id.begin(), id.end()));
}
static vector<Mask> parse_disp(const char* s) {
  vector<Mask> D;
  const char* p = s;
  while (*p) {
    if (*p == ' ') { p++; continue; }
    if (*p == '[') {
      int a, b, n;
      sscanf(p, "[%d %d]%n", &a, &b, &n);
      D.push_back((1u << a) | (1u << b));
      p += n;
    } else {
      int a, n;
      sscanf(p, "%d%n", &a, &n);
      D.push_back(1u << a);
      p += n;
    }
  }
  return D;
}
static Word parse_word(int L, const vector<pair<int, int>>& ps) {
  Word w = wempty(L);
  for (auto& pr : ps) wpair(w, pr.first, pr.second);
  return w;
}
static void ejemplo12(const char* nombre, const Word& W8, const Word& W9, const char* dprime, bool semiliteral) {
  Win q{12, 9, 6, 7, 8};
  Word W10 = parse_word(10, {{0, 5}, {1, 2}, {3, 4}, {6, 8}});
  Word W11 = wW1(q), W12 = wW2(q);
  CHECK(wstr(W11) == "{9,10}" && wstr(W12) == "{6,9}{7,10}{8,11}", "ventana del ejemplo");
  vector<Mask> T;
  add_triples(8, W8, T);
  add_triples(9, W9, T);
  add_triples(10, W10, T);
  add_triples(11, W11, T);
  add_triples(12, W12, T);
  bool comp = compat(T);
  vector<Mask> Dp = parse_disp(dprime);
  printf("%s: W8=%s W9=%s W10=%s W11=%s W12=%s compatibles=%d D'=%s\n", nombre, wstr(W8).c_str(), wstr(W9).c_str(),
         wstr(W10).c_str(), wstr(W11).c_str(), wstr(W12).c_str(), (int)comp, dstr(Dp).c_str());
  CHECK(comp, "ejemplo incompatible");
  auto D9 = all_disps(W9), D10 = all_disps(W10);
  int ncont = 0, nviva = 0;
  for (auto& D : D9) {
    if (!trans_lit(Dp, D, 8)) continue;
    ncont++;
    vector<vector<Mask>> Cs;
    for (auto& C : D10)
      if (trans_lit(D, C, 9)) Cs.push_back(C);
    if (Cs.empty()) continue;
    nviva++;
    printf("  continuacion viva D=%s, con %zu continuaciones en W10\n", dstr(D).c_str(), Cs.size());
    for (auto& C : Cs) {
      MOT.set(q);
      bool ab = MOT.open_verified(C);
      printf("    C=%s motor_del_revisor=%s", dstr(C).c_str(), ab ? "abierta" : "cerrada");
      if (semiliteral) {
        long long nB, nc, nv;
        double t1 = cpu();
        decide_semiliteral(q, C, nB, nc, nv);
        printf(" semiliteral: B_recorridas=%lld continuaciones_B=%lld B_vivas=%lld (%.1f s)", nB, nc, nv, cpu() - t1);
        CHECK((nv > 0) == ab, "motor y semiliteral distintos");
      }
      printf("\n");
    }
  }
  printf("  %s: continuaciones_de_D'=%d vivas=%d\n", nombre, ncont, nviva);
}
static void parte3(bool semiliteral) {
  double t0 = cpu();
  printf("\n== Parte 3. c=12 con cuatro parejas ==\n");
  Word W8 = wempty(8);
  ejemplo12("ejemplo_1", W8, parse_word(9, {{0, 7}, {2, 5}, {3, 8}}), "5 4 1 3 0 2 6 7", semiliteral);
  ejemplo12("ejemplo_2", W8, parse_word(9, {{0, 8}, {1, 5}, {2, 7}}), "1 2 3 5 4 6 0 7", semiliteral);
  // El par completo del §8.
  Win q{12, 9, 6, 7, 8};
  Word W10 = parse_word(10, {{0, 5}, {1, 2}, {3, 4}, {6, 8}});
  CHECK(pair_compatible(q, W10), "par del 8 incompatible");
  vector<Ent> L;
  long long nd = 0;
  MOT.set(q);
  for (auto& C : all_disps(W10)) {
    nd++;
    if (!MOT.open_verified(C)) L.push_back({q, W10, C});
  }
  long long enclase = 0, iguales = 0;
  if (HAVE[12][4]) {
    string pk = pkey(q, W10);
    set<string> mine;
    for (auto& e : L) mine.insert(ckey(e.q, e.C));
    for (auto& e : CL[12][4].L)
      if (pkey(e.q, e.W0) == pk) {
        enclase++;
        if (mine.count(ckey(e.q, e.C))) iguales++;
      }
  }
  printf("par_del_8: disposiciones=%lld cerradas_directas=%zu cerradas_de_la_clase_(12,4)_en_el_par=%lld comunes=%lld\n",
         nd, L.size(), enclase, iguales);
  if (semiliteral) {
    long long cerradas_sl = 0;
    double t1 = cpu();
    for (auto& e : L) {
      long long nB, nc, nv;
      decide_semiliteral(q, e.C, nB, nc, nv);
      CHECK(nB == 3628800, "semiliteral: no recorrio toda B");
      if (nv == 0) cerradas_sl++;
    }
    printf("par_del_8: las %zu cerradas del motor, decididas con la semiliteral (toda B de W11): cerradas=%lld (%.1f s)\n",
           L.size(), cerradas_sl, cpu() - t1);
    CHECK(cerradas_sl == (long long)L.size(), "semiliteral distinta del motor en el par del 8");
  }
  vector<ParD> P12 = build_pairs(L);
  TStats S;
  PRINT_STUCK = 3;
  traverse(12, P12, false, 1, S, nullptr);
  print_stats(12, S);
  printf("parte3_procesador_s=%.1f\n", cpu() - t0);
}
// Recorrido de toda la clase (12,4): no lo hace la nota.
static void parte3b(int lim) {
  double t0 = cpu();
  printf("\n== Parte 3b. Toda la clase (12,4) a cuatro pasos (fuera de la nota) ==\n");
  vector<ParD> P = build_pairs(CL[12][4].L);
  if (lim > 0 && lim < (int)P.size()) P.resize(lim);
  TStats T;
  long long pares_con_atascadas = 0;
  map<string, long long> porW0;
  PRINT_STUCK = 0;
  for (size_t i = 0; i < P.size(); i++) {
    vector<ParD> uno{P[i]};
    TStats S;
    traverse(12, uno, false, 1, S, nullptr);
    if (S.stuck) pares_con_atascadas++;
    printf("par %zu: q=(%d,%d,%d,%d) W0=%s cerradas=%lld excepciones=%lld cuaternas_con_W8=%lld D'=%lld atascadas=%lld\n", i,
           P[i].q.p, P[i].q.w, P[i].q.x, P[i].q.y, wstr(P[i].W0).c_str(), S.cerradas, S.exc, S.cuatU, S.dprime, S.stuck);
    T.pares += S.pares; T.cerradas += S.cerradas; T.Vcompat += S.Vcompat; T.preds += S.preds; T.exc += S.exc;
    T.cuat += S.cuat; T.pm += S.pm; T.cuatU += S.cuatU; T.dprime += S.dprime; T.stuck += S.stuck; T.G += S.G;
    T.dc_ver += S.dc_ver; T.wit += S.wit; T.wit_ver += S.wit_ver; T.good += S.good; T.good_ver += S.good_ver;
    T.open_dec += S.open_dec;
  }
  T.tiempo = cpu() - t0;
  print_stats(12, T);
  printf("clase (12,4): pares=%zu pares_con_atascadas=%lld\n", P.size(), pares_con_atascadas);
  printf("parte3b_procesador_s=%.1f\n", cpu() - t0);
}

// =====================================================================
// Parte 4: los cuatro intentos fallidos del §9, con c=10.
// =====================================================================
// Transición con prefijos armados y Gale rápido (igual a la literal, parte 0).
static bool trans_fast(const Pref& X, const Pref& Y, Mask bh) {
  for (int s = 0; s <= X.size; s++) {
    if (!X.h[s]) continue;
    bool ok = (Y.h[s] && gle(X.p[s], Y.p[s])) || (Y.h[s + 1] && gle(Y.p[s + 1], X.p[s] | bh));
    if (!ok) return false;
  }
  return true;
}
// Quita la letra z de una palabra y renumera. Si z tenía pareja, la compañera queda suelta.
static Word word_minus(const Word& W, int z) {
  Word r = wempty(W.L - 1);
  auto f = [&](int a) { return a - (a > z); };
  for (int a = 0; a < W.L; a++)
    if (a != z && W.m[a] > a && W.m[a] != z) wpair(r, f(a), f(W.m[a]));
  return r;
}
// Quita de D el bloque suelto z y renumera.
static vector<Mask> disp_minus(const vector<Mask>& D, int z) {
  vector<Mask> r;
  for (Mask b : D) {
    if (b == (1u << z)) continue;
    CHECK(!(b >> z & 1), "quitar una letra con pareja en la disposicion");
    Mask nb = 0;
    for (Mask t = b; t; t &= t - 1) {
      int a = __builtin_ctz(t);
      nb |= 1u << (a - (a > z));
    }
    r.push_back(nb);
  }
  return r;
}
static Win win_minus(const Win& q, int z) {
  auto f = [&](int a) { return a - (a > z); };
  CHECK(z != q.p && z != q.w && z != q.x && z != q.y, "quitar una letra de la ventana");
  return {q.c - 1, f(q.p), f(q.w), f(q.x), f(q.y)};
}
// ¿Tiene X (disposición de W_{c-3}) una cadena de tres pasos? Decide cada
// continuación con el motor; una cadena hallada se verifica con la literal.
static bool three_step(const Win& q, const Word& W0, const vector<Mask>& X, string* out) {
  vector<Mask> W0b = wblocks(W0);
  Pref XP;
  make_pref(X, XP);
  int m = q.c - 3;
  int seq[16];
  bool found = false;
  MOT.set(q);
  auto cb = [&](int* s, int r) {
    (void)r;
    vector<Mask> C = seq2disp(W0b, s, (int)W0b.size());
    if (MOT.open_verified(C)) {
      CHECK(trans_lit(X, C, m), "X->C falla la literal");
      if (out) {
        vector<Mask> B = MOT.witnessB(), E;
        find_E(B, wblocks(wW2(q)), q.c - 1, &E);
        *out = "C=" + dstr(C) + " B=" + dstr(B) + " E=" + dstr(E);
      }
      found = true;
      return true;
    }
    return false;
  };
  enum_cont(W0b, XP, 1u << m, 0, 0, 0, 0, 0, seq, cb);
  return found;
}
static bool same_word(const Word& a, const Word& b) { return a.L == b.L && wstr(a) == wstr(b); }

static void parte4(vector<ParD>& P10, const vector<ExcRec>& recs) {
  double t0 = cpu();
  printf("\n== Parte 4. Intentos fallidos del 9, con c=10 ==\n");
  const int c = 10, l = c - 4;
  {
    // Forma publicada (el caso cruzado, 4.2): p=7, x=4, {w,y}={5,6}, {5,6} pareja de W8 y otras dos parejas en 0..3.
    long long forma = 0;
    set<string> cuats;
    for (auto& r : recs) {
      const ParD& P = P10[r.par];
      cuats.insert(pkey(P.q, P.W0) + wstr(r.V));
      bool ok = P.q.p == 7 && P.q.x == 4 && ((P.q.w == 5 && P.q.y == 6) || (P.q.w == 6 && P.q.y == 5)) &&
                P.W0.m[5] == 6 && wpairs(P.W0) == 3;
      for (int a = 0; a < 4 && ok; a++) ok = P.W0.m[a] >= 0 && P.W0.m[a] < 4;
      if (ok) forma++;
    }
    printf("forma_publicada_de_las_excepciones_c=10: excepciones=%zu cuaternas=%zu con_la_forma=%lld\n", recs.size(),
           cuats.size(), forma);
  }
  // 9.1 y 9.2
  long long n91 = 0, n91c = 0, n92 = 0, n92c = 0, n92none = 0;
  for (auto& r : recs) {
    ParD& P = P10[r.par];
    Mask win = winmask(P.q);
    bool any92 = false;
    for (int a = 0; a <= c - 3; a++) {
      int b = P.W0.m[a];
      if (b <= a || (win >> a & 1) || (win >> b & 1)) continue;
      for (int z : {a, b}) {
        if (r.V.m[z] >= 0) continue;
        n91++;
        if (three_step(win_minus(P.q, z), word_minus(P.W0, z), disp_minus(r.D, z), nullptr)) n91c++;
      }
      if (r.V.m[a] < 0 && r.V.m[b] < 0) {
        any92 = true;
        n92++;
        Win q2 = win_minus(win_minus(P.q, b), a);
        Word W2 = word_minus(word_minus(P.W0, b), a);
        if (three_step(q2, W2, disp_minus(disp_minus(r.D, b), a), nullptr)) n92c++;
      }
    }
    if (!any92) n92none++;
  }
  printf("9.1 quitar una letra de una pareja: pares_excepcion_letra=%lld con_cadena_D-z=%lld\n", n91, n91c);
  printf("9.2 quitar una pareja entera: pares_excepcion_pareja=%lld con_cadena=%lld excepciones_sin_pareja_asi=%lld\n",
         n92, n92c, n92none);
  // Ejemplos de 9.1 y 9.2
  auto find_rec = [&](const Word& V, const Word& W0, const Win& q, const char* D) -> const ExcRec* {
    vector<Mask> Dd = parse_disp(D);
    for (auto& r : recs) {
      const ParD& P = P10[r.par];
      if (P.q == q && same_word(P.W0, W0) && same_word(r.V, V) && r.D == Dd) return &r;
    }
    return nullptr;
  };
  Word W8a = parse_word(8, {{0, 1}, {2, 3}, {5, 6}});
  {
    Win q{10, 7, 5, 4, 6};
    const ExcRec* r = find_rec(parse_word(7, {{0, 2}}), W8a, q, "[0 2] 4 5 1 6 3");
    printf("ejemplo 9.1: W9=%s W10=%s D=[0 2] 4 5 1 6 3 es_excepcion=%d", wstr(wW1(q)).c_str(), wstr(wW2(q)).c_str(),
           r != nullptr);
    string ch;
    vector<Mask> Dz = disp_minus(parse_disp("[0 2] 4 5 1 6 3"), 1);
    bool ok = three_step(win_minus(q, 1), word_minus(W8a, 1), Dz, &ch);
    printf(" D-z=%s cadena_con_cima_9=%d %s\n", dstr(Dz).c_str(), ok, ch.c_str());
  }
  {
    Win q{10, 7, 5, 4, 6};
    const ExcRec* r = find_rec(parse_word(7, {{0, 4}}), W8a, q, "2 5 1 6 3 [0 4]");
    vector<Mask> Dzz = disp_minus(disp_minus(parse_disp("2 5 1 6 3 [0 4]"), 3), 2);
    Word W6 = word_minus(word_minus(W8a, 3), 2);
    string ch;
    bool ok = three_step(win_minus(win_minus(q, 3), 2), W6, Dzz, &ch);
    printf("ejemplo 9.2: D=2 5 1 6 3 [0 4] es_excepcion=%d D-z-z'=%s W6=%s cadena_con_cima_8=%d %s\n", r != nullptr,
           dstr(Dzz).c_str(), wstr(W6).c_str(), ok, ch.c_str());
  }
  // 9.3 y 9.4
  map<pair<int, string>, vector<int>> grupos;
  for (size_t i = 0; i < recs.size(); i++) grupos[{recs[i].par, wstr(recs[i].V)}].push_back((int)i);
  long long nExc = 0, sinComun = 0, conComun = 0, nUP = 0, sinRepU = 0;
  map<int, long long> hist;
  vector<Word> Us = matchings(c - 4, -1);
  Mask bl = 1u << l;
  for (auto& kv : grupos) {
    const ExcRec& r0 = recs[kv.second[0]];
    ParD& P = P10[r0.par];
    vector<Mask> Vb = wblocks(r0.V);
    int kV = (int)Vb.size();
    vector<vector<Mask>> G;
    vector<Pref> GP;
    vector<int> id(kV);
    for (int i = 0; i < kV; i++) id[i] = i;
    do {
      Pref DP;
      make_pref_seq(Vb, id.data(), kV, DP);
      bool good = false;
      int cs[16];
      auto cb = [&](int* s2, int rr) {
        (void)s2;
        if (!P.closed[rr]) {
          good = true;
          return true;
        }
        return false;
      };
      enum_cont(P.W0b, DP, 1u << (c - 3), 0, 0, 0, 0, 0, cs, cb);
      if (good) {
        G.push_back(seq2disp(Vb, id.data(), kV));
        GP.push_back(DP);
      }
    } while (next_permutation(id.begin(), id.end()));
    vector<Mask> T1 = window_triples(P.q);
    add_triples(c - 2, P.W0, T1);
    add_triples(c - 3, r0.V, T1);
    vector<Word> Uc;
    for (auto& U : Us) {
      vector<Mask> T2 = T1;
      add_triples(c - 4, U, T2);
      if (compat(T2)) Uc.push_back(U);
    }
    for (int ei : kv.second) {
      const ExcRec& r = recs[ei];
      nExc++;
      Pref DP;
      make_pref(r.D, DP);
      vector<Pref> todos;
      vector<vector<Mask>> todosD;
      vector<string> uSin;
      for (auto& U : Uc) {
        vector<Mask> Ub = wblocks(U);
        vector<Pref> pr;
        int us[16];
        auto cb = [&](int* s2, int rr) {
          (void)rr;
          Pref X;
          make_pref_seq(Ub, s2, (int)Ub.size(), X);
          pr.push_back(X);
          todosD.push_back(seq2disp(Ub, s2, (int)Ub.size()));
          return false;
        };
        enum_pred(Ub, DP, bl, 0, 0, 0, 0, 0, us, cb);
        if (pr.empty()) continue;
        nUP++;
        bool rep = false;
        for (size_t g = 0; g < G.size() && !rep; g++) {
          bool ok = true;
          for (auto& X : pr)
            if (!trans_fast(X, GP[g], bl)) { ok = false; break; }
          rep = ok;
        }
        if (!rep) {
          sinRepU++;
          uSin.push_back(wstr(U));
        }
        todos.insert(todos.end(), pr.begin(), pr.end());
      }
      int best = 99;
      vector<int> bestG;
      for (size_t g = 0; g < G.size(); g++) {
        bool ok = true;
        for (auto& X : todos)
          if (!trans_fast(X, GP[g], bl)) { ok = false; break; }
        if (!ok) continue;
        int d = 0;
        for (int i = 0; i < kV; i++)
          if (G[g][i] != r.D[i]) d++;
        if (d < best) { best = d; bestG.clear(); }
        if (d == best) bestG.push_back((int)g);
      }
      if (best == 99) sinComun++;
      else { conComun++; hist[best]++; }
      const ParD& Pq = P10[r.par];
      bool ej3 = Pq.q == Win{10, 7, 6, 4, 5} && same_word(Pq.W0, parse_word(8, {{0, 3}, {1, 2}, {5, 6}})) &&
                 same_word(r.V, parse_word(7, {{0, 5}, {1, 4}})) && r.D == parse_disp("[1 4] 3 6 2 [0 5]");
      bool ejr = Pq.q == Win{10, 7, 6, 4, 5} && same_word(Pq.W0, W8a) && same_word(r.V, parse_word(7, {{0, 2}})) &&
                 r.D == parse_disp("[0 2] 4 5 1 6 3");
      if (ej3) {
        printf("ejemplo 9.3: D=%s predecesores=%zu reemplazo_comun=%s W6_sin_reemplazo=", dstr(r.D).c_str(), todos.size(),
               best == 99 ? "no" : "si");
        for (auto& u : uSin) printf("%s ", u.c_str());
        printf("\n");
      }
      if (ejr) {
        printf("ejemplo con reemplazo: D=%s predecesores=%zu distancia_minima=%d reemplazos_a_esa_distancia:", dstr(r.D).c_str(),
               todos.size(), best);
        for (int g : bestG) {
          bool lit = true;
          for (auto& Xd : todosD) lit = lit && trans_lit(Xd, G[g], l);
          printf(" %s (literal=%d)", dstr(G[g]).c_str(), (int)lit);
        }
        printf("\n");
      }
    }
  }
  printf("9.3 reemplazo comun: excepciones=%lld sin_reemplazo_comun=%lld con_reemplazo_comun=%lld distancia_minima:", nExc,
         sinComun, conComun);
  for (auto& h : hist) printf(" %d->%lld", h.first, h.second);
  printf("\n9.4 reemplazo por W6: pares_excepcion_W6_con_predecesores=%lld sin_reemplazo=%lld\n", nUP, sinRepU);
  printf("parte4_procesador_s=%.1f\n", cpu() - t0);
}

// =====================================================================
// Parte 5: los lemas a mano, con fuerza bruta literal en casos chicos.
// Palabras al azar, sin compatibilidad: las pruebas no la usan.
// =====================================================================
static uint64_t RNG = 88172645463325252ull;
static uint32_t rnd() {
  RNG ^= RNG << 13;
  RNG ^= RNG >> 7;
  RNG ^= RNG << 17;
  return (uint32_t)RNG;
}
static Word random_word(int L, int z, int dens = 1) {
  // dens: de cada 3 letras, cuántas intentan una pareja
  Word w = wempty(L);
  for (int a = 0; a < L; a++) {
    if (a == z || w.m[a] >= 0 || (int)(rnd() % 3) >= dens) continue;
    int b = (int)(rnd() % L);
    if (b != a && b != z && w.m[b] < 0) wpair(w, a, b);
  }
  return w;
}
static vector<Mask> random_disp(const vector<Mask>& blocks) {
  vector<Mask> D = blocks;
  for (int i = (int)D.size() - 1; i > 0; i--) swap(D[i], D[rnd() % (i + 1)]);
  return D;
}
// Todas las continuaciones de X en las disposiciones de los bloques Yb.
static vector<vector<Mask>> conts(const vector<Mask>& X, const vector<Mask>& Yb, int h) {
  vector<vector<Mask>> out;
  Pref XP;
  make_pref(X, XP);
  int seq[16];
  auto cb = [&](int* s, int r) {
    (void)r;
    out.push_back(seq2disp(Yb, s, (int)Yb.size()));
    return false;
  };
  enum_cont(Yb, XP, 1u << h, 0, 0, 0, 0, 0, seq, cb);
  return out;
}
static vector<Mask> without(const vector<Mask>& blocks, Mask b) {
  vector<Mask> r;
  for (Mask x : blocks)
    if (x != b) r.push_back(x);
  return r;
}
static vector<Mask> insert_at(const vector<Mask>& D, size_t pos, Mask b) {
  vector<Mask> r(D.begin(), D.begin() + pos);
  r.push_back(b);
  r.insert(r.end(), D.begin() + pos, D.end());
  return r;
}
// Busca al azar una cadena desde X por las palabras dadas (bloques sin z).
static bool random_chain(vector<vector<Mask>>& ch, const vector<vector<Mask>>& Wb, int a, size_t i, int& presupuesto) {
  if (i + 1 == Wb.size()) return true;
  if (--presupuesto < 0) return false;
  auto cs = conts(ch[i], Wb[i + 1], a + (int)i);
  for (int j = (int)cs.size() - 1; j > 0; j--) swap(cs[j], cs[rnd() % (j + 1)]);
  for (auto& Y : cs) {
    ch.push_back(Y);
    if (random_chain(ch, Wb, a, i + 1, presupuesto)) return true;
    ch.pop_back();
  }
  return false;
}
// Prefijo de D con j bloques.
static Mask pre(const vector<Mask>& D, size_t j) {
  Mask m = 0;
  for (size_t i = 0; i < j; i++) m |= D[i];
  return m;
}
static bool serves(Mask Q, Mask V, int h) {
  if (pc(V) == pc(Q)) return gale_lit(Q, V);
  if (pc(V) == pc(Q) + 1) return gale_lit(V, Q | (1u << h));
  return false;
}
// ¿Tiene X una cadena de r pasos por los bloques Wb[1..r]? Memoria por nivel.
struct Alcance {
  vector<vector<Mask>> Wb;
  int a;
  vector<map<vector<Mask>, bool>> memo;
  bool tiene(const vector<Mask>& X, size_t i) {
    if (i + 1 == Wb.size()) return true;
    auto it = memo[i].find(X);
    if (it != memo[i].end()) return it->second;
    bool r = false;
    for (auto& Y : conts(X, Wb[i + 1], a + (int)i))
      if (tiene(Y, i + 1)) { r = true; break; }
    memo[i][X] = r;
    return r;
  }
};

static void parte5() {
  double t0 = cpu();
  printf("\n== Parte 5. Lemas con fuerza bruta literal en casos chicos ==\n");
  // A. Corolario del Lema H con 3 y 4 transiciones, como en los Lemas BE y BA:
  //    cadena sin z, prefijo Q0, servidores al azar, z justo después de cada Q_i.
  long long pruebasA = 0, fallasA = 0, cadenasA = 0;
  for (int it = 0; it < 1500; it++) {
    int r = 3 + it % 2, a = 3 + (int)(rnd() % 3), z = (int)(rnd() % a);
    vector<Word> W;
    for (int k = a; k <= a + r; k++) W.push_back(random_word(k, z));
    vector<vector<Mask>> Wb;
    for (auto& w : W) Wb.push_back(without(wblocks(w), 1u << z));
    vector<vector<Mask>> ch{random_disp(Wb[0])};
    int pres = 400;
    if (!random_chain(ch, Wb, a, 0, pres)) continue;
    cadenasA++;
    for (int rep = 0; rep < 4; rep++) {
      size_t j = rnd() % (ch[0].size() + 1);
      vector<vector<Mask>> up{insert_at(ch[0], j, 1u << z)};
      Mask Q = pre(ch[0], j);
      for (int i = 0; i + 1 < (int)ch.size(); i++) {
        vector<size_t> sv;
        for (size_t jj = 0; jj <= ch[i + 1].size(); jj++)
          if (serves(Q, pre(ch[i + 1], jj), a + i)) sv.push_back(jj);
        CHECK(!sv.empty(), "prefijo sin servidor en una transicion");
        size_t jj = sv[rnd() % sv.size()];
        up.push_back(insert_at(ch[i + 1], jj, 1u << z));
        Q = pre(ch[i + 1], jj);
      }
      pruebasA++;
      for (int i = 0; i + 1 < (int)up.size(); i++)
        if (!trans_lit(up[i], up[i + 1], a + i)) { fallasA++; break; }
    }
  }
  printf("A. Corolario del Lema H (3 y 4 transiciones): cadenas=%lld pruebas=%lld fallas=%lld\n", cadenasA, pruebasA, fallasA);
  // B. Observación del hilo (Lema H' dos veces).
  long long pruebasB = 0, hipB = 0, fallasB = 0;
  for (int it = 0; it < 3000; it++) {
    int a = 3 + (int)(rnd() % 4), z = (int)(rnd() % a);
    vector<Word> W;
    for (int k = a; k <= a + 2; k++) W.push_back(random_word(k, z));
    vector<vector<Mask>> Wb;
    for (auto& w : W) Wb.push_back(wblocks(w));
    vector<Mask> Dp = random_disp(Wb[0]);
    auto c1 = conts(Dp, Wb[1], a);
    if (c1.empty()) continue;
    vector<Mask> D = c1[rnd() % c1.size()];
    auto c2 = conts(D, Wb[2], a + 1);
    if (c2.empty()) continue;
    vector<Mask> C = c2[rnd() % c2.size()];
    pruebasB++;
    auto qz = [&](const vector<Mask>& X) {
      Mask m = 0;
      for (Mask b : X) {
        if (b == (1u << z)) break;
        m |= b;
      }
      return m;
    };
    Mask Q0 = qz(Dp), Q1 = qz(D), Q2 = qz(C);
    if (!(serves(Q0, Q1, a) && serves(Q1, Q2, a + 1))) continue;
    hipB++;
    vector<Mask> Dpz = without(Dp, 1u << z), Dz = without(D, 1u << z), Cz = without(C, 1u << z);
    if (!trans_lit(Dpz, Dz, a) || !trans_lit(Dz, Cz, a + 1)) fallasB++;
  }
  printf("B. Observacion del hilo: cadenas=%lld con_la_hipotesis=%lld fallas=%lld\n", pruebasB, hipB, fallasB);
  // C. Enunciados de los Lemas BE y BA, sin contexto: si X-z tiene cadena de r pasos, X también.
  //    r=3 es el Lema BE; r=4 es el Lema BA (una continuación con cadena de tres pasos).
  for (int r = 3; r <= 4; r++) {
    long long sistemas = 0, X_total = 0, conz = 0, fallas = 0, sin_cadena = 0;
    for (int it = 0; it < 400; it++) {
      int a = 3 + (int)(rnd() % 2), z = (int)(rnd() % a);
      vector<Word> W;
      for (int k = a; k <= a + r; k++) W.push_back(random_word(k, z, 3));
      Alcance full, red;
      full.a = red.a = a;
      for (auto& w : W) {
        full.Wb.push_back(wblocks(w));
        red.Wb.push_back(without(wblocks(w), 1u << z));
      }
      full.memo.resize(full.Wb.size());
      red.memo.resize(red.Wb.size());
      sistemas++;
      for (auto& X : all_disps(W[0])) {
        X_total++;
        bool tz = red.tiene(without(X, 1u << z), 0), tx = full.tiene(X, 0);
        if (!tx) sin_cadena++;
        if (!tz) continue;
        conz++;
        if (!tx) fallas++;
      }
    }
    printf("C. %s: r=%d sistemas=%lld X=%lld X_sin_cadena=%lld X-z_con_cadena=%lld fallas=%lld\n", r == 3 ? "Lema BE" : "Lema BA",
           r, sistemas, X_total, sin_cadena, conz, fallas);
  }
  printf("parte5_procesador_s=%.1f\n", cpu() - t0);
}

int main(int argc, char** argv) {
  FACT[0] = 1;
  for (int i = 1; i < 13; i++) FACT[i] = FACT[i - 1] * i;
  init_gale();
  string modo = argc > 1 ? argv[1] : "todo";
  setvbuf(stdout, nullptr, _IOLBF, 0);
  printf("revisor_caso_b: modo=%s\n", modo.c_str());
  if (modo == "base" || modo == "todo") parte0();
  if (modo == "todo") {
    parte1(true, true);
    muestra11(50, 25);
    printf("\n== Parte 2. Recorrido con c=10 (con el modo completo) ==\n");
    vector<ParD> P10 = build_pairs(CL[10][3].L);
    TStats S10;
    vector<ExcRec> recs;
    traverse(10, P10, true, 1, S10, &recs);
    print_stats(10, S10);
    printf("modo_completo c=10: D=%lld con_continuacion_cerrada=%lld excepciones=%lld muertas=%lld D'=%lld "
           "D'_con_cadena_de_dos_pasos=%lld D'_predecesoras_de_excepcion=%lld D'_atascadas=%lld discrepancias=%lld\n",
           S10.fD, S10.fpreds, S10.fexc, S10.fdead, S10.fDp, S10.fDp_two, S10.fDp_predexc, S10.fstuck, S10.f_mismatch);
    printf("\n== Parte 2. Recorrido con c=11 ==\n");
    vector<ParD> P11 = build_pairs(CL[11][3].L);
    TStats S11;
    traverse(11, P11, false, 1, S11, nullptr);
    print_stats(11, S11);
    parte3(true);
    parte4(P10, recs);
    parte5();
    printf("\nmotor: llamadas=%lld cadenas_verificadas=%lld transiciones_literales=%lld\n", MOT.llamadas, MOT.verificadas, NLIT);
  }
  if (modo == "clases10") parte1(false, false);
  if (modo == "clases") parte1(true, true);
  if (modo == "clases11") parte1(true, false);
  if (modo == "c10") {
    parte1(false, false);
    printf("\n== Parte 2. Recorrido con c=10 ==\n");
    vector<ParD> P10 = build_pairs(CL[10][3].L);
    TStats S;
    vector<ExcRec> recs;
    traverse(10, P10, true, 1, S, &recs);
    print_stats(10, S);
    printf("modo_completo c=10: D=%lld con_continuacion_cerrada=%lld excepciones=%lld muertas=%lld D'=%lld "
           "D'_con_cadena_de_dos_pasos=%lld D'_predecesoras_de_excepcion=%lld D'_atascadas=%lld discrepancias=%lld\n",
           S.fD, S.fpreds, S.fexc, S.fdead, S.fDp, S.fDp_two, S.fDp_predexc, S.fstuck, S.f_mismatch);
  }
  if (modo == "c11") {
    parte1(true, false);
    printf("\n== Parte 2. Recorrido con c=11 ==\n");
    vector<ParD> P11 = build_pairs(CL[11][3].L);
    int lim = argc > 2 ? atoi(argv[2]) : 0, verif = argc > 3 ? atoi(argv[3]) : 1;
    if (lim > 0 && lim < (int)P11.size()) P11.resize(lim);
    TStats S;
    traverse(11, P11, false, verif, S, nullptr);
    print_stats(11, S);
  }
  if (modo == "c12") {
    parte1(false, true);
    parte3(argc > 2 && atoi(argv[2]) == 1);
  }
  if (modo == "muestra11") { parte1(true, false); muestra11(atoi(argv[2]), atoi(argv[3])); }
  if (modo == "p4") {
    parte1(false, false);
    vector<ParD> P10 = build_pairs(CL[10][3].L);
    TStats S;
    vector<ExcRec> recs;
    traverse(10, P10, false, 1, S, &recs);
    parte4(P10, recs);
  }
  if (modo == "p5") parte5();
  if (modo == "c12b") { parte1(false, true); parte3b(argc > 2 ? atoi(argv[2]) : 0); }
  printf("procesador_total_s=%.1f\n", cpu());
  return 0;
}
