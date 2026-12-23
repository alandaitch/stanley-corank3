// Dato central. exh K PMIN PMAX [PARTE PARTES] o azar K CASOS SEMILLA PMIN PMAX.
// Cuenta origenes con continuacion y sin pareja partible, por cantidad de parejas.
#include "marco.h"
int main(int c, char** v) {
  inicia(); int K = atoi(v[2]); bool exh = !strcmp(v[1], "exh"); Buscador B;
  long tot[8] = {0}, con[8] = {0}, sin[8] = {0}, n = 0; long parte = exh && c > 6 ? atol(v[5]) : 0, partes = exh && c > 6 ? atol(v[6]) : 1;
  auto uno = [&](Origen& o) {
    if (n++ % partes != parte) return;
    tot[o.np]++; if (!B.tiene(o)) return; con[o.np]++;
    for (int i = 0; i < o.np; i++) for (int r = 0; r < 2; r++) if (B.tiene(o.partida(i, r))) return;
    sin[o.np]++; if (o.np >= 2) printf("SIN PARTIBLE %s\n", o.txt().c_str());
  };
  if (exh) { Enumera E; E.corre(K, atoi(v[3]), atoi(v[4]), uno); }
  else { std::mt19937_64 g(atol(v[4])); int a = atoi(v[5]), b = atoi(v[6]); Origen o; for (long i = 0; i < atol(v[3]); i++) if (azar(g, K, a + int(g() % (b - a + 1)), o)) uno(o); }
  printf("partibles"); for (int i = 1; i < c; i++) printf(" %s", v[i]); printf("\n");
  for (int p = 0; p < 8; p++) if (tot[p]) printf("  parejas=%d origenes=%ld con_continuacion=%ld sin_partible=%ld\n", p, tot[p], con[p], sin[p]);
}
