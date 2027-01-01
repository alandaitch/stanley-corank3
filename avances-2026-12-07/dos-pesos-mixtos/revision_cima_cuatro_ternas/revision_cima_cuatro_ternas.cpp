// Programa del revisor independiente de CIMA_CUATRO_TERNAS.md.
// 24 de diciembre de 2026. Claude Opus 5.5, revisor independiente, a pedido de Alan Daitch.
// Ningún humano revisó este programa.
//
// Escrito desde las definiciones de las notas: CIMA_CUATRO_TERNAS.md, §1;
// CIMA_TRES_TERNAS.md, §1 y §5.1; DOMINANCIA_DE_UN_LADO.md, §3.
// No lee ni copia el control del autor.
//
// Compilar: clang++ -O2 -std=c++17 -o revision revision_cima_cuatro_ternas.cpp
// Correr:   ./revision <parte> [argumentos]. Un proceso por parte, un hilo.
//   base               Gale; motor contra la definición literal; cifras publicadas.
//   lemas              Lemas de anclaje y anclaje doble por fuerza bruta literal;
//                      Corolario A (2), Corolario B (2) y B* del §5.2.
//   cuentas            §4.2 (c=8 con i=1,2,3; c=9 con i=1,4), §5.1 y §5.4.
//   ancladas 11        §3.4 y §5.2: W_{c-1} = {c-3,c-2}, c = 8 a 11.
//   corA3              Corolario A (3) contra la enumeración directa, c = 8 a 10.
//   doble              §3.6: c = 10, W_9 = {6,7}.
//   universales i c    §4.3 para una fila (i,c).
//   ejemplos           Proposiciones I+ y J+; contraejemplo del §5.1; ejemplo del §3.6.
//   minimos9 archivo   §4.1: lee control_capas_minimos9.txt.
//   altas              una falla por c = 10, 11 y 12, confirmada por fuerza bruta.
//   n3                 una falla cuyo caso final está muerto (hallazgo sobre (N3)).
//   extra              §5.4 por listas; U_{c-3} sola; una falla con cinco parejas.
//   once               cuenta exacta de cerradas con c = 11, W_10 = {8,9}.
//   literal12          fuerza bruta literal completa con c = 12; una lista de I+ y una de J+.
//   segunda            segunda vuelta: ventanas con cerradas, tercera clase del §4.3, §5.4 en c-3.
// La salida de cada parte está en registro.txt.

#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <string>
#include <map>
#include <set>
#include <ctime>
#include <functional>
using namespace std;

typedef uint32_t Mask;
typedef unsigned __int128 u128;
typedef vector<pair<int, int>> Pares;

static inline int pc(Mask x) { return __builtin_popcount(x); }

// ------------------------------------------------------------------
// Orden de Gale.
// leq: forma de umbrales (puente, §3): para todo t, |X ∩ [t,∞)| <= |Y ∩ [t,∞)|.
// leqLit: forma de la nota (§1): mismo tamaño, letra a letra en orden creciente.
// ------------------------------------------------------------------
static const int UMAX = 14;
static u128 GV[1 << UMAX];
static u128 GH;
static void initGale() {
  GH = 0;
  for (int t = 0; t < 16; t++) GH |= ((u128)0x80) << (8 * t);
  for (Mask X = 0; X < (1u << UMAX); X++) {
    u128 v = 0;
    for (int t = 0; t < UMAX; t++) v |= ((u128)pc(X >> t)) << (8 * t);
    GV[X] = v;
  }
}
static inline bool leq(Mask X, Mask Y) {
  u128 d = (GV[Y] | GH) - GV[X];
  return (d & GH) == GH;
}
static bool leqLit(Mask X, Mask Y) {
  if (pc(X) != pc(Y)) return false;
  int a[32], b[32], na = 0, nb = 0;
  for (int t = 0; t < 32; t++) {
    if (X >> t & 1) a[na++] = t;
    if (Y >> t & 1) b[nb++] = t;
  }
  for (int i = 0; i < na; i++)
    if (a[i] > b[i]) return false;
  return true;
}

// ------------------------------------------------------------------
// Transición literal D -> E con letra nueva h.
// Todo prefijo P de D (vacío y total incluidos) tiene un prefijo V de E con
// (i) |V|=|P| y P ⪯ V, o (ii) |V|=|P|+1 y V ⪯ P ∪ {h}.
// Los prefijos de E tienen tamaños distintos: se indexan por tamaño.
// ------------------------------------------------------------------
static bool transLit(const vector<Mask>& D, const vector<Mask>& E, int h) {
  Mask pe[40];
  bool he[40];
  for (int s = 0; s < 40; s++) he[s] = false;
  Mask acc = 0;
  he[0] = true;
  pe[0] = 0;
  for (Mask b : E) {
    acc |= b;
    he[pc(acc)] = true;
    pe[pc(acc)] = acc;
  }
  Mask hb = 1u << h;
  Mask pd[40];
  int npd = 0;
  acc = 0;
  pd[npd++] = 0;
  for (Mask b : D) {
    acc |= b;
    pd[npd++] = acc;
  }
  for (int i = 0; i < npd; i++) {
    Mask P = pd[i];
    int k = pc(P);
    bool ok = false;
    if (he[k] && leqLit(P, pe[k])) ok = true;
    if (!ok && he[k + 1] && leqLit(pe[k + 1], P | hb)) ok = true;
    if (!ok) return false;
  }
  return true;
}

// ------------------------------------------------------------------
// Motor propio: búsqueda en profundidad del destino, bloque a bloque.
// Al poner un bloque, el destino pasa del tamaño s al s2. Se deciden los
// prefijos del origen de tamaño t con s <= t < s2.
// ------------------------------------------------------------------
struct Orig {
  int k;
  bool cut[40];
  Mask pre[40];
};
static void makeOrig(const Mask* bl, int nbk, Orig& O) {
  for (int t = 0; t < 40; t++) O.cut[t] = false;
  O.cut[0] = true;
  O.pre[0] = 0;
  Mask acc = 0;
  int s = 0;
  for (int i = 0; i < nbk; i++) {
    acc |= bl[i];
    s += pc(bl[i]);
    O.cut[s] = true;
    O.pre[s] = acc;
  }
  O.k = s;
}
static inline bool stepOK(const Orig& O, Mask cur, Mask nm, int s, int s2, Mask hb) {
  for (int t = s; t < s2; t++) {
    if (t < 1 || t > O.k - 1 || !O.cut[t]) continue;
    Mask P = O.pre[t];
    if (t == s && leq(P, cur)) continue;          // regla (i): prefijo del destino de tamaño t
    if (t + 1 == s2 && leq(nm, P | hb)) continue;  // regla (ii): prefijo de tamaño t+1
    return false;
  }
  return true;
}

struct ExistCtx {
  const Orig* O;
  const Mask* blk;
  int nb;
  Mask hb;
  uint8_t dead[1 << 13];
};
static bool existRec(ExistCtx& X, unsigned used, Mask cur, int s) {
  if (used == (1u << X.nb) - 1) return true;
  if (X.dead[used]) return false;
  for (int b = 0; b < X.nb; b++)
    if (!(used >> b & 1)) {
      Mask nm = cur | X.blk[b];
      int s2 = s + pc(X.blk[b]);
      if (!stepOK(*X.O, cur, nm, s, s2, X.hb)) continue;
      if (existRec(X, used | (1u << b), nm, s2)) return true;
    }
  X.dead[used] = 1;
  return false;
}
static ExistCtx GX;
static bool hasCont(const Orig& O, const Mask* blk, int nb, int h) {
  GX.O = &O;
  GX.blk = blk;
  GX.nb = nb;
  GX.hb = 1u << h;
  memset(GX.dead, 0, 1u << nb);
  return existRec(GX, 0, 0, 0);
}

// Enumeración de todas las continuaciones. f(ord) devuelve true para cortar.
// Devuelve 0 si el subárbol no tiene hojas, 1 si tiene, 2 si se cortó.
struct EnumCtx {
  const Orig* O;
  const Mask* blk;
  int nb;
  Mask hb;
  int ord[16];
  uint8_t dead[1 << 13];
};
template <class F>
static int enumRec(EnumCtx& X, unsigned used, Mask cur, int s, int d, F& f) {
  if (d == X.nb) return f(X.ord) ? 2 : 1;
  if (X.dead[used]) return 0;
  int any = 0;
  for (int b = 0; b < X.nb; b++)
    if (!(used >> b & 1)) {
      Mask nm = cur | X.blk[b];
      int s2 = s + pc(X.blk[b]);
      if (!stepOK(*X.O, cur, nm, s, s2, X.hb)) continue;
      X.ord[d] = b;
      int r = enumRec(X, used | (1u << b), nm, s2, d + 1, f);
      if (r == 2) return 2;
      if (r == 1) any = 1;
    }
  if (!any) X.dead[used] = 1;
  return any;
}
template <class F>
static int enumConts(const Orig& O, const Mask* blk, int nb, int h, F& f) {
  static EnumCtx X;
  X.O = &O;
  X.blk = blk;
  X.nb = nb;
  X.hb = 1u << h;
  memset(X.dead, 0, 1u << nb);
  return enumRec(X, 0, 0, 0, 0, f);
}

// ------------------------------------------------------------------
// Palabras y ventanas.
// ------------------------------------------------------------------
static void genMatch(int L, int j, vector<Pares>& out) {
  Pares cur;
  function<void(Mask, int)> rec = [&](Mask usedm, int start) {
    if ((int)cur.size() == j) {
      out.push_back(cur);
      return;
    }
    for (int a = start; a < L; a++)
      if (!(usedm >> a & 1))
        for (int b = a + 1; b < L; b++)
          if (!(usedm >> b & 1)) {
            cur.push_back({a, b});
            rec(usedm | (1u << a) | (1u << b), a + 1);
            cur.pop_back();
          }
  };
  rec(0, 0);
}
static Mask letrasDe(const Pares& p) {
  Mask m = 0;
  for (auto& x : p) m |= (1u << x.first) | (1u << x.second);
  return m;
}
// Compatibles: dos ternas comparten a lo sumo un punto.
static bool compat(const Pares& mid, const Pares& top, int c) {
  Mask lm = letrasDe(mid);
  for (auto& q : top) {
    for (auto& p : mid)
      if (p == q) return false;
    if (q.second == c - 1 && (lm >> q.first & 1)) return false;
  }
  return true;
}
static bool esFinal(const Pares& mid, const Pares& top, int c) {
  Mask cov = letrasDe(mid) | letrasDe(top);
  for (int z = 0; z <= c - 3; z++)
    if (!(cov >> z & 1)) return false;
  return true;
}
static string tipo(const Pares& top) {
  int k = top.size();
  vector<int> deg(k, 0);
  for (int i = 0; i < k; i++)
    for (int j = i + 1; j < k; j++)
      if (top[i].second < top[j].first || top[j].second < top[i].first) deg[i]++, deg[j]++;
  sort(deg.rbegin(), deg.rend());
  string s;
  for (int d : deg) s += char('0' + d);
  return s;
}
static string strPares(const Pares& p) {
  string s;
  for (auto& x : p) {
    char buf[32];
    snprintf(buf, sizeof buf, "{%d,%d}", x.first, x.second);
    s += buf;
  }
  return s;
}
static void buildBlocks(int L, const Pares& prs, vector<Mask>& blk) {
  blk.clear();
  Mask used = 0;
  for (auto& p : prs) {
    blk.push_back((1u << p.first) | (1u << p.second));
    used |= blk.back();
  }
  for (int x = 0; x < L; x++)
    if (!(used >> x & 1)) blk.push_back(1u << x);
}
static const uint32_t FA[14] = {1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800, 39916800, 479001600, 0};

struct Win {
  int c;
  Pares mid, top;
  vector<Mask> blkB, blkE;
  int nbB, nbE;
  vector<uint8_t> live;
};
static void setupWin(Win& W) {
  buildBlocks(W.c - 1, W.mid, W.blkB);
  buildBlocks(W.c, W.top, W.blkE);
  W.nbB = W.blkB.size();
  W.nbE = W.blkE.size();
  W.live.assign(FA[W.nbB], 0);
}
static uint32_t rankOrd(const int* ord, int nb) {
  uint32_t r = 0;
  unsigned usedm = 0;
  for (int i = 0; i < nb; i++) {
    int b = ord[i];
    int smaller = pc(((1u << b) - 1) & ~usedm);
    r += smaller * FA[nb - 1 - i];
    usedm |= 1u << b;
  }
  return r;
}
static bool liveB(Win& W, const int* ord) {
  uint32_t r = rankOrd(ord, W.nbB);
  uint8_t& st = W.live[r];
  if (st == 0) {
    Mask bl[16];
    for (int i = 0; i < W.nbB; i++) bl[i] = W.blkB[ord[i]];
    Orig O;
    makeOrig(bl, W.nbB, O);
    st = hasCont(O, W.blkE.data(), W.nbE, W.c - 1) ? 1 : 2;
  }
  return st == 1;
}
// Clasifica una disposición C de W_{c-2} (bloques): 0 muerta, 1 falla, 2 con cadena.
static int classifyBlocks(Win& W, const Mask* bl, int nbk) {
  Orig O;
  makeOrig(bl, nbk, O);
  bool any = false, chain = false;
  auto f = [&](const int* o) -> bool {
    any = true;
    if (liveB(W, o)) {
      chain = true;
      return true;
    }
    return false;
  };
  enumConts(O, W.blkB.data(), W.nbB, W.c - 2, f);
  return chain ? 2 : (any ? 1 : 0);
}
static int classify(Win& W, const int* Cl, int m) {
  Mask bl[16];
  for (int i = 0; i < m; i++) bl[i] = 1u << Cl[i];
  return classifyBlocks(W, bl, m);
}

// Ventanas finales compatibles con i parejas en W_{c-1} y j en W_c.
static vector<Win> ventanas(int c, int i, int j, bool soloFinales = true) {
  vector<Pares> M, T;
  genMatch(c - 1, i, M);
  genMatch(c, j, T);
  vector<Win> out;
  for (auto& mid : M)
    for (auto& top : T) {
      if (!compat(mid, top, c)) continue;
      if (soloFinales && !esFinal(mid, top, c)) continue;
      Win W;
      W.c = c;
      W.mid = mid;
      W.top = top;
      out.push_back(W);
    }
  return out;
}

// ------------------------------------------------------------------
// Fuerza bruta literal: todas las disposiciones de una palabra.
// ------------------------------------------------------------------
static void allDisp(const vector<Mask>& blk, vector<vector<Mask>>& out) {
  vector<int> idx(blk.size());
  for (size_t i = 0; i < blk.size(); i++) idx[i] = i;
  do {
    vector<Mask> d;
    for (int x : idx) d.push_back(blk[x]);
    out.push_back(d);
  } while (next_permutation(idx.begin(), idx.end()));
}
static vector<Mask> listaBloques(const vector<int>& C) {
  vector<Mask> d;
  for (int x : C) d.push_back(1u << x);
  return d;
}
// Devuelve: continuaciones de C (literal), y si alguna tiene continuación en W_c (literal).
struct LitRes {
  long conts;
  long vivas;
};
static LitRes literalChain(const vector<Mask>& Cd, const vector<vector<Mask>>& Bs, const vector<vector<Mask>>& Es, int c) {
  LitRes r = {0, 0};
  for (auto& B : Bs) {
    if (!transLit(Cd, B, c - 2)) continue;
    r.conts++;
    for (auto& E : Es)
      if (transLit(B, E, c - 1)) {
        r.vivas++;
        break;
      }
  }
  return r;
}

static double cpu() { return (double)clock() / CLOCKS_PER_SEC; }
static void sec(const char* s) {
  printf("\n== %s ==\n", s);
  fflush(stdout);
}
static void lap(const char* s, double t0) {
  printf("[tiempo de procesador: %s %.1f s]\n", s, cpu() - t0);
  fflush(stdout);
}

static vector<int> parseLista(const char* s) {
  vector<int> v;
  for (const char* p = s; *p; p++)
    if (*p >= '0' && *p <= '9') v.push_back(*p - '0');
  return v;
}

// Cuenta y clasifica todas las listas de una ventana.
struct CuentaVent {
  long fallas, cerradas, muertas;
};
static CuentaVent contarVentana(Win& W) {
  setupWin(W);
  int m = W.c - 2;
  vector<int> C(m);
  for (int i = 0; i < m; i++) C[i] = i;
  CuentaVent r = {0, 0, 0};
  do {
    int k = classify(W, C.data(), m);
    if (k == 0) r.muertas++, r.cerradas++;
    if (k == 1) r.fallas++, r.cerradas++;
  } while (next_permutation(C.begin(), C.end()));
  return r;
}

// ==================================================================
// Parte base: controles del motor.
// ==================================================================
static void parteBase() {
  double t0 = cpu();
  sec("base.1 Orden de Gale: forma de umbrales contra forma letra a letra");
  {
    long pares = 0, dif = 0;
    for (Mask X = 0; X < 1024; X++)
      for (Mask Y = 0; Y < 1024; Y++) {
        if (pc(X) != pc(Y)) continue;
        pares++;
        if (leq(X, Y) != leqLit(X, Y)) dif++;
      }
    printf("letras 0..9, pares de igual tamaño: %ld, discrepancias: %ld\n", pares, dif);
  }
  sec("base.2 Motor contra definición literal, listas de c=8 en ventanas (i,4) e (i,3)");
  {
    long casos = 0, difCont = 0, difCad = 0, contTot = 0;
    for (int i = 1; i <= 3; i++)
      for (int j = 3; j <= 4; j++) {
        vector<Win> V = ventanas(8, i, j);
        // muestra determinista: una de cada 37 ventanas
        for (size_t w = 0; w < V.size(); w += 37) {
          Win& W = V[w];
          setupWin(W);
          vector<vector<Mask>> Bs, Es;
          allDisp(W.blkB, Bs);
          allDisp(W.blkE, Es);
          vector<int> C(6);
          for (int x = 0; x < 6; x++) C[x] = x;
          int cnt = 0;
          do {
            if ((cnt++) % 7) continue;
            casos++;
            vector<Mask> Cd = listaBloques(C);
            // continuaciones por el motor
            Orig O;
            makeOrig(Cd.data(), 6, O);
            set<vector<Mask>> motor;
            auto f = [&](const int* o) -> bool {
              vector<Mask> b;
              for (int q = 0; q < W.nbB; q++) b.push_back(W.blkB[o[q]]);
              motor.insert(b);
              return false;
            };
            enumConts(O, W.blkB.data(), W.nbB, 6, f);
            set<vector<Mask>> lit;
            for (auto& B : Bs)
              if (transLit(Cd, B, 6)) lit.insert(B);
            contTot += lit.size();
            if (lit != motor) difCont++;
            LitRes lr = literalChain(Cd, Bs, Es, 8);
            int k = classify(W, C.data(), 6);
            int kl = lr.vivas ? 2 : (lr.conts ? 1 : 0);
            if (k != kl) difCad++;
          } while (next_permutation(C.begin(), C.end()));
        }
      }
    printf("listas: %ld, continuaciones literales: %ld, discrepancias de continuaciones: %ld, de clase: %ld\n", casos,
           contTot, difCont, difCad);
  }
  sec("base.3 Cifras publicadas: Dos parejas en el medio, §2 (ventanas (2,3) y (3,3))");
  {
    int filas[5][2] = {{2, 6}, {2, 7}, {2, 8}, {3, 7}, {3, 8}};
    for (auto& f : filas) {
      int i = f[0], c = f[1];
      vector<Win> V = ventanas(c, i, 3);
      long conF = 0, fallas = 0, conC = 0, cerr = 0;
      for (auto& W : V) {
        CuentaVent r = contarVentana(W);
        if (r.fallas) conF++;
        if (r.cerradas) conC++;
        fallas += r.fallas;
        cerr += r.cerradas;
      }
      printf("i=%d c=%d: ventanas %zu, con falla %ld, fallas %ld, con cerradas %ld, cerradas %ld\n", i, c, V.size(), conF,
             fallas, conC, cerr);
    }
  }
  sec("base.4 Cifras publicadas: La cima en tres ternas, §5.3 (una pareja, tres cruzadas)");
  {
    long tv = 0, tc = 0, tl = 0;
    for (int c = 6; c <= 10; c++) {
      vector<Win> V = ventanas(c, 1, 3);
      long nv = 0, nc = 0, nl = 0;
      for (auto& W : V) {
        if (tipo(W.top) != "000") continue;
        nv++;
        CuentaVent r = contarVentana(W);
        if (r.cerradas) nc++;
        nl += r.cerradas;
      }
      printf("c=%d: ventanas cruzadas %ld, con cerradas %ld, cerradas %ld\n", c, nv, nc, nl);
      tv += nv;
      tc += nc;
      tl += nl;
    }
    printf("total: ventanas %ld, con cerradas %ld, cerradas %ld\n", tv, tc, tl);
  }
  lap("base", t0);
}

// ==================================================================
// Parte lemas: Lema de anclaje, anclaje doble y corolarios, por fuerza bruta.
// ==================================================================
// Para cada lista C y cada B con C->B (literal), revisa el Lema de anclaje.
static void anclajeLiteral(int c, const Pares& mid, long& pares, long& viol) {
  int p = c - 3, n = c - 2, m = c - 2;
  vector<Mask> blkB;
  buildBlocks(c - 1, mid, blkB);
  vector<vector<Mask>> Bs;
  allDisp(blkB, Bs);
  Mask pn = (1u << p) | (1u << n);
  vector<int> C(m);
  for (int i = 0; i < m; i++) C[i] = i;
  do {
    vector<Mask> Cd = listaBloques(C);
    int r = 0;
    for (int i = 0; i < m; i++)
      if (C[i] == p) r = i + 1;
    Mask Cr1 = 0;
    for (int i = 0; i < r - 1; i++) Cr1 |= 1u << C[i];
    for (auto& B : Bs) {
      if (!transLit(Cd, B, n)) continue;
      pares++;
      Mask V = 0;
      int h = 0;
      for (Mask b : B) {
        if (b == pn) break;
        V |= b;
        h += pc(b);
      }
      if (h + 1 != r || V != Cr1) viol++;
    }
  } while (next_permutation(C.begin(), C.end()));
}
// Anclaje doble, literal. Cuenta pares, formas y violaciones.
static void anclajeDobleLiteral(int c, const Pares& mid, long& pares, long& viol, long& formaN, long& inversion) {
  int p = c - 4, q = c - 3, n = c - 2, m = c - 2;
  vector<Mask> blkB;
  buildBlocks(c - 1, mid, blkB);
  vector<vector<Mask>> Bs;
  allDisp(blkB, Bs);
  Mask pq = (1u << p) | (1u << q);
  vector<int> C(m);
  for (int i = 0; i < m; i++) C[i] = i;
  do {
    vector<Mask> Cd = listaBloques(C);
    int r1 = 0, r2 = 0, x = -1;
    for (int i = 0; i < m; i++)
      if (C[i] == p || C[i] == q) {
        if (!r1) {
          r1 = i + 1;
          x = C[i];
        } else
          r2 = i + 1;
      }
    for (auto& B : Bs) {
      if (!transLit(Cd, B, n)) continue;
      pares++;
      Mask V = 0;
      int h = 0;
      for (Mask b : B) {
        if (b == pq) break;
        V |= b;
        h += pc(b);
      }
      bool nIn = V >> n & 1;
      bool ok;
      if (!nIn) {
        Mask Cp = 0;
        for (int i = 0; i < r1 - 1; i++) Cp |= 1u << C[i];
        ok = (h + 1 == r1) && V == Cp;
      } else {
        formaN++;
        Mask Cp = 0;
        for (int i = 0; i < r2 - 1; i++) Cp |= 1u << C[i];
        Cp = (Cp & ~(1u << x)) | (1u << n);
        ok = (h + 1 == r2) && V == Cp;
      }
      if (!ok) viol++;
      // inversión: la inversa es transición y cambia la forma
      vector<Mask> Ci(Cd.rbegin(), Cd.rend()), Bi(B.rbegin(), B.rend());
      if (transLit(Ci, Bi, n)) {
        Mask Vi = 0;
        for (Mask b : Bi) {
          if (b == pq) break;
          Vi |= b;
        }
        if (((Vi >> n) & 1) != (nIn ? 0u : 1u)) inversion++;
      } else
        inversion++;
    }
  } while (next_permutation(C.begin(), C.end()));
}

static void parteLemas() {
  double t0 = cpu();
  sec("lemas.1 Lema de anclaje, fuerza bruta literal");
  for (int c = 6; c <= 9; c++) {
    long pares = 0, viol = 0;
    Pares mid = {{c - 3, c - 2}};
    anclajeLiteral(c, mid, pares, viol);
    printf("c=%d, W_%d = {%d,%d}: pares C->B %ld, violaciones %ld\n", c, c - 1, c - 3, c - 2, pares, viol);
  }
  for (int c = 7; c <= 9; c++) {
    long pt = 0, vt = 0;
    int palabras = 0;
    for (int a = 0; a <= c - 2; a++)
      for (int b = a + 1; b <= c - 2; b++) {
        if (a == c - 3 || b == c - 3 || a == c - 2 || b == c - 2) continue;
        Pares mid = {{c - 3, c - 2}, {a, b}};
        sort(mid.begin(), mid.end());
        long pares = 0, viol = 0;
        anclajeLiteral(c, mid, pares, viol);
        pt += pares;
        vt += viol;
        palabras++;
      }
    printf("c=%d, {%d,%d} y otra pareja: %d palabras, pares C->B %ld, violaciones %ld\n", c, c - 3, c - 2, palabras, pt, vt);
  }
  lap("lemas.1", t0);

  sec("lemas.2 Lema de anclaje doble, fuerza bruta literal");
  for (int c = 6; c <= 9; c++) {
    long pares = 0, viol = 0, fN = 0, inv = 0;
    Pares mid = {{c - 4, c - 3}};
    anclajeDobleLiteral(c, mid, pares, viol, fN, inv);
    printf("c=%d, W_%d = {%d,%d}: pares %ld, con n en V %ld, violaciones %ld, fallas de la inversión %ld\n", c, c - 1, c - 4,
           c - 3, pares, fN, viol, inv);
  }
  for (int c = 7; c <= 8; c++) {
    long pt = 0, vt = 0, ft = 0, it = 0;
    int palabras = 0;
    for (int a = 0; a <= c - 2; a++)
      for (int b = a + 1; b <= c - 2; b++) {
        if (a == c - 4 || b == c - 4 || a == c - 3 || b == c - 3) continue;
        Pares mid = {{c - 4, c - 3}, {a, b}};
        sort(mid.begin(), mid.end());
        long pares = 0, viol = 0, fN = 0, inv = 0;
        anclajeDobleLiteral(c, mid, pares, viol, fN, inv);
        pt += pares;
        vt += viol;
        ft += fN;
        it += inv;
        palabras++;
      }
    printf("c=%d, {%d,%d} y otra pareja (también con n): %d palabras, pares %ld, con n en V %ld, violaciones %ld, inversión %ld\n",
           c, c - 4, c - 3, palabras, pt, ft, vt, it);
  }
  lap("lemas.2", t0);

  sec("lemas.3 Corolario A (2) y B* (§5.2): toda X[p n]Y y B* son continuaciones, literal");
  for (int c = 6; c <= 11; c++) {
    int p = c - 3, n = c - 2;
    long casos = 0, fallan = 0, bstar = 0, bstarF = 0;
    int L = c - 3;  // letras 0..c-4
    for (Mask T = 0; T < (1u << L); T++) {
      vector<int> t, tp;
      for (int x = 0; x < L; x++) (T >> x & 1 ? t : tp).push_back(x);
      // C° = T creciente, p, T' decreciente
      vector<int> Co = t;
      Co.push_back(p);
      for (int i = tp.size() - 1; i >= 0; i--) Co.push_back(tp[i]);
      vector<Mask> Cd = listaBloques(Co);
      vector<int> X = t, Y = tp;
      do {
        do {
          vector<Mask> B;
          for (int x : X) B.push_back(1u << x);
          B.push_back((1u << p) | (1u << n));
          for (int y : Y) B.push_back(1u << y);
          casos++;
          if (!transLit(Cd, B, n)) fallan++;
        } while (next_permutation(Y.begin(), Y.end()));
      } while (next_permutation(X.begin(), X.end()));
      // B* = T decreciente [p n] T' creciente: continuación de toda lista T p T'
      vector<Mask> Bs;
      for (int i = t.size() - 1; i >= 0; i--) Bs.push_back(1u << t[i]);
      Bs.push_back((1u << p) | (1u << n));
      for (int y : tp) Bs.push_back(1u << y);
      if (c <= 10) {
        vector<int> X2 = t, Y2 = tp;
        do {
          do {
            vector<int> Cl = X2;
            Cl.push_back(p);
            for (int y : Y2) Cl.push_back(y);
            bstar++;
            if (!transLit(listaBloques(Cl), Bs, n)) bstarF++;
          } while (next_permutation(Y2.begin(), Y2.end()));
        } while (next_permutation(X2.begin(), X2.end()));
      }
    }
    printf("c=%d: pares (C°, X[p n]Y) %ld, no son transición %ld; listas T p T' con B* %ld, sin transición %ld\n", c, casos, fallan,
           bstar, bstarF);
  }
  lap("lemas.3", t0);

  sec("lemas.4 Corolario B (2): toda X[p q]Y es continuación de las dos C°°, literal");
  for (int c = 7; c <= 10; c++) {
    int p = c - 4, q = c - 3, n = c - 2;
    long casos = 0, fallan = 0;
    int L = c - 4;  // letras 0..c-5
    for (Mask T = 0; T < (1u << L); T++) {
      vector<int> t, tp;
      for (int x = 0; x < L; x++) (T >> x & 1 ? t : tp).push_back(x);
      for (int ordxy = 0; ordxy < 2; ordxy++) {
        vector<int> Co = t;
        Co.push_back(ordxy ? q : p);
        Co.push_back(ordxy ? p : q);
        for (int i = tp.size() - 1; i >= 0; i--) Co.push_back(tp[i]);
        vector<Mask> Cd = listaBloques(Co);
        for (int conN = 0; conN < 2; conN++) {
          vector<int> X = t, Y = tp;
          if (conN)
            X.push_back(n);
          else
            Y.push_back(n);
          sort(X.begin(), X.end());
          sort(Y.begin(), Y.end());
          do {
            do {
              vector<Mask> B;
              for (int x : X) B.push_back(1u << x);
              B.push_back((1u << p) | (1u << q));
              for (int y : Y) B.push_back(1u << y);
              casos++;
              if (!transLit(Cd, B, n)) fallan++;
            } while (next_permutation(Y.begin(), Y.end()));
          } while (next_permutation(X.begin(), X.end()));
        }
      }
    }
    printf("c=%d: pares (C°°, X[p q]Y) %ld, no son transición %ld\n", c, casos, fallan);
  }
  lap("lemas.4", t0);

  sec("lemas.5 Lemas de anclaje con el motor (validado en base.2), fuera del alcance de la nota");
  {
    // c=10 con la sola pareja {7,8}, c=9 con {6,7} y otra pareja; anclaje doble c=10 sola.
    auto revisar = [&](int c, const Pares& mid, bool doble, long& pares, long& viol) {
      int m = c - 2, n = c - 2;
      vector<Mask> blkB;
      buildBlocks(c - 1, mid, blkB);
      int p = doble ? c - 4 : c - 3, q = c - 3;
      Mask par = doble ? ((1u << p) | (1u << q)) : ((1u << p) | (1u << n));
      vector<int> C(m);
      for (int i = 0; i < m; i++) C[i] = i;
      do {
        Mask bl[16];
        for (int i = 0; i < m; i++) bl[i] = 1u << C[i];
        Orig O;
        makeOrig(bl, m, O);
        int r1 = 0, r2 = 0, x = -1;
        for (int i = 0; i < m; i++)
          if (C[i] == p || (doble && C[i] == q)) {
            if (!r1) {
              r1 = i + 1;
              x = C[i];
            } else
              r2 = i + 1;
          }
        auto f = [&](const int* o) -> bool {
          pares++;
          Mask V = 0;
          int h = 0;
          for (int i = 0; i < (int)blkB.size(); i++) {
            Mask b = blkB[o[i]];
            if (b == par) break;
            V |= b;
            h += pc(b);
          }
          bool ok;
          if (!doble) {
            Mask Cp = 0;
            for (int i = 0; i < r1 - 1; i++) Cp |= 1u << C[i];
            ok = (h + 1 == r1) && V == Cp;
          } else if (!(V >> n & 1)) {
            Mask Cp = 0;
            for (int i = 0; i < r1 - 1; i++) Cp |= 1u << C[i];
            ok = (h + 1 == r1) && V == Cp;
          } else {
            Mask Cp = 0;
            for (int i = 0; i < r2 - 1; i++) Cp |= 1u << C[i];
            Cp = (Cp & ~(1u << x)) | (1u << n);
            ok = (h + 1 == r2) && V == Cp;
          }
          if (!ok) viol++;
          return false;
        };
        enumConts(O, blkB.data(), blkB.size(), n, f);
      } while (next_permutation(C.begin(), C.end()));
    };
    long pa = 0, vi = 0;
    revisar(10, Pares{{7, 8}}, false, pa, vi);
    printf("anclaje, c=10, {7,8}: pares %ld, violaciones %ld\n", pa, vi);
    pa = vi = 0;
    int pal = 0;
    for (int a = 0; a <= 5; a++)
      for (int b = a + 1; b <= 5; b++) {
        Pares mid = {{a, b}, {6, 7}};
        revisar(9, mid, false, pa, vi);
        pal++;
      }
    printf("anclaje, c=9, {6,7} y otra pareja: %d palabras, pares %ld, violaciones %ld\n", pal, pa, vi);
    pa = vi = 0;
    revisar(10, Pares{{6, 7}}, true, pa, vi);
    printf("anclaje doble, c=10, {6,7}: pares %ld, violaciones %ld\n", pa, vi);
    pa = vi = 0;
    pal = 0;
    for (int a = 0; a <= 7; a++)
      for (int b = a + 1; b <= 7; b++) {
        if (a == 5 || b == 5 || a == 6 || b == 6) continue;
        Pares mid = {{a, b}, {5, 6}};
        sort(mid.begin(), mid.end());
        revisar(9, mid, true, pa, vi);
        pal++;
      }
    printf("anclaje doble, c=9, {5,6} y otra pareja (también con n): %d palabras, pares %ld, violaciones %ld\n", pal, pa, vi);
  }
  lap("lemas", t0);
}

// ==================================================================
// Parte cuentas: §4.2, tipos, §5.1, §5.3, §5.4.
// ==================================================================
struct Res42 {
  long vent, conF, fallas, cerr;
  map<string, pair<long, long>> porTipo;
  map<string, pair<long, long>> porPar;
};
static Res42 contar42(int c, int i, bool contarCerradas, vector<Win>* conFalla = nullptr) {
  vector<Win> V = ventanas(c, i, 4);
  Res42 R;
  R.vent = V.size();
  R.conF = R.fallas = R.cerr = 0;
  for (auto& W : V) {
    setupWin(W);
    int m = c - 2;
    vector<int> C(m);
    for (int x = 0; x < m; x++) C[x] = x;
    long f = 0, cl = 0;
    do {
      int k = classify(W, C.data(), m);
      if (k == 1) f++;
      if (k != 2) cl++;
    } while (next_permutation(C.begin(), C.end()));
    string tp = tipo(W.top);
    string pr = strPares(W.mid);
    R.porTipo[tp].second++;
    if (i == 1) R.porPar[pr].second++;
    if (f) {
      R.conF++;
      R.porTipo[tp].first++;
      if (i == 1) R.porPar[pr].first++;
      if (conFalla) conFalla->push_back(W);
    }
    R.fallas += f;
    R.cerr += cl;
    W.live.clear();
    W.live.shrink_to_fit();
  }
  (void)contarCerradas;
  return R;
}
static void imprimir42(int c, int i, Res42& R) {
  printf("i=%d c=%d: ventanas %ld, con falla %ld, fallas %ld, listas cerradas %ld\n", i, c, R.vent, R.conF, R.fallas, R.cerr);
  printf("  por tipo (con falla/ventanas):");
  for (auto& x : R.porTipo) printf(" %s %ld/%ld;", x.first.c_str(), x.second.first, x.second.second);
  printf("\n");
  if (i == 1) {
    printf("  por pareja de W_%d, solo con falla:", c - 1);
    for (auto& x : R.porPar)
      if (x.second.first) printf(" %s %ld/%ld;", x.first.c_str(), x.second.first, x.second.second);
    printf("\n");
  }
  fflush(stdout);
}

// Ventana con una letra genérica agregada en la posición z (rótulos >= z suben uno).
static Win agregarGenerica(const Win& W, int z) {
  Win X;
  X.c = W.c + 1;
  auto sh = [&](int a) { return a >= z ? a + 1 : a; };
  for (auto& p : W.mid) X.mid.push_back({sh(p.first), sh(p.second)});
  for (auto& p : W.top) X.top.push_back({sh(p.first), sh(p.second)});
  return X;
}
static bool tieneFalla(Win& W) {
  setupWin(W);
  int m = W.c - 2;
  vector<int> C(m);
  for (int x = 0; x < m; x++) C[x] = x;
  do {
    if (classify(W, C.data(), m) == 1) return true;
  } while (next_permutation(C.begin(), C.end()));
  return false;
}

static void parteCuentas() {
  double t0 = cpu();
  sec("cuentas.1 §4.2 Ventanas finales (i,4) con c=8");
  vector<Win> conF[4];
  for (int i = 1; i <= 3; i++) {
    Res42 R = contar42(8, i, true, &conF[i]);
    imprimir42(8, i, R);
  }
  lap("c=8", t0);
  sec("cuentas.2 §4.2 Ventanas finales (4,4) con c=9");
  {
    Res42 R = contar42(9, 4, false);
    imprimir42(9, 4, R);
    // la letra g suelta en W_9
    vector<Win> V = ventanas(9, 4, 4);
    long gEmparejada = 0;
    for (auto& W : V)
      if (letrasDe(W.top) >> 8 & 1) gEmparejada++;
    printf("  ventanas (4,4), c=9, con g=8 en una pareja de W_9: %ld\n", gEmparejada);
  }
  lap("c=9, i=4", t0);
  sec("cuentas.3 §4.2 Ventanas finales (1,4) con c=9");
  {
    Res42 R = contar42(9, 1, false);
    imprimir42(9, 1, R);
  }
  lap("c=9, i=1", t0);

  sec("cuentas.4 §5.1 «Cuatro a tres» con c=8");
  for (int i = 1; i <= 3; i++) {
    long fallas = 0, sinPar = 0, ventSin = 0;
    for (auto& W0 : conF[i]) {
      Win W = W0;
      setupWin(W);
      Win R4[4];
      for (int k = 0; k < 4; k++) {
        R4[k].c = 8;
        R4[k].mid = W.mid;
        for (int t = 0; t < 4; t++)
          if (t != k) R4[k].top.push_back(W.top[t]);
        setupWin(R4[k]);
      }
      vector<int> C(6);
      for (int x = 0; x < 6; x++) C[x] = x;
      long s = 0;
      do {
        if (classify(W, C.data(), 6) != 1) continue;
        fallas++;
        bool alguna = false;
        for (int k = 0; k < 4 && !alguna; k++)
          if (classify(R4[k], C.data(), 6) == 1) alguna = true;
        if (!alguna) s++;
      } while (next_permutation(C.begin(), C.end()));
      sinPar += s;
      if (s) ventSin++;
    }
    printf("i=%d: fallas %ld, fallas sin pareja que quitar %ld, en %ld ventanas\n", i, fallas, sinPar, ventSin);
  }
  lap("cuatro a tres", t0);

  sec("cuentas.5 §5.4 Letra genérica agregada a las ventanas con falla de c=8");
  for (int i : {1, 3}) {
    long abajo = 0, enc3 = 0;
    for (auto& W : conF[i]) {
      Win A = agregarGenerica(W, 0);
      if (tieneFalla(A)) abajo++;
      Win B = agregarGenerica(W, 6);  // queda justo debajo de n'=7
      if (tieneFalla(B)) enc3++;
    }
    printf("i=%d: ventanas con falla %zu; genérica abajo: conservan falla %ld; genérica en c-3: %ld\n", i, conF[i].size(), abajo,
           enc3);
  }
  // Extensión del revisor: todas las posiciones de la genérica, i=1
  {
    printf("extensión, i=1, ventanas que conservan falla según la posición z de la genérica:");
    for (int z = 0; z <= 6; z++) {
      long k = 0;
      for (auto& W : conF[1]) {
        Win A = agregarGenerica(W, z);
        if (tieneFalla(A)) k++;
      }
      printf(" z=%d: %ld;", z, k);
    }
    printf("\n");
  }
  lap("cuentas", t0);
}

// ==================================================================
// Parte ancladas: §3.4 (Corolario A), §5.2 (B*).
// ==================================================================
static void parteAncladas(int cmax) {
  double t0 = cpu();
  sec("ancladas.1 §3.4 y §5.2: ventanas finales con W_{c-1} = {c-3,c-2}");
  for (int c = 8; c <= cmax; c++) {
    int p = c - 3, n = c - 2, m = c - 2, L = c - 3;
    vector<Pares> T4;
    genMatch(c, 4, T4);
    long nv = 0, conCerr = 0, partCerr = 0, sumaPred = 0, cerrMotor = 0, indepFalla = 0, enContra = 0, muertas = 0;
    long fallasTot = 0;
    set<int> tam;
    bool full = (c <= 10);
    for (auto& top : T4) {
      Pares mid = {{p, n}};
      if (!compat(mid, top, c) || !esFinal(mid, top, c)) continue;
      nv++;
      Win W;
      W.c = c;
      W.mid = mid;
      W.top = top;
      setupWin(W);
      // cierre de C° por partición (búsqueda directa de cadena)
      vector<char> cerrPart(1u << L, 0);
      bool alguna = false;
      for (Mask T = 0; T < (1u << L); T++) {
        vector<int> t, tp;
        for (int x = 0; x < L; x++) (T >> x & 1 ? t : tp).push_back(x);
        vector<int> Co = t;
        Co.push_back(p);
        for (int i = tp.size() - 1; i >= 0; i--) Co.push_back(tp[i]);
        int k = classify(W, Co.data(), m);
        if (k == 0) muertas++;
        if (k != 2) {
          cerrPart[T] = 1;
          partCerr++;
          alguna = true;
          tam.insert(t.size());
          sumaPred += (long)FA[t.size()] * FA[tp.size()];
        }
        // §5.2: B* = T↓ [p n] T'↑ ; ¿alguna X[p n]Y viva y B* muerta?
        if (c <= 10) {
          int ordB[16], d = 0;
          // construir orden de bloques de B*
          auto idxDe = [&](Mask b) {
            for (int q = 0; q < W.nbB; q++)
              if (W.blkB[q] == b) return q;
            return -1;
          };
          for (int i = t.size() - 1; i >= 0; i--) ordB[d++] = idxDe(1u << t[i]);
          ordB[d++] = idxDe((1u << p) | (1u << n));
          for (int y : tp) ordB[d++] = idxDe(1u << y);
          bool bstarViva = liveB(W, ordB);
          if (!bstarViva) {
            // ¿alguna X[p n]Y viva?
            bool hay = false;
            vector<int> X = t, Y = tp;
            do {
              do {
                int o[16], e = 0;
                for (int x : X) o[e++] = idxDe(1u << x);
                o[e++] = idxDe((1u << p) | (1u << n));
                for (int y : Y) o[e++] = idxDe(1u << y);
                if (liveB(W, o)) hay = true;
              } while (!hay && next_permutation(Y.begin(), Y.end()));
            } while (!hay && next_permutation(X.begin(), X.end()));
            if (hay) enContra++;
          }
        }
      }
      if (alguna) conCerr++;
      if (full) {
        // todas las listas: cerradas del motor y la independencia del orden
        vector<int> C(m);
        for (int x = 0; x < m; x++) C[x] = x;
        do {
          int k = classify(W, C.data(), m);
          if (k == 1) fallasTot++;
          Mask T = 0;
          for (int i = 0; i < m && C[i] != p; i++) T |= 1u << C[i];
          bool cl = (k != 2);
          if (cl) cerrMotor++;
          if (cl != (bool)cerrPart[T]) indepFalla++;
        } while (next_permutation(C.begin(), C.end()));
      }
      W.live.clear();
      W.live.shrink_to_fit();
    }
    printf("c=%d: ventanas %ld, con partición cerrada %ld, particiones cerradas %ld, suma predicha %ld", c, nv, conCerr, partCerr,
           sumaPred);
    if (full) printf(", cerradas del motor %ld, fallas %ld, listas contra la independencia %ld", cerrMotor, fallasTot, indepFalla);
    printf(", C° muertas %ld\n  tamaños de T:", muertas);
    for (int s : tam) printf(" %d", s);
    if (c <= 10) printf("\n  §5.2 particiones en contra (alguna X[p n]Y viva, B* muerta): %ld", enContra);
    printf("\n");
    lap("c", t0);
  }
}

// ==================================================================
// Parte doble: §3.6 (Corolario B), c=10, W_9 = {6,7}.
// ==================================================================
static void parteDoble() {
  double t0 = cpu();
  sec("doble.1 §3.6: c=10, W_9 = {6,7}, ventanas finales");
  int c = 10, p = 6, q = 7, m = 8, L = 6;
  vector<Pares> T4;
  genMatch(c, 4, T4);
  long nv = 0, conFalla = 0, conCoo = 0, sumaPred = 0, cerrVecinas = 0, cerrTot = 0, fallasTot = 0, contraIndep = 0;
  for (auto& top : T4) {
    Pares mid = {{p, q}};
    if (!compat(mid, top, c) || !esFinal(mid, top, c)) continue;
    nv++;
    Win W;
    W.c = c;
    W.mid = mid;
    W.top = top;
    setupWin(W);
    vector<char> cerrPart(1u << L, 0);
    bool alguna = false;
    long pred = 0;
    for (Mask T = 0; T < (1u << L); T++) {
      vector<int> t, tp;
      for (int x = 0; x < L; x++) (T >> x & 1 ? t : tp).push_back(x);
      int k2[2];
      for (int o = 0; o < 2; o++) {
        vector<int> Co = t;
        Co.push_back(o ? q : p);
        Co.push_back(o ? p : q);
        for (int i = tp.size() - 1; i >= 0; i--) Co.push_back(tp[i]);
        k2[o] = classify(W, Co.data(), m);
      }
      bool c0 = k2[0] != 2, c1 = k2[1] != 2;
      if (c0 != c1) contraIndep += 1000000;  // las dos C°° deben coincidir
      if (c0) {
        cerrPart[T] = 1;
        alguna = true;
        pred += 2L * FA[t.size()] * FA[tp.size()];
      }
    }
    // todas las listas
    vector<int> C(m);
    for (int x = 0; x < m; x++) C[x] = x;
    long cerr = 0, fallas = 0, vec = 0, vecSinPart = 0;
    do {
      int k = classify(W, C.data(), m);
      if (k == 2) continue;
      cerr++;
      if (k == 1) fallas++;
      int pp = 0, pq2 = 0;
      for (int i = 0; i < m; i++) {
        if (C[i] == p) pp = i;
        if (C[i] == q) pq2 = i;
      }
      if (abs(pp - pq2) == 1) {
        vec++;
        Mask T = 0;
        for (int i = 0; i < min(pp, pq2); i++) T |= 1u << C[i];
        if (!cerrPart[T]) vecSinPart++;
      }
    } while (next_permutation(C.begin(), C.end()));
    if (alguna) conCoo++;
    if (fallas) conFalla++;
    sumaPred += pred;
    cerrVecinas += vec;
    cerrTot += cerr;
    fallasTot += fallas;
    contraIndep += vecSinPart;
    if (fallas && !alguna)
      printf("  ventana con falla y sin C°° cerrada: W_10 = %s, cerradas %ld, fallas %ld, con 6 y 7 vecinas %ld\n",
             strPares(top).c_str(), cerr, fallas, vec);
    if (alguna && pred != vec) printf("  ventana %s: predicción %ld, vecinas cerradas %ld\n", strPares(top).c_str(), pred, vec);
    W.live.clear();
    W.live.shrink_to_fit();
  }
  printf("ventanas %ld, con falla %ld, con alguna C°° cerrada %ld, suma predicha %ld, cerradas con 6 y 7 vecinas %ld\n", nv,
         conFalla, conCoo, sumaPred, cerrVecinas);
  printf("cerradas en total %ld, fallas en total %ld, vecinas cerradas fuera de una partición cerrada (o C°° distintas) %ld\n",
         cerrTot, fallasTot, contraIndep);
  lap("doble", t0);
}

// ==================================================================
// Parte universales: §4.3.
// ==================================================================
static void parteUniversales(int i, int c) {
  double t0 = cpu();
  vector<Pares> M, T;
  genMatch(c - 1, i, M);
  genMatch(c, 4, T);
  long nv = 0, conFalla = 0, ningunaCont = 0;
  map<string, long> tiposF;
  set<string> palabrasF, palabrasN;
  map<string, long> ventPorPalabraN;
  string ejemplo;
  int m = c - 2;
  for (auto& mid : M) {
    for (auto& top : T) {
      if (!compat(mid, top, c) || !esFinal(mid, top, c)) continue;
      nv++;
      Win W;
      W.c = c;
      W.mid = mid;
      W.top = top;
      setupWin(W);
      bool cadena = false, algunaCont = false;
      for (int j = 0; j <= c - 3 && !cadena; j++) {
        int U[16], e = 0;
        for (int x = 0; x <= c - 4; x++) {
          if (e == j) U[e++] = c - 3;
          U[e++] = x;
        }
        if (e == j) U[e++] = c - 3;
        int k = classify(W, U, m);
        if (k == 2) cadena = true;
        if (k >= 1) algunaCont = true;
      }
      if (!cadena) {
        if (algunaCont) {
          conFalla++;
          tiposF[tipo(top)]++;
          palabrasF.insert(strPares(mid));
          if (ejemplo.empty()) ejemplo = strPares(mid) + " " + strPares(top);
        } else {
          ningunaCont++;
          palabrasN.insert(strPares(mid));
          ventPorPalabraN[strPares(mid)]++;
        }
      }
    }
  }
  printf("i=%d c=%d: ventanas %ld, sin cadena con alguna U_j falla %ld, sin cadena y ninguna U_j continúa %ld\n", i, c, nv, conFalla,
         ningunaCont);
  if (conFalla) {
    printf("  tipos (alguna U_j falla):");
    for (auto& x : tiposF) printf(" %s %ld;", x.first.c_str(), x.second);
    printf(" palabras W_%d: %zu; ejemplo %s\n", c - 1, palabrasF.size(), ejemplo.c_str());
  }
  if (ningunaCont && palabrasN.size() <= 40) {
    printf("  palabras W_%d sin continuación desde ninguna U_j: %zu:", c - 1, palabrasN.size());
    for (auto& x : ventPorPalabraN) printf(" %s (%ld)", x.first.c_str(), x.second);
    printf("\n");
  } else if (ningunaCont)
    printf("  palabras W_%d sin continuación desde ninguna U_j: %zu\n", c - 1, palabrasN.size());
  lap("universales", t0);
}

// ==================================================================
// Parte ejemplos: Proposiciones I⁺ y J⁺, contraejemplos, fuerza bruta literal.
// ==================================================================
static void literalLista(int c, const Pares& mid, const Pares& top, const vector<int>& C, const char* nombre,
                         double topeTrans = 4e7) {
  double t0 = cpu();
  vector<Mask> bB, bE;
  buildBlocks(c - 1, mid, bB);
  buildBlocks(c, top, bE);
  vector<vector<Mask>> Es;
  allDisp(bE, Es);
  vector<Mask> Cd = listaBloques(C);
  // continuaciones de C: literal, sobre todas las disposiciones de W_{c-1}
  vector<vector<Mask>> conts;
  vector<int> idx(bB.size());
  for (size_t i = 0; i < bB.size(); i++) idx[i] = i;
  long nB = 0;
  do {
    vector<Mask> B;
    for (int x : idx) B.push_back(bB[x]);
    nB++;
    if (transLit(Cd, B, c - 2)) conts.push_back(B);
  } while (next_permutation(idx.begin(), idx.end()));
  long vivas = 0;
  bool literalE = (double)conts.size() * Es.size() <= topeTrans;
  for (auto& B : conts) {
    if (literalE) {
      for (auto& E : Es)
        if (transLit(B, E, c - 1)) {
          vivas++;
          break;
        }
    } else {
      Orig O;
      makeOrig(B.data(), B.size(), O);
      if (hasCont(O, bE.data(), bE.size(), c - 1)) vivas++;
    }
  }
  printf("%s: c=%d, W_%d=%s, W_%d=%s, C=", nombre, c, c - 1, strPares(mid).c_str(), c, strPares(top).c_str());
  for (int x : C) printf("%d ", x);
  printf("| disposiciones B %ld, E %zu; continuaciones %zu (literal), con continuación en W_c %ld (%s) => %s\n", nB, Es.size(),
         conts.size(), vivas, literalE ? "literal" : "motor", (conts.size() && !vivas) ? "FALLA" : (vivas ? "tiene cadena" : "muerta"));
  lap("literal", t0);
}

static void parteEjemplos() {
  double t0 = cpu();
  sec("ejemplos.1 Proposición I⁺ con c=8, 9 y 10");
  for (int c = 8; c <= 10; c++) {
    int p = c - 3, n = c - 2, g = c - 1;
    long vent = 0, listas = 0, noFalla = 0;
    int L = c - 3;  // letras 0..c-4
    for (int w = 0; w < L; w++)
      for (int x = 0; x < L; x++)
        for (int y = 0; y < L; y++) {
          if (w == x || w == y || x == y) continue;
          for (int u = 0; u < L; u++)
            for (int v = u + 1; v < L; v++) {
              if (u == w || u == x || u == y || v == w || v == x || v == y) continue;
              vent++;
              if (c == 10 && vent % 40 != 1) continue;  // muestra con c=10
              Win W;
              W.c = c;
              W.mid = {{p, n}};
              W.top = {{min(w, p), max(w, p)}, {x, n}, {y, g}, {u, v}};
              sort(W.top.begin(), W.top.end());
              setupWin(W);
              vector<int> T;
              for (int z = 0; z < L; z++) T.push_back(z);
              do {
                for (int lado = 0; lado < 2; lado++) {
                  vector<int> C;
                  if (lado) C.push_back(p);
                  for (int z : T) C.push_back(z);
                  if (!lado) C.push_back(p);
                  listas++;
                  if (classify(W, C.data(), c - 2) != 1) noFalla++;
                }
              } while (next_permutation(T.begin(), T.end()));
            }
        }
    printf("c=%d: ventanas %ld%s, listas revisadas %ld, listas que no son falla %ld\n", c, vent,
           c == 10 ? " (se revisa una de cada 40)" : "", listas, noFalla);
  }
  lap("I+", t0);

  sec("ejemplos.2 Proposición J⁺ con c=8 y c=9");
  for (int c = 8; c <= 9; c++) {
    int y = c - 6, a = c - 5, b = c - 4, mm = c - 3, n = c - 2, g = c - 1;
    for (int u = 0; u < y; u++)
      for (int v = u + 1; v < y; v++)
        for (int forma = 0; forma < 2; forma++) {
          Win W;
          W.c = c;
          W.mid = forma ? Pares{{a, n}, {b, mm}} : Pares{{a, mm}, {b, n}};
          W.top = {{y, g}, {a, b}, {mm, n}, {u, v}};
          sort(W.mid.begin(), W.mid.end());
          sort(W.top.begin(), W.top.end());
          setupWin(W);
          int m = c - 2;
          vector<int> C(m);
          for (int x = 0; x < m; x++) C[x] = x;
          long hip = 0, hipFalla = 0, otrasCerr = 0, muertas = 0;
          do {
            // entre y, a, b, m: y no es la primera ni la última
            int pos[4], e = 0;
            for (int i = 0; i < m; i++)
              if (C[i] == y || C[i] == a || C[i] == b || C[i] == mm) pos[e++] = C[i];
            bool enHip = pos[0] != y && pos[3] != y;
            int k = classify(W, C.data(), m);
            if (k == 0) muertas++;
            if (enHip) {
              hip++;
              if (k == 1) hipFalla++;
            } else if (k != 2)
              otrasCerr++;
          } while (next_permutation(C.begin(), C.end()));
          if (c == 8 || (u == 0 && v == 1))
            printf("c=%d, W_%d=%s, W_%d=%s: listas de la hipótesis %ld, fallas entre ellas %ld, otras cerradas %ld, muertas %ld\n", c,
                   c - 1, strPares(W.mid).c_str(), c, strPares(W.top).c_str(), hip, hipFalla, otrasCerr, muertas);
          else
            printf("c=%d, {u,v}={%d,%d}, forma %d: hipótesis %ld, fallas %ld, otras cerradas %ld\n", c, u, v, forma, hip, hipFalla,
                   otrasCerr);
        }
  }
  lap("J+", t0);

  sec("ejemplos.3 Contraejemplo del §5.1, fuerza bruta literal");
  {
    int c = 8;
    Pares mid = {{3, 5}}, top = {{0, 5}, {1, 6}, {2, 7}, {3, 4}};
    vector<int> C = {0, 1, 2, 3, 4, 5};
    vector<Mask> bB, bE;
    buildBlocks(c - 1, mid, bB);
    vector<vector<Mask>> Bs;
    allDisp(bB, Bs);
    vector<Mask> Cd = listaBloques(C);
    vector<vector<Mask>> conts;
    for (auto& B : Bs)
      if (transLit(Cd, B, c - 2)) conts.push_back(B);
    printf("continuaciones de C: %zu\n", conts.size());
    for (int quitar = -1; quitar < 4; quitar++) {
      Pares t2;
      for (int k = 0; k < 4; k++)
        if (k != quitar) t2.push_back(top[k]);
      buildBlocks(c, t2, bE);
      vector<vector<Mask>> Es;
      allDisp(bE, Es);
      long siguen = 0;
      for (auto& B : conts)
        for (auto& E : Es)
          if (transLit(B, E, c - 1)) {
            siguen++;
            break;
          }
      printf("  W_8 = %s: continuaciones que siguen en W_8: %ld\n", strPares(t2).c_str(), siguen);
    }
  }
  lap("5.1", t0);

  sec("ejemplos.4 Fallas por fuerza bruta literal con c=10");
  literalLista(10, Pares{{6, 7}}, Pares{{0, 1}, {2, 6}, {3, 7}, {4, 5}}, parseLista("04623715"), "§3.6");
  literalLista(10, Pares{{6, 7}}, Pares{{0, 1}, {2, 7}, {3, 6}, {4, 5}}, parseLista("04623715"), "§3.6, la otra ventana");
  lap("ejemplos", t0);
}

// Busca fallas en ventanas finales (1,4) con c = 10, 11, 12 y las confirma por fuerza bruta literal.
static void parteFallasAltas() {
  double t0 = cpu();
  sec("altas.1 Una falla por c en ventanas finales (1,4), c = 10, 11 y 12");
  // c=10: W_9 = {7,8}. c=11: W_10 = {8,9}. c=12: W_11 = {8,9} (= {c-4, c-3}).
  struct Caso {
    int c;
    Pares mid;
    bool doble;
  };
  vector<Caso> casos = {{10, {{7, 8}}, false}, {11, {{8, 9}}, false}, {12, {{8, 9}}, true}};
  for (auto& K : casos) {
    int c = K.c, m = c - 2;
    vector<Pares> T4;
    genMatch(c, 4, T4);
    bool hallada = false;
    long ventRev = 0;
    for (auto& top : T4) {
      if (hallada) break;
      if (!compat(K.mid, top, c) || !esFinal(K.mid, top, c)) continue;
      ventRev++;
      Win W;
      W.c = c;
      W.mid = K.mid;
      W.top = top;
      setupWin(W);
      int L = K.doble ? c - 4 : c - 3;
      int p = K.doble ? c - 4 : c - 3, q = c - 3;
      for (Mask T = 0; T < (1u << L) && !hallada; T++) {
        vector<int> t, tp;
        for (int x = 0; x < L; x++) (T >> x & 1 ? t : tp).push_back(x);
        vector<int> C = t;
        C.push_back(p);
        if (K.doble) C.push_back(q);
        for (int i = tp.size() - 1; i >= 0; i--) C.push_back(tp[i]);
        if (classify(W, C.data(), m) != 1) continue;
        Mask bl[16];
        for (int i = 0; i < m; i++) bl[i] = 1u << C[i];
        Orig O;
        makeOrig(bl, m, O);
        long nc = 0;
        auto f = [&](const int*) -> bool {
          nc++;
          return false;
        };
        enumConts(O, W.blkB.data(), W.nbB, c - 2, f);
        hallada = true;
        printf("c=%d: falla por el motor en la ventana %ld recorrida; continuaciones %ld\n", c, ventRev, nc);
        literalLista(c, K.mid, top, C, "confirmación", 4e7);
      }
      W.live.clear();
      W.live.shrink_to_fit();
    }
    if (!hallada) printf("c=%d: no hallé una falla en esa familia\n", c);
  }
  lap("altas", t0);
}

// ==================================================================
// Parte n3: el caso final de una falla puede no ser una falla.
// ==================================================================
static void parteN3() {
  double t0 = cpu();
  sec("n3.1 Una falla cuyo caso final está muerto (genérica quitada)");
  long revisadas = 0;
  for (int i = 2; i <= 3; i++) {
    vector<Win> V = ventanas(8, i, 4);
    for (auto& W0 : V) {
      Win W = W0;
      setupWin(W);
      // listas muertas de la ventana final
      vector<vector<int>> muertas;
      vector<int> C(6);
      for (int x = 0; x < 6; x++) C[x] = x;
      do {
        if (classify(W, C.data(), 6) == 0) muertas.push_back(C);
      } while (next_permutation(C.begin(), C.end()));
      if (muertas.empty()) continue;
      for (int z = 0; z <= 6; z++) {
        Win X = agregarGenerica(W, z);
        setupWin(X);
        for (auto& D : muertas) {
          for (int pos = 0; pos <= 6; pos++) {
            vector<int> Cp;
            for (int k = 0; k < 6; k++) {
              if (k == pos) Cp.push_back(z);
              Cp.push_back(D[k] >= z ? D[k] + 1 : D[k]);
            }
            if (pos == 6) Cp.push_back(z);
            revisadas++;
            if (classify(X, Cp.data(), 7) == 1) {
              printf("hallado tras %ld pruebas: c=9, W_8=%s, W_9=%s, genérica %d, C=", revisadas, strPares(X.mid).c_str(),
                     strPares(X.top).c_str(), z);
              for (int x : Cp) printf("%d ", x);
              printf("| caso final c=8, W_7=%s, W_8=%s, C=", strPares(W.mid).c_str(), strPares(W.top).c_str());
              for (int x : D) printf("%d ", x);
              printf("(muerta)\n");
              literalLista(9, X.mid, X.top, Cp, "literal, c=9");
              literalLista(8, W.mid, W.top, D, "literal, caso final");
              lap("n3", t0);
              return;
            }
          }
        }
      }
    }
  }
  printf("no hallado, pruebas %ld\n", revisadas);
  lap("n3", t0);
}

// ==================================================================
// Parte minimos9: §4.1.
// ==================================================================
static void parteMinimos9(const char* ruta) {
  sec("minimos9.1 §4.1 Sistemas malos mínimos de 9 puntos");
  FILE* fp = fopen(ruta, "r");
  if (!fp) {
    printf("no pude abrir la lista\n");
    return;
  }
  char linea[1024];
  long n = 0;
  map<string, long> parejas87, tipo8, par6;
  long sinTerna9 = 0;
  while (fgets(linea, sizeof linea, fp)) {
    if (strncmp(linea, "MINIMO", 6)) continue;
    n++;
    Pares w[9];
    char* s = linea + 6;
    char* tok = strtok(s, " \n");
    while (tok) {
      int a = strtol((string(1, tok[0])).c_str(), 0, 16), b = strtol((string(1, tok[1])).c_str(), 0, 16),
          c = strtol((string(1, tok[2])).c_str(), 0, 16);
      int t[3] = {a, b, c};
      sort(t, t + 3);
      w[t[2]].push_back({t[0], t[1]});
      tok = strtok(0, " \n");
    }
    char buf[64];
    snprintf(buf, sizeof buf, "(%zu,%zu)", w[8].size(), w[7].size());
    parejas87[buf]++;
    sort(w[8].begin(), w[8].end());
    tipo8[tipo(w[8])]++;
    snprintf(buf, sizeof buf, "%zu", w[6].size());
    par6[buf]++;
  }
  fclose(fp);
  printf("sistemas %ld\n", n);
  printf("parejas de W_8 y de W_7:");
  for (auto& x : parejas87) printf(" %s %ld;", x.first.c_str(), x.second);
  printf("\ntipo de W_8:");
  for (auto& x : tipo8) printf(" %s %ld;", x.first.c_str(), x.second);
  printf("\nparejas de W_6:");
  for (auto& x : par6) printf(" %s %ld;", x.first.c_str(), x.second);
  printf("\n");
  (void)sinTerna9;
}

// ==================================================================
// Parte extra: datos del revisor fuera de lo que afirma la nota.
// ==================================================================
static void parteExtra() {
  double t0 = cpu();
  sec("extra.1 §5.4 a nivel de listas: genérica abajo, insertada en cada lugar de cada falla");
  for (int i : {1, 3}) {
    vector<Win> V = ventanas(8, i, 4);
    long fallas = 0, todas = 0, alguna = 0, ninguna = 0, alPrincipio = 0;
    for (auto& W0 : V) {
      Win W = W0;
      setupWin(W);
      Win X = agregarGenerica(W, 0);
      setupWin(X);
      vector<int> C(6);
      for (int x = 0; x < 6; x++) C[x] = x;
      do {
        if (classify(W, C.data(), 6) != 1) continue;
        fallas++;
        int k = 0;
        bool primero = false;
        for (int pos = 0; pos <= 6; pos++) {
          vector<int> Cp;
          for (int q = 0; q < 6; q++) {
            if (q == pos) Cp.push_back(0);
            Cp.push_back(C[q] + 1);
          }
          if (pos == 6) Cp.push_back(0);
          if (classify(X, Cp.data(), 7) == 1) {
            k++;
            if (pos == 0) primero = true;
          }
        }
        if (k == 7) todas++;
        if (k > 0) alguna++;
        if (k == 0) ninguna++;
        if (primero) alPrincipio++;
      } while (next_permutation(C.begin(), C.end()));
    }
    printf("i=%d: fallas %ld; siguen fallas en los 7 lugares %ld; en algún lugar %ld; en ninguno %ld; con la genérica al principio %ld\n",
           i, fallas, todas, alguna, ninguna, alPrincipio);
  }
  lap("extra.1", t0);

  sec("extra.2 §4.3: ventanas finales sin cadena desde la lista creciente U_{c-3}");
  {
    int filas[9][2] = {{1, 8}, {1, 9}, {2, 8}, {2, 9}, {3, 8}, {3, 9}, {4, 9}, {2, 10}, {1, 10}};
    for (auto& f : filas) {
      int i = f[0], c = f[1], m = c - 2;
      vector<Pares> M, T;
      genMatch(c - 1, i, M);
      genMatch(c, 4, T);
      long nv = 0, sinCreciente = 0, sinCrecienteConOtra = 0;
      for (auto& mid : M)
        for (auto& top : T) {
          if (!compat(mid, top, c) || !esFinal(mid, top, c)) continue;
          nv++;
          Win W;
          W.c = c;
          W.mid = mid;
          W.top = top;
          setupWin(W);
          int U[16];
          for (int x = 0; x < m; x++) U[x] = x;  // U_{c-3}: 0..c-4 y después c-3
          if (classify(W, U, m) == 2) continue;
          sinCreciente++;
          bool otra = false;
          for (int j = 0; j < c - 3 && !otra; j++) {
            int e = 0;
            for (int x = 0; x <= c - 4; x++) {
              if (e == j) U[e++] = c - 3;
              U[e++] = x;
            }
            if (classify(W, U, m) == 2) otra = true;
          }
          if (otra) sinCrecienteConOtra++;
        }
      printf("i=%d c=%d: ventanas %ld, sin cadena desde U_{c-3} %ld, de ellas con cadena desde otra U_j %ld\n", i, c, nv, sinCreciente,
             sinCrecienteConOtra);
    }
  }
  lap("extra.2", t0);

  sec("extra.3 Cinco parejas en W_10 y cuatro en W_11 (c=11): ¿hay fallas en ventanas finales?");
  {
    int c = 11, m = 9;
    vector<Pares> M, T;
    genMatch(c - 1, 5, M);
    genMatch(c, 4, T);
    long nv = 0, rev = 0;
    bool hallada = false;
    for (size_t a = 0; a < M.size() && !hallada; a += 7)
      for (size_t b = 0; b < T.size() && !hallada; b++) {
        if (!compat(M[a], T[b], c) || !esFinal(M[a], T[b], c)) continue;
        nv++;
        if (nv % 5) continue;
        rev++;
        Win W;
        W.c = c;
        W.mid = M[a];
        W.top = T[b];
        setupWin(W);
        vector<int> C(m);
        for (int x = 0; x < m; x++) C[x] = x;
        long cnt = 0;
        do {
          if ((cnt++) % 11) continue;
          if (classify(W, C.data(), m) == 1) {
            hallada = true;
            printf("falla: W_10=%s, W_11=%s, C=", strPares(W.mid).c_str(), strPares(W.top).c_str());
            for (int x : C) printf("%d ", x);
            printf("\n");
            literalLista(c, W.mid, W.top, C, "literal", 4e7);
            break;
          }
        } while (next_permutation(C.begin(), C.end()));
        if (cpu() - t0 > 200) break;
      }
    if (!hallada) printf("no hallada en la muestra: %ld ventanas revisadas\n", rev);
  }
  lap("extra", t0);
}

// Cuenta exacta de listas cerradas con c=11 y W_10 = {8,9} (la nota da «617 472 o más»).
static void parteOnce() {
  double t0 = cpu();
  sec("once.1 c=11, W_10 = {8,9}: todas las listas de las 105 ventanas");
  int c = 11, p = 8, n = 9, m = 9, L = 8;
  vector<Pares> T4;
  genMatch(c, 4, T4);
  long nv = 0, cerr = 0, contra = 0, pred = 0;
  for (auto& top : T4) {
    Pares mid = {{p, n}};
    if (!compat(mid, top, c) || !esFinal(mid, top, c)) continue;
    nv++;
    Win W;
    W.c = c;
    W.mid = mid;
    W.top = top;
    setupWin(W);
    vector<char> cp(1u << L, 0);
    for (Mask T = 0; T < (1u << L); T++) {
      vector<int> t, tp;
      for (int x = 0; x < L; x++) (T >> x & 1 ? t : tp).push_back(x);
      vector<int> Co = t;
      Co.push_back(p);
      for (int i = tp.size() - 1; i >= 0; i--) Co.push_back(tp[i]);
      if (classify(W, Co.data(), m) != 2) {
        cp[T] = 1;
        pred += (long)FA[t.size()] * FA[tp.size()];
      }
    }
    vector<int> C(m);
    for (int x = 0; x < m; x++) C[x] = x;
    do {
      bool cl = classify(W, C.data(), m) != 2;
      Mask T = 0;
      for (int i = 0; i < m && C[i] != p; i++) T |= 1u << C[i];
      if (cl) cerr++;
      if (cl != (bool)cp[T]) contra++;
    } while (next_permutation(C.begin(), C.end()));
    W.live.clear();
    W.live.shrink_to_fit();
  }
  printf("ventanas %ld, suma predicha %ld, listas cerradas %ld, listas contra la independencia %ld\n", nv, pred, cerr, contra);
  lap("once", t0);
}

static void parteLiteral12() {
  sec("literal12.1 Falla de c=12, fuerza bruta literal completa");
  literalLista(12, Pares{{8, 9}}, Pares{{0, 1}, {2, 5}, {3, 6}, {4, 7}}, parseLista("0123489765"), "literal completa", 1e9);
  sec("literal12.2 Una lista de J+ y una de I+, fuerza bruta literal");
  literalLista(8, Pares{{3, 5}, {4, 6}}, Pares{{0, 1}, {2, 7}, {3, 4}, {5, 6}}, parseLista("013245"), "J+, c=8", 1e9);
  literalLista(9, Pares{{6, 7}}, Pares{{0, 6}, {1, 7}, {2, 8}, {3, 4}}, parseLista("0123456"), "I+, c=9", 1e9);
  literalLista(9, Pares{{6, 7}}, Pares{{0, 6}, {1, 7}, {2, 8}, {3, 4}}, parseLista("6543210"), "I+, c=9, p al principio", 1e9);
}

// Corolario A (3) por enumeración directa: C° tiene cadena si y solo si alguna X[p n]Y sigue en W_c.
static void parteCorolarioA3() {
  double t0 = cpu();
  sec("corA3.1 Corolario A (3): C° contra la enumeración directa de las X[p n]Y, c = 8, 9 y 10");
  for (int c = 8; c <= 10; c++) {
    int p = c - 3, n = c - 2, m = c - 2, L = c - 3;
    vector<Pares> T4;
    genMatch(c, 4, T4);
    long particiones = 0, discrepancias = 0;
    for (auto& top : T4) {
      Pares mid = {{p, n}};
      if (!compat(mid, top, c) || !esFinal(mid, top, c)) continue;
      Win W;
      W.c = c;
      W.mid = mid;
      W.top = top;
      setupWin(W);
      auto idxDe = [&](Mask b) {
        for (int q = 0; q < W.nbB; q++)
          if (W.blkB[q] == b) return q;
        return -1;
      };
      for (Mask T = 0; T < (1u << L); T++) {
        vector<int> t, tp;
        for (int x = 0; x < L; x++) (T >> x & 1 ? t : tp).push_back(x);
        vector<int> Co = t;
        Co.push_back(p);
        for (int i = tp.size() - 1; i >= 0; i--) Co.push_back(tp[i]);
        bool cadena = classify(W, Co.data(), m) == 2;
        bool hay = false;
        vector<int> X = t, Y = tp;
        do {
          do {
            int o[16], e = 0;
            for (int x : X) o[e++] = idxDe(1u << x);
            o[e++] = idxDe((1u << p) | (1u << n));
            for (int y : Y) o[e++] = idxDe(1u << y);
            if (liveB(W, o)) hay = true;
          } while (!hay && next_permutation(Y.begin(), Y.end()));
        } while (!hay && next_permutation(X.begin(), X.end()));
        particiones++;
        if (cadena != hay) discrepancias++;
      }
      W.live.clear();
      W.live.shrink_to_fit();
    }
    printf("c=%d: particiones %ld, discrepancias %ld\n", c, particiones, discrepancias);
  }
  lap("corA3", t0);
}

// ==================================================================
// Segunda vuelta: cifras nuevas de la nota corregida.
// ==================================================================
static void parteSegunda() {
  double t0 = cpu();
  sec("segunda.1 §4.2: ventanas finales con alguna lista cerrada");
  {
    int filas[3][2] = {{2, 8}, {3, 8}, {4, 9}};
    for (auto& f : filas) {
      int i = f[0], c = f[1], m = c - 2;
      vector<Win> V = ventanas(c, i, 4);
      long conCerr = 0, cerr = 0, fallas = 0;
      for (auto& W0 : V) {
        Win W = W0;
        setupWin(W);
        vector<int> C(m);
        for (int x = 0; x < m; x++) C[x] = x;
        long k = 0;
        do {
          int e = classify(W, C.data(), m);
          if (e != 2) k++;
          if (e == 1) fallas++;
        } while (next_permutation(C.begin(), C.end()));
        if (k) conCerr++;
        cerr += k;
      }
      printf("i=%d c=%d: ventanas %zu, con alguna lista cerrada %ld, listas cerradas %ld, fallas %ld\n", i, c, V.size(), conCerr, cerr,
             fallas);
    }
  }
  lap("segunda.1", t0);

  sec("segunda.2 §4.3: tercera clase (lista creciente sin cadena), filas nuevas");
  {
    int filas[3][2] = {{3, 10}, {1, 11}, {1, 12}};
    for (auto& f : filas) {
      if (cpu() - t0 > 420) {
        printf("i=%d c=%d: no corrida, por el tope de procesador\n", f[0], f[1]);
        continue;
      }
      int i = f[0], c = f[1], m = c - 2;
      vector<Pares> M, T;
      genMatch(c - 1, i, M);
      genMatch(c, 4, T);
      long nv = 0, sinCre = 0, conOtra = 0;
      for (auto& mid : M)
        for (auto& top : T) {
          if (!compat(mid, top, c) || !esFinal(mid, top, c)) continue;
          nv++;
          Win W;
          W.c = c;
          W.mid = mid;
          W.top = top;
          setupWin(W);
          int U[16];
          for (int x = 0; x < m; x++) U[x] = x;
          if (classify(W, U, m) == 2) continue;
          sinCre++;
          bool otra = false;
          for (int j = 0; j < c - 3 && !otra; j++) {
            int e = 0;
            for (int x = 0; x <= c - 4; x++) {
              if (e == j) U[e++] = c - 3;
              U[e++] = x;
            }
            if (classify(W, U, m) == 2) otra = true;
          }
          if (otra) conOtra++;
        }
      printf("i=%d c=%d: ventanas %ld, lista creciente sin cadena %ld, de ellas con cadena desde otra U_j %ld\n", i, c, nv, sinCre,
             conOtra);
      lap("fila", t0);
    }
  }

  sec("segunda.3 §5.4 por listas: genérica en c-3 (hueco 6), c=8 a c=9");
  for (int i : {1, 3}) {
    vector<Win> V = ventanas(8, i, 4);
    long fallas = 0, alguna = 0, todas = 0, ventConserva = 0;
    for (auto& W0 : V) {
      Win W = W0;
      setupWin(W);
      Win X = agregarGenerica(W, 6);
      setupWin(X);
      vector<int> C(6);
      for (int x = 0; x < 6; x++) C[x] = x;
      bool conserva = false;
      do {
        if (classify(W, C.data(), 6) != 1) continue;
        fallas++;
        int k = 0;
        for (int pos = 0; pos <= 6; pos++) {
          vector<int> Cp;
          for (int q = 0; q < 6; q++) {
            if (q == pos) Cp.push_back(6);
            Cp.push_back(C[q]);
          }
          if (pos == 6) Cp.push_back(6);
          if (classify(X, Cp.data(), 7) == 1) k++;
        }
        if (k > 0) alguna++;
        if (k == 7) todas++;
      } while (next_permutation(C.begin(), C.end()));
      if (fallas && tieneFalla(X)) conserva = true;
      if (conserva) ventConserva++;
    }
    printf("i=%d: fallas de c=8 %ld; siguen fallas en algún lugar %ld; en los 7 lugares %ld\n", i, fallas, alguna, todas);
  }
  lap("segunda", t0);
}

int main(int argc, char** argv) {
  initGale();
  if (argc < 2) {
    fprintf(stderr, "uso: revision parte\n");
    return 1;
  }
  string a = argv[1];
  if (a == "base") parteBase();
  if (a == "lemas") parteLemas();
  if (a == "cuentas") parteCuentas();
  if (a == "ancladas") parteAncladas(argc > 2 ? atoi(argv[2]) : 11);
  if (a == "doble") parteDoble();
  if (a == "universales") {
    int i = atoi(argv[2]), c = atoi(argv[3]);
    sec("universales §4.3");
    parteUniversales(i, c);
  }
  if (a == "ejemplos") parteEjemplos();
  if (a == "altas") parteFallasAltas();
  if (a == "n3") parteN3();
  if (a == "extra") parteExtra();
  if (a == "once") parteOnce();
  if (a == "corA3") parteCorolarioA3();
  if (a == "literal12") parteLiteral12();
  if (a == "segunda") parteSegunda();
  if (a == "minimos9") parteMinimos9(argc > 2 ? argv[2] : "control_capas_minimos9.txt");
  printf("\n[tiempo de procesador total de la parte: %.1f s]\n", cpu());
  return 0;
}
