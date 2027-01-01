// ventanas.h - Ventanas de tipo L con (K1) y (K2), y sus disposiciones del regimen.
#ifndef VENTANAS_H
#define VENTANAS_H
#include "decide.h"
struct Ven { int c, L, u, v, x, y, p, h, r, s; int npar; int a[5], b[5]; int esp; };
static Pal palB(const Ven& w) { Pal P; P.npar = 2; P.a[0]=w.p; P.b[0]=w.h; P.a[1]=w.r; P.b[1]=w.s; return P; }
static Pal palE(const Ven& w) { Pal P; P.npar = 2; P.a[0]=w.u; P.b[0]=w.v; P.a[1]=w.x; P.b[1]=w.y; return P; }
// Recorre las ventanas con npar parejas abajo y exactamente gen letras genericas.
template<class Fn> static void ventanas(int c, int npar, int gen, Fn fn) {
  int L = c-2; Ven w; w.c = c; w.L = L; w.npar = npar;
  for (w.u=0; w.u<L; w.u++) for (w.v=w.u+1; w.v<L; w.v++) for (w.x=w.v+1; w.x<L; w.x++) for (w.y=w.x+1; w.y<L; w.y++)
  for (w.h=w.y+1; w.h<L; w.h++) for (w.p=0; w.p<w.h; w.p++) for (w.r=w.h+1; w.r<L; w.r++) for (w.s=w.r+1; w.s<L; w.s++) {
    w.esp = 1<<w.u|1<<w.v|1<<w.x|1<<w.y|1<<w.p|1<<w.h|1<<w.r|1<<w.s;
    auto cuenta = [&](int m) { return L - __builtin_popcount(w.esp | m) == gen; };
    for (int a=0;a<L;a++) for (int b=a+1;b<L;b++) {
      w.a[0]=a; w.b[0]=b; int m = 1<<a|1<<b;
      if (npar == 1) { if (cuenta(m)) fn(w); continue; }
      for (int a2=a+1;a2<L;a2++) for (int b2=a2+1;b2<L;b2++) { int m2=1<<a2|1<<b2; if (m&m2) continue; w.a[1]=a2; w.b[1]=b2; if (cuenta(m|m2)) fn(w); }
    }
  }
}
// Recorre las disposiciones del regimen con p anterior a h. filtro: 0 nada; 1 toda pareja cumple (a) o (b) de L1.
template<class Fn> struct Rec {
  const Ven& w; int filtro; Fn& fn; int bl[17], nb; int C[17], n;
  Rec(const Ven& w_, int f, Fn& g) : w(w_), filtro(f), fn(g) {
    nb = 0; int hecho = 0;
    for (int j=0;j<w.npar;j++) { bl[nb]=1<<w.a[j]|1<<w.b[j]; hecho|=bl[nb++]; }
    for (int z=0;z<w.L;z++) if (!(hecho>>z&1)) bl[nb++]=1<<z;
    n = 0;
  }
  bool forma(int antes, int k) {
    int q = bl[k], a = __builtin_ctz(q), b = 31-__builtin_clz(q);
    int cuatro = (1<<w.p|1<<w.h|1<<w.r|1<<w.s) & ~q, ant = antes & cuatro;
    if (b < w.p && ((antes>>w.r&1) != (antes>>w.s&1))) return true;              // (b)
    if (!(b > w.s && (a < w.r || a > w.s))) return false;                         // (a1)
    int fuera;
    if (!ant) fuera = antes; else if (ant == cuatro) fuera = ((1<<w.L)-1) & ~antes & ~q; else return false;  // (a2)
    int e = __builtin_popcount(fuera & w.esp & ~q);
    return e == 0 || (a > w.s && e == 1);                                         // (a3)
  }
  void rec(int M) {
    if (n == nb) { fn(w, C, nb); return; }
    for (int k=0;k<nb;k++) { int q = bl[k]; if (M & q) continue;
      int rs = 1<<w.r|1<<w.s;
      if (q & rs) { if (!(M>>w.p&1) || (q & (1<<w.p|1<<w.h))) continue; }          // r, r' despues de p
      if (q>>w.h&1) { if ((M & rs) != rs || (q>>w.p&1)) continue; }                 // h despues de r, r'
      if (filtro && __builtin_popcount(q)==2 && !forma(M,k)) continue;
      C[n++] = q; rec(M|q); n--; }
  }
};
template<class Fn> static void disposiciones(const Ven& w, int filtro, Fn& fn) { Rec<Fn> R(w, filtro, fn); R.rec(0); }
// Escribe en el formato de las listas publicadas.
static void escribe(FILE* f, const Ven& w, const int* C, int nb) {
  fprintf(f, "CERRADA %d %d %d %d %d %d %d %d %d %d", w.c,w.u,w.v,w.x,w.y,w.p,w.h,w.r,w.s,w.npar);
  for (int j=0;j<w.npar;j++) fprintf(f," %d %d",w.a[j],w.b[j]);
  fprintf(f," :"); for (int i=0;i<nb;i++) for (int z=0;z<w.L;z++) if (C[i]>>z&1) fprintf(f," %d",z);
  fputc('\n',f);
}
#endif
