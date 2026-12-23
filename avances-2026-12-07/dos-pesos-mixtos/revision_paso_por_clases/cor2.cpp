// cor2.cpp: Corolario 2 (dos pasos) por fuerza bruta en ventanas abstractas.
// «C tiene cadena» se decide con pesos: se recorre toda B que continúa a C y se busca E.
// Se compara C con C', que cambia dos genéricas de pesos vecinos w y w+1 (misma clase fina).
// Esos cambios generan toda permutación de una clase fina.
// Uso: cor2 todas N maxPC limite semilla
//        Toda ventana de N letras con dos genéricas de pesos vecinos (o una muestra de `limite`). Toda C.
//      cor2 una N b1 b2 b3 b4 e1 e2 e3 e4 nC maxPC semilla filtro
//        Ventana con parejas de B {b1,b2},{b3,b4} y de E {e1,e2},{e3,e4}. nC = 0: toda C. Si no, nC al azar.
//        filtro = 1: solo C con la pareja pesada de B entre las letras de la liviana (régimen).
#include "nucleo.h"
#include <unordered_map>
static int N;
static u32 pB[2], pE[2], esp;
static Busca QB, QE;
static std::unordered_map<u64, char> viva;
static u64 nC, r0, r1, r3, pares, difCad, difCont, par0, par1, par3, nVent;
static bool ambos = false;

static bool hojaB(Busca& q, void* ctx) {
  u64 key = 0;
  for (int i = 0; i < q.prof; i++) key = key * 16 + q.pila[i];
  auto it = viva.find(key); bool v;
  if (it == viva.end()) {
    Disp B; B.nb = q.prof;
    for (int i = 0; i < q.prof; i++) B.b[i] = q.yb[q.pila[i]];
    QE.origen(B); v = QE.existe(0, true); viva[key] = v;
  } else v = it->second;
  *(int*)ctx |= v ? 3 : 1;
  return v;
}
// Bit 1: C tiene continuación. Bit 2: C tiene cadena.
static int cadena(const Disp& C) {
  int r = 0;
  QB.origen(C); QB.ctx = &r; QB.hoja = hojaB; QB.prof = 0;
  QB.enumera(0, true);
  return r;
}
static void ventana() {
  viva.clear(); nVent++;
  esp = pB[0] | pB[1] | pE[0] | pE[1];
  u32 bl[16]; int n = 0;
  bl[n++] = pB[0]; bl[n++] = pB[1];
  for (int x = 0; x <= N; x++) if (!((pB[0] | pB[1]) >> x & 1)) bl[n++] = 1u << x;
  QB.destino(bl, n, N);
  n = 0; bl[n++] = pE[0]; bl[n++] = pE[1];
  for (int x = 0; x <= N + 1; x++) if (!((pE[0] | pE[1]) >> x & 1)) bl[n++] = 1u << x;
  QE.destino(bl, n, N + 1);
}
static void examina(const Disp& C) {
  int bl[16];
  for (int i = 0; i < C.nb; i++) {
    if (C.b[i] == pB[0] || C.b[i] == pB[1]) return;   // ninguna pareja de B es pareja de C
    for (u32 r = C.b[i]; r; r &= r - 1) bl[__builtin_ctz(r)] = i;
  }
  int r = cadena(C);
  nC++; (r == 0 ? r0 : r == 1 ? r1 : r3)++;
  for (int w = 0; w + 1 < N; w++) {
    if (esp >> w & 3) continue;
    if (bl[w] == bl[w + 1]) continue;
    if (!ambos && bl[w] > bl[w + 1]) continue;
    Disp C2 = C;
    for (int i = 0; i < C.nb; i++) {
      u32 b = C.b[i], x = (b >> w) & 1, y = (b >> (w + 1)) & 1;
      if (x != y) C2.b[i] = b ^ (3u << w);
    }
    int r2 = cadena(C2);
    pares++;
    if ((r & 2) != (r2 & 2)) { difCad++; if (difCad <= 5) { printf("DIFIERE cadena: C = "); imprime(C, 99); printf(" ; w = %d\n", w); } }
    if ((r & 1) != (r2 & 1)) difCont++;
    if (r == r2) (r == 0 ? par0 : r == 1 ? par1 : par3)++;
  }
}
static Disp azar(int maxPC) {
  int p[16];
  for (int i = 0; i < N; i++) p[i] = i;
  for (int i = N - 1; i > 0; i--) std::swap(p[i], p[rnd() % (i + 1)]);
  Disp C; C.nb = 0; int np = 0;
  for (int i = 0; i < N;) {
    if (np < maxPC && i + 1 < N && rnd() % 3 == 0) { C.b[C.nb++] = (1u << p[i]) | (1u << p[i + 1]); i += 2; np++; }
    else { C.b[C.nb++] = 1u << p[i]; i++; }
  }
  return C;
}
static bool enRegimen(const Disp& C) {
  int bl[16];
  for (int i = 0; i < C.nb; i++) for (u32 r = C.b[i]; r; r &= r - 1) bl[__builtin_ctz(r)] = i;
  u32 lo = pB[0] < pB[1] ? pB[0] : pB[1], hi = pB[0] ^ pB[1] ^ lo;
  int a = bl[__builtin_ctz(lo)], b = bl[31 - __builtin_clz(lo)], e = bl[__builtin_ctz(hi)], f = bl[31 - __builtin_clz(hi)];
  int m = a < b ? a : b, M = a + b - m;
  return m < e && e < M && m < f && f < M;
}
static void informe(const char* t) {
  printf("%s N=%d ventanas=%llu | C=%llu sin_continuacion=%llu fallas(con continuacion, sin cadena)=%llu con_cadena=%llu | pares C,C'=%llu dif_cadena=%llu dif_continuacion=%llu | pares sin cadena: sin_continuacion=%llu fallas=%llu ; pares con cadena=%llu\n",
         t, N, nVent, nC, r0, r1, r3, pares, difCad, difCont, par0, par1, par3);
}
int main(int argc, char** argv) {
  if (argc < 6) return 1;
  N = atoi(argv[2]);
  if (!strcmp(argv[1], "todas")) {
    int maxPC = atoi(argv[3]), limite = atoi(argv[4]);
    rng_s ^= (u64)atoll(argv[5]) * 0x9E3779B97F4A7C15ull;
    std::vector<std::pair<u32, u32>> PP;
    for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++)
      for (int c = a + 1; c < N; c++) for (int d = c + 1; d < N; d++)
        if (c != b && d != b) PP.push_back({(1u << a) | (1u << b), (1u << c) | (1u << d)});
    std::vector<std::pair<int, int>> V;
    for (int i = 0; i < (int)PP.size(); i++) for (int j = 0; j < (int)PP.size(); j++) {
      u32 b1 = PP[i].first, b2 = PP[i].second, e1 = PP[j].first, e2 = PP[j].second;
      if (e1 == b1 || e1 == b2 || e2 == b1 || e2 == b2) continue;   // ninguna pareja de E es pareja de B
      u32 gen = ~(b1 | b2 | e1 | e2) & ((1u << N) - 1);
      if (!(gen & (gen >> 1))) continue;
      V.push_back({i, j});
    }
    u64 total = V.size();
    if (limite > 0 && (int)V.size() > limite) {
      for (int i = 0; i < limite; i++) std::swap(V[i], V[i + rnd() % (V.size() - i)]);
      V.resize(limite);
    }
    std::vector<Disp> Cs; Disp D; D.nb = 0;
    todas((1u << N) - 1, D, 0, maxPC, Cs);
    for (auto& v : V) {
      pB[0] = PP[v.first].first; pB[1] = PP[v.first].second; pE[0] = PP[v.second].first; pE[1] = PP[v.second].second;
      ventana();
      for (auto& C : Cs) examina(C);
    }
    printf("ventanas con dos genericas vecinas: %llu ; parejas en C: hasta %d\n", total, maxPC);
    informe("todas");
  } else {
    if (argc < 15) return 1;
    int x[8];
    for (int i = 0; i < 8; i++) x[i] = atoi(argv[3 + i]);
    int nc = atoi(argv[11]), maxPC = atoi(argv[12]);
    rng_s ^= (u64)atoll(argv[13]) * 0x9E3779B97F4A7C15ull;
    int filtro = atoi(argv[14]);
    pB[0] = (1u << x[0]) | (1u << x[1]); pB[1] = (1u << x[2]) | (1u << x[3]);
    pE[0] = (1u << x[4]) | (1u << x[5]); pE[1] = (1u << x[6]) | (1u << x[7]);
    ventana();
    if (nc == 0) {
      std::vector<Disp> Cs; Disp D; D.nb = 0;
      todas((1u << N) - 1, D, 0, maxPC, Cs);
      for (auto& C : Cs) if (!filtro || enRegimen(C)) examina(C);
    } else {
      ambos = true;
      for (int i = 0; i < nc;) { Disp C = azar(maxPC); if (filtro && !enRegimen(C)) continue; examina(C); i++; }
    }
    printf("B: {%d,%d},{%d,%d} E: {%d,%d},{%d,%d} nC=%d maxPC=%d filtro=%d\n", x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7], nc, maxPC, filtro);
    informe("una");
  }
  return 0;
}
