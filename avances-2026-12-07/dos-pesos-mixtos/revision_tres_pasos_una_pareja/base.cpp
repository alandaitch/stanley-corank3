// base.cpp
// Revisión de TRES_PASOS_UNA_PAREJA.md. Programa propio del revisor.
//
// Recorre casos (c, p, q, W_{c-1}, W_c) y sus listas ordenadas L_S.
// Para cada lista busca una cadena L_S -> B -> E.
// Revisa cada cadena hallada con la definición literal.
// Confirma cada «sin cadena» con un segundo recorrido.
//
// Compilar: c++ -O2 -std=c++17 -o base base.cpp
// Uso: ./base c [clave=valor ...]
//   modo=irr|todo    casos irreducibles (por defecto) o todos los casos
//   k1=2 k2=2        máximo de parejas en W_{c-1} y en W_c
//   e1=0 e2=0        1: exactamente k1 (k2) parejas
//   excl=0|1|2       0: {p,q} no es pareja de W_c (punto 3 del teorema)
//                    1: solo los casos excluidos; 2: todos
//   compat=0|1|2     1: solo palabras compatibles (dos ternas comparten a lo
//                    sumo un punto); 2: solo las otras
//   orden=crec|todos S creciente, o S en todos los órdenes (límite b)
//   ext=0|1          1: cuenta también c-3 como letra genérica
//   volcar=0|1       escribe una línea por lista en la salida estándar:
//                    S c p q L;W1;W2;B;E   (con cadena)
//                    N c p q L;W1;W2       (sin cadena)
//   lento=0|1        compara cada respuesta con el buscador lento literal
//   confmax=9        confirma cada «sin cadena» con el buscador lento si
//                    c <= confmax
//   rev=lit|bits     revisión de cada cadena: con vectores (por defecto) o
//                    con máscaras y todos los umbrales
//   guiar=1|0        prueba los bloques en el orden de L (solo velocidad)
//   mod=1 res=0      reparte las palabras W_{c-1}
//   ejemplos=5       cuántas listas sin cadena muestra
// El resumen va a la salida de errores si volcar=1.

#include <chrono>
#include <map>

#include "nucleo.hpp"

// Revisión con máscaras: todos los umbrales, todos los pares de prefijos.
static bool gale_bits(Masc X, Masc Y, int maxletra) {
  for (int t = 0; t <= maxletra + 1; ++t)
    if (cuenta(X >> t) > cuenta(Y >> t)) return false;
  return true;
}
static bool transicion_bits(const std::vector<Masc>& D,
                            const std::vector<Masc>& E, int g) {
  std::vector<Masc> PD(1, 0), PE(1, 0);
  for (size_t i = 0; i < D.size(); ++i) PD.push_back(PD.back() | D[i]);
  for (size_t i = 0; i < E.size(); ++i) PE.push_back(PE.back() | E[i]);
  Masc gb = Masc(1) << g;
  for (size_t i = 0; i < PD.size(); ++i) {
    bool ok = false;
    for (size_t j = 0; j < PE.size() && !ok; ++j) {
      int a = cuenta(PD[i]), b = cuenta(PE[j]);
      if (b == a && gale_bits(PD[i], PE[j], g)) ok = true;
      if (b == a + 1 && gale_bits(PE[j], PD[i] | gb, g)) ok = true;
    }
    if (!ok) return false;
  }
  return true;
}
static bool es_orden_de(const std::vector<Masc>& O, const Palabra& W) {
  std::vector<Masc> a = O, b = W.bl;
  std::sort(a.begin(), a.end());
  std::sort(b.begin(), b.end());
  return a == b;
}

// Ternas de una palabra: cada pareja con el punto nuevo.
static std::vector<Masc> ternas(const Parejas& p, int punto) {
  std::vector<Masc> r;
  for (size_t i = 0; i < p.size(); ++i)
    r.push_back((Masc(1) << p[i].first) | (Masc(1) << p[i].second) |
                (Masc(1) << punto));
  return r;
}
// Dos ternas comparten a lo sumo un punto.
static bool compatibles(const std::vector<Masc>& a, const std::vector<Masc>& b) {
  for (size_t i = 0; i < a.size(); ++i)
    for (size_t j = 0; j < b.size(); ++j)
      if (cuenta(a[i] & b[j]) >= 2) return false;
  return true;
}

struct Opc {
  int c;
  bool irr;
  int k1, k2, e1, e2, excl, compat;
  bool todos_ordenes, ext, volcar, lento, rev_bits, guiar;
  int confmax, mod, res, ejemplos;
};

static std::string valor(int argc, char** argv, const char* clave,
                         const char* def) {
  std::string k = std::string(clave) + "=";
  for (int i = 2; i < argc; ++i) {
    std::string a = argv[i];
    if (a.compare(0, k.size(), k) == 0) return a.substr(k.size());
  }
  return def;
}

int main(int argc, char** argv) {
  if (argc < 2) {
    fprintf(stderr, "uso: ./base c [clave=valor ...]\n");
    return 2;
  }
  Opc o;
  o.c = atoi(argv[1]);
  o.irr = valor(argc, argv, "modo", "irr") == "irr";
  o.k1 = atoi(valor(argc, argv, "k1", "2").c_str());
  o.k2 = atoi(valor(argc, argv, "k2", "2").c_str());
  o.e1 = atoi(valor(argc, argv, "e1", "0").c_str());
  o.e2 = atoi(valor(argc, argv, "e2", "0").c_str());
  o.excl = atoi(valor(argc, argv, "excl", "0").c_str());
  o.compat = atoi(valor(argc, argv, "compat", "0").c_str());
  o.todos_ordenes = valor(argc, argv, "orden", "crec") == "todos";
  o.ext = valor(argc, argv, "ext", "0") == "1";
  o.volcar = valor(argc, argv, "volcar", "0") == "1";
  o.lento = valor(argc, argv, "lento", "0") == "1";
  o.rev_bits = valor(argc, argv, "rev", "lit") == "bits";
  o.guiar = valor(argc, argv, "guiar", "1") == "1";
  o.confmax = atoi(valor(argc, argv, "confmax", "9").c_str());
  o.mod = atoi(valor(argc, argv, "mod", "1").c_str());
  o.res = atoi(valor(argc, argv, "res", "0").c_str());
  o.ejemplos = atoi(valor(argc, argv, "ejemplos", "5").c_str());
  FILE* R = o.volcar ? stderr : stdout;
  int c = o.c;
  if (c < 4 || c > 16) {
    fprintf(stderr, "c fuera de rango\n");
    return 2;
  }
  auto t0 = std::chrono::steady_clock::now();

  std::vector<Parejas> E1 = emparejamientos(c - 1, o.e1 ? o.k1 : 0, o.k1);
  std::vector<Parejas> E2 = emparejamientos(c, o.e2 ? o.k2 : 0, o.k2);
  std::vector<Palabra> W1(E1.size()), W2(E2.size());
  for (size_t i = 0; i < E1.size(); ++i) W1[i].armar(c - 1, E1[i]);
  for (size_t i = 0; i < E2.size(); ++i) W2[i].armar(c, E2[i]);
  std::vector<std::vector<Masc> > T1(E1.size()), T2(E2.size());
  for (size_t i = 0; i < E1.size(); ++i) T1[i] = ternas(E1[i], c - 1);
  for (size_t i = 0; i < E2.size(); ++i) T2[i] = ternas(E2[i], c);

  // cuentas por p; índice 0: casos con el punto 3; índice 1: excluidos
  std::vector<long long> casos[2], listas[2], sin[2], casos_sin[2];
  for (int e = 0; e < 2; ++e) {
    casos[e].assign(c, 0);
    listas[e].assign(c, 0);
    sin[e].assign(c, 0);
    casos_sin[e].assign(c, 0);
  }
  std::map<std::pair<int, int>, long long> sin_por_pS;  // (p, |S|)
  long long nodos = 0, nodos_max = 0, difieren = 0, revisadas = 0;
  long long sin_continuacion = 0;  // listas sin continuación en W_{c-1}
  int mostrados = 0;
  DosPasos dp;
  Todas tod;
  UnPaso up;
  Palabra W0;

  for (int p = 0; p <= c - 4; ++p)
    for (int q = p + 1; q <= c - 3; ++q) {
      Parejas pq(1, std::make_pair(p, q));
      W0.armar(c - 2, pq);
      std::vector<Masc> T0 = ternas(pq, c - 2);
      int tope = o.ext ? c - 3 : c - 4;
      Masc need = 0;
      for (int x = 0; x <= tope; ++x)
        if (x != p && x != q) need |= Masc(1) << x;
      for (size_t i1 = 0; i1 < W1.size(); ++i1) {
        if ((int)(i1 % o.mod) != o.res) continue;
        for (size_t i2 = 0; i2 < W2.size(); ++i2) {
          bool exc = W2[i2].tiene(p, q);
          if (o.excl == 0 && exc) continue;
          if (o.excl == 1 && !exc) continue;
          if (o.irr && (need & ~(W1[i1].cub | W2[i2].cub))) continue;
          if (o.compat) {
            bool sist = compatibles(T0, T1[i1]) && compatibles(T0, T2[i2]) &&
                        compatibles(T1[i1], T2[i2]);
            if (o.compat == 1 && !sist) continue;
            if (o.compat == 2 && sist) continue;
          }
          int ie = exc ? 1 : 0;
          ++casos[ie][p];
          bool caso_con_falla = false;
          for (Masc S = 0; S < (Masc(1) << p); ++S) {
            std::vector<int> letrasS;
            for (int x = 0; x < p; ++x)
              if (S >> x & 1) letrasS.push_back(x);
            do {
              std::vector<Masc> L =
                  lista_ordenada(c, p, q, S, o.todos_ordenes ? &letrasS : 0);
              Prefs PL;
              PL.de_orden(L, c - 2);
              ++listas[ie][p];
              bool ok = dp.buscar(PL, W1[i1], W2[i2], o.guiar ? &L : 0);
              nodos += dp.nodos;
              if (dp.nodos > nodos_max) nodos_max = dp.nodos;
              if (ok) {
                std::vector<Masc> oB = dp.ordenB(), oE = dp.ordenE();
                bool bien;
                if (o.rev_bits) {
                  bien = es_orden_de(oB, W1[i1]) && es_orden_de(oE, W2[i2]) &&
                         es_orden_de(L, W0) &&
                         transicion_bits(L, oB, c - 2) &&
                         transicion_bits(oB, oE, c - 1);
                } else {
                  Disp dL = bloques_de(L), dB = bloques_de(oB),
                       dE = bloques_de(oE);
                  bien = es_disposicion(dL, c - 2, pq) &&
                         cadena_lit(dL, dB, dE, W1[i1], W2[i2]);
                }
                ++revisadas;
                if (!bien) {
                  fprintf(stderr, "ERROR: cadena que no pasa la revisión\n");
                  fprintf(stderr, "c=%d p=%d q=%d S=%u W1=%s W2=%s\n", c, p, q,
                          S, texto(E1[i1]).c_str(), texto(E2[i2]).c_str());
                  return 1;
                }
                if (o.volcar)
                  printf("S %d %d %d %s;%s;%s;%s;%s\n", c, p, q,
                         texto(bloques_de(L)).c_str(), texto(E1[i1]).c_str(),
                         texto(E2[i2]).c_str(), texto(bloques_de(oB)).c_str(),
                         texto(bloques_de(oE)).c_str());
              } else {
                // segundo recorrido: toda continuación B y un paso desde B
                bool otra = false, algunaB = false;
                tod.recorrer(PL, W1[i1], [&](const std::vector<Masc>& oB) {
                  algunaB = true;
                  Prefs PB;
                  PB.de_orden(oB, c - 1);
                  if (up.viva(PB, W2[i2])) {
                    otra = true;
                    return true;
                  }
                  return false;
                });
                if (otra) {
                  fprintf(stderr, "ERROR: los dos buscadores difieren\n");
                  return 1;
                }
                if (c <= o.confmax && !o.lento) {
                  if (cadena_lenta(bloques_de(L), W1[i1], W2[i2])) {
                    fprintf(stderr, "ERROR: el buscador lento halla cadena\n");
                    return 1;
                  }
                }
                if (o.volcar)
                  printf("N %d %d %d %s;%s;%s\n", c, p, q,
                         texto(bloques_de(L)).c_str(), texto(E1[i1]).c_str(),
                         texto(E2[i2]).c_str());
                ++sin[ie][p];
                if (!algunaB) ++sin_continuacion;
                ++sin_por_pS[std::make_pair(p, (int)letrasS.size())];
                caso_con_falla = true;
                if (mostrados < o.ejemplos) {
                  ++mostrados;
                  fprintf(R, "  sin cadena: c=%d p=%d q=%d L=[%s] W%d=[%s] W%d=[%s]%s\n",
                          c, p, q, texto(bloques_de(L)).c_str(), c - 1,
                          texto(E1[i1]).c_str(), c, texto(E2[i2]).c_str(),
                          exc ? " (excluido)" : "");
                }
              }
              if (o.lento) {
                bool l = cadena_lenta(bloques_de(L), W1[i1], W2[i2]);
                if (l != ok) {
                  ++difieren;
                  fprintf(stderr, "ERROR: rápido=%d lento=%d c=%d p=%d q=%d\n",
                          (int)ok, (int)l, c, p, q);
                  return 1;
                }
              }
            } while (o.todos_ordenes &&
                     std::next_permutation(letrasS.begin(), letrasS.end()));
          }
          if (caso_con_falla) ++casos_sin[ie][p];
        }
      }
    }

  double seg = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
  fprintf(R, "c=%d modo=%s k1=%d%s k2=%d%s excl=%d compat=%d orden=%s ext=%d mod=%d res=%d rev=%s\n",
          c, o.irr ? "irr" : "todo", o.k1, o.e1 ? "(exacto)" : "", o.k2,
          o.e2 ? "(exacto)" : "", o.excl, o.compat, o.todos_ordenes ? "todos" : "crec",
          (int)o.ext, o.mod, o.res, o.rev_bits ? "bits" : "lit");
  for (int e = 0; e < 2; ++e) {
    if (o.excl == 0 && e == 1) continue;
    if (o.excl == 1 && e == 0) continue;
    long long tc = 0, tl = 0, ts = 0, tcs = 0;
    fprintf(R, "%s\n", e ? "casos excluidos ({p,q} es pareja de W_c):"
                         : "casos con el punto 3:");
    for (int p = 0; p <= c - 4; ++p) {
      fprintf(R, "  p=%d casos=%lld listas=%lld sin_cadena=%lld casos_con_falla=%lld\n",
              p, casos[e][p], listas[e][p], sin[e][p], casos_sin[e][p]);
      tc += casos[e][p];
      tl += listas[e][p];
      ts += sin[e][p];
      tcs += casos_sin[e][p];
    }
    fprintf(R, "  total casos=%lld listas=%lld sin_cadena=%lld casos_con_falla=%lld\n",
            tc, tl, ts, tcs);
  }
  if (!sin_por_pS.empty()) {
    fprintf(R, "sin cadena por (p, |S|):");
    for (auto& kv : sin_por_pS)
      fprintf(R, " (%d,%d):%lld", kv.first.first, kv.first.second, kv.second);
    fprintf(R, "\n");
    fprintf(R, "sin cadena y sin continuación en W_%d: %lld\n", c - 1,
            sin_continuacion);
  }
  fprintf(R, "cadenas revisadas=%lld nodos=%lld nodos_max=%lld lento=%d difieren=%lld seg=%.1f\n",
          revisadas, nodos, nodos_max, (int)o.lento, difieren, seg);
  return 0;
}
