// Motor en C++ del revisor. Segunda escritura de las definiciones.
//
// Fuente: el texto de DOS_PASOS_PAREJA_ALTA.md, §1 a §4 y §6.
// No usa código ajeno. Repite en C++ lo que nucleo.py y ventana.py hacen
// en Python. Los dos juegos se comparan por sus cuentas hasta c = 7.
//
// Compilar: g++ -O2 -std=c++17 -o motor motor.cpp -lpthread
//
// Modos:
//   motor lemai <c> <hilos>            Lema I, recorrido completo.
//   motor dos <c> <hilos> <K> [arch]   Fallas de dos pasos por búsqueda
//                                      directa. Con K = 1, también el
//                                      proceso de la Proposición K.
//   motor leme <c> <hilos>             Lema E por fuerza bruta.
//   motor intentos <c> <hilos>         Dos intentos descartados del §6.
//   motor proceso <c> <hilos>          Proposición K por pares (B, cima),
//                                      sin C. Cadenas de cambios del
//                                      Lema I desde las B rodeadas.
//
// Ventana: C es de W_{c-2}, B de W_{c-1} y E de W_c. n = c-2 y g = c-1.

#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <mutex>
#include <string>
#include <thread>
#include <unordered_map>
#include <vector>

typedef uint16_t M16;
static const int MAXL = 10;
static const M16 NADA = 0xFFFF;

static inline int cuenta(unsigned x) { return __builtin_popcount(x); }
static inline int alta(unsigned x) { return 31 - __builtin_clz(x); }
static inline int baja(unsigned x) { return __builtin_ctz(x); }

// ---------------------------------------------------------------------
// Orden de Gale: X <= Y si, para todo umbral, X tiene a lo sumo tantas
// letras sobre el umbral como Y.
// ---------------------------------------------------------------------
static uint8_t *GALE;
static int LBITS;
static inline bool gale(unsigned X, unsigned Y) {
  return GALE[(X << LBITS) | Y];
}
static void armarGale(int L) {
  LBITS = L;
  size_t n = (size_t)1 << L;
  GALE = new uint8_t[n * n];
  for (size_t X = 0; X < n; X++)
    for (size_t Y = 0; Y < n; Y++) {
      bool ok = true;
      for (int t = 0; t < L && ok; t++)
        if (cuenta((unsigned)X >> t) > cuenta((unsigned)Y >> t)) ok = false;
      GALE[(X << L) | Y] = ok;
    }
}

// ---------------------------------------------------------------------
// Palabras y disposiciones
// ---------------------------------------------------------------------
struct Palabra {
  int m;
  std::vector<std::pair<int, int>> parejas;
  std::vector<M16> bloques;
  M16 enPareja;
};

static void recEmp(std::vector<int> libres, std::vector<std::pair<int, int>> act,
                   std::vector<std::vector<std::pair<int, int>>> &res) {
  if (libres.empty()) {
    res.push_back(act);
    return;
  }
  int a = libres[0];
  std::vector<int> resto(libres.begin() + 1, libres.end());
  recEmp(resto, act, res);
  for (size_t i = 0; i < resto.size(); i++) {
    std::vector<int> r2;
    for (size_t j = 0; j < resto.size(); j++)
      if (j != i) r2.push_back(resto[j]);
    auto a2 = act;
    a2.push_back({a, resto[i]});
    recEmp(r2, a2, res);
  }
}

static std::vector<Palabra> palabras(int m) {
  std::vector<std::vector<std::pair<int, int>>> emp;
  std::vector<int> libres;
  for (int i = 0; i < m; i++) libres.push_back(i);
  recEmp(libres, {}, emp);
  std::vector<Palabra> res;
  for (auto &e : emp) {
    Palabra w;
    w.m = m;
    w.parejas = e;
    std::sort(w.parejas.begin(), w.parejas.end());
    w.enPareja = 0;
    for (auto &p : w.parejas) {
      w.bloques.push_back((M16)((1u << p.first) | (1u << p.second)));
      w.enPareja |= (M16)((1u << p.first) | (1u << p.second));
    }
    for (int z = 0; z < m; z++)
      if (!((w.enPareja >> z) & 1)) w.bloques.push_back((M16)(1u << z));
    res.push_back(w);
  }
  return res;
}

struct Disp {
  uint8_t k;             // cantidad de bloques
  M16 blo[MAXL];         // bloques en orden
  M16 porTam[MAXL + 2];  // prefijo de cada tamaño, o NADA
  int pal;               // índice de su palabra
};

static void armarPorTam(Disp &D) {
  for (int i = 0; i < MAXL + 2; i++) D.porTam[i] = NADA;
  M16 P = 0;
  D.porTam[0] = 0;
  for (int i = 0; i < D.k; i++) {
    P |= D.blo[i];
    D.porTam[cuenta(P)] = P;
  }
}

static Disp deBloques(const M16 *blo, int k, int pal) {
  Disp D;
  D.k = (uint8_t)k;
  for (int i = 0; i < MAXL; i++) D.blo[i] = 0;
  for (int i = 0; i < k; i++) D.blo[i] = blo[i];
  D.pal = pal;
  armarPorTam(D);
  return D;
}

// Todas las disposiciones de todas las palabras de m letras.
static void disposiciones(const std::vector<Palabra> &pals, std::vector<Disp> &res,
                          std::vector<std::pair<int, int>> &rango) {
  for (size_t ip = 0; ip < pals.size(); ip++) {
    const Palabra &w = pals[ip];
    int k = (int)w.bloques.size();
    std::vector<int> perm(k);
    for (int i = 0; i < k; i++) perm[i] = i;
    int ini = (int)res.size();
    do {
      M16 blo[MAXL];
      for (int i = 0; i < k; i++) blo[i] = w.bloques[perm[i]];
      res.push_back(deBloques(blo, k, (int)ip));
    } while (std::next_permutation(perm.begin(), perm.end()));
    rango.push_back({ini, (int)res.size()});
  }
}

// Clave de una disposición: cada letra con una marca de fin de bloque.
static uint64_t clave(const M16 *blo, int k) {
  uint64_t r = 1;
  for (int i = 0; i < k; i++) {
    unsigned b = blo[i];
    while (b) {
      int z = baja(b);
      b &= b - 1;
      r = (r << 5) | (uint64_t)(z << 1) | (b ? 0u : 1u);
    }
  }
  return r;
}

// D -> E: cada prefijo de D tiene un servidor entre los prefijos de E.
// V sirve a P si (i) |V| = |P| y P <= V, o (ii) |V| = |P|+1 y V <= P+g.
static inline bool transicion(const Disp &D, const Disp &E, int g) {
  unsigned P = 0, gb = 1u << g;
  int s = 0;
  for (int i = 0;; i++) {
    M16 V = E.porTam[s];
    bool ok = (V != NADA && gale(P, V));
    if (!ok) {
      V = E.porTam[s + 1];
      ok = (V != NADA && gale(V, P | gb));
    }
    if (!ok) return false;
    if (i == D.k) break;
    P |= D.blo[i];
    s = cuenta(P);
  }
  return true;
}

// B tiene continuación en la palabra de bloques eb. Programación dinámica
// sobre conjuntos de bloques de E. La condición es local: mira dos
// prefijos seguidos de E.
static bool viva(const Disp &B, const std::vector<M16> &eb, int g) {
  int k = (int)eb.size();
  unsigned lleno = (1u << k) - 1, gb = 1u << g;
  M16 uni[1 << 8];
  uint8_t tam[1 << 8];
  bool llega[1 << 8];
  uni[0] = 0;
  tam[0] = 0;
  for (unsigned S = 1; S <= lleno; S++) {
    uni[S] = uni[S & (S - 1)] | eb[baja(S)];
    tam[S] = (uint8_t)cuenta(uni[S]);
    llega[S] = false;
  }
  llega[0] = true;
  for (unsigned S = 0; S < lleno; S++) {
    if (!llega[S]) continue;
    int s = tam[S];
    M16 Ps = B.porTam[s];
    bool hay = (Ps != NADA);
    bool porI = hay && gale(Ps, uni[S]);
    for (int i = 0; i < k; i++) {
      if ((S >> i) & 1) continue;
      unsigned S2 = S | (1u << i);
      if (llega[S2]) continue;
      int s2 = tam[S2];
      bool ok = true;
      if (hay && !porI) {
        if (!(s2 == s + 1 && gale(uni[S2], Ps | gb))) ok = false;
      }
      if (ok && s2 == s + 2) {
        M16 P1 = B.porTam[s + 1];
        if (P1 != NADA && !gale(uni[S2], P1 | gb)) ok = false;
      }
      if (ok) llega[S2] = true;
    }
  }
  return llega[lleno];
}

// ---------------------------------------------------------------------
// Cimas con exactamente dos parejas
// ---------------------------------------------------------------------
struct Cima {
  int u, v, x, y;  // y: la más pesada de las cuatro. x: su compañera.
  bool sep;        // con sep, (u,v) es la liviana y (x,y) la pesada
  std::vector<M16> blo;
  std::pair<int, int> p, q;  // las dos parejas, ordenadas
};

static std::vector<Cima> cimas(int c) {
  std::vector<Cima> res;
  for (int a = 0; a < c; a++)
    for (int b = a + 1; b < c; b++)
      for (int d = b + 1; d < c; d++)
        for (int e = d + 1; e < c; e++)
          for (int t = 0; t < 3; t++) {
            Cima K;
            if (t == 0) { K.u = a; K.v = b; K.x = d; K.y = e; K.sep = true; }
            if (t == 1) { K.u = a; K.v = d; K.x = b; K.y = e; K.sep = false; }
            if (t == 2) { K.u = b; K.v = d; K.x = a; K.y = e; K.sep = false; }
            K.p = {K.u, K.v};
            K.q = {K.x, K.y};
            if (K.q < K.p) std::swap(K.p, K.q);
            K.blo.push_back((M16)((1u << K.p.first) | (1u << K.p.second)));
            K.blo.push_back((M16)((1u << K.q.first) | (1u << K.q.second)));
            for (int z = 0; z < c; z++)
              if (z != a && z != b && z != d && z != e)
                K.blo.push_back((M16)(1u << z));
            res.push_back(K);
          }
  return res;
}

// Hipótesis (H). Caso G: x es suelta en W_{c-1}. Caso L: {x,y} no es
// una pareja de W_{c-1}.
static bool valeH(int c, const Palabra &nu, int x, int y) {
  if (y == c - 1) return !((nu.enPareja >> x) & 1);
  for (auto &p : nu.parejas)
    if (p.first == x && p.second == y) return false;
  return true;
}

// Las tres palabras vienen de un sistema de ternas.
static bool deSistema(int c, const Palabra &mu, const Palabra &nu, const Cima &K) {
  std::vector<unsigned> ts;
  for (auto &p : mu.parejas) ts.push_back((1u << p.first) | (1u << p.second) | (1u << (c - 2)));
  for (auto &p : nu.parejas) ts.push_back((1u << p.first) | (1u << p.second) | (1u << (c - 1)));
  ts.push_back((1u << K.p.first) | (1u << K.p.second) | (1u << c));
  ts.push_back((1u << K.q.first) | (1u << K.q.second) | (1u << c));
  for (size_t i = 0; i < ts.size(); i++)
    for (size_t j = i + 1; j < ts.size(); j++)
      if (cuenta(ts[i] & ts[j]) > 1) return false;
  return true;
}

// ---------------------------------------------------------------------
// Estructura (E0) a (E3), hipótesis de la Proposición K y «rodeada»
// ---------------------------------------------------------------------
struct Est {
  bool misma, e0, e1, e2, e3, rodeada, hipA, hipD;
  bool todo() const { return e0 && e1 && e2 && e3; }
};

static Est estructura(const M16 *blo, int k, int c, int u, int v, int x, int y) {
  int n = c - 2, g = c - 1;
  int pos[MAXL];
  for (int i = 0; i < k; i++) {
    unsigned b = blo[i];
    while (b) {
      pos[baja(b)] = i;
      b &= b - 1;
    }
  }
  Est r;
  bool casoG = (y == g);
  int hiI = std::min(y, n);
  r.misma = (pos[u] == pos[v]);
  int l1 = u, l2 = v;
  if (pos[u] > pos[v]) std::swap(l1, l2);
  int h1, h2;
  if (casoG) h1 = h2 = x;
  else if (pos[x] <= pos[y]) { h1 = x; h2 = y; }
  else { h1 = y; h2 = x; }
  auto enZona = [&](int i) { return !r.misma && pos[l1] < i && i < pos[l2]; };
  r.e0 = !r.misma;
  r.e1 = true;
  int minI = 99, maxI = -1;
  for (int z = x; z <= hiI; z++) {
    if (!enZona(pos[z])) r.e0 = false;
    if (cuenta(blo[pos[z]]) != 1) r.e1 = false;
    minI = std::min(minI, pos[z]);
    maxI = std::max(maxI, pos[z]);
  }
  r.e2 = r.e3 = true;
  for (int i = 0; i < k; i++) {
    if (cuenta(blo[i]) != 2) continue;
    int b = alta(blo[i]);
    if (b >= x) continue;  // no es liviana
    if (!enZona(i)) r.e2 = false;
    int cota = (i < pos[h1]) ? l1 : (i > pos[h2]) ? l2 : std::min(u, v);
    if (!(b < cota)) r.e3 = false;
  }
  int primero = 99, ultimo = -1;
  for (int z = y + 1; z <= n; z++) {
    primero = std::min(primero, pos[z]);
    ultimo = std::max(ultimo, pos[z]);
  }
  if (ultimo < 0) {
    r.hipA = r.hipD = true;
    r.rodeada = false;
  } else {
    r.hipA = minI < primero;
    r.hipD = maxI > ultimo;
    r.rodeada = primero < minI && ultimo > maxI;
  }
  return r;
}

// ---------------------------------------------------------------------
// Lema I
// ---------------------------------------------------------------------
// Cambios que el lema permite, forma directa: a y b sueltas, a antes
// que b; (1) b pesa más que toda letra anterior; (2) a es la más pesada
// anterior; (3) b = n o el bloque de n está después de b.
static void cambiosDirectos(const M16 *blo, int k, int n,
                            std::vector<std::pair<int, int>> &res) {
  int pos[MAXL];
  for (int i = 0; i < k; i++) {
    unsigned b = blo[i];
    while (b) {
      pos[baja(b)] = i;
      b &= b - 1;
    }
  }
  unsigned antes = 0;
  for (int i = 0; i < k; i++) {
    if (cuenta(blo[i]) == 1 && antes) {
      int b = baja(blo[i]);
      int a = alta(antes);
      bool c1 = a < b;                         // b sobre toda letra anterior
      bool c2s = cuenta(blo[pos[a]]) == 1;     // a, la más pesada, es suelta
      bool c3 = (b == n) || (pos[n] > i);
      if (c1 && c2s && c3) res.push_back({a, b});
    }
    antes |= blo[i];
  }
}

static void cambiarLetras(const M16 *blo, int k, int a, int b, M16 *sal) {
  for (int i = 0; i < k; i++) {
    if (blo[i] == (1u << a)) sal[i] = (M16)(1u << b);
    else if (blo[i] == (1u << b)) sal[i] = (M16)(1u << a);
    else sal[i] = blo[i];
  }
}

static void invertirBlo(const M16 *blo, int k, M16 *sal) {
  for (int i = 0; i < k; i++) sal[i] = blo[k - 1 - i];
}

// ---------------------------------------------------------------------
// Un paso del proceso de la Proposición K, primera forma.
// A: bloques anteriores a todo bloque con letra pesada. b: la letra más
// pesada de A. a: la letra más pesada anterior a b.
// Devuelve 0 si todo lo que dice la prueba vale. Si no, un código.
// ---------------------------------------------------------------------
static int pasoK(const M16 *blo, int k, int c, int x, int y, int &a, int &b) {
  int n = c - 2, hiI = std::min(y, n);
  int pos[MAXL];
  for (int i = 0; i < k; i++) {
    unsigned bb = blo[i];
    while (bb) {
      pos[baja(bb)] = i;
      bb &= bb - 1;
    }
  }
  int fin = k;
  for (int z = y + 1; z <= n; z++) fin = std::min(fin, pos[z]);
  unsigned letrasA = 0;
  for (int i = 0; i < fin; i++) letrasA |= blo[i];
  if (!letrasA) return 1;
  b = alta(letrasA);
  if (b < x || b > hiI) return 2;            // b fuera de I
  if (cuenta(blo[pos[b]]) != 1) return 3;    // b no es suelta
  unsigned antes = 0;
  for (int i = 0; i < pos[b]; i++) antes |= blo[i];
  if (!antes) return 4;                      // no hay letras antes de b
  a = alta(antes);
  if (a > b) return 5;                       // condición 1
  if (cuenta(blo[pos[a]]) != 1) return 6;    // a no es suelta
  if (!(b == n || pos[n] > pos[b])) return 7;  // condición 3
  return 0;
}

// ---------------------------------------------------------------------
// Hilos
// ---------------------------------------------------------------------
template <class F>
static void paralelo(int total, int hilos, int paso, F f) {
  std::atomic<int> sig(0);
  std::vector<std::thread> ts;
  for (int h = 0; h < hilos; h++)
    ts.emplace_back([&, h]() {
      for (;;) {
        int i = sig.fetch_add(paso);
        if (i >= total) break;
        f(h, i, std::min(total, i + paso));
      }
    });
  for (auto &t : ts) t.join();
}

static std::string txtDisp(const M16 *blo, int k) {
  std::string s;
  for (int i = 0; i < k; i++) {
    if (i) s += " ";
    unsigned b = blo[i];
    if (cuenta(b) == 2) {
      s += "[" + std::to_string(baja(b)) + " " + std::to_string(alta(b)) + "]";
    } else {
      s += std::to_string(baja(b));
    }
  }
  return s;
}

static std::string txtParejas(const std::vector<std::pair<int, int>> &ps) {
  std::string s;
  for (auto &p : ps)
    s += "{" + std::to_string(p.first) + "," + std::to_string(p.second) + "}";
  if (s.empty()) s = "sin parejas";
  return s;
}

typedef std::map<std::string, long long> Cuentas;
static void sumar(Cuentas &a, const Cuentas &b) {
  for (auto &kv : b) a[kv.first] += kv.second;
}

// =====================================================================
// Modo lemai
// =====================================================================
static int modoLemaI(int c, int hilos) {
  int n = c - 2;
  armarGale(c - 1);
  auto mus = palabras(c - 2);
  auto nus = palabras(c - 1);
  std::vector<Disp> Cs, Bs;
  std::vector<std::pair<int, int>> rC, rB;
  disposiciones(mus, Cs, rC);
  disposiciones(nus, Bs, rB);
  // cambios de cada B: directos e invertidos
  std::vector<int> ini(Bs.size() + 1, 0);
  std::vector<Disp> camb;
  std::vector<uint8_t> forma;  // 0 directa, 1 invertida
  std::vector<uint8_t> conBn;
  for (size_t i = 0; i < Bs.size(); i++) {
    const Disp &B = Bs[i];
    std::vector<std::pair<int, int>> v;
    cambiosDirectos(B.blo, B.k, n, v);
    for (auto &ab : v) {
      M16 sal[MAXL];
      cambiarLetras(B.blo, B.k, ab.first, ab.second, sal);
      camb.push_back(deBloques(sal, B.k, B.pal));
      forma.push_back(0);
      conBn.push_back(ab.second == n);
    }
    M16 inv[MAXL];
    invertirBlo(B.blo, B.k, inv);
    v.clear();
    cambiosDirectos(inv, B.k, n, v);
    for (auto &ab : v) {
      M16 sal[MAXL];
      cambiarLetras(B.blo, B.k, ab.first, ab.second, sal);
      camb.push_back(deBloques(sal, B.k, B.pal));
      forma.push_back(1);
      conBn.push_back(ab.second == n);
    }
    ini[i + 1] = (int)camb.size();
  }
  std::vector<Cuentas> loc(hilos);
  std::mutex mu;
  std::vector<std::string> ejemplos;
  paralelo((int)Cs.size(), hilos, 8, [&](int h, int a, int b) {
    long long trans = 0, cambios = 0, dir = 0, inv = 0, bn = 0, fallas = 0;
    for (int ic = a; ic < b; ic++) {
      const Disp &C = Cs[ic];
      for (size_t i = 0; i < Bs.size(); i++) {
        if (!transicion(C, Bs[i], n)) continue;
        trans++;
        for (int j = ini[i]; j < ini[i + 1]; j++) {
          cambios++;
          if (forma[j]) inv++; else dir++;
          if (conBn[j]) bn++;
          if (!transicion(C, camb[j], n)) {
            fallas++;
            std::lock_guard<std::mutex> lk(mu);
            if (ejemplos.size() < 5)
              ejemplos.push_back("C = " + txtDisp(C.blo, C.k) + ", B = " +
                                 txtDisp(Bs[i].blo, Bs[i].k) + ", B' = " +
                                 txtDisp(camb[j].blo, camb[j].k));
          }
        }
      }
    }
    loc[h]["transiciones"] += trans;
    loc[h]["cambios"] += cambios;
    loc[h]["cambios, forma directa"] += dir;
    loc[h]["cambios, forma invertida"] += inv;
    loc[h]["cambios con b = n"] += bn;
    loc[h]["fallas"] += fallas;
  });
  Cuentas tot;
  for (auto &l : loc) sumar(tot, l);
  printf("=== Lema I, c = %d ===\n", c);
  printf("   disposiciones C: %zu\n   disposiciones B: %zu\n", Cs.size(), Bs.size());
  for (auto &kv : tot) printf("   %s: %lld\n", kv.first.c_str(), kv.second);
  for (auto &e : ejemplos) printf("   FALLA %s\n", e.c_str());
  return tot["fallas"] ? 1 : 0;
}

// =====================================================================
// Modo leme: Lema E por fuerza bruta
// =====================================================================
static int modoLemaE(int c, int hilos) {
  int g = c - 1;
  armarGale(c);
  auto nus = palabras(c - 1);
  std::vector<Disp> Bs;
  std::vector<std::pair<int, int>> rB;
  disposiciones(nus, Bs, rB);
  auto Ks = cimas(c);
  std::vector<Cuentas> loc(hilos);
  std::mutex mu;
  std::map<std::string, std::string> ejemplos;
  // campos: 0 pares, 1 con (E0), 2 con la estructura, 3 estructura y viva,
  // 4 muertas, 5 muertas sin (E0), 6 muertas con (E0) y sin la estructura,
  // 7 muertas rodeadas
  static const char *campo[8] = {"pares", "con (E0)", "con la estructura",
                                 "con la estructura y vivas", "muertas",
                                 "muertas sin (E0) (ERROR)",
                                 "muertas con (E0) y sin la estructura",
                                 "muertas rodeadas"};
  static const char *clase[4] = {"G sin (H): ", "G con (H): ", "L sin (H): ", "L con (H): "};
  paralelo((int)Bs.size(), hilos, 64, [&](int h, int a, int b) {
    long long n_[4][8];
    long long nosep = 0, nosepMuertas = 0;
    std::memset(n_, 0, sizeof n_);
    for (int i = a; i < b; i++) {
      const Disp &B = Bs[i];
      const Palabra &nu = nus[B.pal];
      for (auto &K : Ks) {
        bool v = viva(B, K.blo, g);
        if (!K.sep) {
          nosep++;
          if (!v) nosepMuertas++;
          continue;
        }
        bool H = valeH(c, nu, K.x, K.y);
        int cl = (K.y == g ? 0 : 2) + (H ? 1 : 0);
        Est e = estructura(B.blo, B.k, c, K.u, K.v, K.x, K.y);
        n_[cl][0]++;
        if (e.e0) n_[cl][1]++;
        if (e.todo()) n_[cl][2]++;
        if (e.todo() && v) n_[cl][3]++;
        if (!v) {
          n_[cl][4]++;
          if (!e.e0) n_[cl][5]++;
          else if (!e.todo()) {
            n_[cl][6]++;
            std::lock_guard<std::mutex> lk(mu);
            std::string k = clase[cl];
            if (!ejemplos.count(k))
              ejemplos[k] = "B = " + txtDisp(B.blo, B.k) + ", cima {" +
                            std::to_string(K.u) + "," + std::to_string(K.v) + "}{" +
                            std::to_string(K.x) + "," + std::to_string(K.y) + "}";
          }
          if (e.rodeada) n_[cl][7]++;
        }
      }
    }
    std::lock_guard<std::mutex> lk(mu);
    Cuentas &L = loc[h];
    L["no separadas: pares"] += nosep;
    if (nosepMuertas) L["no separadas: muertas (ERROR)"] += nosepMuertas;
    for (int cl = 0; cl < 4; cl++)
      for (int q = 0; q < 8; q++)
        if (n_[cl][q]) {
          std::string k = std::string(clase[cl]) + campo[q];
          if (q == 6 && (cl & 1)) k += " (ERROR)";
          L[k] += n_[cl][q];
        }
  });
  Cuentas tot;
  for (auto &l : loc) sumar(tot, l);
  printf("=== Lema E por fuerza bruta, c = %d ===\n", c);
  printf("   disposiciones B: %zu; cimas: %zu\n", Bs.size(), Ks.size());
  int err = 0;
  for (auto &kv : tot) {
    printf("   %s: %lld\n", kv.first.c_str(), kv.second);
    if (kv.first.find("ERROR") != std::string::npos) err = 1;
  }
  for (auto &kv : ejemplos)
    printf("   ejemplo de muerta sin la estructura, %s%s\n", kv.first.c_str(),
           kv.second.c_str());
  return err;
}

// =====================================================================
// Modo dos: fallas de dos pasos por búsqueda directa y proceso K
// =====================================================================
static int modoDos(int c, int hilos, bool conK, const char *arch) {
  int n = c - 2, g = c - 1;
  armarGale(c);
  auto mus = palabras(c - 2);
  auto nus = palabras(c - 1);
  std::vector<Disp> Cs, Bs;
  std::vector<std::pair<int, int>> rC, rB;
  disposiciones(mus, Cs, rC);
  disposiciones(nus, Bs, rB);
  auto Ks = cimas(c);
  int nB = (int)Bs.size(), nC = (int)Cs.size(), nK = (int)Ks.size();
  int wB = (nB + 63) / 64, wC = (nC + 63) / 64;
  // vivas[t]: bits de las B vivas con la cima t
  std::vector<std::vector<uint64_t>> vivas(nK, std::vector<uint64_t>(wB, 0));
  paralelo(nB, hilos, 64 * 16, [&](int, int a, int b) {
    for (int i = a; i < b; i++)
      for (int t = 0; t < nK; t++)
        if (viva(Bs[i], Ks[t].blo, g)) vivas[t][i >> 6] |= 1ull << (i & 63);
  });
  // (H) por palabra de W_{c-1} y cima
  std::vector<std::vector<uint8_t>> H(nus.size(), std::vector<uint8_t>(nK));
  for (size_t j = 0; j < nus.size(); j++)
    for (int t = 0; t < nK; t++) H[j][t] = valeH(c, nus[j], Ks[t].x, Ks[t].y);
  // filas: continuaciones de cada C. Solo se guardan con K.
  std::vector<uint64_t> filas;
  if (conK) filas.assign((size_t)nC * wB, 0);
  std::vector<Cuentas> loc(hilos);
  std::mutex mu;
  std::vector<std::string> lineas;      // fallas, una por línea
  std::map<std::string, std::string> ejemplos;
  paralelo(nC, hilos, 4, [&](int h, int a, int b) {
    Cuentas &L = loc[h];
    std::vector<uint64_t> fila(wB);
    long long sinCont = 0, conCont = 0, casos[4] = {0, 0, 0, 0}, gSinH = 0;
    for (int ic = a; ic < b; ic++) {
      const Disp &C = Cs[ic];
      std::fill(fila.begin(), fila.end(), 0);
      long long trans = 0;
      for (int i = 0; i < nB; i++)
        if (transicion(C, Bs[i], n)) {
          fila[i >> 6] |= 1ull << (i & 63);
          trans++;
        }
      L["transiciones C -> B"] += trans;
      if (conK) std::memcpy(&filas[(size_t)ic * wB], fila.data(), wB * 8);
      for (size_t j = 0; j < nus.size(); j++) {
        int lo = rB[j].first, hi = rB[j].second;
        // máscara del rango [lo, hi)
        int w0 = lo >> 6, w1 = (hi - 1) >> 6;
        auto masc = [&](int w) {
          uint64_t m = ~0ull;
          if (w == w0) m &= ~0ull << (lo & 63);
          if (w == w1 && ((hi & 63) != 0)) m &= ~(~0ull << (hi & 63));
          return m;
        };
        bool hay = false;
        for (int w = w0; w <= w1 && !hay; w++)
          if (fila[w] & masc(w)) hay = true;
        if (!hay) {
          sinCont++;
          continue;
        }
        conCont++;
        for (int t = 0; t < nK; t++) {
          const Cima &K = Ks[t];
          bool altaY = K.y >= c - 3;
          casos[(H[j][t] ? 2 : 0) + (altaY ? 1 : 0)]++;
          if (K.sep && K.y == g && !H[j][t]) gSinH++;
          bool alguna = false;
          const uint64_t *vv = vivas[t].data();
          for (int w = w0; w <= w1 && !alguna; w++)
            if (fila[w] & vv[w] & masc(w)) alguna = true;
          if (alguna) continue;
          std::string k = std::string(H[j][t] ? "con (H)" : "sin (H)") +
                          (altaY ? ", y >= c-3" : ", y <= c-4");
          L["fallas de dos pasos " + k]++;
          if (!K.sep) L["fallas con parejas no separadas (ERROR)"]++;
          bool sis = deSistema(c, mus[C.pal], nus[j], K);
          std::string cl = std::string("fallas de dos pasos, ") + (H[j][t] ? "con (H)" : "sin (H)") +
                           ", y=" + std::to_string(K.y) + ", W_{c-2} con " +
                           std::to_string(mus[C.pal].parejas.size()) + " parejas, W_{c-1} con " +
                           std::to_string(nus[j].parejas.size()) + " parejas, " +
                           (sis ? "de un sistema de ternas" : "no viene de un sistema");
          L[cl]++;
          // línea con el formato de dos_pasos_fallas.txt
          char buf[256];
          std::string s = "c=" + std::to_string(c) + " m1:";
          for (auto &p : mus[C.pal].parejas) { snprintf(buf, sizeof buf, " %d%d", p.first, p.second); s += buf; }
          s += " | m2:";
          for (auto &p : nus[j].parejas) { snprintf(buf, sizeof buf, " %d%d", p.first, p.second); s += buf; }
          s += " | m3:";
          snprintf(buf, sizeof buf, " %d%d %d%d", K.p.first, K.p.second, K.q.first, K.q.second);
          s += buf;
          s += " | C (prefijos):";
          unsigned P = 0;
          for (int i = 0; i < C.k; i++) { P |= C.blo[i]; snprintf(buf, sizeof buf, " %x", P); s += buf; }
          s += std::string(" | ") + (sis ? "sistema" : "abstracta") + (H[j][t] ? " H" : " sinH");
          std::lock_guard<std::mutex> lk(mu);
          lineas.push_back(s);
          if (!ejemplos.count(cl))
            ejemplos[cl] = "C = " + txtDisp(C.blo, C.k) + "; W_{c-2}: " + txtParejas(mus[C.pal].parejas) +
                           "; W_{c-1}: " + txtParejas(nus[j].parejas) + "; W_c: {" +
                           std::to_string(K.p.first) + "," + std::to_string(K.p.second) + "}{" +
                           std::to_string(K.q.first) + "," + std::to_string(K.q.second) + "}";
        }
      }
    }
    L["pares (C, W_{c-1}) sin continuación"] += sinCont;
    L["pares (C, W_{c-1}) con continuación"] += conCont;
    L["casos sin (H), y <= c-4"] += casos[0];
    L["casos sin (H), y >= c-3"] += casos[1];
    L["casos con (H), y <= c-4"] += casos[2];
    L["casos con (H), y >= c-3"] += casos[3];
    L["casos del caso G sin (H)"] += gSinH;
  });
  Cuentas tot;
  for (auto &l : loc) sumar(tot, l);
  printf("=== Dos pasos por búsqueda directa, c = %d ===\n", c);
  printf("   disposiciones C: %d; disposiciones B: %d; cimas: %d\n", nC, nB, nK);
  int err = 0;
  for (auto &kv : tot) {
    printf("   %s: %lld\n", kv.first.c_str(), kv.second);
    if (kv.first.find("ERROR") != std::string::npos) err = 1;
  }
  if (tot.count("fallas de dos pasos con (H), y >= c-3")) {
    printf("   ERROR: el Teorema A falla por búsqueda directa\n");
    err = 1;
  }
  for (auto &kv : ejemplos) printf("   ejemplo, %s: %s\n", kv.first.c_str(), kv.second.c_str());
  if (arch) {
    std::sort(lineas.begin(), lineas.end());
    FILE *f = fopen(arch, "w");
    for (auto &s : lineas) fprintf(f, "%s\n", s.c_str());
    fclose(f);
    printf("   fallas escritas: %zu líneas\n", lineas.size());
  }
  if (!conK) return err;

  // ------------------------------------------------------------------
  // Proceso de la Proposición K
  // ------------------------------------------------------------------
  // columnas: pred[B] = bits de las C con C -> B
  std::vector<uint64_t> col((size_t)nB * wC, 0);
  for (int ic = 0; ic < nC; ic++)
    for (int w = 0; w < wB; w++) {
      uint64_t m = filas[(size_t)ic * wB + w];
      while (m) {
        int i = w * 64 + __builtin_ctzll(m);
        m &= m - 1;
        col[(size_t)i * wC + (ic >> 6)] |= 1ull << (ic & 63);
      }
    }
  std::unordered_map<uint64_t, int> indice;
  indice.reserve(nB * 2);
  for (int i = 0; i < nB; i++) indice[clave(Bs[i].blo, Bs[i].k)] = i;
  std::vector<Cuentas> locK(hilos);
  std::vector<std::string> errores;
  std::string ejLargo;
  int largoMax = 0;
  paralelo(nB, hilos, 32, [&](int h, int a, int b) {
    Cuentas &L = locK[h];
    for (int i = a; i < b; i++) {
      const Disp &B = Bs[i];
      long long np = 0;
      for (int w = 0; w < wC; w++) np += __builtin_popcountll(col[(size_t)i * wC + w]);
      for (int t = 0; t < nK; t++) {
        const Cima &K = Ks[t];
        if (!K.sep) continue;
        if ((vivas[t][i >> 6] >> (i & 63)) & 1) continue;
        if (!H[B.pal][t]) continue;
        L["K: pares (B muerta, cima) con (H)"]++;
        if (np == 0) {
          L["K: pares (B muerta, cima) sin ninguna C"]++;
          continue;
        }
        L["K: ternas (C, B muerta, cima)"] += np;
        Est e = estructura(B.blo, B.k, c, K.u, K.v, K.x, K.y);
        auto error = [&](const std::string &s) {
          std::lock_guard<std::mutex> lk(mu);
          L["K: ERRORES"]++;
          if (errores.size() < 20)
            errores.push_back(s + ": B = " + txtDisp(B.blo, B.k) + ", cima {" +
                              std::to_string(K.u) + "," + std::to_string(K.v) + "}{" +
                              std::to_string(K.x) + "," + std::to_string(K.y) + "}");
        };
        if (!e.todo()) {
          L["K: ternas sin la estructura"] += np;
          error("muerta sin la estructura");
          continue;
        }
        if (e.rodeada) {
          L["K: ternas con B rodeada"] += np;
          L["K: ternas con B rodeada, y=" + std::to_string(K.y)] += np;
        }
        int formas = (e.hipA ? 1 : 0) + (e.hipD ? 1 : 0);
        if ((formas > 0) == e.rodeada) error("rodeada y la hipótesis no son complementarias");
        if (formas == 0) {
          L["K: ternas sin la hipótesis"] += np;
          if (K.y >= c - 3) error("y >= c-3 sin la hipótesis");
          continue;
        }
        L["K: ternas con " + std::to_string(formas) + " formas de la hipótesis"] += np;
        for (int f = 0; f < 2; f++) {
          if (f == 0 && !e.hipA) continue;
          if (f == 1 && !e.hipD) continue;
          // cadena de cambios hasta una viva
          M16 act[MAXL];
          for (int q = 0; q < B.k; q++) act[q] = B.blo[q];
          std::vector<int> cad;
          bool mal = false;
          for (;;) {
            M16 mir[MAXL], sal[MAXL];
            int aa = -1, bb = -1;
            if (f == 0) for (int q = 0; q < B.k; q++) mir[q] = act[q];
            else invertirBlo(act, B.k, mir);
            int cod = pasoK(mir, B.k, c, K.x, K.y, aa, bb);
            if (cod) { error("proceso, código " + std::to_string(cod)); mal = true; break; }
            std::vector<std::pair<int, int>> perm;
            cambiosDirectos(mir, B.k, n, perm);
            if (std::find(perm.begin(), perm.end(), std::make_pair(aa, bb)) == perm.end()) {
              error("el paso no es un cambio del Lema I"); mal = true; break;
            }
            cambiarLetras(act, B.k, aa, bb, sal);
            auto it = indice.find(clave(sal, B.k));
            if (it == indice.end()) { error("disposición sin índice"); mal = true; break; }
            int j = it->second;
            cad.push_back(j);
            if ((vivas[t][j >> 6] >> (j & 63)) & 1) break;
            Est e2 = estructura(sal, B.k, c, K.u, K.v, K.x, K.y);
            if (!e2.todo()) { error("muerta sin la estructura en el proceso"); mal = true; break; }
            if (!(f == 0 ? e2.hipA : e2.hipD)) { error("la hipótesis se pierde"); mal = true; break; }
            for (int q = 0; q < B.k; q++) act[q] = sal[q];
            if ((int)cad.size() > 2 * B.k) { error("el proceso no termina"); mal = true; break; }
          }
          if (mal) continue;
          L["K: procesos"] += np;
          L["K: procesos de " + std::to_string(cad.size()) + " cambios"] += np;
          // toda C con C -> B debe cumplir C -> B' en cada paso
          for (int j : cad)
            for (int w = 0; w < wC; w++)
              if (col[(size_t)i * wC + w] & ~col[(size_t)j * wC + w]) {
                error("el cambio no da una continuación");
                break;
              }
          if ((int)cad.size() > largoMax) {
            std::lock_guard<std::mutex> lk(mu);
            if ((int)cad.size() > largoMax) {
              largoMax = (int)cad.size();
              ejLargo = "B = " + txtDisp(B.blo, B.k) + ", cima {" + std::to_string(K.u) + "," +
                        std::to_string(K.v) + "}{" + std::to_string(K.x) + "," + std::to_string(K.y) +
                        "}, forma " + (f == 0 ? "antes" : "después") + ":";
              for (int j : cad) ejLargo += " ; " + txtDisp(Bs[j].blo, Bs[j].k);
            }
          }
        }
      }
    }
  });
  Cuentas totK;
  for (auto &l : locK) sumar(totK, l);
  for (auto &kv : totK) printf("   %s: %lld\n", kv.first.c_str(), kv.second);
  printf("   K: proceso más largo: %d cambios\n", largoMax);
  if (!ejLargo.empty()) printf("   K: ejemplo: %s\n", ejLargo.c_str());
  for (auto &s : errores) printf("   ERROR %s\n", s.c_str());
  if (totK.count("K: ERRORES")) err = 1;
  return err;
}

// =====================================================================
// Modo intentos: «la letra nueva en una punta» y «sacar a n de la zona»
// =====================================================================
static int modoIntentos(int c, int hilos) {
  int n = c - 2;
  armarGale(c - 1);
  auto mus = palabras(c - 2);
  auto nus = palabras(c - 1);
  std::vector<Disp> Cs, Bs;
  std::vector<std::pair<int, int>> rC, rB;
  disposiciones(mus, Cs, rC);
  disposiciones(nus, Bs, rB);
  int nB = (int)Bs.size(), nC = (int)Cs.size();
  // pares u < v < n
  int idPar[MAXL][MAXL];
  int nPar = 0;
  std::vector<std::pair<int, int>> pares;
  for (int u = 0; u < n; u++)
    for (int v = u + 1; v < n; v++) {
      idPar[u][v] = nPar++;
      pares.push_back({u, v});
    }
  std::vector<uint8_t> enPunta(nB, 0);
  std::vector<uint64_t> fuera(nB, 0);  // pares (u,v) con n fuera de la zona
  for (int i = 0; i < nB; i++) {
    const Disp &B = Bs[i];
    const Palabra &nu = nus[B.pal];
    if ((nu.enPareja >> n) & 1) continue;
    int pos[MAXL];
    for (int q = 0; q < B.k; q++) {
      unsigned b = B.blo[q];
      while (b) { pos[baja(b)] = q; b &= b - 1; }
    }
    enPunta[i] = (pos[n] == 0 || pos[n] == B.k - 1);
    for (int u = 0; u < n; u++)
      for (int v = u + 1; v < n; v++) {
        if (((nu.enPareja >> u) & 1) || ((nu.enPareja >> v) & 1)) continue;
        int lo = std::min(pos[u], pos[v]), hi = std::max(pos[u], pos[v]);
        if (!(lo < pos[n] && pos[n] < hi)) fuera[i] |= 1ull << idPar[u][v];
      }
  }
  std::vector<Cuentas> loc(hilos);
  std::mutex mu;
  std::map<std::string, std::string> ejemplos;
  paralelo(nC, hilos, 4, [&](int h, int a, int b) {
    Cuentas &L = loc[h];
    long long pCasos = 0, zCasos = 0;
    for (int ic = a; ic < b; ic++) {
      const Disp &C = Cs[ic];
      for (size_t j = 0; j < nus.size(); j++) {
        const Palabra &nu = nus[j];
        if ((nu.enPareja >> n) & 1) continue;
        bool hay = false, punta = false;
        uint64_t acum = 0;
        for (int i = rB[j].first; i < rB[j].second; i++) {
          if (!transicion(C, Bs[i], n)) continue;
          hay = true;
          if (enPunta[i]) punta = true;
          acum |= fuera[i];
        }
        if (!hay) continue;
        pCasos++;
        if (!punta) {
          L["punta: fallas"]++;
          L["punta: fallas con " + std::to_string(nu.parejas.size()) + " parejas en W_{c-1}"]++;
          std::lock_guard<std::mutex> lk(mu);
          std::string k = "punta, con " + std::to_string(nu.parejas.size()) + " parejas";
          if (!ejemplos.count(k))
            ejemplos[k] = "C = " + txtDisp(C.blo, C.k) + "; W_{c-2}: " + txtParejas(mus[C.pal].parejas) +
                          "; W_{c-1}: " + txtParejas(nu.parejas);
        }
        for (int q = 0; q < nPar; q++) {
          int u = pares[q].first, v = pares[q].second;
          if (((nu.enPareja >> u) & 1) || ((nu.enPareja >> v) & 1)) continue;
          zCasos++;
          if (!((acum >> q) & 1)) {
            L["zona: fallas"]++;
            L["zona: fallas con " + std::to_string(nu.parejas.size()) + " parejas en W_{c-1}"]++;
            std::lock_guard<std::mutex> lk(mu);
            std::string k = "zona, con " + std::to_string(nu.parejas.size()) + " parejas";
            if (!ejemplos.count(k))
              ejemplos[k] = "C = " + txtDisp(C.blo, C.k) + "; W_{c-2}: " + txtParejas(mus[C.pal].parejas) +
                            "; W_{c-1}: " + txtParejas(nu.parejas) + "; u = " + std::to_string(u) +
                            ", v = " + std::to_string(v);
          }
        }
      }
    }
    L["punta: casos"] += pCasos;
    L["zona: casos"] += zCasos;
  });
  Cuentas tot;
  for (auto &l : loc) sumar(tot, l);
  printf("=== Intentos descartados, c = %d ===\n", c);
  for (const char *k : {"punta: casos", "punta: fallas", "zona: casos", "zona: fallas"})
    printf("   %s: %lld\n", k, tot.count(k) ? tot[k] : 0LL);
  for (auto &kv : tot)
    if (kv.first.find("parejas") != std::string::npos)
      printf("   %s: %lld\n", kv.first.c_str(), kv.second);
  for (auto &kv : ejemplos) printf("   ejemplo de falla, %s: %s\n", kv.first.c_str(), kv.second.c_str());
  return 0;
}

// =====================================================================
// Modo proceso: la Proposición K por pares (B muerta, cima), sin C.
// La prueba no mira C: cada paso es un cambio del Lema I. El modo lemai
// comprueba aparte que todo cambio del Lema I conserva C -> B.
// Además, para cada B muerta y rodeada: aplica todas las cadenas de
// cambios del Lema I y cuenta las que llegan a una disposición viva.
// =====================================================================
static int modoProceso(int c, int hilos) {
  int n = c - 2, g = c - 1;
  armarGale(c);
  auto nus = palabras(c - 1);
  std::vector<Disp> Bs;
  std::vector<std::pair<int, int>> rB;
  disposiciones(nus, Bs, rB);
  auto Ks = cimas(c);
  int nB = (int)Bs.size(), nK = (int)Ks.size();
  int wB = (nB + 63) / 64;
  std::vector<std::vector<uint64_t>> vivas(nK, std::vector<uint64_t>(wB, 0));
  paralelo(nB, hilos, 64 * 16, [&](int, int a, int b) {
    for (int i = a; i < b; i++)
      for (int t = 0; t < nK; t++)
        if (viva(Bs[i], Ks[t].blo, g)) vivas[t][i >> 6] |= 1ull << (i & 63);
  });
  std::unordered_map<uint64_t, int> indice;
  indice.reserve(nB * 2);
  for (int i = 0; i < nB; i++) indice[clave(Bs[i].blo, Bs[i].k)] = i;
  std::vector<Cuentas> loc(hilos);
  std::mutex mu;
  std::vector<std::string> errores;
  std::map<std::string, std::string> ejemplos;
  std::string ejLargo;
  int largoMax = 0;
  paralelo(nB, hilos, 32, [&](int h, int a, int b) {
    Cuentas &L = loc[h];
    for (int i = a; i < b; i++) {
      const Disp &B = Bs[i];
      const Palabra &nu = nus[B.pal];
      for (int t = 0; t < nK; t++) {
        const Cima &K = Ks[t];
        if (!K.sep) continue;
        if ((vivas[t][i >> 6] >> (i & 63)) & 1) continue;
        if (!valeH(c, nu, K.x, K.y)) continue;
        L["P: pares (B muerta, cima) con (H)"]++;
        Est e = estructura(B.blo, B.k, c, K.u, K.v, K.x, K.y);
        auto error = [&](const std::string &s) {
          std::lock_guard<std::mutex> lk(mu);
          L["P: ERRORES"]++;
          if (errores.size() < 20)
            errores.push_back(s + ": B = " + txtDisp(B.blo, B.k) + ", cima {" +
                              std::to_string(K.u) + "," + std::to_string(K.v) + "}{" +
                              std::to_string(K.x) + "," + std::to_string(K.y) + "}");
        };
        if (!e.todo()) {
          error("muerta sin la estructura");
          continue;
        }
        int formas = (e.hipA ? 1 : 0) + (e.hipD ? 1 : 0);
        if ((formas > 0) == e.rodeada) error("rodeada y la hipótesis no son complementarias");
        if (e.rodeada) {
          L["P: pares con B rodeada"]++;
          L["P: pares con B rodeada, y = c-" + std::to_string(c - K.y)]++;
          if (K.y >= c - 3) error("y >= c-3 con B rodeada");
          // todas las cadenas de cambios del Lema I desde B
          std::vector<int> vistos(1, i), cola(1, i);
          bool llega = false, pierde = false;
          int ejViva = -1;
          while (!cola.empty()) {
            int j = cola.back();
            cola.pop_back();
            const Disp &X = Bs[j];
            for (int f = 0; f < 2; f++) {
              M16 mir[MAXL], sal[MAXL];
              if (f == 0) for (int q = 0; q < X.k; q++) mir[q] = X.blo[q];
              else invertirBlo(X.blo, X.k, mir);
              std::vector<std::pair<int, int>> perm;
              cambiosDirectos(mir, X.k, n, perm);
              for (auto &ab : perm) {
                cambiarLetras(X.blo, X.k, ab.first, ab.second, sal);
                int jj = indice.at(clave(sal, X.k));
                if (std::find(vistos.begin(), vistos.end(), jj) != vistos.end()) continue;
                vistos.push_back(jj);
                cola.push_back(jj);
                Est e2 = estructura(sal, X.k, c, K.u, K.v, K.x, K.y);
                if (!e2.rodeada) pierde = true;
                if ((vivas[t][jj >> 6] >> (jj & 63)) & 1) {
                  llega = true;
                  if (ejViva < 0) ejViva = jj;
                }
              }
            }
          }
          if (pierde) error("un cambio del Lema I rompe «rodeada»");
          if (vistos.size() > 1) L["P: pares con B rodeada y algún cambio del Lema I"]++;
          if (llega) {
            L["P: pares con B rodeada que llegan a una viva con cambios del Lema I"]++;
            std::lock_guard<std::mutex> lk(mu);
            std::string k = "B rodeada que llega a una viva";
            if (!ejemplos.count(k))
              ejemplos[k] = "B = " + txtDisp(B.blo, B.k) + ", cima {" + std::to_string(K.u) + "," +
                            std::to_string(K.v) + "}{" + std::to_string(K.x) + "," +
                            std::to_string(K.y) + "}, viva: " + txtDisp(Bs[ejViva].blo, Bs[ejViva].k);
          }
        }
        if (formas == 0) {
          L["P: pares sin la hipótesis"]++;
          continue;
        }
        L["P: pares con " + std::to_string(formas) + " formas de la hipótesis"]++;
        for (int f = 0; f < 2; f++) {
          if (f == 0 && !e.hipA) continue;
          if (f == 1 && !e.hipD) continue;
          M16 act[MAXL];
          for (int q = 0; q < B.k; q++) act[q] = B.blo[q];
          std::vector<int> cad;
          bool mal = false;
          for (;;) {
            M16 mir[MAXL], sal[MAXL];
            int aa = -1, bb = -1;
            if (f == 0) for (int q = 0; q < B.k; q++) mir[q] = act[q];
            else invertirBlo(act, B.k, mir);
            int cod = pasoK(mir, B.k, c, K.x, K.y, aa, bb);
            if (cod) { error("proceso, código " + std::to_string(cod)); mal = true; break; }
            std::vector<std::pair<int, int>> perm;
            cambiosDirectos(mir, B.k, n, perm);
            if (std::find(perm.begin(), perm.end(), std::make_pair(aa, bb)) == perm.end()) {
              error("el paso no es un cambio del Lema I"); mal = true; break;
            }
            cambiarLetras(act, B.k, aa, bb, sal);
            int j = indice.at(clave(sal, B.k));
            cad.push_back(j);
            if ((vivas[t][j >> 6] >> (j & 63)) & 1) break;
            Est e2 = estructura(sal, B.k, c, K.u, K.v, K.x, K.y);
            if (!e2.todo()) { error("muerta sin la estructura en el proceso"); mal = true; break; }
            if (!(f == 0 ? e2.hipA : e2.hipD)) { error("la hipótesis se pierde"); mal = true; break; }
            for (int q = 0; q < B.k; q++) act[q] = sal[q];
            if ((int)cad.size() > 2 * B.k) { error("el proceso no termina"); mal = true; break; }
          }
          if (mal) continue;
          L["P: procesos"]++;
          L["P: procesos de " + std::to_string(cad.size()) + " cambios"]++;
          std::lock_guard<std::mutex> lk(mu);
          if ((int)cad.size() > largoMax) {
            largoMax = (int)cad.size();
            ejLargo = "B = " + txtDisp(B.blo, B.k) + ", cima {" + std::to_string(K.u) + "," +
                      std::to_string(K.v) + "}{" + std::to_string(K.x) + "," + std::to_string(K.y) +
                      "}, forma " + (f == 0 ? "antes" : "después") + ":";
            for (int j : cad) ejLargo += " ; " + txtDisp(Bs[j].blo, Bs[j].k);
          }
        }
      }
    }
  });
  Cuentas tot;
  for (auto &l : loc) sumar(tot, l);
  printf("=== Proposición K por pares (B muerta, cima), c = %d ===\n", c);
  printf("   disposiciones B: %d; cimas: %d\n", nB, nK);
  for (auto &kv : tot) printf("   %s: %lld\n", kv.first.c_str(), kv.second);
  printf("   P: proceso más largo: %d cambios\n", largoMax);
  if (!ejLargo.empty()) printf("   P: ejemplo: %s\n", ejLargo.c_str());
  for (auto &kv : ejemplos) printf("   P: ejemplo, %s: %s\n", kv.first.c_str(), kv.second.c_str());
  for (auto &s : errores) printf("   ERROR %s\n", s.c_str());
  return tot.count("P: ERRORES") ? 1 : 0;
}

int main(int argc, char **argv) {
  if (argc < 4) {
    fprintf(stderr, "uso: motor <lemai|dos|leme|intentos|proceso> <c> <hilos> [K] [archivo]\n");
    return 2;
  }
  std::string modo = argv[1];
  int c = atoi(argv[2]);
  int hilos = atoi(argv[3]);
  if (c < 4 || c > MAXL || hilos < 1 || hilos > 4) {
    fprintf(stderr, "c entre 4 y %d; hilos entre 1 y 4\n", MAXL);
    return 2;
  }
  int r = 2;
  if (modo == "lemai") r = modoLemaI(c, hilos);
  else if (modo == "leme") r = modoLemaE(c, hilos);
  else if (modo == "dos") r = modoDos(c, hilos, argc > 4 && atoi(argv[4]) == 1, argc > 5 ? argv[5] : nullptr);
  else if (modo == "intentos") r = modoIntentos(c, hilos);
  else if (modo == "proceso") r = modoProceso(c, hilos);
  fflush(stdout);
  return r;
}
