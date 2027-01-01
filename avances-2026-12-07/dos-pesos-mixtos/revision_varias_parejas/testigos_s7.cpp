// Testigos contra dos frases de la seccion 7, con centro V y dos parejas alineadas.
// exh K PASO. Un caso: forma t1.V.t2 con t1 en {KP,AII}, t2 en {AI,KP}, y alguna pareja no partible.
#include "marco.h"
#include <set>
static bool vale(const Origen& S, const Destino& Y, int x, int y, int modo) {
  for (int m = x; m <= y; m++) if (S.fr[m] && !(modo == 1 ? sI(S, Y, m) : sII(S, Y, m))) return false;
  for (int k = modo == 1 ? x + 1 : x + 2; k <= (modo == 1 ? y : y + 1); k++) if (!Y.suelta(k)) return false;
  return true;
}
int main(int, char** v) {
  inicia(); int K = atoi(v[2]); long paso = atol(v[3]), n = 0; Buscador B, B2;
  std::map<std::string, std::array<long, 4>> t; std::map<std::string, int> ej;
  Enumera E; E.corre(K, 2, 2, [&](Origen& o) {
    if (n++ % paso) return; if (!B.tiene(o)) return;
    bool p[2]; for (int i = 0; i < 2; i++) p[i] = B2.tiene(o.partida(i, 0)) || B2.tiene(o.partida(i, 1));
    std::set<std::string> es; std::map<std::string, Destino> mu;
    B.recorre(o, [&](const Destino& Y) {
      int j = o.j[0], k = o.j[1], N = o.N; if ((j != Y.h1 && j != Y.h1 - 1) || (k != Y.h2 && k != Y.h2 - 1)) return;
      int a1 = j - 1, b1 = j + 1, a2 = k - 1, b2 = k + 1; bool cen = false;
      for (int q = b1; q < a2; q++) if (vale(o, Y, b1, q, 2) && vale(o, Y, q + 1, a2, 1)) cen = true;
      if (!cen) return;
      for (int x = 1; x <= 2; x++) if (vale(o, Y, 0, a1, x)) for (int y = 1; y <= 2; y++) if (vale(o, Y, b2, N, y)) {
        std::string e = std::string(x == 1 ? "KP" : "AII") + ".V." + (y == 1 ? "AI" : "KP");
        // marca las formas con una punta de un solo lugar, donde el modo es ambiguo
        e += (a1 == 0 || b2 == N) ? " con punta de un lugar" : " con puntas largas"; es.insert(e); mu.emplace(e, Y); }
    });
    for (auto& e : es) { auto& a = t[e]; a[0]++; a[1] += !p[0]; a[2] += !p[1]; a[3] += !p[0] && !p[1];
      for (int i = 0; i < 2; i++) if (!p[i] && ej[e + char('1' + i)]++ < 2) { const Destino& Y = mu[e]; std::string w; for (int m = 1; m <= Y.M; m++) { if (m == Y.h1 || m == Y.h2) w += '['; w += char('0' + Y.e[m]); if (m == Y.h1 + 1 || m == Y.h2 + 1) w += ']'; }
        printf("  %s: la pareja %d no es partible: S=%s Y=%s\n", e.c_str(), i + 1, o.txt().c_str(), w.c_str()); } }
  });
  printf("testigos K=%d paso=%ld: esquema, origenes, 1a no partible, 2a no partible, ninguna partible\n", K, paso);
  for (auto& x : t) printf("  %s %ld %ld %ld %ld\n", x.first.c_str(), x.second[0], x.second[1], x.second[2], x.second[3]);
}
