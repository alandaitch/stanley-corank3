// revision_lg1.cpp
// Control propio del revisor independiente de LG1_ALINEACION.md.
// 23 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch.
// Sale de las definiciones de la nota (§2) y del puente (§3).
// No usa código ni registros del autor.
//
// Compilar: clang++ -O2 -std=c++17 -o revision_lg1 revision_lg1.cpp
// Órdenes:
//   ./revision_lg1 autoprueba   compara las búsquedas con recorridos literales
//   ./revision_lg1 datos C      partes A, C a G con c = 4..C (C <= 8)
//   ./revision_lg1 datosc C     lo mismo, solo con c = C
//   ./revision_lg1 parteB C     parte B con c = 4..C (C <= 7)
//   ./revision_lg1 ejemplos     ejemplos de la nota y el contraejemplo de c = 9
//   ./revision_lg1 dos9         clase de dos sueltas con c = 9 y W_7 sin parejas
//   ./revision_lg1 nueve K      parte A con c = 9 y dos parejas o más en mu (K = 1: completa)
//   ./revision_lg1 sinhip9 K    c = 9 sin la hipótesis: ejemplos sin cadena, con K parejas en mu
//   ./revision_lg1 segunda      segunda vuelta: parte H con c = 9 y ejemplos nuevos de la nota

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <ctime>
#include <vector>
#include <string>
#include <algorithm>
#include <numeric>
#include <functional>
#include <unordered_map>
#include <map>
using namespace std;

typedef uint32_t Mask;
typedef vector<Mask> Disp;
static const Mask NONE = 0xFFFFFFFFu;
static const int MAXL = 10;

static inline int pc(Mask x) { return __builtin_popcount(x); }
static inline int hb(Mask x) { return 31 - __builtin_clz(x); }
static inline int lb(Mask x) { return __builtin_ctz(x); }
static inline Mask bit(int i) { return 1u << i; }
static double cpu() { return (double)clock() / CLOCKS_PER_SEC; }
static void fallo(const char* s) { fprintf(stderr, "ERROR: %s\n", s); exit(1); }

// ---------- Orden de Gale por umbrales ----------
static vector<uint8_t> LEQ;
static bool galeUmbral(Mask X, Mask Y) {
  int cx = 0, cy = 0;
  for (int t = MAXL - 1; t >= 0; --t) {
    cx += (X >> t) & 1; cy += (Y >> t) & 1;
    if (cx > cy) return false;
  }
  return true;
}
static void initLeq() {
  size_t N = (size_t)1 << MAXL;
  LEQ.assign(N * N, 0);
  for (Mask X = 0; X < N; ++X)
    for (Mask Y = 0; Y < N; ++Y) LEQ[((size_t)X << MAXL) | Y] = galeUmbral(X, Y);
}
static inline bool leq(Mask X, Mask Y) { return LEQ[((size_t)X << MAXL) | Y]; }

// Servir, literal (puente §3): V nuevo sirve a P viejo, letra nueva g.
static inline bool serves(Mask P, Mask V, int g) {
  int p = pc(P), v = pc(V);
  if (v == p) return leq(P, V);
  if (v == p + 1) return leq(V, P | bit(g));
  return false;
}
static inline Mask sinTope(Mask V) { return V ? (V & ~bit(hb(V))) : 0; }
// P ⊳ V, como la define la nota (§2, Notación).
static inline bool tri(Mask P, Mask V) {
  int p = pc(P), v = pc(V);
  if (v == p) return leq(P, V);
  if (v == p + 1) return leq(sinTope(V), P);
  return false;
}

// ---------- Disposiciones ----------
static Mask lettersOf(const Disp& d) { Mask m = 0; for (Mask b : d) m |= b; return m; }
static vector<Mask> prefixesOf(const Disp& d) {
  vector<Mask> r; Mask c = 0; r.push_back(0);
  for (Mask b : d) { c |= b; r.push_back(c); }
  return r;
}
static long long TRANS_CALLS = 0;
// Transición literal: todo prefijo de A tiene un servidor en B.
static bool transLit(const Disp& A, const Disp& B, int g) {
  TRANS_CALLS++;
  if ((lettersOf(A) & bit(g)) || ((lettersOf(A) | bit(g)) != lettersOf(B))) fallo("transLit: letras");
  vector<Mask> pa = prefixesOf(A), pb = prefixesOf(B);
  for (Mask P : pa) {
    bool ok = false;
    for (Mask V : pb) if (serves(P, V, g)) { ok = true; break; }
    if (!ok) return false;
  }
  return true;
}
static Disp removeLetter(const Disp& A, int x) {
  Disp r;
  for (Mask b : A) {
    if (b & bit(x)) { Mask o = b & ~bit(x); if (o) r.push_back(o); }
    else r.push_back(b);
  }
  return r;
}
// Pone el bloque x justo después del prefijo Q de A.
static Disp insertAfter(const Disp& A, Mask Q, int x) {
  Disp r; Mask c = 0; bool done = false;
  if (Q == 0) { r.push_back(bit(x)); done = true; }
  for (Mask b : A) {
    r.push_back(b); c |= b;
    if (!done && c == Q) { r.push_back(bit(x)); done = true; }
  }
  if (!done) fallo("insertAfter: Q no es prefijo");
  return r;
}
static Disp reversed(const Disp& d) { return Disp(d.rbegin(), d.rend()); }
static string dispStr(const Disp& d) {
  string s;
  for (size_t i = 0; i < d.size(); i++) {
    if (i) s += ' ';
    Mask b = d[i];
    if (pc(b) == 1) s += char('0' + lb(b));
    else { s += '['; s += char('0' + lb(b)); s += ' '; s += char('0' + hb(b)); s += ']'; }
  }
  return s;
}
static Disp parseDisp(const char* s) {
  Disp d; const char* p = s;
  while (*p) {
    if (*p == '[') {
      p++; Mask m = 0;
      while (*p && *p != ']') { if (*p >= '0' && *p <= '9') m |= bit(*p - '0'); p++; }
      if (*p) p++;
      d.push_back(m);
    } else if (*p >= '0' && *p <= '9') { d.push_back(bit(*p - '0')); p++; }
    else p++;
  }
  return d;
}
static vector<Mask> parsePairs(const char* s) {
  vector<Mask> r; const char* p = s;
  while (*p) {
    if (*p >= '0' && *p <= '9' && p[1] >= '0' && p[1] <= '9') { r.push_back(bit(p[0] - '0') | bit(p[1] - '0')); p += 2; }
    else p++;
  }
  return r;
}

// ---------- Palabras ----------
struct Word { vector<Mask> blocks; Mask F = 0; };
static Word mkWord(int L, const vector<Mask>& pairs) {
  Word w; Mask cov = 0;
  for (Mask p : pairs) { w.blocks.push_back(p); cov |= p; }
  for (int i = 0; i < L; i++) if (!(cov & bit(i))) w.blocks.push_back(bit(i));
  sort(w.blocks.begin(), w.blocks.end());
  w.F = (1u << L) - 1;
  return w;
}
static Word wordMinus(const Word& w, int x) {
  Word r; bool found = false;
  for (Mask b : w.blocks) {
    if (b == bit(x)) { found = true; continue; }
    if (b & bit(x)) fallo("wordMinus: letra en pareja");
    r.blocks.push_back(b);
  }
  if (!found) fallo("wordMinus: falta la letra");
  r.F = w.F & ~bit(x);
  return r;
}
static bool isDispOf(const Disp& d, const Word& w) {
  vector<Mask> a = d; sort(a.begin(), a.end()); return a == w.blocks;
}
static vector<Disp> allDisps(const Word& w) {
  vector<int> idx(w.blocks.size()); iota(idx.begin(), idx.end(), 0);
  vector<Disp> out;
  do { Disp d; for (int i : idx) d.push_back(w.blocks[i]); out.push_back(d); }
  while (next_permutation(idx.begin(), idx.end()));
  return out;
}
static long long FACT[14];
// Rango lexicográfico de la permutación de bloques (coincide con allDisps).
static int rankDisp(const Disp& d, const Word& w) {
  int k = w.blocks.size(); long long r = 0; uint32_t used = 0;
  for (int i = 0; i < k; i++) {
    int x = lower_bound(w.blocks.begin(), w.blocks.end(), d[i]) - w.blocks.begin();
    int sm = pc(~used & ((1u << x) - 1));
    r += sm * FACT[k - 1 - i]; used |= 1u << x;
  }
  return (int)r;
}
static void genMatchings(int L, vector<vector<Mask>>& out) {
  vector<Mask> cur;
  function<void(int, Mask)> rec = [&](int i, Mask used) {
    while (i < L && (used & bit(i))) i++;
    if (i >= L) { out.push_back(cur); return; }
    rec(i + 1, used | bit(i));
    for (int j = i + 1; j < L; j++)
      if (!(used & bit(j))) { cur.push_back(bit(i) | bit(j)); rec(i + 1, used | bit(i) | bit(j)); cur.pop_back(); }
  };
  rec(0, 0);
}
static bool hasMask(const vector<Mask>& v, Mask m) { for (Mask x : v) if (x == m) return true; return false; }
static Mask coverOf(const vector<Mask>& v) { Mask m = 0; for (Mask x : v) m |= x; return m; }
static string pairsStr(const vector<Mask>& v) {
  string s = "{";
  for (size_t i = 0; i < v.size(); i++) { if (i) s += ","; s += char('0' + lb(v[i])); s += char('0' + hb(v[i])); }
  return s + "}";
}

// ---------- Búsqueda de continuaciones ----------
// Estado: el prefijo V del destino ya armado. Una transición es válida
// si cada paso cumple condiciones locales (ver la explicación en el informe).
struct Searcher {
  const vector<Mask>* wb = nullptr; Mask F = 0; int g = 0;
  Mask PA[24];
  int mode = 0; Mask zfm = 0;       // 1: zfm primero; 2: zfm último
  bool align = false; int h = 0; bool tard[24];
  vector<uint32_t> mgen; vector<uint8_t> mval; uint32_t gen = 0;
  vector<uint32_t> cgen; vector<uint64_t> cval; uint32_t cg = 0;
  vector<Mask> path;
  Searcher() {
    size_t N = (size_t)1 << MAXL;
    mgen.assign(N, 0); mval.assign(N, 0); cgen.assign(N, 0); cval.assign(N, 0);
  }
  void origin(const Disp& A) {
    for (int i = 0; i < 24; i++) { PA[i] = NONE; tard[i] = false; }
    Mask c = 0; PA[0] = 0;
    for (Mask b : A) { c |= b; PA[pc(c)] = c; }
  }
  void dest(const Word& W, int g_) { wb = &W.blocks; F = W.F; g = g_; }
  void plain() { align = false; mode = 0; }
  inline bool okI(int s, Mask V) const { return leq(PA[s], V); }
  inline bool okII(int s, Mask V2) const {
    if (!align) return leq(V2, PA[s] | bit(g));
    if (!leq(sinTope(V2), PA[s])) return false;
    if (tard[s] && hb(V2) > h) return false;
    return true;
  }
  inline bool allowed(Mask V, Mask beta) const {
    if (mode == 1) return (V == 0) ? (beta == zfm) : true;
    if (mode == 2) return (beta == zfm) ? (V == (F & ~zfm)) : true;
    return true;
  }
  inline bool step(Mask /*V*/, int t, bool pend, Mask V2) const {
    int t2 = pc(V2);
    if (t2 == t + 1) return !(pend && !okII(t, V2));
    if (pend) return false;
    if (PA[t + 1] != NONE && !okII(t + 1, V2)) return false;
    return true;
  }
  bool rec(Mask V) {
    if (V == F) return true;
    if (mgen[V] == gen) return mval[V];
    int t = pc(V); bool pend = (PA[t] != NONE) && !okI(t, V);
    bool res = false;
    for (Mask beta : *wb) {
      if (beta & V) continue;
      if (!allowed(V, beta)) continue;
      Mask V2 = V | beta;
      if (!step(V, t, pend, V2)) continue;
      if (rec(V2)) { res = true; break; }
    }
    mgen[V] = gen; mval[V] = res; return res;
  }
  bool exists() { ++gen; return rec(0); }
  bool first(Disp& out) {
    ++gen; out.clear();
    if (!rec(0)) return false;
    Mask V = 0;
    while (V != F) {
      int t = pc(V); bool pend = (PA[t] != NONE) && !okI(t, V); bool moved = false;
      for (Mask beta : *wb) {
        if (beta & V) continue;
        if (!allowed(V, beta)) continue;
        Mask V2 = V | beta;
        if (!step(V, t, pend, V2)) continue;
        if (rec(V2)) { out.push_back(beta); V = V2; moved = true; break; }
      }
      if (!moved) fallo("first: sin camino");
    }
    return true;
  }
  template <class CB> bool enumRec(Mask V, CB& cb) {
    if (V == F) return cb(path);
    int t = pc(V); bool pend = (PA[t] != NONE) && !okI(t, V);
    for (Mask beta : *wb) {
      if (beta & V) continue;
      if (!allowed(V, beta)) continue;
      Mask V2 = V | beta;
      if (!step(V, t, pend, V2)) continue;
      if (!rec(V2)) continue;
      path.push_back(beta);
      bool st = enumRec(V2, cb);
      path.pop_back();
      if (st) return true;
    }
    return false;
  }
  // cb devuelve true para cortar.
  template <class CB> void enumerate(CB& cb) { ++gen; path.clear(); if (rec(0)) enumRec(0, cb); }
  uint64_t crec(Mask V) {
    if (V == F) return 1;
    if (cgen[V] == cg) return cval[V];
    int t = pc(V); bool pend = (PA[t] != NONE) && !okI(t, V);
    uint64_t s = 0;
    for (Mask beta : *wb) {
      if (beta & V) continue;
      if (!allowed(V, beta)) continue;
      Mask V2 = V | beta;
      if (!step(V, t, pend, V2)) continue;
      s += crec(V2);
    }
    cgen[V] = cg; cval[V] = s; return s;
  }
  uint64_t count() { ++cg; return crec(0); }
};

static Searcher SH;   // continuaciones simples
static bool hasCont(const Disp& A, const Word& W, int g) { SH.plain(); SH.origin(A); SH.dest(W, g); return SH.exists(); }
static bool firstCont(const Disp& A, const Word& W, int g, Disp& out) { SH.plain(); SH.origin(A); SH.dest(W, g); return SH.first(out); }
static uint64_t countCont(const Disp& A, const Word& W, int g) { SH.plain(); SH.origin(A); SH.dest(W, g); return SH.count(); }
static Mask firstServer(Mask P, const Disp& B, int g) {
  for (Mask V : prefixesOf(B)) if (serves(P, V, g)) return V;
  fallo("firstServer: sin servidor");
  return 0;
}

// ---------- Lema de alineación ----------
struct AlignInfo { Disp Dpp; Mask R = 0; bool Rtotal = false; };
static AlignInfo alignInfo(const Disp& M, int h) {
  AlignInfo ai; bool seen = false;
  for (Mask b : M) {
    if (b & bit(h)) { Mask o = b & ~bit(h); if (o) { ai.Dpp.push_back(o); ai.R |= o; } seen = true; }
    else { ai.Dpp.push_back(b); if (!seen) ai.R |= b; }
  }
  ai.Rtotal = (ai.R == lettersOf(ai.Dpp));
  return ai;
}
// Condiciones (a) y (b) como búsqueda: el total de D'' queda fuera.
static void setupAlign(Searcher& S, const AlignInfo& ai, const Word& Wpc, int h) {
  S.origin(ai.Dpp);
  int nl = pc(lettersOf(ai.Dpp));
  S.PA[nl] = NONE;
  for (int s = 0; s < 24; s++) S.tard[s] = (S.PA[s] != NONE) && ((S.PA[s] & ai.R) == ai.R);
  S.align = true; S.h = h; S.mode = 0; S.dest(Wpc, 0);
}
// Comprobación literal de (a) y (b) para una E0 dada.
static bool alignLiteral(const AlignInfo& ai, const Disp& E0, int h) {
  vector<Mask> py = prefixesOf(ai.Dpp), pv = prefixesOf(E0);
  Mask tot = lettersOf(ai.Dpp);
  for (Mask Y : py) {
    if (Y == tot) continue;
    bool tard = ((Y & ai.R) == ai.R), ok = false;
    for (Mask V : pv) {
      if (!tri(Y, V)) continue;
      if (tard && pc(V) != pc(Y) && !(V && hb(V) <= h)) continue;
      ok = true; break;
    }
    if (!ok) return false;
  }
  return true;
}
static vector<Mask> qOptions(const Disp& E0, const AlignInfo& ai, int h) {
  vector<Mask> r;
  if (ai.Rtotal) { r.push_back(lettersOf(E0)); return r; }
  for (Mask V : prefixesOf(E0)) {
    if (!tri(ai.R, V)) continue;
    if (pc(V) == pc(ai.R) || (V && hb(V) <= h)) r.push_back(V);
  }
  return r;
}
static Searcher SL;  // alineación
static long long ALIGN_E_CHECKED = 0, ALIGN_E_VIOL = 0;
// ¿Hay E0 con (a) y (b)? Si la hay, arma E con la primera Q y comprueba M -> E.
static bool alignedChain(const Disp& M, int h, const Word& Wpc, int z, bool checkE) {
  AlignInfo ai = alignInfo(M, h);
  setupAlign(SL, ai, Wpc, h);
  Disp E0;
  if (!SL.first(E0)) return false;
  if (checkE) {
    vector<Mask> qs = qOptions(E0, ai, h);
    if (qs.empty()) fallo("alignedChain: sin Q");
    Disp E = insertAfter(E0, qs[0], z);
    ALIGN_E_CHECKED++;
    if (!transLit(M, E, z)) ALIGN_E_VIOL++;
  }
  return true;
}

// ---------- Hecho 8 del puente: la construcción ----------
static Disp hecho8(const Disp& B, Mask pairMask, int g) {
  vector<int> L;
  for (Mask b : B) { if (pc(b) == 1) L.push_back(lb(b)); else { L.push_back(lb(b)); L.push_back(hb(b)); } }
  Disp A;
  if (pairMask == 0) { for (int x : L) A.push_back(bit(x)); A.push_back(bit(g)); return A; }
  if (pairMask & bit(g)) {
    int x = lb(pairMask & ~bit(g));
    for (int y : L) { if (y == x) A.push_back(pairMask); else A.push_back(bit(y)); }
    return A;
  }
  int u = lb(pairMask), v = hb(pairMask);
  int pu = -1, pv = -1;
  for (size_t i = 0; i < B.size(); i++) { if (B[i] & bit(u)) pu = i; if (B[i] & bit(v)) pv = i; }
  if (pu == pv) fallo("hecho8: pareja en un bloque");
  int x = (pu < pv) ? u : v, y = (pu < pv) ? v : u;
  if (y < g) {
    for (int w : L) { if (w == x) A.push_back(pairMask); else if (w == y) continue; else A.push_back(bit(w)); }
    A.push_back(bit(g));
  } else {
    for (int w : L) { if (w == x) A.push_back(bit(g)); else if (w == y) A.push_back(pairMask); else A.push_back(bit(w)); }
  }
  return A;
}

static inline bool inter(const uint64_t* a, const uint64_t* b, int w) {
  for (int i = 0; i < w; i++) if (a[i] & b[i]) return true;
  return false;
}
static inline void setb(vector<uint64_t>& v, size_t base, int r) { v[base + (r >> 6)] |= 1ull << (r & 63); }
static inline bool getb(const uint64_t* v, int r) { return (v[r >> 6] >> (r & 63)) & 1; }

// =====================================================================
// Recorrido principal: partes A, D, E, F, G, el Corolario AL y el caso h = n.
// =====================================================================
struct Cnt { long long inst = 0, noChain = 0, noAL = 0, sub = 0, noALsub = 0, allD = 0, noChainAll = 0, failFirst = 0, failLast = 0; };

static void mainLoop(int c, int muStep, int minMu, bool extras) {
  double t0 = cpu();
  int n = c - 2, z = c - 1;
  vector<vector<Mask>> dL, muL;
  genMatchings(n, dL); genMatchings(n + 1, muL);
  vector<pair<int, int>> nuL;
  for (int b = 1; b <= n; b++) for (int a = 0; a < b; a++) nuL.push_back({a, b});
  int NN = nuL.size(), NMU = muL.size();
  vector<Word> WM(NN); vector<vector<Disp>> MS(NN);
  for (int i = 0; i < NN; i++) { WM[i] = mkWord(n + 1, {bit(nuL[i].first) | bit(nuL[i].second)}); MS[i] = allDisps(WM[i]); }
  int nM = MS[0].size(), W64 = (nM + 63) / 64;
  vector<Word> WC(NMU), WPC(NMU); vector<Mask> muCov(NMU);
  for (int j = 0; j < NMU; j++) { muCov[j] = coverOf(muL[j]); WC[j] = mkWord(n + 2, muL[j]); WPC[j] = mkWord(n + 1, muL[j]); }
  // Palabras sin una letra suelta.
  vector<vector<Word>> WPCm(NMU, vector<Word>(n)), WCm(NMU, vector<Word>(n)), WMm(NN, vector<Word>(n));
  vector<vector<char>> haveWPCm(NMU, vector<char>(n, 0)), haveWMm(NN, vector<char>(n, 0));
  auto getWPCm = [&](int mi, int x) -> const Word& {
    if (!haveWPCm[mi][x]) { WPCm[mi][x] = wordMinus(WPC[mi], x); WCm[mi][x] = wordMinus(WC[mi], x); haveWPCm[mi][x] = 1; }
    return WPCm[mi][x];
  };
  auto getWMm = [&](int ni, int x) -> const Word& {
    if (!haveWMm[ni][x]) { WMm[ni][x] = wordMinus(WM[ni], x); haveWMm[ni][x] = 1; }
    return WMm[ni][x];
  };
  struct NM { bool done = false; vector<uint64_t> al, alive, first, last; };
  vector<NM> cache((size_t)NN * NMU);
  Searcher SN;
  auto getNM = [&](int ni, int mi) -> NM& {
    NM& e = cache[(size_t)ni * NMU + mi];
    if (e.done) return e;
    e.al.assign(W64, 0); e.alive.assign(W64, 0);
    if (extras) { e.first.assign(W64, 0); e.last.assign(W64, 0); }
    for (int r = 0; r < nM; r++) {
      const Disp& M = MS[ni][r];
      SN.plain(); SN.origin(M); SN.dest(WC[mi], z);
      if (SN.exists()) {
        setb(e.alive, 0, r);
        if (extras) {
          SN.mode = 1; SN.zfm = bit(z); if (SN.exists()) setb(e.first, 0, r);
          SN.mode = 2; if (SN.exists()) setb(e.last, 0, r);
          SN.mode = 0;
        }
      }
      Disp Mn = removeLetter(M, n);
      SN.plain(); SN.origin(Mn); SN.dest(WPC[mi], n);
      if (SN.exists()) setb(e.al, 0, r);
    }
    e.done = true; return e;
  };

  Cnt C[6];
  map<string, long long> alByNu; long long alOut = 0;
  long long cobTot = 0, cobAB = 0, cobN = 0, cobOtherH = 0, cobInvNAB = 0, cobInvOther = 0, cobNone = 0, cobExamples = 0;
  long long minHD[MAXL] = {0}, minHInv[MAXL] = {0};
  long long e00 = ALIGN_E_CHECKED, v00 = ALIGN_E_VIOL;
  // parte D
  long long dCases = 0, dFailT = 0, dFailE = 0, dCasesA = 0, dFailA = 0, dCasesB = 0, dFailB = 0;
  long long clsInst[4] = {0, 0, 0, 0}, clsT[4] = {0, 0, 0, 0}, clsE[4] = {0, 0, 0, 0}, clsTE[4] = {0, 0, 0, 0};
  long long cls3q = 0, cls3p = 0, cls3pq = 0, subInstD = 0;
  // parte E
  long long vCases = 0, vPairs = 0, vFail = 0, vNoHypAdj = 0, vNoHypAdjNoChain = 0;
  long long gPairs = 0, gLost = 0, gNoChain = 0, gFail = 0, gSubPairs = 0, gSubNoAL = 0, gSubFail = 0;
  // parte F
  long long f1 = 0, f1n = 0, f2 = 0, f2n = 0, f3 = 0, f3n = 0;
  unordered_map<uint64_t, vector<int8_t>> gAliveCache, gALCache;
  Searcher SE, SE2, SG;

  for (size_t di = 0; di < dL.size(); di++) {
    const vector<Mask>& dpm = dL[di];
    Mask dcov = coverOf(dpm);
    Word WD = mkWord(n, dpm);
    vector<Disp> Ds = allDisps(WD);
    int nD = Ds.size();
    vector<int> revIdx(nD);
    for (int i = 0; i < nD; i++) revIdx[i] = rankDisp(reversed(Ds[i]), WD);
    vector<char> cdm(NMU, 0); vector<vector<char>> hyp(NMU);
    for (int mi = 0; mi < NMU; mi++) {
      int k = muL[mi].size();
      if (k < minMu || (mi % muStep)) continue;
      bool ok = true;
      for (Mask pm : muL[mi]) {
        int u = lb(pm), v = hb(pm);
        if (v == n) { if (dcov & bit(u)) ok = false; }
        else if (hasMask(dpm, pm)) ok = false;
      }
      if (!ok) continue;
      cdm[mi] = 1; hyp[mi].assign(nD, 0);
      for (int D = 0; D < nD; D++) hyp[mi][D] = hasCont(Ds[D], WPC[mi], n);
      if (extras) {  // parte F
        for (int D = 0; D < nD; D++) {
          if (!hyp[mi][D]) continue;
          for (int x = 0; x <= n - 1; x++) {
            if ((dcov & bit(x)) || (muCov[mi] & bit(x))) continue;
            bool other = false;
            for (int y = x + 1; y <= n - 1; y++) if (!(dcov & bit(y)) && !(muCov[mi] & bit(y))) other = true;
            bool cont = hasCont(removeLetter(Ds[D], x), getWPCm(mi, x), n);
            if (x <= n - 2) { f1++; if (!cont) f1n++; } else { f2++; if (!cont) f2n++; }
            if (other) { f3++; if (!cont) f3n++; }
          }
        }
      }
    }
    for (int ni = 0; ni < NN; ni++) {
      int a = nuL[ni].first, b = nuL[ni].second; Mask nuM = bit(a) | bit(b);
      bool ok = (b == n) ? !(dcov & bit(a)) : !hasMask(dpm, nuM);
      if (!ok) continue;
      vector<uint64_t> adj((size_t)nD * W64, 0);
      for (int D = 0; D < nD; D++) {
        SE.plain(); SE.origin(Ds[D]); SE.dest(WM[ni], n);
        size_t base = (size_t)D * W64;
        auto cb = [&](const vector<Mask>& p) { setb(adj, base, rankDisp(p, WM[ni])); return false; };
        SE.enumerate(cb);
      }
      bool subc = !(a == n - 1 || b == n - 1);
      for (int mi = 0; mi < NMU; mi++) {
        if (!cdm[mi] || hasMask(muL[mi], nuM)) continue;
        NM& e = getNM(ni, mi);
        int k = muL[mi].size();
        for (int D = 0; D < nD; D++) {
          const uint64_t* row = &adj[(size_t)D * W64];
          bool chain = inter(row, e.alive.data(), W64);
          C[k].allD++; if (!chain) C[k].noChainAll++;
          if (!hyp[mi][D]) continue;
          C[k].inst++;
          if (!chain) {
            C[k].noChain++;
            printf("  FALLA LG1: c=%d d=%s nu={%d,%d} mu=%s D=%s\n", c, pairsStr(dpm).c_str(), a, b, pairsStr(muL[mi]).c_str(), dispStr(Ds[D]).c_str());
          }
          bool AL = inter(row, e.al.data(), W64);
          if (subc) { C[k].sub++; if (!AL) C[k].noALsub++; }
          if (!AL) {
            C[k].noAL++;
            char key[32]; snprintf(key, 32, "{%d,%d}", a, b); alByNu[key]++;
            if (subc) alOut++;
            // cobertura: cadena alineada con h en {a,b}, luego {n,a,b}, luego cualquier h, luego D invertida.
            cobTot++;
            bool fAB = false, fN = false, fAny = false, fInvNAB = false, fInvAny = false;
            for (int r = 0; r < nM && !fAB; r++) if (getb(row, r)) {
              if (alignedChain(MS[ni][r], a, WPC[mi], z, true) || alignedChain(MS[ni][r], b, WPC[mi], z, true)) fAB = true;
            }
            if (!fAB) for (int r = 0; r < nM && !fN; r++) if (getb(row, r)) if (alignedChain(MS[ni][r], n, WPC[mi], z, true)) fN = true;
            if (!fAB && !fN) {
              // menor h que sirve con alguna M (h por fuera, M por dentro)
              for (int h = 0; h <= n && !fAny; h++) for (int r = 0; r < nM && !fAny; r++) if (getb(row, r)) if (alignedChain(MS[ni][r], h, WPC[mi], z, true)) { fAny = true; minHD[h]++; }
            }
            if (!fAB && !fN && !fAny) {
              const uint64_t* rr = &adj[(size_t)revIdx[D] * W64];
              for (int r = 0; r < nM && !fInvNAB; r++) if (getb(rr, r)) {
                if (alignedChain(MS[ni][r], a, WPC[mi], z, true) || alignedChain(MS[ni][r], b, WPC[mi], z, true) || alignedChain(MS[ni][r], n, WPC[mi], z, true)) fInvNAB = true;
              }
              if (!fInvNAB) for (int h = 0; h <= n && !fInvAny; h++) for (int r = 0; r < nM && !fInvAny; r++) if (getb(rr, r)) if (alignedChain(MS[ni][r], h, WPC[mi], z, true)) { fInvAny = true; minHInv[h]++; }
              if (cobExamples < 2) { cobExamples++; printf("  ejemplo de cobertura sin {n,a,b} ni otra h: d=%s nu={%d,%d} mu=%s D=%s; invertida con {n,a,b} %d, con otra h %d\n", pairsStr(dpm).c_str(), a, b, pairsStr(muL[mi]).c_str(), dispStr(Ds[D]).c_str(), (int)fInvNAB, (int)fInvAny); }
            }
            if (fAB) cobAB++;
            else if (fN) cobN++;
            else if (fAny) cobOtherH++;
            else if (fInvNAB) cobInvNAB++;
            else if (fInvAny) cobInvOther++;
            else cobNone++;
          }
          if (extras) {
            if (!inter(row, e.first.data(), W64)) C[k].failFirst++;
            if (!inter(row, e.last.data(), W64)) C[k].failLast++;
          }
          if (extras && k >= 2) {  // parte E: genéricas
            for (int x = 0; x <= n - 1; x++) {
              if ((dcov & bit(x)) || (nuM & bit(x)) || (muCov[mi] & bit(x))) continue;
              gPairs++;
              Disp Dx = removeLetter(Ds[D], x);
              const Word& Wpx = getWPCm(mi, x);
              const Word& Wcx = WCm[mi][x];
              const Word& Wmx = getWMm(ni, x);
              if (!hasCont(Dx, Wpx, n)) { gLost++; continue; }
              Mask Q0 = 0;
              for (Mask bl : Ds[D]) { if (bl & bit(x)) break; Q0 |= bl; }
              uint64_t ckey = (((uint64_t)ni * NMU + mi) << 4) | x;
              vector<int8_t>& ac = gAliveCache[ckey];
              if (ac.empty()) ac.assign(FACT[Wmx.blocks.size()], -1);
              Disp Mt; bool found = false;
              SE2.plain(); SE2.origin(Dx); SE2.dest(Wmx, n);
              auto cb = [&](const vector<Mask>& p) {
                int r = rankDisp(p, Wmx);
                if (ac[r] < 0) { SG.plain(); SG.origin(p); SG.dest(Wcx, z); ac[r] = SG.exists() ? 1 : 0; }
                if (ac[r] == 1) { Mt = p; found = true; return true; }
                return false;
              };
              SE2.enumerate(cb);
              if (!found) { gNoChain++; }
              else {
                Disp Et; SG.plain(); SG.origin(Mt); SG.dest(Wcx, z); if (!SG.first(Et)) fallo("genericas: sin E");
                Mask Q1 = firstServer(Q0, Mt, n), Q2 = firstServer(Q1, Et, z);
                Disp M = insertAfter(Mt, Q1, x), E = insertAfter(Et, Q2, x);
                if (!(isDispOf(M, WM[ni]) && isDispOf(E, WC[mi]) && transLit(Ds[D], M, n) && transLit(M, E, z))) gFail++;
              }
              if (subc && x <= n - 2) {
                gSubPairs++;
                vector<int8_t>& lc = gALCache[ckey];
                if (lc.empty()) lc.assign(FACT[Wmx.blocks.size()], -1);
                Disp Ma; bool fa = false;
                SE2.plain(); SE2.origin(Dx); SE2.dest(Wmx, n);
                auto cb2 = [&](const vector<Mask>& p) {
                  int r = rankDisp(p, Wmx);
                  if (lc[r] < 0) { SG.plain(); SG.origin(removeLetter(p, n)); SG.dest(Wpx, n); lc[r] = SG.exists() ? 1 : 0; }
                  if (lc[r] == 1) { Ma = p; fa = true; return true; }
                  return false;
                };
                SE2.enumerate(cb2);
                if (!fa) gSubNoAL++;
                else {
                  Disp Mna = removeLetter(Ma, n), E2;
                  SG.plain(); SG.origin(Mna); SG.dest(Wpx, n); if (!SG.first(E2)) fallo("genericas: sin E''");
                  Mask Q1 = firstServer(Q0, Ma, n);
                  Disp M = insertAfter(Ma, Q1, x);
                  Mask Q3 = firstServer(Q1 & ~bit(n), E2, n);
                  Disp E3 = insertAfter(E2, Q3, x);
                  if (!(isDispOf(M, WM[ni]) && isDispOf(E3, WPC[mi]) && transLit(Ds[D], M, n) && transLit(removeLetter(M, n), E3, n))) gSubFail++;
                }
              }
            }
          }
        }
        // partes D y E (vecinas): W_{c-2} sin parejas y b < n.
        if (extras && dpm.empty() && b < n) {
          for (int D = 0; D < nD; D++) {
            const Disp& DD = Ds[D];
            int pa = -1, pbp = -1;
            for (int i = 0; i < nD && i < (int)DD.size(); i++) { if (DD[i] == bit(a)) pa = i; if (DD[i] == bit(b)) pbp = i; }
            int ip = min(pa, pbp), jq = max(pa, pbp);
            int p = lb(DD[ip]), q = lb(DD[jq]);
            Mask pq = bit(p) | bit(q);
            Disp Dl, Dr;
            for (Mask bl : DD) { if (bl == bit(p)) Dl.push_back(pq); else if (bl == bit(q)) continue; else Dl.push_back(bl); }
            for (Mask bl : DD) { if (bl == bit(p)) continue; else if (bl == bit(q)) Dr.push_back(pq); else Dr.push_back(bl); }
            Disp Mt = Dl; Mt.push_back(bit(n));
            Disp Me; Me.push_back(bit(n)); for (Mask bl : Dr) Me.push_back(bl);
            dCases++;
            if (!transLit(DD, Mt, n)) dFailT++;
            if (!transLit(DD, Me, n)) dFailE++;
            bool qL = !(muCov[mi] & bit(q)), pL = !(muCov[mi] & bit(p));
            int qcont = -1, pcont = -1;
            if (qL) {
              Disp Dq = removeLetter(DD, q), Et;
              const Word& Wq = getWPCm(mi, q);
              if (firstCont(Dq, Wq, n, Et)) {
                qcont = 1; dCasesA++;
                Mask Si = 0; for (int i = 0; i <= ip; i++) Si |= DD[i];
                Mask Qp = firstServer(Si, Et, n);
                Disp E2 = insertAfter(Et, Qp, q);
                if (!(isDispOf(E2, WPC[mi]) && transLit(Dl, E2, n))) dFailA++;
              } else qcont = 0;
            }
            if (pL) {
              Disp Dp = removeLetter(DD, p), Et;
              const Word& Wp = getWPCm(mi, p);
              if (firstCont(Dp, Wp, n, Et)) {
                pcont = 1; dCasesB++;
                Mask S = 0; for (int i = 0; i < jq; i++) S |= DD[i]; S &= ~bit(p);
                Mask Qp = firstServer(S, Et, n);
                Disp E2 = insertAfter(Et, Qp, p);
                if (!(isDispOf(E2, WPC[mi]) && transLit(Dr, E2, n))) dFailB++;
              } else pcont = 0;
            }
            if (b <= n - 2 && hyp[mi][D]) {
              subInstD++;
              int cls = (pL ? 1 : 0) + (qL ? 2 : 0);
              bool fT = !hasCont(Dl, WPC[mi], n), fE = !hasCont(Dr, WPC[mi], n);
              clsInst[cls]++; if (fT) clsT[cls]++; if (fE) clsE[cls]++; if (fT && fE) clsTE[cls]++;
              if (cls == 3) {
                if (qcont == 0) cls3q++;
                if (pcont == 0) cls3p++;
                if (qcont == 0 && pcont == 0) cls3pq++;
              }
            }
            // parte E: vecinas
            if (jq - ip == 1) {
              const uint64_t* row = &adj[(size_t)D * W64];
              if (!hyp[mi][D]) {
                vNoHypAdj++;
                if (!inter(row, e.alive.data(), W64)) vNoHypAdjNoChain++;
                continue;
              }
              vCases++;
              Disp Mv;
              for (Mask bl : DD) { if (bl == bit(p)) Mv.push_back(pq); else if (bl == bit(q)) continue; else Mv.push_back(bl); }
              Mv.push_back(bit(n));
              bool okDM = transLit(DD, Mv, n);
              SE2.plain(); SE2.origin(DD); SE2.dest(WPC[mi], n);
              auto cb = [&](const vector<Mask>& Ep) {
                vPairs++;
                Disp E = Ep; E.push_back(bit(z));
                if (!okDM || !transLit(Mv, E, z)) vFail++;
                return false;
              };
              SE2.enumerate(cb);
            }
          }
        }
      }
    }
  }

  long long cobE = ALIGN_E_CHECKED - e00, cobV = ALIGN_E_VIOL - v00;
  // Corolario AL y caso h = n: toda M de cada par compatible (nu, mu).
  // Con c = 9 se hace solo el Corolario AL, como en la nota.
  long long totM = 0, alM = 0, corViol = 0, hnDiff = 0;
  long long e0 = ALIGN_E_CHECKED, v0 = ALIGN_E_VIOL;
  if (extras || muStep == 1) {
    for (int ni = 0; ni < NN; ni++) {
      Mask nuM = bit(nuL[ni].first) | bit(nuL[ni].second);
      for (int mi = 0; mi < NMU; mi++) {
        if (hasMask(muL[mi], nuM)) continue;
        if ((int)muL[mi].size() < minMu || (mi % muStep)) continue;
        NM& e = getNM(ni, mi);
        for (int r = 0; r < nM; r++) {
          totM++;
          bool al = getb(e.al.data(), r), alive = getb(e.alive.data(), r);
          if (al) { alM++; if (!alive) corViol++; }
          if (extras) {
            bool ex = alignedChain(MS[ni][r], n, WPC[mi], z, true);
            if (ex != al) hnDiff++;
          }
        }
      }
    }
  }
  long long hnE = ALIGN_E_CHECKED - e0, hnV = ALIGN_E_VIOL - v0;

  printf("== c=%d (n=%d, z=%d)%s ==\n", c, n, z, (muStep > 1 ? "  MUESTRA" : ""));
  if (muStep > 1) printf("muestra: una cima mu de cada %d, con %d parejas o mas\n", muStep, minMu);
  printf("Parte A. k=parejas de mu | instancias(con hipotesis) | sin cadena | sin M de AL | subcaso | sin M de AL' || todas las D | sin cadena entre todas\n");
  for (int k = 0; k < 6; k++) if (C[k].allD) printf("  k=%d | %lld | %lld | %lld | %lld | %lld || %lld | %lld\n", k, C[k].inst, C[k].noChain, C[k].noAL, C[k].sub, C[k].noALsub, C[k].allD, C[k].noChainAll);
  printf("  fallas de AL por nu:"); for (auto& kv : alByNu) printf(" %s:%lld", kv.first.c_str(), kv.second); printf("\n");
  printf("  fallas de AL con n-1 fuera de nu: %lld\n", alOut);
  printf("  cobertura: fallas de AL %lld; cadena alineada con h en {a,b}: %lld; si no, con h=n: %lld; si no, con otra h: %lld; si no, D invertida con h en {n,a,b}: %lld; si no, D invertida con otra h: %lld; ninguna: %lld\n",
         cobTot, cobAB, cobN, cobOtherH, cobInvNAB, cobInvOther, cobNone);
  printf("  menor h que sirve, con otra h:"); for (int h = 0; h < MAXL; h++) if (minHD[h]) printf(" h=%d:%lld", h, minHD[h]);
  printf("; con D invertida y otra h:"); for (int h = 0; h < MAXL; h++) if (minHInv[h]) printf(" h=%d:%lld", h, minHInv[h]);
  printf("\n  E de la cobertura comprobadas %lld; violaciones %lld\n", cobE, cobV);
  if (extras || muStep == 1) printf("Corolario AL: M de pares compatibles %lld; con M-n continuando %lld; de esas sin continuacion en W_c: %lld\n", totM, alM, corViol);
  if (extras) {
    printf("Caso h=n: diferencias entre '(a)+(b) con h=n' y 'M-n continua': %lld; E del lema comprobadas %lld; violaciones %lld\n", hnDiff, hnE, hnV);
    printf("Parte G. k | sin cadena con z primera | sin cadena con z ultima\n");
    for (int k = 0; k < 6; k++) if (C[k].inst) printf("  k=%d | %lld | %lld\n", k, C[k].failFirst, C[k].failLast);
    printf("Parte D (W_{c-2} sin parejas, b<n, sin hipotesis): casos %lld; D->M falla: tirar %lld, empujar %lld\n", dCases, dFailT, dFailE);
    printf("  casos de (a) %lld, E'' falla %lld; casos de (b) %lld, E'' falla %lld\n", dCasesA, dFailA, dCasesB, dFailB);
    printf("  subcaso con b<=n-2 y la hipotesis: %lld instancias\n", subInstD);
    const char* nom[4] = {"0: p y q con pareja", "1: p suelta, q con pareja", "2: q suelta, p con pareja", "3: p y q sueltas"};
    for (int k = 0; k < 4; k++) printf("  clase %s | %lld | falla tirar %lld | falla empujar %lld | fallan las dos %lld\n", nom[k], clsInst[k], clsT[k], clsE[k], clsTE[k]);
    printf("  clase 3: D-q sin continuacion %lld; D-p sin continuacion %lld; las dos %lld\n", cls3q, cls3p, cls3pq);
    printf("Parte E vecinas: casos %lld; pares (D,E') %lld; fallas %lld; vecinas sin hipotesis %lld, de esas sin cadena %lld\n", vCases, vPairs, vFail, vNoHypAdj, vNoHypAdjNoChain);
    printf("Parte E genericas (2 parejas o mas en mu): pares (D,x) %lld; hipotesis perdida %lld; D-x sin cadena %lld; insercion falla %lld\n", gPairs, gLost, gNoChain, gFail);
    printf("  subcaso con x<=n-2 y la hipotesis: pares %lld; sin M de AL' %lld; subida falla %lld\n", gSubPairs, gSubNoAL, gSubFail);
    printf("Parte F. x<=n-2: casos %lld, sin continuacion %lld | x=n-1: casos %lld, sin continuacion %lld | con otra suelta y>x: casos %lld, sin continuacion %lld\n", f1, f1n, f2, f2n, f3, f3n);
  }
  printf("  procesador c=%d: %.2f s\n\n", c, cpu() - t0);
  fflush(stdout);
}

// =====================================================================
// Parte B: el Lema de alineación en recorrido completo.
// =====================================================================
static void partB(int c) {
  double t0 = cpu();
  int n = c - 2, z = c - 1;
  vector<vector<Mask>> muL; genMatchings(n + 1, muL);
  long long pairsMh = 0, withE0 = 0, nE0 = 0, nE = 0, viol = 0, noQ = 0;
  Searcher S;
  for (int b = 1; b <= n; b++) for (int a = 0; a < b; a++) {
    Mask nuM = bit(a) | bit(b);
    Word WM = mkWord(n + 1, {nuM});
    vector<Disp> Ms = allDisps(WM);
    for (size_t mi = 0; mi < muL.size(); mi++) {
      if (hasMask(muL[mi], nuM)) continue;
      Word WPC = mkWord(n + 1, muL[mi]);
      for (const Disp& M : Ms) for (int h = 0; h <= n; h++) {
        pairsMh++;
        AlignInfo ai = alignInfo(M, h);
        setupAlign(S, ai, WPC, h);
        long long here = 0;
        auto cb = [&](const vector<Mask>& E0) {
          here++;
          vector<Mask> qs = qOptions(E0, ai, h);
          if (qs.empty()) noQ++;
          for (Mask Q : qs) { Disp E = insertAfter(E0, Q, z); nE++; if (!transLit(M, E, z)) viol++; }
          return false;
        };
        S.enumerate(cb);
        nE0 += here; if (here) withE0++;
      }
    }
  }
  printf("Parte B c=%d: pares (M,h) %lld; con alguna E0 %lld; E0 con (a) y (b) %lld; E comprobadas %lld; violaciones %lld; E0 sin Q %lld; procesador %.2f s\n", c, pairsMh, withE0, nE0, nE, viol, noQ, cpu() - t0);
  fflush(stdout);
}

// =====================================================================
// Parte C: la construcción de la Proposición 3.
// =====================================================================
static void partC(int c) {
  double t0 = cpu();
  int n = c - 2;
  vector<vector<Mask>> dL, muL; genMatchings(n, dL); genMatchings(n + 1, muL);
  long long cnt = 0, failM = 0, failE = 0;
  for (auto& dpm : dL) {
    Mask dcov = coverOf(dpm);
    Word WD = mkWord(n, dpm); vector<Disp> Ds = allDisps(WD);
    for (int b = 1; b <= n; b++) for (int a = 0; a < b; a++) {
      Mask nuM = bit(a) | bit(b);
      if (b == n ? (dcov & bit(a)) != 0 : hasMask(dpm, nuM)) continue;
      Word WM = mkWord(n + 1, {nuM});
      for (auto& mu : muL) {
        if (mu.size() > 1 || hasMask(mu, nuM)) continue;
        bool ok = true;
        for (Mask pm : mu) { int u = lb(pm), v = hb(pm); if (v == n) { if (dcov & bit(u)) ok = false; } else if (hasMask(dpm, pm)) ok = false; }
        if (!ok) continue;
        Word WPC = mkWord(n + 1, mu);
        for (const Disp& D : Ds) {
          cnt++;
          Disp M = hecho8(D, nuM, n);
          if (!(isDispOf(M, WM) && transLit(D, M, n))) { failM++; continue; }
          Disp B = removeLetter(M, n);
          Disp E2 = hecho8(B, mu.empty() ? 0 : mu[0], n);
          if (!(isDispOf(E2, WPC) && transLit(B, E2, n))) failE++;
        }
      }
    }
  }
  printf("Parte C c=%d: disposiciones D %lld; D->M falla %lld; M-n->E'' falla %lld; procesador %.2f s\n", c, cnt, failM, failE, cpu() - t0);
  fflush(stdout);
}

// =====================================================================
// Autopruebas: búsquedas contra recorridos literales.
// =====================================================================
static void selftests() {
  double t0 = cpu();
  // 1. Gale: umbrales contra letra a letra y contra la forma por letras más pesadas.
  long long bad = 0, tot = 0;
  for (Mask X = 0; X < 256; X++) for (Mask Y = 0; Y < 256; Y++) {
    tot++;
    vector<int> xs, ys; for (int i = 0; i < 8; i++) { if (X & bit(i)) xs.push_back(i); if (Y & bit(i)) ys.push_back(i); }
    bool f;
    if (xs.size() > ys.size()) f = false;
    else { f = true; for (size_t j = 1; j <= xs.size(); j++) if (xs[xs.size() - j] > ys[ys.size() - j]) f = false; }
    if (f != leq(X, Y)) bad++;
  }
  printf("Autoprueba Gale: %lld pares, discrepancias %lld\n", tot, bad);
  // 2. Hecho de la regla (ii): con g la más pesada, servir equivale a ⊳.
  bad = 0; tot = 0;
  for (Mask P = 0; P < 128; P++) for (Mask V = 0; V < 256; V++) { tot++; if (serves(P, V, 7) != tri(P, V)) bad++; }
  printf("Autoprueba Hecho de la regla (ii), letras 0..6 y g=7: %lld pares, discrepancias %lld\n", tot, bad);
  // 3. Hecho de la vuelta.
  bad = 0; tot = 0;
  for (Mask Y = 0; Y < 256; Y++) for (Mask V = 0; V < 256; V++) for (int h = 0; h < 8; h++) {
    if (Y & bit(h)) continue;
    if (!tri(Y, V)) continue;
    if (pc(V) == pc(Y) + 1 && hb(V) > h) continue;
    tot++; if (!tri(V, Y | bit(h))) bad++;
  }
  printf("Autoprueba Hecho de la vuelta, letras 0..7: %lld casos, fallas %lld\n", tot, bad);
  // 4. Búsquedas contra recorridos literales, c = 4..6.
  for (int c = 4; c <= 6; c++) {
    int n = c - 2, z = c - 1;
    vector<vector<Mask>> dL, muL; genMatchings(n, dL); genMatchings(n + 1, muL);
    long long hypCases = 0, hypBad = 0, cntBad = 0, adjCases = 0, adjBad = 0;
    for (auto& dpm : dL) {
      Word WD = mkWord(n, dpm); vector<Disp> Ds = allDisps(WD);
      for (auto& mu : muL) {
        Word WPC = mkWord(n + 1, mu); vector<Disp> Es = allDisps(WPC);
        for (const Disp& D : Ds) {
          long long lit = 0; for (const Disp& E : Es) if (transLit(D, E, n)) lit++;
          hypCases++;
          if ((lit > 0) != hasCont(D, WPC, n)) hypBad++;
          if ((uint64_t)lit != countCont(D, WPC, n)) cntBad++;
        }
      }
      for (int b = 1; b <= n; b++) for (int a = 0; a < b; a++) {
        Word WM = mkWord(n + 1, {bit(a) | bit(b)}); vector<Disp> Ms = allDisps(WM);
        for (const Disp& D : Ds) {
          vector<int> lit, srch;
          for (size_t r = 0; r < Ms.size(); r++) if (transLit(D, Ms[r], n)) lit.push_back(r);
          SH.plain(); SH.origin(D); SH.dest(WM, n);
          auto cb = [&](const vector<Mask>& p) { srch.push_back(rankDisp(p, WM)); return false; };
          SH.enumerate(cb);
          sort(srch.begin(), srch.end());
          adjCases++; if (lit != srch) adjBad++;
        }
      }
    }
    long long mCases = 0, mBad = 0, alCases = 0, alBad = 0, lugBad = 0, lugCases = 0;
    Searcher S;
    for (int b = 1; b <= n; b++) for (int a = 0; a < b; a++) {
      Word WM = mkWord(n + 1, {bit(a) | bit(b)}); vector<Disp> Ms = allDisps(WM);
      for (auto& mu : muL) {
        Word WC = mkWord(n + 2, mu), WPC = mkWord(n + 1, mu);
        vector<Disp> Es = allDisps(WC), E0s = allDisps(WPC);
        for (const Disp& M : Ms) {
          bool la = false, lf = false, ll = false;
          for (const Disp& E : Es) if (transLit(M, E, z)) { la = true; if (E[0] == bit(z)) lf = true; if (E.back() == bit(z)) ll = true; }
          S.plain(); S.origin(M); S.dest(WC, z);
          bool sa = S.exists(); S.mode = 1; S.zfm = bit(z); bool sf = S.exists(); S.mode = 2; bool sl = S.exists();
          mCases++; if (la != sa || lf != sf || ll != sl) mBad++;
          for (int h = 0; h <= n; h++) {
            AlignInfo ai = alignInfo(M, h);
            vector<int> lit, srch;
            for (size_t r = 0; r < E0s.size(); r++) if (alignLiteral(ai, E0s[r], h)) lit.push_back(r);
            setupAlign(S, ai, WPC, h);
            auto cb = [&](const vector<Mask>& p) { srch.push_back(rankDisp(p, WPC)); return false; };
            S.enumerate(cb);
            sort(srch.begin(), srch.end());
            alCases++; if (lit != srch) alBad++;
          }
          // Lema del lugar de z: M -> E igual a la condición temprana/tardía.
          if (c <= 5) for (const Disp& E0 : E0s) for (Mask Q : prefixesOf(E0)) {
            Disp E = insertAfter(E0, Q, z);
            bool t = transLit(M, E, z), cond = true;
            vector<Mask> pv = prefixesOf(E0);
            for (Mask X : prefixesOf(M)) {
              bool okx = false;
              for (Mask V : pv) {
                if ((V & Q) == V && tri(X, V)) okx = true;
                if ((V & Q) == Q && tri(V, X)) okx = true;
              }
              if (!okx) { cond = false; break; }
            }
            lugCases++; if (t != cond) lugBad++;
          }
        }
      }
    }
    printf("Autoprueba c=%d: hipotesis %lld casos, discrepancias %lld, cuentas distintas %lld; D->M %lld casos, discrepancias %lld; M en W_c (normal, z primera, z ultima) %lld casos, discrepancias %lld; (a)+(b) %lld casos, discrepancias %lld; Lema del lugar de z %lld casos, discrepancias %lld\n",
           c, hypCases, hypBad, cntBad, adjCases, adjBad, mCases, mBad, alCases, alBad, lugCases, lugBad);
  }
  printf("  procesador de las autopruebas: %.2f s\n\n", cpu() - t0);
  fflush(stdout);
}

// =====================================================================
// Ejemplos de la nota.
// =====================================================================
static int nCont(const Disp& A, const Word& W, int g) { return (int)countCont(A, W, g); }
static vector<Disp> contList(const Disp& A, const Word& W, int g) {
  vector<Disp> r; Searcher S; S.plain(); S.origin(A); S.dest(W, g);
  auto cb = [&](const vector<Mask>& p) { r.push_back(p); return false; }; S.enumerate(cb);
  return r;
}
static void examples() {
  double t0 = cpu();
  printf("== Ejemplos ==\n");
  {  // §4.2
    int c = 7, n = 5, z = 6;
    Word WM = mkWord(n + 1, parsePairs("34")), WPC = mkWord(n + 1, parsePairs("03 14 25")), WC = mkWord(n + 2, parsePairs("03 14 25"));
    Disp D = parseDisp("3 0 1 2 4");
    vector<Disp> Ms = contList(D, WM, n);
    int nal = 0; for (auto& M : Ms) if (hasCont(removeLetter(M, n), WPC, n)) nal++;
    Disp M = parseDisp("[3 4] 0 1 2 5"), E0 = parseDisp("[0 3] [1 4] [2 5]");
    AlignInfo ai = alignInfo(M, 4);
    vector<Mask> qs = qOptions(E0, ai, 4);
    Disp E = parseDisp("[0 3] 6 [1 4] [2 5]");
    printf("Ej. 4.2 (c=%d): continuaciones de D %d; M con D->M %d; M con M-n continuando %d; D->M %d; (a)+(b) con h=4 %d; Q posibles %zu (primera %s); M->E %d\n",
           c, nCont(D, WPC, n), (int)Ms.size(), nal, (int)transLit(D, M, n), (int)alignLiteral(ai, E0, 4), qs.size(), qs.empty() ? "-" : dispStr(Disp{qs[0]}).c_str(), (int)transLit(M, E, z));
    printf("  D''=%s R=%s\n", dispStr(ai.Dpp).c_str(), dispStr(Disp{ai.R}).c_str());
    (void)WC;
  }
  {  // §5.5, c = 6
    int n = 4;
    Word WPC = mkWord(n + 1, parsePairs("01 24"));
    Disp D = parseDisp("0 2 1 3");
    vector<Disp> es = contList(D, WPC, n);
    printf("Ej. 5.5 c=6: continuaciones de D %zu:", es.size()); for (auto& e : es) printf(" (%s)", dispStr(e).c_str());
    printf("; D-3 continua %d\n", (int)hasCont(removeLetter(D, 3), wordMinus(WPC, 3), n));
  }
  {  // §5.5, c = 7
    int n = 5;
    Word WPC = mkWord(n + 1, parsePairs("01 24"));
    Disp D = parseDisp("0 2 4 1 3");
    printf("Ej. 5.5 c=7: continuaciones de D %d; D-3 continua %d\n", nCont(D, WPC, n), (int)hasCont(removeLetter(D, 3), wordMinus(WPC, 3), n));
  }
  {  // §7.2, ejemplo 1
    int n = 5, z = 6;
    Word WM = mkWord(n + 1, parsePairs("02")), WPC = mkWord(n + 1, parsePairs("01 23 45")), WC = mkWord(n + 2, parsePairs("01 23 45"));
    Disp D = parseDisp("0 1 4 2 3");
    vector<Disp> Eps = contList(D, WPC, n);
    vector<Disp> Ms = contList(D, WM, n);
    long long chains = 0, eqE = 0; int nal = 0, toEp = 0;
    for (auto& M : Ms) {
      vector<Disp> Es = contList(M, WC, z);
      chains += Es.size();
      for (auto& E : Es) { Disp Ez = removeLetter(E, z); for (auto& Ep : Eps) if (Ez == Ep) eqE++; }
      Disp Mn = removeLetter(M, n);
      if (hasCont(Mn, WPC, n)) nal++;
      for (auto& Ep : Eps) if (transLit(Mn, Ep, n)) toEp++;
    }
    Word WB = mkWord(n, parsePairs("02"));
    int nb = 0; string bs;
    for (auto& B : allDisps(WB)) if (transLit(B, Eps[0], n)) { nb++; bs = dispStr(B); }
    Disp M1 = parseDisp("1 [0 2] 3 4 5"), E1 = parseDisp("[0 1] [2 3] [4 5] 6");
    printf("Ej. 7.2.1: continuaciones de D %zu (%s); M con D->M %zu; cadenas (M,E) %lld; con E-z continuacion de D %lld; M con M-5 -> E' %d; B con B->E' %d (%s); M de AL' %d; M=1 [0 2] 3 4 5: D->M %d, M->E %d; tirar continua %d; empujar continua %d\n",
           Eps.size(), Eps.empty() ? "-" : dispStr(Eps[0]).c_str(), Ms.size(), chains, eqE, toEp, nb, bs.c_str(), nal, (int)transLit(D, M1, n), (int)transLit(M1, E1, z),
           (int)hasCont(parseDisp("[0 2] 1 4 3"), WPC, n), (int)hasCont(parseDisp("1 4 [0 2] 3"), WPC, n));
  }
  {  // §7.2, ejemplo 2
    int n = 4;
    Word WPC = mkWord(n + 1, parsePairs("12 34")), WM = mkWord(n + 1, parsePairs("24"));
    Disp D = parseDisp("[0 1] 3 2");
    vector<Disp> Eps = contList(D, WPC, n);
    printf("Ej. 7.2.2: continuaciones de D %zu (%s); 0 1 3 2 continua %d; 1 0 3 2 continua %d; D->(0 1 3 [2 4]) %d; D->(1 0 3 [2 4]) %d; D->(3 0 1 [2 4]) %d; 3 0 1 2 -> E' %d\n",
           Eps.size(), Eps.empty() ? "-" : dispStr(Eps[0]).c_str(), (int)hasCont(parseDisp("0 1 3 2"), WPC, n), (int)hasCont(parseDisp("1 0 3 2"), WPC, n),
           (int)transLit(D, parseDisp("0 1 3 [2 4]"), n), (int)transLit(D, parseDisp("1 0 3 [2 4]"), n), (int)transLit(D, parseDisp("3 0 1 [2 4]"), n),
           Eps.empty() ? 0 : (int)transLit(parseDisp("3 0 1 2"), Eps[0], n));
    (void)WM;
  }
  {  // §7.2, ejemplo 3
    int n = 5, z = 6;
    Word WC = mkWord(n + 2, parsePairs("04 15 23")), WPC = mkWord(n + 1, parsePairs("04 15 23"));
    const char* Dss[2] = {"2 0 4 1 3", "0 2 4 1 3"};
    for (int t = 0; t < 2; t++) {
      Disp D = parseDisp(Dss[t]);
      int ip = -1, jq = -1; for (int i = 0; i < 5; i++) { if (D[i] == bit(0) || D[i] == bit(1)) { if (ip < 0) ip = i; else jq = i; } }
      int p = lb(D[ip]), q = lb(D[jq]); Mask pq = bit(p) | bit(q);
      Disp Dl, Dr;
      for (Mask bl : D) { if (bl == bit(p)) Dl.push_back(pq); else if (bl == bit(q)) continue; else Dl.push_back(bl); }
      for (Mask bl : D) { if (bl == bit(p)) continue; else if (bl == bit(q)) Dr.push_back(pq); else Dr.push_back(bl); }
      int okDM = 0, alive = 0, tot = 0;
      for (int s = 0; s < 2; s++) {
        Disp base = s ? Dr : Dl;
        for (size_t pos = 0; pos <= base.size(); pos++) {
          Disp M = base; M.insert(M.begin() + pos, bit(n)); tot++;
          if (transLit(D, M, n)) okDM++;
          if (hasCont(M, WC, z)) alive++;
        }
      }
      printf("Ej. 7.2.3 D=%s: hipotesis %d; jugadas %d; con D->M %d; con continuacion en W_7 %d", Dss[t], (int)hasCont(D, WPC, n), tot, okDM, alive);
      if (t == 0) {
        Disp M = parseDisp("[0 1] 4 2 3 5"), E = parseDisp("[0 4] [1 5] 6 [2 3]");
        printf("; cadena de la nota: D->M %d, M->E %d", (int)transLit(D, M, n), (int)transLit(M, E, z));
      }
      printf("\n");
    }
  }
  {  // §7.2, ejemplo 4
    int n = 6;
    Word WM = mkWord(n + 1, parsePairs("34")), WPC = mkWord(n + 1, parsePairs("01 25 46"));
    Disp D = parseDisp("3 0 2 5 1 4");
    vector<Disp> Ms = contList(D, WM, n);
    int nal = 0, has1 = 0; Disp M1 = parseDisp("0 1 2 5 6 [3 4]");
    for (auto& M : Ms) { if (hasCont(removeLetter(M, n), WPC, n)) { nal++; if (M == M1) has1 = 1; } }
    printf("Ej. 7.2.4: hipotesis %d; tirar continua %d; empujar continua %d; D-3 continua %d; M de AL' %d; 0 1 2 5 6 [3 4] es M de AL' %d\n",
           (int)hasCont(D, WPC, n), (int)hasCont(parseDisp("[3 4] 0 2 5 1"), WPC, n), (int)hasCont(parseDisp("0 2 5 1 [3 4]"), WPC, n),
           (int)hasCont(removeLetter(D, 3), wordMinus(WPC, 3), n), nal, has1);
  }
  {  // §8, filas 3, 4 y 6
    int n = 3, z = 4;
    Word WM = mkWord(n + 1, parsePairs("23")), WC = mkWord(n + 2, parsePairs("02 13")), WPC = mkWord(n + 1, parsePairs("02 13"));
    const char* Dss[2] = {"0 1 2", "2 0 1"};
    for (int t = 0; t < 2; t++) {
      Disp D = parseDisp(Dss[t]);
      int ch = 0, chF = 0, chL = 0;
      Searcher S;
      for (auto& M : contList(D, WM, n)) {
        S.plain(); S.origin(M); S.dest(WC, z); if (S.exists()) ch = 1;
        S.mode = 1; S.zfm = bit(z); if (S.exists()) chF = 1;
        S.mode = 2; if (S.exists()) chL = 1;
      }
      printf("Fila %d: D=%s hipotesis %d; cadena %d; con z primera %d; con z ultima %d\n", 3 + t, Dss[t], (int)hasCont(D, WPC, n), ch, chF, chL);
    }
    Word WM6 = mkWord(n + 1, parsePairs("12")), WC6 = mkWord(n + 2, parsePairs("01 23")), WPC6 = mkWord(n + 1, parsePairs("01 23"));
    Disp D = parseDisp("2 1 0");
    int okc = 0; const char* Mss[3] = {"3 0 [1 2]", "0 3 [1 2]", "0 [1 2] 3"};
    for (int i = 0; i < 3; i++) okc += transLit(D, parseDisp(Mss[i]), n);
    Disp M = parseDisp("[1 2] 0 3"), E = parseDisp("4 [0 1] [2 3]");
    printf("Fila 6: hipotesis %d; las tres M crecientes con D->M: %d; M=[1 2] 0 3: D->M %d, M->E %d\n", (int)hasCont(D, WPC6, n), okc, (int)transLit(D, M, n), (int)transLit(M, E, z));
    (void)WM6; (void)WC6;
  }
  {  // §8, fila 10
    int n = 5;
    Word WPC = mkWord(n + 1, parsePairs("01 25"));
    Disp D = parseDisp("0 2 4 1 3");
    printf("Fila 10: hipotesis %d; D-3 continua %d; D-4 continua %d\n", (int)hasCont(D, WPC, n), (int)hasCont(removeLetter(D, 3), wordMinus(WPC, 3), n), (int)hasCont(removeLetter(D, 4), wordMinus(WPC, 4), n));
  }
  {  // §8, fila 11: 046 156 017 237 457
    int n = 5, z = 6;
    Word WM = mkWord(n + 1, parsePairs("04 15")), WC = mkWord(n + 2, parsePairs("01 23 45")), WPC = mkWord(n + 1, parsePairs("01 23 45"));
    Disp D = parseDisp("0 1 2 3 4");
    vector<Disp> Eps = contList(D, WPC, n), Ms = contList(D, WM, n);
    int aliveM = 0; for (auto& M : Ms) if (hasCont(M, WC, z)) aliveM++;
    printf("Fila 11: continuaciones de D %zu (%s); M con D->M %zu:", Eps.size(), Eps.empty() ? "-" : dispStr(Eps[0]).c_str(), Ms.size());
    for (auto& M : Ms) printf(" (%s)", dispStr(M).c_str());
    printf("; con continuacion en W_7 %d\n", aliveM);
    Word WD = mkWord(n, {});
    int withChain = 0, withHyp = 0, withHypChain = 0, tot = 0;
    for (auto& DD : allDisps(WD)) {
      tot++;
      bool ch = false; for (auto& M : contList(DD, WM, n)) if (hasCont(M, WC, z)) { ch = true; break; }
      bool hy = hasCont(DD, WPC, n);
      if (ch) withChain++; if (hy) withHyp++; if (hy && ch) withHypChain++;
    }
    printf("  listas de W_5: %d; con cadena %d; con hipotesis %d; con hipotesis y cadena %d\n", tot, withChain, withHyp, withHypChain);
  }
  {  // §6.2, ejemplos de c = 9
    int n = 7, z = 8;
    Word WM = mkWord(n + 1, parsePairs("67")), WPC = mkWord(n + 1, parsePairs("05 16 27")), WC = mkWord(n + 2, parsePairs("05 16 27"));
    Disp D = parseDisp("1 0 2 6 [3 4] 5");
    vector<Disp> Ms = contList(D, WM, n);
    int nAL = 0, ch = 0, alNAB = 0; vector<int> hs;
    for (auto& M : Ms) {
      if (hasCont(removeLetter(M, n), WPC, n)) nAL++;
      if (hasCont(M, WC, z)) ch = 1;
      if (alignedChain(M, 7, WPC, z, true) || alignedChain(M, 6, WPC, z, true)) alNAB = 1;
    }
    for (int h = 0; h <= n; h++) { bool f = false; for (auto& M : Ms) if (alignedChain(M, h, WPC, z, true)) { f = true; break; } if (f) hs.push_back(h); }
    Disp M = parseDisp("1 0 2 3 4 [6 7] 5");
    printf("Ej. 6.2 c=9 (otra h): hipotesis %d; M con D->M %zu; M de AL %d; cadena %d; alineada con h en {n,a,b} %d; h que sirven:", (int)hasCont(D, WPC, n), Ms.size(), nAL, ch, alNAB);
    for (int h : hs) printf(" %d", h);
    printf("; M de la nota: D->M %d, alineada con h=2 %d\n", (int)transLit(D, M, n), (int)alignedChain(M, 2, WPC, z, true));
  }
  {
    int n = 7, z = 8;
    Word WM = mkWord(n + 1, parsePairs("56")), WPC = mkWord(n + 1, parsePairs("05 17 24 36")), WC = mkWord(n + 2, parsePairs("05 17 24 36"));
    Disp D = parseDisp("1 4 5 0 6 2 3"), Dr = reversed(D);
    int r[2][3] = {{0, 0, 0}, {0, 0, 0}};  // AL, cadena, alineada con h en {n,a,b}
    int anyH[2] = {0, 0};
    for (int t = 0; t < 2; t++) {
      for (auto& M : contList(t ? Dr : D, WM, n)) {
        if (hasCont(removeLetter(M, n), WPC, n)) r[t][0] = 1;
        if (hasCont(M, WC, z)) r[t][1] = 1;
        if (alignedChain(M, 7, WPC, z, true) || alignedChain(M, 5, WPC, z, true) || alignedChain(M, 6, WPC, z, true)) r[t][2] = 1;
        for (int h = 0; h <= n; h++) if (alignedChain(M, h, WPC, z, true)) anyH[t] = 1;
      }
    }
    printf("Ej. 6.2 c=9 (inversion): hipotesis %d; D: M de AL %d, cadena %d, alineada {n,a,b} %d, alineada alguna h %d; D invertida: M de AL %d, cadena %d, alineada {n,a,b} %d\n",
           (int)hasCont(D, WPC, n), r[0][0], r[0][1], r[0][2], anyH[0], r[1][0], r[1][1], r[1][2]);
  }
  {  // Pedido adicional: contraejemplo a la Pregunta de las dos sueltas.
    int n = 7, z = 8;
    Word WM = mkWord(n + 1, parsePairs("04")), WPC = mkWord(n + 1, parsePairs("12 35")), WC = mkWord(n + 2, parsePairs("12 35"));
    Disp D = parseDisp("1 3 5 0 4 2 6");
    Disp Ep = parseDisp("[1 2] 4 6 7 0 [3 5]");
    vector<Disp> Eps = contList(D, WPC, n);
    int zeroAt6 = 0, pairLast = 0;
    for (auto& E : Eps) {
      int cntL = 0, place0 = -1;
      for (Mask bl : E) { cntL += pc(bl); if (bl == bit(0)) place0 = cntL; }
      if (place0 == 6) zeroAt6++;
      if (E.back() == (bit(3) | bit(5))) pairLast++;
    }
    vector<Disp> Ms = contList(D, WM, n);
    int nAL = 0, ch = 0; for (auto& M : Ms) { if (hasCont(removeLetter(M, n), WPC, n)) nAL++; if (hasCont(M, WC, z)) ch = 1; }
    Disp Dl = parseDisp("1 3 5 [0 4] 2 6"), Mt = Dl; Mt.push_back(bit(n));
    Disp Et = parseDisp("7 6 4 [3 5] 0 [1 2]");
    {
      vector<Mask> mu = parsePairs("12 35"); Mask nuM = bit(0) | bit(4);
      bool nuFuera = !hasMask(mu, nuM), sinN = !(coverOf(mu) & bit(n)), sueltas = !(coverOf(mu) & nuM);
      bool bOk = (4 <= n - 2), subc = !(nuM & bit(n - 1));
      printf("Dos sueltas c=9: nu fuera de mu %d; mu sin la letra n %d; b<=n-2 %d; subcaso %d; p=0 y q=4 sueltas en mu %d; hipotesis %d\n",
             (int)nuFuera, (int)sinN, (int)bOk, (int)subc, (int)sueltas, (int)hasCont(D, WPC, n));
    }
    printf("  (a) D -> E' de la Prop. 1: %d; continuaciones de D %zu; con 0 en el lugar 6 %d; con [3 5] al final %d\n", (int)transLit(D, Ep, n), Eps.size(), zeroAt6, pairLast);
    printf("  (b) D-4 continua %d; (c) D-0 continua %d; D-6 continua %d\n", (int)hasCont(removeLetter(D, 4), wordMinus(WPC, 4), n), (int)hasCont(removeLetter(D, 0), wordMinus(WPC, 0), n), (int)hasCont(removeLetter(D, 6), wordMinus(WPC, 6), n));
    printf("  vecinas: D->M tirar %d; M-n -> 7 6 4 [3 5] 0 [1 2] %d; M con D->M %zu; M de AL' %d; cadena %d\n", (int)transLit(D, Mt, n), (int)transLit(Dl, Et, n), Ms.size(), nAL, ch);
    // Recorrido literal, sin búsqueda: todas las disposiciones de cada palabra.
    int litD = 0, litQ = 0, litP = 0;
    for (auto& E : allDisps(WPC)) if (transLit(D, E, n)) litD++;
    Word W4 = wordMinus(WPC, 4), W0 = wordMinus(WPC, 0);
    for (auto& E : allDisps(W4)) if (transLit(removeLetter(D, 4), E, n)) litQ++;
    for (auto& E : allDisps(W0)) if (transLit(removeLetter(D, 0), E, n)) litP++;
    printf("  literal: disposiciones de W'_9 %zu, continuaciones de D %d; de W'_9-4 %zu, continuaciones de D-4 %d; de W'_9-0 %zu, continuaciones de D-0 %d\n",
           allDisps(WPC).size(), litD, allDisps(W4).size(), litQ, allDisps(W0).size(), litP);
    printf("  primera continuacion hallada: %s\n", Eps.empty() ? "-" : dispStr(Eps[0]).c_str());
  }
  printf("  procesador de los ejemplos: %.2f s\n\n", cpu() - t0);
  fflush(stdout);
}

// =====================================================================
// Clase de dos sueltas con c = 9: W_7 sin parejas, b <= n-2, p y q sueltas en mu.
// =====================================================================
static void dos9() {
  double t0 = cpu();
  int c = 9, n = 7, z = 8;
  vector<vector<Mask>> muL; genMatchings(n + 1, muL);
  Word WD = mkWord(n, {});
  vector<Disp> Ds = allDisps(WD);
  long long inst = 0, both = 0, bothAdj = 0, bothNonAdj = 0, nonAdjChain = 0, nonAdjAL = 0, totalCls3 = 0;
  long long byK[6] = {0, 0, 0, 0, 0, 0}, byKnon[6] = {0, 0, 0, 0, 0, 0};
  bool litDone = false;
  for (int b = 1; b <= n - 2; b++) for (int a = 0; a < b; a++) {
    Mask nuM = bit(a) | bit(b);
    Word WM = mkWord(n + 1, {nuM});
    for (auto& mu : muL) {
      Mask cov = coverOf(mu);
      if (cov & nuM) continue;          // p y q sueltas en mu; nu fuera de mu
      Word WPC = mkWord(n + 1, mu), WC = mkWord(n + 2, mu);
      Word Wa = wordMinus(WPC, a), Wb = wordMinus(WPC, b);
      // Caché por lista sin a y sin b.
      unordered_map<uint64_t, int8_t> ca, cbm;
      auto key = [](const Disp& d) { uint64_t k = 0; for (Mask bl : d) k = k * 16 + lb(bl); return k; };
      for (const Disp& D : Ds) {
        totalCls3++;
        Disp Da = removeLetter(D, a), Db = removeLetter(D, b);
        uint64_t ka = key(Da), kb = key(Db);
        auto ita = ca.find(ka); int8_t va;
        if (ita == ca.end()) { va = hasCont(Da, Wa, n); ca[ka] = va; } else va = ita->second;
        if (va) continue;
        auto itb = cbm.find(kb); int8_t vb;
        if (itb == cbm.end()) { vb = hasCont(Db, Wb, n); cbm[kb] = vb; } else vb = itb->second;
        if (vb) continue;
        if (!hasCont(D, WPC, n)) continue;
        both++; byK[mu.size()]++;
        int pa = -1, pb = -1; for (int i = 0; i < n; i++) { if (D[i] == bit(a)) pa = i; if (D[i] == bit(b)) pb = i; }
        if (abs(pa - pb) == 1) bothAdj++;
        else {
          bothNonAdj++; byKnon[mu.size()]++;
          bool ch = false, al = false; Disp Mch, Mal;
          for (auto& M : contList(D, WM, n)) {
            if (!ch && hasCont(M, WC, z)) { ch = true; Mch = M; }
            if (!al && hasCont(removeLetter(M, n), WPC, n)) { al = true; Mal = M; }
            if (ch && al) break;
          }
          if (!litDone && ch && al) {  // chequeo literal del primer caso no vecino
            litDone = true;
            int lD = 0, lA = 0, lB = 0;
            for (auto& E : allDisps(WPC)) if (transLit(D, E, n)) lD++;
            for (auto& E : allDisps(Wa)) if (transLit(Da, E, n)) lA++;
            for (auto& E : allDisps(Wb)) if (transLit(Db, E, n)) lB++;
            Disp Ech, Eal; firstCont(Mch, WC, z, Ech); firstCont(removeLetter(Mal, n), WPC, n, Eal);
            printf("  literal del primer caso no vecino: continuaciones de D %d; de D-%d %d; de D-%d %d\n", lD, a, lA, b, lB);
            printf("    cadena: M=%s E=%s; D->M %d, M->E %d\n", dispStr(Mch).c_str(), dispStr(Ech).c_str(), (int)transLit(D, Mch, n), (int)transLit(Mch, Ech, z));
            printf("    M de AL': M=%s E''=%s; D->M %d, M-n->E'' %d\n", dispStr(Mal).c_str(), dispStr(Eal).c_str(), (int)transLit(D, Mal, n), (int)transLit(removeLetter(Mal, n), Eal, n));
          }
          if (ch) nonAdjChain++; if (al) nonAdjAL++;
          if (bothNonAdj <= 5) printf("  sin vecinas: nu={%d,%d} mu=%s D=%s cadena %d M de AL' %d\n", a, b, pairsStr(mu).c_str(), dispStr(D).c_str(), (int)ch, (int)al);
        }
        if (both <= 3) printf("  ejemplo: nu={%d,%d} mu=%s D=%s\n", a, b, pairsStr(mu).c_str(), dispStr(D).c_str());
      }
      inst++;
    }
  }
  printf("Dos sueltas c=9 (W_7 sin parejas, b<=5, p y q sueltas): ternas (nu,mu) %lld; pares con D %lld; D con hipotesis y D-p, D-q sin continuacion: %lld; con p,q vecinas %lld; no vecinas %lld; de esas con cadena %lld, con M de AL' %lld; procesador %.2f s\n\n",
         inst, totalCls3, both, bothAdj, bothNonAdj, nonAdjChain, nonAdjAL, cpu() - t0);
  printf("  por parejas de mu (D-p y D-q sin continuacion | de esas no vecinas):");
  for (int k = 0; k < 6; k++) if (byK[k]) printf(" k=%d: %lld | %lld;", k, byK[k], byKnon[k]);
  printf("\n\n");
  fflush(stdout);
  (void)c;
}

// =====================================================================
// c = 9 sin la hipótesis: ejemplos de D sin continuación y sin cadena.
// =====================================================================
static void sinhip9(int kWanted) {
  double t0 = cpu();
  int n = 7, z = 8, found = 0;
  vector<vector<Mask>> dL, muL; genMatchings(n, dL); genMatchings(n + 1, muL);
  Searcher SEn;
  for (auto& dpm : dL) {
    Mask dcov = coverOf(dpm);
    Word WD = mkWord(n, dpm); vector<Disp> Ds = allDisps(WD);
    for (auto& mu : muL) {
      if ((int)mu.size() != kWanted) continue;
      bool ok = true;
      for (Mask pm : mu) { int u = lb(pm), v = hb(pm); if (v == n) { if (dcov & bit(u)) ok = false; } else if (hasMask(dpm, pm)) ok = false; }
      if (!ok) continue;
      Word WPC = mkWord(n + 1, mu), WC = mkWord(n + 2, mu);
      for (int b = 1; b <= n; b++) for (int a = 0; a < b; a++) {
        Mask nuM = bit(a) | bit(b);
        if (b == n ? (dcov & bit(a)) != 0 : hasMask(dpm, nuM)) continue;
        if (hasMask(mu, nuM)) continue;
        Word WM = mkWord(n + 1, {nuM});
        for (const Disp& D : Ds) {
          if (hasCont(D, WPC, n)) continue;
          bool ch = false;
          SEn.plain(); SEn.origin(D); SEn.dest(WM, n);
          auto cb = [&](const vector<Mask>& M) { if (hasCont(M, WC, z)) { ch = true; return true; } return false; };
          SEn.enumerate(cb);
          if (ch) continue;
          found++;
          printf("  sin hipotesis y sin cadena: d=%s nu={%d,%d} mu=%s D=%s\n", pairsStr(dpm).c_str(), a, b, pairsStr(mu).c_str(), dispStr(D).c_str());
          fflush(stdout);
          if (found == 1) {  // recorrido literal
            int lHyp = 0, lM = 0; long long lChain = 0;
            for (auto& E : allDisps(WPC)) if (transLit(D, E, n)) lHyp++;
            vector<Disp> Es = allDisps(WC);
            for (auto& M : allDisps(WM)) if (transLit(D, M, n)) { lM++; for (auto& E : Es) if (transLit(M, E, z)) lChain++; }
            printf("    literal: continuaciones de D en W'_9 %d; M con D->M %d; cadenas (M,E) %lld\n", lHyp, lM, lChain);
          }
          if (found >= 3) { printf("  procesador: %.2f s\n\n", cpu() - t0); return; }
        }
      }
    }
  }
  printf("  hallados %d; procesador: %.2f s\n\n", found, cpu() - t0);
}

// =====================================================================
// Segunda vuelta (24 de diciembre): cifras nuevas de la nota corregida.
// =====================================================================
static void segunda() {
  double t0 = cpu();
  int n = 7, z = 8;
  printf("== Segunda vuelta ==\n");
  // (1) Parte H con c = 9: W_7 sin parejas, b <= n-2, a y b sueltas en mu, con la hipotesis.
  {
    vector<vector<Mask>> muL; genMatchings(n + 1, muL);
    Word WD = mkWord(n, {});
    vector<Disp> Ds = allDisps(WD);
    long long inst = 0, fq = 0, fp = 0, both = 0, adj = 0, adjFail = 0, nonAdj = 0;
    auto key = [](const Disp& d) { uint64_t k = 0; for (Mask bl : d) k = k * 16 + lb(bl); return k; };
    for (int b = 1; b <= n - 2; b++) for (int a = 0; a < b; a++) {
      Mask nuM = bit(a) | bit(b);
      Word WM = mkWord(n + 1, {nuM});
      for (auto& mu : muL) {
        if (coverOf(mu) & nuM) continue;
        Word WPC = mkWord(n + 1, mu), WC = mkWord(n + 2, mu);
        Word Wa = wordMinus(WPC, a), Wb = wordMinus(WPC, b);
        unordered_map<uint64_t, int8_t> ca, cb;
        for (const Disp& D : Ds) {
          if (!hasCont(D, WPC, n)) continue;
          inst++;
          Disp Da = removeLetter(D, a), Db = removeLetter(D, b);
          uint64_t ka = key(Da), kb = key(Db);
          auto ita = ca.find(ka); int8_t va; if (ita == ca.end()) { va = hasCont(Da, Wa, n); ca[ka] = va; } else va = ita->second;
          auto itb = cb.find(kb); int8_t vb; if (itb == cb.end()) { vb = hasCont(Db, Wb, n); cb[kb] = vb; } else vb = itb->second;
          int pa = -1, pb = -1; for (int i = 0; i < n; i++) { if (D[i] == bit(a)) pa = i; if (D[i] == bit(b)) pb = i; }
          bool contP = (pa < pb) ? va : vb, contQ = (pa < pb) ? vb : va;
          if (!contQ) fq++;
          if (!contP) fp++;
          if (contP || contQ) continue;
          both++;
          if (abs(pa - pb) != 1) { nonAdj++; continue; }
          adj++;
          int ip = min(pa, pb), jq = max(pa, pb);
          Mask pq = D[ip] | D[jq];
          Disp M;
          for (int i = 0; i < n; i++) { if (i == ip) M.push_back(pq); else if (i == jq) continue; else M.push_back(D[i]); }
          M.push_back(bit(n));
          Disp Ep; if (!firstCont(D, WPC, n, Ep)) fallo("segunda: sin E'");
          Disp E = Ep; E.push_back(bit(z));
          bool ok = isDispOf(M, WM) && isDispOf(E, WC) && transLit(D, M, n) && transLit(removeLetter(M, n), Ep, n) && transLit(M, E, z);
          if (!ok) adjFail++;
        }
      }
    }
    printf("Parte H c=9: instancias %lld; D-q sin continuacion %lld; D-p sin continuacion %lld; las dos %lld; vecinas %lld (fallas de la M del 5.3: %lld); no vecinas %lld\n",
           inst, fq, fp, both, adj, adjFail, nonAdj);
  }
  // (2) Ejemplo del §6.2 con h = 0.
  {
    Word WM = mkWord(n + 1, parsePairs("67")), WPC = mkWord(n + 1, parsePairs("05 16 27")), WC = mkWord(n + 2, parsePairs("05 16 27"));
    Disp D = parseDisp("1 0 2 6 [3 4] 5"), M = parseDisp("1 2 0 3 4 [6 7] 5");
    AlignInfo ai = alignInfo(M, 0);
    Searcher S; setupAlign(S, ai, WPC, 0);
    Disp E0; bool hay = S.first(E0);
    printf("Ej. 6.2 con h=0: M=%s es de W_8 %d; D->M %d; D''=%s R=%s; E0 con (a) y (b) %d", dispStr(M).c_str(), (int)isDispOf(M, WM), (int)transLit(D, M, n), dispStr(ai.Dpp).c_str(), dispStr(Disp{ai.R}).c_str(), (int)hay);
    if (hay) {
      vector<Mask> qs = qOptions(E0, ai, 0);
      Disp E = insertAfter(E0, qs[0], z);
      printf(" (%s); literal (a)+(b) %d; Q=%s; E=%s es de W_9 %d; M->E %d", dispStr(E0).c_str(), (int)alignLiteral(ai, E0, 0), qs[0] ? dispStr(Disp{qs[0]}).c_str() : "vacio", dispStr(E).c_str(), (int)isDispOf(E, WC), (int)transLit(M, E, z));
    }
    printf("\n");
  }
  // (3) Contraejemplo del §5.4: la M de las vecinas con la E' del §5.4.
  {
    Word WM = mkWord(n + 1, parsePairs("04")), WPC = mkWord(n + 1, parsePairs("12 35")), WC = mkWord(n + 2, parsePairs("12 35"));
    Disp D = parseDisp("1 3 5 0 4 2 6"), M = parseDisp("1 3 5 [0 4] 2 6 7"), Ep = parseDisp("[1 2] 4 6 7 0 [3 5]");
    Disp E = Ep; E.push_back(bit(z));
    printf("Contraejemplo 5.4: M es de W_8 %d; D->M %d; M-7 -> E' %d; E=E' 8 es de W_9 %d; M->E %d\n",
           (int)isDispOf(M, WM), (int)transLit(D, M, n), (int)transLit(removeLetter(M, n), Ep, n), (int)isDispOf(E, WC), (int)transLit(M, E, z));
  }
  // (4) Un ejemplo no vecino del registro del autor.
  {
    Word WPC = mkWord(n + 1, parsePairs("12 34"));
    Disp D = parseDisp("1 0 3 4 6 2 5");
    printf("Ejemplo no vecino (nu={0,5}, mu={12,34}, D=%s): hipotesis %d; D-0 continua %d; D-5 continua %d\n", dispStr(D).c_str(),
           (int)hasCont(D, WPC, n), (int)hasCont(removeLetter(D, 0), wordMinus(WPC, 0), n), (int)hasCont(removeLetter(D, 5), wordMinus(WPC, 5), n));
  }
  printf("  procesador de la segunda vuelta: %.2f s\n\n", cpu() - t0);
  fflush(stdout);
}

int main(int argc, char** argv) {
  FACT[0] = 1; for (int i = 1; i < 14; i++) FACT[i] = FACT[i - 1] * i;
  initLeq();
  if (argc < 2) { fprintf(stderr, "uso: autoprueba | datos C | parteB C | ejemplos | dos9 | nueve K\n"); return 1; }
  string m = argv[1];
  if (m == "autoprueba") selftests();
  else if (m == "datos") { int C = argc > 2 ? atoi(argv[2]) : 8; for (int c = 4; c <= C; c++) { mainLoop(c, 1, 0, true); partC(c); } }
  else if (m == "datosc") { int c = argc > 2 ? atoi(argv[2]) : 8; mainLoop(c, 1, 0, true); partC(c); }
  else if (m == "parteB") { int C = argc > 2 ? atoi(argv[2]) : 7; for (int c = 4; c <= C; c++) partB(c); }
  else if (m == "ejemplos") examples();
  else if (m == "dos9") dos9();
  else if (m == "segunda") segunda();
  else if (m == "sinhip9") { int k = argc > 2 ? atoi(argv[2]) : 4; printf("== c=9 sin la hipotesis, %d parejas en mu ==\n", k); sinhip9(k); }
  else if (m == "nueve") { int K = argc > 2 ? atoi(argv[2]) : 20; mainLoop(9, K, 2, false); }
  else { fprintf(stderr, "orden desconocida\n"); return 1; }
  printf("Llamadas a la transicion literal: %lld. Procesador total de esta orden: %.2f s\n", TRANS_CALLS, cpu());
  return 0;
}
