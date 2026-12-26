// obstruccion_literal.cpp
// Dato de la «obstrucción local» del §6 de PAREJAS_TIPO_L.md, por fuerza bruta literal.
// Toma una C cerrada y sin continuación. Recorre toda disposición B de W_{c-1}.
// Anota qué prefijos de C quedan sin servidor en cada B.
// Informa, para cada prefijo propio y no vacío de C:
//   si alguna B sirve todo prefijo de C salvo ese.
// No usa la búsqueda del núcleo: solo las definiciones literales de literal.h.
// Uso: obstruccion_literal
#include "nucleo.h"
#include "literal.h"

static Palabra palabra(int L, std::vector<std::pair<int, int> > pares) {
  Palabra w;
  w.L = L;
  w.npar = (int)pares.size();
  for (int i = 0; i < w.npar; i++) { w.par[i][0] = pares[i].first; w.par[i][1] = pares[i].second; }
  return w;
}
static std::vector<int> aBloques(const Bloques& bl, std::vector<int> letras) {
  std::vector<int> r;
  for (size_t i = 0; i < letras.size(); i++) {
    int k = -1;
    for (int j = 0; j < bl.nb; j++) if (bl.la[j] == letras[i] || bl.lb[j] == letras[i]) k = j;
    if (r.empty() || r.back() != k) r.push_back(k);
  }
  return r;
}

static int malos = 0;

// esperado: máscara de los tamaños de prefijo que alcanzan, según el núcleo (tipo_l con la opción o).
static void caso(const char* nombre, const Palabra& wC, const Palabra& wB, std::vector<int> letrasC, int esperado) {
  Bloques blC, blB;
  armaBloques(blC, wC);
  std::vector<std::vector<int> > pB;
  todas(wB, pB, blB);
  Pref prC = prefijos(blC, aBloques(blC, letrasC));
  int n = wB.L - 1;
  long continuaciones = 0;
  int alcanza = 0;       // tamaños s tales que alguna B falla solo en el prefijo de s letras
  int minFaltan = 99;
  for (size_t i = 0; i < pB.size(); i++) {
    Pref prB = prefijos(blB, pB[i]);
    int falta = 0, cuantos = 0;
    for (int s = 0; s <= prC.L; s++) {
      if (prC.m[s] < 0) continue;
      bool ok = false;
      if (prB.m[s] >= 0 && sirveLit(prB.m[s], prC.m[s], n)) ok = true;
      if (!ok && prB.m[s + 1] >= 0 && sirveLit(prB.m[s + 1], prC.m[s], n)) ok = true;
      if (!ok) { falta |= 1 << s; cuantos++; }
    }
    if (cuantos == 0) continuaciones++;
    if (cuantos == 1) alcanza |= falta;
    if (cuantos < minFaltan) minFaltan = cuantos;
  }
  printf("%s\n", nombre);
  printf("  disposiciones B: %zu; continuaciones de C: %ld; minimo de prefijos sin servidor: %d\n", pB.size(), continuaciones, minFaltan);
  printf("  prefijos propios de C, por tamano:");
  int ultimo = -1;
  for (int s = 1; s < prC.L; s++) if (prC.m[s] >= 0) { printf(" %d", s); ultimo = s; }
  printf("\n  tamanos s con una B que sirve todo prefijo salvo el de s letras:");
  for (int s = 0; s <= prC.L; s++) if (alcanza >> s & 1) printf(" %d", s);
  printf("\n  el ultimo prefijo propio (%d letras) %s\n", ultimo, (alcanza >> ultimo & 1) ? "alcanza" : "NO alcanza");
  bool igual = (alcanza == esperado) && continuaciones == 0;
  printf("  coincide con el nucleo: %s\n", igual ? "SI" : "NO");
  if (!igual) malos++;
}

static int mascara(std::vector<int> tam) { int m = 0; for (size_t i = 0; i < tam.size(); i++) m |= 1 << tam[i]; return m; }

int main() {
  iniciaNucleo();
  // c=11: cima {0,1},{2,3}; W_10 {0,4},{5,6}; W_9 {0,7},{1,8}.
  caso("c=11, W_11 {0,1},{2,3}; W_10 {0,4},{5,6}; W_9 {0,7},{1,8}; C = [0 7] 5 6 2 3 4 [1 8]",
       palabra(9, {{0, 7}, {1, 8}}), palabra(10, {{0, 4}, {5, 6}}), {0, 7, 5, 6, 2, 3, 4, 1, 8}, mascara({2, 3, 4, 5, 6, 7}));
  // c=12: cima {0,1},{2,3}; W_11 {1,4},{5,6}; W_10 {1,7},{8,9}.
  caso("c=12, W_12 {0,1},{2,3}; W_11 {1,4},{5,6}; W_10 {1,7},{8,9}; C = [1 7] 5 6 2 3 4 [8 9] 0",
       palabra(10, {{1, 7}, {8, 9}}), palabra(11, {{1, 4}, {5, 6}}), {1, 7, 5, 6, 2, 3, 4, 8, 9, 0}, mascara({2, 3, 4, 5, 6, 7}));
  caso("c=12, las mismas palabras; C = [1 7] 5 6 2 3 4 0 [8 9]",
       palabra(10, {{1, 7}, {8, 9}}), palabra(11, {{1, 4}, {5, 6}}), {1, 7, 5, 6, 2, 3, 4, 0, 8, 9}, mascara({2, 3, 4, 5, 6, 7}));
  printf("%s\n", malos == 0 ? "TODO BIEN" : "HAY DIFERENCIAS CON EL NUCLEO");
  printf("segundos de procesador: %.1f\n", segundos());
  return malos != 0;
}
