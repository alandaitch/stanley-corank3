// Las dos cuentas de la seccion 8: hueco KP y centro K1. "La misma Y" se toma literal.
// exh K [PASO]
#include "marco.h"
int main(int c, char** v) {
  inicia(); int K = atoi(v[2]); long paso = c > 3 ? atol(v[3]) : 1, n = 0; Buscador B;
  long kp = 0, kpH = 0, kpM = 0, k1 = 0, k1H = 0, k1M = 0, kpFuera = 0, k1Fuera = 0;
  Enumera E; E.corre(K, 1, 99, [&](Origen& o) {
    if (n++ % paso) return; if (!B.tiene(o)) return;
    B.recorre(o, [&](const Destino& Y) {
      for (int i = 0; i < o.np; i++) {
        int j = o.j[i], q1 = o.s[j], q2 = o.s[j + 1];
        auto parte = [&] { return continua(o.partida(i, 0), Y) || continua(o.partida(i, 1), Y); };
        for (int h : {Y.h1, Y.h2}) {
          int x = -1;
          if (j == h && sI(o, Y, h - 1) && sII(o, Y, h + 1)) { if (h + 2 <= Y.M) x = Y.e[h + 2]; }
          else if (j == h - 1 && sI(o, Y, h - 2) && sII(o, Y, h)) x = Y.e[h - 1];
          if (x < 0) continue; kp++;
          if (std::min(q1, q2) <= x) { kpH++; if (!parte()) kpM++; } else if (parte()) kpFuera++;
        }
        if (j - 1 > Y.h1 && j + 1 < Y.h2 && sII(o, Y, j - 1) && sI(o, Y, j + 1)) {
          int x = Y.e[j + 1]; k1++; if (std::max(q1, q2) >= x) { k1H++; if (!parte()) k1M++; } else if (parte()) k1Fuera++;
        }
      }
    });
  });
  printf("cuentas_s8 K=%d paso=%ld\n  hueco KP: situaciones=%ld con_hipotesis=%ld fallas=%ld; sin hipotesis y partible igual=%ld\n  centro K1: situaciones=%ld con_hipotesis=%ld fallas=%ld; sin hipotesis y partible igual=%ld\n", K, paso, kp, kpH, kpM, kpFuera, k1, k1H, k1M, k1Fuera);
}
