// lemas.cpp: Lema de clases y Lema de borrado contra la definición literal.
// Uso: lemas general N        (toda S; toda Y, con cualquier pareja, también con g)
//      lemas dos N nS semilla (Y con exactamente dos parejas dentro de L; nS = 0 recorre toda S)
#include "nucleo.h"
static int N;
static Disp Sact;
static u64 trans, suma, transMarco, malDFS, invF;
static u64 clPruebas, clFallas, clIgual, clConPareja, clMarco;
static u64 niPruebas, niFallas, ocPruebas, ocFallas, pyPruebas, pyFallas;
static u64 bo[7], boF[7], boPrim, boUlt, boParS;
static int ejemplos[7];

static void prueba(const Disp& S, const Disp& Y) {
  int g = N;
  if (!continua(S, Y, g)) { malDFS++; return; }
  trans++; suma += huella(S) * 1000003ull + huella(Y);
  int bs[16], by[16], lugS[16], lugY[16];
  u32 parS = 0, parY = 0;
  int c = 0;
  for (int i = 0; i < S.nb; i++) {
    c += pc(S.b[i]);
    for (u32 r = S.b[i]; r; r &= r - 1) { int x = __builtin_ctz(r); bs[x] = i; lugS[x] = c; }
    if (pc(S.b[i]) == 2) parS |= S.b[i];
  }
  c = 0;
  u32 py[8]; int npy = 0;
  for (int i = 0; i < Y.nb; i++) {
    c += pc(Y.b[i]);
    for (u32 r = Y.b[i]; r; r &= r - 1) { int x = __builtin_ctz(r); by[x] = i; lugY[x] = c; }
    if (pc(Y.b[i]) == 2) { parY |= Y.b[i]; py[npy++] = Y.b[i]; }
  }
  // Marco del §1: dos parejas {a,b} y {e,f} con a<b<e<f, g suelta, y no son parejas de S.
  bool marco = false;
  if (npy == 2 && !(parY >> g & 1)) {
    u32 lo = py[0] < py[1] ? py[0] : py[1], hi = py[0] ^ py[1] ^ lo;
    bool sep = (31 - __builtin_clz(lo)) < __builtin_ctz(hi);
    bool enS = false;
    for (int i = 0; i < S.nb; i++) if (S.b[i] == py[0] || S.b[i] == py[1]) enS = true;
    marco = sep && !enS;
  }
  if (marco) transMarco++;
  // Inversión.
  { Disp A, B; A.nb = S.nb; B.nb = Y.nb;
    for (int i = 0; i < S.nb; i++) A.b[i] = S.b[S.nb - 1 - i];
    for (int i = 0; i < Y.nb; i++) B.b[i] = Y.b[Y.nb - 1 - i];
    if (!continua(A, B, g)) invF++; }
  // Lema de clases: todo intervalo K de letras de L sueltas en Y, todo orden admitido.
  for (int lo = 0; lo < N; lo++)
    for (int hi = lo + 1; hi < N; hi++) {
      u32 Km = ((1u << (hi + 1)) - 1) & ~((1u << lo) - 1);
      if (Km & parY) break;
      int ord[16], n = 0;
      for (int x = lo; x <= hi; x++) ord[n++] = x;
      std::sort(ord, ord + n, [&](int x, int y) { return bs[x] != bs[y] ? bs[x] < bs[y] : x < y; });
      int pp[8], np = 0;
      for (int i = 0; i + 1 < n; i++) if (bs[ord[i]] == bs[ord[i + 1]]) pp[np++] = i;
      int pos[16], m = 0;
      for (int i = 0; i < Y.nb; i++) if (Y.b[i] & Km) pos[m++] = i;
      for (int mk = 0; mk < (1 << np); mk++) {
        int o[16];
        for (int i = 0; i < n; i++) o[i] = ord[i];
        for (int j = 0; j < np; j++) if (mk >> j & 1) std::swap(o[pp[j]], o[pp[j] + 1]);
        Disp Y2 = Y; bool igual = true;
        for (int i = 0; i < n; i++) { u32 b = 1u << o[i]; if (Y2.b[pos[i]] != b) igual = false; Y2.b[pos[i]] = b; }
        if (igual) { clIgual++; continue; }
        clPruebas++;
        if (parS & Km) clConPareja++;
        if (marco) clMarco++;
        if (!continua(S, Y2, g)) {
          clFallas++;
          if (clFallas <= 5) { printf("FALLA clases: S = "); imprime(S, g); printf(" ; Y = "); imprime(Y, g); printf(" ; K = %d..%d\n", lo, hi); }
        }
      }
    }
  // Controles negativos con dos letras x < y sueltas en Y y en bloques distintos de S.
  for (int x = 0; x < N; x++)
    for (int y = x + 1; y < N; y++) {
      if (bs[x] == bs[y] || by[x] == by[y]) continue;
      int pri = bs[x] < bs[y] ? x : y, seg = x + y - pri;
      bool sueltas = !(parY >> x & 1) && !(parY >> y & 1);
      bool ordenS = by[pri] < by[seg];
      Disp Y2 = Y;
      Y2.b[by[x]] = (Y.b[by[x]] ^ (1u << x)) | (1u << y);
      Y2.b[by[y]] = (Y.b[by[y]] ^ (1u << y)) | (1u << x);
      if (sueltas && y >= x + 2 && !ordenS) { niPruebas++; if (!continua(S, Y2, g)) niFallas++; }   // K no es un intervalo
      if (sueltas && y == x + 1 && ordenS) { ocPruebas++; if (!continua(S, Y2, g)) ocFallas++; }    // orden contrario al de S
      if (!sueltas && y == x + 1 && !ordenS) { pyPruebas++; if (!continua(S, Y2, g)) pyFallas++; }  // una letra en pareja de Y
    }
  // Lema de borrado: toda letra z suelta en S y en Y. d = lugar en Y menos lugar en S.
  for (int z = 0; z < N; z++) {
    if ((parS >> z & 1) || (parY >> z & 1)) continue;
    Disp S2, Y2; S2.nb = 0; Y2.nb = 0;
    for (int i = 0; i < S.nb; i++) if (i != bs[z]) S2.b[S2.nb++] = S.b[i];
    for (int i = 0; i < Y.nb; i++) if (i != by[z]) Y2.b[Y2.nb++] = Y.b[i];
    int d = lugY[z] - lugS[z];
    int idx = d < -3 ? 0 : d > 3 ? 6 : d + 3;
    bo[idx]++;
    bool ok = continua(S2, Y2, g);
    if (d == 0 || d == 1) {
      if (lugS[z] == 1) boPrim++;
      if (lugS[z] == N) boUlt++;
      if (parS) boParS++;
    }
    if (!ok) {
      boF[idx]++;
      if (ejemplos[idx] < 1 || ((d == 0 || d == 1) && ejemplos[idx] < 5)) {
        ejemplos[idx]++;
        printf("%s borrado con d = %d: S = ", (d == 0 || d == 1) ? "FALLA" : "ejemplo sin condicion,", d);
        imprime(S, g); printf(" ; Y = "); imprime(Y, g); printf(" ; z = %d\n", z);
      }
    }
  }
}
static bool hojaL(Busca& q, void*) {
  Disp Y; Y.nb = q.prof;
  for (int i = 0; i < q.prof; i++) Y.b[i] = q.yb[q.pila[i]];
  prueba(Sact, Y);
  return false;
}
int main(int argc, char** argv) {
  if (argc < 3) return 1;
  bool general = !strcmp(argv[1], "general");
  N = atoi(argv[2]);
  int nS = argc > 3 ? atoi(argv[3]) : 0;
  if (argc > 4) rng_s ^= (u64)atoll(argv[4]) * 0x9E3779B97F4A7C15ull;
  std::vector<Disp> Ss; Disp D; D.nb = 0;
  todas((1u << N) - 1, D, 0, 99, Ss);
  u64 totalS = Ss.size();
  if (nS > 0) {
    for (int i = 0; i < nS; i++) { u64 j = i + rnd() % (Ss.size() - i); std::swap(Ss[i], Ss[j]); }
    Ss.resize(nS);
  }
  Busca Q; Q.hoja = hojaL;
  u64 ingenuo = 0, sumaIng = 0, nY = 0;
  bool conIngenuo = (nS == 0 && N <= 6);
  if (general) {
    u32 bl[40]; int n = 0;
    for (int x = 0; x <= N; x++) bl[n++] = 1u << x;
    for (int x = 0; x <= N; x++) for (int y = x + 1; y <= N; y++) bl[n++] = (1u << x) | (1u << y);
    Q.destino(bl, n, N);
    for (auto& S : Ss) { Sact = S; Q.origen(S); Q.prof = 0; Q.enumera(0, true); }
    if (conIngenuo) {
      std::vector<Disp> Ys; D.nb = 0; todas((1u << (N + 1)) - 1, D, 0, 99, Ys); nY = Ys.size();
      for (auto& S : Ss) for (auto& Y : Ys) if (continua(S, Y, N)) { ingenuo++; sumaIng += huella(S) * 1000003ull + huella(Y); }
    }
  } else {
    for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++)
      for (int c = a + 1; c < N; c++) for (int d = c + 1; d < N; d++) {
        if (c == b || d == b) continue;
        u32 p1 = (1u << a) | (1u << b), p2 = (1u << c) | (1u << d);
        u32 bl[16]; int n = 0; bl[n++] = p1; bl[n++] = p2;
        for (int x = 0; x <= N; x++) if (!((p1 | p2) >> x & 1)) bl[n++] = 1u << x;
        Q.destino(bl, n, N);
        for (auto& S : Ss) { Sact = S; Q.origen(S); Q.prof = 0; Q.enumera(0, true); }
        if (conIngenuo) {
          int perm[16]; for (int i = 0; i < n; i++) perm[i] = i;
          do {
            Disp Y; Y.nb = n; for (int i = 0; i < n; i++) Y.b[i] = bl[perm[i]];
            nY++;
            for (auto& S : Ss) if (continua(S, Y, N)) { ingenuo++; sumaIng += huella(S) * 1000003ull + huella(Y); }
          } while (std::next_permutation(perm, perm + n));
        }
      }
  }
  printf("modo=%s N=%d origenes=%llu de %llu\n", argv[1], N, (u64)Ss.size(), totalS);
  printf("transiciones=%llu huella=%llu en_el_marco_del_1=%llu hojas_que_no_continuan=%llu\n", trans, suma, transMarco, malDFS);
  if (conIngenuo) printf("recorrido_ingenuo: destinos=%llu transiciones=%llu huella=%llu %s\n", nY, ingenuo, sumaIng, (ingenuo == trans && sumaIng == suma) ? "COINCIDE" : "DIFIERE");
  printf("inversion: fallas=%llu\n", invF);
  printf("lema_de_clases: pruebas=%llu (con pareja de S en K: %llu; en el marco del 1: %llu) fallas=%llu sin_cambio=%llu\n", clPruebas, clConPareja, clMarco, clFallas, clIgual);
  printf("negativo K_no_intervalo: pruebas=%llu fallas=%llu\n", niPruebas, niFallas);
  printf("negativo orden_contrario: pruebas=%llu fallas=%llu\n", ocPruebas, ocFallas);
  printf("negativo letra_en_pareja_de_Y: pruebas=%llu fallas=%llu\n", pyPruebas, pyFallas);
  printf("lema_de_borrado por d (<=-3,-2,-1,0,1,2,>=3):\n  pruebas:");
  for (int i = 0; i < 7; i++) printf(" %llu", bo[i]);
  printf("\n  fallas: ");
  for (int i = 0; i < 7; i++) printf(" %llu", boF[i]);
  printf("\n  con d en {0,1}: z primera=%llu z ultima=%llu S con parejas=%llu\n", boPrim, boUlt, boParS);
  return 0;
}
