// Tercera cuenta de la seccion 8: esquema AI.W.AII. exh K [PASO]
// Pide los modos en las puntas de los cuatro tramos y letras sueltas entre los huecos.
#include "marco.h"
int main(int c, char** v) {
  inicia(); int K = atoi(v[2]); long paso = c > 3 ? atol(v[3]) : 1, n = 0; Buscador B, B2;
  long sit = 0, c1 = 0, m1 = 0, c2 = 0, m2 = 0, nin = 0, ninP = 0;
  Enumera E; E.corre(K, 2, 2, [&](Origen& o) {
    if (n++ % paso) return; if (!B.tiene(o)) return;
    int p[2] = {-1, -1};
    auto part = [&](int i) { if (p[i] < 0) p[i] = B2.tiene(o.partida(i, 0)) || B2.tiene(o.partida(i, 1)); return p[i] == 1; };
    B.recorre(o, [&](const Destino& Y) {
      int h1 = Y.h1, h2 = Y.h2; if (o.j[0] != h1 || o.j[1] != h2 - 1) return;
      if (!sI(o, Y, h1 - 1) || !sI(o, Y, h1 + 1) || !sII(o, Y, h2 - 2) || !sII(o, Y, h2)) return;
      for (int q = h1 + 1; q + 1 <= h2 - 2; q++) {
        if (!sI(o, Y, q) || !sII(o, Y, q + 1)) continue; sit++;
        V dos = UNO[Y.e[q + 1]] + UNO[Y.e[q + 2]], P = UNO[Y.e[h1]] + UNO[Y.e[h1 + 1]], R = UNO[Y.e[h2]] + UNO[Y.e[h2 + 1]];
        bool a = ge(o.L[q] + P, Y.L[q] + dos), b = ge(Y.L[q + 2] + R, o.L[q + 1] + dos);
        if (a) { c1++; if (!part(0)) m1++; }
        if (b) { c2++; if (!part(1)) m2++; }
        if (!a && !b) { nin++; if (part(0) && part(1)) ninP++; }
      }
    });
  });
  printf("cuenta_w K=%d paso=%ld situaciones=%ld primera=%ld fallas=%ld segunda=%ld fallas=%ld ninguna=%ld (las dos partibles igual: %ld)\n", K, paso, sit, c1, m1, c2, m2, nin, ninP);
}
