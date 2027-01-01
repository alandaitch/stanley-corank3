// tabla.cpp: palabras de clases, Corolario 1, casos mínimos y Corolario 3.
// Uso: tabla K MAXP MODO PAREO TODAS EXTRA [LIMITE SEMILLA]
//   K     letras de más.            MAXP  tope de parejas en S.
//   MODO  1: régimen con a antes que b. 2: régimen con b antes que a. 0: todo origen.
//   PAREO parejas de Y. 0: {a,b},{e,f}. 1: {a,e},{b,f}. 2: {a,f},{b,e}.
//   TODAS 1: decide con todo reparto de pesos de cada palabra (definición con pesos).
//         0: decide con un reparto por palabra (usa el Corolario 1).
//   EXTRA suma de: 1 compara con los nueve umbrales de borde; 2 comprueba que la propiedad sube;
//         4 comprueba el Corolario 3 en toda continuación de cada mínima; 8 imprime las mínimas.
//   LIMITE > 0: decide solo una muestra de palabras (una de cada LIMITE, al azar).
// Símbolos: 0..4 son clases; 5 = a, 6 = b, 7 = e, 8 = f.
#include "nucleo.h"
struct Pal { int nb; signed char s1[12], s2[12]; };
struct Rep { int ns, N; int sym[14], blk[14], m[5], base[5], pes[9]; };
static int K, MAXP, MODO, PAREO, TODAS, EXTRA, LIMITE;
static Busca Q;
static u64 palabras, decididas, conCont, pesos, pesosCont, minimas[4], minPesos, minExcPesos;
static u64 violCor1, violNueve, violCierre, violMult, c3Cont, c3Viol, c3Letras;
static const char* NOM = "01234abef";

static void ranuras(const Pal& W, Rep& R) {
  R.ns = 0;
  for (int j = 0; j < 5; j++) R.m[j] = 0;
  for (int i = 0; i < W.nb; i++) {
    R.sym[R.ns] = W.s1[i]; R.blk[R.ns++] = i;
    if (W.s2[i] >= 0) { R.sym[R.ns] = W.s2[i]; R.blk[R.ns++] = i; }
  }
  for (int s = 0; s < R.ns; s++) if (R.sym[s] < 5) R.m[R.sym[s]]++;
  R.base[0] = 0; R.pes[5] = R.m[0];
  R.base[1] = R.pes[5] + 1; R.pes[6] = R.base[1] + R.m[1];
  R.base[2] = R.pes[6] + 1; R.pes[7] = R.base[2] + R.m[2];
  R.base[3] = R.pes[7] + 1; R.pes[8] = R.base[3] + R.m[3];
  R.base[4] = R.pes[8] + 1; R.N = R.base[4] + R.m[4];
}
static void armar(const Pal& W, const Rep& R, const int* w, Disp& S) {
  S.nb = W.nb;
  for (int i = 0; i < W.nb; i++) S.b[i] = 0;
  for (int s = 0; s < R.ns; s++) S.b[R.blk[s]] |= 1u << w[s];
}
static void parejasY(const Rep& R, u32& p1, u32& p2) {
  int a = R.pes[5], b = R.pes[6], e = R.pes[7], f = R.pes[8];
  if (PAREO == 0) { p1 = (1u << a) | (1u << b); p2 = (1u << e) | (1u << f); }
  else if (PAREO == 1) { p1 = (1u << a) | (1u << e); p2 = (1u << b) | (1u << f); }
  else { p1 = (1u << a) | (1u << f); p2 = (1u << b) | (1u << e); }
}
// Prepara la búsqueda de Y para el origen con pesos w. Las parejas de Y son las del PAREO.
static void prepara(const Pal& W, const Rep& R, const int* w, Disp& S) {
  armar(W, R, w, S);
  u32 yb[14], p1, p2; int ny = 0;
  parejasY(R, p1, p2);
  yb[ny++] = p1; yb[ny++] = p2; yb[ny++] = 1u << R.N;
  for (int x = 0; x < R.N; x++) if (!((p1 | p2) >> x & 1)) yb[ny++] = 1u << x;
  Q.destino(yb, ny, R.N);
  Q.origen(S);
}
static bool decide(const Pal& W, const Rep& R, const int* w) { Disp S; prepara(W, R, w, S); return Q.existe(0, true); }
static void canon(const Rep& R, int* w) {
  int c[5] = {0, 0, 0, 0, 0};
  for (int s = 0; s < R.ns; s++) w[s] = R.sym[s] < 5 ? R.base[R.sym[s]] + c[R.sym[s]]++ : R.pes[R.sym[s]];
}
// Llama a f con cada reparto de pesos de la palabra. Dos letras de una pareja de S
// con la misma clase van en un solo orden: los dos órdenes dan la misma disposición.
template <class F> static void repartos(const Rep& R, F f) {
  int w[14], slots[5][12], cnt[5] = {0, 0, 0, 0, 0}, perm[5][12];
  for (int s = 0; s < R.ns; s++) { if (R.sym[s] < 5) slots[R.sym[s]][cnt[R.sym[s]]++] = s; else w[s] = R.pes[R.sym[s]]; }
  for (int j = 0; j < 5; j++) for (int i = 0; i < cnt[j]; i++) perm[j][i] = i;
  while (true) {
    for (int j = 0; j < 5; j++) for (int i = 0; i < cnt[j]; i++) w[slots[j][i]] = R.base[j] + perm[j][i];
    bool can = true;
    for (int s = 0; s + 1 < R.ns; s++) if (R.blk[s] == R.blk[s + 1] && R.sym[s] == R.sym[s + 1] && w[s] > w[s + 1]) can = false;
    if (can) f(w);
    int j = 0;
    while (j < 5 && !std::next_permutation(perm[j], perm[j] + cnt[j])) j++;
    if (j == 5) break;
  }
}
static u64 multiplicidad(const Rep& R) {
  u64 r = 1;
  for (int j = 0; j < 5; j++) for (int i = 2; i <= R.m[j]; i++) r *= i;
  for (int s = 0; s + 1 < R.ns; s++) if (R.blk[s] == R.blk[s + 1] && R.sym[s] == R.sym[s + 1]) r /= 2;
  return r;
}
static bool tieneCanon(const Pal& W) { Rep R; ranuras(W, R); int w[14]; canon(R, w); return decide(W, R, w); }

// Decisión por clases con los nueve umbrales de borde (el «procedimiento exacto» del §2).
struct Nv { bool need[16]; int TP[16][9]; int m[5]; int tot; };
static void tV(const int* c, int ab, int ef, int* T) {
  T[0] = c[0]; T[1] = T[0] + ab; T[2] = T[1] + c[1]; T[3] = T[2] + ab; T[4] = T[3] + c[2];
  T[5] = T[4] + ef; T[6] = T[5] + c[3]; T[7] = T[6] + ef; T[8] = T[7] + c[4];
}
static bool menorT(const int* A, const int* B) { for (int i = 0; i < 9; i++) if (A[i] > B[i]) return false; return true; }
static bool nvRec(const Nv& X, const int* c0, int ab0, int ef0, int gg0, int v, bool fl) {
  if (v == X.tot) return true;
  for (int op = 0; op < 8; op++) {
    int c[5] = {c0[0], c0[1], c0[2], c0[3], c0[4]}, ab = ab0, ef = ef0, gg = gg0, d = 1;
    if (op < 5) { if (c[op] == X.m[op]) continue; c[op]++; }
    else if (op == 5) { if (ab) continue; ab = 1; d = 2; }
    else if (op == 6) { if (ef) continue; ef = 1; d = 2; }
    else { if (gg) continue; gg = 1; }
    int w = v + d, T[9]; bool total = (w == X.tot);
    tV(c, ab, ef, T);
    if (d == 1) { if (!fl && (total || !menorT(X.TP[v], T))) continue; }
    else { if (!fl) continue; if (X.need[v + 1] && (total || !menorT(X.TP[v + 1], T))) continue; }
    bool f2 = !X.need[w] || (!total && menorT(T, X.TP[w]));
    if (nvRec(X, c, ab, ef, gg, w, f2)) return true;
  }
  return false;
}
static bool nueve(const Pal& W) {
  Nv X; int c[5] = {0, 0, 0, 0, 0}, esp[9] = {0, 0, 0, 0, 0, 0, 0, 0, 0}, s = 0;
  for (int i = 0; i < 16; i++) X.need[i] = false;
  for (int i = 0; i < W.nb; i++) {
    for (int q = 0; q < 2; q++) { int y = q ? W.s2[i] : W.s1[i]; if (y < 0) continue; s++; if (y < 5) c[y]++; else esp[y] = 1; }
    if (i + 1 < W.nb) {
      int* T = X.TP[s]; X.need[s] = true;
      T[0] = c[0]; T[1] = T[0] + esp[5]; T[2] = T[1] + c[1]; T[3] = T[2] + esp[6]; T[4] = T[3] + c[2];
      T[5] = T[4] + esp[7]; T[6] = T[5] + c[3]; T[7] = T[6] + esp[8]; T[8] = T[7] + c[4];
    }
  }
  for (int j = 0; j < 5; j++) X.m[j] = c[j];
  X.tot = s + 1;
  int z[5] = {0, 0, 0, 0, 0};
  return nvRec(X, z, 0, 0, 0, 0, true);
}

// Reducciones: quitar una letra suelta de más, o partir una pareja en cualquiera de los dos órdenes.
template <class F> static bool algunaReduccion(const Pal& W, F f) {
  Pal V;
  for (int i = 0; i < W.nb; i++) {
    if (W.s2[i] < 0) {
      if (W.s1[i] >= 5) continue;
      V.nb = 0;
      for (int j = 0; j < W.nb; j++) if (j != i) { V.s1[V.nb] = W.s1[j]; V.s2[V.nb++] = W.s2[j]; }
      if (f(V)) return true;
    } else {
      for (int o = 0; o < 2; o++) {
        if (o == 1 && W.s1[i] == W.s2[i]) break;
        V.nb = 0;
        for (int j = 0; j < W.nb; j++) {
          if (j != i) { V.s1[V.nb] = W.s1[j]; V.s2[V.nb++] = W.s2[j]; }
          else {
            V.s1[V.nb] = o ? W.s2[i] : W.s1[i]; V.s2[V.nb++] = -1;
            V.s1[V.nb] = o ? W.s1[i] : W.s2[i]; V.s2[V.nb++] = -1;
          }
        }
        if (f(V)) return true;
      }
    }
  }
  return false;
}
struct C3 { int lugS[16]; };
static bool hojaC3(Busca& q, void* ctx) {
  C3* x = (C3*)ctx; int c = 0;
  c3Cont++;
  for (int i = 0; i < q.prof; i++) {
    u32 b = q.yb[q.pila[i]]; c += pc(b);
    if (pc(b) == 1) { int z = __builtin_ctz(b); if (z < 16 && x->lugS[z] > 0) { c3Letras++; if (c == x->lugS[z] || c == x->lugS[z] + 1) c3Viol++; } }
  }
  return false;
}
static void escribe(const Pal& W) {
  for (int i = 0; i < W.nb; i++) {
    if (W.s2[i] >= 0) printf("[%c %c]", NOM[W.s1[i]], NOM[W.s2[i]]); else printf("%c", NOM[W.s1[i]]);
    printf(i + 1 < W.nb ? " " : "\n");
  }
}
static void visita(const Pal& W) {
  palabras++;
  if (LIMITE > 0 && rnd() % LIMITE) return;
  decididas++;
  Rep R; ranuras(W, R);
  u64 mult = multiplicidad(R);
  bool t;
  if (TODAS) {
    u64 n = 0; int si = 0, no = 0;
    repartos(R, [&](const int* w) { n++; if (decide(W, R, w)) si++; else no++; });
    if (n != mult) violMult++;
    if (si && no) { violCor1++; if (violCor1 <= 5) { printf("DIFIERE Corolario 1: "); escribe(W); } }
    t = si > 0;
  } else t = tieneCanon(W);
  pesos += mult;
  if ((EXTRA & 1) && PAREO == 0 && nueve(W) != t) { violNueve++; if (violNueve <= 5) { printf("DIFIERE nueve umbrales: "); escribe(W); } }
  if (!t) {
    if ((EXTRA & 2) && MODO && algunaReduccion(W, [](const Pal& V) { return tieneCanon(V); })) violCierre++;
    return;
  }
  conCont++; pesosCont += mult;
  if (!MODO) return;
  if (algunaReduccion(W, [](const Pal& V) { return tieneCanon(V); })) return;
  int np = 0;
  for (int i = 0; i < W.nb; i++) if (W.s2[i] >= 0) np++;
  minimas[np > 3 ? 3 : np]++; minPesos += mult;
  // Excepción: toda letra de clase 3 está estrictamente entre el bloque de a y el de b.
  int ia = -1, ib = -1; bool exc = true;
  for (int i = 0; i < W.nb; i++) for (int q = 0; q < 2; q++) { int y = q ? W.s2[i] : W.s1[i]; if (y == 5) ia = i; if (y == 6) ib = i; }
  int lo = ia < ib ? ia : ib, hi = ia + ib - lo;
  for (int i = 0; i < W.nb; i++) for (int q = 0; q < 2; q++) { int y = q ? W.s2[i] : W.s1[i]; if (y == 3 && !(lo < i && i < hi)) exc = false; }
  if (np == 0 && exc) minExcPesos += mult;
  if (EXTRA & 8) { printf("MIN k=%d p=%d : ", K, np); escribe(W); }
  if (EXTRA & 4)
    repartos(R, [&](const int* w) {
      Disp S; prepara(W, R, w, S);
      C3 x; for (int i = 0; i < 16; i++) x.lugS[i] = 0;
      int c = 0;
      for (int s = 0; s < R.ns; s++) { c++; bool sola = W.s2[R.blk[s]] < 0; if (sola && R.sym[s] < 5) x.lugS[w[s]] = c; }
      Q.hoja = hojaC3; Q.ctx = &x; Q.prof = 0; Q.enumera(0, true);
    });
}
static void gen(Pal& W, int usados, int kleft, int parejas) {
  if (usados == 15 && kleft == 0) { visita(W); return; }
  // bits de usados: 1 = a, 2 = e, 4 = f, 8 = b. Símbolos: a = 5, b = 6, e = 7, f = 8.
  static const int bit[9] = {0, 0, 0, 0, 0, 1, 8, 2, 4};
  int esp[4], ne = 0;
  for (int s = 5; s <= 8; s++) {
    if (usados & bit[s]) continue;
    bool ok = true;
    int pri = MODO == 2 ? 6 : 5, ult = MODO == 2 ? 5 : 6;
    if (MODO) {
      if (s == 7 || s == 8) ok = (usados & bit[pri]) != 0;
      if (s == ult) ok = (usados & 6) == 6;
    }
    if (ok) esp[ne++] = s;
  }
  int i = W.nb++;
  W.s2[i] = -1;
  if (kleft) for (int c = 0; c < 5; c++) { W.s1[i] = c; gen(W, usados, kleft - 1, parejas); }
  for (int q = 0; q < ne; q++) { W.s1[i] = esp[q]; gen(W, usados | bit[esp[q]], kleft, parejas); }
  if (parejas < MAXP) {
    if (kleft >= 2) for (int c = 0; c < 5; c++) for (int d = c; d < 5; d++) { W.s1[i] = c; W.s2[i] = d; gen(W, usados, kleft - 2, parejas + 1); }
    if (kleft >= 1) for (int c = 0; c < 5; c++) for (int q = 0; q < ne; q++) { W.s1[i] = c; W.s2[i] = esp[q]; gen(W, usados | bit[esp[q]], kleft - 1, parejas + 1); }
    if (!MODO) for (int q = 0; q < ne; q++) for (int r = q + 1; r < ne; r++) {
      int s = esp[q], t = esp[r];
      // Las parejas de Y no son parejas de S.
      bool esDeY = (PAREO == 0 && ((s == 5 && t == 6) || (s == 7 && t == 8))) || (PAREO == 1 && ((s == 5 && t == 7) || (s == 6 && t == 8))) || (PAREO == 2 && ((s == 5 && t == 8) || (s == 6 && t == 7)));
      if (esDeY) continue;
      W.s1[i] = s; W.s2[i] = t; gen(W, usados | bit[s] | bit[t], kleft, parejas + 1);
    }
  }
  W.nb--;
}
int main(int argc, char** argv) {
  if (argc < 7) return 1;
  K = atoi(argv[1]); MAXP = atoi(argv[2]); MODO = atoi(argv[3]); PAREO = atoi(argv[4]); TODAS = atoi(argv[5]); EXTRA = atoi(argv[6]);
  LIMITE = argc > 7 ? atoi(argv[7]) : 0;
  if (argc > 8) rng_s ^= (u64)atoll(argv[8]) * 0x9E3779B97F4A7C15ull;
  Pal W; W.nb = 0;
  gen(W, 0, K, 0);
  printf("k=%d maxp=%d modo=%d pareo=%d todas=%d extra=%d limite=%d | palabras=%llu decididas=%llu con_continuacion=%llu | min_sin_parejas=%llu min_una=%llu min_dos=%llu min_tres_o_mas=%llu min_con_pesos=%llu min_sin_parejas_en_la_excepcion_con_pesos=%llu | disposiciones_con_pesos=%llu de_ellas_con_continuacion=%llu | dif_cor1=%llu dif_nueve=%llu dif_sube=%llu dif_mult=%llu | cor3: continuaciones=%llu letras=%llu fallas=%llu\n",
         K, MAXP, MODO, PAREO, TODAS, EXTRA, LIMITE, palabras, decididas, conCont, minimas[0], minimas[1], minimas[2], minimas[3], minPesos, minExcPesos, pesos, pesosCont, violCor1, violNueve, violCierre, violMult, c3Cont, c3Letras, c3Viol);
  return 0;
}
