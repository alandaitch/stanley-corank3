// ventana.cpp
// Revisión de TRES_PASOS_UNA_PAREJA.md. Programa propio del revisor.
//
// Búsqueda directa, sin lemas, sobre ventanas de tres o cuatro palabras.
// Una «falla de dos pasos» es una disposición C de W_{c-2} con alguna
// continuación en W_{c-1} y sin cadena C -> B -> E. Es la definición de
// DOS_PASOS_PAREJA_ALTA.md, §1.
//
// Modo censo: cuenta las fallas de dos pasos. Recorre toda palabra
//   W_{c-2}, toda disposición C, toda palabra W_{c-1} y toda palabra W_c
//   con exactamente k2 parejas.
// Modo tres: W_{c-2} tiene exactamente k0 parejas. Recorre toda palabra
//   W_{c-3} y toda disposición D. Cuenta las D con continuación en W_{c-2}
//   y sin cadena D -> C -> B -> E.
// Modo terna: palabras dadas. Cuenta las fallas de dos pasos.
//
// Compilar: c++ -O2 -std=c++17 -o ventana ventana.cpp
// Uso: ./ventana censo c [k2=2] [k1=99] [k0=99] [lento=0] [mod=1] [res=0]
//      ./ventana tres c [k0=2] [k1=2] [k2=2] [e2=0] [lento=0]
//      ./ventana terna c "parejas W_{c-2}" "parejas W_{c-1}" "parejas W_c"
//   k1, k0 en censo: máximo de parejas en W_{c-1} y en W_{c-2}.
//   k1, k2 en tres: máximo de parejas en W_{c-1} y en W_c. e2=1: exactamente k2.
//   lento=1: repite cada respuesta con el buscador lento literal.
//   mod, res en censo: recorre solo las palabras W_{c-1} con índice res
//   módulo mod. Las cuentas de las corridas se suman.
//   Las parejas se escriben como "0.8" o "1.5 6.7". Sin parejas: "-".

#include <chrono>
#include <map>
#include <unordered_map>

#include "nucleo.hpp"

static std::string valor(int argc, char** argv, const char* clave,
                         const char* def) {
  std::string k = std::string(clave) + "=";
  for (int i = 3; i < argc; ++i) {
    std::string a = argv[i];
    if (a.compare(0, k.size(), k) == 0) return a.substr(k.size());
  }
  return def;
}

static uint64_t clave_orden(const std::vector<Masc>& o) {
  uint64_t k = 0;
  for (size_t i = 0; i < o.size(); ++i)
    k = k * 16 + (uint64_t)(__builtin_ctz(o[i]) + 1);
  return k;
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
static bool comparten_pareja(const Parejas& a, const Parejas& b) {
  for (size_t i = 0; i < a.size(); ++i)
    for (size_t j = 0; j < b.size(); ++j)
      if (a[i] == b[j]) return true;
  return false;
}

// Hipótesis (H) de DOS_PASOS_PAREJA_ALTA.md, §1. W_c tiene dos parejas.
static bool hipotesis_H(const Parejas& w2, const Palabra& W1, int c) {
  int y = -1, x = -1;
  for (size_t i = 0; i < w2.size(); ++i)
    if (w2[i].second > y) {
      y = w2[i].second;
      x = w2[i].first;
    }
  if (y == c - 1) return !(W1.cub >> x & 1);
  return !W1.tiene(x, y);
}
// La otra pareja de W_c: la que no tiene la letra más pesada.
static std::pair<int, int> pareja_uv(const Parejas& w2) {
  int y = -1;
  size_t iy = 0;
  for (size_t i = 0; i < w2.size(); ++i)
    if (w2[i].second > y) {
      y = w2[i].second;
      iy = i;
    }
  return w2[1 - iy];
}

template <class F>
static void cada_disposicion(const Palabra& W, F f) {
  std::vector<int> idx(W.bl.size());
  for (size_t i = 0; i < idx.size(); ++i) idx[i] = (int)i;
  do {
    std::vector<Masc> o;
    for (size_t i = 0; i < idx.size(); ++i) o.push_back(W.bl[idx[i]]);
    f(o);
  } while (std::next_permutation(idx.begin(), idx.end()));
}

struct DispC {
  int i0;
  std::vector<Masc> ord;
  Prefs pr;
};

struct Motor {
  int c, NW;
  std::vector<Parejas> E0, E1, E2;
  std::vector<Palabra> W0, W1, W2;
  std::vector<DispC> Cs;
  std::vector<uint64_t> cadena2;  // por C: palabras W_c con cadena C -> B -> E
  std::vector<char> cont;         // por C: tiene continuación en W_{c-1}
  std::vector<uint64_t> validos;
  UnPaso up;
  Todas tod;
  bool lento;
  long long llamadas_un_paso;

  void preparar() {
    W0.resize(E0.size());
    W1.resize(E1.size());
    W2.resize(E2.size());
    for (size_t i = 0; i < E0.size(); ++i) W0[i].armar(c - 2, E0[i]);
    for (size_t i = 0; i < E1.size(); ++i) W1[i].armar(c - 1, E1[i]);
    for (size_t i = 0; i < E2.size(); ++i) W2[i].armar(c, E2[i]);
    NW = (int)((E2.size() + 63) / 64);
    validos.assign(NW, 0);
    for (size_t i = 0; i < E2.size(); ++i) validos[i / 64] |= 1ULL << (i % 64);
    Cs.clear();
    for (size_t i0 = 0; i0 < W0.size(); ++i0)
      cada_disposicion(W0[i0], [&](const std::vector<Masc>& o) {
        DispC d;
        d.i0 = (int)i0;
        d.ord = o;
        d.pr.de_orden(o, c - 2);
        Cs.push_back(d);
      });
    llamadas_un_paso = 0;
  }

  // Para la palabra W_{c-1} número i1: llena cadena2 y cont.
  void procesar(int i1) {
    const Palabra& P1 = W1[i1];
    std::unordered_map<uint64_t, int> indice;
    std::vector<uint64_t> vivo;
    int nB = 0;
    cada_disposicion(P1, [&](const std::vector<Masc>& oB) {
      indice[clave_orden(oB)] = nB++;
      Prefs PB;
      PB.de_orden(oB, c - 1);
      size_t base = vivo.size();
      vivo.resize(base + NW, 0);
      for (size_t i2 = 0; i2 < W2.size(); ++i2) {
        ++llamadas_un_paso;
        if (up.viva(PB, W2[i2])) vivo[base + i2 / 64] |= 1ULL << (i2 % 64);
      }
    });
    cadena2.assign(Cs.size() * NW, 0);
    cont.assign(Cs.size(), 0);
    for (size_t ic = 0; ic < Cs.size(); ++ic) {
      uint64_t* acc = &cadena2[ic * NW];
      bool hay = false;
      tod.recorrer(Cs[ic].pr, P1, [&](const std::vector<Masc>& oB) {
        hay = true;
        const uint64_t* v = &vivo[(size_t)indice[clave_orden(oB)] * NW];
        bool lleno = true;
        for (int w = 0; w < NW; ++w) {
          acc[w] |= v[w];
          if (acc[w] != validos[w]) lleno = false;
        }
        return lleno;
      });
      cont[ic] = hay ? 1 : 0;
      if (lento) {
        Disp dC = bloques_de(Cs[ic].ord);
        if (viva_lenta(dC, P1, c - 2) != hay) {
          printf("ERROR: continuación, rápido y lento difieren\n");
          exit(1);
        }
        for (size_t i2 = 0; i2 < W2.size(); ++i2) {
          bool r = acc[i2 / 64] >> (i2 % 64) & 1;
          if (cadena_lenta(dC, P1, W2[i2]) != r) {
            printf("ERROR: cadena, rápido y lento difieren\n");
            exit(1);
          }
        }
      }
    }
  }
};

static int modo_censo(int argc, char** argv) {
  int c = atoi(argv[2]);
  int k2 = atoi(valor(argc, argv, "k2", "2").c_str());
  int k1 = atoi(valor(argc, argv, "k1", "99").c_str());
  int k0 = atoi(valor(argc, argv, "k0", "99").c_str());
  int mod = atoi(valor(argc, argv, "mod", "1").c_str());
  int res = atoi(valor(argc, argv, "res", "0").c_str());
  if (mod < 1 || res < 0 || res >= mod) {
    fprintf(stderr, "mod y res: hace falta 0 <= res < mod\n");
    return 2;
  }
  auto t0 = std::chrono::steady_clock::now();
  Motor m;
  m.c = c;
  m.lento = valor(argc, argv, "lento", "0") == "1";
  m.E0 = emparejamientos(c - 2, 0, std::min(k0, (c - 2) / 2));
  m.E1 = emparejamientos(c - 1, 0, std::min(k1, (c - 1) / 2));
  m.E2 = emparejamientos(c, k2, k2);
  m.preparar();
  std::vector<std::vector<Masc> > T0(m.E0.size()), T1(m.E1.size()), T2(m.E2.size());
  for (size_t i = 0; i < m.E0.size(); ++i) T0[i] = ternas(m.E0[i], c - 2);
  for (size_t i = 0; i < m.E1.size(); ++i) T1[i] = ternas(m.E1[i], c - 1);
  for (size_t i = 0; i < m.E2.size(); ++i) T2[i] = ternas(m.E2[i], c);

  long long fallas = 0, conH = 0, sistemas = 0, sistemas_sinH = 0;
  long long otra_pareja = 0, otra_pareja_sist = 0;
  std::map<int, long long> por_k0, por_k0_H, por_k0_sist, por_k1, por_k1_sist;
  std::map<std::string, long long> ternas_de_palabras_sist;
  std::vector<std::string> ejemplos, ejemplos2;
  size_t recorridas = 0;
  for (size_t i1 = 0; i1 < m.W1.size(); ++i1) {
    if ((int)(i1 % (size_t)mod) != res) continue;
    ++recorridas;
    m.procesar((int)i1);
    for (size_t ic = 0; ic < m.Cs.size(); ++ic) {
      if (!m.cont[ic]) continue;
      int i0 = m.Cs[ic].i0;
      const uint64_t* acc = &m.cadena2[ic * m.NW];
      for (size_t i2 = 0; i2 < m.W2.size(); ++i2) {
        if (acc[i2 / 64] >> (i2 % 64) & 1) continue;
        ++fallas;
        bool H = (k2 == 2) ? hipotesis_H(m.E2[i2], m.W1[i1], c) : true;
        bool sist = compatibles(T0[i0], T1[i1]) && compatibles(T0[i0], T2[i2]) &&
                    compatibles(T1[i1], T2[i2]);
        int n0 = (int)m.E0[i0].size(), n1 = (int)m.E1[i1].size();
        ++por_k0[n0];
        ++por_k1[n1];
        if (H) {
          ++conH;
          ++por_k0_H[n0];
        }
        if (sist) {
          ++sistemas;
          ++por_k0_sist[n0];
          ++por_k1_sist[n1];
          if (!H) ++sistemas_sinH;
          ++ternas_de_palabras_sist[texto(m.E0[i0]) + " | " + texto(m.E1[i1]) +
                                    " | " + texto(m.E2[i2])];
        }
        if (k2 == 2 && H) {
          std::pair<int, int> uv = pareja_uv(m.E2[i2]);
          bool otra = false;
          for (size_t j = 0; j < m.E0[i0].size(); ++j)
            if (m.E0[i0][j] != uv) otra = true;
          if (otra) {
            ++otra_pareja;
            if (sist) ++otra_pareja_sist;
          }
        }
        if (sist && n0 >= 1) {
          std::vector<std::string>& dest = n0 >= 2 ? ejemplos2 : ejemplos;
          if (dest.size() < 3)
            dest.push_back("C=[" + texto(bloques_de(m.Cs[ic].ord)) + "] W" +
                           std::to_string(c - 1) + "=[" + texto(m.E1[i1]) +
                           "] W" + std::to_string(c) + "=[" + texto(m.E2[i2]) + "]");
        }
      }
    }
  }
  double seg = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
  printf("censo c=%d: W_%d con exactamente %d parejas; W_%d con a lo sumo %d; W_%d con a lo sumo %d\n",
         c, c, k2, c - 1, std::min(k1, (c - 1) / 2), c - 2, std::min(k0, (c - 2) / 2));
  printf("  palabras: %zu, %zu, %zu. disposiciones C: %zu. llamadas de un paso: %lld\n",
         m.E0.size(), m.E1.size(), m.E2.size(), m.Cs.size(), m.llamadas_un_paso);
  if (mod > 1)
    printf("  reparto: res=%d mod=%d; palabras W_%d recorridas: %zu\n", res, mod,
           c - 1, recorridas);
  printf("  fallas de dos pasos (C, W_%d, W_%d): %lld\n", c - 1, c, fallas);
  if (k2 == 2) printf("  con (H): %lld\n", conH);
  printf("  en sistemas de ternas: %lld%s\n", sistemas,
         k2 == 2 ? (sistemas_sinH ? " (ALGUNA SIN (H))" : " (todas con (H))") : "");
  printf("  ternas de palabras con fallas, en sistemas: %zu\n",
         ternas_de_palabras_sist.size());
  if (k2 == 2)
    printf("  con (H) y con una pareja en W_%d distinta de {u,v}: %lld; en sistemas: %lld\n",
           c - 2, otra_pareja, otra_pareja_sist);
  printf("  por parejas de W_%d, todas:", c - 2);
  for (auto& kv : por_k0) printf(" %d:%lld", kv.first, kv.second);
  if (k2 == 2) {
    printf("\n  por parejas de W_%d, con (H):", c - 2);
    for (auto& kv : por_k0_H) printf(" %d:%lld", kv.first, kv.second);
  }
  printf("\n  por parejas de W_%d, en sistemas:", c - 2);
  for (auto& kv : por_k0_sist) printf(" %d:%lld", kv.first, kv.second);
  printf("\n  por parejas de W_%d, todas:", c - 1);
  for (auto& kv : por_k1) printf(" %d:%lld", kv.first, kv.second);
  printf("\n  por parejas de W_%d, en sistemas:", c - 1);
  for (auto& kv : por_k1_sist) printf(" %d:%lld", kv.first, kv.second);
  printf("\n");
  for (size_t i = 0; i < ejemplos.size(); ++i)
    printf("  en sistema y con una pareja en W_%d: %s\n", c - 2, ejemplos[i].c_str());
  for (size_t i = 0; i < ejemplos2.size(); ++i)
    printf("  en sistema y con dos parejas o más en W_%d: %s\n", c - 2,
           ejemplos2[i].c_str());
  printf("  lento=%d seg=%.1f\n", (int)m.lento, seg);
  return 0;
}

static int modo_tres(int argc, char** argv) {
  int c = atoi(argv[2]);
  int k0 = atoi(valor(argc, argv, "k0", "2").c_str());
  int k1 = atoi(valor(argc, argv, "k1", "2").c_str());
  int k2 = atoi(valor(argc, argv, "k2", "2").c_str());
  bool e2 = valor(argc, argv, "e2", "0") == "1";
  auto t0 = std::chrono::steady_clock::now();
  Motor m;
  m.c = c;
  m.lento = valor(argc, argv, "lento", "0") == "1";
  m.E0 = emparejamientos(c - 2, k0, k0);
  m.E1 = emparejamientos(c - 1, 0, k1);
  m.E2 = emparejamientos(c, e2 ? k2 : 0, k2);
  m.preparar();
  int NW = m.NW;
  // W_{c-3} con cualquier emparejamiento y todas sus disposiciones
  std::vector<Parejas> EM = emparejamientos(c - 3, 0, (c - 3) / 2);
  std::vector<Palabra> WM(EM.size());
  for (size_t i = 0; i < EM.size(); ++i) WM[i].armar(c - 3, EM[i]);
  struct DispD {
    int im;
    std::vector<Masc> ord;
  };
  std::vector<DispD> Ds;
  for (size_t im = 0; im < WM.size(); ++im)
    cada_disposicion(WM[im], [&](const std::vector<Masc>& o) {
      DispD d;
      d.im = (int)im;
      d.ord = o;
      Ds.push_back(d);
    });
  // índice de las C por palabra y orden
  std::vector<std::unordered_map<uint64_t, int> > indC(m.W0.size());
  for (size_t ic = 0; ic < m.Cs.size(); ++ic)
    indC[m.Cs[ic].i0][clave_orden(m.Cs[ic].ord)] = (int)ic;
  // continuaciones de cada D en cada palabra W_{c-2}
  std::vector<std::vector<int> > sig(Ds.size() * m.W0.size());
  long long pares = 0, pares_sin = 0;
  for (size_t id = 0; id < Ds.size(); ++id) {
    Prefs PD;
    PD.de_orden(Ds[id].ord, c - 3);
    for (size_t i0 = 0; i0 < m.W0.size(); ++i0) {
      std::vector<int>& l = sig[id * m.W0.size() + i0];
      m.tod.recorrer(PD, m.W0[i0], [&](const std::vector<Masc>& oC) {
        l.push_back(indC[i0][clave_orden(oC)]);
        return false;
      });
      ++pares;
      if (l.empty()) ++pares_sin;
      if (m.lento &&
          viva_lenta(bloques_de(Ds[id].ord), m.W0[i0], c - 3) != !l.empty()) {
        printf("ERROR: continuación de D, rápido y lento difieren\n");
        exit(1);
      }
    }
  }
  // ternas y máscaras de compatibilidad
  std::vector<std::vector<Masc> > TM(EM.size()), T0(m.E0.size()), T1(m.E1.size()),
      T2(m.E2.size());
  for (size_t i = 0; i < EM.size(); ++i) TM[i] = ternas(EM[i], c - 3);
  for (size_t i = 0; i < m.E0.size(); ++i) T0[i] = ternas(m.E0[i], c - 2);
  for (size_t i = 0; i < m.E1.size(); ++i) T1[i] = ternas(m.E1[i], c - 1);
  for (size_t i = 0; i < m.E2.size(); ++i) T2[i] = ternas(m.E2[i], c);
  auto mascara = [&](const std::vector<Masc>& t) {
    std::vector<uint64_t> r(NW, 0);
    for (size_t i2 = 0; i2 < m.E2.size(); ++i2)
      if (compatibles(t, T2[i2])) r[i2 / 64] |= 1ULL << (i2 % 64);
    return r;
  };
  std::vector<std::vector<uint64_t> > cM2(EM.size()), c02(m.E0.size()),
      c12(m.E1.size()), punto3(m.E0.size());
  for (size_t i = 0; i < EM.size(); ++i) cM2[i] = mascara(TM[i]);
  for (size_t i = 0; i < m.E0.size(); ++i) c02[i] = mascara(T0[i]);
  for (size_t i = 0; i < m.E1.size(); ++i) c12[i] = mascara(T1[i]);
  for (size_t i0 = 0; i0 < m.E0.size(); ++i0) {
    punto3[i0].assign(NW, 0);
    for (size_t i2 = 0; i2 < m.E2.size(); ++i2)
      if (!comparten_pareja(m.E0[i0], m.E2[i2]))
        punto3[i0][i2 / 64] |= 1ULL << (i2 % 64);
  }

  // Cuentas. Una unidad es (D, W_{c-2}, W_{c-1}, W_c), con D con continuación.
  long long total = 0, total_p3 = 0, total_sist = 0;
  long long f = 0, f_p3 = 0, f_sist = 0;        // sin cadena de tres pasos
  long long a1 = 0, a1_p3 = 0, a1_sist = 0;     // ninguna continuación sigue
  std::vector<std::string> ejemplos, ejemplos_sist;
  std::vector<uint64_t> acc(NW);
  for (size_t i1 = 0; i1 < m.W1.size(); ++i1) {
    m.procesar((int)i1);
    for (size_t id = 0; id < Ds.size(); ++id) {
      int im = Ds[id].im;
      bool cm1 = compatibles(TM[im], T1[i1]);
      for (size_t i0 = 0; i0 < m.W0.size(); ++i0) {
        const std::vector<int>& l = sig[id * m.W0.size() + i0];
        if (l.empty()) continue;
        bool base_sist = cm1 && compatibles(TM[im], T0[i0]) &&
                         compatibles(T0[i0], T1[i1]);
        std::fill(acc.begin(), acc.end(), 0);
        bool sigue = false;
        for (size_t j = 0; j < l.size(); ++j) {
          if (m.cont[l[j]]) sigue = true;
          const uint64_t* v = &m.cadena2[(size_t)l[j] * NW];
          for (int w = 0; w < NW; ++w) acc[w] |= v[w];
        }
        for (int w = 0; w < NW; ++w) {
          uint64_t val = m.validos[w];
          uint64_t p3 = val & punto3[i0][w];
          uint64_t si = base_sist ? (val & c02[i0][w] & c12[i1][w] & cM2[im][w]) : 0;
          uint64_t fa = val & ~acc[w];
          total += __builtin_popcountll(val);
          total_p3 += __builtin_popcountll(p3);
          total_sist += __builtin_popcountll(si);
          f += __builtin_popcountll(fa);
          f_p3 += __builtin_popcountll(fa & p3);
          f_sist += __builtin_popcountll(fa & si);
          if (!sigue) {
            a1 += __builtin_popcountll(fa);
            a1_p3 += __builtin_popcountll(fa & p3);
            a1_sist += __builtin_popcountll(fa & si);
          }
          uint64_t x = fa;
          while (x) {
            int b = __builtin_ctzll(x);
            x &= x - 1;
            size_t i2 = (size_t)w * 64 + b;
            bool es_sist = (si >> b) & 1;
            std::vector<std::string>& dest = es_sist ? ejemplos_sist : ejemplos;
            if (dest.size() < 4)
              dest.push_back("W" + std::to_string(c - 3) + "=[" + texto(EM[im]) +
                             "] D=[" + texto(bloques_de(Ds[id].ord)) + "] W" +
                             std::to_string(c - 2) + "=[" + texto(m.E0[i0]) + "] W" +
                             std::to_string(c - 1) + "=[" + texto(m.E1[i1]) + "] W" +
                             std::to_string(c) + "=[" + texto(m.E2[i2]) + "]" +
                             (sigue ? "" : " (ninguna continuación sigue)"));
          }
        }
      }
    }
  }
  double seg = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
  printf("tres c=%d: W_%d con exactamente %d parejas; W_%d con a lo sumo %d; W_%d con %s %d\n",
         c, c - 2, k0, c - 1, k1, c, e2 ? "exactamente" : "a lo sumo", k2);
  printf("  palabras: W_%d %zu, W_%d %zu, W_%d %zu, W_%d %zu. disposiciones D: %zu, C: %zu\n",
         c - 3, EM.size(), c - 2, m.E0.size(), c - 1, m.E1.size(), c, m.E2.size(),
         Ds.size(), m.Cs.size());
  printf("  pares (D, W_%d): %lld; sin continuación: %lld\n", c - 2, pares, pares_sin);
  printf("  unidades (D con continuación, W_%d, W_%d, W_%d): %lld\n", c - 2, c - 1, c, total);
  printf("    sin cadena de tres pasos: %lld; de ellas, ninguna continuación de D sigue en W_%d: %lld\n",
         f, c - 1, a1);
  printf("  unidades sin pareja común entre W_%d y W_%d: %lld\n", c - 2, c, total_p3);
  printf("    sin cadena de tres pasos: %lld; ninguna continuación sigue: %lld\n", f_p3, a1_p3);
  printf("  unidades en sistemas de ternas (cuatro palabras compatibles): %lld\n", total_sist);
  printf("    sin cadena de tres pasos: %lld; ninguna continuación sigue: %lld\n", f_sist, a1_sist);
  for (size_t i = 0; i < ejemplos_sist.size(); ++i)
    printf("  ejemplo en sistema: %s\n", ejemplos_sist[i].c_str());
  for (size_t i = 0; i < ejemplos.size(); ++i)
    printf("  ejemplo fuera de sistema: %s\n", ejemplos[i].c_str());
  printf("  lento=%d seg=%.1f\n", (int)m.lento, seg);
  return 0;
}

static Parejas leer_parejas(const std::string& s) {
  Parejas p;
  if (s == "-") return p;
  size_t i = 0;
  while (i < s.size()) {
    size_t j = s.find(' ', i);
    if (j == std::string::npos) j = s.size();
    std::string t = s.substr(i, j - i);
    size_t k = t.find('.');
    int a = atoi(t.substr(0, k).c_str()), b = atoi(t.substr(k + 1).c_str());
    p.push_back(std::make_pair(std::min(a, b), std::max(a, b)));
    i = j + 1;
  }
  return p;
}

static int modo_terna(int argc, char** argv) {
  if (argc < 6) return 2;
  int c = atoi(argv[2]);
  Palabra W0, W1, W2;
  W0.armar(c - 2, leer_parejas(argv[3]));
  W1.armar(c - 1, leer_parejas(argv[4]));
  W2.armar(c, leer_parejas(argv[5]));
  UnPaso up;
  DosPasos dp;
  Todas tod;
  long long n = 0, con = 0, fallas = 0;
  std::string ejemplo;
  cada_disposicion(W0, [&](const std::vector<Masc>& oC) {
    ++n;
    Prefs PC;
    PC.de_orden(oC, c - 2);
    if (!up.viva(PC, W1)) return;
    ++con;
    if (dp.buscar(PC, W1, W2)) {
      if (!cadena_lit(bloques_de(oC), bloques_de(dp.ordenB()), bloques_de(dp.ordenE()), W1, W2)) {
        printf("ERROR: cadena que no pasa la revisión\n");
        exit(1);
      }
      return;
    }
    // segundo recorrido
    bool otra = false;
    tod.recorrer(PC, W1, [&](const std::vector<Masc>& oB) {
      Prefs PB;
      PB.de_orden(oB, c - 1);
      UnPaso u2;
      if (u2.viva(PB, W2)) {
        otra = true;
        return true;
      }
      return false;
    });
    if (otra) {
      printf("ERROR: los dos buscadores difieren\n");
      exit(1);
    }
    ++fallas;
    if (ejemplo.empty()) ejemplo = texto(bloques_de(oC));
  });
  printf("terna c=%d W%d=[%s] W%d=[%s] W%d=[%s]: disposiciones C=%lld, con continuación=%lld, fallas de dos pasos=%lld",
         c, c - 2, texto(W0.par).c_str(), c - 1, texto(W1.par).c_str(), c,
         texto(W2.par).c_str(), n, con, fallas);
  if (!ejemplo.empty()) printf(" (primera: %s)", ejemplo.c_str());
  printf("\n");
  return 0;
}

int main(int argc, char** argv) {
  if (argc < 3) {
    fprintf(stderr, "uso: ./ventana censo|tres|terna c ...\n");
    return 2;
  }
  std::string modo = argv[1];
  if (modo == "censo") return modo_censo(argc, argv);
  if (modo == "tres") return modo_tres(argc, argv);
  if (modo == "terna") return modo_terna(argc, argv);
  return 2;
}
