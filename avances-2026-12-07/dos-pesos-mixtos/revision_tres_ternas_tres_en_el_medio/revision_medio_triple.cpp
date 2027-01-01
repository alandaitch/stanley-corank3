// revision_medio_triple.cpp
//
// Programa del revisor independiente de la nota
// «La cima en tres ternas con tres parejas en el medio».
// El revisor lo escribió desde las definiciones de las notas:
// Diez puntos por capas §1, decimoctava nota §1 y §5.1, decimonovena nota §1,
// vigésima nota §1, §3 y §6, puente §3 y §4, y la nota revisada §1.
// No copia ni llama al control del autor.
//
// Compilar: clang++ -O2 -std=c++17 -o revision_medio_triple revision_medio_triple.cpp
// Correr:   ./revision_medio_triple PARTES
//   PARTES es una cadena con letras de A a L. Sin argumento corre todas.
//   A: autoprueba contra la definición literal.
//   B: ventanas finales con c de 7 a 9, rasgos, cortes y forma con c=7.
//   C: cantidad de ventanas finales con c de 10 a 14.
//   D: Proposición J₃ con c de 8 a 13.
//   E: genéricas en un mismo hueco.
//   F: fallas revividas.
//   G: intentos fallidos 2, 4 y 6.
//   H: tres pasos con c=7 y c=8, y cuatro pasos.
//   I: dato del revisor: ventanas finales con (b) y c=10 (i: lo mismo con c=9, como control).
//   J: dato del revisor: fallas revividas con parejas en W_{c-2}: c=7 y c=8 en toda ventana, c=9 con (b).
//   K: dato del revisor: ventanas finales con (b) y palabras no compatibles, c=8 y c=9.
//   L: segunda vuelta: c=10 con (b), disposiciones B sin continuación; tres ventanas por la definición literal.
//
// Convenciones. Una palabra W_k tiene las letras 0..k-1 y la letra nueva k-1.
// La pareja {a,b} de W_k da la terna {a,b,k}. Un conjunto de letras es una
// máscara de bits. X ⪯ Y (orden de Gale): en todo umbral t, X tiene a lo sumo
// tantas letras >= t como Y. V sirve a P con letra nueva x por (i) si |V|=|P|
// y P ⪯ V, o por (ii) si |V|=|P|+1 y V ⪯ P ∪ {x}. D → E si cada prefijo de D
// (unión de los primeros j bloques, j >= 1) tiene un servidor entre los
// prefijos de E.

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
#include <set>
#include <string>
#include <functional>
#include <sys/resource.h>

using namespace std;
typedef uint32_t Set;
static const Set NONE = 0xFFFFFFFFu;
static inline int pc(Set x) { return __builtin_popcount(x); }
static inline Set bv(int i) { return 1u << i; }
static inline int topBit(Set x) { return 31 - __builtin_clz(x); }
static inline int lowBit(Set x) { return __builtin_ctz(x); }

static double cpuSeconds() {
  struct rusage r;
  getrusage(RUSAGE_SELF, &r);
  return r.ru_utime.tv_sec + r.ru_utime.tv_usec * 1e-6 + r.ru_stime.tv_sec + r.ru_stime.tv_usec * 1e-6;
}

static long fails = 0;  // controles que no dan lo esperado por el revisor
static void check(bool ok, const char* what) {
  if (!ok) { fails++; printf("  ** CONTROL FALLIDO: %s\n", what); }
}

// ---------------------------------------------------------------- Gale
static inline bool galeSlow(Set X, Set Y) {
  int cx = 0, cy = 0;
  Set m = X | Y;
  while (m) {
    int t = topBit(m);
    cx += (X >> t) & 1;
    cy += (Y >> t) & 1;
    if (cx > cy) return false;
    m &= ~bv(t);
  }
  return true;
}
static const int GT = 10;
static vector<uint64_t> gtab;
static void initGale() {
  gtab.assign((size_t(1) << (2 * GT)) / 64, 0);
  for (Set X = 0; X < (1u << GT); X++)
    for (Set Y = 0; Y < (1u << GT); Y++)
      if (galeSlow(X, Y)) {
        size_t id = (size_t(X) << GT) | Y;
        gtab[id >> 6] |= uint64_t(1) << (id & 63);
      }
}
static inline bool gale(Set X, Set Y) {
  if (((X | Y) >> GT) == 0) {
    size_t id = (size_t(X) << GT) | Y;
    return (gtab[id >> 6] >> (id & 63)) & 1;
  }
  return galeSlow(X, Y);
}
// Solo algunos umbrales: mismo tamaño y n_t(X) <= n_t(Y) para cada t de T.
static inline bool galeT(Set X, Set Y, const vector<int>& T) {
  if (pc(X) != pc(Y)) return false;
  for (int t : T) {
    Set hi = ~((1u << t) - 1);
    if (pc(X & hi) > pc(Y & hi)) return false;
  }
  return true;
}

// ---------------------------------------------------------------- definición literal
static inline bool serves(Set P, Set V, int x) {
  int p = pc(P), v = pc(V);
  return (v == p && gale(P, V)) || (v == p + 1 && gale(V, P | bv(x)));
}
static inline bool servesT(Set P, Set V, int x, const vector<int>& T) {
  int p = pc(P), v = pc(V);
  return (v == p && galeT(P, V, T)) || (v == p + 1 && galeT(V, P | bv(x), T));
}
static vector<Set> prefixesOf(const vector<Set>& blocks) {
  vector<Set> r;
  Set a = 0;
  for (Set b : blocks) { a |= b; r.push_back(a); }
  return r;
}
static bool transLit(const vector<Set>& Dp, const vector<Set>& Ep, int x) {
  for (Set P : Dp) {
    bool ok = false;
    for (Set V : Ep) if (serves(P, V, x)) { ok = true; break; }
    if (!ok) return false;
  }
  return true;
}
static bool transT(const vector<Set>& Dp, const vector<Set>& Ep, int x, const vector<int>& T) {
  for (Set P : Dp) {
    bool ok = false;
    for (Set V : Ep) if (servesT(P, V, x, T)) { ok = true; break; }
    if (!ok) return false;
  }
  return true;
}

// ---------------------------------------------------------------- palabras
struct Word { int k; vector<Set> pairs; vector<Set> blocks; };
static Word mkWord(int k, const vector<Set>& pairs) {
  Word w; w.k = k; w.pairs = pairs;
  Set cov = 0;
  for (Set p : pairs) cov |= p;
  for (Set p : pairs) w.blocks.push_back(p);
  for (int z = 0; z < k; z++) if (!(cov & bv(z))) w.blocks.push_back(bv(z));
  return w;
}
static Set cover(const vector<Set>& pairs) { Set c = 0; for (Set p : pairs) c |= p; return c; }
static void genMatchings(int k, int p, vector<vector<Set>>& out) {
  vector<Set> cur;
  function<void(int, Set)> rec = [&](int start, Set used) {
    if ((int)cur.size() == p) { out.push_back(cur); return; }
    for (int a = start; a < k; a++) {
      if (used & bv(a)) continue;
      for (int b = a + 1; b < k; b++) {
        if (used & bv(b)) continue;
        cur.push_back(bv(a) | bv(b));
        rec(a + 1, used | bv(a) | bv(b));
        cur.pop_back();
      }
    }
  };
  rec(0, 0);
}
// Compatibles: dos ternas distintas comparten a lo sumo un punto.
static bool compatible(const vector<pair<const vector<Set>*, int>>& ws) {
  Set tr[64]; int nt = 0;
  for (auto& w : ws) for (Set p : *w.first) tr[nt++] = p | bv(w.second);
  for (int i = 0; i < nt; i++)
    for (int j = i + 1; j < nt; j++)
      if (pc(tr[i] & tr[j]) > 1) return false;
  return true;
}
static int sepOf(const vector<Set>& pairs) {
  int s = 0;
  for (size_t i = 0; i < pairs.size(); i++)
    for (size_t j = i + 1; j < pairs.size(); j++) {
      Set p = pairs[i], q = pairs[j];
      if (topBit(p) < lowBit(q) || topBit(q) < lowBit(p)) s++;
    }
  return s;
}
static string pairsStr(const vector<Set>& pairs) {
  string s;
  for (Set p : pairs) { char buf[32]; snprintf(buf, sizeof buf, "{%d,%d}", lowBit(p), topBit(p)); s += buf; }
  if (s.empty()) s = "sin parejas";
  return s;
}
static string arrStr(const vector<Set>& blocks) {
  string s;
  for (Set b : blocks) {
    char buf[32];
    if (pc(b) == 1) snprintf(buf, sizeof buf, "%d ", lowBit(b));
    else snprintf(buf, sizeof buf, "[%d,%d] ", lowBit(b), topBit(b));
    s += buf;
  }
  if (!s.empty()) s.pop_back();
  return s;
}

// ---------------------------------------------------------------- disposiciones
struct BArr { vector<Set> blocks; Set P[26]; };  // P[s]: prefijo de s letras o NONE
static BArr mkBArr(const vector<Set>& blocks) {
  BArr b; b.blocks = blocks;
  for (int i = 0; i < 26; i++) b.P[i] = NONE;
  b.P[0] = 0;
  Set a = 0;
  for (Set x : blocks) { a |= x; b.P[pc(a)] = a; }
  return b;
}
static vector<BArr> allArr(const vector<Set>& blocks) {
  vector<int> idx(blocks.size());
  for (size_t i = 0; i < idx.size(); i++) idx[i] = (int)i;
  vector<BArr> r;
  vector<Set> arr(blocks.size());
  do {
    for (size_t i = 0; i < idx.size(); i++) arr[i] = blocks[idx[i]];
    r.push_back(mkBArr(arr));
  } while (next_permutation(idx.begin(), idx.end()));
  return r;
}

// ---------------------------------------------------------------- continuación por subconjuntos de bloques
// Decide si existe E, disposición de la palabra destino, con B → E.
// Estado: conjunto U de bloques ya puestos en E. Al pasar de U a U+b se exige
// el servidor de los prefijos de B con tamaños en [|U|, |U+b|).
struct Target { int nb; vector<Set> blocks; vector<int> bsz; vector<Set> uni; Set G; };
static Target mkTarget(const Word& w) {
  Target t; t.blocks = w.blocks; t.nb = (int)w.blocks.size();
  for (Set b : t.blocks) t.bsz.push_back(pc(b));
  t.uni.assign(size_t(1) << t.nb, 0);
  for (size_t U = 1; U < t.uni.size(); U++) { int i = lowBit((Set)U); t.uni[U] = t.uni[U & (U - 1)] | t.blocks[i]; }
  t.G = bv(w.k - 1);
  return t;
}
static vector<uint8_t> hcSeen;
static vector<int> hcStack;
static bool hasCont(const Set* P, const Target& T) {
  int nb = T.nb, full = (1 << nb) - 1;
  if ((int)hcSeen.size() < (1 << nb)) { hcSeen.resize(1 << nb); hcStack.resize(1 << nb); }
  memset(hcSeen.data(), 0, size_t(1) << nb);
  int sp = 0;
  hcStack[sp++] = 0; hcSeen[0] = 1;
  while (sp) {
    int U = hcStack[--sp];
    if (U == full) return true;
    Set V = T.uni[U];
    int u = pc(V);
    Set Pu = (u == 0) ? NONE : P[u];
    bool okI = (Pu == NONE) || gale(Pu, V);
    for (int i = 0; i < nb; i++) {
      if ((U >> i) & 1) continue;
      int U2 = U | (1 << i);
      if (hcSeen[U2]) continue;
      Set b = T.blocks[i];
      bool ok;
      if (T.bsz[i] == 1) ok = okI || gale(V | b, Pu | T.G);
      else { Set Pu1 = P[u + 1]; ok = okI && (Pu1 == NONE || gale(V | b, Pu1 | T.G)); }
      if (ok) { hcSeen[U2] = 1; hcStack[sp++] = U2; }
    }
  }
  return false;
}

// ---------------------------------------------------------------- tablas de servidores
// ok[S]: máscara de las disposiciones destino (índice j) que sirven al conjunto S.
static vector<uint64_t> buildOk(int kSrc, const vector<BArr>& Bs, int x, int nw) {
  size_t NS = size_t(1) << kSrc;
  vector<uint64_t> ok(NS * nw, 0);
  for (size_t j = 0; j < Bs.size(); j++) {
    const Set* P = Bs[j].P;
    uint64_t bj = uint64_t(1) << (j & 63);
    size_t wj = j >> 6;
    for (Set S = 1; S < NS; S++) {
      int s = pc(S);
      if ((P[s] != NONE && gale(S, P[s])) || (P[s + 1] != NONE && gale(P[s + 1], S | bv(x)))) ok[S * nw + wj] |= bj;
    }
  }
  return ok;
}
// Máscara de los destinos de una disposición: AND de ok sobre sus prefijos.
static void arrMask(const BArr& A, int nLetters, const vector<uint64_t>& ok, int nw, uint64_t* out) {
  for (int j = 0; j < nw; j++) out[j] = ~uint64_t(0);
  for (int s = 1; s <= nLetters; s++)
    if (A.P[s] != NONE) { const uint64_t* o = &ok[size_t(A.P[s]) * nw]; for (int j = 0; j < nw; j++) out[j] &= o[j]; }
}
static inline bool anyAnd(const uint64_t* a, const uint64_t* b, int nw) { for (int j = 0; j < nw; j++) if (a[j] & b[j]) return true; return false; }
static inline bool anyM(const uint64_t* a, int nw) { for (int j = 0; j < nw; j++) if (a[j]) return true; return false; }
static inline bool testBit(const vector<uint64_t>& m, size_t j) { return (m[j >> 6] >> (j & 63)) & 1; }
static inline void setBit(vector<uint64_t>& m, size_t j) { m[j >> 6] |= uint64_t(1) << (j & 63); }

static vector<uint64_t> goodMask(const vector<BArr>& Bs, const Target& T, int nw) {
  vector<uint64_t> g(nw, 0);
  for (size_t j = 0; j < Bs.size(); j++) if (hasCont(Bs[j].P, T)) setBit(g, j);
  return g;
}

// Estado de una disposición C: 0 muerta, 1 falla, 2 con cadena.
static inline int statusOf(const uint64_t* m, const vector<uint64_t>& good, int nw) {
  if (!anyM(m, nw)) return 0;
  return anyAnd(m, good.data(), nw) ? 2 : 1;
}

// ---------------------------------------------------------------- ventanas
struct Win { int c; vector<Set> M1, M0; };  // M1: parejas de W_{c-1}; M0: parejas de W_c
static bool winCompatible(int c, const vector<Set>& M1, const vector<Set>& M0) {
  return compatible({{&M1, c - 1}, {&M0, c}});
}
static bool winFinal(int c, const vector<Set>& M1, const vector<Set>& M0) {
  Set low = (1u << (c - 2)) - 1;
  return ((cover(M1) | cover(M0)) & low) == low;
}
struct Feat { bool a, b, cc, d; int sep1, sep0, L; };
static Feat features(int c, const vector<Set>& M1, const vector<Set>& M0) {
  Feat f;
  Set c1 = cover(M1), c0 = cover(M0);
  int mu = topBit(c1);
  f.a = false;
  for (int z = 0; z <= c - 3; z++) if (((c0 >> z) & 1) && z > mu) f.a = true;
  f.b = false;
  for (Set p : M0) if (lowBit(p) > mu) f.b = true;
  f.cc = (c1 & c0) == 0;
  int minTop = lowBit(c0);
  f.d = false;
  for (Set p : M1) if (topBit(p) < minTop) f.d = true;
  f.sep1 = sepOf(M1); f.sep0 = sepOf(M0);
  Set low = (1u << (c - 2)) - 1;
  f.L = pc((c1 | c0) & low);
  return f;
}

// Datos de W_{c-1}: disposiciones B, tabla de servidores para conjuntos de 0..c-3.
struct Mid {
  int c; Word W1; vector<BArr> Bs; int nw; vector<uint64_t> ok;
  void build(int c_, const vector<Set>& M1) {
    c = c_; W1 = mkWord(c - 1, M1); Bs = allArr(W1.blocks);
    nw = (int)((Bs.size() + 63) / 64);
    ok = buildOk(c - 2, Bs, c - 2, nw);
  }
};
// Todas las listas de 0..L-1 con sus prefijos.
static vector<BArr> listsCache[16];
static const vector<BArr>& allLists(int L) {
  if (listsCache[L].empty()) {
    vector<Set> bl;
    for (int z = 0; z < L; z++) bl.push_back(bv(z));
    listsCache[L] = allArr(bl);
  }
  return listsCache[L];
}
static vector<int> listOf(const BArr& A) { vector<int> r; for (Set b : A.blocks) r.push_back(lowBit(b)); return r; }

// Estados de todas las listas en una ventana (sin agrupar).
static void listStatuses(const Mid& md, const vector<BArr>& lists, const Target& T, vector<uint8_t>& st, vector<uint64_t>& good) {
  int nw = md.nw;
  good = goodMask(md.Bs, T, nw);
  st.resize(lists.size());
  vector<uint64_t> m(nw);
  for (size_t i = 0; i < lists.size(); i++) {
    arrMask(lists[i], md.c - 2, md.ok, nw, m.data());
    st[i] = (uint8_t)statusOf(m.data(), good, nw);
  }
}
// Cantidad de listas falla y cerradas en una ventana cualquiera (W_{c-2} sin parejas).
static void countLists(int c, const vector<Set>& M1, const vector<Set>& M0, long& fallas, long& closed, long& dead) {
  Mid md; md.build(c, M1);
  const vector<BArr>& lists = allLists(c - 2);
  Word W0 = mkWord(c, M0); Target T = mkTarget(W0);
  vector<uint8_t> st; vector<uint64_t> good;
  listStatuses(md, lists, T, st, good);
  fallas = closed = dead = 0;
  for (uint8_t s : st) { if (s == 1) fallas++; if (s != 2) closed++; if (s == 0) dead++; }
}
// Estado de una disposición C (bloques) en una ventana, por la tabla.
static int statusArr(int c, const vector<Set>& M1, const vector<Set>& M0, const vector<Set>& Cblocks) {
  Mid md; md.build(c, M1);
  Word W0 = mkWord(c, M0); Target T = mkTarget(W0);
  vector<uint64_t> good = goodMask(md.Bs, T, md.nw);
  BArr A = mkBArr(Cblocks);
  vector<uint64_t> m(md.nw);
  arrMask(A, c - 2, md.ok, md.nw, m.data());
  return statusOf(m.data(), good, md.nw);
}
// Estado por la definición literal: recorre todo B y todo E.
static int statusLiteral(int c, const vector<Set>& M1, const vector<Set>& M0, const vector<Set>& Cblocks) {
  Word W1 = mkWord(c - 1, M1), W0 = mkWord(c, M0);
  vector<BArr> Bs = allArr(W1.blocks), Es = allArr(W0.blocks);
  vector<Set> Cp = prefixesOf(Cblocks);
  bool cont = false;
  for (auto& B : Bs) {
    vector<Set> Bp = prefixesOf(B.blocks);
    if (!transLit(Cp, Bp, c - 2)) continue;
    cont = true;
    for (auto& E : Es) if (transLit(Bp, prefixesOf(E.blocks), c - 1)) return 2;
  }
  return cont ? 1 : 0;
}

static const char* stName(int s) { return s == 0 ? "muerta" : (s == 1 ? "falla" : "con cadena"); }

// ---------------------------------------------------------------- reducción
// Partida ya hecha: lista C de letras <= c-3. Quita las letras fuera de L y baja los rótulos.
// Devuelve la ventana reducida y la lista reducida.
static void reduce(int c, const vector<Set>& M1, const vector<Set>& M0, const vector<int>& C,
                   int& cr, vector<Set>& M1r, vector<Set>& M0r, vector<int>& Cr) {
  Set c1 = cover(M1), c0 = cover(M0);
  Set low = (1u << (c - 2)) - 1;
  Set keep = ((c1 | c0) & low) | bv(c - 2) | bv(c - 1);
  int mp[32]; int r = 0;
  for (int z = 0; z < c; z++) mp[z] = (keep >> z & 1) ? r++ : -1;
  cr = r;
  M1r.clear(); M0r.clear(); Cr.clear();
  for (Set p : M1) M1r.push_back(bv(mp[lowBit(p)]) | bv(mp[topBit(p)]));
  for (Set p : M0) M0r.push_back(bv(mp[lowBit(p)]) | bv(mp[topBit(p)]));
  for (int z : C) if (mp[z] >= 0) Cr.push_back(mp[z]);
}
static vector<Set> listBlocks(const vector<int>& C) { vector<Set> b; for (int z : C) b.push_back(bv(z)); return b; }
static bool hasContLiteral(int c, const vector<Set>& M1, const vector<int>& C) {
  Word W1 = mkWord(c - 1, M1);
  vector<BArr> Bs = allArr(W1.blocks);
  vector<Set> Cp = prefixesOf(listBlocks(C));
  for (auto& B : Bs) if (transLit(Cp, prefixesOf(B.blocks), c - 2)) return true;
  return false;
}

// ---------------------------------------------------------------- Parte A: autoprueba
static void partA() {
  printf("\n== Parte A: autoprueba contra la definición literal\n");
  // A1: c=7, todas las ventanas finales, toda palabra W_5 (con y sin parejas).
  {
    int c = 7;
    vector<vector<Set>> M1s, M0s, M2s;
    genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
    for (int p = 0; p <= 2; p++) genMatchings(c - 2, p, M2s);
    long nwin = 0, narr = 0, bad = 0;
    for (auto& M1 : M1s) {
      Mid md; md.build(c, M1);
      for (auto& M0 : M0s) {
        if (!winCompatible(c, M1, M0) || !winFinal(c, M1, M0)) continue;
        nwin++;
        Target T = mkTarget(mkWord(c, M0));
        vector<uint64_t> good = goodMask(md.Bs, T, md.nw);
        for (auto& M2 : M2s) {
          vector<BArr> Cs = allArr(mkWord(c - 2, M2).blocks);
          for (auto& C : Cs) {
            narr++;
            vector<uint64_t> m(md.nw);
            arrMask(C, c - 2, md.ok, md.nw, m.data());
            int s1 = statusOf(m.data(), good, md.nw);
            int s2 = statusLiteral(c, M1, M0, C.blocks);
            if (s1 != s2) bad++;
          }
        }
      }
    }
    printf("A1 c=7: ventanas finales %ld, disposiciones de W_5 %ld, discrepancias %ld\n", nwin, narr, bad);
    check(bad == 0, "A1");
  }
  // A2: c=8 (una de cada 10 ventanas finales) y c=9 (una de cada 2000), listas.
  for (int c : {8, 9}) {
    int step = (c == 8) ? 1 : 400;
    vector<vector<Set>> M1s, M0s;
    genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
    const vector<BArr>& lists = allLists(c - 2);
    long nwin = 0, tested = 0, nl = 0, bad = 0;
    for (auto& M1 : M1s) {
      Mid md; bool built = false;
      Word W1 = mkWord(c - 1, M1);
      for (auto& M0 : M0s) {
        if (!winCompatible(c, M1, M0) || !winFinal(c, M1, M0)) continue;
        nwin++;
        if ((nwin - 1) % step != 0) continue;
        tested++;
        if (!built) { md.build(c, M1); built = true; }
        Word W0 = mkWord(c, M0);
        Target T = mkTarget(W0);
        vector<uint8_t> st; vector<uint64_t> good;
        listStatuses(md, lists, T, st, good);
        // literal: continuación de cada B por todo E; luego cada C por todo B
        vector<BArr> Es = allArr(W0.blocks);
        vector<vector<Set>> Ep; for (auto& E : Es) Ep.push_back(prefixesOf(E.blocks));
        vector<char> gl(md.Bs.size(), 0);
        vector<vector<Set>> Bp;
        for (size_t j = 0; j < md.Bs.size(); j++) {
          Bp.push_back(prefixesOf(md.Bs[j].blocks));
          for (auto& e : Ep) if (transLit(Bp[j], e, c - 1)) { gl[j] = 1; break; }
          if ((bool)gl[j] != testBit(good, j)) bad++;
        }
        for (size_t i = 0; i < lists.size(); i++) {
          vector<Set> Cp = prefixesOf(lists[i].blocks);
          int s = 0;
          for (size_t j = 0; j < md.Bs.size(); j++) if (transLit(Cp, Bp[j], c - 2)) { s = max(s, gl[j] ? 2 : 1); if (s == 2) break; }
          nl++;
          if (s != st[i]) bad++;
        }
      }
    }
    printf("A2 c=%d: ventanas finales %ld, probadas %ld, listas %ld, discrepancias %ld\n", c, nwin, tested, nl, bad);
    check(bad == 0, "A2");
  }
}

// ---------------------------------------------------------------- Parte B: ventanas finales
static vector<pair<vector<Set>, vector<Set>>> fallaWindows[16];  // por c, ventanas finales con falla (lo llena B)

static void partB(int cmax) {
  printf("\n== Parte B: ventanas finales, rasgos y cortes\n");
  for (int c = 7; c <= cmax; c++) {
    double t0 = cpuSeconds();
    vector<vector<Set>> M1s, M0s;
    genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
    const vector<BArr>& lists = allLists(c - 2);
    long nwin = 0, wFalla = 0, nFallas = 0, nClosed = 0, nDead = 0;
    // rasgos: 0 a, 1 b, 2 c, 3 d, 4 cima con separación 3, 5 separaciones que suman 5 o 6, 6 todas
    long fw[7] = {0}, ff[7] = {0}, fl[7] = {0};
    long cutHist[4] = {0}, cutDead = 0, cutTot = 0;
    long form01win = 0, form01falla = 0, form01ok = 0, other01 = 0;
    long winClosed = 0, nMid = 0, nTop = 0, gTop = 0, cutLitPairs = 0, cutLitBad = 0;
    vector<long> otherCounts;
    fallaWindows[c].clear();
    for (auto& M1 : M1s) {
      Mid md; bool built = false;
      // cache de cortes por pareja del medio
      vector<Mid> cutMid(3); vector<char> cutBuilt(3, 0);
      for (auto& M0 : M0s) {
        if (!winCompatible(c, M1, M0) || !winFinal(c, M1, M0)) continue;
        nwin++;
        if (!built) { md.build(c, M1); built = true; }
        Word W0 = mkWord(c, M0);
        Target T = mkTarget(W0);
        vector<uint8_t> st; vector<uint64_t> good;
        listStatuses(md, lists, T, st, good);
        long f = 0, cl = 0, d = 0;
        for (uint8_t s : st) { if (s == 1) f++; if (s != 2) cl++; if (s == 0) d++; }
        nFallas += f; nClosed += cl; nDead += d;
        if (cl) winClosed++;
        if (cover(M1) & bv(c - 2)) nMid++;
        if (cover(M0) & bv(c - 2)) nTop++;
        if (cover(M0) & bv(c - 1)) gTop++;
        // Hecho del corte, literal (c <= 8): toda continuación B de una falla da C -> B' al partir una pareja del medio
        if (f && c <= 8) {
          vector<uint64_t> mm(md.nw);
          for (size_t i = 0; i < lists.size(); i++) {
            if (st[i] != 1) continue;
            vector<Set> Cp = prefixesOf(lists[i].blocks);
            arrMask(lists[i], c - 2, md.ok, md.nw, mm.data());
            for (size_t j = 0; j < md.Bs.size(); j++) {
              if (!((mm[j >> 6] >> (j & 63)) & 1)) continue;
              for (Set pi : M1)
                for (int ord = 0; ord < 2; ord++) {
                  vector<Set> Bc;
                  for (Set b : md.Bs[j].blocks) {
                    if (b != pi) { Bc.push_back(b); continue; }
                    Set x = bv(lowBit(pi)), y = bv(topBit(pi));
                    if (ord) swap(x, y);
                    Bc.push_back(x); Bc.push_back(y);
                  }
                  cutLitPairs++;
                  if (!transLit(Cp, prefixesOf(Bc), c - 2)) cutLitBad++;
                }
            }
          }
        }
        if (f) { wFalla++; fallaWindows[c].push_back({M1, M0}); }
        Feat ft = features(c, M1, M0);
        bool has[7] = {ft.a, ft.b, ft.cc, ft.d, ft.sep0 == 3, (ft.sep0 + ft.sep1 == 5 || ft.sep0 + ft.sep1 == 6), true};
        for (int q = 0; q < 7; q++) if (has[q]) { fw[q]++; if (f) { ff[q]++; fl[q] += f; } }
        // forma con c=7
        if (c == 7) {
          bool has01 = false;
          for (Set p : M1) if (p == (bv(0) | bv(1))) has01 = true;
          if (has01) {
            form01win++;
            if (f) {
              form01falla++;
              bool okForm = (f == 36);
              for (size_t i = 0; i < lists.size(); i++) {
                vector<int> L = listOf(lists[i]);
                bool predicted = L.front() > 1 && L.back() > 1;
                if (predicted != (st[i] == 1)) okForm = false;
              }
              if (okForm) form01ok++;
            }
          } else if (f) { other01++; otherCounts.push_back(f); }
        }
        // cortes
        if (f) {
          vector<int> nAlive(lists.size(), 0);
          for (int t = 0; t < 3; t++) {
            if (!cutBuilt[t]) {
              vector<Set> M1c;
              for (int u = 0; u < 3; u++) if (u != t) M1c.push_back(M1[u]);
              cutMid[t].build(c, M1c);
              cutBuilt[t] = 1;
            }
            Mid& cm = cutMid[t];
            vector<int8_t> gstat(cm.Bs.size(), -1);
            vector<uint64_t> m(cm.nw);
            for (size_t i = 0; i < lists.size(); i++) {
              if (st[i] != 1) continue;
              arrMask(lists[i], c - 2, cm.ok, cm.nw, m.data());
              int s = 0;
              for (size_t j = 0; j < cm.Bs.size(); j++) {
                if (!((m[j >> 6] >> (j & 63)) & 1)) continue;
                s = 1;
                if (gstat[j] < 0) gstat[j] = hasCont(cm.Bs[j].P, T) ? 1 : 0;
                if (gstat[j]) { s = 2; break; }
              }
              cutTot++;
              if (s == 0) cutDead++;
              if (s == 1) nAlive[i]++;
            }
          }
          for (size_t i = 0; i < lists.size(); i++) if (st[i] == 1) cutHist[nAlive[i]]++;
        }
      }
    }
    printf("c=%d: ventanas finales %ld; con falla %ld; fallas %ld; cerradas %ld; muertas %ld\n", c, nwin, wFalla, nFallas, nClosed, nDead);
    printf("   ventanas con listas cerradas %ld; con n en el medio %ld; con n en la cima %ld; con g en la cima %ld\n", winClosed, nMid, nTop, gTop);
    if (c <= 8) { printf("   Hecho del corte, literal: pares (falla, continuación, pareja, orden) %ld; sin C -> B' %ld\n", cutLitPairs, cutLitBad); check(cutLitBad == 0, "Hecho del corte literal"); }
    const char* nm[7] = {"(a)", "(b)", "(c)", "(d)", "cima con separación 3", "separaciones que suman 5 o 6", "todas"};
    for (int q = 0; q < 7; q++) printf("   rasgo %-30s ventanas %7ld; con falla %5ld; fallas %7ld\n", nm[q], fw[q], ff[q], fl[q]);
    printf("   cortes: fallas por cantidad de cortes que la dejan falla: 0:%ld 1:%ld 2:%ld 3:%ld; cortes que dejan muerta: %ld de %ld\n",
           cutHist[0], cutHist[1], cutHist[2], cutHist[3], cutDead, cutTot);
    check(cutDead == 0, "Hecho del corte: ningún corte deja muerta");
    if (c == 7) {
      printf("   forma c=7: ventanas con {0,1} en el medio %ld; con falla %ld; con exactamente las 36 listas sin 0 ni 1 en una punta %ld\n",
             form01win, form01falla, form01ok);
      printf("   otras ventanas con falla %ld; fallas en cada una:", other01);
      for (long x : otherCounts) printf(" %ld", x);
      printf("\n");
    }
    printf("   tiempo de procesador acumulado %.1f s (esta c: %.1f s)\n", cpuSeconds(), cpuSeconds() - t0);
    fflush(stdout);
  }
  // Ejemplo del §3.3
  {
    int c = 7;
    vector<Set> M1 = {bv(0) | bv(2), bv(1) | bv(5), bv(3) | bv(4)};
    vector<Set> M0 = {bv(0) | bv(5), bv(1) | bv(3), bv(2) | bv(4)};
    vector<int> C = {1, 2, 0, 3, 4};
    int s = statusLiteral(c, M1, M0, listBlocks(C));
    printf("Ejemplo §3.3: W_6=%s W_7=%s C=1 2 0 3 4: %s (literal)\n", pairsStr(M1).c_str(), pairsStr(M0).c_str(), stName(s));
    for (int t = 0; t < 3; t++) {
      vector<Set> M1c;
      for (int u = 0; u < 3; u++) if (u != t) M1c.push_back(M1[u]);
      int s2 = statusLiteral(c, M1c, M0, listBlocks(C));
      printf("   corte de %s: %s (literal)\n", pairsStr({M1[t]}).c_str(), stName(s2));
    }
  }
}

// ---------------------------------------------------------------- Parte C: cuentas de ventanas finales con c de 10 a 14
static void partC() {
  printf("\n== Parte C: ventanas finales con c de 7 a 14 (solo cuentas)\n");
  for (int c = 7; c <= 14; c++) {
    vector<vector<Set>> M1s, M0s;
    genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
    map<Set, vector<int>> byCover;
    for (size_t i = 0; i < M0s.size(); i++) byCover[cover(M0s[i])].push_back((int)i);
    Set low = (1u << (c - 2)) - 1;
    long nwin = 0, nb = 0, ncc = 0;
    for (auto& M1 : M1s) {
      Set missing = low & ~cover(M1);
      for (auto& kv : byCover) {
        if ((kv.first & missing) != missing) continue;
        for (int i : kv.second) {
          auto& M0 = M0s[i];
          if (!winCompatible(c, M1, M0)) continue;
          nwin++;
          Feat f = features(c, M1, M0);
          if (f.b) nb++;
          if (f.cc) ncc++;
        }
      }
    }
    printf("c=%d: ventanas finales %ld; con (b) %ld; con (c) %ld\n", c, nwin, nb, ncc);
  }
  printf("   tiempo de procesador acumulado %.1f s\n", cpuSeconds());
}

// ---------------------------------------------------------------- Parte D: Proposición J₃
static void partD(int cmax) {
  printf("\n== Parte D: Proposición J₃\n");
  for (int c = 8; c <= cmax; c++) {
    int n = c - 2, g = c - 1, k = c - 3;
    vector<Set> M1 = {bv(0) | bv(1), bv(2) | bv(4), bv(3) | bv(n)};
    vector<Set> M0 = {bv(0) | bv(4), bv(1) | bv(n), bv(2) | bv(3)};
    vector<int> C = {2, 0, 3};
    for (int z = 4; z <= k - 1; z++) C.push_back(z);
    C.push_back(1); C.push_back(k);
    vector<Set> Cp = prefixesOf(listBlocks(C));
    bool comp = winCompatible(c, M1, M0);
    Feat ft = features(c, M1, M0);
    Word W1 = mkWord(c - 1, M1), W0 = mkWord(c, M0);
    // B^0
    vector<Set> B0 = {bv(2) | bv(4), bv(0) | bv(1)};
    for (int z = 5; z <= k; z++) B0.push_back(bv(z));
    B0.push_back(bv(3) | bv(n));
    bool b0 = transLit(Cp, prefixesOf(B0), n);
    // continuaciones de C por la definición literal
    vector<BArr> Bs = allArr(W1.blocks);
    long nCont = 0, nContForm = 0, nForm = 0, nWeak23 = 0, nWeak23NotForm = 0;
    vector<int> formIdx;
    vector<int> T23 = {2, 3};
    Target T = mkTarget(W0);
    int s = 0;  // estado de C: continuaciones por la definición literal, cadena por la búsqueda en E
    for (size_t j = 0; j < Bs.size(); j++) {
      auto& bl = Bs[j].blocks;
      bool form = bl.front() == (bv(2) | bv(4)) && bl.back() == (bv(3) | bv(n));
      if (form) { nForm++; formIdx.push_back((int)j); }
      vector<Set> Bp = prefixesOf(bl);
      if (transLit(Cp, Bp, n)) {
        nCont++; if (form) nContForm++;
        if (s < 1) s = 1;
        if (hasCont(Bs[j].P, T)) s = 2;
      }
      if (transT(Cp, Bp, n, T23)) { nWeak23++; if (!form) nWeak23NotForm++; }
    }
    // ninguna B de la forma tiene continuación (búsqueda por subconjuntos)
    long formWithCont = 0;
    for (int j : formIdx) if (hasCont(Bs[j].P, T)) formWithCont++;
    // literal en E para c <= 11; umbrales 2 y 4 para c <= 11
    long litPairs = -1, litWith = -1, weak24Pairs = -1, weak24Pass = -1;
    if (c <= 11) {
      vector<BArr> Es = allArr(W0.blocks);
      vector<vector<Set>> Ep; for (auto& E : Es) Ep.push_back(prefixesOf(E.blocks));
      vector<int> T24 = {2, 4};
      litPairs = 0; litWith = 0; weak24Pairs = 0; weak24Pass = 0;
      for (int j : formIdx) {
        vector<Set> Bp = prefixesOf(Bs[j].blocks);
        for (auto& e : Ep) {
          litPairs++; weak24Pairs++;
          if (transLit(Bp, e, g)) litWith++;
          if (transT(Bp, e, g, T24)) weak24Pass++;
        }
      }
    }
    // reducción
    int cr; vector<Set> M1r, M0r; vector<int> Cr;
    reduce(c, M1, M0, C, cr, M1r, M0r, Cr);
    bool redCont = hasContLiteral(cr, M1r, Cr);
    string cs; for (int z : Cr) cs += to_string(z) + " ";
    printf("c=%d: compatibles %d; L=%d; (a)%d (b)%d (c)%d (d)%d; C=", c, comp, ft.L, ft.a, ft.b, ft.cc, ft.d);
    for (int z : C) printf("%d ", z);
    printf("\n   B^0 es continuación: %d; continuaciones de C %ld, con la forma %ld; disposiciones con la forma %ld\n", b0, nCont, nContForm, nForm);
    if (litPairs >= 0) {
      printf("   B de la forma con continuación (búsqueda): %ld; pares (B,E) literales %ld, con B→E %ld\n", formWithCont, litPairs, litWith);
      printf("   solo umbrales 2 y 3: B que pasan %ld, fuera de la forma %ld; solo umbrales 2 y 4: pares %ld, pasan %ld\n", nWeak23, nWeak23NotForm, weak24Pairs, weak24Pass);
    } else {
      printf("   B de la forma con continuación (búsqueda): %ld; pares (B,E) literales: no recorridos\n", formWithCont);
      printf("   solo umbrales 2 y 3: B que pasan %ld, fuera de la forma %ld; solo umbrales 2 y 4: no recorridos\n", nWeak23, nWeak23NotForm);
    }
    printf("   estado de C: %s; reducción c°=%d, W°=%s / %s, C°=%s; C° con continuación: %d\n", stName(s), cr, pairsStr(M1r).c_str(), pairsStr(M0r).c_str(), cs.c_str(), redCont);
    check(comp && b0 && nCont == nContForm && formWithCont == 0 && s == 1 && !redCont && nWeak23NotForm == 0, "Proposición J₃");
    if (c <= 11) check(litWith == 0 && weak24Pass == 0, "Afirmación 3 literal y con umbrales 2 y 4");
    fflush(stdout);
  }
  {
    int c = 7;
    vector<Set> M1 = {bv(0) | bv(1), bv(2) | bv(4), bv(3) | bv(5)};
    vector<Set> M0 = {bv(0) | bv(4), bv(1) | bv(5), bv(2) | bv(3)};
    for (vector<int> C : {vector<int>{2, 0, 1, 3, 4}, vector<int>{2, 0, 3, 4, 1}}) {
      vector<Set> Cp = prefixesOf(listBlocks(C));
      vector<BArr> Bs = allArr(mkWord(c - 1, M1).blocks);
      string conts;
      for (auto& B : Bs) if (transLit(Cp, prefixesOf(B.blocks), c - 2)) conts += "(" + arrStr(B.blocks) + ") ";
      int s = statusLiteral(c, M1, M0, listBlocks(C));
      printf("ventana reducida de J₃, C=");
      for (int z : C) printf("%d ", z);
      printf(": %s; continuaciones: %s\n", stName(s), conts.empty() ? "ninguna" : conts.c_str());
    }
  }
  printf("   tiempo de procesador acumulado %.1f s\n", cpuSeconds());
}

// ---------------------------------------------------------------- Parte E: genéricas en un mismo hueco
static vector<Set> relabelIns(const vector<Set>& M, int h, int e) {
  vector<Set> r;
  for (Set p : M) {
    int a = lowBit(p), b = topBit(p);
    if (a >= h) a += e;
    if (b >= h) b += e;
    r.push_back(bv(a) | bv(b));
  }
  return r;
}
static void ensureFallaWindows(int c) {
  if (!fallaWindows[c].empty()) return;
  vector<vector<Set>> M1s, M0s;
  genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
  for (auto& M1 : M1s)
    for (auto& M0 : M0s) {
      if (!winCompatible(c, M1, M0) || !winFinal(c, M1, M0)) continue;
      long f, cl, d;
      countLists(c, M1, M0, f, cl, d);
      if (f) fallaWindows[c].push_back({M1, M0});
    }
}
static void partE() {
  printf("\n== Parte E: genéricas en un mismo hueco\n");
  for (int c : {7, 8}) {
    ensureFallaWindows(c);
    int emax = (c == 7) ? 3 : 1;
    printf("c=%d: ventanas finales con falla %zu\n", c, fallaWindows[c].size());
    for (int e = 1; e <= emax; e++) {
      printf("   e=%d:", e);
      for (int h = 0; h <= c - 2; h++) {
        long keep = 0;
        for (auto& w : fallaWindows[c]) {
          vector<Set> M1 = relabelIns(w.first, h, e), M0 = relabelIns(w.second, h, e);
          long f, cl, d;
          countLists(c + e, M1, M0, f, cl, d);
          if (f) keep++;
        }
        printf(" h=%d:%ld", h, keep);
        fflush(stdout);
      }
      printf("\n");
    }
  }
  printf("   tiempo de procesador acumulado %.1f s\n", cpuSeconds());
}

// ---------------------------------------------------------------- Parte F: fallas revividas
static void partF() {
  printf("\n== Parte F: fallas revividas\n");
  // c=8, ventanas no finales
  {
    int c = 8;
    vector<vector<Set>> M1s, M0s, M2one;
    genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s); genMatchings(c - 2, 1, M2one);
    const vector<BArr>& lists = allLists(c - 2);
    long nwin = 0, nb = 0, wF = 0, wRev = 0, wF2 = 0, wRev2 = 0, fl = 0, rev = 0, fa = 0, reva = 0, redChain = 0;
    bool j3found = false, j3rev = false;
    vector<int> j3C = {2, 0, 3, 4, 1, 5};
    for (auto& M1 : M1s)
      for (auto& M0 : M0s) {
        if (!winCompatible(c, M1, M0) || winFinal(c, M1, M0)) continue;
        nwin++;
        Feat ft = features(c, M1, M0);
        if (ft.b) nb++;
        Mid md; md.build(c, M1);
        Target T = mkTarget(mkWord(c, M0));
        vector<uint8_t> st; vector<uint64_t> good;
        listStatuses(md, lists, T, st, good);
        long f = 0, r = 0, fa1 = 0, ra1 = 0;
        for (size_t i = 0; i < lists.size(); i++) {
          if (st[i] != 1) continue;
          f++;
          vector<int> C = listOf(lists[i]);
          int cr; vector<Set> M1r, M0r; vector<int> Cr;
          reduce(c, M1, M0, C, cr, M1r, M0r, Cr);
          bool rc = hasContLiteral(cr, M1r, Cr);
          if (statusLiteral(cr, M1r, M0r, listBlocks(Cr)) == 2) redChain++;
          if (!rc) r++;
          if (C == j3C && M1 == vector<Set>{bv(0) | bv(1), bv(2) | bv(4), bv(3) | bv(6)} &&
              M0 == vector<Set>{bv(0) | bv(4), bv(1) | bv(6), bv(2) | bv(3)}) { j3found = true; j3rev = !rc; }
        }
        // W_6 con una pareja
        for (auto& M2 : M2one) {
          if (!compatible({{&M2, c - 2}, {&M1, c - 1}, {&M0, c}})) continue;
          Word W2 = mkWord(c - 2, M2);
          vector<BArr> Cs = allArr(W2.blocks);
          vector<uint64_t> m(md.nw);
          for (auto& Ca : Cs) {
            arrMask(Ca, c - 2, md.ok, md.nw, m.data());
            if (statusOf(m.data(), good, md.nw) != 1) continue;
            fa1++;
            bool allDead = true;
            for (int ord = 0; ord < 2; ord++) {
              vector<int> Cl;
              for (Set b : Ca.blocks) {
                if (pc(b) == 1) Cl.push_back(lowBit(b));
                else if (ord == 0) { Cl.push_back(lowBit(b)); Cl.push_back(topBit(b)); }
                else { Cl.push_back(topBit(b)); Cl.push_back(lowBit(b)); }
              }
              int cr; vector<Set> M1r, M0r; vector<int> Cr;
              reduce(c, M1, M0, Cl, cr, M1r, M0r, Cr);
              if (hasContLiteral(cr, M1r, Cr)) allDead = false;
              if (statusLiteral(cr, M1r, M0r, listBlocks(Cr)) == 2) redChain++;
            }
            if (allDead) ra1++;
          }
        }
        fl += f; rev += r; fa += fa1; reva += ra1;
        if (f) wF++;
        if (r) wRev++;
        if (f || fa1) wF2++;
        if (r || ra1) wRev2++;
      }
    printf("c=8 no finales: ventanas %ld; con (b) %ld\n", nwin, nb);
    printf("   listas: ventanas con falla %ld, con falla revivida %ld; listas falla %ld, revividas %ld\n", wF, wRev, fl, rev);
    printf("   una pareja en W_6: disposiciones falla %ld, revividas %ld\n", fa, reva);
    printf("   contando listas y disposiciones con una pareja: ventanas con falla %ld, con revivida %ld\n", wF2, wRev2);
    printf("   reducciones con cadena (debe ser 0): %ld\n", redChain);
    printf("   la falla de J₃ con c=8 está en el recorrido: %d; es revivida: %d\n", j3found, j3rev);
    check(redChain == 0, "Lema de reducción en las fallas no finales");
  }
  // c=9, ventanas no finales con (b), listas
  {
    int c = 9;
    vector<vector<Set>> M1s, M0s;
    genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
    const vector<BArr>& lists = allLists(c - 2);
    long nwin = 0, fl = 0, wF = 0, cl = 0;
    for (auto& M1 : M1s) {
      Mid md; bool built = false;
      for (auto& M0 : M0s) {
        if (!winCompatible(c, M1, M0) || winFinal(c, M1, M0)) continue;
        if (!features(c, M1, M0).b) continue;
        nwin++;
        if (!built) { md.build(c, M1); built = true; }
        Target T = mkTarget(mkWord(c, M0));
        vector<uint8_t> st; vector<uint64_t> good;
        listStatuses(md, lists, T, st, good);
        long f = 0;
        for (uint8_t s : st) { if (s == 1) f++; if (s != 2) cl++; }
        fl += f;
        if (f) wF++;
      }
    }
    printf("c=9 no finales con (b): ventanas %ld; listas falla %ld en %ld ventanas; listas cerradas %ld\n", nwin, fl, wF, cl);
  }
  printf("   tiempo de procesador acumulado %.1f s\n", cpuSeconds());
}

// ---------------------------------------------------------------- Parte G: intentos fallidos
static void partG() {
  printf("\n== Parte G: intentos fallidos\n");
  // 2: con (b), ¿toda B tiene continuación?
  for (int c : {8, 9}) {
    vector<vector<Set>> M1s, M0s;
    genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
    long nwin = 0, nfin = 0, nB = 0, nDeadB = 0, wDead = 0;
    for (auto& M1 : M1s) {
      Word W1 = mkWord(c - 1, M1);
      vector<BArr> Bs = allArr(W1.blocks);
      for (auto& M0 : M0s) {
        if (!winCompatible(c, M1, M0)) continue;
        if (!features(c, M1, M0).b) continue;
        nwin++;
        if (winFinal(c, M1, M0)) nfin++;
        Target T = mkTarget(mkWord(c, M0));
        long d = 0;
        for (auto& B : Bs) { nB++; if (!hasCont(B.P, T)) d++; }
        nDeadB += d;
        if (d) wDead++;
      }
    }
    printf("intento 2, c=%d: ventanas con (b) %ld (finales %ld); disposiciones de W_%d %ld; sin continuación %ld en %ld ventanas\n",
           c, nwin, nfin, c - 1, nB, nDeadB, wDead);
  }
  {
    int c = 9;
    vector<Set> M1 = {bv(0) | bv(1), bv(2) | bv(4), bv(3) | bv(5)};
    vector<Set> M0 = {bv(3) | bv(6), bv(4) | bv(5), bv(7) | bv(8)};
    vector<Set> B = {bv(3) | bv(5), bv(7), bv(0) | bv(1), bv(2) | bv(4), bv(6)};
    Word W0 = mkWord(c, M0);
    vector<BArr> Es = allArr(W0.blocks);
    long cnt = 0;
    for (auto& E : Es) if (transLit(prefixesOf(B), prefixesOf(E.blocks), c - 1)) cnt++;
    Feat ft = features(c, M1, M0);
    printf("   ejemplo del intento 2: compatibles %d, final %d, (b) %d; B=%s; continuaciones literales %ld de %zu\n",
           winCompatible(c, M1, M0), winFinal(c, M1, M0), ft.b, arrStr(B).c_str(), cnt, Es.size());
  }
  // 4: ejemplo con separación 3 en la cima
  {
    int c = 9;
    vector<Set> M1 = {bv(0) | bv(2), bv(1) | bv(6), bv(3) | bv(7)};
    vector<Set> M0 = {bv(0) | bv(1), bv(2) | bv(3), bv(4) | bv(5)};
    vector<int> C = {0, 1, 2, 3, 4, 5, 6};
    int s = statusLiteral(c, M1, M0, listBlocks(C));
    printf("   ejemplo del intento 4: compatibles %d, final %d, separación de la cima %d; C=0..6: %s (literal)\n",
           winCompatible(c, M1, M0), winFinal(c, M1, M0), sepOf(M0), stName(s));
  }
  // 6: la Afirmación 3 con cuatro prefijos fijos de B
  for (int c : {9, 10}) {
    int n = c - 2, g = c - 1;
    vector<Set> M1 = {bv(0) | bv(1), bv(2) | bv(4), bv(3) | bv(n)};
    vector<Set> M0 = {bv(0) | bv(4), bv(1) | bv(n), bv(2) | bv(3)};
    Word W1 = mkWord(c - 1, M1), W0 = mkWord(c, M0);
    vector<BArr> Bs = allArr(W1.blocks), Es = allArr(W0.blocks);
    vector<vector<Set>> Ep; for (auto& E : Es) Ep.push_back(prefixesOf(E.blocks));
    vector<int> T24 = {2, 4};
    long pairs = 0, escFull = 0, esc24 = 0;
    for (auto& B : Bs) {
      auto& bl = B.blocks;
      if (!(bl.front() == (bv(2) | bv(4)) && bl.back() == (bv(3) | bv(n)))) continue;
      // P_0, P_a (antes de [0,1]), Q_a (con [0,1]), Q_m (último prefijo propio)
      vector<Set> pre = prefixesOf(bl);
      Set P0 = pre[0], Qm = pre[pre.size() - 2];
      Set Pa = 0, Qa = 0;
      for (size_t i = 0; i < bl.size(); i++) if (bl[i] == (bv(0) | bv(1))) { Pa = pre[i - 1]; Qa = pre[i]; }
      vector<Set> four = {P0, Pa, Qa, Qm};
      for (auto& e : Ep) {
        pairs++;
        bool allF = true, all24 = true;
        for (Set P : four) {
          bool f1 = false, f2 = false;
          for (Set V : e) { if (serves(P, V, g)) f1 = true; if (servesT(P, V, g, T24)) f2 = true; }
          if (!f1) allF = false;
          if (!f2) all24 = false;
        }
        if (allF) escFull++;
        if (all24) esc24++;
      }
    }
    printf("intento 6, c=%d: pares (B,E) %ld; escapan con Gale completo %ld; escapan con umbrales 2 y 4 %ld\n", c, pairs, escFull, esc24);
  }
  printf("   tiempo de procesador acumulado %.1f s\n", cpuSeconds());
}

// ---------------------------------------------------------------- Parte H: tres y cuatro pasos
struct ExcWin { vector<Set> M3, M2, M1, M0; long nExc; vector<string> ex; vector<vector<Set>> exBlocks; };

static void partH(int cmax) {
  printf("\n== Parte H: tres y cuatro pasos\n");
  for (int c = 7; c <= cmax; c++) {
    double t0 = cpuSeconds();
    vector<vector<Set>> M1s, M0s;
    genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
    // palabras W_{c-2} y W_{c-3} con sus disposiciones
    vector<vector<Set>> M2s[4], M3s;
    for (int p = 0; p <= 3; p++) genMatchings(c - 2, p, M2s[p]);
    for (int p = 0; p <= 2; p++) genMatchings(c - 3, p, M3s);
    vector<vector<BArr>> C2[4];
    for (int p = 0; p <= 3; p++) for (auto& M2 : M2s[p]) C2[p].push_back(allArr(mkWord(c - 2, M2).blocks));
    vector<vector<BArr>> D3;
    for (auto& M3 : M3s) D3.push_back(allArr(mkWord(c - 3, M3).blocks));
    long nwin = 0, nfin = 0;
    long cont[4] = {0}, fal[4] = {0}, dcnt[4] = {0}, exc[4] = {0};
    vector<ExcWin> excWins;
    bool j3win = false; long j3exc = -1;
    for (auto& M1 : M1s) {
      Mid md; bool built = false;
      for (auto& M0 : M0s) {
        if (!winCompatible(c, M1, M0)) continue;
        nwin++;
        if (winFinal(c, M1, M0)) nfin++;
        if (!built) { md.build(c, M1); built = true; }
        Target T = mkTarget(mkWord(c, M0));
        vector<uint64_t> good = goodMask(md.Bs, T, md.nw);
        bool isJ3 = (c == 8 && M1 == vector<Set>{bv(0) | bv(1), bv(2) | bv(4), bv(3) | bv(6)} &&
                     M0 == vector<Set>{bv(0) | bv(4), bv(1) | bv(6), bv(2) | bv(3)});
        long excHere = 0;
        for (int p = 0; p <= 3; p++)
          for (size_t q = 0; q < M2s[p].size(); q++) {
            auto& M2 = M2s[p][q];
            if (!compatible({{&M2, c - 2}, {&M1, c - 1}, {&M0, c}})) continue;
            auto& Cs = C2[p][q];
            int nwC = (int)((Cs.size() + 63) / 64);
            vector<uint64_t> F(nwC, 0), H(nwC, 0);
            vector<uint64_t> m(md.nw);
            long nf = 0;
            for (size_t j = 0; j < Cs.size(); j++) {
              arrMask(Cs[j], c - 2, md.ok, md.nw, m.data());
              int s = statusOf(m.data(), good, md.nw);
              if (s >= 1) cont[p]++;
              if (s == 1) { fal[p]++; nf++; setBit(F, j); }
              if (s == 2) setBit(H, j);
            }
            if (!nf) continue;
            vector<uint64_t> okC = buildOk(c - 3, Cs, c - 3, nwC);
            for (size_t r = 0; r < M3s.size(); r++) {
              auto& M3 = M3s[r];
              if (!compatible({{&M3, c - 3}, {&M2, c - 2}, {&M1, c - 1}, {&M0, c}})) continue;
              vector<uint64_t> mD(nwC);
              long ne = 0; vector<string> ex; vector<vector<Set>> exb;
              for (auto& D : D3[r]) {
                arrMask(D, c - 3, okC, nwC, mD.data());
                if (!anyAnd(mD.data(), F.data(), nwC)) continue;
                dcnt[p]++;
                if (!anyAnd(mD.data(), H.data(), nwC)) { exc[p]++; ne++; ex.push_back(arrStr(D.blocks)); exb.push_back(D.blocks); }
              }
              if (ne) { excWins.push_back({M3, M2, M1, M0, ne, ex, exb}); excHere += ne; }
            }
          }
        if (isJ3) { j3win = true; j3exc = excHere; }
      }
    }
    printf("c=%d: ventanas %ld (finales %ld, no finales %ld)\n", c, nwin, nfin, nwin - nfin);
    for (int p = 0; p <= 3; p++)
      printf("   parejas de W_%d=%d: C con continuación %ld; fallas %ld; D con una continuación falla %ld; excepciones %ld\n",
             c - 2, p, cont[p], fal[p], dcnt[p], exc[p]);
    if (c == 8) printf("   ventana de J₃ recorrida: %d; excepciones en ella: %ld\n", j3win, j3exc);
    printf("   ventanas de cuatro palabras con excepciones: %zu\n", excWins.size());
    for (auto& w : excWins) {
      printf("     W_%d=%s W_%d=%s W_%d=%s W_%d=%s: %ld excepciones:", c - 3, pairsStr(w.M3).c_str(), c - 2, pairsStr(w.M2).c_str(),
             c - 1, pairsStr(w.M1).c_str(), c, pairsStr(w.M0).c_str(), w.nExc);
      for (auto& s : w.ex) printf(" (%s)", s.c_str());
      printf("\n");
    }
    // control literal de cada excepción: alguna continuación falla y ninguna cadena de tres pasos
    if (!excWins.empty()) {
      long litOk = 0, litBad = 0;
      for (auto& w : excWins) {
        vector<BArr> Cs = allArr(mkWord(c - 2, w.M2).blocks);
        vector<int> stC;
        for (auto& Ca : Cs) stC.push_back(statusLiteral(c, w.M1, w.M0, Ca.blocks));
        for (auto& Db : w.exBlocks) {
          vector<Set> Dp = prefixesOf(Db);
          bool hf = false, hh = false;
          for (size_t j = 0; j < Cs.size(); j++)
            if (transLit(Dp, prefixesOf(Cs[j].blocks), c - 3)) { if (stC[j] == 1) hf = true; if (stC[j] == 2) hh = true; }
          if (hf && !hh) litOk++; else litBad++;
        }
      }
      printf("   control literal de las excepciones: confirmadas %ld, no confirmadas %ld\n", litOk, litBad);
      check(litBad == 0, "excepciones de tres pasos, literal");
    }
    // cuatro pasos
    if (!excWins.empty()) {
      vector<vector<Set>> M4s;
      for (int p = 0; p <= 2; p++) genMatchings(c - 4, p, M4s);
      long nF = 0, nFbad = 0;
      for (auto& w : excWins) {
        Mid md; md.build(c, w.M1);
        Target T = mkTarget(mkWord(c, w.M0));
        vector<uint64_t> good = goodMask(md.Bs, T, md.nw);
        vector<BArr> Cs = allArr(mkWord(c - 2, w.M2).blocks);
        int nwC = (int)((Cs.size() + 63) / 64);
        vector<uint64_t> F(nwC, 0), H(nwC, 0), m(md.nw);
        for (size_t j = 0; j < Cs.size(); j++) {
          arrMask(Cs[j], c - 2, md.ok, md.nw, m.data());
          int s = statusOf(m.data(), good, md.nw);
          if (s == 1) setBit(F, j);
          if (s == 2) setBit(H, j);
        }
        vector<uint64_t> okC = buildOk(c - 3, Cs, c - 3, nwC);
        vector<BArr> Ds = allArr(mkWord(c - 3, w.M3).blocks);
        int nwD = (int)((Ds.size() + 63) / 64);
        vector<uint64_t> Exc(nwD, 0), H3(nwD, 0), mD(nwC);
        for (size_t j = 0; j < Ds.size(); j++) {
          arrMask(Ds[j], c - 3, okC, nwC, mD.data());
          bool hf = anyAnd(mD.data(), F.data(), nwC), hh = anyAnd(mD.data(), H.data(), nwC);
          if (hf && !hh) setBit(Exc, j);
          if (hh) setBit(H3, j);
        }
        vector<uint64_t> okD = buildOk(c - 4, Ds, c - 4, nwD);
        for (auto& M4 : M4s) {
          if (!compatible({{&M4, c - 4}, {&w.M3, c - 3}, {&w.M2, c - 2}, {&w.M1, c - 1}, {&w.M0, c}})) continue;
          vector<BArr> Fs = allArr(mkWord(c - 4, M4).blocks);
          vector<uint64_t> mF(nwD);
          for (auto& Fa : Fs) {
            arrMask(Fa, c - 4, okD, nwD, mF.data());
            if (!anyAnd(mF.data(), Exc.data(), nwD)) continue;
            nF++;
            if (!anyAnd(mF.data(), H3.data(), nwD)) nFbad++;
          }
        }
      }
      printf("   cuatro pasos: disposiciones F de W_%d con una continuación excepción %ld; sin cadena de cuatro pasos %ld\n", c - 4, nF, nFbad);
    }
    printf("   tiempo de procesador acumulado %.1f s (esta c: %.1f s)\n", cpuSeconds(), cpuSeconds() - t0);
    fflush(stdout);
  }
}

// ---------------------------------------------------------------- Parte J: dato del revisor, fallas revividas con parejas en W_{c-2}
// Recorre toda ventana compatible (final o no) con tres parejas en W_{c-1} y en W_c, y toda palabra W_{c-2}
// compatible con 1 a 3 parejas. Una falla es revivida si todas sus reducciones están muertas.
static void partJ(int cmax) {
  printf("\n== Parte J: fallas revividas con parejas en W_{c-2} (dato del revisor, fuera de la nota)\n");
  for (int c = 7; c <= cmax; c++) {
    double t0 = cpuSeconds();
    vector<vector<Set>> M1s, M0s, M2s[4];
    genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
    for (int p = 1; p <= 3; p++) genMatchings(c - 2, p, M2s[p]);
    vector<vector<BArr>> C2[4];
    for (int p = 1; p <= 3; p++) for (auto& M2 : M2s[p]) C2[p].push_back(allArr(mkWord(c - 2, M2).blocks));
    long fal[2][4][2] = {}, rev[2][4][2] = {}, redChain = 0, wRevB = 0, nWinJ[2] = {0, 0}, litChecked = 0, litBadJ = 0;
    string ejemplo;
    for (auto& M1 : M1s) {
      Mid md; bool built = false;
      for (auto& M0 : M0s) {
        if (!winCompatible(c, M1, M0)) continue;
        int fin = winFinal(c, M1, M0) ? 1 : 0;
        int b = features(c, M1, M0).b ? 1 : 0;
        if (c >= 9 && !b) continue;  // con c=9, solo ventanas con (b)
        nWinJ[fin]++;
        if (!built) { md.build(c, M1); built = true; }
        Target T = mkTarget(mkWord(c, M0));
        vector<uint64_t> good = goodMask(md.Bs, T, md.nw);
        vector<uint64_t> m(md.nw);
        bool revHere = false;
        for (int p = 1; p <= 3; p++)
          for (size_t q = 0; q < M2s[p].size(); q++) {
            auto& M2 = M2s[p][q];
            if (!compatible({{&M2, c - 2}, {&M1, c - 1}, {&M0, c}})) continue;
            for (auto& Ca : C2[p][q]) {
              arrMask(Ca, c - 2, md.ok, md.nw, m.data());
              if (statusOf(m.data(), good, md.nw) != 1) continue;
              fal[fin][p][b]++;
              bool allDead = true;
              for (int ord = 0; ord < (1 << p); ord++) {
                vector<int> Cl; int k = 0;
                for (Set bl : Ca.blocks) {
                  if (pc(bl) == 1) { Cl.push_back(lowBit(bl)); continue; }
                  if ((ord >> k++) & 1) { Cl.push_back(topBit(bl)); Cl.push_back(lowBit(bl)); }
                  else { Cl.push_back(lowBit(bl)); Cl.push_back(topBit(bl)); }
                }
                int cr; vector<Set> M1r, M0r; vector<int> Cr;
                reduce(c, M1, M0, Cl, cr, M1r, M0r, Cr);
                if (hasContLiteral(cr, M1r, Cr)) {
                  allDead = false;
                  if (statusLiteral(cr, M1r, M0r, listBlocks(Cr)) == 2) redChain++;
                }
              }
              if (allDead && litChecked < 200) {
                litChecked++;
                if (statusLiteral(c, M1, M0, Ca.blocks) != 1) litBadJ++;
              }
              if (allDead) {
                rev[fin][p][b]++;
                if (b) revHere = true;
                if (b && ejemplo.empty())
                  ejemplo = "W_" + to_string(c - 2) + "=" + pairsStr(M2) + " W_" + to_string(c - 1) + "=" + pairsStr(M1) +
                            " W_" + to_string(c) + "=" + pairsStr(M0) + " C=" + arrStr(Ca.blocks) + (fin ? " (final)" : " (no final)");
              }
            }
          }
        if (revHere) wRevB++;
      }
    }
    printf("c=%d%s: ventanas finales %ld, no finales %ld; fallas con parejas en W_%d, y cuántas son revividas\n", c,
           c >= 9 ? " (solo ventanas con (b))" : "", nWinJ[1], nWinJ[0], c - 2);
    long totF = 0;
    for (int fin = 0; fin <= 1; fin++) for (int p = 1; p <= 3; p++) for (int b = 0; b <= 1; b++) totF += fal[fin][p][b];
    if (!totF) printf("   ninguna disposición con parejas en W_%d es falla\n", c - 2);
    for (int fin = 1; fin >= 0; fin--)
      for (int b = 0; b <= 1; b++)
        for (int p = 1; p <= 3; p++)
          if (fal[fin][p][b])
            printf("   ventanas %s, %s, %d pareja%s en W_%d: fallas %ld, revividas %ld\n", fin ? "finales" : "no finales",
                   b ? "con (b)" : "sin (b)", p, p > 1 ? "s" : "", c - 2, fal[fin][p][b], rev[fin][p][b]);
    printf("   ventanas con una falla revivida y (b): %ld\n", wRevB);
    if (!ejemplo.empty()) printf("   primera falla revivida con (b): %s\n", ejemplo.c_str());
    printf("   reducciones con cadena (debe ser 0): %ld\n", redChain);
    printf("   control literal: fallas revividas comprobadas como falla %ld (las primeras, hasta 200), discrepancias %ld\n", litChecked, litBadJ);
    check(redChain == 0, "parte J, Lema de reducción");
    check(litBadJ == 0, "parte J, definición literal");
    printf("   tiempo de procesador acumulado %.1f s (esta c: %.1f s)\n", cpuSeconds(), cpuSeconds() - t0);
  }
}

// ---------------------------------------------------------------- Parte K: dato del revisor, (b) sin compatibilidad
// Ventanas finales con c=8, tres parejas en W_7 y en W_8, con (b) y palabras NO compatibles.
static void partK() {
  printf("\n== Parte K: ventanas finales con (b) y palabras no compatibles, c=8 y c=9 (dato del revisor)\n");
  for (int c = 8; c <= 9; c++) {
  vector<vector<Set>> M1s, M0s;
  genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
  const vector<BArr>& lists = allLists(c - 2);
  long nwin = 0, wF = 0, fl = 0; string ej;
  for (auto& M1 : M1s) {
    Mid md; bool built = false;
    for (auto& M0 : M0s) {
      if (winCompatible(c, M1, M0) || !winFinal(c, M1, M0) || !features(c, M1, M0).b) continue;
      nwin++;
      if (!built) { md.build(c, M1); built = true; }
      Target T = mkTarget(mkWord(c, M0));
      vector<uint8_t> st; vector<uint64_t> good;
      listStatuses(md, lists, T, st, good);
      long f = 0;
      for (size_t i = 0; i < st.size(); i++)
        if (st[i] == 1) {
          f++;
          if (ej.empty()) {
            int sl = statusLiteral(c, M1, M0, lists[i].blocks);
            ej = "W_" + to_string(c - 1) + "=" + pairsStr(M1) + " W_" + to_string(c) + "=" + pairsStr(M0) + " C=" + arrStr(lists[i].blocks) + " (literal: " + stName(sl) + ")";
            check(sl == 1, "parte K, ejemplo literal");
          }
        }
      fl += f;
      if (f) wF++;
    }
  }
  printf("c=%d: ventanas finales no compatibles con (b) %ld; con falla %ld; listas falla %ld\n", c, nwin, wF, fl);
  if (!ej.empty()) printf("   ejemplo: %s\n", ej.c_str());
  }
}

// ---------------------------------------------------------------- Parte L: segunda vuelta
// c=10, ventanas finales compatibles con (b): cuántas disposiciones B de W_9 no tienen continuación,
// y en cuántas ventanas. Después, tres ventanas por la definición literal: B sin continuación y listas falla.
static void partL() {
  printf("\n== Parte L: segunda vuelta; c=10 con (b): disposiciones B sin continuación\n");
  int c = 10;
  vector<vector<Set>> M1s, M0s;
  genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
  long nwin = 0, nB = 0, dead = 0, wDead = 0;
  for (auto& M1 : M1s) {
    Mid md; bool built = false;
    for (auto& M0 : M0s) {
      if (!winCompatible(c, M1, M0) || !winFinal(c, M1, M0) || !features(c, M1, M0).b) continue;
      nwin++;
      if (!built) { md.build(c, M1); built = true; }
      Target T = mkTarget(mkWord(c, M0));
      vector<uint64_t> good = goodMask(md.Bs, T, md.nw);
      long d = 0;
      for (size_t j = 0; j < md.Bs.size(); j++) { nB++; if (!testBit(good, j)) d++; }
      dead += d;
      if (d) wDead++;
    }
  }
  printf("c=10: ventanas finales compatibles con (b) %ld; disposiciones B de W_9 %ld; sin continuación %ld, en %ld ventanas\n",
         nwin, nB, dead, wDead);
  // las tres ventanas que el registro del autor mira por la definición literal
  vector<Set> M1 = {bv(0) | bv(1), bv(2) | bv(3), bv(4) | bv(5)};
  const vector<BArr>& lists = allLists(c - 2);
  long bad = 0;
  for (int x : {1, 2, 3}) {
    vector<Set> M0 = {bv(0) | bv(6), bv(x) | bv(7), bv(8) | bv(9)};
    bool ok = winCompatible(c, M1, M0) && winFinal(c, M1, M0) && features(c, M1, M0).b;
    // rápido
    Mid md; md.build(c, M1);
    Target T = mkTarget(mkWord(c, M0));
    vector<uint8_t> st; vector<uint64_t> good;
    listStatuses(md, lists, T, st, good);
    long dFast = 0, fFast = 0;
    for (size_t j = 0; j < md.Bs.size(); j++) if (!testBit(good, j)) dFast++;
    for (uint8_t v : st) if (v == 1) fFast++;
    // literal
    vector<BArr> Bs = allArr(mkWord(c - 1, M1).blocks), Es = allArr(mkWord(c, M0).blocks);
    vector<vector<Set>> BP, EP;
    for (auto& B : Bs) BP.push_back(prefixesOf(B.blocks));
    for (auto& E : Es) EP.push_back(prefixesOf(E.blocks));
    vector<char> alive(Bs.size(), 0);
    long dLit = 0;
    for (size_t b = 0; b < Bs.size(); b++) {
      for (size_t e = 0; e < Es.size() && !alive[b]; e++) if (transLit(BP[b], EP[e], c - 1)) alive[b] = 1;
      if (!alive[b]) dLit++;
    }
    long fLit = 0, contLit = 0;
    for (auto& Cl : lists) {
      vector<Set> CP = prefixesOf(Cl.blocks);
      bool cont = false, chain = false;
      for (size_t b = 0; b < Bs.size() && !chain; b++)
        if (transLit(CP, BP[b], c - 2)) { cont = true; if (alive[b]) chain = true; }
      if (cont) contLit++;
      if (cont && !chain) fLit++;
    }
    printf("   W_9=%s W_10=%s: (b) y final %d; B sin continuación: literal %ld, búsqueda %ld; listas %zu, con continuación %ld; listas falla: literal %ld, búsqueda %ld\n",
           pairsStr(M1).c_str(), pairsStr(M0).c_str(), ok, dLit, dFast, lists.size(), contLit, fLit, fFast);
    if (!ok || dLit != dFast || fLit != fFast) bad++;
  }
  check(bad == 0, "parte L, tres ventanas por la definición literal");
  printf("   tiempo de procesador acumulado %.1f s\n", cpuSeconds());
}

// ---------------------------------------------------------------- Parte I: dato del revisor, base con (b) y c°=10
static void partI(int c) {
  printf("\n== Parte I: ventanas finales con (b) y c=%d (dato del revisor, fuera de la nota)\n", c);
  double t0 = cpuSeconds();
  vector<vector<Set>> M1s, M0s;
  genMatchings(c - 1, 3, M1s); genMatchings(c, 3, M0s);
  const vector<BArr>& lists = allLists(c - 2);
  long nwin = 0, wF = 0, fl = 0, cl = 0, nM1 = 0, litW = 0, litL = 0, litBad = 0;
  for (auto& M1 : M1s) {
    vector<const vector<Set>*> tops;
    for (auto& M0 : M0s)
      if (winCompatible(c, M1, M0) && winFinal(c, M1, M0) && features(c, M1, M0).b) tops.push_back(&M0);
    if (tops.empty()) continue;
    nM1++;
    Mid md; md.build(c, M1);
    int nw = md.nw;
    // máscaras de las listas, agrupadas
    vector<uint64_t> all(lists.size() * nw);
    for (size_t i = 0; i < lists.size(); i++) arrMask(lists[i], c - 2, md.ok, nw, &all[i * nw]);
    vector<size_t> idx(lists.size());
    for (size_t i = 0; i < idx.size(); i++) idx[i] = i;
    sort(idx.begin(), idx.end(), [&](size_t a, size_t b) { return lexicographical_compare(&all[a * nw], &all[a * nw] + nw, &all[b * nw], &all[b * nw] + nw); });
    vector<size_t> rep; vector<long> cnt;
    for (size_t t = 0; t < idx.size(); t++) {
      if (t && equal(&all[idx[t] * nw], &all[idx[t] * nw] + nw, &all[idx[t - 1] * nw])) { cnt.back()++; continue; }
      rep.push_back(idx[t]); cnt.push_back(1);
    }
    for (auto* pM0 : tops) {
      nwin++;
      Target T = mkTarget(mkWord(c, *pM0));
      vector<uint64_t> good = goodMask(md.Bs, T, nw);
      long f = 0;
      for (size_t r = 0; r < rep.size(); r++) {
        int st = statusOf(&all[rep[r] * nw], good, nw);
        if (st == 1) f += cnt[r];
        if (st != 2) cl += cnt[r];
      }
      fl += f;
      if (f) wF++;
      // control literal en una muestra: una ventana de cada 2000; tres listas con cadena y tres sin continuación
      if ((nwin - 1) % 2000 == 0) {
        litW++;
        int want[3] = {3, 3, 3};
        for (size_t i = (size_t)(nwin * 7919) % lists.size(), t = 0; t < lists.size() && (want[0] || want[1] || want[2]); t++, i = (i + 1) % lists.size()) {
          int st = statusOf(&all[i * nw], good, nw);
          if (!want[st]) continue;
          want[st]--;
          litL++;
          if (statusLiteral(c, M1, *pM0, lists[i].blocks) != st) litBad++;
        }
      }
    }
  }
  printf("c=%d: ventanas finales con (b) %ld (palabras W_%d usadas %ld); con falla %ld; listas falla %ld; listas cerradas %ld\n", c, nwin, c - 1, nM1, wF, fl, cl);
  printf("   control literal: ventanas %ld (una de cada 2000), listas %ld, discrepancias %ld\n", litW, litL, litBad);
  check(litBad == 0, "parte I, definición literal");
  printf("   tiempo de procesador acumulado %.1f s (esta parte: %.1f s)\n", cpuSeconds(), cpuSeconds() - t0);
}

int main(int argc, char** argv) {
  string parts = argc > 1 ? argv[1] : "ABCDEFGHIJKL";
  int cmaxB = 9, cmaxD = 13, cmaxH = 8;
  if (argc > 2) cmaxB = atoi(argv[2]);
  if (argc > 3) cmaxH = atoi(argv[3]);
  setvbuf(stdout, nullptr, _IOLBF, 0);
  printf("Revisión independiente: programa propio. Partes: %s. cmaxB=%d cmaxH=%d\n", parts.c_str(), cmaxB, cmaxH);
  initGale();
  // autoprueba del orden de Gale con conjuntos chicos: comparación con la definición por umbrales
  {
    long bad = 0;
    for (Set X = 0; X < 256; X++)
      for (Set Y = 0; Y < 256; Y++) {
        bool d = true;
        for (int t = 0; t <= 8; t++) { Set hi = ~((1u << t) - 1); if (pc(X & hi) > pc(Y & hi)) d = false; }
        if (d != gale(X, Y)) bad++;
      }
    printf("Gale: discrepancias con la definición por umbrales: %ld\n", bad);
    check(bad == 0, "Gale");
  }
  for (char p : parts) {
    switch (p) {
      case 'A': partA(); break;
      case 'B': partB(cmaxB); break;
      case 'C': partC(); break;
      case 'D': partD(cmaxD); break;
      case 'E': partE(); break;
      case 'F': partF(); break;
      case 'G': partG(); break;
      case 'H': partH(cmaxH); break;
      case 'I': partI(10); break;
      case 'i': partI(9); break;
      case 'J': partJ(9); break;
      case 'K': partK(); break;
      case 'L': partL(); break;
    }
  }
  printf("\nControles fallidos: %ld\n", fails);
  printf("Tiempo de procesador total %.1f s\n", cpuSeconds());
  return 0;
}
