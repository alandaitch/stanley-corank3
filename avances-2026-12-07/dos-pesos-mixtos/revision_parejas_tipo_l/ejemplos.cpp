// ejemplos.cpp
// Comprueba los ejemplos del §6 de PAREJAS_TIPO_L.md.
// Cada ejemplo se decide dos veces: con el núcleo y con la fuerza bruta literal.
// Uso: ejemplos
#include "nucleo.h"
#include "literal.h"

static DosPasos* dp;

// Arma una palabra con sus parejas.
static Palabra palabra(int L, std::vector<std::pair<int, int> > pares) {
  Palabra w;
  w.L = L;
  w.npar = (int)pares.size();
  for (int i = 0; i < w.npar; i++) { w.par[i][0] = pares[i].first; w.par[i][1] = pares[i].second; }
  return w;
}
// Busca el índice del bloque de una letra.
static int bloqueDe(const Bloques& bl, int z) {
  for (int i = 0; i < bl.nb; i++) if (bl.la[i] == z || bl.lb[i] == z) return i;
  return -1;
}
// Pasa una lista de letras a una lista de bloques. Una pareja aparece una vez.
static std::vector<int> aBloques(const Bloques& bl, std::vector<int> letras) {
  std::vector<int> r;
  for (size_t i = 0; i < letras.size(); i++) {
    int k = bloqueDe(bl, letras[i]);
    if (r.empty() || r.back() != k) r.push_back(k);
  }
  return r;
}
static void escribe(const Bloques& bl, const std::vector<int>& p) {
  for (size_t i = 0; i < p.size(); i++) {
    if (bl.bs[p[i]] == 2) printf(" [%d %d]", bl.la[p[i]], bl.lb[p[i]]);
    else printf(" %d", bl.la[p[i]]);
  }
}

// Decide una C por fuerza bruta literal. Devuelve la cantidad de continuaciones y si hay cadena.
static void literalDosPasos(const Palabra& wC, const Palabra& wB, const Palabra& wE, const std::vector<int>& letrasC, long& cont, long& vivas, bool lista) {
  Bloques blC, blB, blE;
  armaBloques(blC, wC);
  std::vector<std::vector<int> > pB, pE;
  todas(wB, pB, blB);
  todas(wE, pE, blE);
  std::vector<int> pc_ = aBloques(blC, letrasC);
  Pref prC = prefijos(blC, pc_);
  std::vector<Pref> prE(pE.size());
  for (size_t j = 0; j < pE.size(); j++) prE[j] = prefijos(blE, pE[j]);
  cont = 0; vivas = 0;
  for (size_t i = 0; i < pB.size(); i++) {
    Pref prB = prefijos(blB, pB[i]);
    if (!transLit(prC, prB, wB.L - 1)) continue;
    cont++;
    bool viva = false;
    for (size_t j = 0; j < pE.size() && !viva; j++)
      if (transLit(prB, prE[j], wE.L - 1)) viva = true;
    if (viva) vivas++;
    if (lista) { printf("      continuacion:"); escribe(blB, pB[i]); printf("  %s\n", viva ? "viva" : "muerta"); }
  }
}
static void nucleoDosPasos(const Palabra& wC, const Palabra& wB, const Palabra& wE, const std::vector<int>& letrasC, long& cont, bool& cad) {
  Bloques blC;
  armaBloques(blC, wC);
  Disp d;
  armaDisp(blC, aBloques(blC, letrasC), INC[wB.L - 1], d);
  dp->prepara(wB, wE);
  cad = dp->cadenaTodas(d.o, d.posL);
  cont = dp->ncont;
}

static int malos = 0;
static void pide(bool ok, const char* texto) {
  printf("  %s: %s\n", texto, ok ? "SI" : "NO");
  if (!ok) malos++;
}

int main() {
  iniciaNucleo();
  dp = new DosPasos();
  // Ejemplo 1 (§6, «Bajar la continuación por una pareja»), con c=11.
  {
    printf("Ejemplo 1: c=11, W_11 {1,2},{3,4}; W_10 {1,5},{6,7}; W_9 {0,8}; C = 1 3 6 7 4 5 2 [0 8]\n");
    Palabra wE = palabra(11, {{1, 2}, {3, 4}});
    Palabra wB = palabra(10, {{1, 5}, {6, 7}});
    Palabra wC = palabra(9, {{0, 8}});
    Palabra wC0 = palabra(9, {});
    std::vector<int> c1 = {1, 3, 6, 7, 4, 5, 2, 0, 8};
    std::vector<int> c2 = {1, 3, 6, 7, 4, 5, 2, 8, 0};
    long cont, vivas, contN; bool cadN;
    literalDosPasos(wC, wB, wE, c1, cont, vivas, true);
    nucleoDosPasos(wC, wB, wE, c1, contN, cadN);
    printf("    literal: %ld continuaciones, %ld vivas. nucleo: %ld continuaciones, cadena %d\n", cont, vivas, contN, (int)cadN);
    pide(cont > 0 && vivas == 0 && contN == cont && !cadN, "C es una falla de dos pasos");
    literalDosPasos(wC0, wB, wE, c1, cont, vivas, false);
    nucleoDosPasos(wC0, wB, wE, c1, contN, cadN);
    printf("    partida 0 8: literal %ld continuaciones, %ld vivas. nucleo: %ld, cadena %d\n", cont, vivas, contN, (int)cadN);
    pide(cont > 0 && vivas == 0 && contN == cont && !cadN, "la partida ... 0 8 es una falla de dos pasos");
    literalDosPasos(wC0, wB, wE, c2, cont, vivas, false);
    nucleoDosPasos(wC0, wB, wE, c2, contN, cadN);
    printf("    partida 8 0: literal %ld continuaciones, %ld vivas. nucleo: %ld, cadena %d\n", cont, vivas, contN, (int)cadN);
    pide(cont > 0 && vivas == 0 && contN == cont && !cadN, "la partida ... 8 0 es una falla de dos pasos");
    printf("  Ejemplo 2 («Unir letras vecinas»): es el ejemplo 1 leido al reves. Sale de las tres lineas de arriba.\n");
  }
  // Ejemplo 3 (§6, «Salir del régimen en un paso»).
  {
    printf("Ejemplo 3: D = 0 2 3 4 1; destino W_6 con {2,3} y {4,5}; (p,h,r,r')=(0,1,2,4)\n");
    Palabra wD = palabra(5, {});
    Palabra wF = palabra(6, {{2, 3}, {4, 5}});
    Bloques blD, blF;
    armaBloques(blD, wD);
    std::vector<std::vector<int> > pF;
    todas(wF, pF, blF);
    Pref prD = prefijos(blD, aBloques(blD, {0, 2, 3, 4, 1}));
    long cont = 0; bool unicaEsLaDicha = false, enTramo = true;
    for (size_t i = 0; i < pF.size(); i++) {
      Pref prF = prefijos(blF, pF[i]);
      if (!transLit(prD, prF, 5)) continue;
      cont++;
      printf("      continuacion:"); escribe(blF, pF[i]); printf("\n");
      // Lugar de cada bloque.
      int lug[6];
      for (size_t j = 0; j < pF[i].size(); j++) { lug[blF.la[pF[i][j]]] = (int)j; lug[blF.lb[pF[i][j]]] = (int)j; }
      int lo = lug[0] < lug[1] ? lug[0] : lug[1], hi = lug[0] < lug[1] ? lug[1] : lug[0];
      if (!(lo < lug[2] && lug[2] < hi && lo < lug[4] && lug[4] < hi)) enTramo = false;
      std::vector<int> dicha = aBloques(blF, {0, 2, 3, 4, 5, 1});
      if (pF[i] == dicha) unicaEsLaDicha = true;
    }
    // El paso suelto del núcleo.
    UnPaso* up = new UnPaso();
    up->prepara(wF);
    Disp d;
    armaDisp(blD, aBloques(blD, {0, 2, 3, 4, 1}), INC[5], d);
    up->ordena(d.posL);
    bool hay = up->existe(d.o);
    printf("    literal: %ld continuaciones. nucleo: continuacion %d\n", cont, (int)hay);
    pide(cont == 1 && unicaEsLaDicha && hay, "la unica continuacion es 0 [2 3] [4 5] 1");
    pide(enTramo, "en toda continuacion, r y r' estan entre p y h");
  }
  printf("%s\n", malos == 0 ? "TODO BIEN" : "HAY DIFERENCIAS CON LA NOTA");
  printf("segundos de procesador: %.1f\n", segundos());
  return malos != 0;
}
