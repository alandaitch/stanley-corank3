// inserta.cpp
// Busca una cerrada con dos parejas y con continuación, en ventanas con letras genéricas.
// Camino: lee las cerradas de los casos finales (salida de tipo_l con la opción d).
// Inserta g letras genéricas de todas las formas: todo peso y todo lugar.
// Por la Proposición R, toda cerrada con dos parejas y g letras genéricas sale así:
// quitar sus letras genéricas da una cerrada de un caso final.
// Para cada candidata: decide si tiene continuación. Si la tiene, decide si tiene cadena.
// Una candidata sin cadena es cerrada. El programa cuenta las cerradas con continuación.
// Uso: inserta archivo g [mod res]
#include "nucleo.h"

static DosPasos* dp;
static UnPaso* up;
static long gCand = 0, gCerr = 0, gConCont = 0, gAbiertas = 0, gLineas = 0, gVentanas = 0;

struct Caso {
  int c, u, v, x, y, p, h, r, rr, npar;
  int par[8][2];
  std::vector<int> sec;
};

static void evalua(const Caso& k, const Bloques& bl, const Disp& d, int cNuevo) {
  gCand++;
  up->ordena(d.posL);
  if (!up->existe(d.o)) { gCerr++; return; }
  if (dp->cadena(d.o, d.posL)) { gAbiertas++; return; }
  gCerr++;
  gConCont++;
  if (gConCont <= 20) {
    printf("  CERRADA CON CONTINUACION (c=%d, %ld continuaciones). Caso final de origen: c=%d cima {%d,%d},{%d,%d}. C =", cNuevo, dp->ncont, k.c, k.u, k.v, k.x, k.y);
    for (int i = 0; i < d.nb; i++) {
      int b = d.ord[i];
      if (bl.bs[b] == 2) printf(" [%d %d]", bl.la[b], bl.lb[b]);
      else printf(" %d", bl.la[b]);
    }
    printf("\n");
  }
}

// Intercala los bloques viejos, en su orden, con las letras genéricas, en todo orden.
static void intercala(const Caso& k, const Bloques& bl, const std::vector<int>& viejos, const std::vector<int>& gen, Disp& d, int iv, int usadasG, int i, int t, u64 cv, u64 incNueva, int cNuevo) {
  if (i == bl.nb) { evalua(k, bl, d, cNuevo); return; }
  for (int op = -1; op < (int)gen.size(); op++) {
    int b;
    if (op < 0) { if (iv >= (int)viejos.size()) continue; b = viejos[iv]; }
    else { if (usadasG >> op & 1) continue; b = gen[op]; }
    d.ord[i] = b;
    d.posB[bl.la[b]] = d.posB[bl.lb[b]] = i;
    d.posL[bl.la[b]] = d.posL[bl.lb[b]] = t;
    u64 cw = cv + bl.bi[b];
    int t2 = t + bl.bs[b];
    if (bl.bs[b] == 2) d.o.es[t + 1] = false;
    d.o.es[t2] = true;
    d.o.cp[t2] = cw;
    d.o.cg[t2] = cw + incNueva;
    intercala(k, bl, viejos, gen, d, op < 0 ? iv + 1 : iv, op < 0 ? usadasG : usadasG | 1 << op, i + 1, t2, cw, incNueva, cNuevo);
  }
}

static void procesa(const Caso& k, int g) {
  int L0 = k.c - 2, L = L0 + g, cNuevo = k.c + g;
  // Toda elección de los pesos de las letras genéricas.
  std::vector<int> G(g);
  for (int i = 0; i < g; i++) G[i] = i;
  while (true) {
    int mG = 0;
    for (int i = 0; i < g; i++) mG |= 1 << G[i];
    int mapa[16], sig = 0;
    for (int z = 0; z < L; z++) if (!(mG >> z & 1)) mapa[sig++] = z;
    Palabra wC, wB, wE;
    wC.L = L; wC.npar = k.npar;
    for (int i = 0; i < k.npar; i++) { wC.par[i][0] = mapa[k.par[i][0]]; wC.par[i][1] = mapa[k.par[i][1]]; }
    wB.L = L + 1; wB.npar = 2;
    wB.par[0][0] = mapa[k.p]; wB.par[0][1] = mapa[k.h]; wB.par[1][0] = mapa[k.r]; wB.par[1][1] = mapa[k.rr];
    wE.L = L + 2; wE.npar = 2;
    wE.par[0][0] = mapa[k.u]; wE.par[0][1] = mapa[k.v]; wE.par[1][0] = mapa[k.x]; wE.par[1][1] = mapa[k.y];
    dp->cambia(wB, wE);
    up->cambia(wB);
    gVentanas++;
    Bloques bl;
    armaBloques(bl, wC);
    int bloqueDe[16];
    for (int i = 0; i < bl.nb; i++) { bloqueDe[bl.la[i]] = i; bloqueDe[bl.lb[i]] = i; }
    std::vector<int> viejos, gen;
    for (size_t i = 0; i < k.sec.size(); i++) {
      int b = bloqueDe[mapa[k.sec[i]]];
      if (viejos.empty() || viejos.back() != b) viejos.push_back(b);
    }
    for (int i = 0; i < g; i++) gen.push_back(bloqueDe[G[i]]);
    Disp d;
    d.nb = bl.nb;
    d.o.es[0] = true; d.o.cp[0] = 0; d.o.cg[0] = INC[cNuevo - 2];
    intercala(k, bl, viejos, gen, d, 0, 0, 0, 0, 0, INC[cNuevo - 2], cNuevo);
    // Siguiente combinación.
    int i = g - 1;
    while (i >= 0 && G[i] == L - g + i) i--;
    if (i < 0) break;
    G[i]++;
    for (int j = i + 1; j < g; j++) G[j] = G[j - 1] + 1;
  }
}

int main(int argc, char** argv) {
  if (argc < 3) { printf("uso: inserta archivo g [mod res]\n"); return 1; }
  iniciaNucleo();
  int g = atoi(argv[2]);
  int mod = 1, res = 0;
  if (argc >= 5) { mod = atoi(argv[3]); res = atoi(argv[4]); }
  dp = new DosPasos();
  up = new UnPaso();
  Palabra w0; w0.L = 2; w0.npar = 0;
  dp->prepara(w0, w0);
  up->prepara(w0);
  FILE* f = fopen(argv[1], "r");
  if (!f) { printf("no puedo abrir el archivo\n"); return 1; }
  char linea[512];
  long n = 0;
  int cFinal = 0;
  while (fgets(linea, sizeof(linea), f)) {
    if (strncmp(linea, "CERRADA", 7)) continue;
    long yo = n++;
    if (yo % mod != res) continue;
    Caso k;
    int pos = 0, leidos = 0;
    sscanf(linea + 7, "%d %d %d %d %d %d %d %d %d %d%n", &k.c, &k.u, &k.v, &k.x, &k.y, &k.p, &k.h, &k.r, &k.rr, &k.npar, &leidos);
    pos = 7 + leidos;
    for (int i = 0; i < k.npar; i++) { sscanf(linea + pos, "%d %d%n", &k.par[i][0], &k.par[i][1], &leidos); pos += leidos; }
    while (linea[pos] && linea[pos] != ':') pos++;
    pos++;
    int z;
    while (sscanf(linea + pos, "%d%n", &z, &leidos) == 1) { k.sec.push_back(z); pos += leidos; }
    if ((int)k.sec.size() != k.c - 2) { printf("renglon mal formado\n"); return 1; }
    if (k.c + g > 14) { printf("c fuera de rango\n"); return 1; }
    cFinal = k.c;
    gLineas++;
    procesa(k, g);
  }
  fclose(f);
  printf("inserta: casos finales con c=%d, %d letras genericas, ventanas con c=%d, reparto=%d/%d\n", cFinal, g, cFinal + g, res, mod);
  printf("cerradas finales leidas: %ld (de %ld)\n", gLineas, n);
  printf("pares (cerrada final, pesos de las genericas): %ld\n", gVentanas);
  printf("candidatas: %ld\n", gCand);
  printf("candidatas con cadena: %ld\n", gAbiertas);
  printf("cerradas: %ld\n", gCerr);
  printf("cerradas con continuacion: %ld\n", gConCont);
  printf("%s\n", gConCont == 0 ? "NINGUNA CERRADA CON CONTINUACION" : "HAY CERRADAS CON CONTINUACION");
  printf("segundos de procesador: %.1f\n", segundos());
  return 0;
}
