// decide.h - Decisor propio del revisor. Escrito desde las definiciones del
// CRITERIO_DEL_ESQUELETO.md, sec. 1. No usa el nucleo del autor ni el de otros revisores.
//
// Un origen es la lista de sus prefijos por tamano. Letras 0..N-1. La letra nueva es N.
// Un conjunto es una mascara y un vector: la entrada t-1 cuenta letras >= t, t=1..16.
#ifndef DECIDE_H
#define DECIDE_H
#include <arm_neon.h>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
typedef uint8x16_t V16;
static V16 INCV[17];
static void inicia() {
  for (int z = 0; z < 17; z++) { uint8_t a[16]; for (int t = 1; t <= 16; t++) a[t-1] = z >= t; INCV[z] = vld1q_u8(a); }
}
// a <= b en cada entrada
static inline bool menor(V16 a, V16 b) { return vminvq_u8(vcleq_u8(a, b)) != 0; }

struct Origen {           // prefijos de una disposicion
  int N;                  // cantidad de letras
  bool es[19]; V16 v[19]; int m[19];
  void vacio(int n) { N = n; for (int i = 0; i < 19; i++) es[i] = false; es[0] = true; v[0] = vdupq_n_u8(0); m[0] = 0; }
};
struct Pal { int npar; int a[5], b[5]; };

// Un paso: origen O con N letras, destino con N+1 letras y las parejas de P.
struct Paso {
  const Origen* O; int N, nb; int ba[17], bb[17], bm[17], bt[17]; V16 bv[17];
  std::vector<uint32_t> sello; uint32_t reloj;  // 2*reloj: muerta; 2*reloj+1: viva
  int camino[18], largo;
  long nodos;
  Paso() : sello(1 << 17, 0), reloj(0), nodos(0) {}
  // orden: prioridad de letras (las primeras se prueban antes)
  void prepara(int n, const Pal& P, const int* orden) {
    N = n; nb = 0; int hecho = 0;
    for (int i = 0; i <= N; i++) {
      int z = orden[i]; if (hecho >> z & 1) continue;
      int w = z;
      for (int j = 0; j < P.npar; j++) { if (P.a[j] == z) w = P.b[j]; if (P.b[j] == z) w = P.a[j]; }
      ba[nb] = z; bb[nb] = w; bm[nb] = (1 << z) | (1 << w); bt[nb] = z == w ? 1 : 2;
      bv[nb] = z == w ? INCV[z] : vaddq_u8(INCV[z], INCV[w]);
      hecho |= bm[nb]; nb++;
    }
  }
  void origen(const Origen* o) { O = o; reloj++; }
  // Se puede pasar del prefijo (V, tamano m) al prefijo W = V + bloque k?
  // Todo prefijo propio del origen de tamano m, y de m+1 si el bloque es pareja, queda servido.
  inline bool entra(V16 V, int m, V16 W, int t) const {
    if (t == 1) {
      if (m >= 1 && m <= N-1 && O->es[m]) {
        if (!menor(O->v[m], V) && !menor(W, vaddq_u8(O->v[m], INCV[N]))) return false;
      }
    } else {
      if (m >= 1 && m <= N-1 && O->es[m] && !menor(O->v[m], V)) return false;
      if (m+1 <= N-1 && O->es[m+1] && !menor(W, vaddq_u8(O->v[m+1], INCV[N]))) return false;
    }
    return true;
  }
  bool existe(int M, V16 V, int m) {   // hay final desde el prefijo M?
    if (m == N+1) { largo = 0; return true; }
    uint32_t s = sello[M]; if (s == 2*reloj) return false;
    // (si s == 2*reloj+1 seguimos: hace falta el camino)
    nodos++;
    for (int k = 0; k < nb; k++) {
      if (M & bm[k]) continue;
      V16 W = vaddq_u8(V, bv[k]);
      if (!entra(V, m, W, bt[k])) continue;
      if (existe(M | bm[k], W, m + bt[k])) { camino[largo++] = k; sello[M] = 2*reloj+1; return true; }
    }
    sello[M] = 2*reloj; return false;
  }
  bool viva(int M, V16 V, int m) {
    if (m == N+1) return true;
    uint32_t s = sello[M]; if (s >= 2*reloj) return s & 1;
    return existe(M, V, m);
  }
  bool hay() { return existe(0, vdupq_n_u8(0), 0); }
};

struct Est { V16 v; int M, m; };
struct Cadena {
  Paso P1, P2; int L; Pal pb, pe;
  Origen B; int pilaB[18], nB; long hojas, tope; int ordE[18];
  long usoR, continuas;
  std::vector<Est> R[18]; std::vector<uint32_t> visto; uint32_t vt;
  bool guardaE; int cB[18], cE[18], lB, lE;
  Cadena() : usoR(0), visto(1 << 17, 0), vt(0) {}
  void ventana(int l, const Pal& B_, const Pal& E_) { L = l; pb = B_; pe = E_; }
  // orden de C: lista de letras de C
  void prepara(const Origen& C, const int* lista) {
    int o1[18], o2[18];
    // La letra nueva, primero; despues el orden de C.
    o1[0] = L; for (int i = 0; i < L; i++) o1[i+1] = lista[i];
    o2[0] = L+1; for (int i = 0; i <= L; i++) o2[i+1] = o1[i];
    P1.prepara(L, pb, o1); P2.prepara(L+1, pe, o2); P1.origen(&C);
  }
  bool continuacion() { return P1.hay(); }
  void guarda() {
    lB = nB; for (int i = 0; i < nB; i++) cB[i] = P1.bm[pilaB[i]];
    lE = P2.largo; for (int i = 0; i < lE; i++) cE[i] = P2.bm[P2.camino[lE-1-i]];
  }
  // Metodo A: recorre las B completas y decide cada una. Devuelve 1 si, 0 no, -1 tope.
  int recA(int M, V16 V, int m) {
    if (m == L+1) {
      if (tope >= 0 && hojas >= tope) return -1;
      hojas++; P2.origen(&B);
      if (P2.hay()) { guarda(); return 1; }
      return 0;
    }
    for (int k = 0; k < P1.nb; k++) {
      if (M & P1.bm[k]) continue;
      V16 W = vaddq_u8(V, P1.bv[k]); int t = P1.bt[k];
      if (!P1.entra(V, m, W, t) || !P1.viva(M | P1.bm[k], W, m+t)) continue;
      B.es[m+t] = true; B.v[m+t] = W; B.m[m+t] = M | P1.bm[k]; pilaB[nB++] = k;
      int r = recA(M | P1.bm[k], W, m+t);
      if (r) return r;
      nB--; B.es[m+t] = false;
    }
    return 0;
  }
  int metodoA(long tp) { tope = tp; hojas = 0; nB = 0; B.vacio(L+1); return recA(0, vdupq_n_u8(0), 0); }
  // Metodo B: recorre las B y lleva el conjunto de los prefijos de E que siguen vivos.
  void avanza(const Est& e, int d, V16 vb, std::vector<Est>& sal) {
    // e.m <= d. Busca prefijos de E que sirvan al prefijo de B de tamano d.
    if (e.m == d && visto[e.M] == vt) return;
    if (e.m == d) { visto[e.M] = vt; if (menor(vb, e.v)) sal.push_back(e); }
    for (int k = 0; k < P2.nb; k++) {
      if (e.M & P2.bm[k]) continue; int t = P2.bt[k]; if (e.m + t > d+1) continue;
      Est f; f.M = e.M | P2.bm[k]; f.m = e.m + t; f.v = vaddq_u8(e.v, P2.bv[k]);
      if (f.m <= d) { avanza(f, d, vb, sal); continue; }
      if (visto[f.M] == vt) continue; visto[f.M] = vt;
      if (menor(f.v, vaddq_u8(vb, INCV[L+1]))) sal.push_back(f);
    }
  }
  bool recB(int M, V16 V, int m) {
    if (m == L+1) { P2.origen(&B); if (!P2.hay()) { puts("ERROR metodo B"); exit(1); } guarda(); return true; }
    for (int k = 0; k < P1.nb; k++) {
      if (M & P1.bm[k]) continue;
      V16 W = vaddq_u8(V, P1.bv[k]); int t = P1.bt[k];
      if (!P1.entra(V, m, W, t) || !P1.viva(M | P1.bm[k], W, m+t)) continue;
      if (m+t <= L) {
        std::vector<Est>& S = R[m+t]; S.clear(); vt++;
        for (size_t i = 0; i < R[m].size(); i++) avanza(R[m][i], m+t, W, S);
        if (S.empty()) continue;
      }
      B.es[m+t] = true; B.v[m+t] = W; B.m[m+t] = M | P1.bm[k]; pilaB[nB++] = k;
      if (recB(M | P1.bm[k], W, m+t)) return true;
      nB--; B.es[m+t] = false;
    }
    return false;
  }
  bool metodoB() {
    usoR++; nB = 0; B.vacio(L+1); R[0].clear(); Est e; e.M = 0; e.m = 0; e.v = vdupq_n_u8(0); R[0].push_back(e);
    return recB(0, vdupq_n_u8(0), 0);
  }
  bool cadena(long tp) { int r = metodoA(tp); if (r >= 0) return r == 1; return metodoB(); }
};

// ---- Definicion literal, sin vectores, para comprobar certificados ----
static bool galeL(int X, int Y) { for (int t = 0; t < 18; t++) if (__builtin_popcount(X >> t) > __builtin_popcount(Y >> t)) return false; return true; }
static bool sirveL(int V, int P, int g) {
  int a = __builtin_popcount(V), b = __builtin_popcount(P);
  return (a == b && galeL(P, V)) || (a == b+1 && galeL(V, P | 1 << g));
}
// Bloques como mascaras. Recorre todos los pares de prefijos propios no vacios.
static bool transL(const int* D, int nd, const int* E, int ne, int g) {
  int P = 0;
  for (int i = 0; i + 1 < nd; i++) {
    P |= D[i]; int V = 0; bool ok = false;
    for (int j = 0; j + 1 < ne && !ok; j++) { V |= E[j]; ok = sirveL(V, P, g); }
    if (!ok) return false;
  }
  return true;
}
static bool palabraL(const int* D, int nd, int N, const Pal& P) {
  int U = 0, c = 0;
  for (int i = 0; i < nd; i++) {
    if (U & D[i]) return false; U |= D[i];
    int t = __builtin_popcount(D[i]);
    if (t == 1) continue; if (t != 2) return false;
    bool es = false; for (int j = 0; j < P.npar; j++) if (D[i] == ((1 << P.a[j]) | (1 << P.b[j]))) es = true;
    if (!es) return false; c++;
  }
  return U == (1 << N) - 1 && c == P.npar;
}
static bool certificado(const int* C, int nc, const Cadena& K) {
  return palabraL(K.cB, K.lB, K.L+1, K.pb) && palabraL(K.cE, K.lE, K.L+2, K.pe) &&
         transL(C, nc, K.cB, K.lB, K.L) && transL(K.cB, K.lB, K.cE, K.lE, K.L+1);
}
static void armaOrigen(const int* C, int nc, int N, Origen& O, int* lista) {
  O.vacio(N); int M = 0, t = 0; V16 v = vdupq_n_u8(0);
  for (int i = 0; i < nc; i++) {
    for (int z = 0; z < N; z++) if (C[i] >> z & 1) { lista[t++] = z; v = vaddq_u8(v, INCV[z]); }
    M |= C[i]; O.es[t] = true; O.v[t] = v; O.m[t] = M;
  }
}
#endif
