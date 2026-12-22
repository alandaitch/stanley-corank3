// nucleo.hpp
// Revisión de TRES_PASOS_UNA_PAREJA.md. Programa propio del revisor.
// Escrito desde el texto de la nota. No usa los controles del autor.
//
// Contiene tres cosas separadas:
//   1. La definición literal: conjuntos como vectores, umbrales uno por uno.
//   2. Un buscador lento, escrito con la definición literal.
//   3. Un buscador rápido con máscaras de bits.
// Toda cadena que halla el buscador rápido se revisa con la parte 1.

#pragma once
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <string>
#include <utility>
#include <vector>

typedef uint32_t Masc;
typedef std::vector<std::pair<int, int> > Parejas;  // emparejamiento parcial
typedef std::vector<int> Conj;                      // conjunto de letras
typedef std::vector<std::vector<int> > Disp;        // disposición: lista de bloques

static inline int cuenta(Masc x) { return __builtin_popcount(x); }

// ---------------------------------------------------------------------
// 1. Definición literal
// ---------------------------------------------------------------------

// Orden de Gale. X <= Y si, para todo umbral, X tiene a lo sumo tantas
// letras sobre el umbral como Y. Las letras van de 0 a maxletra.
static bool gale_lit(const Conj& X, const Conj& Y, int maxletra) {
  for (int t = 0; t <= maxletra + 1; ++t) {
    int a = 0, b = 0;
    for (size_t i = 0; i < X.size(); ++i)
      if (X[i] >= t) ++a;
    for (size_t i = 0; i < Y.size(); ++i)
      if (Y[i] >= t) ++b;
    if (a > b) return false;
  }
  return true;
}

// Prefijos: uniones de los primeros j bloques. Cuenta el vacío y el total.
static std::vector<Conj> prefijos_lit(const Disp& D) {
  std::vector<Conj> r;
  Conj cur;
  r.push_back(cur);
  for (size_t i = 0; i < D.size(); ++i) {
    for (size_t j = 0; j < D[i].size(); ++j) cur.push_back(D[i][j]);
    r.push_back(cur);
  }
  return r;
}

// V sirve a P, con letra nueva g.
static bool sirve_lit(const Conj& V, const Conj& P, int g) {
  if (V.size() == P.size() && gale_lit(P, V, g)) return true;
  if (V.size() == P.size() + 1) {
    Conj Pg = P;
    Pg.push_back(g);
    if (gale_lit(V, Pg, g)) return true;
  }
  return false;
}

// D -> E si cada prefijo de D tiene un servidor en E.
static bool transicion_lit(const Disp& D, const Disp& E, int g) {
  std::vector<Conj> PD = prefijos_lit(D), PE = prefijos_lit(E);
  for (size_t i = 0; i < PD.size(); ++i) {
    bool ok = false;
    for (size_t j = 0; j < PE.size() && !ok; ++j)
      if (sirve_lit(PE[j], PD[i], g)) ok = true;
    if (!ok) return false;
  }
  return true;
}

// D es una disposición de la palabra de n letras con esas parejas.
static bool es_disposicion(const Disp& D, int n, const Parejas& par) {
  std::vector<int> visto(n, 0), comp(n, -1);
  for (size_t i = 0; i < par.size(); ++i) {
    comp[par[i].first] = par[i].second;
    comp[par[i].second] = par[i].first;
  }
  for (size_t i = 0; i < D.size(); ++i) {
    const std::vector<int>& b = D[i];
    if (b.size() == 1) {
      int x = b[0];
      if (x < 0 || x >= n || comp[x] != -1 || visto[x]) return false;
      visto[x] = 1;
    } else if (b.size() == 2) {
      int x = b[0], y = b[1];
      if (x < 0 || x >= n || y < 0 || y >= n || x == y) return false;
      if (comp[x] != y || visto[x] || visto[y]) return false;
      visto[x] = visto[y] = 1;
    } else {
      return false;
    }
  }
  for (int i = 0; i < n; ++i)
    if (!visto[i]) return false;
  return true;
}

// ---------------------------------------------------------------------
// Palabras y emparejamientos
// ---------------------------------------------------------------------

struct Palabra {
  int n;
  Parejas par;
  std::vector<Masc> bl;  // bloques, por letra mínima creciente
  Masc cub;              // letras en parejas
  void armar(int n_, const Parejas& p) {
    n = n_;
    par = p;
    cub = 0;
    std::vector<int> comp(n, -1);
    for (size_t i = 0; i < p.size(); ++i) {
      comp[p[i].first] = p[i].second;
      comp[p[i].second] = p[i].first;
      cub |= (Masc(1) << p[i].first) | (Masc(1) << p[i].second);
    }
    bl.clear();
    for (int x = 0; x < n; ++x) {
      if (comp[x] == -1)
        bl.push_back(Masc(1) << x);
      else if (comp[x] > x)
        bl.push_back((Masc(1) << x) | (Masc(1) << comp[x]));
    }
  }
  bool tiene(int a, int b) const {
    for (size_t i = 0; i < par.size(); ++i)
      if ((par[i].first == a && par[i].second == b) ||
          (par[i].first == b && par[i].second == a))
        return true;
    return false;
  }
};

// Todos los emparejamientos parciales de 0..n-1 con kmin a kmax parejas.
static void gen_empar_rec(int n, int kmax, int desde, Masc usado, Parejas& cur,
                          std::vector<Parejas>& out) {
  out.push_back(cur);
  if ((int)cur.size() == kmax) return;
  for (int i = desde; i < n; ++i) {
    if (usado >> i & 1) continue;
    for (int j = i + 1; j < n; ++j) {
      if (usado >> j & 1) continue;
      cur.push_back(std::make_pair(i, j));
      gen_empar_rec(n, kmax, i + 1, usado | (Masc(1) << i) | (Masc(1) << j),
                    cur, out);
      cur.pop_back();
    }
  }
}

static std::vector<Parejas> emparejamientos(int n, int kmin, int kmax) {
  std::vector<Parejas> todos, r;
  Parejas cur;
  gen_empar_rec(n, kmax, 0, 0, cur, todos);
  for (size_t i = 0; i < todos.size(); ++i)
    if ((int)todos[i].size() >= kmin) r.push_back(todos[i]);
  return r;
}

static Disp bloques_de(const std::vector<Masc>& orden) {
  Disp D;
  for (size_t i = 0; i < orden.size(); ++i) {
    std::vector<int> b;
    for (int x = 0; x < 32; ++x)
      if (orden[i] >> x & 1) b.push_back(x);
    D.push_back(b);
  }
  return D;
}

static std::string texto(const Disp& D) {
  std::string s;
  for (size_t i = 0; i < D.size(); ++i) {
    if (i) s += ' ';
    for (size_t j = 0; j < D[i].size(); ++j) {
      if (j) s += '.';
      s += std::to_string(D[i][j]);
    }
  }
  return s;
}

static std::string texto(const Parejas& p) {
  if (p.empty()) return "-";
  std::string s;
  for (size_t i = 0; i < p.size(); ++i) {
    if (i) s += ' ';
    s += std::to_string(p[i].first) + "." + std::to_string(p[i].second);
  }
  return s;
}

// ---------------------------------------------------------------------
// 2. Buscador lento, con la definición literal
// ---------------------------------------------------------------------

// Recorre toda disposición E de la palabra W con D -> E.
// Poda: un prefijo P de D con |P|+1 <= tamaño actual ya tiene todos sus
// servidores posibles armados. Si ninguno sirve, corta.
// Al completar E revisa D -> E entera con transicion_lit.
// La función f devuelve true para cortar el recorrido.
struct Lento {
  const Palabra* W;
  std::vector<Conj> PD;
  Disp Dfija;
  int g;
  std::vector<Disp> blq;  // bloques de W como listas
  std::vector<int> usado;
  Disp E;
  std::vector<Conj> PE;
  std::function<bool(const Disp&)> f;
  bool cortar;

  bool servido(const Conj& P) const {
    for (size_t j = 0; j < PE.size(); ++j)
      if (sirve_lit(PE[j], P, g)) return true;
    return false;
  }
  void rec() {
    if (cortar) return;
    int tam = (int)PE.back().size();
    for (size_t i = 0; i < PD.size(); ++i)
      if ((int)PD[i].size() + 1 <= tam && !servido(PD[i])) return;
    if ((int)E.size() == (int)W->bl.size()) {
      if (transicion_lit(Dfija, E, g))
        if (f(E)) cortar = true;
      return;
    }
    for (size_t b = 0; b < W->bl.size(); ++b) {
      if (usado[b]) continue;
      usado[b] = 1;
      std::vector<int> bloque;
      for (int x = 0; x < W->n; ++x)
        if (W->bl[b] >> x & 1) bloque.push_back(x);
      E.push_back(bloque);
      Conj nuevo = PE.back();
      for (size_t k = 0; k < bloque.size(); ++k) nuevo.push_back(bloque[k]);
      PE.push_back(nuevo);
      rec();
      PE.pop_back();
      E.pop_back();
      usado[b] = 0;
      if (cortar) return;
    }
  }
  void recorrer(const Disp& D, const Palabra& W_, int g_,
                std::function<bool(const Disp&)> f_) {
    W = &W_;
    Dfija = D;
    PD = prefijos_lit(D);
    g = g_;
    f = f_;
    usado.assign(W_.bl.size(), 0);
    E.clear();
    PE.clear();
    PE.push_back(Conj());
    cortar = false;
    rec();
  }
};

// ¿Tiene D alguna continuación en W? Buscador lento.
static bool viva_lenta(const Disp& D, const Palabra& W, int g) {
  Lento L;
  bool hay = false;
  L.recorrer(D, W, g, [&](const Disp&) {
    hay = true;
    return true;
  });
  return hay;
}

// ¿Hay cadena D -> B -> E? Buscador lento. W1 tiene n letras, W2 n+1.
static bool cadena_lenta(const Disp& D, const Palabra& W1, const Palabra& W2) {
  Lento L;
  bool hay = false;
  int g1 = W1.n - 1, g2 = W2.n - 1;
  L.recorrer(D, W1, g1, [&](const Disp& B) {
    if (viva_lenta(B, W2, g2)) {
      hay = true;
      return true;
    }
    return false;
  });
  return hay;
}

// ---------------------------------------------------------------------
// 3. Buscador rápido, con máscaras
// ---------------------------------------------------------------------

// X <= Y en el orden de Gale. Alcanza con los umbrales que son letras de X.
static inline bool gale(Masc X, Masc Y) {
  Masc m = X;
  while (m) {
    int x = __builtin_ctz(m);
    if (cuenta(X >> x) > cuenta(Y >> x)) return false;
    m &= m - 1;
  }
  return true;
}

static const Masc NOHAY = 0xFFFFFFFFu;

// Prefijos de una disposición, por tamaño. pref[s] = NOHAY si no hay.
struct Prefs {
  int n;
  Masc pref[34];
  void de_orden(const std::vector<Masc>& orden, int n_) {
    n = n_;
    for (int s = 0; s <= n; ++s) pref[s] = NOHAY;
    Masc cur = 0;
    pref[0] = 0;
    for (size_t i = 0; i < orden.size(); ++i) {
      cur |= orden[i];
      pref[cuenta(cur)] = cur;
    }
  }
};

// Paso de X a X2 en la disposición nueva. Revisa los prefijos viejos que
// quedan decididos con ese paso: los de tamaño |X| y, si el bloque es una
// pareja, el de tamaño |X|+1.
static inline bool paso_ok(const Prefs& V, Masc X, Masc X2, Masc gbit) {
  int t = cuenta(X), t2 = cuenta(X2);
  if (t <= V.n && V.pref[t] != NOHAY) {
    Masc P = V.pref[t];
    if (!(gale(P, X) || (t2 == t + 1 && gale(X2, P | gbit)))) return false;
  }
  if (t2 == t + 2 && t + 1 <= V.n && V.pref[t + 1] != NOHAY) {
    Masc P = V.pref[t + 1];
    if (!gale(X2, P | gbit)) return false;
  }
  return true;
}

// Tabla de estados muertos, con sello de época.
struct Tabla {
  std::vector<uint64_t> clave;
  std::vector<uint32_t> sello;
  uint32_t epoca;
  size_t usados, masc;
  Tabla() : epoca(0), usados(0) { redim(1 << 12); }
  void redim(size_t t) {
    clave.assign(t, 0);
    sello.assign(t, 0);
    masc = t - 1;
    usados = 0;
  }
  void limpiar() {
    ++epoca;
    usados = 0;
    if (epoca == 0) {
      std::fill(sello.begin(), sello.end(), 0);
      epoca = 1;
    }
  }
  static inline size_t mezcla(uint64_t k) {
    k ^= k >> 33;
    k *= 0xff51afd7ed558ccdULL;
    k ^= k >> 33;
    k *= 0xc4ceb9fe1a85ec53ULL;
    k ^= k >> 33;
    return (size_t)k;
  }
  bool esta(uint64_t k) const {
    size_t i = mezcla(k) & masc;
    while (sello[i] == epoca) {
      if (clave[i] == k) return true;
      i = (i + 1) & masc;
    }
    return false;
  }
  void poner(uint64_t k) {
    if (usados * 2 >= clave.size()) crecer();
    size_t i = mezcla(k) & masc;
    while (sello[i] == epoca) {
      if (clave[i] == k) return;
      i = (i + 1) & masc;
    }
    sello[i] = epoca;
    clave[i] = k;
    ++usados;
  }
  void crecer() {
    std::vector<uint64_t> viejas;
    for (size_t i = 0; i < clave.size(); ++i)
      if (sello[i] == epoca) viejas.push_back(clave[i]);
    size_t t = clave.size() * 2;
    clave.assign(t, 0);
    sello.assign(t, 0);
    masc = t - 1;
    usados = 0;
    epoca = 1;
    for (size_t i = 0; i < viejas.size(); ++i) poner(viejas[i]);
  }
};

// Un paso: ¿tiene D (dada por sus prefijos) una continuación en W?
// Estado: el prefijo Y ya armado de la disposición nueva.
struct UnPaso {
  const Palabra* W;
  Prefs V;
  Masc gbit, lleno;
  Tabla muertos;
  std::vector<Masc> camino;  // bloques elegidos, al revés
  long long nodos;
  bool rec(Masc Y) {
    if (Y == lleno) return true;
    ++nodos;
    if (muertos.esta(Y)) return false;
    for (size_t i = 0; i < W->bl.size(); ++i) {
      Masc e = W->bl[i];
      if (e & Y) continue;
      if (!paso_ok(V, Y, Y | e, gbit)) continue;
      if (rec(Y | e)) {
        camino.push_back(e);
        return true;
      }
    }
    muertos.poner(Y);
    return false;
  }
  bool viva(const Prefs& V_, const Palabra& W_) {
    W = &W_;
    V = V_;
    gbit = Masc(1) << (W_.n - 1);
    lleno = (W_.n >= 32) ? 0xFFFFFFFFu : ((Masc(1) << W_.n) - 1);
    muertos.limpiar();
    camino.clear();
    nodos = 0;
    return rec(0);
  }
  std::vector<Masc> orden() const {
    return std::vector<Masc>(camino.rbegin(), camino.rend());
  }
};

// Recorre todas las continuaciones de D en W. Llama a f con el orden de
// bloques. f devuelve true para cortar. Usa la tabla de muertos de UnPaso
// solo como poda: un estado sin ninguna continuación no se vuelve a abrir.
struct Todas {
  const Palabra* W;
  Prefs V;
  Masc gbit, lleno;
  std::vector<Masc> orden;
  std::function<bool(const std::vector<Masc>&)> f;
  bool cortar;
  Tabla muertos;
  // devuelve true si desde Y hubo al menos una continuación completa
  bool rec(Masc Y) {
    if (Y == lleno) {
      if (f(orden)) cortar = true;
      return true;
    }
    if (muertos.esta(Y)) return false;
    bool alguna = false;
    for (size_t i = 0; i < W->bl.size() && !cortar; ++i) {
      Masc e = W->bl[i];
      if (e & Y) continue;
      if (!paso_ok(V, Y, Y | e, gbit)) continue;
      orden.push_back(e);
      if (rec(Y | e)) alguna = true;
      orden.pop_back();
    }
    if (!alguna && !cortar) muertos.poner(Y);
    return alguna;
  }
  void recorrer(const Prefs& V_, const Palabra& W_,
                std::function<bool(const std::vector<Masc>&)> f_) {
    W = &W_;
    V = V_;
    gbit = Masc(1) << (W_.n - 1);
    lleno = (W_.n >= 32) ? 0xFFFFFFFFu : ((Masc(1) << W_.n) - 1);
    f = f_;
    cortar = false;
    orden.clear();
    muertos.limpiar();
    rec(0);
  }
};

// Dos pasos: ¿hay B de W1 y E de W2 con L -> B -> E?
// L está dada por sus prefijos. W1 tiene n letras y W2 tiene n+1.
//
// Estado: (X, Y), con X prefijo de B e Y prefijo de E.
// Tipos, según d = |Y| - |X|:
//   d = 0   X espera servidor. Lo sirve Y por (i), o el prefijo siguiente
//           de E por (ii) si tiene una letra más. Se extiende E.
//   d = 1   X y los anteriores ya están servidos. Se extiende B.
//   d = 2   Igual, y E no tiene prefijo de tamaño |X|+1. Se extiende B.
//           Un bloque suelto nuevo de B pide Y <= X2 + g por (ii).
//   d = -1  X espera servidor y E no llegó. Se extiende E.
//           Una pareja nueva de E pide Y2 <= X + g por (ii).
// Si X es toda la palabra, hay cadena: el total siempre tiene servidor.
struct DosPasos {
  const Palabra* W1;
  const Palabra* W2;
  Prefs L;
  Masc g1, g2, lleno1;
  Tabla muertos;
  std::vector<Masc> camB, camE;  // al revés
  std::vector<Masc> blB, blE;    // bloques, en el orden en que se prueban
  long long nodos;

  bool rec(Masc X, Masc Y) {
    if (X == lleno1) return true;
    ++nodos;
    uint64_t k = (uint64_t)X | ((uint64_t)Y << 32);
    if (muertos.esta(k)) return false;
    int d = cuenta(Y) - cuenta(X);
    if (d == 0) {
      bool ya = gale(X, Y);
      for (size_t i = 0; i < blE.size(); ++i) {
        Masc e = blE[i];
        if (e & Y) continue;
        Masc Y2 = Y | e;
        if (cuenta(e) == 1) {
          if (!(ya || gale(Y2, X | g2))) continue;
        } else {
          if (!ya) continue;
        }
        if (rec(X, Y2)) {
          camE.push_back(e);
          return true;
        }
      }
    } else if (d == 1) {
      for (size_t i = 0; i < blB.size(); ++i) {
        Masc b = blB[i];
        if (b & X) continue;
        Masc X2 = X | b;
        if (!paso_ok(L, X, X2, g1)) continue;
        if (rec(X2, Y)) {
          camB.push_back(b);
          return true;
        }
      }
    } else if (d == 2) {
      for (size_t i = 0; i < blB.size(); ++i) {
        Masc b = blB[i];
        if (b & X) continue;
        Masc X2 = X | b;
        if (!paso_ok(L, X, X2, g1)) continue;
        if (cuenta(b) == 1 && !gale(Y, X2 | g2)) continue;
        if (rec(X2, Y)) {
          camB.push_back(b);
          return true;
        }
      }
    } else {  // d == -1
      for (size_t i = 0; i < blE.size(); ++i) {
        Masc e = blE[i];
        if (e & Y) continue;
        Masc Y2 = Y | e;
        if (cuenta(e) == 2 && !gale(Y2, X | g2)) continue;
        if (rec(X, Y2)) {
          camE.push_back(e);
          return true;
        }
      }
    }
    muertos.poner(k);
    return false;
  }

  // guia: orden de bloques de L. Si se da, los bloques de B y de E se
  // prueban siguiendo el orden de L. Solo cambia el orden de la búsqueda.
  bool buscar(const Prefs& L_, const Palabra& W1_, const Palabra& W2_,
              const std::vector<Masc>* guia = 0) {
    W1 = &W1_;
    W2 = &W2_;
    L = L_;
    blB = W1_.bl;
    blE = W2_.bl;
    if (guia) {
      int pos[32];
      for (int x = 0; x < 32; ++x) pos[x] = 100 + x;
      for (size_t i = 0; i < guia->size(); ++i)
        for (int x = 0; x < 32; ++x)
          if ((*guia)[i] >> x & 1) pos[x] = (int)i;
      auto clave = [&](Masc b) {
        int k = 1000;
        for (int x = 0; x < 32; ++x)
          if (b >> x & 1) k = std::min(k, pos[x]);
        return k;
      };
      std::stable_sort(blB.begin(), blB.end(),
                       [&](Masc a, Masc b) { return clave(a) < clave(b); });
      std::stable_sort(blE.begin(), blE.end(),
                       [&](Masc a, Masc b) { return clave(a) < clave(b); });
    }
    g1 = Masc(1) << (W1_.n - 1);
    g2 = Masc(1) << (W2_.n - 1);
    lleno1 = (Masc(1) << W1_.n) - 1;
    muertos.limpiar();
    camB.clear();
    camE.clear();
    nodos = 0;
    return rec(0, 0);
  }
  // Órdenes completos de B y de E de la cadena hallada.
  std::vector<Masc> ordenB() const {
    return std::vector<Masc>(camB.rbegin(), camB.rend());
  }
  std::vector<Masc> ordenE() const {
    std::vector<Masc> r(camE.rbegin(), camE.rend());
    Masc Y = 0;
    for (size_t i = 0; i < r.size(); ++i) Y |= r[i];
    for (size_t i = 0; i < W2->bl.size(); ++i)
      if (!(W2->bl[i] & Y)) r.push_back(W2->bl[i]);
    return r;
  }
};

// Revisión literal de una cadena L -> B -> E.
// L es disposición de la palabra W0 (n-1 letras), B de W1, E de W2.
static bool cadena_lit(const Disp& L, const Disp& B, const Disp& E,
                       const Palabra& W1, const Palabra& W2) {
  if (!es_disposicion(B, W1.n, W1.par)) return false;
  if (!es_disposicion(E, W2.n, W2.par)) return false;
  if (!transicion_lit(L, B, W1.n - 1)) return false;
  if (!transicion_lit(B, E, W2.n - 1)) return false;
  return true;
}

// La lista ordenada L_S de la nota, como orden de bloques.
// W_{c-2} tiene las letras 0..c-3 y la sola pareja {p,q}.
// S es un subconjunto de {0..p-1}. ordS da el orden de S; si está vacío,
// S va en orden creciente.
static std::vector<Masc> lista_ordenada(int c, int p, int q, Masc S,
                                        const std::vector<int>* ordS = 0) {
  std::vector<Masc> r;
  if (ordS) {
    for (size_t i = 0; i < ordS->size(); ++i) r.push_back(Masc(1) << (*ordS)[i]);
  } else {
    for (int x = 0; x < p; ++x)
      if (S >> x & 1) r.push_back(Masc(1) << x);
  }
  r.push_back((Masc(1) << p) | (Masc(1) << q));
  for (int x = 0; x <= c - 3; ++x) {
    if (x == p || x == q) continue;
    if (S >> x & 1) continue;
    r.push_back(Masc(1) << x);
  }
  return r;
}
