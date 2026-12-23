// Lema de insercion. exh K: todo origen con K letras de mas. azar K CASOS SEMILLA.
// Comprueba la conclusion por busqueda directa y la construccion de la prueba, con cada continuacion.
#include "marco.h"
int main(int c, char** v) {
  inicia(); int K = atoi(v[2]); bool exh = !strcmp(v[1], "exh"); Buscador B, B2;
  long orig = 0, con = 0, ins = 0, mal = 0, conts = 0, cons = 0, malc = 0, porI = 0, porII = 0, punta0 = 0, puntaN = 0, junto = 0;
  long paso = exh ? (c > 3 ? atol(v[3]) : 1) : 1;
  auto uno = [&](Origen& o) {
    orig++; if (!B.tiene(o)) return; con++;
    for (int m = 0; m <= o.N; m++) if (o.fr[m]) for (int z = 0; z < 9; z += 2) {
      ins++; if ((m > 0 && !o.fr[m - 1]) || (m < o.N && !o.fr[m + 1])) junto++;
      Origen p = o.inserta(m, z); if (!B2.tiene(p)) { mal++; printf("FALLA %s lugar %d rango %d\n", o.txt().c_str(), m, z); }
    }
    if (con % paso) return;
    B.recorre(o, [&](const Destino& Y) {
      conts++;
      for (int m = 0; m <= o.N; m++) if (o.fr[m]) {
        bool i = sI(o, Y, m), ii = sII(o, Y, m); if (!i && !ii) { malc++; continue; }
        int d = i ? m : m + 1; (i ? porI : porII)++; if (!m) punta0++; if (m == o.N) puntaN++;
        for (int z = 0; z < 9; z += 2) {
          Destino W = Y; W.M = Y.M + 1; for (int x = Y.M; x > d; x--) W.e[x + 1] = Y.e[x]; W.e[d + 1] = z;
          if (Y.h1 > d) W.h1++; if (Y.h2 > d) W.h2++; W.cierra(); cons++;
          if (!continua(o.inserta(m, z), W)) { malc++; printf("FALLA CONSTRUCCION %s\n", o.txt().c_str()); }
        }
      }
    });
  };
  if (exh) { Enumera E; E.corre(K, 0, 99, uno); }
  else { std::mt19937_64 g(atol(v[4])); long n = atol(v[3]); paso = 20; Origen o; for (long i = 0; i < n; i++) if (azar(g, K, int(g() % (K / 2 + 3)), o)) uno(o); }
  printf("insercion %s K=%d origenes=%ld con_continuacion=%ld inserciones=%ld junto_a_pareja=%ld fallas=%ld\n", v[1], K, orig, con, ins, junto, mal);
  printf("  construccion: 1 de cada %ld origenes, continuaciones=%ld inserciones=%ld fallas=%ld lugares_por_I=%ld solo_por_II=%ld m0=0:%ld m0=N:%ld\n", paso, conts, cons, malc, porI, porII, punta0, puntaN);
}
