// prueba_nucleo.cpp
// Cruza el núcleo con una fuerza bruta literal de las definiciones.
// La fuerza bruta no comparte código de búsqueda con el núcleo.
// - Gale literal: compara cantidades en cada umbral, con conjuntos de bits.
// - Servir literal: reglas (i) y (ii).
// - Transición literal: cada prefijo del origen busca servidor entre los prefijos del destino.
//   Un servidor de P tiene |P| o |P|+1 letras: miramos solo esos dos tamaños.
// - Viva, continuación y cadena: recorre toda disposición del destino.
// Uso: prueba_nucleo modo [semilla]
//   modo a: ventanas al azar con c de 4 a 8 (cualquier emparejamiento).
//   modo l9: toda ventana de tipo L con c=9 y toda W_7.
//   modo l10: ventanas de tipo L con c=10 y una muestra de disposiciones.
//   modo g: ventanas de tipo L con c de 11 a 14, contra una búsqueda lenta con servir literal.
#include "nucleo.h"
#include "literal.h"

static u64 semilla = 12345;
static u32 azar() { semilla = semilla * 6364136223846793005ULL + 1442695040888963407ULL; return (u32)(semilla >> 33); }

static void emparejaAzar(Palabra& w, int L, int minPar, int maxPar) {
  w.L = L; w.npar = 0;
  int quiero = minPar + (maxPar > minPar ? azar() % (maxPar - minPar + 1) : 0);
  bool us[16] = {false};
  int intentos = 0;
  while (w.npar < quiero && intentos < 200) {
    intentos++;
    int a = azar() % L, b = azar() % L;
    if (a == b || us[a] || us[b]) continue;
    if (a > b) std::swap(a, b);
    w.par[w.npar][0] = a; w.par[w.npar][1] = b; w.npar++;
    us[a] = us[b] = true;
  }
}

static long nPruebas = 0, nDif = 0, nCad = 0, nCont = 0, nFalla = 0, nVivas = 0, nMuertas = 0;
static DosPasos* dp;
static UnPaso* up;

// Las dos palabras de arriba, con la tabla literal de B vivas.
struct Arriba {
  Palabra wB, wE;
  Bloques blB, blE;
  std::vector<std::vector<int> > pB, pE;
  std::vector<Pref> prB, prE;
  std::vector<signed char> viva;   // -1: sin calcular
  int c;
  void arma(const Palabra& b, const Palabra& e, bool tablaEntera) {
    wB = b; wE = e; c = e.L;
    todas(wB, pB, blB); todas(wE, pE, blE);
    prB.resize(pB.size()); prE.resize(pE.size());
    for (size_t i = 0; i < pE.size(); i++) prE[i] = prefijos(blE, pE[i]);
    for (size_t i = 0; i < pB.size(); i++) prB[i] = prefijos(blB, pB[i]);
    viva.assign(pB.size(), -1);
    up->prepara(wE);
    if (tablaEntera) for (size_t i = 0; i < pB.size(); i++) esViva(i);
  }
  bool esViva(size_t i) {
    if (viva[i] >= 0) return viva[i];
    bool v = false;
    for (size_t j = 0; j < pE.size() && !v; j++)
      if (transLit(prB[i], prE[j], c - 1)) v = true;
    viva[i] = v;
    // El paso suelto del núcleo.
    Disp dB;
    armaDisp(blB, pB[i], INC[c - 1], dB);
    up->ordena(dB.posL);
    bool v2 = up->existe(dB.o);
    nPruebas++;
    if (v2 != v) { nDif++; if (nDif < 10) printf("DIFERENCIA en viva, c=%d\n", c); }
    if (v) nVivas++; else nMuertas++;
    return v;
  }
};

// Compara toda disposición de W_{c-2}. muestra>0: toma esa cantidad de C al azar.
static void comparaAbajo(Arriba& ar, const Palabra& wC, long muestra) {
  int c = ar.c;
  Bloques blC;
  std::vector<std::vector<int> > pC;
  todas(wC, pC, blC);
  dp->prepara(ar.wB, ar.wE);
  Disp dC;
  size_t total = pC.size();
  for (size_t ii = 0; ii < (muestra > 0 ? (size_t)muestra : total); ii++) {
    size_t i = muestra > 0 ? azar() % total : ii;
    Pref prC = prefijos(blC, pC[i]);
    long cont = 0; bool cad = false;
    for (size_t j = 0; j < ar.pB.size(); j++)
      if (transLit(prC, ar.prB[j], c - 2)) { cont++; if (ar.esViva(j)) cad = true; }
    armaDisp(blC, pC[i], INC[c - 2], dC);
    dp->nPrimero = false;
    bool k1 = dp->cadena(dC.o, dC.posL);
    long c1 = dp->ncont;
    bool k2 = dp->cadenaTodas(dC.o, dC.posL);
    long c2 = dp->ncont;
    dp->nPrimero = true;
    bool k3 = dp->cadena(dC.o, dC.posL);
    long c3 = dp->ncont;
    dp->nPrimero = false;
    nPruebas++;
    bool mal = (k1 != cad) || (k2 != cad) || (k3 != cad) || (c2 != cont) || (!cad && (c1 != cont || c3 != cont)) || (cad && (c1 < 1 || c3 < 1));
    if (mal) {
      nDif++;
      if (nDif < 10) printf("DIFERENCIA en C, c=%d: literal cad=%d cont=%ld; nucleo %d %d %d, cont %ld %ld %ld\n", c, (int)cad, cont, (int)k1, (int)k2, (int)k3, c1, c2, c3);
    }
    if (cad) nCad++;
    if (cont > 0) nCont++;
    if (!cad && cont > 0) nFalla++;
  }
}

static void todaW(Arriba& ar, int L, int desde, int us, Palabra& w) {
  comparaAbajo(ar, w, 0);
  for (int a = desde; a < L; a++) if (!(us >> a & 1))
    for (int b = a + 1; b < L; b++) if (!(us >> b & 1)) {
      w.par[w.npar][0] = a; w.par[w.npar][1] = b; w.npar++;
      todaW(ar, L, a + 1, us | 1 << a | 1 << b, w);
      w.npar--;
    }
}

// Búsqueda lenta de un paso, con servir literal.
// Guarda los conjuntos sin continuación, como el núcleo.
// Sirve para cruzar el núcleo con c grande, donde no cabe recorrer todo el destino.
struct Lenta {
  Bloques bl;
  int g;
  Pref D, E;
  long nodos, tope;
  bool cortada;
  std::vector<u32> sello;
  u32 gen;
  Lenta() : sello(1 << 15, 0), gen(0) {}
  // Devuelve la cantidad de destinos completos vistos. Corta si alFinal acepta uno.
  template <class F> long baja(int V, int t, F& alFinal, bool& hallada) {
    if (t == bl.L) { if (alFinal(E)) hallada = true; return 1; }
    if (sello[V] == gen) return 0;
    if (++nodos > tope) { cortada = true; return 0; }
    long suma = 0;
    for (int k = 0; k < bl.nb; k++) {
      if (V & bl.bm[k]) continue;
      int t2 = t + bl.bs[k], V2 = V | bl.bm[k];
      if (t2 > bl.L) continue;
      if (bl.bs[k] == 2) E.m[t + 1] = -1;
      E.m[t2] = V2;
      bool ok = true;
      for (int s = t; s < t2 && ok; s++) {
        if (D.m[s] < 0) continue;
        bool sv = (E.m[s] >= 0 && sirveLit(E.m[s], D.m[s], g)) || (E.m[s + 1] >= 0 && sirveLit(E.m[s + 1], D.m[s], g));
        if (!sv) ok = false;
      }
      if (!ok) continue;
      suma += baja(V2, t2, alFinal, hallada);
      if (hallada || cortada) return suma;
    }
    if (suma == 0) sello[V] = gen;
    return suma;
  }
  template <class F> bool corre(const Palabra& w, const Pref& origen, long tp, long& vistos, F alFinal) {
    armaBloques(bl, w);
    g = w.L - 1;
    D = origen;
    E.L = w.L;
    for (int s = 0; s < 17; s++) E.m[s] = -1;
    E.m[0] = 0;
    nodos = 0; tope = tp; cortada = false;
    gen++;
    bool hallada = false;
    vistos = baja(0, 0, alFinal, hallada);
    return hallada;
  }
};

// Prueba suelta de la comparación por vectores de cuentas, con 13 y 14 letras.
static void pruebaCuentas() {
  long n = 0, dif = 0;
  for (int L = 6; L <= 14; L++) {
    int g = L - 1;
    for (int it = 0; it < 400000; it++) {
      int P = azar() & ((1 << (L - 1)) - 1);
      int V = azar() & ((1 << L) - 1);
      u64 cP = 0, cV = 0;
      for (int z = 0; z < L; z++) { if (P >> z & 1) cP += INC[z]; if (V >> z & 1) cV += INC[z]; }
      if (pc(V) == pc(P)) { n++; if (cabe(cP, cV) != galeLit(P, V)) dif++; }
      if (pc(V) == pc(P) + 1) { n++; if (cabe(cV, cP + INC[g]) != galeLit(V, P | (1 << g))) dif++; }
    }
  }
  printf("prueba de cuentas: %ld comparaciones de Gale con 6 a 14 letras, %ld diferencias\n", n, dif);
  nPruebas += n;
  nDif += dif;
}

// Modo g: ventanas de tipo L con c de 11 a 14. Compara el núcleo con la búsqueda lenta.
static void modoGrande() {
  pruebaCuentas();
  Lenta* l1 = new Lenta();
  Lenta* l2 = new Lenta();
  long cerradas = 0, conCont = 0, cortadas = 0, comparadas = 0;
  for (int c = 11; c <= 14; c++) {
    long antes = comparadas;
    int nv = 200;
    for (int it = 0; it < nv; it++) {
      // Ventana de tipo L al azar.
      int u, v, x, y, p, h, r, rr;
      while (true) {
        int a[4], b[4];
        for (int i = 0; i < 4; i++) a[i] = azar() % (c - 3);
        for (int i = 0; i < 4; i++) b[i] = azar() % (c - 2);
        std::sort(a, a + 4); std::sort(b, b + 4);
        if (a[0] == a[1] || a[1] == a[2] || a[2] == a[3]) continue;
        if (b[0] == b[1] || b[1] == b[2] || b[2] == b[3]) continue;
        if (b[1] <= a[3]) continue;
        u = a[0]; v = a[1]; x = a[2]; y = a[3]; p = b[0]; h = b[1]; r = b[2]; rr = b[3];
        break;
      }
      Palabra wB, wE, wC;
      wB.L = c - 1; wB.npar = 2; wB.par[0][0] = p; wB.par[0][1] = h; wB.par[1][0] = r; wB.par[1][1] = rr;
      wE.L = c; wE.npar = 2; wE.par[0][0] = u; wE.par[0][1] = v; wE.par[1][0] = x; wE.par[1][1] = y;
      // W_{c-2} con una o dos parejas. La mitad de las veces, con una letra más pesada que rr.
      wC.L = c - 2; wC.npar = 0;
      int quiero = 1 + azar() % 2;
      bool us[16] = {false};
      int intentos = 0;
      while (wC.npar < quiero && intentos < 500) {
        intentos++;
        int a = azar() % (c - 2), b = azar() % (c - 2);
        if (a == b || us[a] || us[b]) continue;
        if (a > b) std::swap(a, b);
        if (azar() % 2 == 0 && rr < c - 3 && !(b > rr && (a < r || a > rr))) continue;
        wC.par[wC.npar][0] = a; wC.par[wC.npar][1] = b; wC.npar++;
        us[a] = us[b] = true;
      }
      Bloques blC;
      armaBloques(blC, wC);
      dp->prepara(wB, wE);
      int hechas = 0, vueltas = 0;
      while (hechas < 60 && vueltas < 200000) {
        vueltas++;
        std::vector<int> perm(blC.nb);
        for (int i = 0; i < blC.nb; i++) perm[i] = i;
        for (int i = blC.nb - 1; i > 0; i--) std::swap(perm[i], perm[azar() % (i + 1)]);
        // La mitad de las veces lleva las parejas a las puntas.
        if (vueltas % 2 == 0) {
          int ini = 0, fin = blC.nb - 1;
          for (int q = 0; q < wC.npar; q++) {
            int lugar = -1;
            for (int i = 0; i < blC.nb; i++) if (perm[i] == q) lugar = i;
            int destino = (azar() % 2) ? ini : fin;
            std::swap(perm[lugar], perm[destino]);
            if (destino == ini) ini++; else fin--;
          }
        }
        Disp d;
        armaDisp(blC, perm, INC[c - 2], d);
        int pp = d.posB[p], ph = d.posB[h], pr = d.posB[r], ps = d.posB[rr];
        int lo = pp < ph ? pp : ph, hi = pp < ph ? ph : pp;
        if (!(lo < pr && pr < hi && lo < ps && ps < hi)) continue;
        hechas++;
        Pref prC = prefijos(blC, perm);
        long contLenta = 0, vistos2 = 0;
        bool cortada = false;
        bool cadLenta = l1->corre(wB, prC, 200000, contLenta, [&](Pref& B) {
          bool viva = l2->corre(wE, B, 200000, vistos2, [](Pref&) { return true; });
          if (l2->cortada) { cortada = true; return true; }
          return viva;
        });
        if (l1->cortada) cortada = true;
        if (cortada) { cortadas++; continue; }
        bool cad = dp->cadena(d.o, d.posL);
        long cont = dp->ncont;
        comparadas++;
        nPruebas++;
        bool mal = (cad != cadLenta) || (!cad && cont != contLenta);
        if (mal) { nDif++; if (nDif < 10) printf("DIFERENCIA en modo g, c=%d: lenta cad=%d cont=%ld; nucleo cad=%d cont=%ld\n", c, (int)cadLenta, contLenta, (int)cad, cont); }
        if (cad) nCad++;
        if (!cad) { cerradas++; if (cont > 0) { conCont++; nFalla++; } }
        if (cad || cont > 0) nCont++;
      }
    }
    printf("modo g, c=%d: %d ventanas, %ld disposiciones comparadas\n", c, nv, comparadas - antes);
  }
  printf("modo g: cerradas %ld, de ellas con continuacion %ld; busquedas lentas cortadas por tope %ld\n", cerradas, conCont, cortadas);
}

int main(int argc, char** argv) {
  iniciaNucleo();
  dp = new DosPasos();
  up = new UnPaso();
  const char* modo = argc > 1 ? argv[1] : "a";
  if (argc > 2) semilla = atoll(argv[2]);
  Arriba* ar = new Arriba();
  if (!strcmp(modo, "a")) {
    for (int c = 4; c <= 8; c++) {
      int nv = c <= 6 ? 400 : (c == 7 ? 60 : 40);
      long antes = nPruebas;
      for (int it = 0; it < nv; it++) {
        Palabra wC, wB, wE;
        emparejaAzar(wC, c - 2, 0, (c - 2) / 2);
        if (c <= 7) { emparejaAzar(wB, c - 1, 0, (c - 1) / 2); emparejaAzar(wE, c, 0, c / 2); }
        else { emparejaAzar(wB, c - 1, 1, 3); emparejaAzar(wE, c, 2, 4); }
        ar->arma(wB, wE, true);
        comparaAbajo(*ar, wC, 0);
      }
      printf("modo a, c=%d: %d ventanas, %ld pruebas\n", c, nv, nPruebas - antes);
    }
  } else if (!strcmp(modo, "g")) {
    modoGrande();
  } else if (!strcmp(modo, "l9") || !strcmp(modo, "l10")) {
    int c = !strcmp(modo, "l9") ? 9 : 10;
    int nvent = 0, usadas = 0;
    for (int u = 0; u <= c - 4; u++) for (int v = u + 1; v <= c - 4; v++) for (int x = v + 1; x <= c - 4; x++) for (int y = x + 1; y <= c - 4; y++)
      for (int p = 0; p <= c - 3; p++) for (int h = p + 1; h <= c - 3; h++) for (int r = h + 1; r <= c - 3; r++) for (int rr = r + 1; rr <= c - 3; rr++) {
        if (h <= y) continue;
        Palabra wB, wE;
        wB.L = c - 1; wB.npar = 2; wB.par[0][0] = p; wB.par[0][1] = h; wB.par[1][0] = r; wB.par[1][1] = rr;
        wE.L = c; wE.npar = 2; wE.par[0][0] = u; wE.par[0][1] = v; wE.par[1][0] = x; wE.par[1][1] = y;
        nvent++;
        if (c == 9) {
          ar->arma(wB, wE, true);
          Palabra wC; wC.L = c - 2; wC.npar = 0;
          todaW(*ar, c - 2, 0, 0, wC);
          usadas++;
        } else {
          // c=10: una ventana de cada nueve; W_8 al azar con una a tres parejas; muestra de C.
          if (nvent % 9 != 1) continue;
          usadas++;
          ar->arma(wB, wE, false);
          for (int it = 0; it < 5; it++) {
            Palabra wC;
            emparejaAzar(wC, c - 2, 1, 3);
            comparaAbajo(*ar, wC, 400);
          }
        }
      }
    printf("modo %s: %d pares (W_{c-1}, W_c) de tipo L; usados %d\n", modo, nvent, usadas);
  }
  printf("pruebas: %ld\n", nPruebas);
  printf("B vivas: %ld, B muertas: %ld\n", nVivas, nMuertas);
  printf("C con cadena: %ld, con continuacion: %ld, fallas de dos pasos: %ld\n", nCad, nCont, nFalla);
  printf("diferencias: %ld\n", nDif);
  printf("%s\n", nDif == 0 ? "TODO COINCIDE" : "HAY DIFERENCIAS");
  printf("segundos de procesador: %.1f\n", segundos());
  return nDif != 0;
}
