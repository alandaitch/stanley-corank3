// tres_pasos.cpp
// Dato de tres pasos del §5 de PAREJAS_TIPO_L.md.
// Ventanas: tipo L con (K1) y (K2), y dos parejas con los pesos de (a) en W_{c-2}.
// Paso 1: decide «cerrada» en toda disposición C de W_{c-2}.
// Paso 2: recorre toda palabra W_{c-3} y toda disposición D suya.
//         Lista toda continuación C' de D en W_{c-2}.
//         Cuenta los pares (C, D) con C cerrada y D -> C.
//         Pide: una D con una continuación cerrada tiene otra con cadena.
// Dos caminos para el paso 2:
//   directo (por defecto): prueba D -> C con cada C cerrada, prefijo por prefijo.
//           Después busca una continuación de D que no sea cerrada.
//   e:      lista toda continuación de D y la busca en la tabla de cerradas.
// Los dos caminos tienen que dar las mismas cuentas.
// La letra f cambia la pregunta. Es el enunciado de un solo paso del §7 de la nota:
//   «si D -> C y C tiene la forma del §3, hay C' con D -> C' fuera de esa forma».
//   Con f, el conjunto marcado es el de las C con la forma, no el de las cerradas.
//   Una excepción es una D con alguna continuación, y todas con la forma.
// Uso: tres_pasos c [mod res] [e|f]
#include "nucleo.h"

struct Ventana {
  int c, L;
  int u, v, x, y, p, h, r, rr;
  int par[2][2];
  int mEsp;   // máscara de las letras especiales
};

// Forma del §3 de la nota: régimen, dos parejas con (a) y lados opuestos, y (c).
// Escrita de nuevo desde el texto. No comparte código con tipo_l.cpp.
static bool tieneForma(const Ventana& w, const int* pos) {
  int pp = pos[w.p], ph = pos[w.h], pr = pos[w.r], ps = pos[w.rr];
  int lo = pp < ph ? pp : ph, hi = pp < ph ? ph : pp;
  if (!(lo < pr && pr < hi && lo < ps && ps < hi)) return false;   // régimen
  int lado[2];
  const int cuatro[4] = {w.p, w.h, w.r, w.rr};
  for (int i = 0; i < 2; i++) {
    int a = w.par[i][0], b = w.par[i][1];
    if (!(b > w.rr && (a < w.r || a > w.rr))) return false;        // (a1)
    int q = pos[a];
    bool antes = false, despues = false;
    for (int j = 0; j < 4; j++) {
      int z = cuatro[j];
      if (z == a || z == b) continue;
      if (pos[z] < q) antes = true;
      if (pos[z] > q) despues = true;
    }
    if (antes && despues) return false;                            // (a2)
    lado[i] = antes ? 1 : 0;                                       // 0: izquierda; 1: derecha
    int afuera = 0;
    for (int z = 0; z < w.L; z++) {
      if (!(w.mEsp >> z & 1) || z == a || z == b) continue;
      if (lado[i] == 0 ? pos[z] < q : pos[z] > q) afuera++;
    }
    if (afuera > (a > w.rr ? 1 : 0)) return false;                 // (a3)
  }
  if (lado[0] == lado[1]) return false;                            // lados opuestos
  int dr = pr > pp ? pr - pp : pp - pr, ds = ps > pp ? ps - pp : pp - ps;
  int rho = dr > ds ? pr : ps;
  int l = pp < rho ? pp : rho, h2 = pp < rho ? rho : pp;
  for (int z = 0; z < w.L; z++) {
    if (!(w.mEsp >> z & 1) || z == w.r || z == w.rr) continue;
    if (l < pos[z] && pos[z] < h2) return false;                   // (c)
  }
  return true;
}

static DosPasos* dp;
static std::vector<bool> cerrada;   // por clave de la lista de bloques

// Lista toda continuación de un origen. Guarda los conjuntos sin continuación.
struct Lista {
  Bloques d;
  u32 sello[1 << MAXL];
  u32 gen;
  const Origen* o;
  long ncerr, nab;
  void prepara(const Palabra& w) { armaBloques(d, w); memset(sello, 0, sizeof(sello)); gen = 0; }
  long baja(int V, u64 cv, int t, u32 clave) {
    if (t == d.L) {
      if (cerrada[clave]) ncerr++; else nab++;
      return 1;
    }
    if (sello[V] == gen) return 0;
    long suma = 0;
    for (int k = 0; k < d.nb; k++) {
      if (V & d.bm[k]) continue;
      u64 cw = cv + d.bi[k];
      if (d.bs[k] == 1) {
        if (o->es[t] && !cabe(o->cp[t], cv) && !cabe(cw, o->cg[t])) continue;
        suma += baja(V | d.bm[k], cw, t + 1, clave * 8 + k);
      } else {
        if (t + 2 > d.L) continue;
        if (o->es[t] && !cabe(o->cp[t], cv)) continue;
        if (o->es[t + 1] && !cabe(cw, o->cg[t + 1])) continue;
        suma += baja(V | d.bm[k], cw, t + 2, clave * 8 + k);
      }
    }
    if (suma == 0) sello[V] = gen;
    return suma;
  }
  void corre(const Origen& org) {
    o = &org;
    gen++;
    ncerr = nab = 0;
    baja(0, 0, 0, 0);
  }
};
static Lista* li;
static bool gEnumera = false;
static bool gForma = false;
static std::vector<Origen> gCerrPref;   // prefijos de cada C cerrada de la ventana

// Transición directa entre dos disposiciones dadas.
static bool transicion(const Origen& D, const Origen& C, int LD) {
  for (int s = 0; s <= LD; s++) {
    if (!D.es[s]) continue;
    bool ok = (C.es[s] && cabe(D.cp[s], C.cp[s])) || (C.es[s + 1] && cabe(C.cp[s + 1], D.cg[s]));
    if (!ok) return false;
  }
  return true;
}

// Busca una continuación que no sea cerrada. Corta en la primera.
struct Busca {
  Bloques d;
  u32 sello[1 << MAXL];
  u32 gen;
  const Origen* o;
  void prepara(const Palabra& w) { armaBloques(d, w); memset(sello, 0, sizeof(sello)); gen = 0; }
  // Devuelve 2 si halló una no cerrada, 1 si vio alguna continuación, 0 si ninguna.
  int baja(int V, u64 cv, int t, u32 clave) {
    if (t == d.L) return cerrada[clave] ? 1 : 2;
    if (sello[V] == gen) return 0;
    int vio = 0;
    for (int k = 0; k < d.nb; k++) {
      if (V & d.bm[k]) continue;
      u64 cw = cv + d.bi[k];
      int r;
      if (d.bs[k] == 1) {
        if (o->es[t] && !cabe(o->cp[t], cv) && !cabe(cw, o->cg[t])) continue;
        r = baja(V | d.bm[k], cw, t + 1, clave * 8 + k);
      } else {
        if (t + 2 > d.L) continue;
        if (o->es[t] && !cabe(o->cp[t], cv)) continue;
        if (o->es[t + 1] && !cabe(cw, o->cg[t + 1])) continue;
        r = baja(V | d.bm[k], cw, t + 2, clave * 8 + k);
      }
      if (r == 2) return 2;
      if (r == 1) vio = 1;
    }
    if (!vio) sello[V] = gen;
    return vio;
  }
  bool hayAbierta(const Origen& org) {
    o = &org;
    gen++;
    return baja(0, 0, 0, 0) == 2;
  }
};
static Busca* bu;

static long gVent = 0, gVentCerr = 0, gCerr = 0, gPares = 0, gD = 0, gDcon = 0, gExc = 0, gPalabras = 0;
static long gMinAb = 1 << 30, gCont = 0, gCerrCont = 0;

template <class F>
static void emparejamientos(int L, int desde, int usadas, Palabra& w, F& f) {
  f();
  for (int a = desde; a < L; a++) if (!(usadas >> a & 1))
    for (int b = a + 1; b < L; b++) if (!(usadas >> b & 1)) {
      w.par[w.npar][0] = a; w.par[w.npar][1] = b; w.npar++;
      emparejamientos(L, a + 1, usadas | 1 << a | 1 << b, w, f);
      w.npar--;
    }
}

static void procesa(const Ventana& w) {
  gVent++;
  Palabra wC, wB, wE;
  wC.L = w.L; wC.npar = 2;
  for (int i = 0; i < 2; i++) { wC.par[i][0] = w.par[i][0]; wC.par[i][1] = w.par[i][1]; }
  wB.L = w.c - 1; wB.npar = 2;
  wB.par[0][0] = w.p; wB.par[0][1] = w.h; wB.par[1][0] = w.r; wB.par[1][1] = w.rr;
  wE.L = w.c; wE.npar = 2;
  wE.par[0][0] = w.u; wE.par[0][1] = w.v; wE.par[1][0] = w.x; wE.par[1][1] = w.y;
  Bloques blC;
  armaBloques(blC, wC);
  dp->prepara(wB, wE);
  // Paso 1: toda disposición de W_{c-2}, también fuera del régimen.
  cerrada.assign((size_t)1 << (3 * blC.nb), false);
  gCerrPref.clear();
  long cerr = 0, cerrCont = 0;
  Disp d;
  auto sinPoda = [](Disp&, int, int, int) { return true; };
  auto hojaC = [&](Disp& dd) {
    if (gForma) {
      if (!tieneForma(w, dd.posB)) return;
      u32 clave = 0;
      for (int i = 0; i < dd.nb; i++) clave = clave * 8 + dd.ord[i];
      cerrada[clave] = true;
      gCerrPref.push_back(dd.o);
      cerr++;
      return;
    }
    if (dp->cadena(dd.o, dd.posL)) return;
    u32 clave = 0;
    for (int i = 0; i < dd.nb; i++) clave = clave * 8 + dd.ord[i];
    cerrada[clave] = true;
    gCerrPref.push_back(dd.o);
    cerr++;
    if (dp->ncont > 0) cerrCont++;
  };
  recorre(blC, INC[w.c - 2], d, sinPoda, hojaC);
  gCerr += cerr;
  gCerrCont += cerrCont;
  if (cerr == 0) return;
  gVentCerr++;
  // Paso 2: toda palabra W_{c-3} y toda disposición suya.
  li->prepara(wC);
  bu->prepara(wC);
  Palabra wD;
  wD.L = w.c - 3; wD.npar = 0;
  u64 incNueva = INC[w.c - 3];
  auto porPalabra = [&]() {
    gPalabras++;
    Bloques blD;
    armaBloques(blD, wD);
    Disp e;
    auto hojaD = [&](Disp& ee) {
      gD++;
      long ncerr = 0;
      bool sinAbierta;
      if (gEnumera) {
        li->corre(ee.o);
        gCont += li->ncerr + li->nab;
        ncerr = li->ncerr;
        if (ncerr == 0) return;
        if (li->nab < gMinAb) gMinAb = li->nab;
        sinAbierta = (li->nab == 0);
      } else {
        for (size_t i = 0; i < gCerrPref.size(); i++)
          if (transicion(ee.o, gCerrPref[i], w.c - 3)) ncerr++;
        if (ncerr == 0) return;
        sinAbierta = !bu->hayAbierta(ee.o);
      }
      gDcon++;
      gPares += ncerr;
      if (sinAbierta) {
        gExc++;
        if (gExc <= 12) {
          printf("  EXCEPCION: c=%d cima {%d,%d},{%d,%d} W_{c-1} {%d,%d},{%d,%d} W_{c-2} {%d,%d},{%d,%d}; D =", w.c, w.u, w.v, w.x, w.y, w.p, w.h, w.r, w.rr, w.par[0][0], w.par[0][1], w.par[1][0], w.par[1][1]);
          for (int i = 0; i < ee.nb; i++) { int k = ee.ord[i]; if (blD.bs[k] == 2) printf(" [%d %d]", blD.la[k], blD.lb[k]); else printf(" %d", blD.la[k]); }
          printf("\n");
        }
      }
    };
    recorre(blD, incNueva, e, sinPoda, hojaD);
  };
  emparejamientos(wD.L, 0, 0, wD, porPalabra);
}

int main(int argc, char** argv) {
  if (argc < 2) { printf("uso: tres_pasos c [mod res]\n"); return 1; }
  iniciaNucleo();
  int c = atoi(argv[1]);
  int mod = 1, res = 0;
  if (argc >= 4 && argv[2][0] != 'e' && argv[2][0] != 'f') { mod = atoi(argv[2]); res = atoi(argv[3]); }
  if (!strcmp(argv[argc - 1], "e")) gEnumera = true;
  if (!strcmp(argv[argc - 1], "f")) gForma = true;
  if (c < 9 || c > 12) { printf("c fuera de rango\n"); return 1; }
  dp = new DosPasos();
  li = new Lista();
  bu = new Busca();
  Ventana w;
  w.c = c; w.L = c - 2;
  long idx = 0, total = 0;
  for (w.u = 0; w.u <= c - 4; w.u++) for (w.v = w.u + 1; w.v <= c - 4; w.v++) for (w.x = w.v + 1; w.x <= c - 4; w.x++) for (w.y = w.x + 1; w.y <= c - 4; w.y++)
    for (w.p = 0; w.p <= c - 3; w.p++) for (w.h = w.p + 1; w.h <= c - 3; w.h++) for (w.r = w.h + 1; w.r <= c - 3; w.r++) for (w.rr = w.r + 1; w.rr <= c - 3; w.rr++) {
      if (w.h <= w.y) continue;
      // Dos parejas disjuntas {a1,b1}, {a2,b2} con los pesos de (a).
      for (int a1 = 0; a1 < w.L; a1++) for (int b1 = a1 + 1; b1 < w.L; b1++) {
        if (!(b1 > w.rr && (a1 < w.r || a1 > w.rr))) continue;
        for (int a2 = a1 + 1; a2 < w.L; a2++) for (int b2 = a2 + 1; b2 < w.L; b2++) {
          if (a2 == b1 || b2 == b1) continue;
          if (!(b2 > w.rr && (a2 < w.r || a2 > w.rr))) continue;
          total++;
          long yo = idx++;
          if (yo % mod != res) continue;
          w.par[0][0] = a1; w.par[0][1] = b1; w.par[1][0] = a2; w.par[1][1] = b2;
          w.mEsp = 1 << w.u | 1 << w.v | 1 << w.x | 1 << w.y | 1 << w.p | 1 << w.h | 1 << w.r | 1 << w.rr;
          procesa(w);
        }
      }
    }
  printf("tres_pasos c=%d reparto=%d/%d camino=%s\n", c, res, mod, gEnumera ? "lista toda continuacion" : "directo");
  if (gForma) printf("PREGUNTA CAMBIADA: donde dice cerrada, leer «con la forma del §3». Una excepcion es una D con toda continuacion en la forma.\n");
  printf("ventanas con dos parejas de los pesos de (a): %ld; recorridas: %ld\n", total, gVent);
  printf("ventanas con cerradas: %ld; cerradas: %ld; cerradas con continuacion: %ld\n", gVentCerr, gCerr, gCerrCont);
  printf("palabras W_{c-3} recorridas: %ld; disposiciones D: %ld; transiciones D -> C' listadas: %ld\n", gPalabras, gD, gCont);
  printf("D con alguna continuacion cerrada: %ld\n", gDcon);
  printf("pares (C, D) con C cerrada y D -> C: %ld\n", gPares);
  if (gEnumera) printf("minimo de continuaciones con cadena de una D asi: %ld\n", gDcon ? gMinAb : -1);
  printf("excepciones (D sin otra continuacion con cadena): %ld\n", gExc);
  printf("%s\n", gExc == 0 ? "SIN EXCEPCIONES" : "HAY EXCEPCIONES");
  printf("segundos de procesador: %.1f\n", segundos());
  return 0;
}
