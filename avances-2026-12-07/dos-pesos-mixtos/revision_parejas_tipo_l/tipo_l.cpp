// tipo_l.cpp
// Revisión de PAREJAS_TIPO_L.md: ventanas de tipo L con (K1) y (K2).
// Escrito desde el texto de la nota. No usa los controles del autor.
//
// Uso: tipo_l c kmin kmax gen modo lado [mod res] [v]
//   c          cima de la ventana
//   kmin kmax  cantidad de parejas de W_{c-2}
//   gen        cantidad exacta de letras genéricas; -1: cualquiera
//   modo  T    evalúa toda disposición, también fuera del régimen
//         R    evalúa toda disposición del régimen
//         F    evalúa las disposiciones del régimen que pasan el filtro:
//              toda pareja cumple (a) o (b)
//         N    evalúa las disposiciones con las condiciones necesarias:
//              una pareja: (a) o (b); dos parejas: las dos (a) y lados opuestos
//   lado  2    los dos lados; 1: solo p anterior a h
//   mod res    reparte las ventanas entre procesos
//   v          imprime cada falla de dos pasos
//   d          escribe cada cerrada en un renglón que empieza con CERRADA
//   o          en cada cerrada con dos parejas y sin continuación, prueba quitar un prefijo:
//              busca una B que sirva todo prefijo de C salvo uno (dato del §6)
//
// Definiciones (nota, §1). Letras: u<v<x<y (cima), p<h<r<rr (W_{c-1}), y<h.
//   Régimen: los bloques de r y de rr están estrictamente entre el de p y el de h.
//   Q={a,b}, a<b. Q separa: hay letras de {p,h,r,rr} fuera de Q a los dos lados.
//   Izquierda: esas letras son posteriores a Q. Derecha: son anteriores.
//   (a1): b>rr, y además a<r o a>rr.
//   (a2): Q no separa.
//   (a3): del lado de afuera no hay letras especiales; si a>rr, a lo sumo una.
//   (b): b<p, y el bloque de Q está estrictamente entre el de r y el de rr.
//   (c): sea rho la letra de {r,rr} más lejana a p. Ningún bloque estrictamente
//        entre p y rho tiene una letra especial distinta de r y de rr.
#include "nucleo.h"

struct Ventana {
  int c, L;
  int u, v, x, y, p, h, r, rr;
  int npar;
  int par[8][2];
  int mEsp;     // máscara de las letras especiales
  int ngen;     // cantidad de letras genéricas
};

struct Forma {
  bool a1, pesoB, separa, izq, a3, fa, fb;
  int afuera;   // letras especiales del lado de afuera (si no separa)
  int afueraLetra;
};

static Forma forma(const Ventana& w, const Disp& d, int a, int b) {
  Forma f;
  f.a1 = (b > w.rr) && (a < w.r || a > w.rr);
  f.pesoB = (b < w.p);
  int q = d.posB[a];
  int antes = 0, despues = 0;
  const int cuatro[4] = {w.p, w.h, w.r, w.rr};
  for (int i = 0; i < 4; i++) {
    int z = cuatro[i];
    if (z == a || z == b) continue;
    if (d.posB[z] < q) antes++;
    else if (d.posB[z] > q) despues++;
  }
  f.separa = antes > 0 && despues > 0;
  f.izq = (antes == 0);
  f.afuera = 0;
  f.afueraLetra = -1;
  if (!f.separa) {
    for (int z = 0; z < w.L; z++) {
      if (!(w.mEsp >> z & 1) || z == a || z == b) continue;
      if (f.izq ? d.posB[z] < q : d.posB[z] > q) { f.afuera++; f.afueraLetra = z; }
    }
  }
  f.a3 = !f.separa && (f.afuera == 0 || (a > w.rr && f.afuera == 1));
  f.fa = f.a1 && !f.separa && f.a3;
  int pr = d.posB[w.r], ps = d.posB[w.rr];
  f.fb = f.pesoB && ((pr < q && q < ps) || (ps < q && q < pr));
  return f;
}

static bool enRegimen(const Ventana& w, const Disp& d) {
  int pp = d.posB[w.p], ph = d.posB[w.h], pr = d.posB[w.r], ps = d.posB[w.rr];
  int lo = pp < ph ? pp : ph, hi = pp < ph ? ph : pp;
  return lo < pr && pr < hi && lo < ps && ps < hi;
}

// Condición (c). Supone el régimen.
static bool condC(const Ventana& w, const Disp& d) {
  int pp = d.posB[w.p], pr = d.posB[w.r], ps = d.posB[w.rr];
  int dr = pr > pp ? pr - pp : pp - pr, ds = ps > pp ? ps - pp : pp - ps;
  int rho = dr >= ds ? pr : ps;
  int lo = pp < rho ? pp : rho, hi = pp < rho ? rho : pp;
  for (int z = 0; z < w.L; z++) {
    if (!(w.mEsp >> z & 1) || z == w.r || z == w.rr) continue;
    if (lo < d.posB[z] && d.posB[z] < hi) return false;
  }
  return true;
}

struct Cta {
  long ventanas, ventReg0, regFormula, regEnum, fuera, filtro, neces, necesC, eval;
  long cerr, cerrLado[2], fallas, fallasLado[2], cerrFuera;
  long cerrA, cerrB, fallaA, fallaB;
  long vEsq, vL1, vL2, vL3, vC;
  long aAfuera[2][3], aClase[6], afueraRol[5], aEsp[2];
  long bCerr, bEspA, bEspB;
  long cFuerte1, cCimaQP, cGenEntre, cPEnPar, cHEnPar, cAfuera1, cDosPar;
  long cRhoEsR, cRhoEsRR;
  long contMax, contSuma, ventCerr, ventFalla;
  long evalNoC, cerrNoC;
};
static Cta K[8];
static long gNodos1 = 0, gHojas = 0, gNodos2 = 0;
static long gMaxContCad = 0;
static bool verbo = false;
static bool gObstr = false;
static bool gVolcar = false;
static UnPaso* up;
static long obTotal = 0, obUltimo = 0, obPrimero = 0, obNinguno = 0, obSoloUltimo = 0, obSoloPrimero = 0, obMedio = 0, obCant[16];
static long afueraMenorP = 0, afueraMayorP = 0;
static long obTab[2][2][2];      // [sirve salvo el último][letra afuera de la izquierda][letra afuera de la derecha]
static long obEj = 0;
static int gModo = 'R', gLado = 2;
static DosPasos* dp;
static long fallaP[5];           // rol de p en las fallas: u, v, x, y, ninguno
static long fallaParNoEsp[3];    // letras no especiales en la pareja de la falla (una pareja)
static long fallaParExt = 0;     // fallas con la pareja {0, c-3}
static long gImpresas = 0;

static int rolCima(const Ventana& w, int z) {
  if (z == w.u) return 0;
  if (z == w.v) return 1;
  if (z == w.x) return 2;
  if (z == w.y) return 3;
  return 4;
}

static void imprimeDisp(const Ventana& w, const Bloques& bl, const Disp& d) {
  printf("    c=%d cima {%d,%d},{%d,%d} W_{c-1} {%d,%d},{%d,%d} W_{c-2}", w.c, w.u, w.v, w.x, w.y, w.p, w.h, w.r, w.rr);
  for (int i = 0; i < w.npar; i++) printf(" {%d,%d}", w.par[i][0], w.par[i][1]);
  printf("  C =");
  for (int i = 0; i < d.nb; i++) {
    int k = d.ord[i];
    if (bl.bs[k] == 2) printf(" [%d %d]", bl.la[k], bl.lb[k]);
    else printf(" %d", bl.la[k]);
  }
  printf("\n");
}

static long factorial(int n) { long f = 1; for (int i = 2; i <= n; i++) f *= i; return f; }

static void procesa(Ventana& w) {
  Cta& k = K[w.npar];
  k.ventanas++;
  Palabra wC, wB, wE;
  wC.L = w.L; wC.npar = w.npar;
  for (int i = 0; i < w.npar; i++) { wC.par[i][0] = w.par[i][0]; wC.par[i][1] = w.par[i][1]; }
  wB.L = w.c - 1; wB.npar = 2;
  wB.par[0][0] = w.p; wB.par[0][1] = w.h; wB.par[1][0] = w.r; wB.par[1][1] = w.rr;
  wE.L = w.c; wE.npar = 2;
  wE.par[0][0] = w.u; wE.par[0][1] = w.v; wE.par[1][0] = w.x; wE.par[1][1] = w.y;
  Bloques bl;
  armaBloques(bl, wC);
  // Bloque de cada letra.
  int bloqueDe[16];
  for (int i = 0; i < bl.nb; i++) { bloqueDe[bl.la[i]] = i; bloqueDe[bl.lb[i]] = i; }
  int bp = bloqueDe[w.p], bh = bloqueDe[w.h], br = bloqueDe[w.r], bs = bloqueDe[w.rr];
  // Cantidad de disposiciones del régimen, por fórmula.
  long reg = 0;
  if (bp != bh && br != bp && br != bh && bs != bp && bs != bh)
    reg = (br == bs) ? factorial(bl.nb) / 3 : factorial(bl.nb) / 6;
  if (gLado == 1) reg /= 2;
  k.regFormula += reg;
  if (reg == 0) k.ventReg0++;
  // Pesos de cada pareja.
  bool pesoA[8], pesoB[8], algunaSinPeso = false;
  for (int i = 0; i < w.npar; i++) {
    int a = w.par[i][0], b = w.par[i][1];
    pesoA[i] = (b > w.rr) && (a < w.r || a > w.rr);
    pesoB[i] = (b < w.p);
    if (!pesoA[i] && !pesoB[i]) algunaSinPeso = true;
  }
  bool podaFiltro = (gModo == 'F' || gModo == 'N');
  if (podaFiltro && (algunaSinPeso || reg == 0)) return;
  if (gModo == 'N' && w.npar >= 3) return;
  if (gModo == 'N' && w.npar == 2 && !(pesoA[0] && pesoA[1])) return;
  if (gModo == 'R' && reg == 0) return;
  dp->prepara(wB, wE);
  if (gObstr) up->prepara(wB);
  int mp = 1 << w.p, mh = 1 << w.h, mr = 1 << w.r, ms = 1 << w.rr;
  int m4 = mp | mh | mr | ms;
  bool podaReg = (gModo != 'T');
  long cerrAntes = k.cerr, fallasAntes = k.fallas;
  Disp d;
  auto poda = [&](Disp&, int, int kb, int usadas) -> bool {
    int bm = bl.bm[kb];
    if (gLado == 1 && (bm & mh) && !(usadas & mp)) return false;
    if (podaReg) {
      bool tp = bm & mp, th = bm & mh, tr = bm & mr, ts = bm & ms;
      if (tp && th) return false;
      if ((tr || ts) && (tp || th)) return false;
      if (tr || ts) {
        int n = ((usadas & mp) ? 1 : 0) + ((usadas & mh) ? 1 : 0);
        if (n != 1) return false;
      }
      if (tp || th) {
        bool otro = tp ? (usadas & mh) : (usadas & mp);
        if (otro && !((usadas & mr) && (usadas & ms))) return false;
      }
    }
    if (podaFiltro && bl.bs[kb] == 2) {
      int a = bl.la[kb], b = bl.lb[kb];
      if (a > b) std::swap(a, b);
      bool pa = (b > w.rr) && (a < w.r || a > w.rr);
      bool pb = (b < w.p);
      if (pa) {
        int tot4 = __builtin_popcount(m4 & ~bm), ant4 = __builtin_popcount(m4 & usadas);
        int lim = a > w.rr ? 1 : 0;
        if (ant4 == 0) {
          if (__builtin_popcount(w.mEsp & usadas) > lim) return false;
        } else if (ant4 == tot4) {
          if (__builtin_popcount(w.mEsp & ~usadas & ~bm) > lim) return false;
        } else return false;
      } else if (pb) {
        int n = ((usadas & mr) ? 1 : 0) + ((usadas & ms) ? 1 : 0);
        if (n != 1) return false;
      } else return false;
    }
    return true;
  };
  auto hoja = [&](Disp& dd) {
    bool reg1 = enRegimen(w, dd);
    if (reg1) k.regEnum++; else k.fuera++;
    Forma f[8];
    bool pasa = true;
    for (int i = 0; i < w.npar; i++) {
      f[i] = forma(w, dd, w.par[i][0], w.par[i][1]);
      if (!f[i].fa && !f[i].fb) pasa = false;
    }
    bool nec = reg1 && pasa;
    if (w.npar >= 3) nec = false;
    if (w.npar == 2 && !(f[0].fa && f[1].fa && f[0].izq != f[1].izq)) nec = false;
    bool cc = (w.npar == 2 && reg1) ? condC(w, dd) : true;
    if (reg1 && pasa) k.filtro++;
    if (nec) { k.neces++; if (cc) k.necesC++; }
    bool evalua = gModo == 'T' ? true : gModo == 'R' ? reg1 : gModo == 'F' ? (reg1 && pasa) : nec;
    if (podaFiltro && !(reg1 && pasa)) { printf("ERROR INTERNO: la poda dejó pasar una disposición sin filtro\n"); exit(2); }
    if (!evalua) return;
    k.eval++;
    if (nec && !cc) k.evalNoC++;
    bool cad = dp->cadena(dd.o, dd.posL);
    if (cad) { if (dp->ncont > gMaxContCad) gMaxContCad = dp->ncont; return; }
    // C es cerrada.
    long cont = dp->ncont;
    int lado = dd.posB[w.p] < dd.posB[w.h] ? 0 : 1;
    k.cerr++;
    k.cerrLado[lado]++;
    if (nec && !cc) k.cerrNoC++;
    if (cont > k.contMax) k.contMax = cont;
    k.contSuma += cont;
    if (cont > 0) { k.fallas++; k.fallasLado[lado]++; }
    if (!reg1) { k.vEsq++; k.cerrFuera++; if (k.vEsq <= 3) { printf("  VIOLACION del esqueleto:\n"); imprimeDisp(w, bl, dd); } }
    // Teorema L1.
    bool l1 = true;
    for (int i = 0; i < w.npar; i++) if (!f[i].fa && !f[i].fb) l1 = false;
    if (!l1) { k.vL1++; if (k.vL1 <= 3) { printf("  VIOLACION de L1:\n"); imprimeDisp(w, bl, dd); } }
    // Teorema L2.
    bool l2 = true;
    for (int i = 0; i < w.npar; i++) for (int j = i + 1; j < w.npar; j++)
      if (!(f[i].fa && f[j].fa && f[i].izq != f[j].izq)) l2 = false;
    if (!l2) { k.vL2++; if (k.vL2 <= 3) { printf("  VIOLACION de L2:\n"); imprimeDisp(w, bl, dd); } }
    // Teorema L3.
    if (w.npar >= 3) { k.vL3++; if (k.vL3 <= 3) { printf("  VIOLACION de L3:\n"); imprimeDisp(w, bl, dd); } }
    // Complemento (c).
    if (w.npar == 2 && reg1 && !cc) { k.vC++; if (k.vC <= 3) { printf("  VIOLACION de (c):\n"); imprimeDisp(w, bl, dd); } }
    // Estadística de las formas.
    for (int i = 0; i < w.npar; i++) {
      int a = w.par[i][0], b = w.par[i][1];
      if (f[i].fa) {
        k.aAfuera[a > w.rr ? 1 : 0][f[i].afuera > 2 ? 2 : f[i].afuera]++;
        int cl = a < w.p ? 0 : a == w.p ? 1 : a < w.h ? 2 : a == w.h ? 3 : a < w.r ? 4 : 5;
        k.aClase[cl]++;
        k.aEsp[(w.mEsp >> a & 1) ? 1 : 0]++;
        if (f[i].afuera == 1) {
          k.afueraRol[rolCima(w, f[i].afueraLetra)]++;
          if (f[i].afueraLetra < w.p) afueraMenorP++; else afueraMayorP++;
        }
      }
      if (f[i].fb) {
        k.bCerr++;
        if (w.mEsp >> a & 1) k.bEspA++;
        if (w.mEsp >> b & 1) k.bEspB++;
      }
    }
    if (w.npar == 1) {
      if (f[0].fa) k.cerrA++;
      if (f[0].fb) k.cerrB++;
      if (cont > 0) {
        if (f[0].fa) k.fallaA++;
        if (f[0].fb) k.fallaB++;
        fallaP[rolCima(w, w.p)]++;
        int ne = ((w.mEsp >> w.par[0][0] & 1) ? 0 : 1) + ((w.mEsp >> w.par[0][1] & 1) ? 0 : 1);
        fallaParNoEsp[ne]++;
        if (w.par[0][0] == 0 && w.par[0][1] == w.c - 3) fallaParExt++;
      }
    }
    if (w.npar == 2 && reg1 && l2) {
      k.cDosPar++;
      // Variantes de (c) y de la forma del §3.
      int pp = dd.posB[w.p], ph = dd.posB[w.h], pr = dd.posB[w.r], ps = dd.posB[w.rr];
      int dr = pr > pp ? pr - pp : pp - pr, ds = ps > pp ? ps - pp : pp - ps;
      int rho = dr >= ds ? pr : ps;
      if (dr >= ds) k.cRhoEsR++; else k.cRhoEsRR++;
      int lo = pp < ph ? pp : ph, hi = pp < ph ? ph : pp;
      bool cimaRhoH = false, cimaQP = false, genEntre = false;
      int iq = f[0].izq ? 0 : 1;   // la pareja del lado de p si p es anterior a h
      int qIzq = dd.posB[w.par[iq][0]], qDer = dd.posB[w.par[1 - iq][0]];
      int qP = (pp < ph) ? qIzq : qDer;   // la pareja del lado de p
      for (int z = 0; z < w.L; z++) {
        int pz = dd.posB[z];
        bool esp = w.mEsp >> z & 1;
        if (esp && z != w.r && z != w.rr && z != w.p && z != w.h) {
          int l2_ = rho < ph ? rho : ph, h2 = rho < ph ? ph : rho;
          if (l2_ < pz && pz < h2) cimaRhoH = true;
          int l3 = qP < pp ? qP : pp, h3 = qP < pp ? pp : qP;
          if (l3 < pz && pz < h3) cimaQP = true;
        }
        if (!esp) {
          bool enPar = false;
          for (int i = 0; i < w.npar; i++) if (z == w.par[i][0] || z == w.par[i][1]) enPar = true;
          int l4 = pp < rho ? pp : rho, h4 = pp < rho ? rho : pp;
          if (!enPar && l4 < pz && pz < h4) genEntre = true;
        }
      }
      (void)lo; (void)hi;
      if (cimaRhoH) k.cFuerte1++;
      if (cimaQP) k.cCimaQP++;
      if (genEntre) k.cGenEntre++;
      bool pEn = false, hEn = false;
      for (int i = 0; i < w.npar; i++) {
        if (w.par[i][0] == w.p || w.par[i][1] == w.p) pEn = true;
        if (w.par[i][0] == w.h || w.par[i][1] == w.h) hEn = true;
      }
      if (pEn) k.cPEnPar++;
      if (hEn) k.cHEnPar++;
      if (f[0].afuera + f[1].afuera > 0) k.cAfuera1++;
    }
    if (gVolcar) {
      printf("CERRADA %d %d %d %d %d %d %d %d %d %d", w.c, w.u, w.v, w.x, w.y, w.p, w.h, w.r, w.rr, w.npar);
      for (int i = 0; i < w.npar; i++) printf(" %d %d", w.par[i][0], w.par[i][1]);
      printf(" :");
      for (int i = 0; i < dd.nb; i++) {
        int kb = dd.ord[i];
        if (bl.bs[kb] == 2) printf(" %d %d", bl.la[kb], bl.lb[kb]);
        else printf(" %d", bl.la[kb]);
      }
      printf("\n");
    }
    if (gObstr && w.npar == 2 && cont == 0) {
      // Quita un prefijo propio y no vacío por vez. Busca una B que sirva los demás.
      Origen o2 = dd.o;
      int tam[16], nt = 0;
      for (int s2 = 1; s2 < w.L; s2++) if (dd.o.es[s2]) tam[nt++] = s2;
      int masc = 0;
      up->ordena(dd.posL);
      for (int i = 0; i < nt; i++) {
        o2.es[tam[i]] = false;
        if (up->existe(o2)) masc |= 1 << i;
        o2.es[tam[i]] = true;
      }
      obTotal++;
      bool ult = masc >> (nt - 1) & 1, pri = masc & 1;
      if (ult) obUltimo++;
      if (pri) obPrimero++;
      if (masc == 0) obNinguno++;
      if (masc == (1 << (nt - 1))) obSoloUltimo++;
      if (masc == 1) obSoloPrimero++;
      if (masc & ~(1 | (1 << (nt - 1)))) obMedio++;
      obCant[__builtin_popcount(masc)]++;
      int iz = f[0].izq ? 0 : 1;
      obTab[ult ? 1 : 0][f[iz].afuera > 0 ? 1 : 0][f[1 - iz].afuera > 0 ? 1 : 0]++;
      if (!ult && obEj < 4) {
        obEj++;
        printf("  cerrada donde quitar el ultimo prefijo propio no alcanza. Prefijos que alcanzan (por tamano):");
        for (int i = 0; i < nt; i++) if (masc >> i & 1) printf(" %d", tam[i]);
        printf("\n");
        imprimeDisp(w, bl, dd);
      }
    }
    if (cont > 0 && (verbo || (w.npar >= 2 && gImpresas < 20))) {
      gImpresas++;
      printf("  falla de dos pasos (%ld continuaciones):\n", cont);
      imprimeDisp(w, bl, dd);
    }
  };
  recorre(bl, INC[w.c - 2], d, poda, hoja);
  gNodos1 += dp->nodos; gHojas += dp->hojas; gNodos2 += dp->p2.nodos;
  if (k.cerr > cerrAntes) k.ventCerr++;
  if (k.fallas > fallasAntes) k.ventFalla++;
}

template <class F>
static void parejas(int L, int kk, int desde, int usadas, Ventana& w, int np, F& f) {
  if (np == kk) { w.npar = kk; f(); return; }
  for (int a = desde; a < L; a++) if (!(usadas >> a & 1))
    for (int b = a + 1; b < L; b++) if (!(usadas >> b & 1)) {
      w.par[np][0] = a; w.par[np][1] = b;
      parejas(L, kk, a + 1, usadas | 1 << a | 1 << b, w, np + 1, f);
    }
}

int main(int argc, char** argv) {
  if (argc < 7) { printf("uso: tipo_l c kmin kmax gen modo lado [mod res] [v]\n"); return 1; }
  iniciaNucleo();
  int c = atoi(argv[1]), kmin = atoi(argv[2]), kmax = atoi(argv[3]), gen = atoi(argv[4]);
  gModo = argv[5][0];
  gLado = atoi(argv[6]);
  int mod = 1, res = 0;
  if (argc >= 9 && argv[7][0] != 'v' && argv[7][0] != 'o' && argv[7][0] != 'd') { mod = atoi(argv[7]); res = atoi(argv[8]); }
  if (!strcmp(argv[argc - 1], "v")) verbo = true;
  if (!strcmp(argv[argc - 1], "o")) gObstr = true;
  if (!strcmp(argv[argc - 1], "d")) gVolcar = true;
  up = new UnPaso();
  if (c < 9 || c > 14) { printf("c fuera de rango\n"); return 1; }
  dp = new DosPasos();
  memset(K, 0, sizeof(K));
  Ventana w;
  w.c = c; w.L = c - 2;
  long idx = 0, paresArriba = 0;
  for (w.u = 0; w.u <= c - 4; w.u++) for (w.v = w.u + 1; w.v <= c - 4; w.v++) for (w.x = w.v + 1; w.x <= c - 4; w.x++) for (w.y = w.x + 1; w.y <= c - 4; w.y++)
    for (w.p = 0; w.p <= c - 3; w.p++) for (w.h = w.p + 1; w.h <= c - 3; w.h++) for (w.r = w.h + 1; w.r <= c - 3; w.r++) for (w.rr = w.r + 1; w.rr <= c - 3; w.rr++) {
      if (w.h <= w.y) continue;   // (K2): cada pareja de W_{c-1} tiene una letra más pesada que y
      paresArriba++;
      w.mEsp = 1 << w.u | 1 << w.v | 1 << w.x | 1 << w.y | 1 << w.p | 1 << w.h | 1 << w.r | 1 << w.rr;
      for (int kk = kmin; kk <= kmax; kk++) {
        auto f = [&]() {
          int enPar = 0;
          for (int i = 0; i < w.npar; i++) enPar |= 1 << w.par[i][0] | 1 << w.par[i][1];
          w.ngen = w.L - __builtin_popcount(w.mEsp | enPar);
          if (gen >= 0 && w.ngen != gen) return;
          long yo = idx++;
          if (yo % mod != res) return;
          procesa(w);
        };
        parejas(w.L, kk, 0, 0, w, 0, f);
      }
    }
  printf("tipo_l c=%d parejas=%d..%d genericas=%d modo=%c lado=%d reparto=%d/%d\n", c, kmin, kmax, gen, gModo, gLado, res, mod);
  printf("pares (W_{c-1}, W_c) de tipo L con (K1) y (K2): %ld\n", paresArriba);
  long viol = 0;
  for (int kk = kmin; kk <= kmax; kk++) {
    Cta& k = K[kk];
    printf("--- %d parejas en W_{c-2} ---\n", kk);
    printf("ventanas: %ld (con el regimen vacio: %ld)\n", k.ventanas, k.ventReg0);
    printf("disposiciones del regimen, por formula: %ld\n", k.regFormula);
    if (gModo == 'T' || gModo == 'R') {
      printf("disposiciones del regimen, contadas: %ld %s\n", k.regEnum, k.regEnum == k.regFormula ? "(igual)" : "(DISTINTO)");
      if (k.regEnum != k.regFormula) viol++;
    }
    if (gModo == 'T') printf("disposiciones fuera del regimen: %ld; cerradas fuera del regimen: %ld\n", k.fuera, k.cerrFuera);
    if (gModo != 'N') printf("pasan el filtro (toda pareja cumple (a) o (b)): %ld\n", k.filtro);
    printf("con las condiciones necesarias: %ld; de esas, con (c): %ld\n", k.neces, k.necesC);
    printf("evaluadas: %ld\n", k.eval);
    printf("cerradas: %ld (p anterior a h: %ld; h anterior a p: %ld)\n", k.cerr, k.cerrLado[0], k.cerrLado[1]);
    printf("fallas de dos pasos (cerradas con continuacion): %ld (por lado: %ld y %ld)\n", k.fallas, k.fallasLado[0], k.fallasLado[1]);
    printf("ventanas con cerradas: %ld; ventanas con fallas: %ld\n", k.ventCerr, k.ventFalla);
    printf("continuaciones de una cerrada: maximo %ld, suma %ld\n", k.contMax, k.contSuma);
    if (kk == 1) {
      printf("cerradas con (a): %ld; con (b): %ld\n", k.cerrA, k.cerrB);
      printf("fallas con (a): %ld; con (b): %ld\n", k.fallaA, k.fallaB);
    }
    if (gModo == 'N' && kk == 2) printf("evaluadas sin (c): %ld; cerradas sin (c): %ld\n", k.evalNoC, k.cerrNoC);
    printf("violaciones: esqueleto %ld, L1 %ld, L2 %ld, L3 %ld, (c) %ld\n", k.vEsq, k.vL1, k.vL2, k.vL3, k.vC);
    viol += k.vEsq + k.vL1 + k.vL2 + k.vL3 + k.vC;
    printf("parejas con (a) en cerradas, por letras especiales afuera: a<r: %ld/%ld/%ld; a>rr: %ld/%ld/%ld\n",
           k.aAfuera[0][0], k.aAfuera[0][1], k.aAfuera[0][2], k.aAfuera[1][0], k.aAfuera[1][1], k.aAfuera[1][2]);
    printf("  rol de la letra especial de afuera (u v x y): %ld %ld %ld %ld\n", k.afueraRol[0], k.afueraRol[1], k.afueraRol[2], k.afueraRol[3]);
    printf("  clase de a (a<p, a=p, p<a<h, a=h, h<a<r, a>rr): %ld %ld %ld %ld %ld %ld; a especial: %ld; a no especial: %ld\n",
           k.aClase[0], k.aClase[1], k.aClase[2], k.aClase[3], k.aClase[4], k.aClase[5], k.aEsp[1], k.aEsp[0]);
    printf("parejas con (b) en cerradas: %ld (a especial: %ld; b especial: %ld)\n", k.bCerr, k.bEspA, k.bEspB);
    if (kk == 2) {
      printf("cerradas con dos parejas y la forma de L2: %ld\n", k.cDosPar);
      printf("  con una letra de la cima entre rho y h: %ld\n", k.cFuerte1);
      printf("  con una letra de la cima entre la pareja del lado de p y p: %ld\n", k.cCimaQP);
      printf("  con una letra generica entre p y rho: %ld\n", k.cGenEntre);
      printf("  con p en una pareja: %ld; con h en una pareja: %ld\n", k.cPEnPar, k.cHEnPar);
      printf("  con alguna letra especial afuera: %ld\n", k.cAfuera1);
      printf("  rho es r: %ld; rho es rr: %ld\n", k.cRhoEsR, k.cRhoEsRR);
    }
  }
  if (kmin <= 1 && 1 <= kmax) {
    printf("fallas con una pareja: rol de p (u v x y ninguno): %ld %ld %ld %ld %ld\n", fallaP[0], fallaP[1], fallaP[2], fallaP[3], fallaP[4]);
    printf("fallas con una pareja: letras no especiales en la pareja (0, 1, 2): %ld %ld %ld; con la pareja {0,c-3}: %ld\n", fallaParNoEsp[0], fallaParNoEsp[1], fallaParNoEsp[2], fallaParExt);
  }
  printf("letra especial de afuera mas liviana que p: %ld; mas pesada que p: %ld\n", afueraMenorP, afueraMayorP);
  if (gObstr) {
    printf("obstruccion local: cerradas con dos parejas y sin continuacion: %ld\n", obTotal);
    printf("  una B sirve todo prefijo salvo el ultimo propio: %ld\n", obUltimo);
    printf("  una B sirve todo prefijo salvo el primero no vacio: %ld\n", obPrimero);
    printf("  ningun prefijo quitado alcanza: %ld\n", obNinguno);
    printf("  alcanza solo el ultimo: %ld; solo el primero: %ld; alcanza alguno del medio: %ld\n", obSoloUltimo, obSoloPrimero, obMedio);
    printf("  por cantidad de prefijos que alcanzan (0 a 12):");
    for (int i = 0; i <= 12; i++) printf(" %ld", obCant[i]);
    printf("\n");
    printf("  salvo el ultimo NO alcanza, segun letra especial afuera (izq,der) = (no,no) (no,si) (si,no) (si,si): %ld %ld %ld %ld\n", obTab[0][0][0], obTab[0][0][1], obTab[0][1][0], obTab[0][1][1]);
    printf("  salvo el ultimo SI alcanza, segun letra especial afuera (izq,der) = (no,no) (no,si) (si,no) (si,si): %ld %ld %ld %ld\n", obTab[1][0][0], obTab[1][0][1], obTab[1][1][0], obTab[1][1][1]);
  }
  printf("nucleo: nodos del paso C->B %ld, continuaciones vistas %ld, nodos del paso B->E %ld\n", gNodos1, gHojas, gNodos2);
  printf("maximo de continuaciones vistas antes de una cadena: %ld\n", gMaxContCad);
  printf("%s\n", viol == 0 ? "SIN VIOLACIONES" : "HAY VIOLACIONES");
  printf("segundos de procesador: %.1f\n", segundos());
  return 0;
}
