// Lemas M, M' y A y Proposicion R. Sale del texto de CONTINUACION_CANONICA.md.
// exh K [PASO RESTO]; soloM K [PASO RESTO]; azar K CASOS SEMILLA PMIN. Marco del revisor de VARIAS_PAREJAS.
#include "../revision_varias_parejas/marco.h"
static bool legal(const Origen& S, const Destino& Y) {
  if (Y.M != S.N + 1) return false; int c[10] = {0};
  for (int m = 1; m <= Y.M; m++) c[Y.e[m]]++; for (int m = 1; m <= S.N; m++) c[S.s[m]]--;
  for (int r = 0; r < 9; r++) if (c[r]) return false;
  if (c[9] != 1 || Y.h2 < Y.h1 + 2 || Y.h1 < 1 || Y.h2 + 1 > Y.M) return false;
  int p = Y.e[Y.h1], q = Y.e[Y.h2]; return p + q == 6 && (p == 1 || p == 5) && Y.e[Y.h1 + 1] == p + 2 && Y.e[Y.h2 + 1] == q + 2;
}
static int en(V a, int t) { return int(a >> (7 * (t - 1))) & 127; }
static const V AB() { return UNO[1] + UNO[3]; }
static const V EF() { return UNO[5] + UNO[7]; }
static std::string txt(const Destino& Y) { std::string r; for (int m = 1; m <= Y.M; m++) { bool a = m == Y.h1 || m == Y.h2, b = m == Y.h1 + 1 || m == Y.h2 + 1; if (a) r += '['; r += char('0' + Y.e[m]); if (b) r += ']'; } return r; }
struct Hip { bool def, m0, m1, m2; };
static std::vector<int> sueltas(const Origen& S) { std::vector<int> l = {9}; for (int c = 8; c >= 0; c -= 2) for (int i = 0; i < S.cnt[c]; i++) l.push_back(c); return l; }
static V pesadas(const std::vector<int>& l, int n) { V r = 0; for (int i = 0; i < n; i++) r += l[i]== 9 ? 0 : UNO[l[i]]; return r; }
static long fLec1 = 0, fForm = 0;
static Hip hipM(const Origen& S, int i, const std::vector<int>& l) {
  int p = S.j[i] + 1; Hip h = {p <= S.N - 1, false, false, false}; for (int m = p + 1; m <= S.N; m++) h.m0 |= S.s[m] > 0;
  if (!h.def) return h; V W = pesadas(l, p - 2); h.m1 = ge(S.L[p - 2], W); h.m2 = ge(S.L[p], W + EF());
  bool falla = false; for (int t = 1; t <= 9; t++) { int e = 0, d = 0, n = 1; for (int m = 1; m <= S.N; m++) { bool esp = S.s[m] % 2; if (S.s[m] >= t) { if (esp && m <= p - 2) e++; if (!esp && m > p - 2) d++; if (!esp) n++; } }
    bool ft = en(W, t) > en(S.L[p - 2], t); if (ft != (e >= 2 + d)) fLec1++; falla |= ft; if (en(W, t) != std::max(0, p - 2 - n)) fForm++; }
  if (falla == h.m1) fLec1++; return h;
}
static bool hipMp(const Origen& S, int i, const std::vector<int>& l) {   // M' leido directo, sin invertir
  int q = S.j[i], tau = S.N - q - 1; bool m0 = false; for (int m = 1; m < q; m++) m0 |= S.s[m] > 0; if (!m0) return false;
  V W = pesadas(l, tau), T = S.L[S.N] - S.L[q + 1], Q = S.L[q + 1] - S.L[q - 1]; return ge(T, W) && ge(T + Q, W + EF());
}
static long yc[8] = {0}, nS0 = 0;
static void armaYC(const Origen& S, int i, const std::vector<int>& l) {
  int N = S.N, p = S.j[i] + 1, c = N, iD = -1;
  for (int m = N, u = 0; m >= 1 && !u; m--) if (S.s[m] > 0) { u = 1; c = S.fr[m] ? m : m + 1; }
  for (int k = 0; k < S.np; k++) if (S.j[k] == c - 1) iD = k;
  int ell = N - c; if (c < p + 1 || (iD >= 0 && c < p + 2) || ell > N - 4) { yc[0]++; return; }
  Destino Y; Y.M = N + 1; int k = 0; for (int m = 1; m <= p - 2; m++) Y.e[m] = l[k++];
  Y.h1 = p - 1; Y.e[p - 1] = 5; Y.e[p] = 7; for (int m = p + 1; m <= c - 1; m++) Y.e[m] = l[k++];
  Y.h2 = c; Y.e[c] = 1; Y.e[c + 1] = 3; for (int m = c + 2; m <= N + 1; m++) { if (l[k] != 0) yc[1]++; Y.e[m] = l[k++]; }
  if (k != (int)l.size()) yc[1]++; Y.cierra(); if (!legal(S, Y)) { yc[2]++; return; } if (!continua(S, Y)) yc[3]++;
  for (int o = 0; o < (iD < 0 ? 1 : 2); o++) { Origen T = iD < 0 ? S : S.partida(iD, o); if (T.s[c] == 0) continue; nS0++;
    if (!continua(T, Y)) yc[3]++;
    for (int m = 0; m < c; m++) if (m != p - 1 && !ge(T.L[m], Y.L[m])) yc[4]++;
    for (int m = c; m <= N; m++) if (T.L[m] != Y.L[m + 1]) yc[5]++;
    for (int x = 0; x < T.np; x++) { int j = T.j[x]; if (j == p - 1) continue; int y = 0; while (S.j[y] != j) y++;
      if (!(j + 1 <= p - 2 || (j >= p + 1 && j + 1 <= c - 1) || j >= c + 1)) yc[6]++;
      if (j < c ? !(Y.suelta(j) && Y.suelta(j + 1)) : !(Y.suelta(j + 1) && Y.suelta(j + 2))) yc[6]++;
      for (int r = 0; r < 2; r++) if (!continua(T.partida(x, r), Y) || !continua(S.partida(y, r), Y)) yc[7]++; } }
}
static bool vale(const Origen& S, const Destino& Y, int x, int y, int modo) {
  for (int m = x; m <= y; m++) if (S.fr[m] && !(modo == 1 ? sI(S, Y, m) : sII(S, Y, m))) return false;
  for (int k = modo == 1 ? x + 1 : x + 2; k <= (modo == 1 ? y : y + 1); k++) if (!Y.suelta(k)) return false; return true;
}
int main(int c, char** v) {
  inicia(); int K = atoi(v[2]); bool az = !strcmp(v[1], "azar"), solo = !strcmp(v[1], "soloM"); Buscador B, B2;
  long paso = !az && c > 3 ? atol(v[3]) : 1, resto = !az && c > 4 ? atol(v[4]) : 0, vis = 0, mir = 0, con = 0, conts = 0;
  long nM = 0, nMc = 0, pM = 0, malM = 0, nMp = 0, pMp = 0, malMp = 0, noCont = 0, imp = 0, sin[4] = {0}, sinp[4] = {0};
  long nA = 0, nAc = 0, pA = 0, malA = 0, fA[5] = {0}, lecA = 0, sA1 = 0, sA2 = 0, sA1p = 0, sA2p = 0, ph2 = 0, ph1 = 0;
  long F[2] = {0}, fm[6] = {0}, r1 = 0, r2 = 0, r3 = 0, r123 = 0, rk = 0, k1mal = 0, r3mal = 0, q1no = 0, qcno = 0, orF = 0, orR = 0, orTodas = 0; int ej = 0;
  long R = 0, RM = 0, RA = 0, RK = 0, Resc = 0, RescNoA1 = 0, RnoA1 = 0, RescFormas = 0, orEsc = 0, RescNoR = 0, orSinCrit = 0;
  long kL = 0, kPA = 0, kRA = 0, kR = 0, malP = 0; int ejn = 0; long tb[16] = {0}, aL = 0, aP = 0, aDos = 0, sinPar = 0;  // clases de las situaciones que escapan
  auto uno = [&](Origen& S) {
    if (vis++ % paso != resto) return; mir++; int memo[8]; memset(memo, -1, sizeof memo);
    auto part = [&](int i) { if (memo[i] < 0) memo[i] = B2.tiene(S.partida(i, 0)) || B2.tiene(S.partida(i, 1)); return memo[i] == 1; };
    bool hay = B.tiene(S); con += hay; auto l = sueltas(S); bool vM[8] = {0};
    for (int i = 0; i < S.np; i++) {
      Hip h = hipM(S, i, l); if (h.def && h.m2 && !h.m0) imp++;
      int malos = 0; auto cuenta = [&]() { malos = 0; for (int k = 0; k < S.np; k++) if (k != i && !part(k)) malos++; return malos; };
      if (h.def && h.m0 && h.m1 && h.m2) { vM[i] = true; nM++; if (S.np > 1) nMc++; pM += S.np - 1; if (!hay) noCont++; malM += cuenta(); armaYC(S, i, l); }
      else if (h.def && h.m0 && h.m2) { sin[1]++; if (!hay || cuenta()) if (!sinp[1]++) printf("  testigo sin M1: S=%s pareja en %d\n", S.txt().c_str(), S.j[i]); }
      else if (h.def && h.m0 && h.m1) { sin[2]++; if (!hay || cuenta()) if (!sinp[2]++) printf("  testigo sin M2: S=%s pareja en %d\n", S.txt().c_str(), S.j[i]); }
      if (hipMp(S, i, l)) { nMp++; pMp += S.np - 1; if (!hay) noCont++; malMp += cuenta(); }
    }
    if (hay && S.np >= 2) { bool alg = false; for (int i = 0; i < S.np && !alg; i++) alg = part(i); if (!alg) sinPar++; }
    if (solo || !hay) return; bool hF = false, hR = false, hE = false, todas = true;
    B.recorre(S, [&](const Destino& Y) {
      conts++; if (Y.e[Y.h2] != 1) return; int h1 = Y.h1, h2 = Y.h2, N = S.N;
      for (int i = 0; i < S.np; i++) {
        int p = S.j[i] + 1; if (p < h1 + 2 || p > h2) continue;
        bool a1 = true; for (int m = h1; m <= p - 2; m++) if (S.pide(m) && !sII(S, Y, m)) a1 = false;
        V Q = S.L[p] - S.L[p - 2]; bool a2 = ge(Y.L[p - 1] + AB(), S.L[p - 2] + Q); int ant = 0, mal = 0;
        if (a1 || a2) for (int k = 0; k < S.np; k++) if (S.j[k] + 1 <= p - 2) { ant++; if (!part(k)) mal++; }
        if (a1) { if (!ge(Y.L[p - 1], S.L[p - 2])) lecA++; int q0 = 0, q1 = 0, q2 = 0; for (int m = p - 1; m <= p; m++) { q0 += S.s[m] == 0; q1 += S.s[m] <= 1; q2 += S.s[m] <= 2; }
          auto E = [&](int t) { return en(Y.L[p - 1], t) - en(S.L[p - 2], t); };
          if ((E(1) < q0 || (E(2) == 0 && q1 == 2) || (E(3) == 0 && q2 == 2)) == a2) lecA++; }
        if (a1 && !a2) { sA2 += ant; sA2p += mal; } if (!a1 && a2) { if (mal && !sA1p) printf("  testigo sin A1: S=%s Y=%s pareja en %d\n", S.txt().c_str(), txt(Y).c_str(), S.j[i]); sA1 += ant; sA1p += mal; }
        if (!a1 || !a2) continue; nA++; if (ant) nAc++; pA += ant; malA += mal; ph2 += p == h2; ph1 += p - 2 == h1;
        Destino W = Y; std::vector<int> su; for (int m = p; m <= N + 1; m++) if (m != h2 && m != h2 + 1) su.push_back(Y.e[m]); std::sort(su.begin(), su.end());
        W.h2 = p; W.e[p] = 1; W.e[p + 1] = 3; for (int k = 0; k < (int)su.size(); k++) W.e[p + 2 + k] = su[k]; W.cierra();
        if (!legal(S, W)) { fA[0]++; continue; } if (!continua(S, W)) fA[1]++; for (int m = p; m <= N; m++) if (!ge(W.L[m + 1], S.L[m])) fA[2]++;
        std::swap(W.e[h1], W.e[p]); std::swap(W.e[h1 + 1], W.e[p + 1]); W.cierra(); if (!legal(S, W) || !continua(S, W)) fA[3]++; if (!sII(S, W, p - 2)) fA[4]++;
      }
      if (S.np != 2) return;
      int q1 = -1; for (int i = 0; i < 2; i++) if (S.j[i] == h1 || S.j[i] == h1 - 1) q1 = i; if (q1 < 0) return;
      int qc = 1 - q1, p = S.j[qc] + 1, b1 = S.fr[h1] ? h1 : h1 + 1; if (b1 > p - 2 || p > h2 - 1) return;
      if (!sII(S, Y, p - 2) || !sI(S, Y, p)) return;
      V Ed = Y.L[p - 1], Sd = S.L[p - 2]; int x = Y.e[p]; bool a1 = true; for (int m = h1; m <= p - 2; m++) if (S.pide(m) && !sII(S, Y, m)) a1 = false;
      bool a2 = ge(Ed + AB(), S.L[p]), k1 = false; for (int m = p - 1; m <= p; m++) { V u = UNO[S.s[m]]; k1 |= ge(Sd + u, Ed) || ge(Ed + UNO[x], Sd + u); }
      Hip h = hipM(S, qc, l); bool cM = h.def && h.m0 && h.m1 && h.m2;
      R++; hR = true; RM += cM; RA += a1 && a2; RK += k1; RnoA1 += !a1; bool esc = !cM && !(a1 && a2) && !k1; if (!esc) todas = false; if (esc) { Resc++; hE = true; if (!a1) RescNoA1++; }
      bool q1l = continua(S.partida(q1, 0), Y) || continua(S.partida(q1, 1), Y); int cl = 8 * h.m1 + 4 * a2 + 2 * k1 + q1l; tb[cl]++;
      if (!cl) { if (!sII(S, Y, b1) && !aL++) printf("  ---- que cubre el Lema L: S=%s Y=%s p=%d b1=%d\n", S.txt().c_str(), txt(Y).c_str(), p, b1); if (part(0) && part(1)) aDos++; }
      if (!h.m1 && a2 && !a1) aP++;
      // Formas: todas las elecciones de tramos con el segundo hueco H.
      int a1p = S.fr[h1 - 1] ? h1 - 1 : h1 - 2; bool esF = false; if (S.fr[h2] && S.fr[h2 - 1] && vale(S, Y, b1, p - 2, 2) && vale(S, Y, p, h2 - 1, 1) && vale(S, Y, h2, N, 2)) for (int mo = 1; mo <= 2; mo++) if (vale(S, Y, 0, a1p, mo)) {
        if (mo == 2 && S.j[q1] != h1 - 1) { fm[5]++; continue; } esF = true; F[mo - 1]++; hF = true; if (!h.m0) fm[0]++; if (!h.m2) fm[1]++; if (!a1) fm[2]++; if (S.j[q1] + 1 != b1 || b1 > p - 2) fm[3]++; if (!Y.suelta(p)) fm[4]++;
        bool u1 = !h.m1, u2 = !a2, u3 = S.s[p] < x && S.s[p - 1] < x; r1 += u1; r2 += u2; r3 += u3; r123 += u1 && u2 && u3; rk += u1 && u2 && !k1; if (!u3 && !part(qc)) r3mal++; if (!part(q1)) q1no++; if (!part(qc)) qcno++;
        bool lit = continua(S.partida(qc, 0), Y) || continua(S.partida(qc, 1), Y); if (lit != k1) k1mal++; if (!u3 && !lit) k1mal++;
        if (u1 && u2 && !k1 && ej++ < 4) printf("  escapa: S=%s Y=%s p=%d\n", S.txt().c_str(), txt(Y).c_str(), p);
      }
      if (esc && !sII(S, Y, b1)) { kL++; if (b1 != h1 + 1 || !sI(S, Y, b1) || !part(qc)) malP++; if (ejn++ < 1) printf("  escapa y la cubre el Lema L: S=%s Y=%s p=%d\n", S.txt().c_str(), txt(Y).c_str(), p); }
      else if (esc) { Destino W = Y; std::sort(W.e + b1 + 2, W.e + p); W.cierra(); bool ok = continua(S, W); for (int m = b1; m <= p - 2; m++) ok = ok && (!S.fr[m] || sII(S, W, m)); if (!ok || W.L[p - 1] != Ed) malP++;
        if (a2) { kPA++; if (!part(q1)) malP++; if (kPA == 1) printf("  escapa y la cubre el puente II con el Lema A: S=%s Y=%s p=%d\n", S.txt().c_str(), txt(Y).c_str(), p); } else if (!a1) kRA++; else kR++; }
      if (esc) { if (esF) RescFormas++; bool u3 = S.s[p] < x && S.s[p - 1] < x; if (h.m1 || a2 || !u3) RescNoR++; }
    });
    orF += hF; orR += hR; orEsc += hE; orTodas += hR && todas; if (hF && !part(0) && !part(1)) orSinCrit++;
  };
  if (!az) { Enumera E; E.corre(K, 1, 99, uno); }
  else { std::mt19937_64 g(atol(v[4])); long n = atol(v[3]); int a = atoi(v[5]), b = K / 2 + 2; Origen o; for (long i = 0; i < n; i++) if (azar(g, K, a + int(g() % (b - a + 1)), o)) uno(o); }
  printf("lemas"); for (int i = 1; i < c; i++) printf(" %s", v[i]); printf("\n  origenes=%ld mirados=%ld con_continuacion=%ld continuaciones=%ld\n", vis, mir, con, conts);
  printf("  M: casos=%ld (con otra pareja %ld) parejas=%ld no_partibles=%ld; M': casos=%ld parejas=%ld no_partibles=%ld; hipotesis sin continuacion=%ld\n", nM, nMc, pM, malM, nMp, pMp, malMp, noCont);
  printf("  Y^C: S0=%ld fallas:", nS0); for (long z : yc) printf(" %ld", z); printf("; formula de W*=%ld lectura de M1=%ld; M2 con p<=N-1 y sin M0=%ld\n", fForm, fLec1, imp);
  printf("  control: sin M1 casos=%ld falla la conclusion=%ld; sin M2 casos=%ld falla=%ld\n", sin[1], sinp[1], sin[2], sinp[2]);
  if (solo) return 0;
  printf("  A: casos=%ld (con pareja anterior %ld; p=h2 %ld; p-2=h1 %ld) parejas=%ld no_partibles=%ld; fallas legal=%ld Y#=%ld II=%ld cambio=%ld II(p-2)=%ld lectura de A2=%ld\n", nA, nAc, ph2, ph1, pA, malA, fA[0], fA[1], fA[2], fA[3], fA[4], lecA);
  printf("  control: A1 sin A2 parejas anteriores=%ld no_partibles=%ld; A2 sin A1 parejas=%ld no_partibles=%ld\n", sA2, sA2p, sA1, sA1p);
  printf("  Formas con {a,b} en el hueco 2: KP.K1.H=%ld AII.K1.H=%ld en %ld origenes; fallas M0=%ld M2=%ld A1=%ld Q1=%ld suelta=%ld; hueco KP con modo II=%ld\n", F[0], F[1], orF, fm[0], fm[1], fm[2], fm[3], fm[4], fm[5]);
  printf("    R1=%ld R2=%ld R3=%ld las tres=%ld; R1, R2 y sin K1 completa=%ld; K1 completa contra literal, fallas=%ld; R3 falla y no partible=%ld; alineada no partible=%ld central no partible=%ld; origenes sin pareja partible=%ld\n", r1, r2, r3, r123, rk, k1mal, r3mal, q1no, qcno, orSinCrit);
  printf("  Situaciones R=%ld en %ld origenes; M=%ld A=%ld K1=%ld escapan=%ld en %ld origenes; origenes con todas sus situaciones que escapan=%ld\n", R, orR, RM, RA, RK, Resc, orEsc, orTodas);
  printf("    sin A1=%ld; escapan sin A1=%ld; escapan y son formas=%ld; escapan sin alguna de R1, R2, R3=%ld\n", RnoA1, RescNoA1, RescFormas, RescNoR);
  printf("    clases de las que escapan: Lema L con x=b1: %ld; puente II y Lema A: %ld; quedan sin A1: %ld; quedan con A1: %ld; fallas de la clasificacion=%ld\n", kL, kPA, kRA, kR, malP);
  printf("    tabla M1 A2 K1 Q1 (sin pedir A1):"); for (int i = 15; i >= 0; i--) if (tb[i]) printf(" %c%c%c%c=%ld", i & 8 ? 'M' : '-', i & 4 ? 'A' : '-', i & 2 ? 'K' : '-', i & 1 ? 'Q' : '-', tb[i]);
  printf("\n    de las ----: cubre el Lema L=%ld, con las dos parejas partibles=%ld; con A2, sin A1 y sin M1=%ld; origenes con dos parejas o mas, con continuacion y sin pareja partible=%ld\n", aL, aDos, aP, sinPar);
}
