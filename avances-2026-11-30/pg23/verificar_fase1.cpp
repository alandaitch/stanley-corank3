// verificar_fase1.cpp
// Verificador independiente de la fase 1 sobre PG(2,3).
// No usa código del buscador.
//
// Uso:
//   verificar_fase1 <directorio fN> <N> <archivo log>
// Compilación:
//   c++ -std=c++17 -O3 -o verificar_fase1 verificar_fase1.cpp
//
// Controles:
//   1. Grupo G por matrices sobre GF(3).
//      Cada elemento conserva las rectas. G es cerrado por composición.
//      Una vuelta atrás propia busca todos los automorfismos.
//   2. Registros: permutación, mínimo de su órbita, distintos, total N!/|G|.
//   3. Registros con tipo: pila válida y dominancia entre cortes.
//   4. Registros sin tipo: mismo conjunto que las fallas.
//   5. Errores sembrados en memoria: cada uno debe quedar detectado.

#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <unordered_set>
#include <utility>
#include <vector>

using namespace std;

// Una permutación guarda la imagen de cada punto.
typedef array<uint8_t, 16> Perm;

static const uint32_t SIN_TIPO = 0xFFFFFFFFu;

// =====================================================================
// Geometría
// =====================================================================

static int N = 0;                // Cantidad de puntos restringidos.
static uint16_t TODOS = 0;       // Máscara con los N puntos.
static int COORD[13][3];         // Coordenadas de los 13 puntos.
static vector<uint16_t> RECTAS;  // Rectas restringidas, ordenadas.
static bool COL[13][13][13];     // Ternas colineales restringidas.

static inline int cuenta(uint32_t m) { return __builtin_popcount(m); }

// Escribí una máscara como lista de puntos.
static string textoMascara(uint32_t m) {
  string s = "{";
  bool primero = true;
  for (int x = 0; x < 32; ++x) {
    if (!(m >> x & 1)) continue;
    if (!primero) s += ",";
    s += to_string(x);
    primero = false;
  }
  return s + "}";
}

// Devolvé el índice del punto de una terna no nula.
// La terna se normaliza: la primera coordenada no nula vale 1.
static int indicePunto(int a, int b, int c) {
  int v[3] = {((a % 3) + 3) % 3, ((b % 3) + 3) % 3, ((c % 3) + 3) % 3};
  int p = 0;
  while (p < 3 && v[p] == 0) ++p;
  if (p == 3) return -1;
  // En GF(3) cada elemento no nulo es su propio inverso.
  int inv = v[p];
  for (int i = 0; i < 3; ++i) v[i] = (v[i] * inv) % 3;
  for (int i = 0; i < 13; ++i)
    if (COORD[i][0] == v[0] && COORD[i][1] == v[1] && COORD[i][2] == v[2]) return i;
  return -1;
}

// Indicá si Q cabe en una recta o tiene a lo sumo 2 puntos.
static bool colineal(uint16_t Q) {
  if (cuenta(Q) <= 2) return true;
  for (uint16_t r : RECTAS)
    if ((Q & ~r) == 0) return true;
  return false;
}

// Armá los puntos, las rectas y las ternas colineales.
// Devolvé un texto vacío si los controles de PG(2,3) pasan.
static string armarGeometria(vector<uint16_t>& rectasPG) {
  int n = 0;
  for (int a = 0; a < 3; ++a)
    for (int b = 0; b < 3; ++b)
      for (int c = 0; c < 3; ++c) {
        int v[3] = {a, b, c};
        int p = 0;
        while (p < 3 && v[p] == 0) ++p;
        if (p == 3 || v[p] != 1) continue;
        COORD[n][0] = a;
        COORD[n][1] = b;
        COORD[n][2] = c;
        ++n;
      }
  if (n != 13) return "la enumeración no da 13 puntos";
  // Cada terna normalizada u define la recta u·x = 0.
  for (int u = 0; u < 13; ++u) {
    uint16_t m = 0;
    for (int x = 0; x < 13; ++x) {
      int s = COORD[u][0] * COORD[x][0] + COORD[u][1] * COORD[x][1] +
              COORD[u][2] * COORD[x][2];
      if (s % 3 == 0) m |= (uint16_t)(1u << x);
    }
    rectasPG.push_back(m);
  }
  // Controlá los axiomas en PG(2,3).
  for (uint16_t r : rectasPG)
    if (cuenta(r) != 4) return "una recta no tiene 4 puntos";
  for (int a = 0; a < 13; ++a)
    for (int b = a + 1; b < 13; ++b) {
      int k = 0;
      for (uint16_t r : rectasPG)
        if ((r >> a & 1) && (r >> b & 1)) ++k;
      if (k != 1) return "dos puntos no están en una sola recta";
    }
  // Restringí las rectas a los N puntos. Guardá las de 2 puntos o más.
  for (uint16_t m : rectasPG) {
    uint16_t r = m & TODOS;
    if (cuenta(r) >= 2) RECTAS.push_back(r);
  }
  sort(RECTAS.begin(), RECTAS.end());
  RECTAS.erase(unique(RECTAS.begin(), RECTAS.end()), RECTAS.end());
  // Marcá las ternas colineales en todos los órdenes.
  memset(COL, 0, sizeof(COL));
  for (int a = 0; a < N; ++a)
    for (int b = 0; b < N; ++b)
      for (int c = 0; c < N; ++c) {
        if (a == b || a == c || b == c) continue;
        uint16_t t = (uint16_t)((1u << a) | (1u << b) | (1u << c));
        for (uint16_t r : RECTAS)
          if ((t & ~r) == 0) {
            COL[a][b][c] = true;
            break;
          }
      }
  return "";
}

// =====================================================================
// Grupo
// =====================================================================

// Codificá una sucesión de N puntos en 64 bits.
// El orden numérico de las claves es el orden lexicográfico.
static inline uint64_t clave(const uint8_t* s) {
  uint64_t k = 0;
  for (int i = 0; i < N; ++i) k = (k << 4) | (uint64_t)(s[i] & 15);
  return k;
}

// Codificá una permutación de los 13 puntos.
static inline uint64_t clave13(const int* p) {
  uint64_t k = 0;
  for (int i = 0; i < 13; ++i) k = (k << 4) | (uint64_t)p[i];
  return k;
}

static string textoOrden(const uint8_t* s) {
  string t;
  for (int i = 0; i < N; ++i) {
    if (i) t += ' ';
    t += to_string((int)s[i]);
  }
  return t;
}

static string textoClave(uint64_t k) {
  uint8_t s[16];
  for (int i = N - 1; i >= 0; --i) {
    s[i] = (uint8_t)(k & 15);
    k >>= 4;
  }
  return textoOrden(s);
}

struct InfoGrupo {
  int matrices = 0;       // Matrices invertibles sobre GF(3).
  int proyectivas = 0;    // Permutaciones distintas de los 13 puntos.
  bool fiel = true;       // Las restricciones a 0..N-1 son distintas.
};

// Calculá G con las matrices 3x3 invertibles sobre GF(3).
// Las matrices proporcionales dan la misma permutación.
// Guardá solo las que fijan como conjunto los puntos quitados.
static vector<Perm> grupoPorMatrices(InfoGrupo& info) {
  vector<Perm> G;
  unordered_set<uint64_t> todas, restringidas;
  for (int codigo = 0; codigo < 19683; ++codigo) {
    int M[3][3];
    int t = codigo;
    for (int i = 0; i < 3; ++i)
      for (int j = 0; j < 3; ++j) {
        M[i][j] = t % 3;
        t /= 3;
      }
    int det = M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) -
              M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0]) +
              M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
    if (((det % 3) + 3) % 3 == 0) continue;
    ++info.matrices;
    int img[13];
    for (int x = 0; x < 13; ++x) {
      int y[3];
      for (int i = 0; i < 3; ++i)
        y[i] = M[i][0] * COORD[x][0] + M[i][1] * COORD[x][1] + M[i][2] * COORD[x][2];
      img[x] = indicePunto(y[0], y[1], y[2]);
    }
    // Descartá la matriz si repite una permutación ya vista.
    if (!todas.insert(clave13(img)).second) continue;
    bool fija = true;
    for (int x = N; x < 13; ++x)
      if (img[x] < N) fija = false;
    if (!fija) continue;
    Perm p{};
    for (int x = 0; x < N; ++x) p[x] = (uint8_t)img[x];
    if (!restringidas.insert(clave(p.data())).second) info.fiel = false;
    G.push_back(p);
  }
  info.proyectivas = (int)todas.size();
  return G;
}

// Indicá si g es una biyección de 0..N-1.
static bool esBiyeccion(const Perm& g) {
  uint32_t m = 0;
  for (int x = 0; x < N; ++x) {
    if (g[x] >= N) return false;
    m |= 1u << g[x];
  }
  return m == TODOS;
}

// Indicá si g lleva cada recta restringida a una recta restringida.
static bool conservaRectas(const Perm& g) {
  if (!esBiyeccion(g)) return false;
  for (uint16_t r : RECTAS) {
    uint16_t im = 0;
    for (int x = 0; x < N; ++x)
      if (r >> x & 1) im |= (uint16_t)(1u << g[x]);
    if (!binary_search(RECTAS.begin(), RECTAS.end(), im)) return false;
  }
  return true;
}

// Indicá si el conjunto contiene la identidad y es cerrado por composición.
static bool esCerrado(const vector<Perm>& G, string& detalle) {
  unordered_set<uint64_t> S;
  S.reserve(G.size() * 2 + 1);
  for (const Perm& g : G) S.insert(clave(g.data()));
  if (S.size() != G.size()) {
    detalle = "hay permutaciones repetidas";
    return false;
  }
  Perm id{};
  for (int x = 0; x < N; ++x) id[x] = (uint8_t)x;
  if (!S.count(clave(id.data()))) {
    detalle = "falta la identidad";
    return false;
  }
  Perm c{};
  for (size_t i = 0; i < G.size(); ++i)
    for (size_t j = 0; j < G.size(); ++j) {
      for (int x = 0; x < N; ++x) c[x] = G[i][G[j][x] & 15];
      if (!S.count(clave(c.data()))) {
        detalle = "la composición de los elementos " + to_string(i) + " y " +
                  to_string(j) + " no está en el conjunto";
        return false;
      }
    }
  detalle = "";
  return true;
}

// Buscá por vuelta atrás las biyecciones que conservan las ternas colineales.
// Cada paso exige la misma colinealidad en las ternas ya asignadas.
static long long NODOS_VA = 0;
static void vueltaAtras(int k, Perm& f, uint32_t usados, vector<Perm>& res) {
  ++NODOS_VA;
  if (k == N) {
    res.push_back(f);
    return;
  }
  for (int v = 0; v < N; ++v) {
    if (usados >> v & 1) continue;
    bool ok = true;
    for (int a = 0; a < k && ok; ++a)
      for (int b = a + 1; b < k; ++b)
        if (COL[a][b][k] != COL[f[a]][f[b]][v]) {
          ok = false;
          break;
        }
    if (!ok) continue;
    f[k] = (uint8_t)v;
    vueltaAtras(k + 1, f, usados | (1u << v), res);
  }
}

// =====================================================================
// Tipos y dominancia
// =====================================================================

struct Etapa {
  int centro = -1;
  vector<uint16_t> clases;
};

struct Corte {
  uint16_t L, U;
};

struct Tipo {
  vector<Etapa> etapas;
  bool formatoOk = false;
  bool valido = false;
  string motivo;
  vector<vector<Corte>> cortes;  // Cortes de cada etapa.
  long long usos = 0;
};

// Calculá las partes no vacías (R ∩ Q) − {c}, una por recta R que pasa por c.
static vector<uint16_t> partesPorCentro(uint16_t Q, int c) {
  vector<uint16_t> partes;
  uint16_t resto = (uint16_t)(Q & ~(1u << c));
  for (uint16_t r : RECTAS) {
    if (!(r >> c & 1)) continue;
    uint16_t p = (uint16_t)(r & resto);
    if (p) partes.push_back(p);
  }
  return partes;
}

// Validá la pila de un tipo y calculá sus cortes.
// Devolvé false y el motivo si la pila no es válida.
static bool validarPila(const vector<Etapa>& etapas, string& motivo,
                        vector<vector<Corte>>& cortes) {
  cortes.clear();
  uint16_t Q = TODOS;
  for (size_t t = 0; t < etapas.size(); ++t) {
    const Etapa& e = etapas[t];
    string pre = "etapa " + to_string(t) + ": ";
    int c = e.centro;
    if (c < 0 || c >= N) {
      motivo = pre + "centro fuera de rango";
      return false;
    }
    if (!(Q >> c & 1)) {
      motivo = pre + "centro " + to_string(c) + " fuera de Q";
      return false;
    }
    if (colineal(Q)) {
      motivo = pre + "Q colineal";
      return false;
    }
    vector<uint16_t> partes = partesPorCentro(Q, c);
    if (e.clases.size() != partes.size()) {
      motivo = pre + to_string(e.clases.size()) + " clases y " + to_string(partes.size()) +
               " partes";
      return false;
    }
    // Exigí que cada clase sea una parte distinta.
    uint32_t usadas = 0;
    for (uint16_t cl : e.clases) {
      int idx = -1;
      for (size_t i = 0; i < partes.size(); ++i)
        if (partes[i] == cl) idx = (int)i;
      if (idx < 0) {
        motivo = pre + "la clase " + textoMascara(cl) + " no es una parte";
        return false;
      }
      if (usadas >> idx & 1) {
        motivo = pre + "la clase " + textoMascara(cl) + " está repetida";
        return false;
      }
      usadas |= 1u << idx;
    }
    // Armá los cortes (L_i, U_i) para i = 1..d-1.
    uint16_t resto = (uint16_t)(Q & ~(1u << c));
    vector<Corte> cs;
    uint16_t L = 0;
    for (size_t i = 0; i + 1 < e.clases.size(); ++i) {
      L |= e.clases[i];
      cs.push_back({L, (uint16_t)(resto & ~L)});
    }
    cortes.push_back(cs);
    Q = resto;
  }
  if (!colineal(Q)) {
    motivo = "Q final " + textoMascara(Q) + " no colineal";
    return false;
  }
  motivo = "";
  return true;
}

// Indicá si B está dominado por A. pref[k] es el conjunto {s_0..s_k}.
static inline bool dominado(uint16_t B, uint16_t A, const uint16_t* pref) {
  for (int k = 0; k < N; ++k)
    if (cuenta(B & pref[k]) > cuenta(A & pref[k])) return false;
  return true;
}

static long long COMPARACIONES = 0;

// Controlá la dominancia entre etapas vecinas para el orden s.
// Si falla, devolvé la etapa y el corte sin cobertura.
static bool dominanciaOk(const vector<vector<Corte>>& cortes, const uint8_t* s,
                         int& etapaMala, int& corteMalo) {
  uint16_t pref[16];
  uint16_t m = 0;
  for (int k = 0; k < N; ++k) {
    m |= (uint16_t)(1u << s[k]);
    pref[k] = m;
  }
  for (size_t t = 1; t < cortes.size(); ++t) {
    for (size_t i = 0; i < cortes[t].size(); ++i) {
      const Corte& c2 = cortes[t][i];
      bool hay = false;
      for (const Corte& c1 : cortes[t - 1]) {
        ++COMPARACIONES;
        if (dominado(c2.L, c1.L, pref) && dominado(c2.U, c1.U, pref)) {
          hay = true;
          break;
        }
      }
      if (!hay) {
        etapaMala = (int)t;
        corteMalo = (int)i;
        return false;
      }
    }
  }
  return true;
}

// Explicá por qué un corte queda sin cobertura en la etapa anterior.
// Para cada corte anterior, nombrá el primer prefijo donde falla la cuenta.
static string testigoDominancia(const Corte& c2, const vector<Corte>& previos,
                                const uint8_t* s) {
  uint16_t pref[16];
  uint16_t m = 0;
  for (int k = 0; k < N; ++k) {
    m |= (uint16_t)(1u << s[k]);
    pref[k] = m;
  }
  string t;
  for (const Corte& c1 : previos) {
    string p = "contra L=" + textoMascara(c1.L) + " U=" + textoMascara(c1.U) + ": ";
    int k = 0;
    while (k < N && cuenta(c2.L & pref[k]) <= cuenta(c1.L & pref[k])) ++k;
    if (k < N) {
      p += "L falla en el prefijo de largo " + to_string(k + 1) + " (" +
           to_string(cuenta(c2.L & pref[k])) + " > " + to_string(cuenta(c1.L & pref[k])) + ")";
    } else {
      k = 0;
      while (k < N && cuenta(c2.U & pref[k]) <= cuenta(c1.U & pref[k])) ++k;
      if (k < N)
        p += "U falla en el prefijo de largo " + to_string(k + 1) + " (" +
             to_string(cuenta(c2.U & pref[k])) + " > " + to_string(cuenta(c1.U & pref[k])) + ")";
      else
        p += "cubre";
    }
    t += (t.empty() ? "" : "; ") + p;
  }
  return t;
}

// Controlá la dominancia con una segunda implementación.
// Usá listas de puntos y rangos. No uses los cortes precalculados.
// Requiere una pila válida.
static bool dominanciaIngenua(const vector<Etapa>& etapas, const uint8_t* s) {
  int rango[16];
  for (int k = 0; k < N; ++k) rango[s[k]] = k;
  typedef pair<vector<int>, vector<int>> CorteLista;
  vector<vector<CorteLista>> cortes;
  vector<int> Q;
  for (int x = 0; x < N; ++x) Q.push_back(x);
  for (const Etapa& e : etapas) {
    vector<int> resto;
    for (int x : Q)
      if (x != e.centro) resto.push_back(x);
    vector<CorteLista> cs;
    vector<int> L;
    for (size_t i = 0; i + 1 < e.clases.size(); ++i) {
      for (int x = 0; x < 16; ++x)
        if (e.clases[i] >> x & 1) L.push_back(x);
      vector<int> U;
      for (int x : resto)
        if (find(L.begin(), L.end(), x) == L.end()) U.push_back(x);
      cs.push_back({L, U});
    }
    cortes.push_back(cs);
    Q = resto;
  }
  auto dom = [&](const vector<int>& B, const vector<int>& A) {
    for (int k = 0; k < N; ++k) {
      int cb = 0, ca = 0;
      for (int x : B)
        if (rango[x] <= k) ++cb;
      for (int x : A)
        if (rango[x] <= k) ++ca;
      if (cb > ca) return false;
    }
    return true;
  };
  for (size_t t = 1; t < cortes.size(); ++t)
    for (const CorteLista& c2 : cortes[t]) {
      bool hay = false;
      for (const CorteLista& c1 : cortes[t - 1])
        if (dom(c2.first, c1.first) && dom(c2.second, c1.second)) {
          hay = true;
          break;
        }
      if (!hay) return false;
    }
  return true;
}

// =====================================================================
// Registros
// =====================================================================

// Indicá si s es una permutación de 0..N-1.
static bool esPermutacion(const uint8_t* s) {
  uint32_t m = 0;
  for (int i = 0; i < N; ++i) {
    if (s[i] >= N) return false;
    if (m >> s[i] & 1) return false;
    m |= 1u << s[i];
  }
  return m == TODOS;
}

// Indicá si s es el menor de su órbita en orden lexicográfico.
// Si no lo es, guardá el índice de un g con g(s) < s.
static bool esMinimo(const uint8_t* s, const vector<Perm>& G, size_t& testigo) {
  for (size_t gi = 0; gi < G.size(); ++gi) {
    const uint8_t* g = G[gi].data();
    for (int i = 0; i < N; ++i) {
      uint8_t a = g[s[i]];
      if (a != s[i]) {
        if (a < s[i]) {
          testigo = gi;
          return false;
        }
        break;
      }
    }
  }
  return true;
}

enum Estado { APROBADO, NO_PERMUTACION, INDICE_FUERA, TIPO_INVALIDO, FALLA_DOMINANCIA };

// Revisá un registro con tipo: orden, índice, pila y dominancia.
static Estado revisarConTipo(const uint8_t* s, uint32_t ti, const vector<Tipo>& tipos,
                             int& etapaMala, int& corteMalo) {
  if (!esPermutacion(s)) return NO_PERMUTACION;
  if (ti >= tipos.size()) return INDICE_FUERA;
  const Tipo& t = tipos[ti];
  if (!t.formatoOk || !t.valido) return TIPO_INVALIDO;
  if (!dominanciaOk(t.cortes, s, etapaMala, corteMalo)) return FALLA_DOMINANCIA;
  return APROBADO;
}

struct Conteo {
  size_t total = 0, distintos = 0;
  vector<uint64_t> repetidos;  // Primeros ejemplos.
};

// Contá elementos y elementos distintos.
static Conteo contar(vector<uint64_t> v) {
  Conteo c;
  c.total = v.size();
  sort(v.begin(), v.end());
  for (size_t i = 0; i < v.size(); ++i) {
    if (i > 0 && v[i] == v[i - 1]) {
      if (c.repetidos.size() < 10) c.repetidos.push_back(v[i]);
      continue;
    }
    ++c.distintos;
  }
  return c;
}

struct Comparacion {
  size_t a = 0, b = 0, aDist = 0, bDist = 0, soloA = 0, soloB = 0;
  vector<uint64_t> ejA, ejB;  // Primeros ejemplos de cada diferencia.
  bool iguales() const { return soloA == 0 && soloB == 0; }
};

// Compará dos conjuntos de claves.
static Comparacion comparar(vector<uint64_t> A, vector<uint64_t> B) {
  Comparacion c;
  c.a = A.size();
  c.b = B.size();
  sort(A.begin(), A.end());
  A.erase(unique(A.begin(), A.end()), A.end());
  sort(B.begin(), B.end());
  B.erase(unique(B.begin(), B.end()), B.end());
  c.aDist = A.size();
  c.bDist = B.size();
  size_t i = 0, j = 0;
  while (i < A.size() || j < B.size()) {
    if (j == B.size() || (i < A.size() && A[i] < B[j])) {
      ++c.soloA;
      if (c.ejA.size() < 10) c.ejA.push_back(A[i]);
      ++i;
    } else if (i == A.size() || B[j] < A[i]) {
      ++c.soloB;
      if (c.ejB.size() < 10) c.ejB.push_back(B[j]);
      ++j;
    } else {
      ++i;
      ++j;
    }
  }
  return c;
}

// =====================================================================
// Lectura de archivos
// =====================================================================

struct Parte {
  int k = 0;
  bool idxOk = false, tiposOk = false, fallasOk = false;
  vector<uint8_t> datos;  // Contenido de pk.idx.
  size_t registros = 0;
  string cabecera;
  bool cabeceraOk = false;
  long long cabN = -1, cabAut = -1, cabReps = -1, cabTipos = -1;
  vector<Tipo> tipos;
  vector<uint64_t> fallas;  // Claves de los órdenes de pk.fallas.
  long long lineasFallas = 0, fallasMalFormadas = 0, fallasNoPermutacion = 0;
  vector<string> ejFallasMal;
};

static bool leerArchivo(const string& ruta, string& contenido) {
  ifstream f(ruta, ios::binary);
  if (!f) return false;
  ostringstream ss;
  ss << f.rdbuf();
  contenido = ss.str();
  return true;
}

// Leé una línea de tipo: K, y por etapa el centro, d y d máscaras.
static bool parsearTipo(const string& linea, vector<Etapa>& etapas) {
  vector<long> v;
  const char* p = linea.c_str();
  while (true) {
    while (*p == ' ' || *p == '\t' || *p == '\r') ++p;
    if (!*p) break;
    char* fin = nullptr;
    long x = strtol(p, &fin, 10);
    if (fin == p) return false;
    v.push_back(x);
    p = fin;
  }
  if (v.empty()) return false;
  size_t i = 0;
  long K = v[i++];
  if (K < 0 || K > 16) return false;
  for (long t = 0; t < K; ++t) {
    if (i + 2 > v.size()) return false;
    Etapa e;
    e.centro = (int)v[i++];
    long d = v[i++];
    if (d < 0 || d > 16 || i + (size_t)d > v.size()) return false;
    for (long j = 0; j < d; ++j) {
      long m = v[i++];
      if (m < 0 || m > 0xFFFF) return false;
      e.clases.push_back((uint16_t)m);
    }
    etapas.push_back(e);
  }
  return i == v.size();
}

// Leé una línea de fallas: N n orden s_0 ... s_{N-1} exhaustiva nodos X.
static bool parsearFalla(const string& linea, uint8_t* s) {
  istringstream in(linea);
  string a, b, c, d;
  long n = -1;
  in >> a >> n >> b;
  if (!in || a != "N" || n != N || b != "orden") return false;
  for (int i = 0; i < N; ++i) {
    long x = -1;
    in >> x;
    if (!in || x < 0 || x > 255) return false;
    s[i] = (uint8_t)x;
  }
  long X = -1;
  in >> c >> d >> X;
  if (!in || c != "exhaustiva" || d != "nodos" || X < 0) return false;
  string resto;
  if (in >> resto) return false;
  return true;
}

static void leerParte(const string& dir, int k, Parte& P) {
  P.k = k;
  string base = dir + "/p" + to_string(k);
  // Leé pk.idx.
  string bin;
  if (leerArchivo(base + ".idx", bin) && bin.size() % (size_t)(N + 4) == 0) {
    P.datos.assign(bin.begin(), bin.end());
    P.registros = bin.size() / (size_t)(N + 4);
    P.idxOk = true;
  }
  // Leé pk.tipos.
  string txt;
  if (leerArchivo(base + ".tipos", txt)) {
    P.tiposOk = true;
    istringstream in(txt);
    string linea;
    getline(in, linea);
    P.cabecera = linea;
    istringstream h(linea);
    string a, b, c, d, resto;
    h >> a >> P.cabN >> b >> P.cabAut >> c >> P.cabReps >> d >> P.cabTipos;
    P.cabeceraOk = (bool)h && a == "N" && b == "aut" && c == "reps" && d == "tipos" &&
                   !(h >> resto);
    while (getline(in, linea)) {
      Tipo t;
      t.formatoOk = parsearTipo(linea, t.etapas);
      if (t.formatoOk)
        t.valido = validarPila(t.etapas, t.motivo, t.cortes);
      else
        t.motivo = "formato ilegible";
      P.tipos.push_back(std::move(t));
    }
  }
  // Leé pk.fallas.
  string fal;
  if (leerArchivo(base + ".fallas", fal)) {
    P.fallasOk = true;
    istringstream in(fal);
    string linea;
    uint8_t s[16];
    while (getline(in, linea)) {
      ++P.lineasFallas;
      if (!parsearFalla(linea, s)) {
        ++P.fallasMalFormadas;
        if (P.ejFallasMal.size() < 5) P.ejFallasMal.push_back(linea.substr(0, 120));
        continue;
      }
      if (!esPermutacion(s)) ++P.fallasNoPermutacion;
      P.fallas.push_back(clave(s));
    }
  }
}

// =====================================================================
// Informe
// =====================================================================

static ofstream LOG;

// Escribí una línea en el log y en la salida de errores.
static void linea(const string& s) {
  LOG << s << '\n';
  LOG.flush();
  cerr << s << '\n';
}

static string siNo(bool b) { return b ? "sí" : "no"; }

static string fecha() {
  time_t t = time(nullptr);
  char b[64];
  strftime(b, sizeof b, "%Y-%m-%d %H:%M:%S", localtime(&t));
  return b;
}

struct Categoria {
  string nombre;
  long long cantidad = 0;
  vector<string> ejemplos;
  explicit Categoria(const string& n) : nombre(n) {}
};

static void anotar(Categoria& c, const string& ejemplo) {
  ++c.cantidad;
  if (c.ejemplos.size() < 10) c.ejemplos.push_back(ejemplo);
}

struct Prueba {
  string nombre;
  bool detectado;
  string detalle;
};

static double segundos(chrono::steady_clock::time_point t0) {
  return chrono::duration<double>(chrono::steady_clock::now() - t0).count();
}

static string fijo(double x, int dec) {
  char b[64];
  snprintf(b, sizeof b, "%.*f", dec, x);
  return b;
}

// =====================================================================
// Programa principal
// =====================================================================

int main(int argc, char** argv) {
  auto t0 = chrono::steady_clock::now();
  if (argc != 4) {
    fprintf(stderr, "Uso: %s <directorio fN> <N> <archivo log>\n", argv[0]);
    return 2;
  }
  string dir = argv[1];
  N = atoi(argv[2]);
  if (N < 11 || N > 13) {
    fprintf(stderr, "N debe ser 11, 12 o 13.\n");
    return 2;
  }
  TODOS = (uint16_t)((1u << N) - 1);
  LOG.open(argv[3]);
  if (!LOG) {
    fprintf(stderr, "No se pudo abrir el log.\n");
    return 2;
  }
  const long long gEsperado = (N == 11) ? 72 : (N == 12) ? 432 : 5616;
  const long long totalDado = (N == 11) ? 554400 : 1108800;
  vector<string> fallos;  // Controles que no pasan.

  linea("Verificador independiente de la fase 1 sobre PG(2,3).");
  linea("Programa: verificar_fase1.cpp. No usa código del buscador.");
  linea("Fecha: " + fecha() + ".");
  linea("Datos: " + dir);
  linea("N = " + to_string(N) + ".");
  {
    string q;
    for (int x = N; x < 13; ++x) q += (q.empty() ? "" : " ") + to_string(x);
    linea("Puntos quitados: " + (q.empty() ? string("ninguno") : q) + ".");
  }

  // ---------------------------------------------------------------
  // 1. Geometría
  // ---------------------------------------------------------------
  linea("");
  linea("== 1. Geometría");
  vector<uint16_t> rectasPG;
  string errGeo = armarGeometria(rectasPG);
  if (!errGeo.empty()) {
    linea("ERROR de geometría: " + errGeo + ".");
    fallos.push_back("geometría");
  } else {
    linea("Puntos de PG(2,3): 13. Rectas de PG(2,3): 13.");
    linea("Cada recta tiene 4 puntos. Dos puntos están en una sola recta.");
  }
  {
    int t4 = 0, t3 = 0, t2 = 0;
    for (uint16_t r : RECTAS) {
      int c = cuenta(r);
      if (c == 4) ++t4;
      if (c == 3) ++t3;
      if (c == 2) ++t2;
    }
    linea("Rectas restringidas: " + to_string(RECTAS.size()) + ".");
    linea("Tamaños: " + to_string(t4) + " de 4 puntos, " + to_string(t3) + " de 3, " +
          to_string(t2) + " de 2.");
    long long ternas = 0;
    for (int a = 0; a < N; ++a)
      for (int b = a + 1; b < N; ++b)
        for (int c = b + 1; c < N; ++c)
          if (COL[a][b][c]) ++ternas;
    linea("Ternas colineales sin orden: " + to_string(ternas) + ".");
  }

  // ---------------------------------------------------------------
  // 2. Grupo G
  // ---------------------------------------------------------------
  linea("");
  linea("== 2. Grupo G");
  auto tG = chrono::steady_clock::now();
  InfoGrupo info;
  vector<Perm> G = grupoPorMatrices(info);
  linea("Matrices invertibles sobre GF(3): " + to_string(info.matrices) + ". Esperado: 11232.");
  linea("Permutaciones distintas de PG(2,3): " + to_string(info.proyectivas) +
        ". Esperado: 5616.");
  linea("Método matrices: |G| = " + to_string(G.size()) + ". Esperado: " +
        to_string(gEsperado) + ".");
  linea("G actúa fiel sobre los N puntos: " + siNo(info.fiel) + ".");
  bool todosConservan = true;
  for (const Perm& g : G)
    if (!conservaRectas(g)) todosConservan = false;
  linea("Cada elemento de G conserva las rectas: " + siNo(todosConservan) + ".");
  string detCierre;
  bool cerrado = esCerrado(G, detCierre);
  linea("G contiene la identidad y es cerrado por composición: " + siNo(cerrado) + ".");
  if (!cerrado) linea("Detalle: " + detCierre + ".");
  vector<Perm> A;
  {
    Perm f{};
    NODOS_VA = 0;
    vueltaAtras(0, f, 0, A);
  }
  linea("Método vuelta atrás: " + to_string(A.size()) + " automorfismos. Nodos: " +
        to_string(NODOS_VA) + ".");
  bool mismoConjunto;
  {
    vector<uint64_t> kg, ka;
    for (const Perm& g : G) kg.push_back(clave(g.data()));
    for (const Perm& a : A) ka.push_back(clave(a.data()));
    Comparacion c = comparar(kg, ka);
    mismoConjunto = c.iguales() && c.aDist == kg.size() && c.bDist == ka.size();
    linea("Los dos métodos dan el mismo conjunto: " + siNo(mismoConjunto) + ".");
    if (!c.iguales())
      linea("Solo en matrices: " + to_string(c.soloA) + ". Solo en vuelta atrás: " +
            to_string(c.soloB) + ".");
  }
  bool grupoOk = errGeo.empty() && info.matrices == 11232 && info.proyectivas == 5616 &&
                 (long long)G.size() == gEsperado && info.fiel && todosConservan && cerrado &&
                 mismoConjunto;
  if (!grupoOk) fallos.push_back("grupo G");
  linea("Tiempo del grupo: " + fijo(segundos(tG), 1) + " s.");

  // ---------------------------------------------------------------
  // 3. Lectura de las 10 partes
  // ---------------------------------------------------------------
  linea("");
  linea("== 3. Archivos");
  vector<Parte> partes(10);
  Categoria eFormato{"Formato de archivos y cabeceras"};
  for (int k = 0; k < 10; ++k) {
    Parte& P = partes[k];
    leerParte(dir, k, P);
    string pk = "p" + to_string(k);
    if (!P.idxOk) anotar(eFormato, pk + ".idx falta o no tiene registros enteros");
    if (!P.tiposOk) anotar(eFormato, pk + ".tipos falta");
    if (!P.fallasOk) anotar(eFormato, pk + ".fallas falta");
    if (P.tiposOk) {
      bool coincide = P.cabeceraOk && P.cabN == N && P.cabAut == (long long)G.size() &&
                      P.cabReps == (long long)P.registros &&
                      P.cabTipos == (long long)P.tipos.size();
      if (!coincide) anotar(eFormato, pk + ".tipos: cabecera \"" + P.cabecera +
                                          "\" no coincide con los datos");
    }
    if (P.fallasMalFormadas)
      for (const string& s : P.ejFallasMal) anotar(eFormato, pk + ".fallas mal formada: " + s);
    long long conTipo = 0;
    for (size_t r = 0; r < P.registros; ++r) {
      const uint8_t* d = &P.datos[r * (N + 4)];
      uint32_t ti = (uint32_t)d[N] | ((uint32_t)d[N + 1] << 8) | ((uint32_t)d[N + 2] << 16) |
                    ((uint32_t)d[N + 3] << 24);
      if (ti != SIN_TIPO) ++conTipo;
    }
    linea("Parte " + to_string(k) + ": registros " + to_string(P.registros) + ". Con tipo " +
          to_string(conTipo) + ". Sin tipo " + to_string((long long)P.registros - conTipo) +
          ". Tipos " + to_string(P.tipos.size()) + ". Fallas " + to_string(P.lineasFallas) +
          ".");
    linea("Parte " + to_string(k) + ": cabecera \"" + P.cabecera + "\".");
  }
  if (eFormato.cantidad) fallos.push_back("formato de archivos");

  // ---------------------------------------------------------------
  // 4. Recorrido de los registros
  // ---------------------------------------------------------------
  auto tR = chrono::steady_clock::now();
  Categoria eNoPerm{"Orden que no es permutación"};
  Categoria eNoMin{"Orden que no es mínimo de su órbita"};
  Categoria eIndice{"Índice de tipo fuera de rango"};
  Categoria eTipoInv{"Registro con tipo inválido"};
  Categoria eDom{"Falla de dominancia"};
  Categoria eIngenua{"Desacuerdo entre las dos implementaciones de dominancia"};
  vector<uint64_t> claves, sinTipo;
  vector<vector<uint64_t>> sinTipoParte(10);
  long long registros = 0, permutaciones = 0, minimos = 0, conTipo = 0, aprobados = 0;
  long long revisadasIngenua = 0;
  // Guardá un registro aprobado como muestra para los errores sembrados.
  int muestraParte = -1;
  size_t muestraReg = 0;
  for (int k = 0; k < 10; ++k) {
    Parte& P = partes[k];
    for (size_t r = 0; r < P.registros; ++r) {
      const uint8_t* s = &P.datos[r * (N + 4)];
      const uint8_t* d = s + N;
      uint32_t ti = (uint32_t)d[0] | ((uint32_t)d[1] << 8) | ((uint32_t)d[2] << 16) |
                    ((uint32_t)d[3] << 24);
      ++registros;
      string donde = "parte " + to_string(k) + ", registro " + to_string(r);
      bool perm = esPermutacion(s);
      if (!perm) {
        anotar(eNoPerm, donde + ": orden " + textoOrden(s));
      } else {
        ++permutaciones;
        size_t gi = 0;
        if (esMinimo(s, G, gi)) {
          ++minimos;
        } else {
          uint8_t gs[16];
          for (int i = 0; i < N; ++i) gs[i] = G[gi][s[i]];
          anotar(eNoMin, donde + ": orden " + textoOrden(s) + "; g(s) = " + textoOrden(gs));
        }
      }
      uint64_t kc = clave(s);
      claves.push_back(kc);
      if (ti == SIN_TIPO) {
        sinTipo.push_back(kc);
        sinTipoParte[k].push_back(kc);
        continue;
      }
      ++conTipo;
      if (ti < P.tipos.size()) ++P.tipos[ti].usos;
      int em = -1, cm = -1;
      Estado e = revisarConTipo(s, ti, P.tipos, em, cm);
      if (e == APROBADO) {
        ++aprobados;
        if (muestraParte < 0 && P.tipos[ti].etapas.size() >= 2) {
          muestraParte = k;
          muestraReg = r;
        }
      } else if (e == INDICE_FUERA) {
        anotar(eIndice, donde + ": índice " + to_string(ti) + " con " +
                            to_string(P.tipos.size()) + " tipos");
      } else if (e == TIPO_INVALIDO) {
        anotar(eTipoInv, donde + ": tipo " + to_string(ti) + ": " + P.tipos[ti].motivo);
      } else if (e == FALLA_DOMINANCIA) {
        const Corte& c = P.tipos[ti].cortes[em][cm];
        anotar(eDom, donde + ": orden " + textoOrden(s) + "; tipo " + to_string(ti) +
                         "; etapa " + to_string(em) + ", corte L=" + textoMascara(c.L) +
                         " U=" + textoMascara(c.U) + "; " +
                         testigoDominancia(c, P.tipos[ti].cortes[em - 1], s));
      }
      // Repetí la dominancia con la segunda implementación.
      if (perm && ti < P.tipos.size() && P.tipos[ti].valido) {
        ++revisadasIngenua;
        bool ing = dominanciaIngenua(P.tipos[ti].etapas, s);
        if (ing != (e == APROBADO))
          anotar(eIngenua, donde + ": rápida " + siNo(e == APROBADO) + ", ingenua " + siNo(ing));
      }
    }
    cerr << "Parte " << k << " revisada. Registros acumulados: " << registros << ".\n";
  }
  double segRegistros = segundos(tR);

  // Tipos: formato, validez y uso.
  long long tiposTotal = 0, tiposFormato = 0, tiposValidos = 0, tiposSinUso = 0;
  Categoria eTipos{"Tipo inválido en pk.tipos"};
  for (int k = 0; k < 10; ++k)
    for (size_t i = 0; i < partes[k].tipos.size(); ++i) {
      const Tipo& t = partes[k].tipos[i];
      ++tiposTotal;
      if (t.formatoOk) ++tiposFormato;
      if (t.valido) ++tiposValidos;
      if (t.usos == 0) ++tiposSinUso;
      if (!t.valido)
        anotar(eTipos, "parte " + to_string(k) + ", tipo " + to_string(i) + ": " + t.motivo);
    }

  // ---------------------------------------------------------------
  // Control 2: registros
  // ---------------------------------------------------------------
  linea("");
  linea("== 4. Registros (control 2)");
  unsigned long long fact = 1;
  for (int i = 2; i <= N; ++i) fact *= (unsigned long long)i;
  unsigned long long esperado = G.empty() ? 0 : fact / G.size();
  Conteo cc = contar(claves);
  linea("Registros: " + to_string(registros) + ".");
  linea("Distintos: " + to_string(cc.distintos) + ".");
  linea("Total esperado N!/|G|: " + to_string(fact) + "/" + to_string(G.size()) + " = " +
        to_string(esperado) + ".");
  linea("Total dado en el pedido: " + to_string(totalDado) + ".");
  linea("Órdenes que son permutaciones: " + to_string(permutaciones) + ".");
  linea("Órdenes mínimos de su órbita: " + to_string(minimos) + ".");
  Categoria eRep{"Registro repetido"};
  for (uint64_t x : cc.repetidos) anotar(eRep, "orden " + textoClave(x));
  eRep.cantidad = (long long)(cc.total - cc.distintos);
  bool totalOk = cc.distintos == cc.total && (unsigned long long)cc.total == esperado &&
                 (long long)esperado == totalDado;
  Categoria eTotal{"Total distinto del esperado"};
  if (!totalOk)
    anotar(eTotal, "registros " + to_string(cc.total) + ", distintos " +
                       to_string(cc.distintos) + ", esperado " + to_string(esperado));
  linea("G actúa libre sobre los órdenes: cada órbita tiene |G| órdenes.");
  linea("Registros distintos y mínimos cubren entonces todas las órbitas.");
  linea("Tiempo del recorrido: " + fijo(segRegistros, 1) + " s.");
  if (eNoPerm.cantidad || eNoMin.cantidad || eRep.cantidad || !totalOk)
    fallos.push_back("control 2 (registros)");

  // ---------------------------------------------------------------
  // Control 3: registros con tipo
  // ---------------------------------------------------------------
  linea("");
  linea("== 5. Registros con tipo (control 3)");
  linea("Tipos leídos: " + to_string(tiposTotal) + ". Con formato legible: " +
        to_string(tiposFormato) + ".");
  linea("Pilas válidas: " + to_string(tiposValidos) + ". Pilas inválidas: " +
        to_string(tiposTotal - tiposValidos) + ".");
  linea("Tipos sin ningún registro: " + to_string(tiposSinUso) + ".");
  linea("Registros con tipo: " + to_string(conTipo) + ".");
  linea("Registros con tipo aprobados: " + to_string(aprobados) + ".");
  linea("Índice fuera de rango: " + to_string(eIndice.cantidad) + ".");
  linea("Tipo inválido: " + to_string(eTipoInv.cantidad) + ".");
  linea("Falla de dominancia: " + to_string(eDom.cantidad) + ".");
  linea("Comparaciones de cortes evaluadas: " + to_string(COMPARACIONES) + ".");
  linea("Segunda implementación de dominancia: " + to_string(revisadasIngenua) +
        " registros. Desacuerdos: " + to_string(eIngenua.cantidad) + ".");
  if (aprobados != conTipo || eTipos.cantidad || eIngenua.cantidad)
    fallos.push_back("control 3 (registros con tipo)");

  // ---------------------------------------------------------------
  // Control 4: registros sin tipo y fallas
  // ---------------------------------------------------------------
  linea("");
  linea("== 6. Registros sin tipo y fallas (control 4)");
  vector<uint64_t> fallasTodas;
  long long lineasFallas = 0, malFormadas = 0, fallasNoPerm = 0;
  for (int k = 0; k < 10; ++k) {
    fallasTodas.insert(fallasTodas.end(), partes[k].fallas.begin(), partes[k].fallas.end());
    lineasFallas += partes[k].lineasFallas;
    malFormadas += partes[k].fallasMalFormadas;
    fallasNoPerm += partes[k].fallasNoPermutacion;
  }
  Comparacion cf = comparar(sinTipo, fallasTodas);
  linea("Registros sin tipo: " + to_string(sinTipo.size()) + ".");
  linea("Líneas de fallas: " + to_string(lineasFallas) + ". Mal formadas: " +
        to_string(malFormadas) + ".");
  linea("Órdenes de fallas que no son permutación: " + to_string(fallasNoPerm) + ".");
  linea("Órdenes distintos en fallas: " + to_string(cf.bDist) + ".");
  linea("Sin tipo que faltan en fallas: " + to_string(cf.soloA) + ".");
  linea("Fallas que faltan entre los sin tipo: " + to_string(cf.soloB) + ".");
  bool fallasOk = cf.iguales() && malFormadas == 0 && cf.bDist == cf.b;
  linea("El conjunto sin tipo coincide con el conjunto de fallas: " + siNo(cf.iguales()) + ".");
  int partesDistintas = 0;
  for (int k = 0; k < 10; ++k)
    if (!comparar(sinTipoParte[k], partes[k].fallas).iguales()) ++partesDistintas;
  linea("Partes donde no coinciden: " + to_string(partesDistintas) + " de 10.");
  Categoria eFallas{"Diferencia entre sin tipo y fallas"};
  for (uint64_t x : cf.ejA) anotar(eFallas, "sin tipo y ausente en fallas: " + textoClave(x));
  for (uint64_t x : cf.ejB) anotar(eFallas, "en fallas y no sin tipo: " + textoClave(x));
  eFallas.cantidad = (long long)(cf.soloA + cf.soloB);
  if (!fallasOk) {
    fallos.push_back("control 4 (fallas)");
    if (cf.bDist != cf.b) anotar(eFallas, "fallas con órdenes repetidos");
  }

  // ---------------------------------------------------------------
  // Resumen de errores
  // ---------------------------------------------------------------
  linea("");
  linea("== 7. Errores");
  vector<Categoria*> cats = {&eFormato, &eNoPerm, &eNoMin, &eRep,  &eTotal,  &eIndice,
                             &eTipos,   &eTipoInv, &eDom,  &eIngenua, &eFallas};
  long long totalErrores = 0;
  for (Categoria* c : cats) {
    totalErrores += c->cantidad;
    linea(c->nombre + ": " + to_string(c->cantidad) + ".");
    for (const string& e : c->ejemplos) linea("  Ejemplo: " + e + ".");
  }
  if (!grupoOk) ++totalErrores;
  linea("Total de errores: " + to_string(totalErrores) + ".");

  // ---------------------------------------------------------------
  // 8. Errores sembrados en memoria
  // ---------------------------------------------------------------
  linea("");
  linea("== 8. Errores sembrados en memoria");
  linea("Cada prueba altera una copia. Después corre la misma función del control.");
  vector<Prueba> pruebas;
  // S01: alterá un elemento de G.
  if (G.size() > 1) {
    vector<Perm> G2 = G;
    size_t gi = 0;
    for (size_t i = 0; i < G2.size(); ++i) {
      bool id = true;
      for (int x = 0; x < N; ++x)
        if (G2[i][x] != x) id = false;
      if (!id) {
        gi = i;
        break;
      }
    }
    swap(G2[gi][0], G2[gi][1]);
    bool conserva = true;
    for (const Perm& g : G2)
      if (!conservaRectas(g)) conserva = false;
    string det;
    bool cerr2 = esCerrado(G2, det);
    pruebas.push_back({"Grupo: intercambiar dos imágenes de un elemento", !conserva || !cerr2,
                       "conserva rectas " + siNo(conserva) + ", cerrado " + siNo(cerr2)});
  }
  // S02: quitá un elemento de G.
  if (G.size() > 2) {
    vector<Perm> G2 = G;
    size_t gi = G2.size() - 1;
    bool id = true;
    for (int x = 0; x < N; ++x)
      if (G2[gi][x] != x) id = false;
    if (id) gi = G2.size() - 2;
    G2.erase(G2.begin() + (long)gi);
    string det;
    bool c2 = esCerrado(G2, det);
    pruebas.push_back({"Grupo: quitar un elemento", !c2, "cerrado " + siNo(c2) + "; " + det});
  }
  // Tomá la muestra: un registro con tipo aprobado.
  bool hayMuestra = muestraParte >= 0;
  uint8_t sM[16] = {0};
  uint32_t tiM = 0;
  if (hayMuestra) {
    const uint8_t* s = &partes[muestraParte].datos[muestraReg * (N + 4)];
    memcpy(sM, s, N);
    const uint8_t* d = s + N;
    tiM = (uint32_t)d[0] | ((uint32_t)d[1] << 8) | ((uint32_t)d[2] << 16) |
          ((uint32_t)d[3] << 24);
    linea("Muestra: parte " + to_string(muestraParte) + ", registro " + to_string(muestraReg) +
          ", orden " + textoOrden(sM) + ", tipo " + to_string(tiM) + ".");
  }
  // S03 y S04: alterá el orden.
  {
    uint8_t s[16];
    for (int i = 0; i < N; ++i) s[i] = hayMuestra ? sM[i] : (uint8_t)i;
    s[1] = s[0];
    pruebas.push_back({"Orden: repetir un punto", !esPermutacion(s), "orden " + textoOrden(s)});
    for (int i = 0; i < N; ++i) s[i] = hayMuestra ? sM[i] : (uint8_t)i;
    s[N - 1] = (uint8_t)N;
    pruebas.push_back({"Orden: poner un punto fuera de rango", !esPermutacion(s),
                       "orden " + textoOrden(s)});
  }
  // S05: reemplazá s por g(s).
  if (hayMuestra) {
    uint8_t gs[16];
    bool hecho = false;
    for (size_t gi = 0; gi < G.size() && !hecho; ++gi) {
      for (int i = 0; i < N; ++i) gs[i] = G[gi][sM[i]];
      if (clave(gs) != clave(sM)) hecho = true;
    }
    size_t w = 0;
    bool det = hecho && esPermutacion(gs) && !esMinimo(gs, G, w);
    pruebas.push_back({"Orden: reemplazar s por g(s)", det, "g(s) = " + textoOrden(gs)});
  }
  // S06 y S07: duplicá y quitá registros.
  if (claves.size() > 1) {
    vector<uint64_t> v = claves;
    v[1] = v[0];
    Conteo c = contar(v);
    bool det = !(c.distintos == c.total && c.total == esperado);
    pruebas.push_back({"Registros: duplicar un registro", det,
                       "distintos " + to_string(c.distintos) + " de " + to_string(c.total)});
    v = claves;
    v.pop_back();
    c = contar(v);
    det = !(c.distintos == c.total && c.total == esperado);
    pruebas.push_back({"Registros: quitar un registro", det,
                       "total " + to_string(c.total) + ", esperado " + to_string(esperado)});
  }
  // S08 a S14: alterá el tipo de la muestra.
  if (hayMuestra) {
    const Tipo& base = partes[muestraParte].tipos[tiM];
    auto probarTipo = [&](const string& nombre, const vector<Etapa>& et) {
      vector<Tipo> lista(1);
      lista[0].etapas = et;
      lista[0].formatoOk = true;
      lista[0].valido = validarPila(et, lista[0].motivo, lista[0].cortes);
      int em = -1, cm = -1;
      Estado e = revisarConTipo(sM, 0, lista, em, cm);
      pruebas.push_back({nombre, e != APROBADO,
                         e == TIPO_INVALIDO ? "pila inválida: " + lista[0].motivo
                                            : "estado " + to_string((int)e)});
    };
    {
      vector<Etapa> et = base.etapas;
      uint16_t bit = (uint16_t)(et[0].clases[1] & (~et[0].clases[1] + 1));
      et[0].clases[1] &= (uint16_t)~bit;
      et[0].clases[0] |= bit;
      probarTipo("Tipo: mover un punto entre dos clases", et);
    }
    {
      vector<Etapa> et = base.etapas;
      et[1].centro = et[0].centro;
      probarTipo("Tipo: poner un centro fuera de Q", et);
    }
    {
      vector<Etapa> et = base.etapas;
      et[0].clases.pop_back();
      probarTipo("Tipo: quitar una clase", et);
    }
    {
      vector<Etapa> et = base.etapas;
      et[0].clases[1] = et[0].clases[0];
      probarTipo("Tipo: repetir una clase", et);
    }
    {
      vector<Etapa> et = base.etapas;
      et.pop_back();
      probarTipo("Tipo: quitar la última etapa", et);
    }
    {
      vector<Etapa> et = base.etapas;
      uint16_t Q = TODOS;
      for (const Etapa& e : et) Q &= (uint16_t)~(1u << e.centro);
      Etapa extra;
      extra.centro = __builtin_ctz(Q);
      extra.clases = partesPorCentro(Q, extra.centro);
      et.push_back(extra);
      probarTipo("Tipo: agregar una etapa sobre el Q final colineal", et);
    }
    {
      int em = -1, cm = -1;
      Estado e = revisarConTipo(sM, (uint32_t)partes[muestraParte].tipos.size(),
                                partes[muestraParte].tipos, em, cm);
      pruebas.push_back({"Tipo: índice fuera de rango", e == INDICE_FUERA,
                         "estado " + to_string((int)e)});
    }
  }
  // S15: probá la dominancia a mano.
  {
    uint8_t s[16];
    for (int i = 0; i < N; ++i) s[i] = (uint8_t)i;
    uint16_t pref[16], m = 0;
    for (int k = 0; k < N; ++k) {
      m |= (uint16_t)(1u << s[k]);
      pref[k] = m;
    }
    // Con s identidad: {1} queda dominado por {0}. {0} no queda dominado por {1}.
    bool a = dominado(2, 1, pref);
    bool b = dominado(1, 2, pref);
    // {1,2} no queda dominado por {0,5}. En el prefijo {0,1,2} cuenta 2 contra 1.
    bool c = dominado(6, 33, pref);
    pruebas.push_back({"Dominancia: casos armados a mano", a && !b && !c,
                       "{1} bajo {0}: " + siNo(a) + "; {0} bajo {1}: " + siNo(b) +
                           "; {1,2} bajo {0,5}: " + siNo(c)});
  }
  // S16: permutá las clases de una etapa hasta romper la dominancia.
  // La pila sigue válida. Solo la dominancia puede fallar.
  {
    bool hallado = false, det = false;
    long long probados = 0, rompen = 0, acuerdo = 0;
    string detalle;
    for (int k = 0; k < 10 && probados < 200000; ++k) {
      const Parte& P = partes[k];
      for (size_t r = 0; r < P.registros && probados < 200000; ++r) {
        const uint8_t* s = &P.datos[r * (N + 4)];
        const uint8_t* d = s + N;
        uint32_t ti = (uint32_t)d[0] | ((uint32_t)d[1] << 8) | ((uint32_t)d[2] << 16) |
                      ((uint32_t)d[3] << 24);
        if (ti == SIN_TIPO || ti >= P.tipos.size() || !P.tipos[ti].valido) continue;
        if (!esPermutacion(s)) continue;
        const Tipo& t = P.tipos[ti];
        for (size_t e = 0; e < t.etapas.size(); ++e) {
          vector<int> idx(t.etapas[e].clases.size());
          for (size_t i = 0; i < idx.size(); ++i) idx[i] = (int)i;
          while (next_permutation(idx.begin(), idx.end())) {
            vector<Etapa> et = t.etapas;
            for (size_t i = 0; i < idx.size(); ++i) et[e].clases[i] = t.etapas[e].clases[idx[i]];
            vector<Tipo> lista(1);
            lista[0].etapas = et;
            lista[0].formatoOk = true;
            lista[0].valido = validarPila(et, lista[0].motivo, lista[0].cortes);
            if (!lista[0].valido) continue;
            ++probados;
            int em = -1, cm = -1;
            Estado st = revisarConTipo(s, 0, lista, em, cm);
            bool ing = dominanciaIngenua(et, s);
            if (ing == (st == APROBADO)) ++acuerdo;
            if (st != FALLA_DOMINANCIA) continue;
            ++rompen;
            if (!hallado) {
              hallado = true;
              det = !ing;
              const Corte& c2 = lista[0].cortes[em][cm];
              string orden;
              for (size_t i = 0; i < idx.size(); ++i) orden += (i ? " " : "") + to_string(idx[i]);
              detalle = "parte " + to_string(k) + ", registro " + to_string(r) + ", orden " +
                        textoOrden(s) + ", etapa " + to_string(e) + " con clases en orden " +
                        orden + "; falla la etapa " + to_string(em) + ", corte L=" +
                        textoMascara(c2.L) + " U=" + textoMascara(c2.U) + "; " +
                        testigoDominancia(c2, lista[0].cortes[em - 1], s);
            }
          }
        }
      }
    }
    pruebas.push_back({"Dominancia: permutar las clases de una etapa", hallado && det,
                       (hallado ? detalle : string("no se halló un caso")) + "; variantes " +
                           to_string(probados) + ", rompen " + to_string(rompen) +
                           ", acuerdo ingenua " + to_string(acuerdo)});
  }
  // S17: intercambiá dos puntos vecinos del orden hasta romper la dominancia.
  {
    bool hallado = false, det = false;
    long long probados = 0, rompen = 0, acuerdo = 0;
    string detalle;
    for (int k = 0; k < 10 && probados < 200000; ++k) {
      const Parte& P = partes[k];
      for (size_t r = 0; r < P.registros && probados < 200000; ++r) {
        const uint8_t* s0 = &P.datos[r * (N + 4)];
        const uint8_t* d = s0 + N;
        uint32_t ti = (uint32_t)d[0] | ((uint32_t)d[1] << 8) | ((uint32_t)d[2] << 16) |
                      ((uint32_t)d[3] << 24);
        if (ti == SIN_TIPO || ti >= P.tipos.size() || !P.tipos[ti].valido) continue;
        if (!esPermutacion(s0)) continue;
        for (int i = 0; i + 1 < N; ++i) {
          uint8_t s[16];
          memcpy(s, s0, N);
          swap(s[i], s[i + 1]);
          ++probados;
          int em = -1, cm = -1;
          Estado st = revisarConTipo(s, ti, P.tipos, em, cm);
          bool ing = dominanciaIngenua(P.tipos[ti].etapas, s);
          if (ing == (st == APROBADO)) ++acuerdo;
          if (st != FALLA_DOMINANCIA) continue;
          ++rompen;
          if (!hallado) {
            hallado = true;
            det = !ing;
            const Corte& c2 = P.tipos[ti].cortes[em][cm];
            detalle = "parte " + to_string(k) + ", registro " + to_string(r) +
                      ", posiciones " + to_string(i) + " y " + to_string(i + 1) +
                      "; orden nuevo " + textoOrden(s) + "; falla la etapa " + to_string(em) +
                      ", corte L=" + textoMascara(c2.L) + " U=" + textoMascara(c2.U) + "; " +
                      testigoDominancia(c2, P.tipos[ti].cortes[em - 1], s);
          }
        }
      }
    }
    pruebas.push_back({"Dominancia: intercambiar dos puntos vecinos del orden", hallado && det,
                       (hallado ? detalle : string("no se halló un caso")) + "; variantes " +
                           to_string(probados) + ", rompen " + to_string(rompen) +
                           ", acuerdo ingenua " + to_string(acuerdo)});
  }
  // S18 a S20: alterá el conjunto de fallas.
  {
    vector<uint64_t> f2 = fallasTodas;
    string det;
    if (!f2.empty()) {
      f2.pop_back();
      det = "quité una falla";
    } else if (!claves.empty()) {
      f2.push_back(claves[0] ^ 1);
      det = "agregué una falla falsa";
    }
    Comparacion c = comparar(sinTipo, f2);
    pruebas.push_back({"Fallas: quitar una falla", !c.iguales(),
                       det + "; diferencias " + to_string(c.soloA + c.soloB)});
  }
  if (hayMuestra) {
    vector<uint64_t> s2 = sinTipo;
    s2.push_back(clave(sM));
    Comparacion c = comparar(s2, fallasTodas);
    pruebas.push_back({"Fallas: marcar sin tipo un registro con tipo", !c.iguales(),
                       "diferencias " + to_string(c.soloA + c.soloB)});
  }
  if (!fallasTodas.empty()) {
    vector<uint64_t> f2 = fallasTodas;
    uint8_t s[16];
    uint64_t k = f2[0];
    for (int i = N - 1; i >= 0; --i) {
      s[i] = (uint8_t)(k & 15);
      k >>= 4;
    }
    swap(s[N - 2], s[N - 1]);
    f2[0] = clave(s);
    Comparacion c = comparar(sinTipo, f2);
    pruebas.push_back({"Fallas: alterar un orden de las fallas", !c.iguales(),
                       "orden nuevo " + textoOrden(s) + "; diferencias " +
                           to_string(c.soloA + c.soloB)});
  }
  int detectadas = 0;
  for (size_t i = 0; i < pruebas.size(); ++i) {
    char id[8];
    snprintf(id, sizeof id, "S%02zu", i + 1);
    linea(string(id) + ". " + pruebas[i].nombre + ". Detectado: " + siNo(pruebas[i].detectado) +
          ".");
    linea("     Detalle: " + pruebas[i].detalle + ".");
    if (pruebas[i].detectado) ++detectadas;
  }
  linea("Pruebas detectadas: " + to_string(detectadas) + " de " + to_string(pruebas.size()) + ".");
  if (!hayMuestra) linea("Aviso: no hay registro con tipo aprobado. Faltan las pruebas de tipo.");
  if (detectadas != (int)pruebas.size() || !hayMuestra) fallos.push_back("errores sembrados");

  // ---------------------------------------------------------------
  // 9. Resultado
  // ---------------------------------------------------------------
  linea("");
  linea("== 9. Resultado");
  linea("No controlado: el peso de los puntos. Los archivos no traen pesos.");
  linea("No controlado: el campo nodos de las fallas.");
  if (fallos.empty()) {
    linea("Resultado: APROBADO. Todos los controles pasan.");
  } else {
    string t;
    for (const string& f : fallos) t += (t.empty() ? "" : "; ") + f;
    linea("Resultado: RECHAZADO. Fallan: " + t + ".");
  }
  linea("Tiempo total: " + fijo(segundos(t0), 1) + " s.");
  return fallos.empty() ? 0 : 1;
}
