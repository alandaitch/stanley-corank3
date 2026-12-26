// uprima.cpp
// Revisión de TRES_PASOS_UNA_PAREJA.md. Programa propio del revisor.
//
// Modo u: Proposición U'. Recorre toda palabra W_{c-3}, toda disposición D
// y toda pareja {p,q}. Comprueba D -> L_S con la definición literal.
// Comprueba además cada paso de la prueba de la nota: los tres casos de P
// y las cinco filas de la tabla.
// Comprueba también la lista con S en el orden de D (límite b).
//
// Modo dos: límite (c). W_{c-2} tiene exactamente k parejas. Cuenta las
// disposiciones de W_{c-3} sin continuación.
//
// Modo quitar: W_{c-2} tiene exactamente k parejas. Quita una letra suelta
// z de una disposición D con continuación. Cuenta las veces que D sin z
// pierde la continuación.
//
// Compilar: c++ -O2 -std=c++17 -o uprima uprima.cpp
// Uso: ./uprima u cmin cmax
//      ./uprima dos cmin cmax [k]
//      ./uprima quitar cmin cmax [k]

#include <chrono>

#include "nucleo.hpp"

static bool en(const Conj& X, int x) {
  return std::find(X.begin(), X.end(), x) != X.end();
}
static Conj menos(const Conj& X, const Conj& Y) {
  Conj r;
  for (size_t i = 0; i < X.size(); ++i)
    if (!en(Y, X[i])) r.push_back(X[i]);
  return r;
}
static Conj mas(const Conj& X, const Conj& Y) {
  Conj r = X;
  for (size_t i = 0; i < Y.size(); ++i)
    if (!en(r, Y[i])) r.push_back(Y[i]);
  return r;
}
static bool mismo(Conj a, Conj b) {
  std::sort(a.begin(), a.end());
  std::sort(b.begin(), b.end());
  return a == b;
}

// Todas las disposiciones de la palabra: permutaciones de los bloques.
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

static long long filas[6];
static long long casosP[4];

// Sigue la prueba de la Proposición U' para D, p, q. Devuelve "" si todo
// vale, o el nombre del paso que falla.
static std::string seguir_prueba(const Disp& D, int c, int p, int q) {
  int g = c - 3;
  // b*: primer bloque con una letra >= p. S: letras de los bloques anteriores.
  size_t ib = 0;
  Conj S;
  for (; ib < D.size(); ++ib) {
    bool pesado = false;
    for (size_t j = 0; j < D[ib].size(); ++j)
      if (D[ib][j] >= p) pesado = true;
    if (pesado) break;
    for (size_t j = 0; j < D[ib].size(); ++j) S.push_back(D[ib][j]);
  }
  if (ib == D.size()) return "no hay b*";
  for (size_t i = 0; i < S.size(); ++i)
    if (S[i] >= p) return "S tiene una letra >= p";
  Conj Sord = S;
  std::sort(Sord.begin(), Sord.end());
  int k = (int)S.size();
  Conj R;
  for (int x = 0; x <= c - 3; ++x)
    if (x != p && x != q && !en(S, x)) R.push_back(x);
  // lista ordenada y sus prefijos
  Disp L;
  for (int i = 0; i < k; ++i) L.push_back(std::vector<int>(1, Sord[i]));
  std::vector<int> pq;
  pq.push_back(p);
  pq.push_back(q);
  L.push_back(pq);
  for (size_t i = 0; i < R.size(); ++i) L.push_back(std::vector<int>(1, R[i]));
  std::vector<Conj> PL = prefijos_lit(L);
  std::vector<Conj> PD = prefijos_lit(D);
  for (size_t ip = 1; ip + 1 < PD.size(); ++ip) {
    const Conj& P = PD[ip];
    Conj V;
    bool regla_ii;
    if (ip <= ib) {
      // P es unión de bloques anteriores a b*: P está contenido en S
      if ((int)P.size() < k) {
        ++casosP[0];
        int j = (int)P.size();
        V.assign(Sord.begin(), Sord.begin() + j + 1);
        regla_ii = true;
        // (G3): S_j <= P
        Conj Sj(Sord.begin(), Sord.begin() + j);
        if (!gale_lit(Sj, P, g)) return "caso 1: S_j no <= P";
        if (Sord[j] >= g) return "caso 1: la letra que falta no pesa menos que c-3";
        if (en(P, g)) return "caso 1: c-3 está en P";
      } else {
        ++casosP[1];
        if (!mismo(P, S)) return "caso 2: P no es S";
        V = Sord;
        regla_ii = false;
      }
    } else {
      ++casosP[2];
      // P contiene a S y a b*
      for (int i = 0; i < k; ++i)
        if (!en(P, S[i])) return "caso 3: P no contiene a S";
      for (size_t j = 0; j < D[ib].size(); ++j)
        if (!en(P, D[ib][j])) return "caso 3: P no contiene a b*";
      Conj Pp = menos(P, S);
      int m = (int)Pp.size() - 1;
      if (m < 0) return "caso 3: m < 0";
      if (m > (int)R.size()) return "caso 3: m > |R|";
      Conj Rm(R.begin(), R.begin() + m);
      Conj A;
      A.push_back(p);
      A.push_back(q);
      A = mas(A, Rm);
      Conj X = Pp;
      X.push_back(g);
      V = mas(mas(Sord, pq), Rm);
      regla_ii = true;
      if ((int)V.size() != (int)P.size() + 1) return "caso 3: |V| no es |P|+1";
      // elección de h: probamos toda letra de P' mayor que p
      bool pP = en(Pp, p), qP = en(Pp, q);
      std::vector<int> hs;
      if (!pP) {
        for (size_t i = 0; i < Pp.size(); ++i)
          if (Pp[i] > p) hs.push_back(Pp[i]);
        if (hs.empty()) return "caso 3: no hay h";
      } else {
        hs.push_back(-1);
      }
      for (size_t ih = 0; ih < hs.size(); ++ih) {
        int h = hs[ih];
        int fp, fq, fila;
        Conj resto;
        if (pP && (qP || q == g)) {
          fila = 1;
          fp = p;
          fq = q;
          Conj quita;
          quita.push_back(p);
          quita.push_back(q);
          resto = menos(X, quita);
        } else if (pP && !qP && q != g) {
          fila = 2;
          fp = p;
          fq = g;
          resto = menos(Pp, Conj(1, p));
        } else if (!pP && qP) {
          fila = 3;
          fp = g;
          fq = q;
          resto = menos(Pp, Conj(1, q));
        } else if (!pP && q == g) {
          fila = 4;
          fp = h;
          fq = q;
          resto = menos(Pp, Conj(1, h));
        } else {
          fila = 5;
          fp = h;
          fq = g;
          resto = menos(Pp, Conj(1, h));
          if (h == q) return "fila 5: h = q";
        }
        if (ih == 0) ++filas[fila];
        if (!en(X, fp) || !en(X, fq)) return "fila: imagen fuera de X";
        if (fp == fq) return "fila: imágenes iguales";
        if (fp < p || fq < q) return "fila: imagen más liviana";
        if ((int)resto.size() != m) return "fila: no quedan m letras";
        Conj quita2;
        quita2.push_back(fp);
        quita2.push_back(fq);
        if (!mismo(resto, menos(X, quita2))) return "fila: resto mal escrito";
        for (size_t i = 0; i < resto.size(); ++i)
          if (!en(R, resto[i])) return "fila: letra que queda fuera de R";
        if (fila == 1) {
          bool esta = en(resto, g);
          if ((q != g) != esta) return "fila 1: la frase sobre c-3 no vale";
        }
        // (G3): R_m <= resto
        if (!gale_lit(Rm, resto, g)) return "fila: R_m no <= resto";
      }
      // (G1): A <= X
      if (!gale_lit(A, X, g)) return "caso 3: A no <= X";
    }
    // V es prefijo de L_S
    bool es_pref = false;
    for (size_t i = 0; i < PL.size(); ++i)
      if (mismo(PL[i], V)) es_pref = true;
    if (!es_pref) return "V no es prefijo de L_S";
    // V sirve a P por la regla dicha
    if (regla_ii) {
      Conj Pg = P;
      Pg.push_back(g);
      if (V.size() != P.size() + 1 || !gale_lit(V, Pg, g)) return "V no sirve por (ii)";
    } else {
      if (V.size() != P.size() || !gale_lit(P, V, g)) return "V no sirve por (i)";
    }
  }
  return "";
}

static int modo_u(int cmin, int cmax) {
  for (int c = cmin; c <= cmax; ++c) {
    auto t0 = std::chrono::steady_clock::now();
    for (int i = 0; i < 6; ++i) filas[i] = 0;
    for (int i = 0; i < 4; ++i) casosP[i] = 0;
    long long ternas = 0, desorden_distintas = 0, con_p0 = 0, con_qtope = 0;
    std::vector<Parejas> EM = emparejamientos(c - 3, 0, (c - 3) / 2);
    long long palabras = EM.size(), disps = 0;
    for (size_t im = 0; im < EM.size(); ++im) {
      Palabra W;
      W.armar(c - 3, EM[im]);
      bool mal = false;
      cada_disposicion(W, [&](const std::vector<Masc>& oD) {
        ++disps;
        Disp D = bloques_de(oD);
        for (int p = 0; p <= c - 4 && !mal; ++p)
          for (int q = p + 1; q <= c - 3 && !mal; ++q) {
            ++ternas;
            if (p == 0) ++con_p0;
            if (q == c - 3) ++con_qtope;
            // S(D) y su orden en D
            std::vector<int> ordS;
            Masc S = 0;
            for (size_t ib = 0; ib < D.size(); ++ib) {
              bool pesado = false;
              for (size_t j = 0; j < D[ib].size(); ++j)
                if (D[ib][j] >= p) pesado = true;
              if (pesado) break;
              for (size_t j = 0; j < D[ib].size(); ++j) {
                ordS.push_back(D[ib][j]);
                S |= Masc(1) << D[ib][j];
              }
            }
            Disp L = bloques_de(lista_ordenada(c, p, q, S));
            Parejas pq(1, std::make_pair(p, q));
            if (!es_disposicion(L, c - 2, pq) || !transicion_lit(D, L, c - 3)) {
              printf("FALLA U': c=%d p=%d q=%d D=[%s] L=[%s]\n", c, p, q,
                     texto(D).c_str(), texto(L).c_str());
              mal = true;
            }
            std::string paso = seguir_prueba(D, c, p, q);
            if (!paso.empty()) {
              printf("FALLA en la prueba (%s): c=%d p=%d q=%d D=[%s]\n",
                     paso.c_str(), c, p, q, texto(D).c_str());
              mal = true;
            }
            // S en el orden de D
            Disp L2 = bloques_de(lista_ordenada(c, p, q, S, &ordS));
            if (texto(L2) != texto(L)) ++desorden_distintas;
            if (!transicion_lit(D, L2, c - 3)) {
              printf("FALLA con S en el orden de D: c=%d p=%d q=%d D=[%s]\n", c,
                     p, q, texto(D).c_str());
              mal = true;
            }
          }
      });
      if (mal) return 1;
    }
    double seg = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    printf("c=%d palabras W_%d=%lld disposiciones=%lld ternas=%lld fallas=0\n",
           c, c - 3, palabras, disps, ternas);
    printf("  con p=0: %lld; con q=c-3: %lld\n", con_p0, con_qtope);
    printf("  prefijos por caso de P: dentro de S=%lld, P=S: %lld, con b*: %lld\n",
           casosP[0], casosP[1], casosP[2]);
    printf("  filas de la tabla: %lld %lld %lld %lld %lld\n", filas[1], filas[2],
           filas[3], filas[4], filas[5]);
    printf("  listas con S en el orden de D distintas de L_S: %lld; todas continúan a D\n",
           desorden_distintas);
    printf("  seg=%.1f\n", seg);
    fflush(stdout);
  }
  return 0;
}

static int modo_dos(int cmin, int cmax, int k) {
  UnPaso up;
  for (int c = cmin; c <= cmax; ++c) {
    auto t0 = std::chrono::steady_clock::now();
    std::vector<Parejas> EM = emparejamientos(c - 3, 0, (c - 3) / 2);
    std::vector<Parejas> E2 = emparejamientos(c - 2, k, k);
    std::vector<Palabra> W2(E2.size());
    for (size_t i = 0; i < E2.size(); ++i) W2[i].armar(c - 2, E2[i]);
    long long pares = 0, sin = 0, disps = 0;
    std::string ejemplo;
    std::vector<long long> sin_por_k0((c - 3) / 2 + 1, 0);
    for (size_t im = 0; im < EM.size(); ++im) {
      Palabra W;
      W.armar(c - 3, EM[im]);
      cada_disposicion(W, [&](const std::vector<Masc>& oD) {
        ++disps;
        Prefs PD;
        PD.de_orden(oD, c - 3);
        Disp D = bloques_de(oD);
        for (size_t i2 = 0; i2 < W2.size(); ++i2) {
          ++pares;
          bool viva = up.viva(PD, W2[i2]);
          if (viva) {
            Disp E = bloques_de(up.orden());
            if (!es_disposicion(E, c - 2, E2[i2]) || !transicion_lit(D, E, c - 3)) {
              printf("ERROR: continuación que no pasa la revisión\n");
              exit(1);
            }
          }
          if (c <= 9) {
            bool lenta = viva_lenta(D, W2[i2], c - 3);
            if (lenta != viva) {
              printf("ERROR: rápido y lento difieren\n");
              exit(1);
            }
          }
          if (!viva) {
            ++sin;
            ++sin_por_k0[EM[im].size()];
            if (ejemplo.empty())
              ejemplo = "W_" + std::to_string(c - 2) + "=[" + texto(E2[i2]) +
                        "] D=[" + texto(D) + "]";
          }
        }
      });
    }
    double seg = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    printf("c=%d parejas en W_%d: %d. palabras=%zu disposiciones de W_%d=%lld pares=%lld sin continuación=%lld\n",
           c, c - 2, k, W2.size(), c - 3, disps, pares, sin);
    printf("  sin continuación, por parejas de W_%d:", c - 3);
    for (size_t i = 0; i < sin_por_k0.size(); ++i) printf(" %zu:%lld", i, sin_por_k0[i]);
    printf("\n");
    if (!ejemplo.empty()) printf("  primer ejemplo: %s\n", ejemplo.c_str());
    printf("  seg=%.1f\n", seg);
    fflush(stdout);
  }
  return 0;
}

// Quita el bit z y baja un lugar los bits mayores.
static Masc sin_letra(Masc m, int z) {
  Masc bajos = m & ((Masc(1) << z) - 1);
  Masc altos = (m >> (z + 1)) << z;
  return bajos | altos;
}

// Modo quitar: W_{c-2} tiene exactamente k parejas. Sea D una disposición
// de W_{c-3} con continuación. Sea z una letra suelta en las dos palabras,
// con z <= c-4. Quita z y pregunta si D sin z tiene continuación.
static int modo_quitar(int cmin, int cmax, int k) {
  UnPaso up;
  for (int c = cmin; c <= cmax; ++c) {
    std::vector<Parejas> EM = emparejamientos(c - 3, 0, (c - 3) / 2);
    std::vector<Parejas> E2 = emparejamientos(c - 2, k, k);
    std::vector<Palabra> W2(E2.size());
    for (size_t i = 0; i < E2.size(); ++i) W2[i].armar(c - 2, E2[i]);
    long long con = 0, letras = 0, pierde = 0, gana = 0;
    std::string ejemplo;
    for (size_t im = 0; im < EM.size(); ++im) {
      Palabra W;
      W.armar(c - 3, EM[im]);
      cada_disposicion(W, [&](const std::vector<Masc>& oD) {
        Prefs PD;
        PD.de_orden(oD, c - 3);
        for (size_t i2 = 0; i2 < W2.size(); ++i2) {
          bool viva = up.viva(PD, W2[i2]);
          if (viva) ++con;
          for (int z = 0; z <= c - 4; ++z) {
            if ((W.cub >> z & 1) || (W2[i2].cub >> z & 1)) continue;
            std::vector<Masc> oDm;
            for (size_t i = 0; i < oD.size(); ++i)
              if (oD[i] != (Masc(1) << z)) oDm.push_back(sin_letra(oD[i], z));
            Parejas pm;
            for (size_t i = 0; i < E2[i2].size(); ++i) {
              int a = E2[i2][i].first, b = E2[i2][i].second;
              pm.push_back(std::make_pair(a > z ? a - 1 : a, b > z ? b - 1 : b));
            }
            Palabra Wm;
            Wm.armar(c - 3, pm);
            Prefs PDm;
            PDm.de_orden(oDm, c - 4);
            bool vivam = up.viva(PDm, Wm);
            if (viva) {
              ++letras;
              if (!vivam) {
                ++pierde;
                if (ejemplo.empty())
                  ejemplo = "W_" + std::to_string(c - 3) + "=[" + texto(EM[im]) +
                            "] D=[" + texto(bloques_de(oD)) + "] W_" +
                            std::to_string(c - 2) + "=[" + texto(E2[i2]) +
                            "] z=" + std::to_string(z);
              }
            } else if (vivam) {
              ++gana;  // el Lema H dice que no pasa
            }
          }
        }
      });
    }
    printf("quitar c=%d, %d parejas en W_%d: pares (D, palabra) con continuación=%lld; letras sueltas z=%lld\n",
           c, k, c - 2, con, letras);
    printf("  D sin z pierde la continuación: %lld; D sin continuación y D sin z con continuación: %lld\n",
           pierde, gana);
    if (!ejemplo.empty()) printf("  primer ejemplo: %s\n", ejemplo.c_str());
    fflush(stdout);
  }
  return 0;
}

int main(int argc, char** argv) {
  if (argc < 4) {
    fprintf(stderr, "uso: ./uprima u|dos|quitar cmin cmax [k]\n");
    return 2;
  }
  std::string modo = argv[1];
  int cmin = atoi(argv[2]), cmax = atoi(argv[3]);
  if (modo == "u") return modo_u(cmin, cmax);
  if (modo == "dos") return modo_dos(cmin, cmax, argc > 4 ? atoi(argv[4]) : 2);
  if (modo == "quitar") return modo_quitar(cmin, cmax, argc > 4 ? atoi(argv[4]) : 2);
  return 2;
}
