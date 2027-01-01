// Proposicion G, Lema T, esquemas. exh K [PASO [PMIN [sinp]]] o azar K CASOS SEMILLA PMIN.
// Con sinp mira solo los origenes sin pareja partible.
// Para cada continuacion: normaliza con los puentes de la prueba y comprueba (G1) a (G4).
#include "marco.h"
#include <set>
struct Tramo { int x, y, modo; };
static bool vale(const Origen& S, const Destino& Y, const Tramo& t) {
  for (int m = t.x; m <= t.y; m++) if (S.fr[m] && !(t.modo == 1 ? sI(S, Y, m) : sII(S, Y, m))) return false;
  int a = t.modo == 1 ? t.x + 1 : t.x + 2, b = t.modo == 1 ? t.y : t.y + 1;
  for (int k = a; k <= b; k++) if (!Y.suelta(k)) return false;
  return true;
}
static void puntas(const Origen& S, const Destino& Y, int& a1, int& b1, int& a2, int& b2) {
  a1 = S.fr[Y.h1 - 1] ? Y.h1 - 1 : Y.h1 - 2; b1 = S.fr[Y.h1] ? Y.h1 : Y.h1 + 1;
  a2 = S.fr[Y.h2 - 1] ? Y.h2 - 1 : Y.h2 - 2; b2 = S.fr[Y.h2] ? Y.h2 : Y.h2 + 1;
}
static long malTrecho = 0;
static void puente(Destino& Y, int p0, int p, int modo, std::set<int>& usados) {
  int a = modo == 1 ? p0 + 1 : p0 + 2, b = modo == 1 ? p : p + 1;
  for (int k = a; k <= b; k++) { if (!Y.suelta(k)) malTrecho++; if (!usados.insert(k).second) malTrecho++; }
  if (a < b) { if (modo == 1) std::sort(Y.e + a, Y.e + b + 1, std::greater<int>()); else std::sort(Y.e + a, Y.e + b + 1); }
  Y.cierra();
}
static std::string hueco(const Origen& S, int h, int ant, int post) {
  bool al = !S.fr[h] || !S.fr[h - 1];
  if (!al) return ant == 1 && post == 2 ? "H" : "H?";
  if (ant == 1 && post == 2) return "KP";
  if (!S.fr[h]) return ant == 1 && post == 1 ? "AI" : "A?";
  return ant == 2 && post == 2 ? "AII" : "A?";
}
static std::string esquema(const Origen& S, const Destino& Y, const std::vector<Tramo>& t) {
  std::string c; int n = t.size();
  if (n == 3) c = "-";
  else { int d = t[2].x - t[1].y; if (t[1].modo == 2) c = d == 1 ? "V" : "K1"; else c = d == 1 ? "W" : "K3"; }
  return hueco(S, Y.h1, t[0].modo, t[1].modo) + "." + c + "." + hueco(S, Y.h2, t[n - 2].modo, t[n - 1].modo);
}
static int seg(const Origen& S, int m) { do m++; while (!S.fr[m]); return m; }
static const std::map<std::string, int> LISTA = {
  {"H.V.H",0},{"AI.-.H",1},{"KP.V.H",1},{"AII.V.H",1},{"H.V.AI",1},{"H.V.KP",1},{"H.-.AII",1},{"H.K1.H",1},
  {"AI.-.AI",2},{"AI.-.KP",2},{"AI.W.AII",2},{"KP.V.AI",2},{"KP.V.KP",2},{"KP.-.AII",2},{"AII.V.AI",2},{"AII.V.KP",2},{"AII.-.AII",2},
  {"KP.K1.H",2},{"AII.K1.H",2},{"H.K1.AI",2},{"H.K1.KP",2},
  {"KP.K1.AI",3},{"KP.K1.KP",3},{"AII.K1.AI",3},{"AII.K1.KP",3},{"AI.K3.AII",3}};
static const char* FORMA[8] = {"", "AI.-.H", "H.-.AII", "H.V.AI", "AII.V.H", "KP.V.H", "H.V.KP", "H.K1.H"};
// Forma k de la Proposicion N1, leida literal.
static bool n1(const Origen& S, const Destino& Y, int k) {
  int j = S.j[0], N = S.N, h1 = Y.h1, h2 = Y.h2;
  auto I = [&](int x, int y) { for (int m = x; m <= y; m++) if (!ge(S.L[m], Y.L[m])) return false; return true; };
  auto D = [&](int x, int y) { for (int m = x; m <= y; m++) if (!ge(Y.L[m + 1], S.L[m])) return false; return true; };
  int u = j - 1;
  if (k == 1) return j == h1 && I(0, h1 - 1) && I(h1 + 1, h2 - 1) && D(h2, N);
  if (k == 2) return j == h2 - 1 && I(0, h1 - 1) && D(h1, h2 - 2) && D(h2, N);
  if (k == 7) return h1 < j && j < h2 - 1 && I(0, h1 - 1) && I(j + 1, h2 - 1) && D(h1, j - 1) && D(h2, N);
  if (k == 3) { if (j != h2) return false; for (int p = h1 + 1; p < h2; p++) if (I(0, h1 - 1) && I(p, h2 - 1) && I(h2 + 1, N) && D(h1, p - 1)) return true; return false; }
  if (k == 4) { if (j != h1 - 1) return false; for (int p = h1 + 1; p < h2; p++) if (D(0, h1 - 2) && D(h1, p - 1) && D(h2, N) && I(p, h2 - 1)) return true; return false; }
  if (k == 5) { if (h1 != u + 1 && h1 != u + 2) return false; if (h1 == u + 1 && !Y.suelta(u + 3)) return false;
    for (int p = u + 3; p < h2; p++) if (I(0, u) && I(p, h2 - 1) && D(u + 2, p - 1) && D(h2, N)) return true; return false; }
  if (h2 != u + 1 && h2 != u + 2) return false;
  if (h2 == u + 2 && !Y.suelta(u + 1)) return false;
  for (int p = h1 + 1; p <= u; p++) if (I(0, h1 - 1) && I(p, u) && D(h1, p - 1) && D(u + 2, N)) return true;
  return false;
}
int main(int c, char** v) {
  inicia(); int K = atoi(v[2]); bool exh = !strcmp(v[1], "exh"); Buscador B, B2;
  long paso = exh && c > 3 ? atol(v[3]) : 1; int pmin = exh ? (c > 4 ? atoi(v[4]) : 0) : atoi(v[5]);
  bool soloSin = exh && c > 5;
  long vistos = 0, con = 0, conts = 0, malG = 0, malT = 0, internas = 0, malForm = 0, malLista = 0, malN1 = 0, sinp = 0;
  long casos[5] = {0}, conN[8] = {0}, sinN[8] = {0}; long formaN1[8] = {0}, formaG[8] = {0};
  std::map<std::string, long> normal; std::map<std::string, std::array<long, 9>> partes, partesN; std::map<std::string, long> pocos, sinPocos;
  auto uno = [&](Origen& o) {
    if (vistos++ % paso) return;
    if (!B.tiene(o)) return; con++; conN[o.np]++;
    bool ptAlg[8], ptDos[8], alguna = false;
    for (int i = 0; i < o.np; i++) { bool a = B2.tiene(o.partida(i, 0)), b = B2.tiene(o.partida(i, 1)); ptAlg[i] = a || b; ptDos[i] = a && b; alguna |= ptAlg[i]; }
    if (!alguna) { sinp++; sinN[o.np]++; } else if (soloSin) return;
    std::set<std::string> esqO, esqN; bool fN[8] = {0};
    B.recorre(o, [&](const Destino& Y0) {
      conts++; if (!continua(o, Y0)) { malForm++; return; }
      Destino Y = Y0; int a1, b1, a2, b2, N = o.N; puntas(o, Y, a1, b1, a2, b2);
      if (!(0 <= a1 && a1 < b1 && b1 <= a2 && a2 < b2 && b2 <= N && o.fr[a1] && o.fr[b1] && o.fr[a2] && o.fr[b2])) { malG++; return; }
      std::vector<Tramo> t; std::set<int> us;
      bool i1 = sI(o, Y, a1); t.push_back({0, a1, i1 ? 1 : 2}); bool f2 = sII(o, Y, b2);
      bool bI = sI(o, Y, b1), bD = sII(o, Y, b1), aI = sI(o, Y, a2), aD = sII(o, Y, a2); int cs;
      std::vector<int> enI; for (int m = b1; m <= a2; m++) if (o.fr[m] && sI(o, Y, m)) enI.push_back(m);
      if (bI && aI) { cs = 1; t.push_back({b1, a2, 1}); if (b1 != Y.h1 + 1) malG++; }
      else if (bD && aD) { cs = 2; t.push_back({b1, a2, 2}); if (a2 != Y.h2 - 2) malG++; }
      else if (bD && aI) { cs = 3; int p = enI.front(), q = p - 1; while (!o.fr[q]) q--; t.push_back({b1, q, 2}); t.push_back({p, a2, 1}); }
      else { cs = 4; if (!(bI && aD) || b1 != Y.h1 + 1 || a2 != Y.h2 - 2) malG++; int q = enI.back(), r = seg(o, q); t.push_back({b1, q, 1}); t.push_back({r, a2, 2}); }
      casos[cs]++; t.push_back({b2, N, f2 ? 2 : 1});
      for (auto& x : t) puente(Y, x.x, x.y, x.modo, us);
      if (!continua(o, Y) || Y.h1 != Y0.h1 || Y.h2 != Y0.h2) malG++;
      for (auto& x : t) if (!vale(o, Y, x)) { malG++; break; }
      bool todasJ = true;
      for (int i = 0; i < o.np; i++) for (auto& x : t) if (x.x <= o.j[i] - 1 && o.j[i] + 1 <= x.y) {
        todasJ = false; internas++; if (!ptDos[i]) malT++;
        int a = x.modo == 1 ? o.j[i] : o.j[i] + 1; Destino W = Y;
        if (x.modo == 1 ? W.e[a] < W.e[a + 1] : W.e[a] > W.e[a + 1]) std::swap(W.e[a], W.e[a + 1]);
        W.cierra(); if (!continua(o.partida(i, 0), W) || !continua(o.partida(i, 1), W)) malT++;
      }
      std::string e = esquema(o, Y, t); normal[e]++;
      if (!alguna && !todasJ) malLista++;
      if (todasJ) { auto it = LISTA.find(e); if (it == LISTA.end() || it->second != o.np) { malLista++; printf("FUERA DE LISTA %s %s\n", o.txt().c_str(), e.c_str()); } esqN.insert(e); }
      // Todas las elecciones de tramos sobre la Y original.
      std::vector<std::vector<Tramo>> ce; ce.push_back({{b1, a2, 1}}); ce.push_back({{b1, a2, 2}});
      for (int m = b1; m < a2; m++) if (o.fr[m]) { int r = seg(o, m); ce.push_back({{b1, m, 2}, {r, a2, 1}}); if (b1 == Y0.h1 + 1 && a2 == Y0.h2 - 2) ce.push_back({{b1, m, 1}, {r, a2, 2}}); }
      for (int x = 1; x <= 2; x++) { if (!vale(o, Y0, {0, a1, x})) continue;
        for (int y = 1; y <= 2; y++) { if (!vale(o, Y0, {b2, N, y})) continue;
          for (auto& z : ce) { bool ok = true; for (auto& w : z) ok = ok && vale(o, Y0, w); if (!ok) continue;
            std::vector<Tramo> q; q.push_back({0, a1, x}); for (auto& w : z) q.push_back(w); q.push_back({b2, N, y});
            bool jt = true; for (int i = 0; i < o.np; i++) for (auto& w : q) if (w.x <= o.j[i] - 1 && o.j[i] + 1 <= w.y) jt = false;
            if (!jt) continue;
            std::string s = esquema(o, Y0, q); auto it = LISTA.find(s); if (it == LISTA.end() || it->second != o.np) { malLista++; continue; }
            esqO.insert(s); } } }
      if (o.np == 1 && !alguna) for (int k = 1; k <= 7; k++) if (n1(o, Y0, k)) fN[k] = true;
    });
    for (int cual = 0; cual < 2; cual++) if (o.np >= 2) for (auto& s : cual ? esqN : esqO) { auto& a = (cual ? partesN : partes)[s]; a[0]++; int m = 0; for (int i = 0; i < o.np; i++) if (ptAlg[i]) { m |= 1 << i; a[i + 1]++; } if (__builtin_popcount(m) == o.np) a[4]++; if (!m) a[5]++; }
    if (!alguna) { for (auto& s : esqO) sinPocos[s]++; if (esqN.empty()) malLista++; }
    if (o.np == 1 && !alguna) for (int k = 1; k <= 7; k++) { bool g = esqO.count(FORMA[k]); formaN1[k] += fN[k]; formaG[k] += g; if (g != fN[k]) malN1++; }
  };
  if (exh) { Enumera E; E.corre(K, pmin, 99, uno); }
  else { std::mt19937_64 g(atol(v[4])); long n = atol(v[3]); Origen o; int mx = K / 2 + 2; for (long i = 0; i < n; i++) if (azar(g, K, pmin + int(g() % (mx - pmin + 1)), o)) uno(o); }
  printf("formas %s K=%d paso=%ld pmin=%d origenes_recorridos=%ld con_continuacion=%ld continuaciones=%ld\n", v[1], K, paso, pmin, vistos, con, conts);
  printf("  fallas: G=%ld trechos=%ld LemaT=%ld lista=%ld continuacion=%ld N1_contra_G=%ld\n", malG, malTrecho, malT, malLista, malForm, malN1);
  printf("  casos c1..c4: %ld %ld %ld %ld; parejas interiores a un tramo: %ld\n", casos[1], casos[2], casos[3], casos[4], internas);
  for (int n = 0; n < 7; n++) if (conN[n]) printf("  parejas=%d con_continuacion=%ld sin_partible=%ld\n", n, conN[n], sinN[n]);
  printf("  origenes sin partible, por esquema (un origen puede contar en varios):\n"); for (auto& x : sinPocos) printf("    %s %ld\n", x.first.c_str(), x.second);
  printf("  formas 1..7 (N1 literal | esquema):"); for (int k = 1; k <= 7; k++) printf(" %ld|%ld", formaN1[k], formaG[k]); printf("\n");
  printf("  esquemas con toda pareja en junta: origenes, partible la 1a, la 2a, la 3a, todas, ninguna\n");
  for (auto& x : partes) printf("    %s %ld %ld %ld %ld %ld %ld\n", x.first.c_str(), x.second[0], x.second[1], x.second[2], x.second[3], x.second[4], x.second[5]);
  printf("  lo mismo, solo con la eleccion de modos de la prueba de la Proposicion G:\n");
  for (auto& x : partesN) printf("    %s %ld %ld %ld %ld %ld %ld\n", x.first.c_str(), x.second[0], x.second[1], x.second[2], x.second[3], x.second[4], x.second[5]);
}
