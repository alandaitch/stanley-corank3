// Lemas L, L', C, C' y pasos del Teorema L. Sale del texto de PAREJA_LIVIANA.md.
// exh K [PASO [RESTO]] o azar K CASOS SEMILLA PMIN. Usa el marco del revisor anterior.
#include "../revision_varias_parejas/marco.h"
struct Tramo { int x, y, modo; };
static bool vale(const Origen& S, const Destino& Y, const Tramo& t) {
  for (int m = t.x; m <= t.y; m++) if (S.fr[m] && !(t.modo == 1 ? sI(S, Y, m) : sII(S, Y, m))) return false;
  int a = t.modo == 1 ? t.x + 1 : t.x + 2, b = t.modo == 1 ? t.y : t.y + 1;
  for (int k = a; k <= b; k++) if (!Y.suelta(k)) return false;
  return true;
}
static std::string hueco(const Origen& S, int h, int ant, int post) {
  if (S.fr[h] && S.fr[h - 1]) return ant == 1 && post == 2 ? "H" : "?";
  if (ant == 1 && post == 2) return "KP";
  if (!S.fr[h]) return ant == 1 && post == 1 ? "AI" : "?";
  return ant == 2 && post == 2 ? "AII" : "?";
}
static bool liviana2(const Destino& Y) { return Y.e[Y.h2] == 1; }
static bool legal(const Origen& S, const Destino& Y) {  // mismas letras mas g, y las dos parejas en su lugar
  if (Y.M != S.N + 1) return false; int c[10] = {0};
  for (int m = 1; m <= Y.M; m++) c[Y.e[m]]++; for (int m = 1; m <= S.N; m++) c[S.s[m]]--;
  for (int r = 0; r < 9; r++) if (c[r]) return false;
  if (c[9] != 1 || Y.h2 < Y.h1 + 2 || Y.h1 < 1 || Y.h2 + 1 > Y.M) return false;
  int p = Y.e[Y.h1], q = Y.e[Y.h2]; return p + q == 6 && (p == 1 || p == 5) && Y.e[Y.h1 + 1] == p + 2 && Y.e[Y.h2 + 1] == q + 2;
}
static Destino cambia(Destino Y) { std::swap(Y.e[Y.h1], Y.e[Y.h2]); std::swap(Y.e[Y.h1 + 1], Y.e[Y.h2 + 1]); Y.cierra(); return Y; }
static long f1 = 0, f2 = 0, f3 = 0, f4 = 0, ordenes = 0, nQ[3] = {0};
// Pasos 1 a 4 del Lema L.
static void pasosL(const Origen& S, const Destino& Y, int x) {
  int N = S.N, zS = 0, zY = 0; for (int m = x + 1; m <= N; m++) zS += S.s[m] == 0; for (int m = x + 1; m <= N + 1; m++) zY += Y.e[m] == 0;
  if (zY < zS || zY > N - 1 - x) { f1++; return; }
  int c = N; for (;; c--) { while (!S.fr[c]) c--; if (S.s[c] > 0 || (!S.fr[c - 1] && S.s[c - 1] > 0)) break; if (!S.fr[c - 1]) c--; }
  int l = N - c, ini = S.fr[c - 1] ? c : c - 1, iD = -1; if (ini <= x || zS < l) { f1++; return; }
  for (int i = 0; i < S.np; i++) if (S.j[i] == c - 1) iD = i;
  std::vector<int> su; for (int k = x + 1; k <= N + 1; k++) if (Y.suelta(k)) su.push_back(Y.e[k]);
  std::sort(su.rbegin(), su.rend()); if ((int)su.size() != N - 1 - x) { f2++; return; }
  for (int k = 0; k < l; k++) { if (su.empty() || su.back()) { f2++; return; } su.pop_back(); }
  if ((int)su.size() != c - 1 - x) { f2++; return; }
  Destino W = Y; for (int k = 0; k < (int)su.size(); k++) W.e[x + 1 + k] = su[k];
  W.e[c] = 1; W.e[c + 1] = 3; for (int k = c + 2; k <= N + 1; k++) W.e[k] = 0; W.h2 = c; W.cierra();
  if (!legal(S, W)) { f2++; return; } if (!continua(S, W)) f3++;
  for (int o = 0; o < (iD < 0 ? 1 : 2); o++) {
    Origen T = iD < 0 ? S : S.partida(iD, o); if (T.s[c] == 0) continue; ordenes++;
    if (!continua(T, W)) f3++;
    for (int m = x; m < c; m++) if (!ge(T.L[m], W.L[m])) f3++;
    for (int m = c; m <= N; m++) if (T.L[m] != W.L[m + 1]) f3++;
    for (int i = 0; i < T.np; i++) { int j = T.j[i]; if (j < x + 1) continue; Destino Z = W;
      if (j + 1 <= c - 1) { nQ[1]++; if (Z.e[j] < Z.e[j + 1]) std::swap(Z.e[j], Z.e[j + 1]); }
      else { nQ[2]++; if (j < c + 1 || !Z.suelta(j + 1) || !Z.suelta(j + 2)) f4++; }
      Z.cierra(); int k = 0; while (S.j[k] != j) k++;
      for (int r = 0; r < 2; r++) if (!continua(T.partida(i, r), Z) || !continua(S.partida(k, r), Z)) f4++; }
    if (iD >= 0) nQ[0]++;
  }
}
static long g1 = 0, g2 = 0;
// Destino del Lema L', como lo da el texto sin inversion. lectura 0: l cuenta bloques; 1: cuenta tambien el 0 de la primera pareja mixta.
static void pasosLp(const Origen& S, const Destino& Y, int x) {
  int N = S.N, l = 0; while (l < N && S.s[l + 1] == 0 && (S.fr[l + 1] || S.s[l + 2] == 0 || !S.fr[l])) l++;
  bool par = !S.fr[l + 1]; int iD = -1; for (int i = 0; i < S.np; i++) if (S.j[i] == l + 1) iD = i;
  for (int lec = 0; lec < 2; lec++) {
    int q = l; if (lec) { if (!par || S.s[l + 1]) continue; q = l + 1; }
    std::vector<int> su; for (int k = 1; k <= x + 1; k++) if (Y.suelta(k)) su.push_back(Y.e[k]); std::sort(su.begin(), su.end());
    if ((int)su.size() < q || (q && su[q - 1])) { g1++; continue; }
    Destino W = Y; int k = 0; for (; k < q; k++) W.e[k + 1] = 0; W.h1 = q + 1; W.e[q + 1] = 1; W.e[q + 2] = 3;
    for (; k < (int)su.size(); k++) W.e[k + 3] = su[k]; W.cierra();
    if ((int)su.size() + 2 != x + 1 || !legal(S, W)) { g1++; continue; } if (!continua(S, W)) (lec ? g2 : g1)++;
    if (!lec) for (int o = 0; o < (iD < 0 ? 1 : 2); o++) { Origen T = iD < 0 ? S : S.partida(iD, o); if (T.s[l + 1] == 0) continue; if (!continua(T, W)) g1++; }
  }
}
int main(int c, char** v) {
  inicia(); int K = atoi(v[2]); bool exh = !strcmp(v[1], "exh"); Buscador B, B2;
  long paso = exh && c > 3 ? atol(v[3]) : 1, resto = exh && c > 4 ? atol(v[4]) : 0, vis = 0, mir = 0, con = 0, conts = 0;
  long nL = 0, pL = 0, mL = 0, nLp = 0, pLp = 0, mLp = 0, nC = 0, mC = 0, nCp = 0, mCp = 0, nE = 0, mE = 0, formas = 0, interior = 0, mT = 0, fuera = 0; int testigos = 0; long quedaNo[2] = {0, 0};
  std::map<std::string, std::array<long, 2>> tab; std::map<std::string, long> primera;  // con -DPRIMERA: un solo esquema por continuacion
  auto uno = [&](Origen& S) {
    if (vis++ % paso != resto) return; mir++; if (!B.tiene(S)) return; con++;
    int memo[8]; memset(memo, -1, sizeof memo);
    auto part = [&](int i) { if (memo[i] < 0) memo[i] = B2.tiene(S.partida(i, 0)) || B2.tiene(S.partida(i, 1)); return memo[i] == 1; };
    B.recorre(S, [&](const Destino& Y) {
      conts++; int h1 = Y.h1, h2 = Y.h2, N = S.N; bool dos = liviana2(Y);
      for (int x = h1 + 1; x <= h2 - 1; x++) if (S.fr[x] && ge(S.L[x], Y.L[x])) {
        if (dos) { nL++; pasosL(S, Y, x); for (int i = 0; i < S.np; i++) if (S.j[i] >= x + 1) { pL++; if (!part(i)) mL++; } }
        else for (int i = 0; i < S.np; i++) if (S.j[i] >= x + 1) { nE++; if (!part(i)) { mE++;
          if (testigos++ < 2) { printf("  con {e,f}: S=%s x=%d j=%d Y=", S.txt().c_str(), x, S.j[i]); for (int k = 1; k <= Y.M; k++) printf("%d", Y.e[k]); printf(" h=%d,%d\n", h1, h2); } } }
      }
      if (!dos) for (int x = h1; x <= h2 - 2; x++) if (S.fr[x] && ge(Y.L[x + 1], S.L[x])) {
        nLp++; pasosLp(S, Y, x); for (int i = 0; i < S.np; i++) if (S.j[i] + 1 <= x) { pLp++; if (!part(i)) mLp++; } }
      auto hC = [&]() { for (int m = h1; m <= h2 - 2; m++) if (S.pide(m) && !sI(S, Y, m)) return false; return !dos; };
      auto hCp = [&]() { for (int m = h1 + 1; m <= h2 - 1; m++) if (S.pide(m) && !sII(S, Y, m)) return false; return dos; };
      if (hC()) { nC++; Destino W = cambia(Y); bool ok = legal(S, W) && continua(S, W); for (int m = 0; m <= N; m++) if (S.fr[m] && sI(S, Y, m) && !sI(S, W, m)) ok = false; if (!ok) mC++; }
      if (hCp()) { nCp++; Destino W = cambia(Y); bool ok = legal(S, W) && continua(S, W); for (int m = 0; m <= N; m++) if (S.fr[m] && sII(S, Y, m) && !sII(S, W, m)) ok = false; if (!ok) mCp++; }
      if (S.np < 2) return;
      // Teorema L: toda forma que es esta Y con alguna eleccion de tramos.
      int a1 = S.fr[h1 - 1] ? h1 - 1 : h1 - 2, b1 = S.fr[h1] ? h1 : h1 + 1, a2 = S.fr[h2 - 1] ? h2 - 1 : h2 - 2, b2 = S.fr[h2] ? h2 : h2 + 1;
      int mejor = 99; std::string elegida;
      std::vector<std::pair<std::string, std::vector<Tramo>>> ce; ce.push_back({"-", {{b1, a2, 1}}}); ce.push_back({"-", {{b1, a2, 2}}});
      for (int m = b1; m < a2; m++) if (S.fr[m]) { int r = m + 1; while (!S.fr[r]) r++; ce.push_back({r - m == 1 ? "V" : "K1", {{b1, m, 2}, {r, a2, 1}}}); ce.push_back({r - m == 1 ? "W" : "K3", {{b1, m, 1}, {r, a2, 2}}}); }
      for (int p = 1; p <= 2; p++) if (vale(S, Y, {0, a1, p})) for (int u = 1; u <= 2; u++) if (vale(S, Y, {b2, N, u})) for (auto& z : ce) {
        bool ok = true; for (auto& w : z.second) ok = ok && vale(S, Y, w); if (!ok) continue; formas++;
        std::vector<Tramo> t = {{0, a1, p}}; for (auto& w : z.second) t.push_back(w); t.push_back({b2, N, u});
        bool junta = true; for (int i = 0; i < S.np; i++) for (auto& w : t) if (w.x <= S.j[i] - 1 && S.j[i] + 1 <= w.y) { junta = false; if (!part(i)) mT++; }
        if (!junta) { interior++; continue; }
        std::string t1 = hueco(S, h1, p, z.second.front().modo), t2 = hueco(S, h2, z.second.back().modo, u), e = t1 + "." + z.first + "." + t2;
        if (e.find('?') != std::string::npos || S.np > 3) { fuera++; continue; }
        int orden = (p == 1 ? 0 : 20) + (u == 2 ? 0 : 10) + (z.first == "-" ? z.second[0].modo - 1 : z.second[0].modo == 2 ? 2 : 3);
        if (orden < mejor) { mejor = orden; elegida = e + (dos ? " hueco2" : " hueco1"); }
        // Paso de la tabla de la seccion 5: lema y lugar. 1 es L, 2 es L'; cam pide antes C o C'.
        int lema = 0, x = 0; bool cam = false;
        if (dos) { if (t2 == "AI" || t2 == "KP") { lema = 1; x = a2; } else if (t1 == "AI") { lema = 1; x = b1; } else if (z.first == "-") { cam = true; lema = 2; x = b1; } }
        else { if (t1 == "AII" || t1 == "KP") { lema = 2; x = b1; } else if (t2 == "AII") { lema = 2; x = a2; } else if (z.first == "-") { cam = true; lema = 1; x = a2; } }
        std::string et = e + (dos ? " hueco2 " : " hueco1 ") + (!lema ? "queda" : std::string(cam ? (dos ? "C'+" : "C+") : "") + (lema == 1 ? "L" : "L'") + (x == a2 && x == b1 ? "(a2=b1)" : x == a2 ? "(a2)" : "(b1)"));
        auto& r = tab[et]; r[0]++;
        if (!lema) { bool q = (dos && t2 == "H" && z.first == "K1" && (t1 == "KP" || t1 == "AII")) || (!dos && t1 == "H" && z.first == "K1" && (t2 == "KP" || t2 == "AI")); if (!q) r[1]++;
          for (int i = 0; i < S.np; i++) { int j = S.j[i]; bool al = dos ? (j == h1 || j == h1 - 1) : (j == h2 || j == h2 - 1); if (!part(i)) quedaNo[al ? 0 : 1]++; } continue; }
        Destino W = Y; bool bien = true; if (cam) { bien = dos ? hCp() : hC(); W = cambia(Y); bien = bien && continua(S, W); }
        if (lema == 1) bien = bien && liviana2(W) && h1 + 1 <= x && x <= h2 - 1 && S.fr[x] && sI(S, W, x); else bien = bien && !liviana2(W) && h1 <= x && x <= h2 - 2 && S.fr[x] && sII(S, W, x);
        int cu = 0; for (int i = 0; i < S.np; i++) if (lema == 1 ? S.j[i] >= x + 1 : S.j[i] + 1 <= x) { cu++; if (!part(i)) bien = false; }
        if (!cu || !bien) r[1]++;
      }
      if (mejor < 99) primera[elegida]++;
    });
  };
  if (exh) { Enumera E; E.corre(K, 1, 99, uno); }
  else { std::mt19937_64 g(atol(v[4])); long n = atol(v[3]); int a = atoi(v[5]), b = K / 2 + 2; Origen o; for (long i = 0; i < n; i++) if (azar(g, K, a + int(g() % (b - a + 1)), o)) uno(o); }
  printf("lemas"); for (int i = 1; i < c; i++) printf(" %s", v[i]); printf("\n  origenes=%ld mirados=%ld con_continuacion=%ld continuaciones=%ld\n", vis, mir, con, conts);
  printf("  L: casos (Y,x)=%ld parejas=%ld no_partibles=%ld; fallas paso1=%ld paso2=%ld paso3=%ld paso4=%ld; S°=%ld Q=D:%ld antes:%ld despues:%ld\n", nL, pL, mL, f1, f2, f3, f4, ordenes, nQ[0], nQ[1], nQ[2]);
  printf("  L': casos=%ld parejas=%ld no_partibles=%ld; fallas del destino=%ld, con la otra lectura de l=%ld\n", nLp, pLp, mLp, g1, g2);
  printf("  C: casos=%ld fallas=%ld; C': casos=%ld fallas=%ld\n", nC, mC, nCp, mCp);
  printf("  L con {e,f} en el segundo hueco: parejas=%ld no_partibles=%ld\n", nE, mE);
  printf("  Teorema: formas=%ld con_pareja_interior=%ld (fallas %ld) fuera_de_lista=%ld\n", formas, interior, mT, fuera);
#ifdef PRIMERA
  for (auto& x : primera) printf("    primera eleccion: %s %ld\n", x.first.c_str(), x.second);
#endif
  long s = 0, m = 0, q = 0; for (auto& x : tab) { printf("    %s formas=%ld fallas=%ld\n", x.first.c_str(), x.second[0], x.second[1]); s += x.second[0]; m += x.second[1]; if (x.first.find("queda") != std::string::npos) q += x.second[0]; }
  printf("    suma formas=%ld fallas=%ld quedan=%ld; en las que quedan, alineada no partible=%ld, central no partible=%ld\n", s, m, q, quedaNo[0], quedaNo[1]);
}
