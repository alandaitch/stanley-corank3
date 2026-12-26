// literal.h
// Fuerza bruta literal de las definiciones. No comparte código de búsqueda con el núcleo.
// - Gale literal: compara cantidades en cada umbral, con conjuntos de bits.
// - Servir literal: reglas (i) y (ii).
// - Transición literal: cada prefijo del origen busca servidor entre los prefijos del destino.
//   Un servidor de P tiene |P| o |P|+1 letras: miramos solo esos dos tamaños.
#ifndef LITERAL_H
#define LITERAL_H
#include "nucleo.h"

static int pc(int x) { return __builtin_popcount(x); }

static bool galeLit(int X, int Y) {
  for (int t = 0; t < 16; t++)
    if (pc(X >> t) > pc(Y >> t)) return false;
  return true;
}
static bool sirveLit(int V, int P, int g) {
  if (pc(V) == pc(P) && galeLit(P, V)) return true;
  if (pc(V) == pc(P) + 1 && galeLit(V, P | (1 << g))) return true;
  return false;
}
// Prefijos de una disposición, por tamaño. -1: no hay prefijo de ese tamaño.
struct Pref { int L; int m[17]; };
static bool transLit(const Pref& D, const Pref& E, int g) {
  for (int s = 0; s <= D.L; s++) {
    if (D.m[s] < 0) continue;
    bool ok = false;
    if (E.m[s] >= 0 && sirveLit(E.m[s], D.m[s], g)) ok = true;
    if (!ok && s + 1 <= E.L && E.m[s + 1] >= 0 && sirveLit(E.m[s + 1], D.m[s], g)) ok = true;
    if (!ok) return false;
  }
  return true;
}

static void todas(const Palabra& w, std::vector<std::vector<int> >& perms, Bloques& bl) {
  armaBloques(bl, w);
  std::vector<int> p(bl.nb);
  for (int i = 0; i < bl.nb; i++) p[i] = i;
  perms.clear();
  do perms.push_back(p); while (std::next_permutation(p.begin(), p.end()));
}
static Pref prefijos(const Bloques& bl, const std::vector<int>& p) {
  Pref r;
  r.L = bl.L;
  for (int s = 0; s < 17; s++) r.m[s] = -1;
  int m = 0, t = 0;
  r.m[0] = 0;
  for (size_t i = 0; i < p.size(); i++) { m |= bl.bm[p[i]]; t += bl.bs[p[i]]; r.m[t] = m; }
  return r;
}
static void armaDisp(const Bloques& bl, const std::vector<int>& p, u64 incNueva, Disp& d) {
  d.nb = bl.nb;
  for (int s = 0; s < 18; s++) d.o.es[s] = false;
  d.o.es[0] = true; d.o.cp[0] = 0; d.o.cg[0] = incNueva;
  int t = 0; u64 cv = 0;
  for (int i = 0; i < bl.nb; i++) {
    int k = p[i];
    d.ord[i] = k;
    d.posB[bl.la[k]] = d.posB[bl.lb[k]] = i;
    d.posL[bl.la[k]] = d.posL[bl.lb[k]] = t;
    cv += bl.bi[k]; t += bl.bs[k];
    d.o.es[t] = true; d.o.cp[t] = cv; d.o.cg[t] = cv + incNueva;
  }
}

#endif
